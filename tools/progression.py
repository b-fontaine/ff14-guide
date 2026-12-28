#!/usr/bin/env python3
"""Situe un joueur à partir de ses quêtes achevées lues sur le Lodestone.

Entrées (dossier data/, ignoré par git) :
  data/personnage/quetes-achevees.json  liste lue sur /lodestone/character/<id>/quest/
  data/personnage/jobs.json             {nom du job: niveau}, page publique class_job/
  data/cache/*.json                     tables du jeu tirées de XIVAPI v2 (quêtes, genres, jobs, courants)
Sortie : data/personnage/progression.md

Voir .kb/api/personnage/pages-privees/ pour l'origine et les limites de ces données.
"""
import collections
import datetime
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
EPOPEE, FONCTION = 3, 8  # Quest.EventIconType : quête d'épopée, quête qui débloque une fonction


PRIVE = re.compile("[\ue000-\uf8ff]")  # pictogrammes propres au jeu, en tête de certains noms de quêtes


def norm(s):
    """Nom comparable : sans pictogramme du jeu, césures invisibles ni espaces insécables, minuscules."""
    s = unicodedata.normalize("NFKC", PRIVE.sub("", s or "")).replace("­", "").replace("’", "'")
    return re.sub(r"\s+", " ", s).strip().lower()


def propre(s):
    return re.sub(r"\s+", " ", PRIVE.sub("", s or "").replace("­", "").replace(" ", " ")).strip()


def charger(nom):
    return json.loads((D / nom).read_text(encoding="utf-8"))


