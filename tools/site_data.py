#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml", "markdown"]
# ///
"""Produit les données du site (site/src/data/*.json) à partir des données du jeu et de la base .kb.

Usage : uv run tools/site_data.py     (après : python3 tools/cache_jeu.py)
Entrées : data/cache/*.json (XIVAPI v2), tools/site_catalogue.yaml (choix éditoriaux), .kb/game (notes).
Aucune donnée personnelle n'entre dans ces fichiers.
"""
import collections
import json
import re
import sys
from datetime import date
from pathlib import Path

import markdown
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cartes import nom_fichier, position  # noqa: E402
from equipement import ErreurEquipement, alerte_peremption, charger as charger_equipement  # noqa: E402
from equipement import construire as construire_equipement  # noqa: E402
from guide_perso import lire_lieux, norm, propre  # noqa: E402
from instances import ancres_des_sources, assembler, chemins_fiches, lire, valider  # noqa: E402
from maitrise import ErreurFiche, actions_du_job, charger_fiches, construire  # noqa: E402
from montures_mascottes import ErreurCatalogue  # noqa: E402
from montures_mascottes import construire as construire_collections  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / "cache"
KB = ROOT / ".kb"
SORTIE = ROOT / "site" / "src" / "data"
PATCH, MAJ = "7.58", "2026-12-06"

EXTENSIONS = ["A Realm Reborn", "Heavensward", "Stormblood", "Shadowbringers", "Endwalker", "Dawntrail"]
EPOPEE = range(1, 16)          # JournalGenre des chapitres d'épopée
SERIES_CHRONIQUES = range(16, 34)
ESSAI_EXT_MAX, ESSAI_NIV_MAX = 3, 80   # essai gratuit : jusqu'à Shadowbringers, niveau 80
ROLE = {"PLD": "tank", "GUE": "tank", "CHN": "tank", "PSB": "tank",
        "MBL": "soigneur", "ÉRU": "soigneur", "AST": "soigneur", "SAG": "soigneur",
        "MOI": "dps-melee", "DRG": "dps-melee", "NIN": "dps-melee", "SAM": "dps-melee", "FCH": "dps-melee",
        "VPR": "dps-melee", "DRE": "dps-melee",
        "BRD": "dps-distance-physique", "MCH": "dps-distance-physique", "DNS": "dps-distance-physique",
        "MNO": "dps-magique", "INV": "dps-magique", "MRG": "dps-magique", "PIC": "dps-magique", "MBU": "dps-magique"}
ARTISANS = {"MEN", "FRG", "ARM", "ORF", "TAN", "COU", "ALC", "CUI"}
RECOLTEURS = {"MIN", "BTN", "PÊC"}
SLUG_JOB = {"dresseur": "beastmaster"}
PREMIER_CHAPITRE = [0, 3, 6, 8, 11, 13]  # premier chapitre d'épopée de chaque extension
VOL_ARR = "The Ultimate Weapon"  # quête d'épopée qui ouvre le vol dans A Realm Reborn
# Repli si aucune des quêtes de ce nom n'a de point de départ dans le jeu : PNJ, lieu et coordonnées de
# .kb/game/vol/a-realm-reborn/deblocage.md, où ils sont étiquetés [V].
VOL_ARR_DEPART = {"pnj": "Raubahn", "lieu": "Thanalan septentrional", "x": 15.6, "y": 17.0}


def charger(nom):
    return json.loads((CACHE / nom).read_text(encoding="utf-8"))


