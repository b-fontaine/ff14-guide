#!/usr/bin/env python3
"""Génère une page HTML « ce qu'il me reste à débloquer » à partir des quêtes lues sur le Lodestone.

Entrées : data/personnage/{quetes-achevees,quetes-ids,jobs}.json et data/cache/*.json (voir tools/progression.py).
Sortie  : data/personnage/guide/index.html (données personnelles : dossier ignoré par git).
Les lieux et PNJ des quêtes sont lus dans XIVAPI v2 et mis en cache dans data/cache/quetes-lieux.json.
"""
import collections
import html
import json
import re
import time
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
MAJ, PATCH = "2026-12-06", "7.58"

ARTISANS = ["menuisier", "forgeron", "armurier", "orfèvre", "tanneur", "couturier", "alchimiste", "cuisinier"]
RECOLTEURS = ["mineur", "botaniste", "pêcheur"]
ROLES = {
    "tank": ["paladin", "guerrier", "chevalier noir", "pistosabreur", "gladiateur", "maraudeur"],
    "soigneur": ["mage blanc", "érudit", "astromancien", "sage", "élémentaliste"],
    "dps physique": ["moine", "chevalier dragon", "ninja", "samouraï", "faucheur", "rôdeur vipère", "barde",
                     "machiniste", "danseur"],
    "dps de mêlée": ["moine", "chevalier dragon", "ninja", "samouraï", "faucheur", "rôdeur vipère"],
    "dps physique à distance": ["barde", "machiniste", "danseur"],
    "dps magique": ["mage noir", "invocateur", "mage rouge", "pictomancien"],
}
ABREV = {"GLA": "gladiateur", "PGL": "pugiliste", "MRD": "maraudeur", "HAS": "maître d'hast", "ARC": "archer",
         "ÉLM": "élémentaliste", "OCC": "occultiste", "MEN": "menuisier", "FRG": "forgeron", "ARM": "armurier",
         "ORF": "orfèvre", "TAN": "tanneur", "COU": "couturier", "ALC": "alchimiste", "CUI": "cuisinier",
         "MIN": "mineur", "BTN": "botaniste", "BOT": "botaniste", "PÊC": "pêcheur", "PLD": "paladin", "MOI": "moine",
         "GUE": "guerrier", "DRG": "chevalier dragon", "BRD": "barde", "MBL": "mage blanc", "MNO": "mage noir",
         "ACN": "arcaniste", "INV": "invocateur", "ÉRU": "érudit", "SUR": "surineur", "NIN": "ninja",
         "MCH": "machiniste", "CHN": "chevalier noir", "AST": "astromancien", "SAM": "samouraï", "MRG": "mage rouge",
         "MBU": "mage bleu", "PSB": "pistosabreur", "DNS": "danseur", "FCH": "faucheur", "SAG": "sage",
         "VPR": "rôdeur vipère", "PIC": "pictomancien", "DRE": "dresseur"}

