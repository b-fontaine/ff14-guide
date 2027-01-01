import copy

import pytest

from instances import (
    COTE_MIN, COURT_EQUIPE_MAX, COURT_MAX, DIFFICILES, DIFFICULTES, EQUIPES, ROLES, VIGNETTES_MAX,
    ancres_des_sources, assembler, chemins_fiches, lire, phases_de, valider,
)
from cartes import nom_recadrage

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


@pytest.mark.parametrize("salle", [{"x": 3.0, "y": 50.0, "cote": 10.0}, {"x": 50.0, "y": 96.0, "cote": 10.0},
                                   {"x": 50.0, "y": 30.0, "cote": 80.0}])
def test_salle_dont_le_carre_sort_de_l_image(salle):
    f = fiche_valide(); f["difficultes"]["normal"]["boss"][0]["salle"] = salle
    assert any("ifrit" in e and "sort de l'image" in e for e in erreurs(f))


def test_salle_au_bord_de_l_image():
    f = fiche_valide(); f["difficultes"]["normal"]["boss"][0]["salle"] = {"x": 5.0, "y": 95.0, "cote": 10.0}
    assert erreurs(f) == []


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


# --- assembler

def fiche_trois():
    f = fiche_valide()
    d = f["difficultes"]
    d["brutal"] = {"mission": 59, "deblocage": [{"quete": 66584}],
                   "boss": [{"id": "ifrit", "nom": {"fr": "Ifrit", "en": "Ifrit"},
                             "salle": {"x": 50.0, "y": 50.0, "cote": 9.3}, "phases": ["souffle"]}]}
    d["extreme"] = {"mission": 63, "boss": [{"id": "ifrit", "nom": {"fr": "Ifrit", "en": "Ifrit"},
                                              "salle": {"x": 7.94, "y": 81.6, "cote": 13.2},
                                              "phases": ["souffle", "clou4"]}]}
    f["phases"]["clou4"] = f["phases"]["clou"]
    return f


MISSIONS = {
    56: {"id": 56, "fr": "le Cratère des Tisons", "en": "The Bowl of Embers", "niv": 20, "niv_sync": 22, "il": 0,
         "joueurs": 4, "carte": "w1fa/00", "ext": 0, "contenu": 20001},
    59: {"id": 59, "fr": "le Cratère des Tisons (brutal)", "en": "The Bowl of Embers (Hard)", "niv": 50,
         "niv_sync": 50, "il": 0, "joueurs": 8, "carte": "w1fa/00", "ext": 0, "contenu": 20004},
    63: {"id": 63, "fr": "le Cratère des Tisons (extrême)", "en": "The Bowl of Embers (Extreme)", "niv": 50,
         "niv_sync": 50, "il": 0, "joueurs": 8, "carte": "w1fa/00", "ext": 0, "contenu": 20009},
}
QUETE_66584 = {"id": 66584, "fr": "Un feu sacré", "en": "A Sacred Fire", "niv": 50, "chapitre": 1, "pnj": "Totonowa"}


def assembler_trois(fiche=None, **kw):
    args = dict(
        quete=lambda i: QUETE_66584 if i == 66584 else None,
        coche=lambda i: "p:mission-20004" if i == 66584 else None,
        epopee=lambda c: 2 if c == 20001 else None,
    )
    args.update(kw)
    return assembler(fiche or fiche_trois(), MISSIONS, **args)


def test_assembler_noms_et_ordre():
    inst, _ = assembler_trois()
    assert inst["nom"] == {"fr": "le Cratère des Tisons", "en": "The Bowl of Embers"}
    assert (inst["slug"], inst["type"], inst["ext"], inst["niv"]) == (NOM, "defi", 0, 20)
    assert [d["cle"] for d in inst["difficultes"]] == ["normal", "brutal", "extreme"]
    assert inst["difficultes"][0]["niv_sync"] == 22 and inst["difficultes"][0]["renforts"] is True


def test_assembler_difficile():
    inst, _ = assembler_trois()
    assert [d["difficile"] for d in inst["difficultes"]] == [False, False, True]


def test_assembler_phase_propre():
    inst, _ = assembler_trois()
    propres = [{p["id"] for b in d["boss"] for pa in b["parties"] for p in pa["phases"] if p["propre"]}
               for d in inst["difficultes"]]
    assert propres == [set(), set(), {"clou4"}]


