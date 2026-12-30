"""Tests de la résolution du catalogue des montures et mascottes."""
import copy

import pytest

from guide_perso import norm
from montures_mascottes import PALIERS, ErreurCatalogue, construire

MONTURES = [
    {"id": 25, "fr": "gros chocobo", "en": "fat chocobo"},
    {"id": 1, "fr": "Bombe", "en": "Bomb"},
    {"id": 2, "fr": "Bombe bis", "en": "Bomb"},
]
MASCOTTES = [{"id": 151, "fr": "Carbuncle péridot", "en": "Peridot Carbuncle"}]
LIEUX = {norm("The Gold Saucer"): ["Gold Saucer"], norm("Ul'dah"): ["Ul'dah", "Uldah"]}
PNJ = {norm("Gold Saucer Attendant"): ["Préposé du Gold Saucer"]}

QUETES = {
    "It Could Happen to You": {
        "id": 66000, "fr": "Un coup de chance", "en": "It Could Happen to You",
        "niv": 15, "chapitre": 0, "essai": True, "pnj": "X", "lieu": "Y", "x": 1.0, "y": 2.0,
    },
    "Later": {
        "id": 66001, "fr": "Plus tard", "en": "Later",
        "niv": 30, "chapitre": 2, "essai": False, "pnj": "X", "lieu": "Y", "x": 1.0, "y": 2.0,
    },
    "Earlier": {
        "id": 66002, "fr": "Avant", "en": "Earlier",
        "niv": 30, "chapitre": 1, "essai": False, "pnj": "X", "lieu": "Y", "x": 1.0, "y": 2.0,
    },
}


def _quete(nom):
    return QUETES.get(nom)


def _note(chemin):
    return chemin != "absente.md"


def _catalogue():
    return {
        "familles": [
            {"id": "gold-saucer", "titre": "Au Gold Saucer", "intro": "Intro.", "palier": 2,
             "comment": "Au Gold Saucer.", "note": "game/gs.md", "ouvre_par": "It Could Happen to You"},
            {"id": "gils", "titre": "Contre des gils", "intro": "Intro.", "palier": 1,
             "comment": "Chez un marchand.", "note": "game/gils.md"},
        ],
        "entrees": [
            {"type": "monture", "en": "Fat Chocobo", "famille": "gold-saucer", "note": "game/gs.md",
             "fiab": "R", "cout": {"n": 200000, "monnaie": "PGS"}},
            {"type": "mascotte", "en": "Peridot Carbuncle", "famille": "gils", "note": "game/gils.md",
             "fiab": "V", "palier": 1, "comment": "Chez un marchand."},
            {"type": "monture", "en": "Bomb", "id": 1, "famille": "gils", "note": "game/gils.md",
             "fiab": "M"},
        ],
    }


def _construire(cat=None):
    return construire(cat or _catalogue(), MONTURES, MASCOTTES, LIEUX, PNJ, _quete, _note)


def _entree(donnees, id_):
    return next(e for e in donnees["entrees"] if e["id"] == id_)


def test_paliers_libelles():
    assert PALIERS == {
        1: "En suivant le jeu", 2: "Régulier, seul", 3: "Long ou à plusieurs",
        4: "Peu réaliste en une heure par soir", 5: "Payant ou fermé",
    }
    donnees, _ = _construire()
    assert donnees["paliers"]["1"] == "En suivant le jeu"


def test_nom_anglais_normalise():
    donnees, _ = _construire()
    e = _entree(donnees, "c:m25")
    assert e["fr"] == "gros chocobo" and e["en"] == "fat chocobo"
    assert _entree(donnees, "c:p151")["fr"] == "Carbuncle péridot"


def test_nom_anglais_inconnu():
    cat = _catalogue()
    cat["entrees"][0]["en"] = "Fat Chocobu"
    with pytest.raises(ErreurCatalogue, match="Fat Chocobu"):
        _construire(cat)


def test_nom_anglais_ambigu():
    cat = _catalogue()
    del cat["entrees"][2]["id"]
    with pytest.raises(ErreurCatalogue, match="id"):
        _construire(cat)
    cat["entrees"][2]["id"] = 2
    donnees, _ = _construire(cat)
    assert _entree(donnees, "c:m2")["fr"] == "Bombe bis"


def test_id_ne_designe_pas_le_bon_nom():
    cat = _catalogue()
    cat["entrees"][2]["id"] = 25
    with pytest.raises(ErreurCatalogue, match="Bomb"):
        _construire(cat)
    cat["entrees"][2]["id"] = 999
    with pytest.raises(ErreurCatalogue, match="Bomb"):
        _construire(cat)


