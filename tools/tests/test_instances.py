import copy

import pytest

from instances import (
    COTE_MIN, COURT_MAX, DIFFICILES, DIFFICULTES, ROLES, VIGNETTES_MAX,
    ancres_des_sources, chemins_fiches, lire, phases_de, valider,
)

OK = lambda s: True
NOM = "cratere-des-tisons"


def fiche_valide():
    src = "sources/game/instances-lot-1.md#tisons"

    def phase(titre, quand, x):
        return {
            "titre": titre, "quand": quand, "fiab": "R", "source": src,
            "schema": {
                "boss": {"x": 50, "y": 40},
                "dangers": [
                    {"forme": "cone", "x": 50, "y": 40, "angle": 0, "ouverture": 70, "rayon": 35},
                    {"forme": "cercle", "x": x, "y": 60, "r": 8},
                    {"forme": "bande", "x1": 50, "y1": 5, "x2": 50, "y2": 95, "largeur": 18},
                    {"forme": "anneau", "x": 50, "y": 50, "r_int": 15, "r_ext": 40},
                ],
                "surs": [{"x": 20, "y": 50, "r": 10}],
                "objets": [{"x": 50, "y": 80, "etiquette": "clou"}],
                "fleches": [[45, 55, 50, 75]],
                "roles": {"tank": [[50, 28]], "soin": [[70, 58]], "dps": [[45, 55], [55, 55]]},
            },
            "consignes": {r: {"long": "Restez en place.", "court": "Rester"} for r in ROLES},
        }

    return {
        "brouillon": True,
        "slug": NOM,
        "type": "defi",
        "patch": "7.58",
        "maj": "2026-12-30",
        "difficultes": {
            "normal": {
                "mission": 56,
                "renforts": True,
                "deblocage": [
                    {"texte": "Parlez au PNJ.", "fiab": "R", "source": src},
                    {"quete": 66584},
                ],
                "trajet": {
                    "points": [[90.0, 15.5], [77.9, 19.3]],
                    "consignes": {"tank": "Avancez.", "tous": "Suivez."},
                    "fiab": "R",
                    "source": src,
                },
                "boss": [{
                    "id": "ifrit",
                    "nom": {"fr": "Ifrit", "en": "Ifrit"},
                    "salle": {"x": 50.0, "y": 50.0, "cote": 9.3},
                    "point": 1,
                    "phases": ["souffle", "eruption", "clou"],
                }],
            },
        },
        "phases": {
            "souffle": phase("Le souffle", "Dès le début", 60),
            "eruption": phase("L'éruption", "À mi-combat", 30),
            "clou": phase("Le clou", "À la fin", 70),
        },
    }


def erreurs(f):
    return valider(f, NOM, OK)


def test_constantes():
    assert DIFFICULTES == ("normal", "brutal", "extreme", "irreel", "sadique")
    assert DIFFICILES == {"extreme", "irreel", "sadique"}
    assert ROLES == ("tank", "soin", "dps")
    assert (COURT_MAX, VIGNETTES_MAX, COTE_MIN) == (40, 8, 8)


def test_fiche_valide():
    assert valider(fiche_valide(), NOM, OK) == []


def test_fiche_valide_sans_brouillon():
    f = fiche_valide(); del f["brouillon"]
    assert erreurs(f) == []


def test_brouillon_pas_booleen():
    f = fiche_valide(); f["brouillon"] = "oui"
    assert any("brouillon" in e for e in erreurs(f))


def test_slug_different_du_fichier():
    assert any("slug" in e for e in valider(fiche_valide(), "autre", OK))


def test_phase_citee_inexistante():
    f = fiche_valide(); f["difficultes"]["normal"]["boss"][0]["phases"].append("fantome")
    assert any("fantome" in e for e in valider(f, NOM, OK))


def test_role_manquant():
    f = fiche_valide(); del f["phases"]["souffle"]["consignes"]["soin"]
    assert any("souffle" in e and "soin" in e for e in valider(f, NOM, OK))


def test_tous_remplace_les_trois_roles():
    f = fiche_valide(); f["phases"]["souffle"]["consignes"] = {"tous": {"long": "Sortez du cercle.", "court": "Sortir"}}
    assert valider(f, NOM, OK) == []


def test_tous_avec_un_role_refuse():
    f = fiche_valide(); f["phases"]["souffle"]["consignes"]["tous"] = {"long": "a", "court": "b"}
    assert any("souffle" in e and "tous" in e for e in erreurs(f))


def test_court_trop_long():
    f = fiche_valide(); f["phases"]["souffle"]["consignes"]["tank"]["court"] = "x" * 41
    assert any("40" in e for e in valider(f, NOM, OK))


def test_court_a_la_limite():
    f = fiche_valide(); f["phases"]["souffle"]["consignes"]["tank"]["court"] = "x" * 40
    assert erreurs(f) == []


def test_neuf_phases_sans_parties():
    f = fiche_valide()
    for i in range(9):
        f["phases"][f"p{i}"] = dict(f["phases"]["souffle"])
    f["difficultes"]["normal"]["boss"][0]["phases"] = [f"p{i}" for i in range(9)]
    assert any("parties" in e for e in valider(f, NOM, OK))


def test_parties_de_huit_phases_chacune():
    f = fiche_valide()
    for i in range(16):
        f["phases"][f"p{i}"] = dict(f["phases"]["souffle"])
    boss = f["difficultes"]["normal"]["boss"][0]
    del boss["phases"]
    boss["parties"] = [
        {"titre": "Début", "phases": [f"p{i}" for i in range(8)]},
        {"titre": "Fin", "phases": [f"p{i}" for i in range(8, 16)]},
    ]
    for k in ("souffle", "eruption", "clou"):
        del f["phases"][k]
    assert erreurs(f) == []


