"""Catalogue éditorial des montures et mascottes + noms du jeu -> données du site.

Module pur : ni lecture de fichier, ni appel réseau. Les noms français viennent
des listes du cache du jeu ; le catalogue (tools/collections_catalogue.yaml) est
déjà chargé en dict.
"""
from guide_perso import norm

PALIERS = {
    1: "En suivant le jeu",
    2: "Régulier, seul",
    3: "Long ou à plusieurs",
    4: "Peu réaliste en une heure par soir",
    5: "Payant ou fermé",
}
FIABILITES = ["O", "R", "V", "M", "?"]
TYPES = {"monture": "m", "mascotte": "p"}
CLES_ENTREE = {
    "type", "en", "id", "famille", "note", "fiab", "palier", "comment", "cout", "quete", "ouvre_par",
    "marchand_en", "lieu_en", "spoiler", "places", "sans_prerequis",
}
CLES_FAMILLE = {"id", "titre", "intro", "palier", "comment", "note", "ouvre_par"}


class ErreurCatalogue(Exception):
    """Catalogue incohérent ; le message nomme l'entrée et la cause."""


def _lignes_par_nom(lignes):
    index = {}
    for ligne in lignes:
        index.setdefault(norm(ligne["en"]), []).append(ligne)
    return index


def _traduire(nom_en, table, genre, entree, avertissements):
    """Nom français unique de `nom_en`, sinon None avec un avertissement."""
    noms = table.get(norm(nom_en), [])
    if len(noms) == 1:
        return noms[0]
    cause = "absent des données du jeu" if not noms else "plusieurs noms français possibles"
    avertissements.append(f"{entree} : {genre} « {nom_en} » non affiché ({cause}).")
    return None


def _exigence(quete):
    return {"niv": quete["niv"], "ch": quete["chapitre"], "essai": quete["essai"]}


def _en_liste(valeur):
    if valeur is None:
        return []
    return [valeur] if isinstance(valeur, str) else list(valeur)


def _rechercher(nom, entree, quete, avertissements, deja):
    """Quête du jeu pour `nom`, ou None avec un avertissement (une fois par couple)."""
    trouvee = quete(nom)
    if trouvee is None and (entree, nom) not in deja:
        deja.add((entree, nom))
        avertissements.append(f"{entree} : quête « {nom} » inconnue du jeu.")
    return trouvee


def _cles_connues(element, admises, nom):
    """Une clé mal orthographiée serait ignorée en silence : on la refuse."""
    inconnues = sorted(set(element) - admises)
    if inconnues:
        raise ErreurCatalogue(f"{nom} : clé(s) inconnue(s) {', '.join(inconnues)}.")


def _verifier_cout(cout, nom):
    n = cout.get("n") if isinstance(cout, dict) else None
    monnaie = cout.get("monnaie") if isinstance(cout, dict) else None
    if (not isinstance(n, int) or isinstance(n, bool) or n <= 0
            or not isinstance(monnaie, str) or not monnaie.strip() or set(cout) != {"n", "monnaie"}):
        raise ErreurCatalogue(f"{nom} : cout mal formé ({cout!r}) ; attendu {{n: entier positif, monnaie: nom}}.")


def _ligne_du_jeu(entree, nom, index, par_id):
    candidates = index.get(norm(entree["en"]), [])
    if "id" in entree:
        ligne = par_id.get(entree["id"])
        if ligne is None or norm(ligne["en"]) != norm(entree["en"]):
            raise ErreurCatalogue(
                f"{nom} : l'id {entree['id']} ne désigne pas une ligne nommée « {entree['en']} »."
            )
        return ligne
    if not candidates:
        raise ErreurCatalogue(f"{nom} : nom anglais introuvable dans les données du jeu.")
    if len(candidates) > 1:
        ids = ", ".join(str(c["id"]) for c in candidates)
        raise ErreurCatalogue(f"{nom} : plusieurs lignes portent ce nom (id {ids}) ; préciser le champ id.")
    return candidates[0]


