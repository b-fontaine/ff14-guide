#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Cartes de zone : position d'un point sur l'image et nom de fichier d'une carte.

Pillow n'est importé que par la fonction de réduction des images : ce module
reste importable sans Pillow (par exemple depuis site_data.py).
"""
import re

_CARTE = re.compile(r"[a-z0-9]+/[0-9]+")


def position(coordonnee, facteur):
    """Pourcentage (0 à 100) d'une coordonnée le long d'un axe de la carte.

    facteur est le SizeFactor de la carte (100 = échelle normale). Rend None si
    la coordonnée ou le facteur est inconnu, ou si le point tombe hors de l'image.
    """
    if coordonnee is None or not facteur:
        return None
    pourcent = round((coordonnee - 1) * (facteur / 100) / 41 * 100, 2)
    if 0 <= pourcent <= 100:
        return pourcent
    return None


def nom_fichier(carte):
    """Nom du fichier image d'une carte : « w1f1/00 » devient « w1f1-00.webp »."""
    if not _CARTE.fullmatch(carte):
        raise ValueError(f"identifiant de carte invalide : {carte!r}")
    return carte.replace("/", "-") + ".webp"
