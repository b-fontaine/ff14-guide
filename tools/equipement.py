"""Rubrique Équipement : calculs, validation du fichier éditorial, contenu du site.

Les calculs (paliers de vivacité, effet des points) ne lisent rien : leurs
valeurs par défaut sont celles du niveau 100 (voir l'annexe de la conception
de la rubrique). `charger` lit tools/equipement.yaml ; `construire` lit les
notes de la base qu'il cite, les valide et produit le contenu d'equipement.json.
Aucun appel réseau. Le format du fichier éditorial est décrit en tête de
tools/equipement.yaml.
"""
import re
from datetime import date
from pathlib import Path

# Niveau 100 : valeur minimale d'une statistique secondaire, diviseur de niveau.
SUB_NIVEAU_100 = 420
DIV_NIVEAU_100 = 2780
# Délai de base entre deux actions, en millisecondes, et bornes des paliers.
BASE_MS = 2500
DELAI_PLUS_LENT = 2.50
DELAI_PLUS_RAPIDE = 2.40
POINTS_PAR_DEFAUT = 54

# Coefficient k de chaque statistique ; chaque marche vaut 0,1 point de pourcentage.
COEFFICIENTS = {
    "critique": 200,
    "coup-direct": 550,
    "determination": 130,
    "tenacite": 100,
}


