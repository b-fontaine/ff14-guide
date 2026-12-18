#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""Vérifie la cohérence de la base .kb : en-têtes, liens, sources, index.

Usage : uv run tools/kb_check.py [--stats]
Code de sortie 1 s'il y a des erreurs.
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KB = ROOT / ".kb"
REQUIRED = ["id", "titre", "type", "resume", "tags", "patch", "maj", "fiabilite", "sources", "liens"]
TYPES = {"fiche", "pas-a-pas", "carrefour", "reference", "glossaire"}
LINK = re.compile(r"\[\[([^\]|#]+)(?:[#|][^\]]*)?\]\]")
LABEL = re.compile(r"\[([ORVM?])\]")
PERISSABLE = re.compile(r"Evercold|\b8\.0\b|poétique", re.I)
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)


_ANCHORS = {}


def anchors_of(f):
    """Ancres d'un fichier de sources : titres Markdown et balises <a id>."""
    if f not in _ANCHORS:
        ids = set()
        for line in (ROOT / f).read_text(encoding="utf-8").split("\n"):
            m = re.match(r"^#{1,6}\s+(.*)$", line)
            if m:
                h = re.sub(r"[^\w\- ]", "", m.group(1).strip().lower())
                ids.add(h.replace(" ", "-"))
            ids |= set(re.findall(r'<a id="([^"]+)"', line))
        _ANCHORS[f] = ids
    return _ANCHORS[f]


def note_files():
    for p in sorted(KB.rglob("*.md")):
        if p.name == "CONVENTIONS.md":
            continue
        yield p


def main():
    errors, warnings = [], []
    notes = {}
    bodies = {}
    for p in note_files():
        rel = p.relative_to(ROOT)
        text = p.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
        if not m:
            errors.append(f"{rel}: en-tête YAML absent")
            continue
        try:
            meta = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError as e:
            errors.append(f"{rel}: YAML invalide ({e})")
            continue
        expected = ".".join(p.relative_to(KB).with_suffix("").parts)
        for k in REQUIRED:
            if k not in meta:
                errors.append(f"{rel}: champ manquant '{k}'")
        if meta.get("id") != expected:
            errors.append(f"{rel}: id '{meta.get('id')}' attendu '{expected}'")
        if meta.get("type") not in TYPES:
            errors.append(f"{rel}: type inconnu '{meta.get('type')}'")
        for s in meta.get("sources") or []:
            if isinstance(s, str) and s.startswith("sources/"):
                f, _, anchor = s.partition("#")
                if not (ROOT / f).exists():
                    errors.append(f"{rel}: source locale introuvable '{s}'")
                elif anchor and anchor not in anchors_of(f):
                    errors.append(f"{rel}: ancre introuvable '{s}'")
        if not meta.get("sources"):
            warnings.append(f"{rel}: aucune source")
        body = m.group(2)
        n = body.count("\n")
        if n > 90:
            warnings.append(f"{rel}: {n} lignes, à découper")
        notes[expected] = (rel, meta)
        bodies[expected] = body

    incoming = {k: 0 for k in notes}
    for nid, body in bodies.items():
        rel, meta = notes[nid]
        found = set(LINK.findall(CODE.sub("", body)))
        declared = set(meta.get("liens") or [])
        for t in found | declared:
            if t not in notes:
                errors.append(f"{rel}: lien vers note inexistante '{t}'")
            elif t != nid:
                incoming[t] += 1
        if found - declared:
            warnings.append(f"{rel}: liens du corps absents de 'liens': {sorted(found - declared)}")
        if not found:
            warnings.append(f"{rel}: aucun lien sortant")
        labels = [f"[{x}]" for x in LABEL.findall(body)]
        fia = str(meta.get("fiabilite"))
        if labels and fia in "ORVM?" and f"[{fia}]" not in labels:
            warnings.append(f"{rel}: fiabilite '{fia}' absente du corps")
        if not labels and meta.get("type") != "carrefour":
            warnings.append(f"{rel}: aucune étiquette de fiabilité dans le corps")
        if PERISSABLE.search(body) and not meta.get("perime_apres"):
            warnings.append(f"{rel}: mentionne Evercold ou les poétiques sans 'perime_apres'")
    for nid, c in incoming.items():
        if c == 0:
            warnings.append(f"{notes[nid][0]}: aucun lien entrant")

    indexed = set()
    themes = {}
    idx_files = sorted(KB.glob("*/index/*.yaml"))
    for p in idx_files:
        rel = p.relative_to(ROOT)
        try:
            d = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError as e:
            errors.append(f"{rel}: YAML invalide ({e})")
            continue
        for k in ("theme", "titre", "description", "notes"):
            if k not in d:
                errors.append(f"{rel}: champ manquant '{k}'")
        themes[d.get("theme")] = (rel, d)
        entries = d.get("notes") or []
        if len(entries) > 45:
            warnings.append(f"{rel}: {len(entries)} entrées, index à découper")
        for e in entries:
            nid = e.get("id")
            if nid not in notes:
                errors.append(f"{rel}: note inexistante '{nid}'")
                continue
            indexed.add(nid)
            if e.get("chemin") != str(notes[nid][0]):
                errors.append(f"{rel}: chemin incorrect pour '{nid}'")
            if e.get("resume") != notes[nid][1].get("resume"):
                errors.append(f"{rel}: résumé désynchronisé pour '{nid}' (lancer tools/kb_index.py)")
    for rel, d in themes.values():
        for t in d.get("voir_aussi") or []:
            if t not in themes:
                errors.append(f"{rel}: voir_aussi vers index inconnu '{t}'")
    for nid in sorted(set(notes) - indexed):
        errors.append(f"{notes[nid][0]}: note absente de tout index")

    root_idx = KB / "index.yaml"
    if root_idx.exists():
        d = yaml.safe_load(root_idx.read_text(encoding="utf-8")) or {}
        listed = set()
        for f in d.get("familles") or []:
            fp = ROOT / f.get("chemin", "")
            if not fp.exists():
                errors.append(f".kb/index.yaml: famille introuvable '{f.get('chemin')}'")
                continue
            fd = yaml.safe_load(fp.read_text(encoding="utf-8")) or {}
            listed |= {e.get("chemin") for e in fd.get("index") or []}
        for p in idx_files:
            if str(p.relative_to(ROOT)) not in listed:
                errors.append(f"index absent des familles '{p.relative_to(ROOT)}' (lancer tools/kb_index.py)")
        for c in listed:
            if not (ROOT / c).exists():
                errors.append(f"famille : index introuvable '{c}'")
    elif idx_files:
        errors.append(".kb/index.yaml absent (lancer tools/kb_index.py)")

    if "--stats" in sys.argv:
        print(f"notes: {len(notes)}  index: {len(idx_files)}")
    for w in warnings:
        print("AVERT ", w)
    for e in errors:
        print("ERREUR", e)
    print(f"{len(errors)} erreur(s), {len(warnings)} avertissement(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