def test_assembler_autre_instance():
    f = fiche_trois()
    f["difficultes"]["extreme"]["autre_instance"] = True
    inst, _ = assembler_trois(f)
    ext = inst["difficultes"][2]
    assert ext["autre_instance"] is True
    assert not any(p["propre"] for b in ext["boss"] for pa in b["parties"] for p in pa["phases"])


def test_assembler_ouverture():
    inst, _ = assembler_trois()
    o = inst["difficultes"][1]["ouverture"]
    assert (o["coche"], o["quetes"], o["niv"]) == ("p:mission-20004", 1, 50)
    assert inst["difficultes"][1]["deblocage"] == [{"quete": QUETE_66584}]
    n = inst["difficultes"][0]["deblocage"]
    assert n[0] == {"texte": "Parlez au PNJ.", "fiab": "R"}


def test_assembler_epopee():
    inst, _ = assembler_trois()
    o = inst["difficultes"][0]["ouverture"]
    assert o["epopee"] == 2 and o["chapitre"] == 2
    assert inst["difficultes"][1]["ouverture"]["epopee"] is None
    assert inst["difficultes"][1]["ouverture"]["chapitre"] == 1


def test_assembler_avert_quete_oubliee():
    f = fiche_trois()
    del f["difficultes"]["brutal"]["deblocage"]
    _, avert = assembler_trois(f, ouvrant=lambda c: [{"id": 66584, "fr": "Un feu sacré"}] if c == 20004 else [])
    assert any("66584" in a and "Un feu sacré" in a for a in avert)
    _, avert = assembler_trois(ouvrant=lambda c: [{"id": 66584, "fr": "Un feu sacré"}] if c == 20004 else [])
    assert avert == []


def test_assembler_mission_inconnue():
    f = fiche_trois()
    f["difficultes"]["extreme"]["mission"] = 9999
    inst, avert = assembler_trois(f)
    assert [d["cle"] for d in inst["difficultes"]] == ["normal", "brutal"]
    assert any("9999" in a for a in avert)


def test_assembler_quete_inconnue():
    inst, avert = assembler_trois(quete=lambda i: None)
    assert any("66584" in a for a in avert)
    assert inst["difficultes"][1]["deblocage"] == []


def test_assembler_trajet_boss_salle():
    inst, _ = assembler_trois()
    d = inst["difficultes"]
    assert d[0]["trajet"] == {"points": [[90.0, 15.5], [77.9, 19.3]],
                              "consignes": {"tank": "Avancez.", "tous": "Suivez."}, "fiab": "R"}
    assert d[1]["trajet"] is None
    b = d[2]["boss"][0]
    assert b["salle"] == {"carte": "w1fa/00", "x": 7.94, "y": 81.6, "cote": 13.2,
                          "fichier": "salles/w1fa-00_x7.9_y81.6_c13.2.webp"}
    assert b["point"] is None and d[0]["boss"][0]["point"] == 1
    ph = d[0]["boss"][0]["parties"][0]["phases"][0]
    assert "source" not in ph and ph["id"] == "souffle" and "schema" in ph and "consignes" in ph
    assert b["parties"][0]["titre"] is None


def test_nom_recadrage():
    assert nom_recadrage("s1d1/00", {"x": 7.94, "y": 81.6, "cote": 13.2}) == "s1d1-00_x7.9_y81.6_c13.2.webp"


# --- lot 11b

def test_assembler_epopee_par_quete_du_deblocage():
    f = fiche_trois()
    f["difficultes"]["normal"]["deblocage"] = [{"quete": 65879}]
    q = {"id": 65879, "fr": "Q", "en": "Q", "niv": 20, "chapitre": 2, "epopee": 2}
    inst, _ = assembler_trois(f, quete=lambda i: q if i == 65879 else None, epopee=lambda c: None)
    assert inst["difficultes"][0]["ouverture"]["epopee"] == 2


def test_assembler_epopee_garde_la_plus_grande():
    f = fiche_trois()
    f["difficultes"]["normal"]["deblocage"] = [{"quete": 65879}]
    q = {"id": 65879, "fr": "Q", "en": "Q", "niv": 20, "chapitre": 2, "epopee": 2}
    inst, _ = assembler_trois(f, quete=lambda i: q if i == 65879 else None, epopee=lambda c: 3 if c == 20001 else None)
    assert inst["difficultes"][0]["ouverture"]["epopee"] == 3
    inst, _ = assembler_trois(f, quete=lambda i: {**q, "epopee": 4} if i == 65879 else None,
                              epopee=lambda c: 3 if c == 20001 else None)
    assert inst["difficultes"][0]["ouverture"]["epopee"] == 4