# Déblocages de base : (nom anglais de la quête, ce que ça ouvre, pourquoi le faire)
BASES = [
    ("If I Had a Glamour", "Mirages",
     "Donner à une pièce d'équipement l'apparence d'une autre. Ouvre aussi la commode à mirages des auberges."),
    ("Color Your World", "Teintures", "Teindre son équipement. Une course de dix minutes, à faire une fois."),
    ("Waking the Spirit", "Sertir ses materias soi-même",
     "Vous savez déjà extraire les materias ; il manque le sertissage. La quête demande un artisan de niveau 19."),
    ("Marvelously Mutable Materia", "Transmutation de materias",
     "Échanger cinq materias dont on ne veut pas contre une nouvelle, tirée au hasard."),
    ("Treasures and Tribulations", "Cartes aux trésors",
     "Déchiffrer une carte et creuser le trésor. Les cartes se récoltent ou s'achètent au tableau des ventes."),
    ("Triple Triad Trial", "Triple Triade", "Le jeu de cartes du Gold Saucer, jouable contre des PNJ partout dans le monde."),
    ("Simply the Hest", "Opérations de guilde", "De courts exercices de groupe par rôle. Utile pour s'entraîner, sans enjeu."),
    ("Bottled Fantasy", "Fantasia offert", "Une potion qui permet de refaire l'apparence du personnage, offerte une fois."),
    ("Sights of the North", "Carnet d'exploration, suite", "Les points de vue des zones de Heavensward."),
    ("The Three Collectors", "Hildibrand, la suite",
     "Série comique d'A Realm Reborn. Elle doit être finie, extension après extension, pour ouvrir les armes Manderville."),
    ("Ascending to Empyreum", "Quartier résidentiel d'Empyrée", "Donne accès au quartier de logement d'Ishgard."),
]
# Déblocages qui demandent un métier que le personnage n'a pas encore au niveau voulu
PLUS_TARD = [
    ("Gone to Pieces", "Recyclage", "artisan niveau 30"),
    ("Inscrutable Tastes", "Objets collectionnables et livraisons personnalisées", "artisan ou récolteur niveau 50"),
    ("Mislaid Plans", "Outils reliques d'Ishgard", "artisan ou récolteur niveau 80"),
    ("The Crystalline Mean", "Livraisons de la halle du Juste", "artisan ou récolteur niveau 70"),
    ("The Faculty", "Livraisons de l'académie de Sharlayan", "artisan ou récolteur niveau 80"),
]
JOBS_INFO = {
    "mage rouge": "DPS magique, départ au niveau 50. Mobile, simple à prendre en main, et il peut ressusciter ses alliés.",
    "pistosabreur": "Tank, départ au niveau 60. Le plus nerveux des tanks.",
    "danseur": "DPS à distance, départ au niveau 60. Entièrement mobile, il renforce un partenaire.",
    "rôdeur vipère": "DPS de mêlée, départ au niveau 80. Rapide, peu de pièges.",
    "pictomancien": "DPS magique, départ au niveau 80. Gros dégâts, des incantations à planifier.",
    "dresseur": "Job restreint, limité au niveau 50, joué à part du reste du jeu.",
}


PRIVE = re.compile("[\ue000-\uf8ff]")  # pictogrammes propres au jeu, en tête de certains noms de quêtes


def norm(s):
    s = unicodedata.normalize("NFKC", PRIVE.sub("", s or "")).replace("\u00ad", "").replace("\u2019", "'")
    return re.sub(r"\s+", " ", s).strip().lower()


def propre(s):
    return re.sub(r"\s+", " ", PRIVE.sub("", s or "").replace("\u00ad", "").replace("\u00a0", " ")).strip()


def charger(nom):
    return json.loads((D / nom).read_text(encoding="utf-8"))


def entree_lieu(champs):
    """PNJ, lieu, coordonnées, carte et facteur d'échelle de départ d'une quête, depuis ses champs XIVAPI."""
    pnj = ((champs.get("IssuerStart") or {}).get("fields") or {}).get("Singular@fr")
    loc = (champs.get("IssuerLocation") or {}).get("fields") or {}
    carte = (loc.get("Map") or {}).get("fields") or {}
    e = {"pnj": propre(pnj) or None, "lieu": None, "x": None, "y": None, "carte": None, "facteur": None}
    if carte.get("SizeFactor"):
        c = carte["SizeFactor"] / 100
        conv = lambda v, o: (41 / c) * (((v + o) * c + 1024) / 2048) + 1  # formule de sources/game/vol-1.md
        e["x"] = round(conv(loc["X"], carte["OffsetX"]), 1)
        e["y"] = round(conv(loc["Z"], carte["OffsetY"]), 1)
        e["lieu"] = ((carte.get("PlaceName") or {}).get("fields") or {}).get("Name@fr")
        e["carte"] = carte.get("Id")
        e["facteur"] = carte["SizeFactor"]
    return e


def lire_lieux(ids):
    """PNJ, lieu, coordonnées et carte de départ de chaque quête, depuis XIVAPI v2 (mis en cache)."""
    chemin = D / "cache" / "quetes-lieux.json"
    cache = json.loads(chemin.read_text(encoding="utf-8")) if chemin.exists() else {}
    manque = [i for i in ids if "carte" not in cache.get(str(i), {})]
    champs = ("IssuerStart.Singular@fr,IssuerLocation.X,IssuerLocation.Z,IssuerLocation.Map.Id,"
              "IssuerLocation.Map.OffsetX,IssuerLocation.Map.OffsetY,IssuerLocation.Map.SizeFactor,"
              "IssuerLocation.Map.PlaceName.Name@fr")
    for k in range(0, len(manque), 40):
        lot = manque[k:k + 40]
        url = "https://v2.xivapi.com/api/sheet/Quest?" + urllib.parse.urlencode(
            {"rows": ",".join(map(str, lot)), "fields": champs, "limit": "100"})
        req = urllib.request.Request(url, headers={"User-Agent": "kb-tools"})
        for r in json.load(urllib.request.urlopen(req, timeout=60))["rows"]:
            cache[str(r["row_id"])] = entree_lieu(r["fields"])
        time.sleep(1)
    chemin.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
    return cache


