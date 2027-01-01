"""Fiches d'instance : lecture, validation (`valider`) et assemblage (`assembler`) de `tools/instances/*.yaml`.

Une fiche décrit un donjon, un défi ou un raid (déblocage, trajet, boss et passages,
phases de combat, consignes par rôle et, en alliance, par équipe). Le format et les règles sont dans `tools/instances/README.md`.
Rien ici ne lit le réseau ni `data/`.
"""
import re
from pathlib import Path

import yaml

from cartes import COTE_MIN, nom_fichier, nom_recadrage
from kb_check import anchors_of

DIFFICULTES = ("normal", "brutal", "extreme", "irreel", "sadique")
DIFFICILES = {"extreme", "irreel", "sadique"}
ROLES = ("tank", "soin", "dps")
EQUIPES = ("A", "B", "C")   # les trois équipes d'un raid en alliance
COURT_MAX = 40       # caractères d'une consigne courte
COURT_EQUIPE_MAX = 30   # caractères d'une consigne courte d'équipe : trois lignes de plus dans la vignette
VIGNETTES_MAX = 8    # phases d'une liste (boss ou partie)

TYPES = ("donjon", "defi", "raid")
FIABILITES = ("O", "R", "V", "M", "?")
FORMES = {
    "cercle": ("x", "y", "r"),
    "cone": ("x", "y", "angle", "ouverture", "rayon"),
    "bande": ("x1", "y1", "x2", "y2", "largeur"),
    "anneau": ("x", "y", "r_int", "r_ext"),
}


def chemins_fiches(dossier: Path) -> list[Path]:
    return sorted(Path(dossier).glob("*.yaml"))


def lire(chemin: Path) -> dict:
    try:
        return yaml.safe_load(Path(chemin).read_text(encoding="utf-8"))
    except yaml.YAMLError as e:
        raise ValueError(f"{chemin} : YAML invalide ({e})") from e


def ancres_des_sources(racine: Path):
    """Dit si `sources/<fichier>.md#<ancre>` existe sous `racine`."""
    racine = Path(racine)

    def existe(source: str) -> bool:
        if not isinstance(source, str) or "#" not in source:
            return False
        fichier, ancre = source.split("#", 1)
        if not fichier.startswith("sources/") or ".." in fichier.split("/") or not fichier.endswith(".md"):
            return False
        chemin = racine / fichier
        return chemin.is_file() and ancre in anchors_of(str(chemin))

    return existe


def phases_de(boss: dict) -> list[list[str]]:
    if "parties" in boss:
        return [list(p.get("phases") or []) for p in boss["parties"]]
    return [list(boss.get("phases") or [])]


