#!/usr/bin/env python3
"""Télécharge depuis XIVAPI v2 les tables du jeu dont les outils ont besoin, dans data/cache/.

Usage : python3 tools/cache_jeu.py [--force]
Tables : quêtes (nom FR/EN, niveau, catégorie, prérequis, type d'icône, classes admises),
catégories de journal, jobs, quêtes à vent éthéré par zone, actions des joueurs (sorts, techniques, aptitudes),
statistiques (BaseParam), matérias et repas (Item filtré par catégorie de recherche),
missions aléatoires de l'Outil de mission (feuille ContentRoulette),
montures et mascottes (montures.json, mascottes.json), noms de lieux et de PNJ (lieux-noms.json, pnj-noms.json :
nom anglais normalisé -> noms français), missions (missions.json : donjons, défis, raids, avec niveau,
type, effectif, carte et identifiant de contenu).
Une requête par seconde. Voir .kb/api/donnees/xivapi/ pour la syntaxe.
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from guide_perso import norm  # noqa: E402  (bibliothèque standard seule : reste lançable par python3 nu)

CACHE = Path(__file__).resolve().parent.parent / "data" / "cache"
API = "https://v2.xivapi.com/api/sheet/"


def feuille(nom, champs, limite=500):
    lignes, apres = [], None
    while True:
        q = {"fields": champs, "limit": str(limite)}
        if apres is not None:
            q["after"] = str(apres)
        req = urllib.request.Request(API + nom + "?" + urllib.parse.urlencode(q), headers={"User-Agent": "kb-tools"})
        rows = json.load(urllib.request.urlopen(req, timeout=60))["rows"]
        lignes += rows
        if len(rows) < limite:
            return lignes
        apres = rows[-1]["row_id"]
        time.sleep(1)


def champ(f, *chemin):
    for c in chemin:
        f = (f or {}).get(c) if c != "fields" else (f or {}).get("fields")
    return f


def ecrire(nom, valeur):
    (CACHE / nom).write_text(json.dumps(valeur, ensure_ascii=False), encoding="utf-8")
    print(f"{nom} : {len(valeur)} lignes")


def entree_zone(champs):
    """Zone de vol : nom, quêtes des courants, carte et facteur d'échelle. None sans nom de zone."""
    nom = champ(champs, "Territory", "fields", "PlaceName", "fields", "Name@fr")
    if not nom:
        return None
    return {"zone": nom,
            "quetes": [q for a in champs.get("AetherCurrents") or [] if (q := champ(a, "fields", "Quest", "row_id"))],
            "carte": champ(champs, "Territory", "fields", "Map", "fields", "Id"),
            "facteur": champ(champs, "Territory", "fields", "Map", "fields", "SizeFactor")}


TYPES_ACTION = {"Sort": "sort", "Technique d'arme": "technique", "Aptitude": "aptitude"}
CHAMPS_ACTION = ("Name@fr,Name@en,ClassJobCategory.Name@fr,ClassJobLevel,ActionCategory.Name@fr,Recast100ms,"
                 "Cast100ms,MaxCharges,Icon,IsPlayerAction,IsPvP,IsRoleAction")


def numero_icone(icone):
    """Numéro de l'icône : `id`, sinon déduit du chemin (ui/icon/003000/003141_hr1.tex -> 3141)."""
    if icone.get("id"):
        return icone["id"]
    m = re.search(r"(\d+)(?:_hr1)?\.tex$", icone.get("path_hr1") or icone.get("path") or "")
    return int(m.group(1)) if m else 0


def entree_action(row_id, champs):
    """Action de joueur utilisable en PvE : sort, technique d'arme ou aptitude d'un ou plusieurs jobs.
    None pour le PvP, une action sans niveau, sans nom, sans job ou d'un autre type."""
    type_ = TYPES_ACTION.get(champ(champs, "ActionCategory", "fields", "Name@fr"))
    jobs = (champ(champs, "ClassJobCategory", "fields", "Name@fr") or "").split()
    if (not type_ or not jobs or not champs.get("Name@fr") or not champs.get("ClassJobLevel")
            or champs.get("IsPvP")):
        return None
    return {"id": row_id, "fr": champs["Name@fr"], "en": champs.get("Name@en"), "niv": champs["ClassJobLevel"],
            "jobs": jobs, "type": type_, "recharge": (champs.get("Recast100ms") or 0) / 10,
            "incantation": (champs.get("Cast100ms") or 0) / 10, "charges": champs.get("MaxCharges") or 1,
            "icone": numero_icone(champs.get("Icon") or {}), "joueur": bool(champs.get("IsPlayerAction")),
            "role": bool(champs.get("IsRoleAction")), "desc": None}