def main():
    quetes = charger("cache/quetes-jeu.json")
    genres = charger("cache/genres.json")
    jobs_jeu = charger("cache/jobs.json")
    zones = charger("cache/courants.json")
    niveaux = {norm(k): v for k, v in charger("personnage/jobs.json").items()}
    lues = charger("personnage/quetes-achevees.json")
    faites = set(charger("personnage/quetes-ids.json"))
    par_id = {q["id"]: q for q in quetes}
    par_en = collections.defaultdict(list)
    for q in quetes:
        par_en[norm(q["en"])].append(q)
    # variantes exclusives : même nom hors parenthèse finale qu'une quête faite (cité, grande compagnie)
    racine = lambda q: re.sub(r"\s*\([^)]*\)\s*$", "", norm(q["fr"]))
    racines_faites = {(racine(par_id[i]), par_id[i]["genre"] if "(" not in par_id[i]["fr"] else None) for i in faites}
    racines_var = {r for r, g in racines_faites if g is None}

    noms_faits = {norm(par_id[i]["fr"]) for i in faites} | {norm(it["n"]) for it in lues["quetes"]}

    def fait(q):
        # faite, ou variante exclusive d'une quête faite (même nom, ou même nom hors parenthèse finale)
        return q["id"] in faites or norm(q["fr"]) in noms_faits or ("(" in q["fr"] and racine(q) in racines_var)

    def niv(noms):
        return max([niveaux.get(norm(n), 0) for n in noms] or [0])

    combat = [n for n in niveaux if n not in ARTISANS + RECOLTEURS]
    niv_combat = niv(combat)

    def niveau_utile(q):
        """Niveau du personnage dans la catégorie de classes exigée par la quête."""
        cat = q.get("cat") or ""
        if cat == "artisans":
            return niv(ARTISANS)
        if cat == "récolteurs":
            return niv(RECOLTEURS)
        if cat == "récolteurs et artisans":
            return niv(ARTISANS + RECOLTEURS)
        sigles = [s for s in cat.split() if s in ABREV]
        if sigles and len(sigles) == len(cat.split()):
            return niv([ABREV[s] for s in sigles])
        if cat == "Toutes les classes":
            return max(niveaux.values() or [0])
        return niv_combat

    def dispo(q):
        return not fait(q) and all(fait(par_id[p]) for p in q["prev"] if p in par_id) and q["niv"] <= niveau_utile(q)

    def trouver(en):
        c = par_en.get(norm(en), [])
        ouvertes = [q for q in c if dispo(q)]
        return (ouvertes or c or [None])[0]

    sections, utilises = [], set()

    def item(q, titre=None, pourquoi=None, etiquette=None):
        utilises.add(q["id"])
        return {"id": q["id"], "titre": titre, "fr": propre(q["fr"]), "en": q["en"], "niv": q["niv"],
                "pourquoi": pourquoi, "etiquette": etiquette}

    # 1. Bases
    bases = [item(q, t, p) for en, t, p in BASES if (q := trouver(en)) and dispo(q)]
    sections.append(("bases", "À faire en premier", "Des fonctions de base du jeu que votre personnage n'a jamais débloquées. "
                     "Chacune tient en une courte quête.", bases))

    # 2. Épopée
    dernier = max(g for g in range(1, 16) if any(fait(q) for q in quetes if q["genre"] == g))
    chap = [q for q in quetes if q["genre"] == dernier and q.get("ic") == 3]
    suite = [q for q in chap if dispo(q)]
    n_fait, n_tot = sum(1 for q in chap if fait(q)), len(chap)
    sections.append(("epopee", "Épopée", f"Vous êtes dans « {genres[str(dernier)]['nom']} » : {n_fait} quêtes faites sur {n_tot}. "
                     "L'épopée ouvre à elle seule les zones, le vol, les quêtes de rôle et les raids d'Endwalker : "
                     "c'est le déblocage qui rapporte le plus.",
                     [item(q, "Prochaine quête d'épopée", "Reprenez ici. Les quêtes de rôle d'Endwalker s'ouvrent au niveau 85, "
                           "vers le milieu de ce chapitre.") for q in suite]))

    # 3. Jobs
    jobs = []
    for j in jobs_jeu:
        q = par_id.get(j["quete"])
        if q and j["nom"] and dispo(q) and not niveaux.get(norm(j["nom"])):
            jobs.append(item(q, j["nom"].capitalize(), JOBS_INFO.get(norm(j["nom"]))))
    sections.append(("jobs", "Jobs à débloquer", "Tous sont accessibles dès maintenant. Aucun n'est nécessaire : "
                     "prenez ceux qui vous tentent.", jobs))

    # 4. Quêtes de rôle et de job en retard (jobs de combat seulement)
    retard = []
    for gid, g in genres.items():
        if g.get("section") != "Quêtes de classe/job":
            continue
        nom = norm(g.get("nom"))
        m = re.match(r"quêtes (?:de |d')(.+?)(?: \((.+)\))?$", nom)
        cible = m.group(1) if m else ""
        if g.get("cat") == "Quêtes de rôle" and cible not in ROLES:
            plafond = niv_combat
        else:
            noms = ROLES.get(cible) or ([cible] if cible in combat else None)
            plafond = niv(noms) if noms else 0
        if not plafond:
            continue
        ouvertes = sorted((q for q in quetes if str(q["genre"]) == gid and not fait(q) and q["niv"] <= plafond
                           and all(fait(par_id[p]) for p in q["prev"] if p in par_id)), key=lambda q: q["niv"])
        for q in ouvertes[:1]:
            if (q["en"] or "").startswith("A Relic Reborn"):
                retard.append(item(q, f"Arme relique ({propre(g['nom']).replace('Quêtes de ', '').replace('Quêtes d\'', '')})",
                                   "Première étape de l'arme relique d'A Realm Reborn pour ce job. Longue, et utile "
                                   "seulement pour l'apparence.", "facultatif"))
            else:
                note = ("Conclusion des quêtes de rôle de Shadowbringers. Elle peut exiger d'avoir fini les quatre séries "
                        "de rôle, ce que cette page ne sait pas vérifier." if q["en"] == "Shadow Walk with Me"
                        else "Prochaine quête de cette série à votre portée.")
                retard.append(item(q, propre(g["nom"]), note,
                                   f"votre niveau : {plafond}"))
    retard.sort(key=lambda i: i["niv"])
    sections.append(("job-role", "Quêtes de rôle et de job", "Les quêtes de job de vos jobs principaux sont à jour. Il reste ceci.", retard))

    # 5. Raids, défis, séries
    series = []
    for gid in range(16, 34):
        qs = [q for q in quetes if q["genre"] == gid]
        if not qs:
            continue
        n = sum(1 for q in qs if fait(q))
        for q in sorted((q for q in qs if dispo(q)), key=lambda q: q["niv"])[:3]:
            extreme = gid in (16, 20)
            series.append(item(q, genres[str(gid)]["nom"],
                               "Version extrême d'un défi : difficile, à faire en groupe organisé. Facultatif." if extreme else None,
                               f"{n} sur {len(qs)} faites"))
    sections.append(("raids", "Raids, défis et histoires annexes", "Les séries que vous pouvez commencer ou reprendre. "
                     "Les raids à 8 et à 24 se lancent par l'outil de mission, avec d'autres joueurs.", series))

    # 6. Vol
    vol = []
    for z in zones:
        for i in z["quetes"]:
            q = par_id.get(i)
            if q and dispo(q) and q.get("ic") != 3:
                vol.append(item(q, z["zone"], None, "quête à vent éthéré"))
    sections.append(("vol", "Vol : quêtes à vent éthéré qui manquent", "Il faut tous les vents éthérés d'une zone pour y voler. "
                     "Seules les quêtes sont connues ici ; les vents éthérés à ramasser sur le terrain ne sont lisibles nulle part.",
                     vol))

    # 7. Peuples alliés
    allies = [item(q, propre(genres[str(q["genre"])]["cat"]).replace("Quêtes des ", ""))
              for q in sorted(quetes, key=lambda q: q["niv"])
              if ((genres.get(str(q["genre"])) or {}).get("section") or "").startswith("Quêtes des peuples alliés")
              and q.get("ic") == 8 and dispo(q)]
    sections.append(("allies", "Peuples alliés", "Chaque peuple propose des quêtes quotidiennes, avec des montures et "
                     "des mascottes à la clé. La première quête ouvre la série.", allies))

    # 8. Le reste
    ignore_cat = ("Quêtes de classe/job",)
    reste = []
    for q in sorted(quetes, key=lambda q: q["niv"]):
        g = genres.get(str(q["genre"])) or {}
        if (q.get("ic") == 8 and q["id"] not in utilises and dispo(q) and not q.get("rep")
                and g.get("section") not in ignore_cat and g.get("cat") != "Événements saisonniers"
                and not (g.get("section") or "").startswith("Chroniques")
                and not (g.get("section") or "").startswith("Quêtes des peuples")):
            cat = propre(g.get("cat") or "")
            reste.append(item(q, None, None, "" if cat == "Catégorie invalide" else cat))
    sections.append(("reste", "Autres déblocages ouverts", "Le reste de ce que le jeu marque comme quête de déblocage, "
                     "sans tri. Certaines demandent une condition que cette page ne voit pas (grade, haut fait).", reste))

    tard = [(q, t, c) for en, t, c in PLUS_TARD if (q := trouver(en)) and not fait(q)]

    lieux = lire_lieux(sorted(utilises))
    for k, (sid, titre, intro, items) in enumerate(sections):
        for it in items:
            it.update(lieux.get(str(it["id"]), {}))
        # une quête sans PNJ ni lieu de départ ne se prend pas auprès de quelqu'un : on ne sait pas y envoyer le joueur
        sections[k] = (sid, titre, intro, [it for it in items if it.get("pnj") or it.get("lieu")])
    bases = sections[0][3]
    jobs = next(i for s_, _, _, i in sections if s_ == "jobs")

    e = html.escape

    def rendu_item(sid, it):
        ou = ""
        if it.get("lieu"):
            ou = f'<span class="chip place">{e(it["lieu"])}' + (
                f' <b>X:{it["x"]} Y:{it["y"]}</b>' if it.get("x") else "") + "</span>"
        pnj = f'<span class="chip">{e(it["pnj"][0].upper() + it["pnj"][1:])}</span>' if it.get("pnj") else ""
        eti = f'<span class="chip soft">{e(it["etiquette"])}</span>' if it.get("etiquette") else ""
        titre = f'<span class="what">{e(it["titre"])}</span>' if it.get("titre") else ""
        why = f'<p class="why">{e(it["pourquoi"])}</p>' if it.get("pourquoi") else ""
        return (f'<li class="item"><input type="checkbox" id="q{it["id"]}" data-q="{it["id"]}">'
                f'<label for="q{it["id"]}">{titre}<span class="quest">« {e(it["fr"])} » <i>{e(it["en"])}</i></span>'
                f'<span class="meta"><span class="chip lvl">niv. {it["niv"]}</span>{pnj}{ou}{eti}</span>{why}</label></li>')

    corps, nav = [], []
    for sid, titre, intro, items in sections:
        if not items:
            continue
        nav.append(f'<a href="#{sid}">{e(titre)} <b>{len(items)}</b></a>')
        ouvert = "" if sid != "reste" else ' class="fold"'
        corps.append(f'<section id="{sid}"{ouvert}><header><h2>{e(titre)}</h2><span class="count" data-count="{sid}">'
                     f'0 / {len(items)}</span></header><p class="intro">{e(intro)}</p><ul>'
                     + "".join(rendu_item(sid, it) for it in items) + "</ul></section>")
    if tard:
        lignes = "".join(f"<li><b>{e(t)}</b> : « {e(propre(q['fr']))} », quand vous aurez un {e(c)}.</li>" for q, t, c in tard)
        corps.append(f'<section id="plus-tard"><header><h2>Pas encore à votre portée</h2></header>'
                     f'<p class="intro">Ces fonctions demandent un métier d\'artisanat ou de récolte plus avancé. '
                     f'Votre meilleur artisan est niveau {niv(ARTISANS)}, votre meilleur récolteur niveau {niv(RECOLTEURS)}.</p>'
                     f'<ul class="plain">{lignes}</ul></section>')

    joues = sorted(((k, v) for k, v in niveaux.items() if v and k in combat), key=lambda x: -x[1])
    tuiles = [
        ("Épopée", f"{n_fait} / {n_tot}", propre(genres[str(dernier)]["nom"])),
        ("Jobs joués", str(len(joues)), ", ".join(f"{k.capitalize()} {v}" for k, v in joues[:3])),
        ("À faire en premier", str(len(bases)), "fonctions de base jamais ouvertes"),
        ("Jobs à débloquer", str(len(jobs)), "tous accessibles maintenant"),
    ]
    tuiles_html = "".join(f'<div class="tile"><span class="k">{e(k)}</span><span class="v">{e(v)}</span>'
                          f'<span class="s">{e(s)}</span></div>' for k, v, s in tuiles)
    page = GABARIT.replace("%TUILES%", tuiles_html).replace("%NAV%", "".join(nav)).replace("%CORPS%", "".join(corps)) \
        .replace("%LU%", lues["lu"][:10]).replace("%N%", str(len(lues["quetes"]))).replace("%PATCH%", PATCH)
    sortie = D / "personnage" / "guide"
    sortie.mkdir(parents=True, exist_ok=True)
    (sortie / "index.html").write_text(page, encoding="utf-8")
    print({sid: len(items) for sid, _, _, items in sections}, "plus tard:", len(tard))


