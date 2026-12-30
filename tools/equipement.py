"""Calculs de la rubrique Équipement : paliers de vivacité et effet des points.

Aucun appel réseau ni lecture de fichier. Les valeurs par défaut sont celles
du niveau 100 (voir l'annexe de la conception de la rubrique).
"""

# Niveau 100 : valeur minimale d'une statistique secondaire, diviseur de niveau.
SUB_NIVEAU_100 = 420
DIV_NIVEAU_100 = 2780
# Délai de base entre deux actions, en millisecondes, et bornes des paliers.
BASE_MS = 2500
DELAI_PLUS_LENT = 2.50
DELAI_PLUS_RAPIDE = 2.40
POINTS_PAR_DEFAUT = 54

# Coefficient k de chaque statistique ; chaque marche vaut 0,1 point de pourcentage.
COEFFICIENTS = {
    "critique": 200,
    "coup-direct": 550,
    "determination": 130,
    "tenacite": 100,
}


def _delai(points: int, sub: int, div: int, base_ms: int) -> float:
    """Délai entre deux actions (en secondes) pour un nombre de points de vivacité."""
    f = 1000 + 130 * (points - sub) // div
    return ((2000 - f) * base_ms // 1000) // 10 / 100


def marches_vivacite(
    sub: int = SUB_NIVEAU_100,
    div: int = DIV_NIVEAU_100,
    base_ms: int = BASE_MS,
    plus_lent: float = DELAI_PLUS_LENT,
    plus_rapide: float = DELAI_PLUS_RAPIDE,
) -> list[dict]:
    """Un palier par centième de seconde, du plus lent au plus rapide.

    `seuil` est le premier nombre de points qui donne ce délai.
    """
    marches = []
    vus = set()
    points = sub
    while True:
        delai = _delai(points, sub, div, base_ms)
        if delai < plus_rapide:
            break
        if delai <= plus_lent and delai not in vus:
            vus.add(delai)
            marches.append({"delai": delai, "seuil": points})
        points += 1
    return marches


def effet_points(
    stat: str,
    points: int = POINTS_PAR_DEFAUT,
    sub: int = SUB_NIVEAU_100,
    div: int = DIV_NIVEAU_100,
) -> tuple[float, float]:
    """Écart minimal et maximal, en points de pourcentage, gagné avec `points`.

    Le nombre de marches gagnées est ⌊k × points / div⌋, ou ce nombre plus un
    selon l'endroit où l'on part ; chaque marche vaut 0,1 point. `sub` ne change
    pas ce nombre : il est accepté pour rester symétrique avec les formules.
    """
    if stat not in COEFFICIENTS:
        raise ValueError(f"statistique inconnue : {stat!r}")
    marches = COEFFICIENTS[stat] * points // div
    return round(marches / 10, 1), round((marches + 1) / 10, 1)