def nettoyer_description(texte):
    """Description sans balises, retours à la ligne conservés. None si rien ne reste."""
    return re.sub(r"<[^>]*>", "", texte or "").strip() or None


def descriptions(ids):
    """Description FR de chaque action (feuille ActionTransient), par paquets de 100, une requête par seconde."""
    res = {}
    for i in range(0, len(ids), 100):
        q = urllib.parse.urlencode({"rows": ",".join(map(str, ids[i:i + 100])), "fields": "Description@fr"}, safe=",@")
        req = urllib.request.Request(API + "ActionTransient?" + q, headers={"User-Agent": "kb-tools"})
        for r in json.load(urllib.request.urlopen(req, timeout=60))["rows"]:
            res[r["row_id"]] = nettoyer_description(r["fields"].get("Description@fr"))
        time.sleep(1)
    return res


def telecharger_actions():
    actions = [a for r in feuille("Action", CHAMPS_ACTION) if (a := entree_action(r["row_id"], r["fields"]))]
    textes = descriptions([a["id"] for a in actions])
    for a in actions:
        a["desc"] = textes.get(a["id"])
    ecrire("actions.json", actions)


CATEGORIES_EQUIPEMENT = (57, 45)  # ItemSearchCategory : matérias, repas


def entree_parametre(ligne):
    """Statistique du jeu (BaseParam) : id, nom français et anglais. None sans nom français."""
    f = ligne["fields"]
    if not f.get("Name@fr"):
        return None
    return {"id": ligne["row_id"], "fr": f["Name@fr"], "en": f.get("Name@en")}


def entree_objet(ligne):
    """Objet (matéria, repas) : id, nom français et anglais. None sans nom français.
    Accepte une ligne de feuille ou un résultat de recherche : même forme (row_id, fields)."""
    return entree_parametre(ligne)


def recherche_objets(categorie):
    """Tous les objets d'une catégorie de recherche, via /search (pagination par curseur), une requête par seconde."""
    resultats, curseur = [], None
    while True:
        q = {"fields": "Name@fr,Name@en", "limit": "100"}
        if curseur:
            q["cursor"] = curseur
        else:
            q.update({"sheets": "Item", "query": f"ItemSearchCategory={categorie}"})
        req = urllib.request.Request("https://v2.xivapi.com/api/search?" + urllib.parse.urlencode(q),
                                     headers={"User-Agent": "kb-tools"})
        page = json.load(urllib.request.urlopen(req, timeout=60))
        resultats += page["results"]
        curseur = page.get("next")
        if not curseur or not page["results"]:
            return resultats
        time.sleep(1)


def telecharger_equipement():
    ecrire("parametres.json", [e for r in feuille("BaseParam", "Name@fr,Name@en") if (e := entree_parametre(r))])
    objets = []
    for categorie in CATEGORIES_EQUIPEMENT:
        time.sleep(1)
        objets += [e for r in recherche_objets(categorie) if (e := entree_objet(r))]
    ecrire("objets-equipement.json", sorted(objets, key=lambda e: e["id"]))


PREFIXES_MISSION_ALEATOIRE = ("Duty Roulette: ", "Daily Challenge: ")


def entree_mission_aleatoire(row_id, champs):
    """Mission aléatoire de l'Outil de mission (y compris le challenge quotidien) : id, noms FR et EN.
    None pour les courses de chocobos, le JcJ, les lignes vides ou absentes de l'Outil de mission."""
    en = champs.get("Name@en") or ""
    if not champs.get("IsInDutyFinder") or not champs.get("Name@fr") or not en.startswith(PREFIXES_MISSION_ALEATOIRE):
        return None
    return {"id": row_id, "fr": champs["Name@fr"], "en": en}


def telecharger_missions_aleatoires():
    ecrire("missions-aleatoires.json",
           [m for r in feuille("ContentRoulette", "Name@fr,Name@en,IsInDutyFinder")
            if (m := entree_mission_aleatoire(r["row_id"], r["fields"]))])


def entree_collection(row_id, champs):
    """Monture ou mascotte : identifiant et noms FR/EN. None sans nom français."""
    fr = champs.get("Singular@fr")
    if not fr:
        return None
    return {"id": row_id, "fr": fr, "en": champs.get("Singular@en")}