def test_assembler_quete_annexe_sans_epopee():
    inst, _ = assembler_trois()
    assert inst["difficultes"][1]["ouverture"]["epopee"] is None


def test_fiche_valide_sans_salle():
    f = fiche_valide(); del f["difficultes"]["normal"]["boss"][0]["salle"]
    assert erreurs(f) == []


def test_salle_presente_toujours_validee():
    f = fiche_valide(); f["difficultes"]["normal"]["boss"][0]["salle"] = {"x": 50, "y": 120, "cote": 10}
    assert any("salle y" in e for e in erreurs(f))
    f["difficultes"]["normal"]["boss"][0]["salle"] = "partout"
    assert any("salle" in e for e in erreurs(f))


def test_assembler_sans_salle():
    f = fiche_trois(); del f["difficultes"]["extreme"]["boss"][0]["salle"]
    inst, _ = assembler_trois(f)
    assert inst["difficultes"][2]["boss"][0]["salle"] is None
    assert inst["difficultes"][0]["boss"][0]["salle"]["fichier"]


@pytest.mark.parametrize("ident", [["a"], {"a": 1}])
def test_id_de_boss_non_hachable(ident):
    f = fiche_valide(); f["difficultes"]["normal"]["boss"][0]["id"] = ident
    assert any("boss" in e and "id" in e for e in erreurs(f))


@pytest.mark.parametrize("ident", [["a"], {"a": 1}])
def test_id_de_phase_non_hachable(ident):
    f = fiche_valide(); f["difficultes"]["normal"]["boss"][0]["phases"] = ["souffle", "eruption", "clou", ident]
    assert any("phase" in e for e in erreurs(f))


def test_assembler_quete_inconnue_non_comptee():
    f = fiche_trois()
    f["difficultes"]["brutal"]["deblocage"] = [{"quete": 66584}, {"quete": 1}]
    inst, avert = assembler_trois(f)
    assert inst["difficultes"][1]["ouverture"]["quetes"] == 1
    inst, _ = assembler_trois(quete=lambda i: None)
    assert inst["difficultes"][1]["ouverture"]["quetes"] == 0


def test_assembler_premiere_difficulte_inconnue():
    f = fiche_trois()
    f["difficultes"]["normal"]["mission"] = 9999
    inst, avert = assembler_trois(f)
    assert any("9999" in a for a in avert)
    assert [d["cle"] for d in inst["difficultes"]] == ["brutal", "extreme"]
    assert inst["nom"] == {"fr": "le Cratère des Tisons (brutal)", "en": "The Bowl of Embers (Hard)"}
    assert (inst["niv"], inst["ext"]) == (50, 0)
    propres = [{p["id"] for b in d["boss"] for pa in b["parties"] for p in pa["phases"] if p["propre"]}
               for d in inst["difficultes"]]
    assert propres == [set(), {"clou4"}]


# --- carte d'étage : un donjon à plusieurs étages a une carte par étage, le jeu n'en donne qu'une par mission

def test_carte_de_difficulte_valide():
    f = fiche_valide()
    f["difficultes"]["normal"]["carte"] = "w1fa/03"
    f["difficultes"]["normal"]["boss"][0]["salle"]["carte"] = "w1fa/02"
    assert valider(f, NOM, OK) == []


@pytest.mark.parametrize("carte", ["w1fa", "W1FA/03", "../w1fa/03", 3, ""])
def test_carte_de_difficulte_mal_formee(carte):
    f = fiche_valide()
    f["difficultes"]["normal"]["carte"] = carte
    assert any("normal : carte" in e for e in valider(f, NOM, OK))


def test_carte_de_salle_mal_formee():
    f = fiche_valide()
    f["difficultes"]["normal"]["boss"][0]["salle"]["carte"] = "w1fa"
    assert any("boss ifrit : salle carte" in e for e in valider(f, NOM, OK))


def test_assembler_carte_d_etage():
    f = fiche_trois()
    f["difficultes"]["normal"]["carte"] = "w1fa/03"
    inst, avert = assembler_trois(f)
    normal, brutal = inst["difficultes"][0], inst["difficultes"][1]
    assert avert == []
    assert normal["carte"] == "w1fa/03"
    assert normal["boss"][0]["salle"]["carte"] == "w1fa/03"
    assert normal["boss"][0]["salle"]["fichier"].startswith("salles/w1fa-03_")
    assert brutal["carte"] == "w1fa/00"          # sans champ : la carte du jeu