def main():
    lues = charger("personnage/quetes-achevees.json")
    quetes = charger("cache/quetes-jeu.json")
    genres = charger("cache/genres.json")
    jobs_jeu = charger("cache/jobs.json")
    zones = charger("cache/courants.json")
    niveaux = charger("personnage/jobs.json")
    q_par_id = {q["id"]: q for q in quetes}
    par_nom = collections.defaultdict(list)
    for q in quetes:
        par_nom[norm(q["fr"])].append(q)

    def genre(q):
        return genres.get(str(q["genre"])) or {}

    # 1. Relier chaque quête lue à sa ligne du jeu
    faites, sans, douteux = {}, [], []
    for it in lues["quetes"]:
        c = par_nom.get(norm(it["n"]), [])
        if len(c) > 1:
            g = norm(it["g"])
            c2 = [q for q in c if norm(genre(q).get("nom")) == g or norm(q.get("lieu")) == g]
            c = c2 if len(c2) == 1 else c
        if len(c) == 1:
            faites.setdefault(c[0]["id"], it["t"])
        elif not c:
            sans.append(it)
        else:
            douteux.append((it, c))
    # homonymes non départagés : variantes exclusives (cité de départ, grande compagnie)
    variantes = {q["id"] for _, c in douteux for q in c}

    def fait(i):
        return i in faites or i in variantes

    niv_max = max(niveaux.values() or [0])
    out = []
    w = out.append
    ts = [it["t"] for it in lues["quetes"] if it["t"]]
    w("# Où en est le personnage")
    w("")
    w(f"Lu sur le Lodestone le {lues['lu'][:10]} : {len(lues['quetes'])} quêtes achevées "
      f"(du {datetime.date.fromtimestamp(min(ts))} au {datetime.date.fromtimestamp(max(ts))}).")
    w(f"Reliées aux données du jeu : {len(faites)} ; homonymes non départagés : {len(douteux)} ; sans correspondance : {len(sans)}.")
    w("")

    # 2. Épopée
    w("## Épopée")
    w("")
    w("| Chapitre | Faites | Total |")
    w("|---|---|---|")
    dernier = None
    for gid in range(1, 16):
        qs = [q for q in quetes if q["genre"] == gid]
        n = sum(1 for q in qs if fait(q["id"]))
        w(f"| {genres[str(gid)]['nom']} | {n} | {len(qs)} |")
        if n:
            dernier = gid
    epopee = [q for q in quetes if q.get("ic") == EPOPEE and q["genre"] == dernier]
    suite = [q for q in epopee if not fait(q["id"]) and q["prev"] and all(fait(p) for p in q["prev"])]
    # plusieurs quêtes portent le même horodatage : la dernière est celle qui précède la suite
    derniere = q_par_id.get(suite[0]["prev"][0]) if suite else max(
        (q for q in epopee if q["id"] in faites), key=lambda q: faites[q["id"]], default=None)
    w("")
    if derniere:
        w(f"Dernière quête d'épopée achevée : « {propre(derniere['fr'])} » (*{derniere['en']}*, niveau {derniere['niv']}).")
    for q in suite:
        w(f"Prochaine quête d'épopée : « {propre(q['fr'])} » (*{q['en']}*, niveau {q['niv']}, {q.get('lieu')}).")
    reste = sum(1 for q in epopee if not fait(q["id"]))
    w(f"Reste dans ce chapitre : {reste} quêtes.")
    w("")

    # 3. Jobs
    w("## Jobs")
    w("")
    w("| Job | Niveau | Quête de déblocage |")
    w("|---|---|---|")
    for j in jobs_jeu:
        if not j["quete"] or not j["nom"]:
            continue
        nom = j["nom"]
        niv = next((v for k, v in niveaux.items() if norm(k) == norm(nom)), 0)
        q = q_par_id.get(j["quete"])
        if not q:
            continue
        etat = "faite" if fait(q["id"]) else (
            "disponible" if q["niv"] <= niv_max and all(fait(p) for p in q["prev"]) else "pas encore")
        if niv or etat != "pas encore":
            w(f"| {nom} | {niv or '—'} | {etat} : « {propre(q['fr'])} » (niveau {q['niv']}) |")
    w("")

    # 4. Fonctions à débloquer maintenant
    w("## Quêtes de déblocage disponibles et non faites")
    w("")
    w("Quêtes à icône de déblocage dont tous les prérequis sont faits et dont le niveau est atteint par au moins un job.")
    w("Les conditions autres que des quêtes (job précis, grade, hauts faits) ne sont pas contrôlées.")
    w("")
    dispo = [q for q in quetes if q.get("ic") == FONCTION and not fait(q["id"]) and q["niv"] <= niv_max
             and all(fait(p) for p in q["prev"]) and not q.get("rep")]
    par_section = collections.defaultdict(list)
    for q in dispo:
        g = genre(q)
        par_section[(g.get("section") or "Autres", g.get("cat") or g.get("nom") or "")].append(q)
    for (section, cat), qs in sorted(par_section.items()):
        w(f"### {section} — {cat}")
        w("")
        for q in sorted(qs, key=lambda q: q["niv"]):
            w(f"- niveau {q['niv']} : « {propre(q['fr'])} » (*{q['en']}*), {q.get('lieu')}")
        w("")

    # 5. Séries annexes
    w("## Raids, défis et séries annexes")
    w("")
    w("| Série | Faites | Total |")
    w("|---|---|---|")
    for gid in range(16, 34):
        qs = [q for q in quetes if q["genre"] == gid]
        if qs:
            w(f"| {genres[str(gid)]['nom']} | {sum(1 for q in qs if fait(q['id']))} | {len(qs)} |")
    w("")

    # 6. Vol
    w("## Vol : quêtes à vent éthéré par zone")
    w("")
    w("Seules les quêtes sont connues ; les vents éthérés ramassés sur le terrain ne sont pas lisibles.")
    w("")
    w("| Zone | Quêtes à vent éthéré faites | Restantes |")
    w("|---|---|---|")
    for z in zones:
        n = sum(1 for i in z["quetes"] if fait(i))
        manque = [propre(q_par_id[i]["fr"]) for i in z["quetes"] if not fait(i) and i in q_par_id]
        w(f"| {z['zone']} | {n}/{len(z['quetes'])} | {' ; '.join(manque)} |")
    w("")

    if sans:
        w("## Quêtes lues sans correspondance")
        w("")
        for it in sans:
            w(f"- {it['g']} : « {it['n']} »")
        w("")
    (D / "personnage" / "progression.md").write_text("\n".join(out), encoding="utf-8")
    (D / "personnage" / "quetes-ids.json").write_text(json.dumps(sorted(faites)), encoding="utf-8")
    print(f"{len(faites)} quêtes reliées, {len(douteux)} homonymes, {len(sans)} sans correspondance, "
          f"{len(dispo)} déblocages disponibles -> data/personnage/progression.md")


if __name__ == "__main__":
    main()
