#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Cartes de zone : position d'un point, nom de fichier, téléchargement et réduction.

Pillow n'est importé que par les fonctions qui traitent les images : ce module
reste importable sans Pillow (par exemple depuis site_data.py).

Les cartes et salles que seules des instances en brouillon citent ne sont copiées
que si JOBS_BROUILLONS vaut 1 (même règle que le site, site/src/lib/instances.ts).

Usage : uv run tools/cartes.py [--strict]
"""
import http.client
import json
import os
import re
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
CARTES_JSON = RACINE / "site" / "src" / "data" / "cartes.json"
CACHE = RACINE / "data" / "cache" / "cartes"
SORTIE = RACINE / "site" / "public" / "cartes"
ADRESSE = "https://v2.xivapi.com/api/asset/map/"
TAILLE = (1024, 1024)
QUALITE = 80
TAILLE_SALLE = 640
COTE_MIN = 8  # côté minimal du recadrage d'une salle, en % (contrôlé aussi par tools/instances.py)
INSTANCES_JSON = RACINE / "site" / "src" / "data" / "instances.json"
PAUSE = 1.0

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


def nom_recadrage(carte, salle):
    """Nom du fichier d'un recadrage de salle : une décimale pour le centre et le côté."""
    return nom_fichier(carte)[:-len(".webp")] + f"_x{salle['x']:.1f}_y{salle['y']:.1f}_c{salle['cote']:.1f}.webp"


def _ecrire(destination, ecrire):
    """Écrit via un fichier temporaire du même dossier, puis remplace atomiquement."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    descripteur, temporaire = tempfile.mkstemp(dir=destination.parent, suffix=".tmp")
    try:
        with os.fdopen(descripteur, "wb") as fichier:
            ecrire(fichier)
        os.chmod(temporaire, 0o644)  # mkstemp crée en 0600
        os.replace(temporaire, destination)
    except BaseException:
        Path(temporaire).unlink(missing_ok=True)
        raise


def telecharger_xivapi(carte):
    """Octets de l'image d'une carte, depuis XIVAPI v2."""
    demande = urllib.request.Request(ADRESSE + carte, headers={"User-Agent": "kb-tools"})
    with urllib.request.urlopen(demande, timeout=60) as reponse:
        return reponse.read()


def preparer(cartes, cache, sortie, telecharger):
    """Garde l'original de chaque carte en cache et écrit sa version réduite.

    Rend les identifiants des cartes qui n'ont pas pu être préparées.
    """
    import io

    from PIL import Image

    manquantes = []
    dernier_appel = None
    for carte in cartes:
        nom = nom_fichier(carte)
        original = cache / nom.replace(".webp", ".jpg")
        cible = sortie / nom
        try:
            if not original.exists():
                if dernier_appel is not None:
                    attente = PAUSE - (time.monotonic() - dernier_appel)
                    if attente > 0:
                        time.sleep(attente)
                try:
                    octets = telecharger(carte)
                finally:
                    dernier_appel = time.monotonic()
                Image.open(io.BytesIO(octets)).load()  # refuse ce qui n'est pas une image
                _ecrire(original, lambda f: f.write(octets))
            if not cible.exists():
                with Image.open(original) as image:
                    reduite = image.convert("RGB").resize(TAILLE, Image.LANCZOS)
                _ecrire(cible, lambda f: reduite.save(f, "WEBP", quality=QUALITE))
        except (OSError, http.client.HTTPException, ValueError, Image.UnidentifiedImageError):
            manquantes.append(carte)
    return manquantes


def boite(salle, taille):
    """Boîte de recadrage (gauche, haut, droite, bas) en pixels d'une image carrée de côté taille.

    x, y et cote sont des pourcentages de l'image : le carré est centré sur (x, y).
    Lève ValueError si la boîte sort de l'image ou si le côté est inférieur à COTE_MIN %.
    """
    if salle["cote"] < COTE_MIN:
        raise ValueError(f"côté de salle trop petit : {salle['cote']}")
    moitie = salle["cote"] / 2
    gauche, droite = salle["x"] - moitie, salle["x"] + moitie
    haut, bas = salle["y"] - moitie, salle["y"] + moitie
    if min(gauche, haut) < 0 or max(droite, bas) > 100:
        raise ValueError(f"salle hors de l'image : {salle}")
    return tuple(round(v * taille / 100) for v in (gauche, haut, droite, bas))


def preparer_salles(salles, cache, sortie):
    """Recadre chaque salle dans l'original de sa carte, en cache, et écrit le fichier.

    Ne télécharge rien. Rend les fichiers qui n'ont pas pu être écrits.
    """
    from PIL import Image

    manquantes = []
    for salle in salles:
        cible = sortie / salle["fichier"]
        if cible.exists():
            continue
        original = cache / nom_fichier(salle["carte"]).replace(".webp", ".jpg")
        try:
            with Image.open(original) as image:
                image = image.convert("RGB")
                recadree = image.crop(boite(salle, image.width)).resize((TAILLE_SALLE, TAILLE_SALLE), Image.LANCZOS)
            _ecrire(cible, lambda f: recadree.save(f, "WEBP", quality=QUALITE))
        except (OSError, ValueError, Image.UnidentifiedImageError):
            manquantes.append(salle["fichier"])
    return manquantes


def _salles(instances, brouillons):
    """Salles distinctes citées par les boss des instances (sans carte : ignorées ; brouillons : si `brouillons`)."""
    vues = {}
    for instance in instances:
        if instance.get("brouillon") and not brouillons:
            continue
        for difficulte in instance["difficultes"]:
            for boss in difficulte["boss"]:
                salle = boss.get("salle")
                if salle and salle.get("fichier"):
                    vues[salle["fichier"]] = salle
    return list(vues.values())


def main(argv):
    strict = "--strict" in argv
    brouillons = os.environ.get("JOBS_BROUILLONS") == "1"
    cartes = {carte: v for carte, v in json.loads(CARTES_JSON.read_text(encoding="utf-8")).items()
              if brouillons or not v.get("brouillon")}
    manquantes = preparer(cartes, CACHE, SORTIE, telecharger_xivapi)
    prêtes = len(cartes) - len(manquantes)
    poids = sum(p.stat().st_size for p in SORTIE.glob("*.webp")) if SORTIE.exists() else 0
    print(f"{prêtes} carte(s) prête(s), {poids / 1024:.0f} ko au total")
    for carte in manquantes:
        print(f"AVERT carte manquante : {carte}")
    salles_manquantes = []
    if INSTANCES_JSON.exists():
        instances = json.loads(INSTANCES_JSON.read_text(encoding="utf-8"))
        salles_manquantes = preparer_salles(_salles(instances, brouillons), CACHE, SORTIE)
        for fichier in salles_manquantes:
            print(f"AVERT salle manquante : {fichier}")
    return 1 if strict and (manquantes or salles_manquantes) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
