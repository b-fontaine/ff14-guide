#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""Cherche des notes dans la base .kb à partir de mots.

Usage : uv run tools/kb_search.py [-n 12] [--base game|api] mots...
Les accents et la casse sont ignorés. Affiche les notes les mieux classées
avec leur chemin, leur résumé et l'index qui les référence.
"""
import argparse
import math
import re
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KB = ROOT / ".kb"


def norm(s):
    s = unicodedata.normalize("NFD", str(s or "").lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


STOP = set("""a au aux avec ce ces c ca cela comment d dans de des du elle en est et il j je l la le les leur
ma mes mon n ne on ou ou par pas pour qu que quel quelle quels quelles qui quoi s sa se ses si son sur ta te tes ton tu un une
vos votre vous y the a an to for of in is my how what which do i can and or on with""".split())

# Variantes et équivalents anglais courants -> terme de la base
SYN = {
    "healer": "soigneur", "heal": "soigneur", "tank": "tank", "dps": "dps", "beginner": "debuter", "debutant": "debuter",
    "dye": "teinture", "teindre": "teinture", "glamour": "mirage", "transmog": "mirage", "minion": "mascotte",
    "mount": "monture", "logement": "housing", "maison": "housing", "house": "housing", "appartement": "housing",
    "retainer": "servant", "leveling": "monter", "xp": "experience", "gil": "gils", "argent": "gils",
    "flying": "vol", "voler": "vol", "fly": "vol", "aether": "ethere", "current": "courant", "unlock": "debloquer",
    "craft": "artisanat", "crafting": "artisanat", "gathering": "recolte", "fishing": "pecheur", "pecher": "pecheur",
    "relic": "relique", "hunt": "chasse", "fate": "alea", "fates": "alea", "trial": "defi", "dungeon": "donjon",
    "raid": "raid", "squadron": "escouade", "tribe": "tribale", "weather": "meteo", "garden": "jardinage",
    "fils": "enfant", "fille": "enfant", "kid": "enfant", "child": "enfant", "ans": "enfant", "gamin": "enfant",
    "reprends": "reprise", "reprendre": "reprise", "retour": "reprise", "returning": "reprise", "pause": "reprise",
    "essai": "essai", "trial_": "essai", "free": "gratuit", "max": "maximum", "endgame": "maximum",
    "materia": "materia", "materias": "materia", "extraire": "extraction", "sertir": "sertissage",
    "chocobo": "chocobo", "compagnon": "compagnon", "coiffeur": "estheticien", "coiffure": "estheticien",
}


def stem(w):
    w = SYN.get(w, w)
    for suf in ("ements", "ement", "ations", "ation", "eurs", "euse", "eur", "ees", "es", "er", "ee", "s", "x", "e"):
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            return w[: -len(suf)]
    return w


def words(s):
    return {stem(w) for w in re.findall(r"[a-z0-9]+", norm(s)) if w not in STOP and not w.isdigit()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mots", nargs="+")
    ap.add_argument("-n", type=int, default=12)
    ap.add_argument("--base", choices=["game", "api"])
    a = ap.parse_args()
    q = sorted({w for m in a.mots for w in words(m)})

    idx_of = {}
    idx_score = {}
    for p in KB.glob("*/index/*.yaml"):
        d = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        w = words(" ".join([d.get("theme", ""), d.get("titre", ""), d.get("description", "")]
                           + [str(x) for x in d.get("mots_cles") or []]
                           + [str(x) for x in d.get("questions") or []]))
        s = 3 * sum(1 for t in q if t in w) / max(len(q), 1)
        for e in d.get("notes") or []:
            idx_of.setdefault(e["id"], []).append(d.get("theme"))
            idx_score[e["id"]] = max(idx_score.get(e["id"], 0), s)

    notes = []
    df = {}
    for p in KB.rglob("*.md"):
        if p.name == "CONVENTIONS.md":
            continue
        rel = p.relative_to(ROOT)
        if a.base and rel.parts[1] != a.base:
            continue
        text = p.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
        if not m:
            continue
        meta = yaml.safe_load(m.group(1)) or {}
        nid = meta.get("id", "")
        head = words(" ".join([nid, meta.get("titre", ""), meta.get("resume", "")]
                              + [str(t) for t in meta.get("tags") or []]))
        body = norm(m.group(2))
        counts = {t: len(re.findall(r"\b" + re.escape(t), body)) for t in q}
        for t in q:
            if t in head or counts[t]:
                df[t] = df.get(t, 0) + 1
        notes.append((rel, meta, nid, head, counts))

    # Poids d'un mot : plus il est rare dans la base, plus il compte
    n = max(len(notes), 1)
    idf = {t: math.log(1 + n / (1 + df.get(t, 0))) for t in q}
    top = max(idf.values(), default=1) or 1
    results = []
    for rel, meta, nid, head, counts in notes:
        score = 0.0
        for t in q:
            w = idf[t] / top
            if t in head:
                score += 5 * w
            score += min(counts[t], 5) * 0.6 * w
        score += idx_score.get(nid, 0) * 1.0
        if q and all(t in head or counts[t] for t in q):
            score += 3
        if meta.get("type") == "carrefour":
            score += 0.5
        if score > 0:
            results.append((score, rel, meta, idx_of.get(nid, [])))

    results.sort(key=lambda r: -r[0])
    for score, rel, meta, idx in results[: a.n]:
        print(f"{score:5.1f}  {rel}")
        print(f"       {meta.get('titre')} [{meta.get('fiabilite')}, patch {meta.get('patch')}]")
        print(f"       {meta.get('resume')}")
        if idx:
            print(f"       index : {', '.join(sorted(set(idx)))}")
    if not results:
        print("Aucune note trouvée.")


if __name__ == "__main__":
    main()