def test_assembler_carte_de_salle():
    f = fiche_trois()
    f["difficultes"]["normal"]["carte"] = "w1fa/03"
    f["difficultes"]["normal"]["boss"][0]["salle"]["carte"] = "w1fa/02"
    inst, avert = assembler_trois(f)
    salle = inst["difficultes"][0]["boss"][0]["salle"]
    assert avert == []
    assert inst["difficultes"][0]["carte"] == "w1fa/03"
    assert salle["carte"] == "w1fa/02" and salle["fichier"].startswith("salles/w1fa-02_")


def test_assembler_carte_d_un_autre_territoire_ignoree():
    f = fiche_trois()
    f["difficultes"]["normal"]["carte"] = "s1d1/00"
    f["difficultes"]["normal"]["boss"][0]["salle"]["carte"] = "s1d1/01"
    inst, avert = assembler_trois(f)
    normal = inst["difficultes"][0]
    assert normal["carte"] == "w1fa/00" and normal["boss"][0]["salle"]["carte"] == "w1fa/00"
    assert len(avert) == 2 and all("autre territoire" in a for a in avert)


def test_assembler_carte_d_etage_sans_carte_du_jeu():
    f = fiche_trois()
    f["difficultes"]["normal"]["carte"] = "w1fa/03"
    missions = copy.deepcopy(MISSIONS)
    missions[56]["carte"] = ""
    inst, avert = assembler(f, missions, quete=lambda i: None, coche=lambda i: None, epopee=lambda c: None)
    normal = inst["difficultes"][0]
    assert normal["carte"] == "" and normal["boss"][0]["salle"]["fichier"] is None
    assert any("autre territoire" in a and "aucune" in a for a in avert)


# --- raids en alliance : consignes et repères par équipe, passages sans boss

def consignes_equipes(court="à gauche"):
    return {e: {"long": f"Équipe {e} : prenez votre couloir.", "court": court} for e in EQUIPES}


def fiche_alliance():
    f = fiche_valide()
    f["phases"]["souffle"]["equipes"] = consignes_equipes()
    f["phases"]["souffle"]["schema"]["equipes"] = {"A": [[12, 24]], "B": [[12, 49]], "C": [[12, 74], [20, 74]]}
    f["difficultes"]["normal"]["boss"].insert(0, {
        "id": "couloir", "passage": True, "nom": {"fr": "le couloir", "en": "The Walk"}, "phases": ["souffle"]})
    return f


MISSION_ALLIANCE = {56: {**MISSIONS[56], "joueurs": 24, "equipes": 3}}


def test_constantes_alliance():
    assert EQUIPES == ("A", "B", "C")
    assert COURT_EQUIPE_MAX == 30


def test_fiche_alliance_valide():
    assert valider(fiche_alliance(), NOM, OK) == []


def test_equipes_equipe_manquante():
    f = fiche_alliance()
    del f["phases"]["souffle"]["equipes"]["B"]
    assert valider(f, NOM, OK) == ["phase souffle : equipes : équipe B manquante"]


def test_equipes_equipe_inconnue():
    f = fiche_alliance()
    f["phases"]["souffle"]["equipes"]["D"] = {"long": "x", "court": "x"}
    assert valider(f, NOM, OK) == ["phase souffle : equipes : équipe 'D' inconnue (admises : A, B, C)"]


@pytest.mark.parametrize("valeur", [None, [], {}, "A à gauche"])
def test_equipes_pas_un_dictionnaire(valeur):
    f = fiche_alliance()
    f["phases"]["souffle"]["equipes"] = valeur
    assert valider(f, NOM, OK) == ["phase souffle : equipes doit être un dictionnaire {A, B, C}"]


@pytest.mark.parametrize("valeur", ["à gauche", {"long": "x"}, {"court": "x"}, {"long": " ", "court": "x"}])
def test_equipes_long_et_court_obligatoires(valeur):
    f = fiche_alliance()
    f["phases"]["souffle"]["equipes"]["C"] = valeur
    assert valider(f, NOM, OK) == ["phase souffle : equipes C : « long » et « court » sont obligatoires"]


