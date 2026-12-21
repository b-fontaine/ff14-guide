#!/usr/bin/env python3
"""Télécharge depuis XIVAPI v2 les tables du jeu dont les outils ont besoin, dans data/cache/.

Usage : python3 tools/cache_jeu.py [--force]
Tables : quêtes (nom FR/EN, niveau, catégorie, prérequis, type d'icône, classes admises),
catégories de journal, jobs, quêtes à courant éthéré par zone.
Une requête par seconde. Voir .kb/api/donnees/xivapi/ pour la syntaxe.
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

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


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    if (CACHE / "quetes-jeu.json").exists() and "--force" not in sys.argv:
        print("cache présent (--force pour le refaire)")
        return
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