CHAMPS_MISSION = ("Name@fr,Name@en,ClassJobLevelRequired,ClassJobLevelSync,ItemLevelRequired,ContentType.Name@fr,"
                  "ContentMemberType.TanksPerParty,ContentMemberType.HealersPerParty,ContentMemberType.MeleesPerParty,"
                  "ContentMemberType.RangedPerParty,ContentMemberType.PartyCount,"
                  "TerritoryType.Map.Id,TerritoryType.ExVersion.row_id,Content.row_id")


def entree_mission(row_id, champs):
    """Mission (donjon, défi, raid) : noms, niveaux, type, effectif, carte, extension et identifiant de contenu
    (clé de jointure avec les quêtes). None sans nom français.

    `equipes` est le nombre d'équipes d'après le jeu (`PartyCount` : 1 pour un contenu à 4 ou à 8, 3 pour un raid
    en alliance, d'autres valeurs pour le JcJ ou les zones d'exploration) et `joueurs` l'effectif total : les
    quatre champs `…PerParty` ne comptent qu'une équipe."""
    if not champs.get("Name@fr"):
        return None
    effectif = champ(champs, "ContentMemberType", "fields") or {}
    equipes = max(effectif.get("PartyCount") or 1, 1)
    return {"id": row_id, "fr": champs["Name@fr"], "en": champs.get("Name@en"),
            "niv": champs.get("ClassJobLevelRequired"), "niv_sync": champs.get("ClassJobLevelSync"),
            "il": champs.get("ItemLevelRequired"), "type": champ(champs, "ContentType", "fields", "Name@fr"),
            "joueurs": equipes * sum(effectif.get(k) or 0 for k in
                                     ("TanksPerParty", "HealersPerParty", "MeleesPerParty", "RangedPerParty")),
            "equipes": equipes,
            "carte": champ(champs, "TerritoryType", "fields", "Map", "fields", "Id"),
            "ext": champ(champs, "TerritoryType", "fields", "ExVersion", "row_id"),
            "contenu": champ(champs, "Content", "row_id")}


def noms_par_anglais(lignes, champ_fr, champ_en):
    """{nom anglais normalisé: [noms français distincts]} ; les lignes sans l'un des deux noms sont ignorées."""
    res = {}
    for r in lignes:
        fr, en = r["fields"].get(champ_fr), norm(r["fields"].get(champ_en))
        if fr and en and fr not in res.setdefault(en, []):
            res[en].append(fr)
    return res


def exiger_lignes(feuille_nom, table):
    """Arrête le téléchargement sur une table vide : une feuille XIVAPI vide ferait accuser le catalogue ensuite."""
    if not table:
        sys.exit(f"feuille {feuille_nom} : aucune ligne utilisable reçue de XIVAPI ; rien n'est écrit.")
    return table


def telecharger_collections():
    for nom, fichier in (("Mount", "montures.json"), ("Companion", "mascottes.json")):
        lignes = feuille(nom, "Singular@fr,Singular@en")
        ecrire(fichier, exiger_lignes(nom, [e for r in lignes if (e := entree_collection(r["row_id"], r["fields"]))]))
        time.sleep(1)
    ecrire("lieux-noms.json", exiger_lignes("PlaceName", noms_par_anglais(
        feuille("PlaceName", "Name@fr,Name@en"), "Name@fr", "Name@en")))
    time.sleep(1)
    ecrire("pnj-noms.json", exiger_lignes("ENpcResident", noms_par_anglais(
        feuille("ENpcResident", "Singular@fr,Singular@en"), "Singular@fr", "Singular@en")))


def telecharger_missions():
    lignes = feuille("ContentFinderCondition", CHAMPS_MISSION)
    ecrire("missions.json", exiger_lignes("ContentFinderCondition",
                                          [e for r in lignes if (e := entree_mission(r["row_id"], r["fields"]))]))


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    force = "--force" in sys.argv
    if (CACHE / "quetes-jeu.json").exists() and not force:
        print("tables présentes (--force pour les refaire)")
    else:
        telecharger_tables()
    if force or not (CACHE / "actions.json").exists():
        telecharger_actions()
    if force or not (CACHE / "parametres.json").exists():
        telecharger_equipement()
    if force or not (CACHE / "missions-aleatoires.json").exists():
        telecharger_missions_aleatoires()
    if force or not (CACHE / "montures.json").exists():
        telecharger_collections()
    if force or not (CACHE / "missions.json").exists():
        telecharger_missions()


