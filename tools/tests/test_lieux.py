from guide_perso import entree_lieu
from cache_jeu import entree_zone

CARTE = {"fields": {"Id": "w1f1/00", "OffsetX": 0, "OffsetY": 0, "SizeFactor": 100,
                    "PlaceName": {"fields": {"Name@fr": "Thanalan occidental"}}}}


def test_entree_lieu():
    e = entree_lieu({"IssuerStart": {"fields": {"Singular@fr": "Totonowa"}},
                     "IssuerLocation": {"fields": {"X": 85.0, "Z": -245.0, "Map": CARTE}}})
    assert e == {"pnj": "Totonowa", "lieu": "Thanalan occidental", "x": 23.2, "y": 16.6,
                 "carte": "w1f1/00", "facteur": 100}


def test_entree_lieu_sans_position():
    e = entree_lieu({"IssuerStart": None, "IssuerLocation": None})
    assert e == {"pnj": None, "lieu": None, "x": None, "y": None, "carte": None, "facteur": None}


def test_entree_zone():
    z = entree_zone({"Territory": {"fields": {"PlaceName": {"fields": {"Name@fr": "Les Marges"}},
                                              "Map": {"fields": {"Id": "g3f1/00", "SizeFactor": 100}}}},
                     "AetherCurrents": [{"fields": {"Quest": {"row_id": 68001}}}, {"fields": {"Quest": {"row_id": 0}}}]})
    assert z == {"zone": "Les Marges", "quetes": [68001], "carte": "g3f1/00", "facteur": 100}


def test_entree_zone_sans_nom():
    assert entree_zone({"Territory": None, "AetherCurrents": []}) is None