def test_equipes_court_trop_long():
    f = fiche_alliance()
    f["phases"]["souffle"]["equipes"]["A"]["court"] = "x" * (COURT_EQUIPE_MAX + 1)
    assert valider(f, NOM, OK) == ["phase souffle : equipes A : « court » dépasse 30 caractères (31)"]


def test_equipes_court_a_la_limite():
    f = fiche_alliance()
    f["phases"]["souffle"]["equipes"]["A"]["court"] = "x" * COURT_EQUIPE_MAX
    assert valider(f, NOM, OK) == []


def test_schema_equipes_equipe_inconnue():
    f = fiche_alliance()
    f["phases"]["souffle"]["schema"]["equipes"]["a"] = [[1, 2]]
    assert valider(f, NOM, OK) == ["phase souffle : schema equipes : équipe 'a' inconnue (admises : A, B, C)"]


def test_schema_equipes_une_seule_equipe_admise():
    """Dans un schéma, on peut ne placer que les équipes qu'une source situe."""
    f = fiche_alliance()
    f["phases"]["souffle"]["schema"]["equipes"] = {"B": [[50, 50]]}
    assert valider(f, NOM, OK) == []


def test_schema_equipes_position_hors_cadre():
    f = fiche_alliance()
    f["phases"]["souffle"]["schema"]["equipes"]["A"] = [[120, 24]]
    assert valider(f, NOM, OK) == ["phase souffle : schema equipes A x = 120 hors du cadre (0 à 100)"]


@pytest.mark.parametrize("valeur,message", [
    ([12, 24], "phase souffle : schema equipes A doit être [x, y], pas 12"),
    ({"x": 1}, "phase souffle : schema equipes A doit être une liste de [x, y]"),
])
def test_schema_equipes_mal_forme(valeur, message):
    f = fiche_alliance()
    f["phases"]["souffle"]["schema"]["equipes"]["A"] = valeur
    assert valider(f, NOM, OK)[0] == message


@pytest.mark.parametrize("valeur", [[[1, 2]], [], None, "A", 0])
def test_schema_equipes_pas_un_dictionnaire(valeur):
    f = fiche_alliance()
    f["phases"]["souffle"]["schema"]["equipes"] = valeur
    assert valider(f, NOM, OK) == ["phase souffle : schema equipes doit être un dictionnaire"]


@pytest.mark.parametrize("valeur", ["oui", 1, None])
def test_passage_pas_booleen(valeur):
    f = fiche_alliance()
    f["difficultes"]["normal"]["boss"][0]["passage"] = valeur
    assert valider(f, NOM, OK) == ["normal / boss couloir : passage doit être un booléen"]


def test_assembler_alliance():
    inst, avert = assembler(fiche_alliance(), MISSION_ALLIANCE, quete=lambda i: QUETE_66584,
                            coche=lambda i: None, epopee=lambda c: None)
    assert avert == []
    d = inst["difficultes"][0]
    assert (d["joueurs"], d["equipes"]) == (24, 3)
    assert [(b["id"], b["passage"]) for b in d["boss"]] == [("couloir", True), ("ifrit", False)]
    ph = d["boss"][0]["parties"][0]["phases"][0]
    assert ph["equipes"] == consignes_equipes()
    assert ph["schema"]["equipes"] == {"A": [[12, 24]], "B": [[12, 49]], "C": [[12, 74], [20, 74]]}


def test_assembler_sans_equipes_ni_passage():
    """Une fiche sans rien de tout cela : une équipe, aucun passage, pas de consigne d'équipe."""
    inst, avert = assembler_trois()
    assert avert == []
    for d in inst["difficultes"]:
        assert d["equipes"] == 1
        for b in d["boss"]:
            assert b["passage"] is False
            assert all(ph["equipes"] is None for p in b["parties"] for ph in p["phases"])


def test_assembler_equipes_dans_une_mission_a_une_equipe():
    """Des consignes ou des repères d'équipe dans une mission que le jeu donne à une seule équipe : avertissement."""
    f = fiche_valide()
    f["phases"]["souffle"]["equipes"] = consignes_equipes()
    f["phases"]["eruption"]["schema"]["equipes"] = {"A": [[10, 10]]}
    inst, avert = assembler(f, MISSIONS, quete=lambda i: QUETE_66584, coche=lambda i: None, epopee=lambda c: None)
    assert inst is not None
    assert avert == [
        "normal : la phase souffle parle d'équipes (A, B, C), mais la mission « le Cratère des Tisons » "
        "n'en a qu'une d'après le jeu",
        "normal : la phase eruption parle d'équipes (A, B, C), mais la mission « le Cratère des Tisons » "
        "n'en a qu'une d'après le jeu",
    ]


