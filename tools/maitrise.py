"""Fiche de job + actions du jeu -> guide du job, palier par palier.

Aucun appel réseau ; seule `charger_fiches` lit des fichiers. Le format des
fiches est décrit dans tools/jobs/README.md.
"""
import difflib
from pathlib import Path

PALIERS = [50, 60, 70, 80, 90, 100]
PRIORITES = ["toujours", "pret", "moment", "urgence"]
NATURES = ["publiee", "composee", "derivee"]
PHASES_MEMO_MAX = 4
SEUIL_GCD = 2.5
CHAMPS_PAR_PALIER = ["fait", "quand", "pastille"]
ENTRE_MAX = 2
POSITIONS = ["cote", "derriere"]


class ErreurFiche(Exception):
    """Fiche incohérente ; le message nomme le job, l'endroit et la cause."""


def charger_fiches(dossier: Path) -> dict:
    """Une entrée par fiche `*.yaml` du dossier (sauf familles.yaml) ; clé = nom sans extension."""
    import yaml

    return {
        chemin.stem: yaml.safe_load(chemin.read_text(encoding="utf-8")) or {}
        for chemin in sorted(dossier.glob("*.yaml"))
        if chemin.name != "familles.yaml"
    }


def actions_du_job(actions, sigle):
    return [a for a in actions if sigle in a.get("jobs", [])]


def _normaliser(nom):
    nom = nom.replace("’", "'").replace(" ", " ").replace(" ", " ")
    return " ".join(nom.lower().split())


def index_des_actions(actions_job):
    """Nom normalisé -> action ; entre homonymes, `joueur` vrai d'abord, puis le plus petit id."""
    index = {}
    for action in actions_job:
        cle = _normaliser(action["fr"])
        if cle not in index or _rang(action) < _rang(index[cle]):
            index[cle] = action
    return index


def _rang(action):
    return (not action.get("joueur"), action["id"])


def trouver(index, nom):
    return index.get(_normaliser(nom))


def _refuser(job, lieu, cause):
    raise ErreurFiche(f"{job} : {lieu} : {cause}")


def _action_connue(job, lieu, index, nom):
    action = trouver(index, nom)
    if action is None:
        proches = difflib.get_close_matches(
            _normaliser(nom), list(index), n=1, cutoff=0.6
        )
        piste = f" (le plus proche : « {index[proches[0]]['fr']} »)" if proches else ""
        _refuser(job, lieu, f"action inconnue « {nom} »{piste}")
    return action


def _membres(entree):
    """Noms officiels couverts par une entrée de la fiche, dans l'ordre."""
    if "lignee" in entree:
        return entree["lignee"]
    if "groupe" in entree:
        return entree["groupe"]
    return None


def _lire_entrees(job, fiche, index, familles):
    ids_familles = {f["id"] for f in familles}
    entrees = {}
    for cle, entree in fiche.get("actions", {}).items():
        lieu = f"actions / {cle}"
        membres = _membres(entree) or [cle]
        actions = [_action_connue(job, lieu, index, nom) for nom in membres]
        if entree.get("famille") not in ids_familles:
            _refuser(job, lieu, f"famille inconnue « {entree.get('famille')} »")
        if entree.get("priorite") not in PRIORITES:
            _refuser(
                job, lieu,
                f"priorite inconnue « {entree.get('priorite')} » (attendu : {', '.join(PRIORITES)})",
            )
        for champ in ("fait", "quand"):
            if not entree.get(champ):
                _refuser(job, lieu, f"champ {champ} manquant")
        if "position" in entree and entree["position"] not in POSITIONS:
            _refuser(
                job, lieu,
                f"position inconnue « {entree['position']} » (attendu : {', '.join(POSITIONS)})",
            )
        for palier in entree.get("par_palier", {}):
            if int(palier) not in PALIERS:
                _refuser(job, lieu, f"par_palier : palier inconnu {palier}")
        for palier, variante in entree.get("par_palier", {}).items():
            for champ in variante:
                if champ not in CHAMPS_PAR_PALIER:
                    _refuser(
                        job, lieu,
                        f"par_palier {palier} : clé inconnue « {champ} » "
                        f"(attendu : {', '.join(CHAMPS_PAR_PALIER)})",
                    )
        entrees[cle] = (entree, actions, "lignee" in entree)
    return entrees


def _familles_du_job(job, fiche, familles):
    """Familles du rôle, avec le titre propre au job là où la fiche en donne un (`titres_familles`)."""
    titres = fiche.get("titres_familles") or {}
    ids_familles = {f["id"] for f in familles}
    for ident, titre in titres.items():
        if ident not in ids_familles:
            _refuser(job, "titres_familles", f"famille inconnue « {ident} »")
        if not titre:
            _refuser(job, "titres_familles", f"titre vide pour « {ident} »")
    return [{**f, "titre": titres.get(f["id"], f["titre"])} for f in familles]


def _apprises(actions, palier):
    return [a for a in actions if a["niv"] <= palier]


def _pastille(action, tempo, imposee=None):
    if imposee:
        return imposee
    if tempo == "gcd" and action["recharge"] <= SEUIL_GCD:
        return "GCD"
    return f"{round(action['recharge'])} s"


def _tempo(action):
    return "entre" if action["type"] == "aptitude" else "gcd"


def _affichee(actions, lignee, palier):
    apprises = _apprises(actions, palier)
    if not apprises:
        return None
    return apprises[-1] if lignee else apprises[0]


def _officiel(action, palier):
    return action.get("desc") if palier == 100 else None


