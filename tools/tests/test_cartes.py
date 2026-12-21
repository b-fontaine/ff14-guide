import pytest
from cartes import nom_fichier, position

def test_position_zone_ouverte():          # Totonowa, Thanalan occidental
    assert position(23.2, 100) == 54.15
    assert position(16.6, 100) == 38.05

def test_position_ville_et_zone_heavensward():
    assert position(6.6, 200) == 27.32
    assert position(30.6, 95) == 68.59

def test_position_hors_image_ou_inconnue():
    assert position(43.0, 100) is None      # au-delà du bord
    assert position(0.5, 100) is None       # avant le bord
    assert position(None, 100) is None
    assert position(12.0, None) is None
    assert position(12.0, 0) is None

def test_nom_fichier():
    assert nom_fichier("w1f1/00") == "w1f1-00.webp"

@pytest.mark.parametrize("mauvais", ["", "../etc/passwd", "w1f1/00/..", "a b/00", "w1f1"])
def test_nom_fichier_refuse(mauvais):
    with pytest.raises(ValueError):
        nom_fichier(mauvais)