def test_entree_en_double():
    cat = _catalogue()
    cat["entrees"].append(copy.deepcopy(cat["entrees"][0]))
    with pytest.raises(ErreurCatalogue, match="Fat Chocobo"):
        _construire(cat)


def test_famille_inconnue():
    cat = _catalogue()
    cat["entrees"][0]["famille"] = "nulle-part"
    with pytest.raises(ErreurCatalogue, match="Fat Chocobo"):
        _construire(cat)


@pytest.mark.parametrize("palier", [0, 6])
def test_palier_hors_bornes(palier):
    cat = _catalogue()
    cat["entrees"][1]["palier"] = palier
    with pytest.raises(ErreurCatalogue, match="Peridot Carbuncle"):
        _construire(cat)


def test_fiab_invalide():
    cat = _catalogue()
    cat["entrees"][0]["fiab"] = "Z"
    with pytest.raises(ErreurCatalogue, match="Fat Chocobo"):
        _construire(cat)


def test_note_absente():
    cat = _catalogue()
    cat["entrees"][0]["note"] = "absente.md"
    with pytest.raises(ErreurCatalogue, match="Fat Chocobo"):
        _construire(cat)


def test_type_invalide():
    cat = _catalogue()
    cat["entrees"][0]["type"] = "vaisseau"
    with pytest.raises(ErreurCatalogue, match="Fat Chocobo"):
        _construire(cat)


def test_palier_et_comment_herites_de_la_famille():
    donnees, _ = _construire()
    e = _entree(donnees, "c:m25")
    assert e["palier"] == 2 and e["comment"] == "Au Gold Saucer."
    assert donnees["familles"][0]["palier"] == 2


def test_palier_et_comment_de_l_entree_priment():
    cat = _catalogue()
    cat["entrees"][0].update(palier=4, comment="Propre.")
    e = _entree(_construire(cat)[0], "c:m25")
    assert e["palier"] == 4 and e["comment"] == "Propre."


def test_palier_absent_partout():
    cat = _catalogue()
    del cat["familles"][0]["palier"]
    with pytest.raises(ErreurCatalogue, match="Fat Chocobo"):
        _construire(cat)


def test_comment_absent_partout():
    cat = _catalogue()
    del cat["familles"][0]["comment"]
    with pytest.raises(ErreurCatalogue, match="Fat Chocobo"):
        _construire(cat)


def test_exigence_de_la_famille():
    e = _entree(_construire()[0], "c:m25")
    assert e["exigence"] == {"niv": 15, "ch": 0, "essai": True}
    assert e["quetes"] == []


def test_exigence_de_l_entree_prime_sur_la_famille():
    cat = _catalogue()
    cat["entrees"][0]["ouvre_par"] = "Later"
    assert _entree(_construire(cat)[0], "c:m25")["exigence"] == {"niv": 30, "ch": 2, "essai": False}


def test_exigence_la_plus_basse_des_quetes():
    cat = _catalogue()
    cat["entrees"][0]["quete"] = ["Later", "Earlier"]
    e = _entree(_construire(cat)[0], "c:m25")
    assert e["exigence"] == {"niv": 30, "ch": 1, "essai": False}
    assert [q["en"] for q in e["quetes"]] == ["Later", "Earlier"]


def test_quete_chaine_prime_sur_ouvre_par():
    cat = _catalogue()
    cat["entrees"][0]["quete"] = "Later"
    e = _entree(_construire(cat)[0], "c:m25")
    assert e["exigence"]["niv"] == 30


def test_sans_exigence():
    assert _entree(_construire()[0], "c:p151")["exigence"] is None


def test_quete_inconnue_avertit():
    cat = _catalogue()
    cat["entrees"][0]["quete"] = "Nope"
    donnees, avert = _construire(cat)
    e = _entree(donnees, "c:m25")
    assert e["quetes"] == [] and e["exigence"] == {"niv": 15, "ch": 0, "essai": True}
    assert any("Nope" in a and "Fat Chocobo" in a for a in avert)


def test_ouvre_par_inconnu_avertit():
    cat = _catalogue()
    cat["entrees"][0]["ouvre_par"] = "Nope"
    donnees, avert = _construire(cat)
    assert _entree(donnees, "c:m25")["exigence"] is None
    assert any("Nope" in a for a in avert)


def test_marchand_et_lieu_traduits():
    cat = _catalogue()
    cat["entrees"][0].update(marchand_en="Gold Saucer Attendant", lieu_en="The Gold Saucer")
    donnees, avert = _construire(cat)
    e = _entree(donnees, "c:m25")
    assert e["marchand"] == "Préposé du Gold Saucer" and e["lieu"] == "Gold Saucer"
    assert avert == []