GABARIT = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mes déblocages FF14</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&display=swap" rel="stylesheet">
<style>
/* Liste de contrôle à parcourir : résumé en tuiles, puis une section par famille de déblocages, une ligne par quête. */
:root{
  --bg:#f3f5f9; --surface:#ffffff; --ink:#1a2033; --muted:#5b657c; --line:#dce1ec;
  --accent:#2c5bd0; --accent-soft:#e6edff; --gold:#9a6a12; --ok:#1d8559;
  --display:"Bricolage Grotesque","IBM Plex Sans",system-ui,sans-serif;
  --body:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif;
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    --bg:#11141c; --surface:#191e2a; --ink:#e7ebf4; --muted:#98a2b9; --line:#2a3142;
    --accent:#86a8ff; --accent-soft:#1f2a47; --gold:#e2b55e; --ok:#5fd0a0; color-scheme:dark;
  }
}
:root[data-theme="dark"]{
  --bg:#11141c; --surface:#191e2a; --ink:#e7ebf4; --muted:#98a2b9; --line:#2a3142;
  --accent:#86a8ff; --accent-soft:#1f2a47; --gold:#e2b55e; --ok:#5fd0a0; color-scheme:dark;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 16px/1.5 var(--body)}
.wrap{max-width:860px;margin:0 auto;padding:28px 20px 64px;display:flex;flex-direction:column;gap:24px}
h1{font:700 clamp(28px,5vw,40px)/1.1 var(--display);margin:0;text-wrap:balance}
.lede{color:var(--muted);margin:8px 0 0;max-width:62ch}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px}
.tile{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:14px 16px;display:flex;flex-direction:column;gap:2px}
.tile .k{font-size:13px;color:var(--muted)}
.tile .v{font:700 26px/1.15 var(--display);font-variant-numeric:tabular-nums}
.tile .s{font-size:13px;color:var(--muted)}
.tile:first-child .v{color:var(--gold)}
nav{position:sticky;top:0;z-index:2;background:var(--bg);padding:10px 0;display:flex;gap:8px;overflow-x:auto;border-bottom:1px solid var(--line)}
nav a{flex:none;text-decoration:none;color:var(--ink);font-size:14px;padding:6px 12px;border:1px solid var(--line);border-radius:999px;background:var(--surface)}
nav a b{color:var(--accent);font-variant-numeric:tabular-nums;margin-left:4px}
nav a:hover,nav a:focus-visible{border-color:var(--accent);outline:none}
.tools{display:flex;gap:16px;align-items:center;flex-wrap:wrap;font-size:14px;color:var(--muted)}
.tools label{display:flex;gap:8px;align-items:center;cursor:pointer}
section{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:20px 20px 10px;scroll-margin-top:64px}
section header{display:flex;justify-content:space-between;align-items:baseline;gap:12px}
h2{font:700 22px/1.2 var(--display);margin:0;text-wrap:balance}
.count{font-size:14px;color:var(--muted);font-variant-numeric:tabular-nums;white-space:nowrap}
.intro{color:var(--muted);margin:6px 0 12px;max-width:66ch;font-size:15px}
ul{list-style:none;margin:0;padding:0}
.item{display:grid;grid-template-columns:22px 1fr;gap:12px;padding:12px 0;border-top:1px solid var(--line)}
.item input{width:20px;height:20px;margin:3px 0 0;accent-color:var(--ok);cursor:pointer}
.item input:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.item label{display:flex;flex-direction:column;gap:5px;cursor:pointer;min-width:0}
.what{font-weight:600}
.quest{overflow-wrap:anywhere}
.quest i{color:var(--muted);font-size:14px}
.what + .quest{font-size:15px}
.meta{display:flex;flex-wrap:wrap;gap:6px}
.chip{font-size:13px;padding:2px 8px;border-radius:6px;border:1px solid var(--line);color:var(--muted);font-variant-numeric:tabular-nums}
.chip.lvl{background:var(--accent-soft);border-color:transparent;color:var(--accent);font-weight:600}
.chip.place b{color:var(--ink);font-weight:600}
.chip.soft{border-style:dashed}
.why{margin:0;font-size:14.5px;color:var(--muted);max-width:66ch}
.item:has(input:checked) label{opacity:.5}
.item:has(input:checked) .quest,.item:has(input:checked) .what{text-decoration:line-through}
body.hide-done .item:has(input:checked){display:none}
.plain li{padding:8px 0;border-top:1px solid var(--line);font-size:15px}
footer{color:var(--muted);font-size:13.5px;max-width:70ch}
footer p{margin:0 0 8px}
@media (prefers-reduced-motion: reduce){html{scroll-behavior:auto}}
</style>
</head>
<body>
<div class="wrap">
  <div>
    <h1>Ce qu'il vous reste à débloquer</h1>
    <p class="lede">Tout ce qui est à votre portée aujourd'hui et que votre personnage n'a pas encore ouvert, avec la quête, le PNJ et l'endroit où aller. Cochez au fur et à mesure.</p>
  </div>
  <div class="tiles">%TUILES%</div>
  <nav aria-label="Sections">%NAV%</nav>
  <div class="tools">
    <label for="hide"><input type="checkbox" id="hide"> Masquer ce qui est coché</label>
    <span id="total"></span>
  </div>
  %CORPS%
  <footer>
    <p>Établi à partir des %N% quêtes achevées lues sur le Lodestone le %LU%, croisées avec les données du jeu (patch %PATCH%). Noms, niveaux, PNJ et coordonnées viennent des données du jeu.</p>
    <p>Limites : la page ne voit que les quêtes. Elle ignore les conditions de grade, de haut fait ou d'objet, les vents éthérés ramassés sur le terrain et ce que vous avez fait depuis la lecture. Les phrases d'explication sont des conseils, pas des données du jeu.</p>
    <p>Les cases cochées sont gardées dans ce navigateur seulement.</p>
  </footer>
