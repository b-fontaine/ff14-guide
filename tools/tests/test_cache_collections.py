import pytest

from cache_jeu import entree_collection, exiger_lignes, noms_par_anglais


def test_entree_collection():
    assert entree_collection(25, {"Singular@fr": "gros chocobo", "Singular@en": "fat chocobo"}) == \
        {"id": 25, "fr": "gros chocobo", "en": "fat chocobo"}


def test_entree_collection_sans_nom():
    assert entree_collection(3, {"Singular@fr": "", "Singular@en": ""}) is None


def test_noms_par_anglais_regroupe_et_normalise():
    lignes = [{"fields": {"Name@fr": "Thanalan méridional", "Name@en": "Southern Thanalan"}},
              {"fields": {"Name@fr": "Thanalan méridional", "Name@en": "southern thanalan"}},
              {"fields": {"Name@fr": "", "Name@en": "X"}}]
    assert noms_par_anglais(lignes, "Name@fr", "Name@en") == {"southern thanalan": ["Thanalan méridional"]}


def test_exiger_lignes_refuse_une_table_vide():
    with pytest.raises(SystemExit, match="Mount"):
        exiger_lignes("Mount", [])
    with pytest.raises(SystemExit, match="ENpcResident"):
        exiger_lignes("ENpcResident", {})


def test_exiger_lignes_rend_la_table_pleine():
    assert exiger_lignes("Companion", [{"id": 1}]) == [{"id": 1}]
