#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Icônes des actions : numéros utiles, téléchargement depuis XIVAPI et réduction.

Les numéros viennent de site/src/data/maitrise.json (produit par site_data.py).
Les jobs en brouillon n'ont leurs icônes copiées que si JOBS_BROUILLONS est défini
(task dev) : une construction du site n'en emporte aucune.

Usage : uv run tools/icones.py [--strict]
"""
import http.client
import io
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cartes import _ecrire  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
MAITRISE_JSON = RACINE / "site" / "src" / "data" / "maitrise.json"
CACHE = RACINE / "data" / "cache" / "icones"
SORTIE = RACINE / "site" / "public" / "icones"
ADRESSE = "https://v2.xivapi.com/api/asset?path=ui/icon/{millier:06d}/{icone:06d}_hr1.tex&format=png"
TAILLE = (80, 80)
QUALITE = 90
PAUSE = 0.3


def icones_utiles(maitrise, brouillons):
    """Numéros distincts et triés des icônes de tous les paliers (jobs en brouillon : si `brouillons`)."""
    numeros = set()
    for guide in maitrise.values():
        if guide.get("brouillon") and not brouillons:
            continue
        for palier in guide.get("paliers", {}).values():
            for action in palier.get("sorts", []) + palier.get("autres", []):
                numeros.add(action["icone"])
    return sorted(numeros)


def adresse(icone):
    """Adresse de l'image d'une icône : 3141 -> ui/icon/003000/003141_hr1.tex."""
    return ADRESSE.format(millier=icone // 1000 * 1000, icone=icone)


def telecharger_xivapi(icone):
    """Octets du PNG d'une icône, depuis XIVAPI v2."""
    demande = urllib.request.Request(adresse(icone), headers={"User-Agent": "kb-tools"})
    with urllib.request.urlopen(demande, timeout=60) as reponse:
        return reponse.read()


def preparer(icones, cache, sortie, telecharger):
    """Garde l'original de chaque icône en cache et écrit sa version WebP.

    Supprime de `sortie` tout .webp qui n'est pas dans `icones` (le cache est gardé).
    Rend les numéros des icônes qui n'ont pas pu être préparées.
    """
    from PIL import Image

    voulues = {f"{i:06d}.webp" for i in icones}
    if sortie.exists():
        for ancien in sortie.glob("*.webp"):
            if ancien.name not in voulues:
                ancien.unlink()

    manquantes = []
    dernier_appel = None
    for icone in icones:
        nom = f"{icone:06d}"
        original = cache / f"{nom}.png"
        cible = sortie / f"{nom}.webp"
        try:
            if not original.exists():
                if dernier_appel is not None:
                    attente = PAUSE - (time.monotonic() - dernier_appel)
                    if attente > 0:
                        time.sleep(attente)
                try:
                    octets = telecharger(icone)
                finally:
                    dernier_appel = time.monotonic()
                Image.open(io.BytesIO(octets)).load()  # refuse ce qui n'est pas une image
                _ecrire(original, lambda f: f.write(octets))
            if not cible.exists():
                with Image.open(original) as image:
                    reduite = image.convert("RGBA").resize(TAILLE, Image.LANCZOS)
                _ecrire(cible, lambda f: reduite.save(f, "WEBP", quality=QUALITE))
        except (OSError, http.client.HTTPException, ValueError, Image.UnidentifiedImageError):
            manquantes.append(icone)
    return manquantes


def main(argv):
    strict = "--strict" in argv
    brouillons = bool(os.environ.get("JOBS_BROUILLONS"))
    maitrise = json.loads(MAITRISE_JSON.read_text(encoding="utf-8"))
    icones = icones_utiles(maitrise, brouillons)
    manquantes = preparer(icones, CACHE, SORTIE, telecharger_xivapi)
    prêtes = len(icones) - len(manquantes)
    print(f"{prêtes} icône(s) prête(s)")
    for icone in manquantes:
        print(f"AVERT icône manquante : {icone}")
    return 1 if strict and manquantes else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