def test_marchand_inconnu_et_lieu_ambigu():
    cat = _catalogue()
    cat["entrees"][0].update(marchand_en="Nobody", lieu_en="Ul'dah")
    donnees, avert = _construire(cat)
    e = _entree(donnees, "c:m25")
    assert e["marchand"] is None and e["lieu"] is None
    assert len([a for a in avert if "Fat Chocobo" in a]) == 2


def test_champs_facultatifs_par_defaut():
    e = _entree(_construire()[0], "c:p151")
    assert e["cout"] is None and e["marchand"] is None and e["lieu"] is None
    assert e["spoiler"] is False and e["places"] is None
    e = _entree(_construire()[0], "c:m25")
    assert e["cout"] == {"n": 200000, "monnaie": "PGS"}


def test_entree_sans_nom_anglais():
    cat = _catalogue()
    del cat["entrees"][0]["en"]
    with pytest.raises(ErreurCatalogue, match="sans champ « en »"):
        _construire(cat)


def test_famille_sans_id():
    cat = _catalogue()
    del cat["familles"][0]["id"]
    with pytest.raises(ErreurCatalogue, match="sans champ « id »"):
        _construire(cat)


def test_famille_en_double():
    cat = _catalogue()
    cat["familles"][1]["id"] = "gold-saucer"
    with pytest.raises(ErreurCatalogue, match="gold-saucer"):
        _construire(cat)


def test_sans_prerequis_donne_l_exigence_minimale():
    cat = _catalogue()
    cat["entrees"][1]["sans_prerequis"] = True
    e = _entree(_construire(cat)[0], "c:p151")
    assert e["exigence"] == {"niv": 1, "ch": 0, "essai": True}


def test_sans_prerequis_absent_laisse_l_exigence_vide():
    assert _entree(_construire()[0], "c:p151")["exigence"] is None


@pytest.mark.parametrize("champ,valeur", [("quete", "Later"), ("ouvre_par", "Later")])
def test_sans_prerequis_et_quete_ou_ouvre_par_refuse(champ, valeur):
    cat = _catalogue()
    cat["entrees"][1]["sans_prerequis"] = True
    cat["entrees"][1][champ] = valeur
    with pytest.raises(ErreurCatalogue, match="sans_prerequis"):
        _construire(cat)


def test_sans_prerequis_ne_prime_pas_sur_l_ouvre_par_de_la_famille():
    cat = _catalogue()
    cat["entrees"][0]["sans_prerequis"] = True
    assert _entree(_construire(cat)[0], "c:m25")["exigence"] == {"niv": 15, "ch": 0, "essai": True}


def test_cle_inconnue_d_entree_refusee():
    cat = _catalogue()
    cat["entrees"][0]["commment"] = "Faute de frappe."
    with pytest.raises(ErreurCatalogue, match="Fat Chocobo.*commment"):
        _construire(cat)


def test_cle_inconnue_de_famille_refusee():
    cat = _catalogue()
    cat["familles"][0]["paliers"] = 3
    with pytest.raises(ErreurCatalogue, match="gold-saucer.*paliers"):
        _construire(cat)


def test_toutes_les_cles_admises_passent():
    cat = _catalogue()
    cat["entrees"][0].update(palier=2, comment="X.", quete="Later", marchand_en="Gold Saucer Attendant",
                             lieu_en="The Gold Saucer", spoiler=False, places=2)
    cat["entrees"][1]["sans_prerequis"] = True
    _construire(cat)


@pytest.mark.parametrize("cout", [
    200000, "200000 PGS", {"n": 0, "monnaie": "PGS"}, {"n": -5, "monnaie": "PGS"}, {"n": 2.5, "monnaie": "PGS"},
    {"n": True, "monnaie": "PGS"}, {"n": 10, "monnaie": ""}, {"n": 10}, {"monnaie": "PGS"}, {"n": 10, "monnaie": 3},
])
def test_cout_mal_forme_refuse(cout):
    cat = _catalogue()
    cat["entrees"][0]["cout"] = cout
    with pytest.raises(ErreurCatalogue, match="Fat Chocobo.*cout"):
        _construire(cat)


@pytest.mark.parametrize("cat", [None, {}, {"familles": []}, {"entrees": []}, {"familles": [], "entrees": []}])
def test_catalogue_vide_refuse(cat):
    with pytest.raises(ErreurCatalogue, match="catalogue"):
        construire(cat, MONTURES, MASCOTTES, LIEUX, PNJ, _quete, _note)


def test_note_absente_de_collections_json():
    donnees, _ = _construire()
    assert all("note" not in e for e in donnees["entrees"])
    assert all("note" not in f for f in donnees["familles"])
    assert donnees["familles"][0]["intro"] == "Intro."