def _sort(cle, entree, action, palier):
    tempo = _tempo(action)
    texte = {"fait": entree["fait"], "quand": entree["quand"]}
    variante = {int(p): v for p, v in entree.get("par_palier", {}).items()}.get(palier, {})
    texte.update({k: v for k, v in variante.items() if k in texte})
    pastille = variante.get("pastille") or entree.get("pastille")
    # Coup à donner de côté ou par derrière : la clé n'existe que pour ces actions.
    position = {"position": entree["position"]} if "position" in entree else {}
    return {
        "cle": cle,
        "nom": cle if "groupe" in entree else action["fr"],
        "icone": action["icone"],
        "tempo": tempo,
        "pastille": _pastille(action, tempo, pastille),
        "famille": entree["famille"],
        "priorite": entree["priorite"],
        "fait": texte["fait"],
        "quand": texte["quand"],
        "memo": entree.get("memo", True),
        "officiel": _officiel(action, palier),
        "role": bool(action.get("role")),
        "niv": action["niv"],
        **position,
    }


def _autre(action, palier):
    tempo = _tempo(action)
    return {
        "nom": action["fr"], "icone": action["icone"], "tempo": tempo,
        "pastille": _pastille(action, tempo), "officiel": _officiel(action, palier),
        "role": bool(action.get("role")), "niv": action["niv"],
    }


def _phases(job, palier, fiche, entrees, tempos):
    """`tempos` : clé de chaque entrée apprise au palier -> son tempo."""
    brutes = (fiche.get("paliers", {}).get(palier) or {}).get("phases", [])
    memos = [p for p in brutes if p.get("memo")]
    if len(memos) > PHASES_MEMO_MAX:
        _refuser(
            job, f"palier {palier}",
            f"{len(memos)} phases sur l'aide-mémoire, {PHASES_MEMO_MAX} au plus",
        )

    def verifier(lieu, cle):
        if cle not in entrees:
            _refuser(job, lieu, f"action « {cle} » pas décrite dans actions")
        if cle not in tempos:
            _refuser(job, lieu, f"« {cle} » n'est pas apprise au palier {palier}")

    phases = []
    for phase in brutes:
        lieu = f"palier {palier} / phase {phase.get('id', '?')}"
        for champ in ("id", "titre", "source", "nature"):
            if not phase.get(champ):
                _refuser(job, lieu, f"champ {champ} manquant")
        if phase["nature"] not in NATURES:
            _refuser(job, lieu, f"nature inconnue « {phase['nature']} » (attendu : {', '.join(NATURES)})")
        avant = list(phase.get("avant", []))
        pas = []
        for cle in avant:
            verifier(lieu, cle)
        for etape in phase.get("pas", []):
            if "repete" in etape:
                pas.append({"repete": etape["repete"]})
                continue
            entre = list(etape.get("entre", []))
            # Un pas sans gcd : des aptitudes lancées avant le premier GCD de la phase (début de rafale).
            gcd = etape.get("gcd")
            if gcd is None and not entre:
                _refuser(job, lieu, "pas sans gcd, entre ni repete")
            for cle in [*([gcd] if gcd else []), *entre]:
                verifier(lieu, cle)
            if gcd and tempos[gcd] != "gcd":
                _refuser(job, lieu, f"« {gcd} » est en gcd mais n'est pas une action de GCD")
            for cle in entre:
                if tempos[cle] != "entre":
                    _refuser(job, lieu, f"« {cle} » est en entre mais est une action de GCD")
            if len(entre) > ENTRE_MAX:
                _refuser(
                    job, lieu,
                    f"{len(entre)} actions entre deux GCD "
                    + (f"après « {gcd} »" if gcd else "en début de phase")
                    + f", {ENTRE_MAX} au plus",
                )
            pas.append({"gcd": gcd, "entre": entre} if gcd else {"entre": entre})
        phases.append({
            "id": phase["id"], "titre": phase["titre"], "note": phase.get("note", ""),
            "source": phase["source"], "nature": phase["nature"],
            "memo": bool(phase.get("memo", False)), "avant": avant, "pas": pas,
        })
    return phases


def construire(job, fiche, actions_job, familles):
    """Rend (guide du job, avertissements)."""
    if not fiche.get("sources"):
        _refuser(job, "sources", "au moins une note de la base est requise")
    index = index_des_actions(actions_job)
    entrees = _lire_entrees(job, fiche, index, familles)
    for palier in fiche.get("paliers", {}):
        if palier not in PALIERS:
            _refuser(job, f"palier {palier}", f"palier inconnu (attendu : {PALIERS})")

    couvertes = {a["id"] for _, actions, _ in entrees.values() for a in actions}
    # un seul représentant par nom : l'homonyme écarté n'est jamais une « autre » action
    joueur = sorted((a for a in index.values() if a.get("joueur")), key=lambda a: a["niv"])
    guide = {
        "brouillon": bool(fiche.get("brouillon", False)),
        "sources": list(fiche["sources"]),
        "mode_d_emploi": list(fiche.get("mode_d_emploi", [])),
        "familles": _familles_du_job(job, fiche, familles),
        "paliers": {},
    }
    avertissements = []
    for palier in PALIERS:
        sorts = []
        for cle, (entree, actions, lignee) in entrees.items():
            action = _affichee(actions, lignee, palier)
            if action is not None:
                sorts.append(_sort(cle, entree, action, palier))
        autres = [
            _autre(a, palier) for a in joueur
            if a["niv"] <= palier and a["id"] not in couvertes
        ]
        phases = _phases(job, palier, fiche, entrees, {s["cle"]: s["tempo"] for s in sorts})
        guide["paliers"][str(palier)] = {"sorts": sorts, "autres": autres, "phases": phases}
        oublies = [a["nom"] for a in autres] + [s["cle"] for s in sorts if not s["memo"]]
        if oublies:
            avertissements.append(
                f"{job} : palier {palier} : hors aide-mémoire : {', '.join(oublies)}"
            )
    return guide, avertissements