def _delai(points: int, sub: int, div: int, base_ms: int) -> float:
    """Délai entre deux actions (en secondes) pour un nombre de points de vivacité."""
    f = 1000 + 130 * (points - sub) // div
    return ((2000 - f) * base_ms // 1000) // 10 / 100


def marches_vivacite(
    sub: int = SUB_NIVEAU_100,
    div: int = DIV_NIVEAU_100,
    base_ms: int = BASE_MS,
    plus_lent: float = DELAI_PLUS_LENT,
    plus_rapide: float = DELAI_PLUS_RAPIDE,
) -> list[dict]:
    """Un palier par centième de seconde, du plus lent au plus rapide.

    `seuil` est le premier nombre de points qui donne ce délai.
    """
    marches = []
    vus = set()
    points = sub
    while True:
        delai = _delai(points, sub, div, base_ms)
        if delai < plus_rapide:
            break
        if delai <= plus_lent and delai not in vus:
            vus.add(delai)
            marches.append({"delai": delai, "seuil": points})
        points += 1
    return marches


def effet_points(
    stat: str,
    points: int = POINTS_PAR_DEFAUT,
    sub: int = SUB_NIVEAU_100,
    div: int = DIV_NIVEAU_100,
) -> tuple[float, float]:
    """Écart minimal et maximal, en points de pourcentage, gagné avec `points`.

    Le nombre de marches gagnées est ⌊k × points / div⌋, ou ce nombre plus un
    selon l'endroit où l'on part ; chaque marche vaut 0,1 point. `sub` ne change
    pas ce nombre : il est accepté pour rester symétrique avec les formules.
    """
    if stat not in COEFFICIENTS:
        raise ValueError(f"statistique inconnue : {stat!r}")
    marches = COEFFICIENTS[stat] * points // div
    return round(marches / 10, 1), round((marches + 1) / 10, 1)


def pas_critique(div: int = DIV_NIVEAU_100) -> str:
    """Nombre de points d'une marche de Critique (0,1 %), en clair : « 13 ou 14 » au niveau 100."""
    k = COEFFICIENTS["critique"]
    bas, haut = div // k, -(-div // k)
    return str(bas) if bas == haut else f"{bas} ou {haut}"


# --- Fichier éditorial : validation et construction ---------------------------

ETIQUETTES_FIABLES = {"O", "R", "V"}
MOTS_INTERDITS = ["GCD", "BiS", "overmeld", "cap"]
_ETIQUETTE = re.compile(r"\[(O|R|V|M|\?)\]")
_LISTE = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+")
_ESPACES = re.compile(r"\s+")
_SEPARATEUR_TABLEAU = re.compile(r"^\s*\|[\s:|-]+$")


class ErreurEquipement(Exception):
    """Fichier éditorial incohérent ; le message nomme l'entrée fautive et la cause."""


def charger(chemin: Path) -> dict:
    import yaml

    return yaml.safe_load(Path(chemin).read_text(encoding="utf-8")) or {}


def _refuser(lieu, cause):
    raise ErreurEquipement(f"{lieu} : {cause}")


def _normaliser(texte):
    """Sans emphase markdown ni accent grave, apostrophes et espaces unifiées."""
    texte = texte.replace("’", "'").replace("*", "").replace("`", "")
    return _ESPACES.sub(" ", texte.replace(" ", " ").replace(" ", " ")).strip()


def _cle_nom(nom):
    return _normaliser(nom).lower()


def _unites(corps):
    """Paragraphes et lignes de liste du corps d'une note, avec l'étiquette du titre qui les couvre.

    Une ligne de liste est une unité, une ligne de tableau aussi (sans ses barres
    de bord ; la ligne de tirets est ignorée) ; des lignes ordinaires consécutives
    forment un paragraphe ; un titre (`#`) termine l'unité en cours et fixe l'étiquette
    de repli des unités qui le suivent (« ## Paliers `[R]` »).
    """
    unites, courant, titre = [], [], None

    def fermer():
        if courant:
            unites.append((_normaliser(" ".join(courant)), titre))
            courant.clear()

    for ligne in corps.splitlines():
        if not ligne.strip():
            fermer()
        elif ligne.lstrip().startswith("#"):
            fermer()
            etiquettes = _ETIQUETTE.findall(ligne)
            titre = etiquettes[-1] if etiquettes else None
        elif ligne.lstrip().startswith("|"):
            fermer()
            if not _SEPARATEUR_TABLEAU.match(ligne):
                unites.append((_normaliser(ligne.strip().strip("|")), titre))
        elif _LISTE.match(ligne):
            fermer()
            unites.append((_normaliser(_LISTE.sub("", ligne)), titre))
        else:
            courant.append(ligne)
    fermer()
    return unites


# Du plus fiable au moins fiable : l'étiquette retenue pour un extrait est la pire de celles qui le régissent.
_RANG_ETIQUETTE = {"O": 0, "R": 1, "V": 1, "M": 2, "?": 3}


def _etiquette_de(unite, titre, extrait):
    """Étiquette qui régit `extrait` dans l'unité, ou None si l'extrait n'y est pas.

    Pour chaque occurrence de l'extrait sont prises en compte, quand elles
    existent, la dernière étiquette qui la précède (« Palier de vitesse `[R]`
    (…) : 2,50 s »), la première qui la suit (« 2,50 s, déduction `[M]` ») et
    celles qu'elle contient ; sans aucune d'elles, celle du titre de section.
    On retient la moins fiable de toutes les occurrences.
    """
    marques = list(_ETIQUETTE.finditer(unite))
    trouvees = []
    debut = unite.find(extrait)
    while debut >= 0:
        fin = debut + len(extrait)
        avant = [m.group(1) for m in marques if m.end() <= debut]
        apres = [m.group(1) for m in marques if m.start() >= fin]
        dedans = [m.group(1) for m in marques if m.end() > debut and m.start() < fin]
        trouvees += (avant[-1:] + apres[:1] + dedans) or [titre or "?"]
        debut = unite.find(extrait, debut + 1)
    return _pire(trouvees) if trouvees else None


def _pire(etiquettes):
    return max(etiquettes, key=_RANG_ETIQUETTE.__getitem__)


class _Base:
    """Notes de la base lues à la demande ; retient la date de péremption de chaque note citée."""

    def __init__(self, kb):
        self.kb = Path(kb)
        self.notes = {}
        self.citees = set()

    def note(self, lieu, ident):
        if ident not in self.notes:
            import yaml

            if not isinstance(ident, str):
                _refuser(lieu, f"identifiant de note mal formé : {ident!r}")
            chemin = self.kb.joinpath(*ident.split(".")).with_suffix(".md")
            if not chemin.is_file():
                _refuser(lieu, f"note inconnue « {ident} » (cherchée en {chemin})")
            texte = chemin.read_text(encoding="utf-8")
            entete, corps = {}, texte
            if texte.startswith("---"):
                _, brut, corps = texte.split("---", 2)
                entete = yaml.safe_load(brut) or {}
            self.notes[ident] = (entete, _unites(corps))
        self.citees.add(ident)
        return self.notes[ident]

    def perime_apres(self):
        dates = [str(self.notes[i][0]["perime_apres"]) for i in self.citees
                 if self.notes[i][0].get("perime_apres")]
        return min(dates) if dates else None


def _sources(lieu, entree, obligatoire):
    source = entree.get("source")
    if source is None:
        if obligatoire:
            _refuser(lieu, "champ source manquant (attendu : {note: <id>, extrait: \"…\"})")
        return []
    sources = source if isinstance(source, list) else [source]
    for s in sources:
        if not isinstance(s, dict) or not s.get("note") or not s.get("extrait"):
            _refuser(lieu, "source mal formée (attendu : {note: <id>, extrait: \"…\"})")
    return sources


def _verifier(base, lieu, entree, obligatoire=True):
    """Vérifie les sources de l'entrée ; rend les étiquettes qui régissent ses extraits.

    Un extrait introuvable est refusé. Un extrait régi par `[M]` ou `[?]`, à
    l'un quelconque des endroits où il paraît, n'est accepté que si l'entrée
    porte `a_relire: true`.
    """
    etiquettes = []
    for s in _sources(lieu, entree, obligatoire):
        _, unites = base.note(lieu, s["note"])
        extrait = _normaliser(s["extrait"])
        trouvees = [e for u, t in unites if (e := _etiquette_de(u, t, extrait))]
        if not trouvees:
            _refuser(lieu, f"extrait introuvable dans {s['note']} : « {s['extrait']} »")
        # Un extrait présent à plusieurs endroits de la note prend la pire de leurs étiquettes.
        etiquette = _pire(trouvees)
        if etiquette not in ETIQUETTES_FIABLES and not entree.get("a_relire"):
            _refuser(
                lieu,
                f"extrait étiqueté [{etiquette}] dans {s['note']} : « {s['extrait']} » "
                "(attendu [O], [R] ou [V], sinon a_relire: true)",
            )
        etiquettes.append(etiquette)
    return etiquettes


def _sans_a_relire(lieu, entree):
    """Bloc que la page n'affiche pas « À relire » : il doit être sourcé sur du fiable."""
    if entree.get("a_relire"):
        _refuser(lieu, "a_relire refusé ici : la page ne peut pas l'afficher ; sourcer sur du fiable ou retirer le bloc")


def _texte_source(base, lieu, bloc):
    """Bloc de texte que la page affiche sans « À relire » : source fiable obligatoire."""
    if not isinstance(bloc, dict) or not bloc.get("texte"):
        _refuser(lieu, "texte manquant (attendu : {texte: \"…\", source: {note, extrait}})")
    _sans_a_relire(lieu, bloc)
    _verifier(base, lieu, bloc)
    return bloc["texte"].replace("{pas_critique}", pas_critique())


def _textes(valeur, lieu):
    """Refuse partout les mots de jargon que la rubrique ne doit pas écrire."""
    if isinstance(valeur, str):
        for mot in MOTS_INTERDITS:
            if re.search(rf"\b{mot}\b", valeur, flags=re.IGNORECASE):
                _refuser(lieu, f"mot interdit « {mot} » dans « {valeur} »")
    elif isinstance(valeur, dict):
        for cle, v in valeur.items():
            _textes(v, f"{lieu} / {cle}")
    elif isinstance(valeur, list):
        for i, v in enumerate(valeur):
            _textes(v, f"{lieu}[{i}]")


def _nom_connu(lieu, nom, connus, genre):
    if _cle_nom(nom or "") not in connus:
        _refuser(lieu, f"{genre} absent des données du jeu : « {nom} »")
    return nom


def _secondes(delai):
    return f"{delai:.2f}".replace(".", ",") + " s"


def _milliers(n):
    return f"{n:,}".replace(",", " ")


VITESSE_PAR_DEFAUT = "Vivacité"


def _texte_points(lieu, paliers, table, recoupe, texte, vitesse=VITESSE_PAR_DEFAUT):
    """Phrase « points » d'une fiche de job, écrite d'après la table des marches.

    Sans palier (le guide n'en donne pas), la phrase vient du fichier, sans chiffre.
    """
    if not paliers:
        if not texte:
            _refuser(lieu, "paliers.texte manquant : sans délai visé, la phrase vient du fichier")
        if re.search(r"\d", texte):
            _refuser(lieu, f"paliers.texte ne doit contenir aucun nombre : « {texte} »")
        return texte
    if texte:
        _refuser(lieu, "paliers.texte refusé quand des délais sont donnés : la phrase est calculée")
    plus_rapides = [d for d in paliers if d < DELAI_PLUS_LENT]
    if not plus_rapides:
        return f"Aucun point de {vitesse} à ajouter : 2,50 s est le délai de départ."
    if not recoupe:
        return "Viser " + " ou ".join(_secondes(d) for d in plus_rapides) + "."
    return " ; ".join(
        f"{_secondes(d)} demande {_milliers(table[d])} points de {vitesse}" for d in plus_rapides
    ) + "."


def _etiquette_job(etiquettes, a_relire):
    if a_relire:
        return "a-relire"
    return "officielle" if etiquettes and all(e == "O" for e in etiquettes) else "tierce"


def _texte_fiche(base, lieu, bloc, champ):
    """Texte libre d'une fiche de job ({texte, source}) ; rend le texte et les étiquettes de ses extraits.

    Un extrait douteux n'est accepté que si le champ dont le texte dépend (ordre
    ou paliers) porte a_relire, que la fiche affiche.
    """
    if not bloc:
        return "", []
    if not isinstance(bloc, dict) or not bloc.get("texte"):
        _refuser(lieu, "texte et source attendus ({texte: \"…\", source: {note, extrait}})")
    return bloc["texte"], _verifier(base, lieu, {"source": bloc.get("source"), "a_relire": champ.get("a_relire")})


def _job(base, lieu, job, ordre_du_role, table, recoupe, stats, vitesse=VITESSE_PAR_DEFAUT):
    ordre = job.get("ordre") or {}
    paliers = job.get("paliers") or {}
    etiq_ordre = _verifier(base, f"{lieu} / ordre", ordre)
    etiq_paliers = _verifier(base, f"{lieu} / paliers", paliers)
    ordre_note, etiq = _texte_fiche(base, f"{lieu} / ordre / note", ordre.get("note"), ordre)
    etiq_ordre += etiq
    pourquoi, etiq = _texte_fiche(base, f"{lieu} / pourquoi", job.get("pourquoi"), paliers)
    etiq_paliers += etiq
    if ordre.get("a_relire"):
        lignes = ordre_du_role
    else:
        lignes = []
        for i, l in enumerate(ordre.get("lignes") or []):
            ici = f"{lieu} / ordre / lignes[{i}]"
            # Une ligne qui ajoute une note cite l'extrait qui la confirme ; le nom seul suit la source de l'ordre.
            if l.get("note"):
                etiq_ordre += _verifier(base, ici, l)
            lignes.append({"nom": _nom_connu(ici, l.get("nom"), stats, "statistique"), "note": l.get("note", "")})
        if not lignes:
            _refuser(f"{lieu} / ordre", "lignes manquantes")
    delais = [float(d) for d in paliers.get("delais") or []]
    for d in delais:
        if d not in table:
            _refuser(f"{lieu} / paliers", f"délai {d} hors de la table des marches (2,50 à 2,40 s)")
    etiquettes = {
        "ordre": _etiquette_job(etiq_ordre, ordre.get("a_relire")),
        "paliers": _etiquette_job(etiq_paliers, paliers.get("a_relire")),
    }
    a_relire = bool(ordre.get("a_relire") or paliers.get("a_relire"))
    return {
        "id": job["id"],
        "nom": job["nom"],
        "etiquette": _etiquette_job(etiq_ordre + etiq_paliers, a_relire),
        "etiquettes": etiquettes,
        "ordre_du_role": bool(ordre.get("a_relire")),
        "ordre": lignes,
        "ordre_note": ordre_note,
        "paliers": delais,
        "points": _texte_points(f"{lieu} / paliers", delais, table, recoupe, paliers.get("texte"), vitesse),
        "pourquoi": pourquoi,
        "source": job.get("source", ""),
    }


def _role(base, ident, role, table, recoupe, stats, objets):
    lieu = f"roles / {ident}"
    for cle, bloc in (role.get("essentiel") or {}).items():
        _sans_a_relire(f"{lieu} / essentiel / {cle}", bloc)
        _verifier(base, f"{lieu} / essentiel / {cle}", bloc)
    ordre = []
    for i, carte in enumerate(role.get("ordre") or []):
        ici = f"{lieu} / ordre[{i}]"
        _verifier(base, ici, carte)
        ordre.append({"nom": _nom_connu(ici, carte.get("nom"), stats, "statistique"),
                      "rang": carte.get("rang", ""), "texte": carte.get("texte", ""),
                      "a_part": bool(carte.get("a_part")), "a_relire": bool(carte.get("a_relire"))})
    ordre_du_role = [{"nom": c["nom"], "note": ""} for c in ordre if not c["a_part"]]
    # La statistique de vitesse du rôle : Vivacité (techniques d'arme) par défaut, Célérité (sorts) pour qui incante.
    # Les seuils sont les mêmes : une seule formule pour les deux (note marches-de-statistiques).
    vitesse = _nom_connu(f"{lieu} / vitesse", role.get("vitesse", VITESSE_PAR_DEFAUT), stats, "statistique")
    jobs = [_job(base, f"{lieu} / jobs / {job.get('id')}", job, ordre_du_role, table, recoupe, stats, vitesse)
            for job in role.get("jobs") or []]
    jauge = [{"nom": _nom_connu(f"{lieu} / jauge[{i}]", j.get("nom"), stats, "statistique"),
              "base": j["base"], "max": j["max"]} for i, j in enumerate(role.get("jauge") or [])]
    geste = []
    for i, etape in enumerate(role.get("geste") or []):
        ici = f"{lieu} / geste[{i}]"
        _verifier(base, ici, etape)
        geste.append({"titre": etape.get("titre", ""), "texte": etape.get("texte", ""),
                      "facultatif": bool(etape.get("facultatif")), "conseil": bool(etape.get("conseil")),
                      "a_relire": bool(etape.get("a_relire")),
                      "objets": [_nom_connu(ici, o, objets, "objet") for o in etape.get("objets") or []]})
    plus_loin = []
    for i, bloc in enumerate(role.get("plus_loin") or []):
        _verifier(base, f"{lieu} / plus_loin[{i}]", bloc)
        plus_loin.append({"titre": bloc.get("titre", ""), "texte": bloc.get("texte", ""),
                          "a_relire": bool(bloc.get("a_relire"))})
    essentiel = {cle: {"titre": b.get("titre", ""), "texte": b.get("texte", "")}
                 for cle, b in (role.get("essentiel") or {}).items()}
    return {"titre": role.get("titre", ident), "brouillon": bool(role.get("brouillon")), "vitesse": vitesse, "essentiel": essentiel, "ordre": ordre, "jobs": jobs,
            "jauge": jauge, "jauge_illustration": bool(role.get("jauge_illustration")),
            "jauge_texte": (_texte_source(base, f"{lieu} / jauge_texte", role["jauge_texte"])
                            if role.get("jauge_texte") else ""),
            "geste": geste, "plus_loin": plus_loin}


def construire(contenu: dict, kb: Path, parametres: list[dict], objets: list[dict]) -> dict:
    """Valide le fichier éditorial contre la base et les données du jeu ; rend equipement.json.

    Tous les rôles sont écrits, chacun avec son drapeau `brouillon` : c'est le
    site qui, à la construction, ne publie un rôle en brouillon qu'avec
    EQUIPEMENT_BROUILLONS=1 (comme les jobs avec JOBS_BROUILLONS).
    """
    _textes(contenu, "equipement.yaml")
    base = _Base(kb)
    stats = {_cle_nom(p["fr"]) for p in parametres}
    noms_objets = {_cle_nom(o["fr"]) for o in objets}

    vivacite = contenu.get("vivacite") or {}
    recoupe = bool(vivacite.get("recoupe"))
    _sans_a_relire("vivacite", vivacite)
    _verifier(base, "vivacite", vivacite, obligatoire=recoupe)
    calcul = marches_vivacite()
    table = {m["delai"]: m["seuil"] for m in calcul}
    marches = calcul if recoupe else [{"delai": m["delai"]} for m in calcul]
    explications = [{"texte": _texte_source(base, f"vivacite / explications[{i}]", bloc)}
                    for i, bloc in enumerate(vivacite.get("explications") or [])]
    # Une phrase marquée si_recoupe (« les seuils ont été recoupés ») n'est écrite que si c'est vrai.
    provenance = [{"texte": _texte_source(base, f"provenance[{i}]", bloc)}
                  for i, bloc in enumerate(contenu.get("provenance") or [])
                  if recoupe or not (isinstance(bloc, dict) and bloc.get("si_recoupe"))]

    echelle = []
    for i, marche in enumerate(contenu.get("echelle") or []):
        lieu = f"echelle[{i}] ({marche.get('id')})"
        _verifier(base, lieu, marche)
        echelle.append({"id": marche["id"], "titre": marche.get("titre", ""), "texte": marche.get("texte", ""),
                        "min": marche.get("min"), "facultatif": bool(marche.get("facultatif")),
                        "conseil": bool(marche.get("conseil")), "a_relire": bool(marche.get("a_relire"))})
    # « D'où viennent ces chiffres » sous l'échelle : chaque phrase garde les notes qu'elle cite, pour le lien.
    echelle_provenance = [{"texte": _texte_source(base, f"echelle_provenance[{i}]", bloc),
                           "notes": list(dict.fromkeys(s["note"] for s in _sources("", bloc, True)))}
                          for i, bloc in enumerate(contenu.get("echelle_provenance") or [])]
    ids = {m["id"] for m in echelle}
    essentiels = {}
    for cle, bloc in (contenu.get("essentiels") or {}).items():
        if cle not in ids:
            _refuser(f"essentiels / {cle}", "marche inconnue de l'échelle")
        _sans_a_relire(f"essentiels / {cle}", bloc)
        _verifier(base, f"essentiels / {cle}", bloc)
        essentiels[cle] = {"titre": bloc.get("titre", ""), "texte": bloc.get("texte", ""),
                           "conseil": bool(bloc.get("conseil"))}

    evercold = contenu.get("evercold")
    if evercold:
        _sans_a_relire("evercold", evercold)
        _verifier(base, "evercold", evercold)
        evercold = {"texte": evercold.get("texte", "")}

    materia = contenu.get("materia") or {}
    _sans_a_relire("materia", materia)
    _verifier(base, "materia", materia)
    points = materia.get("points", POINTS_PAR_DEFAUT)
    effets = []
    for i, effet in enumerate(materia.get("effets") or []):
        lieu = f"materia / effets[{i}]"
        _sans_a_relire(lieu, effet)
        _verifier(base, lieu, effet)
        try:
            bas, haut = effet_points(effet.get("stat"), points)
        except ValueError as erreur:
            _refuser(lieu, str(erreur))
        effets.append({"stat": effet["stat"], "nom": _nom_connu(lieu, effet.get("nom"), stats, "statistique"),
                       "min": bas, "max": haut, "texte": effet.get("texte", "")})
        # roles: [tank] réserve l'effet aux pages de ces rôles (la Ténacité n'agit que pour un tank).
        if effet.get("roles"):
            for r in effet["roles"]:
                if r not in (contenu.get("roles") or {}):
                    _refuser(lieu, f"rôle inconnu dans roles : « {r} »")
            effets[-1]["roles"] = list(effet["roles"])
    resultat_materia = {"nom": _nom_connu("materia", materia.get("nom"), noms_objets, "objet"),
                        "points": points, "effets": effets}
    if materia.get("vivacite"):
        viv = materia["vivacite"]
        _sans_a_relire("materia / vivacite", viv)
        _verifier(base, "materia / vivacite", viv)
        resultat_materia["vivacite"] = {"nom": _nom_connu("materia / vivacite", viv.get("nom"), stats, "statistique"),
                                        "titre": viv.get("titre", ""), "texte": viv.get("texte", "")}

    roles = {ident: _role(base, ident, role, table, recoupe, stats, noms_objets)
             for ident, role in (contenu.get("roles") or {}).items()}

    perime_apres = base.perime_apres()
    if not perime_apres:
        _refuser("equipement.yaml", "aucune note citée ne porte perime_apres : la page ne pourrait pas dater la rubrique")
    resultat = {
        "perime_apres": perime_apres,
        "echelle": echelle,
        "echelle_provenance": echelle_provenance,
        "essentiels": essentiels,
        "vivacite": {"recoupe": recoupe, "marches": marches, "explications": explications},
        "materia": resultat_materia,
        "roles": roles,
        "provenance": provenance,
    }
    if evercold:
        resultat["evercold"] = evercold
    return resultat


def alerte_peremption(perime_apres: str, aujourd_hui: date) -> str | None:
    """Message d'alerte si la rubrique cite des notes périmées à `aujourd_hui`, sinon None."""
    if aujourd_hui <= date.fromisoformat(perime_apres):
        return None
    return (f"équipement : des notes citées sont périmées depuis le {perime_apres} "
            f"(aujourd'hui {aujourd_hui.isoformat()}) : relire la rubrique Équipement")