def slug(s):
    import unicodedata
    s = unicodedata.normalize("NFD", propre(s).lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def entete(chemin):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", chemin.read_text(encoding="utf-8"), re.S)
    return (yaml.safe_load(m.group(1)) or {}, m.group(2)) if m else ({}, "")


def notes_de_fiche(ident, fiche, kb):
    """Contrôle les sources d'une fiche de job et rend les notes de la base qu'elle cite.

    Une source de la fiche est l'identifiant d'une note de `kb` ; celle d'une phase, une note ou une adresse http(s).
    Rend {identifiant: {"titre", "externes"}}, `externes` étant les adresses http(s) de l'en-tête de la note.
    Sort du programme en nommant la fiche (et le palier et la phase) au premier écart.
    """
    def note(source):
        chemin = kb / (source.replace(".", "/") + ".md")
        return chemin if chemin.is_file() else None

    cites = []
    for source in fiche.get("sources") or []:
        if note(source) is None:
            sys.exit(f"fiche de job {ident}.yaml : source « {source} » : aucune note de ce nom dans .kb/")
        cites.append(source)
    for palier, contenu in (fiche.get("paliers") or {}).items():
        for phase in (contenu or {}).get("phases") or []:
            source = str(phase.get("source") or "")
            if re.match(r"^https?://", source):
                continue
            if note(source) is None:
                sys.exit(f"fiche de job {ident}.yaml : palier {palier} / phase {phase.get('id', '?')} : "
                         f"source « {source} » : ni une note de .kb/, ni une adresse http(s)")
            cites.append(source)
    notes = {}
    for source in dict.fromkeys(cites):
        meta = entete(note(source))[0]
        externes = [str(s) for s in meta.get("sources") or [] if re.match(r"^https?://", str(s))]
        notes[source] = {"titre": propre(meta.get("titre")) or source, "externes": externes}
    return notes


def champs_lieu(l):
    """Champs d'une quête à afficher : PNJ, lieu, coordonnées, carte et position en pourcentage.

    Sans carte, ou si le point tombe hors de l'image, carte et position sont None.
    """
    pnj = l.get("pnj") or ""
    px, py = position(l.get("x"), l.get("facteur")), position(l.get("y"), l.get("facteur"))
    sur_carte = bool(l.get("carte")) and px is not None and py is not None
    return {"pnj": pnj[:1].upper() + pnj[1:] or None, "lieu": l.get("lieu"), "x": l.get("x"), "y": l.get("y"),
            "carte": l.get("carte") if sur_carte else None,
            "px": px if sur_carte else None, "py": py if sur_carte else None}


def instances_du_dossier(dossier, racine, missions, quetes, coche, epopee, ouvrant):
    """Fiches d'instance de `dossier`, validées puis assemblées : (instances, avertissements).

    Une fiche invalide arrête le programme. Les fiches en brouillon sont gardées avec `brouillon` vrai : le site
    les écarte à la construction (site/src/lib/instances.ts). `quetes(ids)` est appelé une fois, avec les quêtes
    de déblocage de toutes les fiches, et rend {id: quête prête à afficher}.
    """
    ancre_existe = ancres_des_sources(racine)
    fiches = []
    for chemin in chemins_fiches(dossier):
        try:
            fiche_ = lire(chemin)
        except ValueError as e:
            sys.exit(f"fiche d'instance {chemin.name} : {e}")
        erreurs = valider(fiche_, chemin.stem, ancre_existe)
        if erreurs:
            sys.exit(f"fiche d'instance {chemin.name} : " + " ; ".join(erreurs))
        fiches.append((chemin, fiche_))
    ids = sorted({e["quete"] for _, f in fiches for d in f["difficultes"].values()
                  for e in d.get("deblocage", []) if "quete" in e})
    pretes = quetes(ids)
    sortie, avert = [], []
    for chemin, fiche_ in fiches:
        inst, alertes = assembler(fiche_, missions, pretes.get, coche, epopee, ouvrant)
        avert.extend(f"instances {chemin.stem} : {a}" for a in alertes)
        if inst is None:
            continue
        inst["brouillon"] = bool(fiche_.get("brouillon", False))
        inst["extension"] = EXTENSIONS[inst["ext"]]
        sortie.append(inst)
    sortie.sort(key=lambda i: (i["ext"], i["niv"], i["nom"]["fr"]))
    return sortie, avert


ORDRE_PRIORITES = {"epopee": 0, "essentiel": 1, "utile": 2, "facultatif": 3}
ID_RENDEZ_VOUS = re.compile(r"^[a-z0-9-]+$")   # clé d'historique : « | » et « @ » y sont réservés


def ce_soir(section, items, missions):
    """Données de la page « Ce soir » : rendez-vous du carnet et étapes des tuiles. Rend (données, avertissements).

    `section` : la section `ce_soir` du catalogue ; `items` : entrées de parcours.json, déjà triées ;
    `missions` : missions aléatoires du jeu ([{"id", "fr", "en"}]). Une référence inconnue avertit et n'est pas écrite.
    Une entrée n'appartient qu'à une tuile : paliers, puis Gold Saucer, puis donjons et raids, puis qualité de vie.
    """
    avert = []
    par_id = {it["id"]: it for it in items}
    mission_par_en = {m["en"]: m for m in missions}
    rendez_vous, vus = [], set()
    for r in section.get("rendez_vous") or []:
        ident = str(r.get("id") or "")
        if not ID_RENDEZ_VOUS.fullmatch(ident):
            avert.append(f"ce soir : identifiant de rendez-vous invalide « {ident} »")
            continue
        if ident in vus:
            avert.append(f"ce soir : rendez-vous {ident} en double")
            continue
        if r.get("rythme") not in ("jour", "semaine"):
            avert.append(f"ce soir {ident} : rythme « {r.get('rythme')} » (jour ou semaine)")
            continue
        if r.get("ouvre_cat"):
            ouvrants = [it for it in items if it["cat"] == r["ouvre_cat"]]
            if not ouvrants:
                avert.append(f"ce soir {ident} : aucune entrée de la catégorie « {r['ouvre_cat']} »")
                continue
        else:
            inconnues = [o for o in r.get("ouvre") or [] if o not in par_id]
            if inconnues:
                avert.append(f"ce soir {ident} : entrée inconnue « {', '.join(inconnues)} »")
                continue
            ouvrants = [par_id[o] for o in r.get("ouvre") or []]
        mission = None
        if r.get("mission_aleatoire"):
            mission = mission_par_en.get(r["mission_aleatoire"])
            if not mission:
                avert.append(f"ce soir {ident} : mission aléatoire inconnue « {r['mission_aleatoire']} »")
                continue
        titre = r.get("titre") or (mission["fr"] if mission else ouvrants[0]["titre"] if ouvrants else None)
        phrase = r.get("phrase") or (ouvrants[0].get("texte") if len(ouvrants) == 1 else None)
        if not titre or not phrase:
            avert.append(f"ce soir {ident} : {'titre' if not titre else 'phrase'} manquant")
            continue
        if ouvrants:
            niv, ch = min(o["niv"] for o in ouvrants), min(o["chapitre"] for o in ouvrants)
            essai = any(o["essai"] for o in ouvrants)
        else:
            niv, ch = 1, 0
            essai = None
        # un niveau ou un chapitre saisi l'emporte sur celui de ce qui ouvre
        niv, ch = int(r.get("niv") or niv), int(r.get("ch") or ch)
        if essai is None:
            essai = bool(r.get("essai", niv <= ESSAI_NIV_MAX))
        fenetre = r.get("fenetre")
        if fenetre is not None and not all(fenetre.get(k) in range(7) for k in ("du", "au")):
            avert.append(f"ce soir {ident} : fenêtre {fenetre} (jours 0 à 6)")
            continue
        vus.add(ident)
        rendez_vous.append({"id": ident, "titre": titre, "rythme": r["rythme"], "niv": niv, "niv_max": r.get("niv_max"),
                            "ch": ch, "essai": essai, "ouvre": [f"p:{o['id']}" for o in ouvrants],
                            "fenetre": {"du": fenetre["du"], "au": fenetre["au"]} if fenetre else None,
                            "phrase": phrase, "note": r.get("note")})

    def connues(ids, ou):
        for i in ids:
            if i not in par_id:
                avert.append(f"ce soir {ou} : entrée inconnue « {i} »")
        return [i for i in ids if i in par_id]

    plafonds = section.get("plafonds")
    if not (isinstance(plafonds, list) and plafonds and all(type(n) is int for n in plafonds)
            and all(a < b for a, b in zip(plafonds, plafonds[1:]))):
        avert.append(f"ce soir : plafonds {plafonds!r} (liste croissante d'entiers attendue)")
        plafonds = []
    pris = set()
    paliers = []
    for p in section.get("paliers") or []:
        ou = f"palier {p['niv_min']}-{p['niv_max']}"
        etapes = connues(p.get("etapes") or [], ou)
        rdv = p.get("rendez_vous")
        if rdv is not None and rdv not in vus:
            avert.append(f"ce soir {ou} : rendez-vous inconnu « {rdv} »")
            rdv = None
        pris.update(etapes)
        paliers.append({"niv_min": p["niv_min"], "niv_max": p["niv_max"], "etapes": [f"p:{i}" for i in etapes],
                        "rendez_vous": rdv})
    gold_saucer = [i for i in connues(section.get("gold_saucer") or [], "gold_saucer") if i not in pris]
    pris.update(gold_saucer)

    def tries(choisis):
        return sorted(choisis, key=lambda it: (ORDRE_PRIORITES.get(it["priorite"], 9), it["niv"]))

    donjons = [it["id"] for it in tries(it for it in items if it["cat"] in ("missions", "raids") and it["id"] not in pris)]
    pris.update(donjons)
    confort = [it["id"] for it in tries(it for it in items
                                        if it["cat"] in ("depart", "equipement", "rendezvous", "metiers")
                                        and it["priorite"] in ("essentiel", "utile") and it["id"] not in pris)]
    tuiles = {"niveau": {"plafonds": plafonds, "paliers": paliers},
              "gold_saucer": [f"p:{i}" for i in gold_saucer],
              "donjons": [f"p:{i}" for i in donjons], "confort": [f"p:{i}" for i in confort]}
    return {"horaires": section["horaires"], "rendez_vous": rendez_vous, "tuiles": tuiles}, avert


CELLULE_MONTURE = re.compile(r"\*\*[^*|]+\*\*(?:\s*\([^)*|]*\))?\s*\(\*([^*|]+)\*\)")


def cartes_des_instances(cartes, instances):
    """Ajoute à `cartes` celles des instances et de leurs quêtes de déblocage.

    Une carte que seules des instances en brouillon citent porte `brouillon` vrai : cartes.py ne la copie
    qu'avec JOBS_BROUILLONS=1.
    """
    for brouillon in (False, True):
        for inst in instances:
            if bool(inst["brouillon"]) != brouillon:
                continue
            for d in inst["difficultes"]:
                lieux = [(d["carte"], d["nom"]["fr"])]
                # la salle d'un boss peut être recadrée dans la carte d'un autre étage : cartes.py doit l'avoir
                lieux += [(b["salle"]["carte"], d["nom"]["fr"]) for b in d.get("boss", []) if b.get("salle")]
                lieux += [(e["quete"]["carte"], e["quete"]["lieu"]) for e in d["deblocage"] if "quete" in e]
                for carte, lieu in lieux:
                    if carte and carte not in cartes:
                        cartes[carte] = {"fichier": nom_fichier(carte), "lieu": lieu}
                        if brouillon:
                            cartes[carte]["brouillon"] = True


def montures_des_notes(dossier):
    """Noms anglais normalisés des montures décrites par les tableaux des notes de `dossier`.

    Une monture est une cellule de ligne de tableau `**Nom** (*English*)`, dans n'importe quelle colonne, avec
    éventuellement « (2 places) » après le nom.
    """
    noms = set()
    for chemin in sorted(Path(dossier).glob("*.md")):
        for ligne in chemin.read_text(encoding="utf-8").splitlines():
            if ligne.lstrip().startswith("|"):
                noms.update(norm(m) for m in CELLULE_MONTURE.findall(ligne))
    return noms


def depart_sur_carte(depart, lieux):
    """Complète un point de départ connu de la base (pnj, lieu, x, y) avec la carte de son lieu.

    lieux est le cache des lieux de quête : la carte et son facteur sont ceux d'une quête qui part du même lieu.
    Sans quête dans ce lieu, la carte reste inconnue et champs_lieu rendra carte, px et py à None.
    """
    meme_lieu = next((l for l in lieux.values() if l.get("lieu") == depart["lieu"] and l.get("carte")), {})
    return {**depart, "carte": meme_lieu.get("carte"), "facteur": meme_lieu.get("facteur")}


def main():
    if not (CACHE / "missions.json").exists():
        sys.exit("cache ancien : python3 tools/cache_jeu.py --force")
    missions = {m["id"]: m for m in charger("missions.json")}
    if any("equipes" not in m for m in missions.values()):   # cache d'avant le nombre d'équipes des missions
        sys.exit("cache ancien : python3 tools/cache_jeu.py --force")
    quetes = charger("quetes-jeu.json")
    genres = charger("genres.json")
    jobs_jeu = charger("jobs.json")
    zones_jeu = charger("courants.json")
    cat = yaml.safe_load((ROOT / "tools" / "site_catalogue.yaml").read_text(encoding="utf-8"))
    par_id = {q["id"]: q for q in quetes}
    par_en = collections.defaultdict(list)
    for q in quetes:
        par_en[norm(q["en"])].append(q)
    est_epopee = lambda q: q["genre"] in EPOPEE
    job_par_id = {j["id"]: j for j in jobs_jeu}
    avert = []

    # --- chapitre d'épopée requis : le plus avancé parmi tous les prérequis, directs ou non
    memo = {}

    def chapitre(qid):
        if qid in memo:
            return memo[qid]
        memo[qid] = 0  # coupe les cycles
        q = par_id.get(qid)
        if not q:
            return 0
        c = q["genre"] if est_epopee(q) else 0
        for p in q["prev"]:
            c = max(c, chapitre(p))
        memo[qid] = c
        return c

    sys.setrecursionlimit(20000)

    # --- missions exigées par l'épopée mais ouvertes par une quête annexe
    ouvre = collections.defaultdict(list)
    for q in quetes:
        if q.get("ouvre_mission"):
            ouvre[q["ouvre_mission"]["id"]].append(q)
    exige_par_epopee = {}
    for m in quetes:
        if est_epopee(m):
            for d in m.get("missions") or []:
                src = ouvre.get(d["id"], [])
                if src and not any(est_epopee(s) for s in src):
                    for s in src:
                        exige_par_epopee[s["id"]] = {"mission": d["nom"], "quete": propre(m["fr"]), "chapitre": m["genre"]}

    utilises = set()

    def conditions(q):
        out = []
        c = q.get("cat") or ""
        if c == "artisans":
            out.append(f"un métier d'artisanat au niveau {q['niv']}")
        elif c == "récolteurs":
            out.append(f"un métier de récolte au niveau {q['niv']}")
        elif c == "récolteurs et artisans":
            out.append(f"un métier d'artisanat ou de récolte au niveau {q['niv']}")
        if q.get("job_requis") and job_par_id.get(q["job_requis"], {}).get("nom"):
            out.append(f"être {job_par_id[q['job_requis']]['nom']}")
        if q.get("gc_grade"):
            out.append("un grade suffisant dans sa grande compagnie")
        for d in q.get("missions") or []:
            if d.get("nom"):
                out.append(f"avoir terminé la mission « {propre(d['nom'])} »")
        return out

    def fiche(q, variante=None, sans_plancher=False):
        utilises.add(q["id"])
        # plancher : un contenu d'une extension suppose d'avoir commencé l'épopée de cette extension
        ch = max(chapitre(q["id"]), 0 if sans_plancher else PREMIER_CHAPITRE[q["ext"] or 0],
                 1 if q.get("gc") or q.get("gc_grade") else 0)  # une quête de grande compagnie suppose d'y être entré
        return {"id": q["id"], "fr": propre(q["fr"]), "en": propre(q["en"]), "niv": q["niv"], "chapitre": ch,
                "ext": q["ext"], "conditions": conditions(q), "variante": variante,
                "mission": propre((q.get("ouvre_mission") or {}).get("nom")) or None}

    def note_resume(chemin):
        p = KB / chemin
        if not p.exists():
            avert.append(f"note introuvable : {chemin}")
            return None
        return (entete(p)[0] or {}).get("resume")

    items = []

    def ajouter(**it):
        qs = it["quetes"]
        if not qs:
            return
        premieres = qs if it.get("mode") != "etapes" else qs[:1]
        it["niv"] = min(q["niv"] for q in premieres)
        it["chapitre"] = max(min(q["chapitre"] for q in premieres), it.pop("chapitre_min", 0) or 0)
        it["ext"] = min(q["ext"] or 0 for q in premieres)
        it.setdefault("essai", True)
        it["essai"] = bool(it["essai"] and it["ext"] <= ESSAI_EXT_MAX and it["niv"] <= ESSAI_NIV_MAX
                           and it["chapitre"] <= 10)
        items.append(it)

    # --- 1. catalogue éditorial
    for e in cat["entrees"]:
        noms = e["en"] if isinstance(e["en"], list) else [e["en"]]
        qs = []
        for n in noms:
            trouves = par_en.get(norm(n), [])
            if not trouves:
                avert.append(f"catalogue {e['id']} : quête introuvable « {n} »")
            for q in trouves:
                var = (re.search(r"\(([^)]+)\)\s*$", propre(q["fr"])) or [None, None])[1] if len(trouves) > 1 or len(noms) > 1 else None
                qs.append(fiche(q, var if e.get("mode", "variantes") == "variantes" else None))
        ajouter(id=e["id"], type="systeme", cat=e["cat"], titre=e["titre"], texte=e.get("pourquoi"),
                priorite=e.get("priorite", "utile"), mode=e.get("mode", "variantes" if len(qs) > 1 else "unique"),
                chapitre_min=e.get("chapitre_min", 0), essai=e.get("essai", True), essai_note=e.get("essai_note"), quetes=qs,
                savoir_plus=note_resume(e["note"]) if e.get("note") else None)

    # --- 2. séries (raids, défis, alliances, rôle, peuples alliés)
    def serie(gid, titre, type_, priorite, texte, cat_id):
        qs = [q for q in quetes if q["genre"] == gid]
        if not qs:
            return
        ids = {q["id"] for q in qs}
        racines = sorted((q for q in qs if not any(p in ids for p in q["prev"])), key=lambda q: (q["niv"], q["id"]))
        ajouter(id=f"serie-{gid}", type="serie", cat=cat_id, titre=titre, type_contenu=type_, texte=texte,
                priorite=priorite, mode="liste" if len(racines) > 1 else "unique",
                quetes=[fiche(q) for q in racines[:6]], total=len(qs),
                niv_max=max(q["niv"] for q in qs), savoir_plus=None)

    for gid in SERIES_CHRONIQUES:
        s = cat["series"].get(gid)
        if s and str(gid) in genres:
            serie(gid, propre(genres[str(gid)]["nom"]), s["type"], s["priorite"], s["texte"], "raids")
    for gid, g in genres.items():
        if g.get("section") == "Quêtes de classe/job" and g.get("cat") == "Quêtes de rôle":
            serie(int(gid), propre(g["nom"]), "Quêtes de rôle", "utile",
                  "Une histoire par rôle, à suivre en parallèle de l'épopée de l'extension.", "role")
        elif (g.get("section") or "").startswith("Quêtes des peuples alliés") and norm(g.get("nom")) == "histoire principale":
            serie(int(gid), propre(g["cat"]).replace("Quêtes des ", "Les "), "Peuple allié", "facultatif",
                  "Des quêtes quotidiennes auprès d'un peuple, avec une réputation à monter et des récompenses "
                  "à échanger.", "allies")

    # --- 3. missions hors épopée
    # a) celles que l'épopée exige (calculé dans les données du jeu)
    for qid, requis in exige_par_epopee.items():
        q = par_id[qid]
        ajouter(id=f"mission-{q['ouvre_mission']['id']}", type="mission", cat="missions",
                titre=(lambda t: t[:1].upper() + t[1:])(propre(q["ouvre_mission"]["nom"])),
                texte=f"L'épopée exige cette mission : la quête d'épopée « {requis['quete']} » ne peut pas être prise sans elle.",
                priorite="epopee", mode="unique", quetes=[fiche(q)], savoir_plus=None)
    # b) les donjons optionnels, d'après les listes vérifiées de la base (les données du jeu ne les décrivent qu'en partie)
    for p in sorted((KB / "game" / "systemes" / "donjons").glob("liste-*.md")):
        for ligne in entete(p)[1].split("\n"):
            m = re.match(r"^\|\s*([^|]+?)\s*\|\s*(\d+)\s*\|.*optionnel\s*:\s*«\s*([^»]+?)\s*»\s*\(([^)]+)\)", ligne)
            if not m:
                continue
            trouves = [q for q in par_en.get(norm(m.group(4)), []) if not est_epopee(q)]
            if not trouves:
                avert.append(f"donjon optionnel : quête introuvable « {m.group(4)} » ({p.name})")
                continue
            if trouves[0]["id"] in utilises:
                continue
            ajouter(id=f"donjon-{trouves[0]['id']}", type="mission", cat="missions",
                    titre=propre(m.group(1).split(" — ")[0]), niv_mission=int(m.group(2)),
                    texte="Donjon optionnel. Le débloquer l'ajoute à vos missions aléatoires.",
                    priorite="utile", mode="unique", quetes=[fiche(trouves[0])], savoir_plus=None)

    # --- lieux et PNJ
    lieux = lire_lieux(sorted(utilises))
    for it in items:
        for q in it["quetes"]:
            l = lieux.get(str(q["id"]), {})
            q.update(champs_lieu(l))

    # --- 4. chapitres d'épopée
    chapitres = []
    for gid in EPOPEE:
        qs = [q for q in quetes if q["genre"] == gid]
        if not qs:
            continue
        ext = collections.Counter(q["ext"] for q in qs).most_common(1)[0][0] or 0
        suite = sum(1 for c in chapitres if c["ext"] == ext)
        chapitres.append({"id": gid, "nom": propre(genres[str(gid)]["nom"]), "ext": ext, "extension": EXTENSIONS[ext],
                          "partie": "histoire principale" if suite == 0 else f"suite {suite}",
                          "niv_min": min(q["niv"] for q in qs), "niv_max": max(q["niv"] for q in qs),
                          "quetes": len(qs), "essai": ext <= ESSAI_EXT_MAX})

    # --- 5. jobs et métiers
    jobs = []
    for j in jobs_jeu:
        if not j.get("nom") or not j.get("sigle"):
            continue
        sig = j["sigle"]
        famille = "artisan" if sig in ARTISANS else "recolteur" if sig in RECOLTEURS else "combat"
        ouvertures = sorted((q for q in quetes if q.get("job_ouvert") == j["id"]), key=lambda q: q["niv"])
        if not ouvertures and famille != "combat":
            # métiers : la quête d'entrée est la première de la catégorie « Quêtes de <métier> »
            gids = [g for g, v in genres.items() if norm(v.get("nom")) in (f"quêtes de {norm(j['nom'])}", f"quêtes d'{norm(j['nom'])}")]
            ouvertures = sorted((q for q in quetes if str(q["genre"]) in gids), key=lambda q: (q["niv"], q["id"]))[:2]
        principale = par_id.get(j.get("quete")) or (ouvertures[0] if ouvertures else None)
        if not principale:
            continue
        est_classe = famille == "combat" and sig not in ROLE
        s = SLUG_JOB.get(norm(j["nom"]), slug(j["nom"]))
        spec = KB / "game" / "jobs" / s / "specificites.md"
        metier = KB / "game" / ("artisanat" if famille == "artisan" else "recolte") / s / "specificites.md"
        resume = (entete(spec)[0].get("resume") if spec.exists() else entete(metier)[0].get("resume") if metier.exists() else None)
        libre = (principale["ext"] or 0) != 1   # seuls les jobs de Heavensward supposent d'avoir atteint Ishgard
        qs = [fiche(q, sans_plancher=libre) for q in ([principale] if not est_classe else ouvertures[:3])]
        for q in qs:
            l = lire_lieux([q["id"]]).get(str(q["id"]), {})
            q.update(champs_lieu(l))
        base = job_par_id.get(j.get("base"), {}) if j.get("base") and j.get("base") != j["id"] else {}
        jobs.append({"id": s, "nom": j["nom"][:1].upper() + j["nom"][1:], "en": j.get("en"), "sigle": sig,
                     "famille": famille, "type": "classe" if est_classe else "job" if famille == "combat" else "metier",
                     "role": ROLE.get(sig), "restreint": sig in ("MBU", "DRE"),
                     "depart": j.get("depart") or 1, "classe_de_base": (base.get("nom") or "").capitalize() or None,
                     "niv": principale["niv"], "ext": principale["ext"] or 0,
                     "chapitre": max(chapitre(principale["id"]), 0 if libre else PREMIER_CHAPITRE[1]),
                     "essai": (principale["ext"] or 0) <= ESSAI_EXT_MAX, "resume": resume, "quetes": qs})

    # --- 5 bis. guides de maîtrise : une fiche tools/jobs/<job>.yaml par job
    dossier_fiches = ROOT / "tools" / "jobs"
    fiches = charger_fiches(dossier_fiches)
    maitrise = {}
    if fiches:
        actions_jeu = charger("actions.json")
        familles_par_role = yaml.safe_load((dossier_fiches / "familles.yaml").read_text(encoding="utf-8")) or {}
    for ident, contenu in fiches.items():
        job = next((j for j in jobs if j["id"] == ident), None)
        if job is None:
            sys.exit(f"fiche de job {ident}.yaml : aucun job de ce nom dans jobs.json")
        familles = familles_par_role.get(job["role"])
        if not familles:
            sys.exit(f"fiche de job {ident}.yaml : aucune famille de sorts pour le rôle « {job['role']} » (tools/jobs/familles.yaml)")
        try:
            maitrise[ident], alertes = construire(ident, contenu, actions_du_job(actions_jeu, job["sigle"]), familles)
        except ErreurFiche as e:
            sys.exit(str(e))
        maitrise[ident]["notes"] = notes_de_fiche(ident, contenu, KB)
        avert.extend(alertes)

    # --- 5 ter. rubrique Équipement : tools/equipement.yaml validé contre la base et les tables du jeu
    for nom in ("parametres.json", "objets-equipement.json"):
        if not (CACHE / nom).exists():
            sys.exit(f"cache manquant : {nom} : python3 tools/cache_jeu.py")
    try:
        # Tous les rôles, chacun avec son drapeau brouillon : le site filtre à la construction.
        equipement = construire_equipement(
            charger_equipement(ROOT / "tools" / "equipement.yaml"), KB,
            charger("parametres.json"), charger("objets-equipement.json"))
    except ErreurEquipement as e:
        sys.exit(str(e))
    if (alerte := alerte_peremption(equipement["perime_apres"], date.today())):
        avert.append(alerte)

    # --- 6. vol
    terrain = {}
    for p in sorted((KB / "game" / "vol").glob("*/*.md")):
        meta, corps = entete(p)
        m = re.match(r"\s*\*\*([^*]+)\*\*", corps) or re.match(r"\s*#\s+(.+?)\s*(?:\(\*|\n)", corps)
        if not m:
            continue
        avant = re.split(r"\n##[^\n]*[Qq]uêtes", corps)[0]
        pts = [{"n": int(a), "x": float(x), "y": float(y), "acces": propre(re.sub(r"`\[[^\]]\]`|\*", "", t)).strip() or None}
               for a, x, y, t in re.findall(r"^\|\s*(\d+)\s*\|\s*X:([\d.]+)\s*Y:([\d.]+)\s*\|([^|\n]*)\|", avant, re.M)]
        terrain[norm(m.group(1))] = pts
    vol = []
    for z in zones_jeu:
        qs = [fiche(par_id[i]) for i in z["quetes"] if i in par_id]
        for q in qs:
            l = lire_lieux([q["id"]]).get(str(q["id"]), {})
            q.update(champs_lieu(l), epopee=est_epopee(par_id[q["id"]]))
        if len(qs) < 5:
            continue  # Mor Dhona : zone d'A Realm Reborn, où le vol ne dépend pas des courants
        ext = min((q["ext"] or 0) for q in qs) if qs else 0
        pts = terrain.get(norm(z["zone"]))
        if pts is None and norm(z["zone"]) != "azys lla":
            avert.append(f"vol : pas de vents éthérés de terrain lus pour « {z['zone']} »")
        if "carte" not in z:
            sys.exit("cache ancien : python3 tools/cache_jeu.py --force")
        carte = z["carte"]
        for c in pts or []:
            c["px"], c["py"] = position(c["x"], z.get("facteur")), position(c["y"], z.get("facteur"))
            if carte and (c["px"] is None or c["py"] is None):
                avert.append(f"vol : repère hors carte pour « {z['zone']} »")
                carte = None
        vol.append({"id": slug(z["zone"]), "zone": z["zone"], "carte": carte, "ext": ext, "extension": EXTENSIONS[ext],
                    "chapitre": min((q["chapitre"] for q in qs), default=0),
                    "chapitre_fin": max((q["chapitre"] for q in qs), default=0), "terrain": pts or [], "quetes": qs})

    # --- 7. guides : notes choisies de la base, rendues en HTML
    exportees = {}
    for dom in ("guides", "roles", "glossaire"):
        for p in sorted((KB / "game" / dom).glob("*/*.md")):
            meta, corps = entete(p)
            if meta.get("id"):
                exportees[meta["id"]] = (p, meta, corps)
    guides = []
    for nid, (p, meta, corps) in exportees.items():
        def lien(m):
            cible = m.group(1)
            if cible in exportees:
                return f'<a href="/notes/{cible.replace("game.", "").replace(".", "/")}/">{propre(exportees[cible][1].get("titre", cible))}</a>'
            return "la base de connaissances"
        texte = re.sub(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]", lien, corps)
        texte = re.sub(r"`\[([ORVM?])\]`|\[([ORVM?])\](?!\()", lambda m: f'<span class="fiab" data-f="{m.group(1) or m.group(2)}">{m.group(1) or m.group(2)}</span>', texte)
        guides.append({"id": nid, "chemin": nid.replace("game.", "").replace(".", "/"), "domaine": p.parts[-3],
                       "sujet": p.parts[-2], "carrefour": meta.get("type") == "carrefour",
                       "titre": propre(meta.get("titre")), "resume": meta.get("resume"), "fiabilite": str(meta.get("fiabilite")),
                       "perime_apres": str(meta["perime_apres"]) if meta.get("perime_apres") else None,
                       "publics": meta.get("publics") or [],
                       "html": markdown.markdown(texte, extensions=["tables", "sane_lists"])})

    # --- 7 bis. montures et mascottes : catalogue éditorial résolu contre les données du jeu
    for nom in ("montures.json", "mascottes.json", "lieux-noms.json", "pnj-noms.json"):
        if not (CACHE / nom).exists():
            sys.exit("cache ancien : python3 tools/cache_jeu.py --force")
    cat_collections = yaml.safe_load((ROOT / "tools" / "collections_catalogue.yaml").read_text(encoding="utf-8"))
    demandees = {n for e in cat_collections.get("entrees", []) + cat_collections.get("familles", [])
                 for n in ([e["quete"]] if isinstance(e.get("quete"), str) else e.get("quete") or [])
                 + ([e["ouvre_par"]] if e.get("ouvre_par") else [])}
    choisies = {}   # nom anglais -> quête du jeu de plus bas niveau (les variantes par cité se partagent un nom)
    for n in sorted(demandees):
        trouvees = par_en.get(norm(n), [])
        if trouvees:
            choisies[norm(n)] = min(trouvees, key=lambda q: (q["niv"], q["id"]))
    fiches_collections = {k: fiche(q) for k, q in choisies.items()}
    lieux_collections = lire_lieux(sorted(f["id"] for f in fiches_collections.values()))

    def quete_collection(nom_en):
        f = fiches_collections.get(norm(nom_en))
        if f is None:
            return None
        l = champs_lieu(lieux_collections.get(str(f["id"]), {}))
        return {"id": f["id"], "fr": f["fr"], "en": f["en"], "niv": f["niv"], "chapitre": f["chapitre"],
                "essai": (f["ext"] or 0) <= ESSAI_EXT_MAX, **l}

    try:
        collections_donnees, alertes_collections = construire_collections(
            cat_collections, charger("montures.json"), charger("mascottes.json"), charger("lieux-noms.json"),
            charger("pnj-noms.json"), quete_collection, lambda chemin: (KB / chemin).is_file())
    except ErreurCatalogue as e:
        sys.exit(f"collections : {e}")
    avert.extend(f"collections : {a}" for a in alertes_collections)
    catalogue_en = {norm(e["en"]) for e in cat_collections.get("entrees", [])}
    absentes = montures_des_notes(KB / "game" / "systemes" / "montures") - catalogue_en
    if absentes:
        avert.append(f"collections : {len(absentes)} montures de la base absentes du catalogue")

    # --- quête d'épopée qui ouvre le vol dans A Realm Reborn
    # Le jeu a plusieurs quêtes de ce nom ; une seule porte le point de départ.
    homonymes = sorted(par_en.get(norm(VOL_ARR), []), key=lambda q: (q["niv"], q["id"]))
    if not homonymes:
        sys.exit(f"vol : quête « {VOL_ARR} » inconnue du jeu")
    lieux_connus = lire_lieux([q["id"] for q in homonymes])
    arr = next((q for q in homonymes if lieux_connus.get(str(q["id"]), {}).get("x") is not None), homonymes[0])
    vol_arr = fiche(arr)
    depart = lieux_connus.get(str(arr["id"]), {})
    if depart.get("x") is None:
        depart = depart_sur_carte(VOL_ARR_DEPART, lieux_connus)
    vol_arr.update(champs_lieu(depart))
    if not vol_arr["carte"]:
        avert.append(f"vol : pas de carte pour le départ de « {VOL_ARR} »")

    # --- 8. instances : donjons, défis et raids décrits par tools/instances/*.yaml
    def quetes_instances(ids):
        connues = [qid for qid in ids if qid in par_id]
        lieux_instances = lire_lieux(connues)
        return {qid: {**fiche(par_id[qid]), **champs_lieu(lieux_instances.get(str(qid), {})),
                      "epopee": par_id[qid]["genre"] if est_epopee(par_id[qid]) else None} for qid in connues}

    coches = {}
    for it in items:
        for q in it["quetes"]:
            coches.setdefault(q["id"], "p:" + it["id"])
    chapitre_exige = {}
    for q in quetes:
        if est_epopee(q):
            for d in q.get("missions") or []:
                chapitre_exige[d["id"]] = max(chapitre_exige.get(d["id"], 0), q["genre"])
    instances, alertes_instances = instances_du_dossier(
        ROOT / "tools" / "instances", ROOT, missions, quetes_instances,
        coches.get, chapitre_exige.get,
        lambda contenu: [{"id": q["id"], "fr": propre(q["fr"])} for q in ouvre.get(contenu, [])])
    avert.extend(alertes_instances)

    # --- cartes : seules celles que citent une quête ou une zone
    cartes = {}
    for z in vol:
        if z["carte"]:
            cartes[z["carte"]] = {"fichier": nom_fichier(z["carte"]), "lieu": z["zone"]}
    toutes = [q for it in items for q in it["quetes"]] + [q for j in jobs for q in j["quetes"]] + [q for z in vol for q in z["quetes"]]
    toutes += [q for e in collections_donnees["entrees"] for q in e["quetes"]] + [vol_arr]
    for q in toutes:
        if q["carte"]:
            cartes.setdefault(q["carte"], {"fichier": nom_fichier(q["carte"]), "lieu": q["lieu"]})

    cartes_des_instances(cartes, instances)

    SORTIE.mkdir(parents=True, exist_ok=True)

    def ecrire(nom, v):
        (SORTIE / nom).write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")

    items.sort(key=lambda it: (it["niv"], ORDRE_PRIORITES.get(it["priorite"], 9), it["titre"]))
    cesoir, alertes = ce_soir(cat["ce_soir"], items, charger("missions-aleatoires.json"))
    avert.extend(alertes)
    for r in cesoir["rendez_vous"]:
        if r["note"] and not (KB / r["note"]).is_file():
            avert.append(f"ce soir {r['id']} : note introuvable {r['note']}")
    categories = cat["categories"] + [
        {"id": "missions", "titre": "Donjons, défis et raids optionnels", "intro": "Des missions hors épopée, ouvertes par une quête annexe. Chacune s'ajoute ensuite à vos missions aléatoires."},
        {"id": "raids", "titre": "Raids et histoires annexes", "intro": "Les grandes séries hors épopée : raids à 8, raids en alliance à 24 et séries de défis."},
        {"id": "role", "titre": "Quêtes de rôle", "intro": "Depuis Shadowbringers, chaque rôle a sa propre histoire, à suivre en parallèle de l'épopée."},
        {"id": "allies", "titre": "Peuples alliés", "intro": "Des quêtes quotidiennes auprès des peuples du monde, chacun avec sa réputation et ses récompenses."},
    ]
    ecrire("parcours.json", {"categories": categories, "items": items})
    ecrire("chapitres.json", chapitres)
    ecrire("jobs.json", jobs)
    ecrire("maitrise.json", maitrise)
    ecrire("equipement.json", equipement)
    ecrire("cesoir.json", cesoir)
    ecrire("vol.json", vol)
    ecrire("cartes.json", dict(sorted(cartes.items())))
    ecrire("guides.json", guides)
    ecrire("collections.json", collections_donnees)
    ecrire("instances.json", instances)
    ecrire("meta.json", {"patch": PATCH, "maj": MAJ, "extensions": EXTENSIONS, "essai": {"ext_max": ESSAI_EXT_MAX, "niv_max": ESSAI_NIV_MAX},
                         "vol_arr": {k: vol_arr.get(k) for k in ("id", "fr", "en", "niv", "pnj", "lieu", "x", "y", "carte", "px", "py")},
                         "compte": {"items": len(items), "quetes": sum(len(i["quetes"]) for i in items), "jobs": len(jobs),
                                    "zones": len(vol), "guides": len(guides), "instances": len(instances)}})
    print(json.dumps({"items": collections.Counter(i["cat"] for i in items), "jobs": len(jobs), "zones": len(vol),
                      "guides": len(guides), "chapitres": len(chapitres)}, ensure_ascii=False))
    for a in avert:
        print("AVERT", a)


if __name__ == "__main__":
    main()