# --- noms qui dévoilent l'histoire

def test_revelateur_admis():
    f = fiche_valide()
    f["titre_revelateur"] = True
    f["difficultes"]["normal"]["boss"][0]["revelateur"] = True
    assert erreurs(f) == []


def test_titre_revelateur_pas_booleen():
    f = fiche_valide(); f["titre_revelateur"] = "oui"
    assert erreurs(f) == ["titre_revelateur doit être un booléen"]


def test_boss_revelateur_pas_booleen():
    f = fiche_valide(); f["difficultes"]["normal"]["boss"][0]["revelateur"] = 1
    assert erreurs(f) == ["normal / boss ifrit : revelateur doit être un booléen"]


def test_assembler_revelateur_absent():
    inst, _ = assembler_trois()
    assert inst["titre_revelateur"] is False
    assert [b["revelateur"] for d in inst["difficultes"] for b in d["boss"]] == [False, False, False]


def test_assembler_revelateur():
    """Le titre et chaque boss se marquent séparément, difficulté par difficulté."""
    f = fiche_trois()
    f["titre_revelateur"] = True
    f["difficultes"]["extreme"]["boss"][0]["revelateur"] = True
    inst, _ = assembler_trois(f)
    assert inst["titre_revelateur"] is True
    assert [b["revelateur"] for d in inst["difficultes"] for b in d["boss"]] == [False, False, True]


def test_assembler_nom_revelateur_en_abrege():
    """Le site masque le nom entier : un texte qui n'en cite qu'un mot le laisserait lire, d'où un avertissement."""
    f = fiche_valide()
    boss = f["difficultes"]["normal"]["boss"][0]
    boss["nom"] = {"fr": "reine Zoé Éternelle", "en": "Queen Zoe"}
    f["phases"]["souffle"]["quand"] = "Quand Éternelle lève la main"
    f["phases"]["clou"]["titre"] = "La reine Zoé Éternelle se relève"
    args = dict(quete=lambda i: QUETE_66584, coche=lambda i: None, epopee=lambda c: None)
    assert assembler(f, MISSIONS, **args)[1] == []
    boss["revelateur"] = True
    assert assembler(f, MISSIONS, **args)[1] == [
        "phase souffle / quand : « Éternelle » vient d'un nom marqué révélateur et resterait lisible"]


def test_assembler_titre_revelateur_en_abrege():
    f = fiche_valide()
    f["titre_revelateur"] = True
    f["difficultes"]["normal"]["trajet"]["consignes"]["tank"] = "Entrez dans le Cratère."
    avert = assembler(f, MISSIONS, quete=lambda i: QUETE_66584, coche=lambda i: None, epopee=lambda c: None)[1]
    assert avert == ["normal / trajet / consignes / tank : « Cratère » vient d'un nom marqué révélateur et resterait lisible"]


def test_boss_revelateur_sans_nom():
    """« Le boss » (nom que le jeu masque déjà) n'a rien à masquer : le marquer masquerait le mot « boss » partout."""
    f = fiche_valide()
    boss = f["difficultes"]["normal"]["boss"][0]
    boss.update(nom={"fr": "Le boss", "en": "Le boss"}, revelateur=True)
    assert erreurs(f) == ["normal / boss ifrit : revelateur : « Le boss » n'est pas un nom à masquer"]
    boss["revelateur"] = False
    assert erreurs(f) == []


def test_nom_revelateur_reconnu_comme_sur_le_site():
    """Article contracté, apostrophe typographique, initiale minuscule : le site les masque, pas d'avertissement."""
    f = fiche_valide()
    f["titre_revelateur"] = True
    f["difficultes"]["normal"]["boss"][0].update(nom={"fr": "Reine d'Or Zorgua", "en": "Nullchu"}, revelateur=True)
    f["phases"]["souffle"]["quand"] = "Au fond du Cratère des Tisons, la reine d’Or Zorgua frappe"
    f["phases"]["clou"]["quand"] = "Le nullchu arrive"
    avert = assembler(f, MISSIONS, quete=lambda i: QUETE_66584, coche=lambda i: None, epopee=lambda c: None)[1]
    assert avert == ["phase clou / quand : « nullchu » vient d'un nom marqué révélateur et resterait lisible"]