def test_phases_et_parties_ensemble():
    f = fiche_valide()
    f["difficultes"]["normal"]["boss"][0]["parties"] = [{"titre": "A", "phases": ["souffle"]}]
    assert any("parties" in e and "phases" in e for e in erreurs(f))


def test_boss_sans_phases_ni_parties():
    f = fiche_valide(); del f["difficultes"]["normal"]["boss"][0]["phases"]
    assert any("ifrit" in e for e in erreurs(f))


def test_source_introuvable():
    assert any("source" in e for e in valider(fiche_valide(), NOM, lambda s: False))


@pytest.mark.parametrize("cle,valeur", [("fiab", "X"), ("type", "fatal")])
def test_valeurs_refusees(cle, valeur):
    f = fiche_valide()
    if cle == "fiab":
        f["phases"]["souffle"]["fiab"] = valeur
    else:
        f["type"] = valeur
    assert any(cle in e for e in erreurs(f))


@pytest.mark.parametrize("fiab", ["O", "R", "V", "M", "?"])
def test_fiab_admises(fiab):
    f = fiche_valide(); f["phases"]["souffle"]["fiab"] = fiab
    assert erreurs(f) == []


def test_difficulte_inconnue():
    f = fiche_valide(); f["difficultes"]["fatal"] = copy.deepcopy(f["difficultes"]["normal"])
    assert any("fatal" in e for e in erreurs(f))


def test_position_hors_cadre():
    f = fiche_valide(); f["phases"]["souffle"]["schema"]["roles"]["tank"] = [[120, 50]]
    assert any("souffle" in e and "120" in e for e in erreurs(f))


def test_position_bornes_incluses():
    f = fiche_valide(); f["phases"]["souffle"]["schema"]["roles"]["tank"] = [[0, 100]]
    assert erreurs(f) == []


def test_forme_inconnue():
    f = fiche_valide(); f["phases"]["souffle"]["schema"]["dangers"].append({"forme": "carre", "x": 1, "y": 1})
    assert any("souffle" in e and "carre" in e for e in erreurs(f))


def test_danger_sans_champ():
    f = fiche_valide(); f["phases"]["souffle"]["schema"]["dangers"] = [{"forme": "cercle", "x": 1, "y": 1}]
    assert any("souffle" in e and "r" in e for e in erreurs(f))


def test_salle_trop_petite():
    f = fiche_valide(); f["difficultes"]["normal"]["boss"][0]["salle"]["cote"] = 5
    assert any("8" in e and "ifrit" in e for e in erreurs(f))


def test_etape_deblocage_ni_quete_ni_texte():
    f = fiche_valide(); f["difficultes"]["normal"]["deblocage"].append({"autre": 1})
    assert any("deblocage" in e for e in erreurs(f))


def test_etape_quete_pas_entier():
    f = fiche_valide(); f["difficultes"]["normal"]["deblocage"][1] = {"quete": "66584"}
    assert any("quete" in e for e in erreurs(f))


def test_etape_texte_sans_source():
    f = fiche_valide(); del f["difficultes"]["normal"]["deblocage"][0]["source"]
    assert any("source" in e for e in erreurs(f))


def test_etape_texte_sans_fiab():
    f = fiche_valide(); del f["difficultes"]["normal"]["deblocage"][0]["fiab"]
    assert any("fiab" in e for e in erreurs(f))


def test_point_de_boss_hors_trajet():
    f = fiche_valide(); f["difficultes"]["normal"]["boss"][0]["point"] = 99
    assert any("point" in e and "99" in e for e in erreurs(f))


def test_point_sans_trajet():
    f = fiche_valide(); del f["difficultes"]["normal"]["trajet"]
    assert any("point" in e for e in erreurs(f))


def test_phase_definie_jamais_citee():
    f = fiche_valide(); f["phases"]["orpheline"] = copy.deepcopy(f["phases"]["souffle"])
    assert any("orpheline" in e for e in erreurs(f))


def test_phases_de_parties():
    boss = {"parties": [{"titre": "A", "phases": ["a", "b"]}, {"titre": "B", "phases": ["c"]}]}
    assert phases_de(boss) == [["a", "b"], ["c"]]
    assert phases_de({"phases": ["a", "b", "c"]}) == [["a", "b", "c"]]


def test_lire_et_chemins(tmp_path):
    (tmp_path / "b.yaml").write_text("slug: b\n", encoding="utf-8")
    (tmp_path / "a.yaml").write_text("slug: a\n", encoding="utf-8")
    (tmp_path / "README.md").write_text("x", encoding="utf-8")
    assert [p.name for p in chemins_fiches(tmp_path)] == ["a.yaml", "b.yaml"]
    assert lire(tmp_path / "a.yaml") == {"slug": "a"}


def test_lire_yaml_invalide(tmp_path):
    p = tmp_path / "x.yaml"
    p.write_text("a: [1\n", encoding="utf-8")
    with pytest.raises(ValueError, match="x.yaml"):
        lire(p)


def test_ancres_des_sources(tmp_path):
    (tmp_path / "sources").mkdir()
    (tmp_path / "sources" / "t.md").write_text('# Cratère des Tisons\n<a id="x1"></a>\n', encoding="utf-8")
    ok = ancres_des_sources(tmp_path)
    assert ok("sources/t.md#cratère-des-tisons")
    assert ok("sources/t.md#x1")
    assert not ok("sources/t.md#absent")
    assert not ok("sources/absent.md#x1")
    assert not ok("sources/t.md")
    assert not ok("../t.md#x1")