</div>
<script>
(function(){
  var KEY='ff14-deblocages-v1', state={};
  try{ state=JSON.parse(localStorage.getItem(KEY)||'{}')||{}; }catch(e){ state={}; }
  var boxes=[].slice.call(document.querySelectorAll('input[data-q]'));
  function save(){ try{ localStorage.setItem(KEY,JSON.stringify(state)); }catch(e){} }
  function counts(){
    var done=0;
    [].forEach.call(document.querySelectorAll('section[id]'),function(s){
      var b=s.querySelectorAll('input[data-q]'); if(!b.length) return;
      var n=[].filter.call(b,function(x){return x.checked}).length; done+=n;
      var c=s.querySelector('[data-count]'); if(c) c.textContent=n+' / '+b.length;
    });
    document.getElementById('total').textContent=done+' sur '+boxes.length+' cochés';
  }
  boxes.forEach(function(b){
    b.checked=!!state[b.dataset.q];
    b.addEventListener('change',function(){ if(b.checked) state[b.dataset.q]=1; else delete state[b.dataset.q]; save(); counts(); });
  });
  var hide=document.getElementById('hide');
  hide.checked=!!state._hide; document.body.classList.toggle('hide-done',hide.checked);
  hide.addEventListener('change',function(){ state._hide=hide.checked?1:0; document.body.classList.toggle('hide-done',hide.checked); save(); });
  counts();
})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
