#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""Resynchronise les résumés des index sur les notes, puis régénère les familles et .kb/index.yaml.

Usage : uv run tools/kb_index.py
"""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KB = ROOT / ".kb"

BASES = {
    "game": "Connaissances de jeu : guides par public, extensions, rôles, jobs, métiers, systèmes, vol, reliques.",
    "api": "Connaissances techniques : données du jeu, état du personnage, outils de l'éditeur, synchronisation.",
}


FAMILLES = {
    ("game", "guides"): "Guides par public : débuter, essai gratuit, reprise, niveau maximum, enfants.",
    ("game", "extension"): "Progression extension par extension, d'A Realm Reborn à Dawntrail, et préparation d'Evercold.",
    ("game", "role"): "Les cinq rôles, les notions de combat et l'entraînement.",
    ("game", "glossaire"): "Lexique français ↔ anglais du jeu et du jargon.",
    ("game", "job"): "Chaque job de combat : déblocage, compétences, rotation, statistiques.",
    ("game", "artisanat"): "Disciples de la main : fonctionnement, métiers, leveling, livraisons.",
    ("game", "recolte"): "Disciples de la terre : mineur, botaniste, pêcheur, réduction éthérée.",
    ("game", "systeme"): "Systèmes à débloquer : montures, compagnies, mirages, donjons, logement, zones d'exploration…",
    ("game", "vol"): "Vents éthérés et vol, zone par zone, avec coordonnées.",
    ("game", "relique"): "Armes et outils reliques de chaque extension.",
    ("game", "instance"): "Guides de combat des donjons, défis et raids publiés sur le site.",
    ("api", "donnees"): "Accès aux données du jeu : XIVAPI, Garland Tools, Teamcraft, datamining, Universalis, FFLogs.",
    ("api", "personnage"): "Lire l'état d'un personnage : Lodestone, collections, vérification du propriétaire.",
    ("api", "editeur"): "Outils de Square Enix : Lodestone, base de données, classements, forums, boutique, Station Mog.",
    ("api", "synchronisation"): "Synchroniser ces sources avec une base locale.",
}


def note_meta():
    """id -> (chemin, résumé) lus dans l'en-tête de chaque note."""
    out = {}
    for p in KB.rglob("*.md"):
        m = re.match(r"^---\n(.*?)\n---\n", p.read_text(encoding="utf-8"), re.S)
        if not m:
            continue
        meta = yaml.safe_load(m.group(1)) or {}
        if meta.get("id"):
            out[meta["id"]] = (str(p.relative_to(ROOT)), meta.get("resume"))
    return out


def sync_resumes():
    """Aligne le résumé et le chemin de chaque entrée d'index sur l'en-tête de la note."""
    notes = note_meta()
    changed = 0
    for base in BASES:
        for p in sorted((KB / base / "index").glob("*.yaml")):
            d = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
            dirty = False
            for e in d.get("notes") or []:
                if e.get("id") not in notes:
                    continue
                chemin, resume = notes[e["id"]]
                if resume and e.get("resume") != resume:
                    e["resume"] = resume
                    dirty = True
                    changed += 1
                if e.get("chemin") != chemin:
                    e["chemin"] = chemin
                    dirty = True
            if dirty:
                p.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=160), encoding="utf-8")
    print(f"{changed} résumé(s) d'index resynchronisé(s)")


def main():
    sync_resumes()
    groups = {}
    for base in BASES:
        for p in sorted((KB / base / "index").glob("*.yaml")):
            d = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
            groups.setdefault((base, p.stem.split("-")[0]), []).append(
                {
                    "theme": d.get("theme"),
                    "chemin": str(p.relative_to(ROOT)),
                    "titre": d.get("titre"),
                    "description": d.get("description"),
                    "mots_cles": d.get("mots_cles") or [],
                    "notes": len(d.get("notes") or []),
                }
            )
    familles = []
    for base in BASES:
        out_dir = KB / base / "familles"
        out_dir.mkdir(exist_ok=True)
        for old in out_dir.glob("*.yaml"):
            old.unlink()
    for (base, fam), entries in groups.items():
        path = KB / base / "familles" / f"{fam}.yaml"
        desc = FAMILLES.get((base, fam), "")
        path.write_text(
            yaml.safe_dump(
                {"famille": fam, "base": base, "description": desc, "index": entries},
                allow_unicode=True, sort_keys=False, width=140,
            ),
            encoding="utf-8",
        )
        familles.append(
            {
                "famille": fam,
                "base": base,
                "chemin": str(path.relative_to(ROOT)),
                "description": desc,
                "index": len(entries),
                "notes": sum(e["notes"] for e in entries),
                "themes": [e["theme"] for e in entries],
            }
        )
    out = {
        "titre": "Index racine de la base de connaissances FF14",
        "usage": (
            "1) choisir une famille ci-dessous ; 2) ouvrir son fichier 'chemin' pour voir ses index (titre, description, mots_cles) ; "
            "3) ouvrir l'index voulu (.kb/<base>/index/<theme>.yaml) ; 4) lire les notes listées. "
            "Recherche par mots : uv run tools/kb_search.py <mots>."
        ),
        "patch": "7.58",
        "maj": "2026-12-06",
        "bases": BASES,
        "familles": familles,
    }
    (KB / "index.yaml").write_text(
        yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=140), encoding="utf-8"
    )
    print(f"{len(familles)} familles, {sum(f['index'] for f in familles)} index listés")


if __name__ == "__main__":
    main()