def construire(catalogue, montures, mascottes, lieux, pnj, quete, note_existe):
    """Renvoie `(donnees, avertissements)`. Lève `ErreurCatalogue` sur toute incohérence."""
    if not isinstance(catalogue, dict) or not catalogue.get("familles") or not catalogue.get("entrees"):
        raise ErreurCatalogue("catalogue vide, ou sans « familles » ou sans « entrees ».")
    avertissements = []
    deja = set()
    jeu = {"monture": montures, "mascotte": mascottes}
    index = {t: _lignes_par_nom(lignes) for t, lignes in jeu.items()}
    par_id = {t: {ligne["id"]: ligne for ligne in lignes} for t, lignes in jeu.items()}

    familles = {}
    for famille in catalogue.get("familles", []):
        fid = famille.get("id")
        if not fid:
            raise ErreurCatalogue(f"famille sans champ « id » (titre : {famille.get('titre')}).")
        _cles_connues(famille, CLES_FAMILLE, f"famille {fid}")
        if fid in familles:
            raise ErreurCatalogue(f"famille {fid} : identifiant en double.")
        if "palier" in famille and famille["palier"] not in PALIERS:
            raise ErreurCatalogue(f"famille {fid} : palier {famille['palier']} hors de 1 à 5.")
        if not famille.get("note") or not note_existe(famille["note"]):
            raise ErreurCatalogue(f"famille {fid} : note absente ({famille.get('note')}).")
        familles[fid] = famille

    entrees, vues = [], set()
    for entree in catalogue.get("entrees", []):
        nom = entree.get("en")
        if not nom:
            raise ErreurCatalogue(f"entrée sans champ « en » (type : {entree.get('type')}, famille : {entree.get('famille')}).")
        _cles_connues(entree, CLES_ENTREE, nom)
        if "cout" in entree:
            _verifier_cout(entree["cout"], nom)
        type_ = entree.get("type")
        if type_ not in TYPES:
            raise ErreurCatalogue(f"{nom} : type « {type_} » inconnu (monture ou mascotte).")
        famille = familles.get(entree.get("famille"))
        if famille is None:
            raise ErreurCatalogue(f"{nom} : famille « {entree.get('famille')} » inconnue.")
        if entree.get("fiab") not in FIABILITES:
            raise ErreurCatalogue(f"{nom} : fiabilité « {entree.get('fiab')} » hors de O R V M ?.")
        note = entree.get("note")
        if not note or not note_existe(note):
            raise ErreurCatalogue(f"{nom} : note absente ({note}).")

        ligne = _ligne_du_jeu(entree, nom, index[type_], par_id[type_])
        identifiant = f"c:{TYPES[type_]}{ligne['id']}"
        if identifiant in vues:
            raise ErreurCatalogue(f"{nom} : entrée en double ({identifiant}).")
        vues.add(identifiant)

        palier = entree.get("palier", famille.get("palier"))
        if palier is None:
            raise ErreurCatalogue(f"{nom} : aucun palier (ni sur l'entrée ni sur la famille).")
        if palier not in PALIERS:
            raise ErreurCatalogue(f"{nom} : palier {palier} hors de 1 à 5.")
        comment = entree.get("comment", famille.get("comment"))
        if not comment:
            raise ErreurCatalogue(f"{nom} : aucun comment (ni sur l'entrée ni sur la famille).")

        sans_prerequis = bool(entree.get("sans_prerequis", False))
        if sans_prerequis and (entree.get("quete") or entree.get("ouvre_par")):
            raise ErreurCatalogue(f"{nom} : sans_prerequis ne se cumule ni avec quete ni avec ouvre_par.")
        quetes = [
            q for q in (_rechercher(n, nom, quete, avertissements, deja) for n in _en_liste(entree.get("quete")))
            if q is not None
        ]
        exigence = None
        if quetes:
            plus_basse = min(quetes, key=lambda q: (q["niv"], q["chapitre"]))
            exigence = _exigence(plus_basse)
        else:
            ouvre_par = entree.get("ouvre_par", famille.get("ouvre_par"))
            if ouvre_par:
                ouvrante = _rechercher(ouvre_par, nom, quete, avertissements, deja)
                if ouvrante is not None:
                    exigence = _exigence(ouvrante)
            elif sans_prerequis:
                exigence = {"niv": 1, "ch": 0, "essai": True}

        marchand = lieu = None
        if entree.get("marchand_en"):
            marchand = _traduire(entree["marchand_en"], pnj, "marchand", nom, avertissements)
        if entree.get("lieu_en"):
            lieu = _traduire(entree["lieu_en"], lieux, "lieu", nom, avertissements)

        entrees.append({
            "id": identifiant, "type": type_, "fr": ligne["fr"], "en": ligne["en"],
            "famille": famille["id"], "palier": palier, "comment": comment,
            "fiab": entree["fiab"], "cout": entree.get("cout"), "marchand": marchand, "lieu": lieu,
            "quetes": quetes, "exigence": exigence, "spoiler": bool(entree.get("spoiler", False)),
            "places": entree.get("places"),
        })

    donnees = {
        "paliers": {str(n): libelle for n, libelle in PALIERS.items()},
        "familles": [
            {k: f.get(k) for k in ("id", "titre", "intro", "palier")} for f in familles.values()
        ],
        "entrees": entrees,
    }
    return donnees, avertissements
