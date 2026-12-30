"""Tests des calculs de l'équipement : paliers de vivacité et effet des points."""
import pytest

from equipement import effet_points, marches_vivacite


def test_marches_vivacite():
    m = marches_vivacite()
    assert [x["delai"] for x in m] == [2.5, 2.49, 2.48, 2.47, 2.46, 2.45, 2.44, 2.43, 2.42, 2.41, 2.4]
    assert [x["seuil"] for x in m] == [420, 442, 527, 613, 698, 784, 870, 955, 1041, 1126, 1212]


def test_effet_de_54_points():
    assert effet_points("critique") == (0.3, 0.4)
    assert effet_points("coup-direct") == (1.0, 1.1)
    assert effet_points("determination") == (0.2, 0.3)
    assert effet_points("tenacite") == (0.1, 0.2)


def test_statistique_inconnue():
    with pytest.raises(ValueError):
        effet_points("vivacite")