def _nombre(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _entier(v):
    return isinstance(v, int) and not isinstance(v, bool)


def _texte(v):
    return isinstance(v, str) and v.strip() != ""


def _carte(v, ou, champ, err):
    """Identifiant de carte (« w1d1/03 ») : la carte d'un étage, à la place de celle que le jeu donne à la mission."""
    try:
        nom_fichier(v)
    except (TypeError, ValueError):
        err.append(f"{ou} : {champ} {v!r} n'est pas un identifiant de carte (forme « w1d1/03 »)")


def _meme_territoire(carte, reference):
    return bool(reference) and carte.split("/")[0] == reference.split("/")[0]


def _pourcent(v, ou, champ, err):
    if not _nombre(v):
        err.append(f"{ou} : {champ} doit être un nombre, pas {v!r}")
    elif not 0 <= v <= 100:
        err.append(f"{ou} : {champ} = {v} hors du cadre (0 à 100)")


def _point(v, ou, champ, err):
    if not (isinstance(v, (list, tuple)) and len(v) == 2):
        err.append(f"{ou} : {champ} doit être [x, y], pas {v!r}")
        return
    _pourcent(v[0], ou, f"{champ} x", err)
    _pourcent(v[1], ou, f"{champ} y", err)


def _fiab_source(d, ou, ancre_existe, err):
    if d.get("fiab") not in FIABILITES:
        err.append(f"{ou} : fiab {d.get('fiab')!r} refusée (admises : {', '.join(FIABILITES)})")
    source = d.get("source")
    if not _texte(source):
        err.append(f"{ou} : source manquante")
    elif not ancre_existe(source):
        err.append(f"{ou} : source introuvable : {source}")


def _consignes(c, ou, err):
    if not isinstance(c, dict) or not c:
        err.append(f"{ou} : consignes manquantes")
        return
    if "tous" in c:
        attendu = {"tous"}
        if set(c) != attendu:
            err.append(f"{ou} : consignes « tous » ne se mêle pas aux rôles ({', '.join(sorted(set(c) - attendu))})")
    else:
        for r in ROLES:
            if r not in c:
                err.append(f"{ou} : consignes : rôle {r} manquant")
        for k in set(c) - set(ROLES):
            err.append(f"{ou} : consignes : clé {k!r} inconnue")
    for k, v in c.items():
        if k != "tous" and k not in ROLES:
            continue
        lieu = f"{ou} : consignes {k}"
        if not isinstance(v, dict) or not _texte(v.get("long")) or not _texte(v.get("court")):
            err.append(f"{lieu} : « long » et « court » sont obligatoires")
        elif len(v["court"]) > COURT_MAX:
            err.append(f"{lieu} : « court » dépasse {COURT_MAX} caractères ({len(v['court'])})")


def _equipes(e, ou, err):
    """Consignes par équipe d'une phase (raid en alliance) : A, B et C, chacune {long, court}."""
    if not isinstance(e, dict) or not e:
        err.append(f"{ou} : equipes doit être un dictionnaire {{A, B, C}}")
        return
    for k in EQUIPES:
        if k not in e:
            err.append(f"{ou} : equipes : équipe {k} manquante")
    for k in e:
        if k not in EQUIPES:
            err.append(f"{ou} : equipes : équipe {k!r} inconnue (admises : {', '.join(EQUIPES)})")
    for k in EQUIPES:
        if k not in e:
            continue
        v, lieu = e[k], f"{ou} : equipes {k}"
        if not isinstance(v, dict) or not _texte(v.get("long")) or not _texte(v.get("court")):
            err.append(f"{lieu} : « long » et « court » sont obligatoires")
        elif len(v["court"]) > COURT_EQUIPE_MAX:
            err.append(f"{lieu} : « court » dépasse {COURT_EQUIPE_MAX} caractères ({len(v['court'])})")


def _schema(s, ou, err):
    if not isinstance(s, dict):
        err.append(f"{ou} : schema doit être un dictionnaire")
        return
    if "boss" in s:
        b = s["boss"]
        if isinstance(b, dict):
            _pourcent(b.get("x"), ou, "schema boss x", err)
            _pourcent(b.get("y"), ou, "schema boss y", err)
        else:
            err.append(f"{ou} : schema boss doit être {{x, y}}")
    for i, d in enumerate(s.get("dangers") or []):
        forme = d.get("forme") if isinstance(d, dict) else None
        if forme not in FORMES:
            err.append(f"{ou} : danger {i + 1} : forme {forme!r} inconnue (admises : {', '.join(FORMES)})")
            continue
        for champ in FORMES[forme]:
            if champ not in d:
                err.append(f"{ou} : danger {i + 1} ({forme}) : champ {champ} manquant")
            elif champ in ("angle", "ouverture"):
                if not _nombre(d[champ]):
                    err.append(f"{ou} : danger {i + 1} ({forme}) : {champ} doit être un nombre")
            else:
                _pourcent(d[champ], ou, f"danger {i + 1} {champ}", err)
    for i, z in enumerate(s.get("surs") or []):
        if not isinstance(z, dict):
            err.append(f"{ou} : sûr {i + 1} doit être {{x, y, r}}")
            continue
        for champ in ("x", "y", "r"):
            _pourcent(z.get(champ), ou, f"sûr {i + 1} {champ}", err)
    for i, o in enumerate(s.get("objets") or []):
        if not isinstance(o, dict):
            err.append(f"{ou} : objet {i + 1} doit être {{x, y, etiquette}}")
            continue
        _pourcent(o.get("x"), ou, f"objet {i + 1} x", err)
        _pourcent(o.get("y"), ou, f"objet {i + 1} y", err)
        if not _texte(o.get("etiquette")):
            err.append(f"{ou} : objet {i + 1} : etiquette manquante")
    for i, f in enumerate(s.get("fleches") or []):
        if not (isinstance(f, (list, tuple)) and len(f) == 4):
            err.append(f"{ou} : flèche {i + 1} doit être [x1, y1, x2, y2]")
            continue
        for n, v in zip(("x1", "y1", "x2", "y2"), f):
            _pourcent(v, ou, f"flèche {i + 1} {n}", err)
    roles = s.get("roles") or {}
    if not isinstance(roles, dict):
        err.append(f"{ou} : roles doit être un dictionnaire")
        roles = {}
    for r, pts in roles.items():
        if r not in ROLES:
            err.append(f"{ou} : roles : rôle {r!r} inconnu")
        elif not isinstance(pts, list):
            err.append(f"{ou} : roles {r} doit être une liste de [x, y]")
        else:
            for p in pts:
                _point(p, ou, f"roles {r}", err)
    equipes = s.get("equipes", {})
    if not isinstance(equipes, dict):
        err.append(f"{ou} : schema equipes doit être un dictionnaire")
        equipes = {}
    for e, pts in equipes.items():
        if e not in EQUIPES:
            err.append(f"{ou} : schema equipes : équipe {e!r} inconnue (admises : {', '.join(EQUIPES)})")
        elif not isinstance(pts, list):
            err.append(f"{ou} : schema equipes {e} doit être une liste de [x, y]")
        else:
            for p in pts:
                _point(p, ou, f"schema equipes {e}", err)


def _phase(p, ou, ancre_existe, err):
    if not isinstance(p, dict):
        err.append(f"{ou} : doit être un dictionnaire")
        return
    for champ in ("titre", "quand"):
        if not _texte(p.get(champ)):
            err.append(f"{ou} : {champ} manquant")
    _fiab_source(p, ou, ancre_existe, err)
    if "schema" in p:
        _schema(p["schema"], ou, err)
    _consignes(p.get("consignes"), ou, err)
    if "equipes" in p:
        _equipes(p["equipes"], ou, err)


def _etape(e, ou, ancre_existe, err):
    if not isinstance(e, dict) or ("quete" in e) == ("texte" in e):
        err.append(f"{ou} : une étape est soit {{quete}} soit {{texte, fiab, source}}")
    elif "quete" in e:
        if not _entier(e["quete"]):
            err.append(f"{ou} : quete doit être un entier (row_id), pas {e['quete']!r}")
    else:
        if not _texte(e["texte"]):
            err.append(f"{ou} : texte vide")
        _fiab_source(e, ou, ancre_existe, err)


def _trajet(t, ou, ancre_existe, err):
    if not isinstance(t, dict):
        err.append(f"{ou} : trajet doit être un dictionnaire")
        return 0
    pts = t.get("points")
    if not isinstance(pts, list) or not pts:
        err.append(f"{ou} : trajet : points manquants")
        pts = []
    for p in pts:
        _point(p, ou, "trajet point", err)
    c = t.get("consignes") or {}
    if not isinstance(c, dict):
        err.append(f"{ou} : trajet : consignes doit être un dictionnaire")
    else:
        for k, v in c.items():
            if k not in ROLES + ("tous",):
                err.append(f"{ou} : trajet : consignes : clé {k!r} inconnue")
            elif not _texte(v):
                err.append(f"{ou} : trajet : consignes {k} vide")
    _fiab_source(t, f"{ou} / trajet", ancre_existe, err)
    return len(pts)


def _liste_phases(liste, ou, phases, cites, err, parties):
    if not isinstance(liste, list) or not liste:
        err.append(f"{ou} : liste de phases vide ou invalide")
        return
    if len(liste) > VIGNETTES_MAX:
        err.append(
            f"{ou} : {len(liste)} phases, {VIGNETTES_MAX} au plus"
            + ("" if parties else " : découper en `parties`")
        )
    for pid in liste:
        if not _texte(pid):
            err.append(f"{ou} : identifiant de phase {pid!r} invalide (texte attendu)")
            continue
        cites.add(pid)
        if pid not in phases:
            err.append(f"{ou} : phase {pid} citée mais non définie")


def _boss(b, ou_diff, nb_points, phases, cites, ancre_existe, err):
    if not isinstance(b, dict):
        err.append(f"{ou_diff} : un boss doit être un dictionnaire")
        return None
    bid = b.get("id")
    ou = f"{ou_diff} / boss {bid}"
    if not _texte(bid):
        err.append(f"{ou_diff} : boss sans id (texte attendu, pas {bid!r})")
        bid = None
    for champ in ("passage", "revelateur"):
        if champ in b and not isinstance(b[champ], bool):
            err.append(f"{ou} : {champ} doit être un booléen")
    nom = b.get("nom")
    if not (isinstance(nom, dict) and _texte(nom.get("fr")) and _texte(nom.get("en"))):
        err.append(f"{ou} : nom {{fr, en}} manquant")
    elif b.get("revelateur") is True and nom["fr"].lower() in ("boss", "le boss"):
        err.append(f"{ou} : revelateur : « {nom['fr']} » n'est pas un nom à masquer")
    s = b.get("salle")
    if "salle" in b and not isinstance(s, dict):
        err.append(f"{ou} : salle doit être {{x, y, cote}}")
    elif isinstance(s, dict):
        _pourcent(s.get("x"), ou, "salle x", err)
        _pourcent(s.get("y"), ou, "salle y", err)
        cote = s.get("cote")
        if not _nombre(cote):
            err.append(f"{ou} : salle cote doit être un nombre")
        elif cote < COTE_MIN:
            err.append(f"{ou} : salle cote = {cote}, {COTE_MIN} au moins")
        elif cote > 100:
            err.append(f"{ou} : salle cote = {cote} hors du cadre (100 au plus)")
        elif _nombre(s.get("x")) and _nombre(s.get("y")):
            moitie = cote / 2
            if min(s["x"], s["y"]) - moitie < 0 or max(s["x"], s["y"]) + moitie > 100:
                err.append(f"{ou} : salle (x {s['x']}, y {s['y']}, cote {cote}) sort de l'image : "
                           "x et y doivent rester à cote/2 au moins des bords")
        if "carte" in s:
            _carte(s["carte"], ou, "salle carte", err)
    if "point" in b:
        p = b["point"]
        if not _entier(p) or not 0 <= p < nb_points:
            err.append(f"{ou} : point {p!r} hors du trajet ({nb_points} points)")
    if ("phases" in b) == ("parties" in b):
        err.append(f"{ou} : `phases` ou `parties`, l'un des deux et pas les deux")
    elif "phases" in b:
        _liste_phases(b["phases"], ou, phases, cites, err, parties=False)
    else:
        if not isinstance(b["parties"], list) or not b["parties"]:
            err.append(f"{ou} : parties vide")
        else:
            for i, part in enumerate(b["parties"]):
                lieu = f"{ou} partie {i + 1}"
                if not isinstance(part, dict) or not _texte(part.get("titre")):
                    err.append(f"{lieu} : titre manquant")
                _liste_phases(part.get("phases") if isinstance(part, dict) else None,
                              lieu, phases, cites, err, parties=True)
    return bid


def _difficulte(nom, d, phases, cites, ancre_existe, err):
    if not isinstance(d, dict):
        err.append(f"{nom} : doit être un dictionnaire")
        return
    if not _entier(d.get("mission")):
        err.append(f"{nom} : mission doit être un entier (row_id de ContentFinderCondition)")
    for champ in ("renforts", "autre_instance"):
        if champ in d and not isinstance(d[champ], bool):
            err.append(f"{nom} : {champ} doit être un booléen")
    if "carte" in d:
        _carte(d["carte"], nom, "carte", err)
    etapes = d.get("deblocage", [])
    if not isinstance(etapes, list):
        err.append(f"{nom} : deblocage doit être une liste")
        etapes = []
    for i, e in enumerate(etapes):
        _etape(e, f"{nom} / deblocage {i + 1}", ancre_existe, err)
    nb_points = _trajet(d["trajet"], f"{nom}", ancre_existe, err) if "trajet" in d else 0
    boss = d.get("boss")
    if not isinstance(boss, list) or not boss:
        err.append(f"{nom} : boss manquants")
        return
    ids = set()
    for b in boss:
        bid = _boss(b, nom, nb_points, phases, cites, ancre_existe, err)
        if bid is None:
            continue
        if bid in ids:
            err.append(f"{nom} : boss {bid} en double")
        ids.add(bid)


def valider(fiche: dict, nom: str, ancre_existe) -> list[str]:
    err: list[str] = []
    if not isinstance(fiche, dict):
        return [f"{nom} : la fiche doit être un dictionnaire"]
    for champ in ("brouillon", "titre_revelateur"):
        if champ in fiche and not isinstance(fiche[champ], bool):
            err.append(f"{champ} doit être un booléen")
    if fiche.get("slug") != nom:
        err.append(f"slug {fiche.get('slug')!r} différent du nom du fichier {nom!r}")
    if fiche.get("type") not in TYPES:
        err.append(f"type {fiche.get('type')!r} refusé (admis : {', '.join(TYPES)})")
    for champ in ("patch", "maj"):
        if not fiche.get(champ):
            err.append(f"{champ} manquant")
    phases = fiche.get("phases") or {}
    if not isinstance(phases, dict):
        err.append("phases doit être un dictionnaire")
        phases = {}
    cites: set = set()
    diffs = fiche.get("difficultes")
    if not isinstance(diffs, dict) or not diffs:
        err.append("difficultes manquantes")
        diffs = {}
    for k, d in diffs.items():
        if k not in DIFFICULTES:
            err.append(f"difficulté {k!r} inconnue (admises : {', '.join(DIFFICULTES)})")
        _difficulte(str(k), d, phases, cites, ancre_existe, err)
    for pid, p in phases.items():
        _phase(p, f"phase {pid}", ancre_existe, err)
        if pid not in cites:
            err.append(f"phase {pid} : phase orpheline, aucun boss ne la cite")
    return err


def _phases_exportees(liste, phases, premiere, propre_ici):
    return [{"id": pid, "titre": phases[pid]["titre"], "quand": phases[pid]["quand"], "fiab": phases[pid]["fiab"],
             "propre": propre_ici and pid not in premiere,
             "schema": phases[pid].get("schema"), "consignes": phases[pid]["consignes"],
             "equipes": phases[pid].get("equipes")} for pid in liste]


def _textes(v, ou=()):
    """Textes affichés d'une fiche, avec leur endroit : ni identifiants, ni sources, ni noms de boss."""
    if isinstance(v, str):
        yield " / ".join(ou), v
    elif isinstance(v, dict):
        for k, w in v.items():
            if k not in ("id", "source", "fiab", "nom", "carte", "forme"):
                yield from _textes(w, ou + (str(k),))
    elif isinstance(v, list):
        for i, w in enumerate(v):
            yield from _textes(w, ou + (w["id"] if isinstance(w, dict) and "id" in w else str(i + 1),))


def _noms_en_abrege(fiche, noms):
    """Avertit quand un texte de la fiche cite un mot d'un nom révélateur sans le nom entier.

    Le site ne masque que le nom entier (site/src/lib/noms.ts) : « Éternelle » seul resterait lisible.
    """
    def droit(t):
        return re.sub(r"\s+", " ", re.sub("[–—]", "-", t.replace("’", "'")))

    noms = sorted({re.sub(r"^(l'|les? |la |the )", "", re.sub(r"\s*\([^)]*\)$", "", droit(n)), flags=re.I) for n in noms},
                  key=len, reverse=True)
    mots = {m for n in noms for m in re.findall(r"\w{3,}", n) if m[0].isupper()} - {"Les", "Des", "The"}
    mots |= {n.lower() for n in noms if " " not in n}   # un seul mot : le site n'en masque pas la forme sans majuscule
    textes = [(f"phase {pid} / {ou}", t) for pid, p in (fiche.get("phases") or {}).items() for ou, t in _textes(p)]
    textes += list(_textes(fiche["difficultes"]))
    for ou, t in textes:
        t = droit(t)
        for n in noms:
            initiale = f"[{n[0].lower()}{n[0].upper()}]" if " " in n or n[0].islower() else re.escape(n[0])
            t = re.sub(rf"(?<!\w){initiale}{re.escape(n[1:])}(?!\w)", " ", t)
        for m in dict.fromkeys(re.findall(r"\w+", t)):
            if m in mots:
                yield f"{ou} : « {m} » vient d'un nom marqué révélateur et resterait lisible"


def assembler(fiche, missions, quete, coche, epopee, ouvrant=None):
    """Joint une fiche validée aux données du jeu : l'instance pour le site et des avertissements.

    `missions` : mission (row_id) -> enregistrement de missions.json ; `quete(id)` : quête prête à afficher
    ou None, avec `epopee` = son chapitre si c'est une quête d'épopée ; `coche(id_quete)` : coche du parcours
    ou None ; `epopee(contenu)` : chapitre de la quête d'épopée qui exige cette mission ; `ouvrant(contenu)`
    (facultatif) : quêtes du jeu `{id, fr}` qui ouvrent cette mission. `ouverture.epopee` garde le plus grand
    des chapitres venus d'`epopee` et des quêtes d'épopée du déblocage. Rend `(None, avertissements)` si aucune difficulté n'est connue du jeu.
    """
    avert: list[str] = []
    phases = fiche.get("phases") or {}
    premiere: set = set()
    difficultes = []
    for cle, d in fiche["difficultes"].items():
        m = missions.get(d["mission"])
        if m is None:
            avert.append(f"{cle} : mission {d['mission']} inconnue du jeu, difficulté omise")
            continue
        if not difficultes:
            ext = m["ext"]
            premiere = {pid for b in d["boss"] for liste in phases_de(b) for pid in liste}
        propre_ici = bool(difficultes) and not d.get("autre_instance", False)
        etapes, nb_quetes, derniere_coche, chapitre = [], 0, None, 0
        chap_epopee = epopee(m["contenu"])
        for e in d.get("deblocage", []):
            if "texte" in e:
                etapes.append({"texte": e["texte"], "fiab": e["fiab"]})
                continue
            q = quete(e["quete"])
            if q is None:
                avert.append(f"{cle} : quête {e['quete']} inconnue du jeu")
                continue
            nb_quetes += 1
            etapes.append({"quete": q})
            chapitre = max(chapitre, q.get("chapitre") or 0)
            if q.get("epopee"):
                chap_epopee = max(chap_epopee or 0, q["epopee"])
            derniere_coche = coche(e["quete"]) or derniere_coche
        listees = {e["quete"] for e in d.get("deblocage", []) if "quete" in e}
        for o in (ouvrant(m["contenu"]) if ouvrant else []):
            if o["id"] not in listees:
                avert.append(f"{cle} : la quête {o['id']} ({o['fr']}) ouvre la mission « {m['fr']} » "
                             "mais n'est pas dans le déblocage")
        trajet = d.get("trajet")
        carte = m["carte"]
        if "carte" in d:
            if _meme_territoire(d["carte"], m["carte"]):
                carte = d["carte"]
            else:
                avert.append(f"{cle} : carte {d['carte']} d'un autre territoire que celle du jeu "
                             f"({m['carte'] or 'aucune'}), ignorée")
        equipes = m.get("equipes") or 1
        if equipes < 2:
            for pid in dict.fromkeys(pid for b in d["boss"] for liste in phases_de(b) for pid in liste):
                if "equipes" in phases[pid] or (phases[pid].get("schema") or {}).get("equipes"):
                    avert.append(f"{cle} : la phase {pid} parle d'équipes (A, B, C), mais la mission "
                                 f"« {m['fr']} » n'en a qu'une d'après le jeu")
        boss = []
        for b in d["boss"]:
            s = b.get("salle")
            carte_salle = carte
            if s and "carte" in s:
                if _meme_territoire(s["carte"], m["carte"]):
                    carte_salle = s["carte"]
                else:
                    avert.append(f"{cle} / boss {b['id']} : carte de salle {s['carte']} d'un autre territoire "
                                 f"que celle du jeu ({m['carte'] or 'aucune'}), ignorée")
            salle = ({"carte": carte_salle, "x": s["x"], "y": s["y"], "cote": s["cote"],
                      "fichier": "salles/" + nom_recadrage(carte_salle, s) if carte_salle else None} if s else None)
            parties = ([{"titre": p.get("titre"), "phases": p["phases"]} for p in b["parties"]]
                       if "parties" in b else [{"titre": None, "phases": b["phases"]}])
            boss.append({"id": b["id"], "nom": b["nom"], "passage": bool(b.get("passage", False)),
                         "revelateur": bool(b.get("revelateur", False)),
                         "point": b.get("point"), "salle": salle,
                         "parties": [{"titre": p["titre"],
                                      "phases": _phases_exportees(p["phases"], phases, premiere, propre_ici)}
                                     for p in parties]})
        difficultes.append({
            "cle": cle, "difficile": cle in DIFFICILES, "autre_instance": bool(d.get("autre_instance", False)),
            "renforts": bool(d.get("renforts", False)), "nom": {"fr": m["fr"], "en": m["en"]},
            "niv": m["niv"], "niv_sync": m["niv_sync"], "il": m["il"], "joueurs": m["joueurs"], "equipes": equipes,
            "carte": carte,
            "ouverture": {"niv": m["niv"], "chapitre": max(chapitre, chap_epopee or 0), "epopee": chap_epopee,
                          "coche": derniere_coche, "quetes": nb_quetes},
            "deblocage": etapes,
            "trajet": ({"points": trajet["points"], "consignes": trajet.get("consignes") or {},
                        "fiab": trajet["fiab"]} if trajet else None),
            "boss": boss,
        })
    if not difficultes:
        return None, avert
    t = difficultes[0]
    titre_revelateur = bool(fiche.get("titre_revelateur", False))
    reveles = [b["nom"] for d in difficultes for b in d["boss"] if b["revelateur"]]
    reveles += [d["nom"] for d in difficultes] if titre_revelateur else []
    avert.extend(_noms_en_abrege(fiche, [n[langue] for n in reveles for langue in ("fr", "en") if n[langue]]))
    return ({"slug": fiche["slug"], "type": fiche["type"], "nom": t["nom"], "titre_revelateur": titre_revelateur, "ext": ext, "niv": t["niv"],
             "patch": fiche["patch"], "maj": str(fiche["maj"]), "difficultes": difficultes}, avert)