def telecharger_tables():
    quetes = []
    for r in feuille("Quest", "Name@fr,Name@en,ClassJobLevel,JournalGenre.row_id,PreviousQuest[].row_id,"
                              "Expansion.row_id,IsRepeatable,EventIconType.row_id,PlaceName.Name@fr,"
                              "ClassJobCategory0.Name@fr,PreviousQuestJoin,QuestLock[].row_id,"
                              "InstanceContent[].row_id,InstanceContent[].ContentFinderCondition.Name@fr,"
                              "InstanceContentUnlock.row_id,InstanceContentUnlock.ContentFinderCondition.Name@fr,"
                              "GrandCompany.row_id,GrandCompanyRank.row_id,ClassJobRequired.row_id,"
                              "ClassJobUnlock.row_id,BeastTribe.row_id"):
        f = r["fields"]
        if not f.get("Name@fr"):
            continue
        quetes.append({
            "id": r["row_id"], "fr": f["Name@fr"], "en": f.get("Name@en"),
            "niv": (f.get("ClassJobLevel") or [0])[0],
            "genre": champ(f, "JournalGenre", "row_id"),
            "prev": [p["row_id"] for p in f.get("PreviousQuest") or [] if p.get("row_id")],
            "ext": champ(f, "Expansion", "row_id"), "rep": f.get("IsRepeatable"),
            "ic": champ(f, "EventIconType", "row_id"),
            "lieu": champ(f, "PlaceName", "fields", "Name@fr"),
            "cat": champ(f, "ClassJobCategory0", "fields", "Name@fr"),
            # conditions autres que les quêtes précédentes
            "prev_mode": f.get("PreviousQuestJoin"),  # 1 = toutes, 2 = une seule suffit
            "exclusives": [x["row_id"] for x in f.get("QuestLock") or [] if x.get("row_id")],
            "missions": [{"id": x["row_id"], "nom": champ(x, "fields", "ContentFinderCondition", "fields", "Name@fr")}
                         for x in f.get("InstanceContent") or [] if x.get("row_id")],
            "ouvre_mission": ({"id": champ(f, "InstanceContentUnlock", "row_id"),
                               "nom": champ(f, "InstanceContentUnlock", "fields", "ContentFinderCondition", "fields", "Name@fr")}
                              if champ(f, "InstanceContentUnlock", "row_id") else None),
            "gc": champ(f, "GrandCompany", "row_id") or None,
            "gc_grade": champ(f, "GrandCompanyRank", "row_id") or None,
            "job_requis": champ(f, "ClassJobRequired", "row_id") or None,
            "job_ouvert": champ(f, "ClassJobUnlock", "row_id") or None,
            "peuple": champ(f, "BeastTribe", "row_id") or None,
        })
    ecrire("quetes-jeu.json", quetes)
    time.sleep(1)
    genres = {}
    for r in feuille("JournalGenre", "Name@fr,JournalCategory.Name@fr,JournalCategory.JournalSection.Name@fr"):
        f = r["fields"]
        genres[r["row_id"]] = {
            "nom": f.get("Name@fr"), "cat": champ(f, "JournalCategory", "fields", "Name@fr"),
            "section": champ(f, "JournalCategory", "fields", "JournalSection", "fields", "Name@fr")}
    ecrire("genres.json", genres)
    time.sleep(1)
    jobs = [{"id": r["row_id"], "nom": r["fields"].get("Name@fr"), "en": r["fields"].get("Name@en"),
             "sigle": r["fields"].get("Abbreviation@fr"), "quete": champ(r["fields"], "UnlockQuest", "row_id"),
             "depart": r["fields"].get("StartingLevel"), "role": r["fields"].get("Role"),
             "base": champ(r["fields"], "ClassJobParent", "row_id"), "jobindex": r["fields"].get("JobIndex"),
             "combat": bool(r["fields"].get("DohDolJobIndex", -1) < 0)}
            for r in feuille("ClassJob", "Name@fr,Name@en,Abbreviation@fr,UnlockQuest.row_id,StartingLevel,Role,"
                                         "ClassJobParent.row_id,JobIndex,DohDolJobIndex")]
    ecrire("jobs.json", jobs)
    time.sleep(1)
    zones = [z for r in feuille("AetherCurrentCompFlgSet",
                                "Territory.PlaceName.Name@fr,Territory.Map.Id,Territory.Map.SizeFactor,"
                                "AetherCurrents[].Quest.row_id")
             if (z := entree_zone(r["fields"]))]
    ecrire("courants.json", zones)


if __name__ == "__main__":
    main()
