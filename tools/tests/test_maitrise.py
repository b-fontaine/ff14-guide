"""Tests de la lecture et de la validation des fiches de job."""
import copy

import pytest

from maitrise import (
    PALIERS,
    PRIORITES,
    ErreurFiche,
    actions_du_job,
    charger_fiches,
    construire,
    index_des_actions,
    trouver,
)


def _action(id_, fr, niv, type_, recharge, icone, joueur=True, role=False, jobs=("AST",)):
    return {
        "id": id_, "fr": fr, "en": fr, "niv": niv, "jobs": list(jobs), "type": type_,
        "recharge": recharge, "incantation": 0.0, "charges": 1, "icone": icone,
        "joueur": joueur, "role": role, "desc": f"Texte officiel de {fr}.",
    }


ACTIONS = [
    _action(10, "A", 1, "sort", 2.5, 1),
    _action(11, "A II", 54, "sort", 2.5, 2),
    _action(12, "B", 15, "aptitude", 40.0, 3),
    _action(13, "C", 92, "aptitude", 1.0, 4),
    _action(2, "Horoscope", 76, "aptitude", 60.0, 22, joueur=True),
    _action(1, "Horoscope", 76, "aptitude", 60.0, 11, joueur=False),
    _action(14, "Rôle X", 18, "aptitude", 90.0, 5, role=True),
]

FAMILLES = [
    {"id": "degats", "titre": "Dégâts"},
    {"id": "soin-cible", "titre": "Soigner une cible"},
    {"id": "soin-groupe", "titre": "Soigner le groupe"},
    {"id": "bonus", "titre": "Cartes et bonus"},
    {"id": "utilitaire", "titre": "Utilitaire"},
]

SOURCE = "game.jobs.astromancien.rotation"

FICHE = {
    "brouillon": True,
    "sources": [SOURCE],
    "mode_d_emploi": [{"titre": "À quoi sert le job", "texte": "Soigner."}],
    "actions": {
        "A": {
            "lignee": ["A", "A II"], "famille": "degats", "priorite": "toujours",
            "fait": "Inflige des dégâts.", "quand": "En boucle.",
            "par_palier": {50: {"quand": "Seulement ceci à 50."}},
        },
        "B / C": {
            "groupe": ["B", "C"], "famille": "bonus", "priorite": "pret",
            "fait": "Donne un bonus.", "quand": "Dès que prêt.",
        },
        "Horoscope": {
            "famille": "soin-groupe", "priorite": "moment", "pastille": "carte",
            "fait": "Soigne le groupe.", "quand": "Avant les dégâts.",
        },
    },
    "paliers": {
        50: {"phases": [{
            "id": "ouverture", "titre": "Ouverture", "note": "Un début.", "source": SOURCE,
            "nature": "composee", "memo": True, "avant": ["B / C"],
            "pas": [{"gcd": "A", "entre": ["B / C"]}, {"repete": "× 8"}],
        }]},
        100: {"phases": [{
            "id": "rafale", "titre": "Rafale", "note": "Une fenêtre.",
            "source": "https://exemple.test/guide", "nature": "publiee", "memo": False,
            "avant": [], "pas": [{"gcd": "A", "entre": ["Horoscope"]}],
        }]},
    },
}


def _copie(fiche):
    return copy.deepcopy(fiche)


def _guide(fiche=FICHE, actions=ACTIONS):
    return construire("astromancien", fiche, actions, FAMILLES)[0]


def _sort(guide, palier, cle):
    return next(s for s in guide["paliers"][str(palier)]["sorts"] if s["cle"] == cle)


def test_constantes():
    assert PALIERS == [50, 60, 70, 80, 90, 100]
    assert PRIORITES == ["toujours", "pret", "moment", "urgence"]


def test_actions_du_job_teste_l_appartenance_au_sigle():
    lignes = [
        _action(1, "Pour AST", 1, "sort", 2.5, 1, jobs=("AST",)),
        _action(2, "Pour PLD", 1, "sort", 2.5, 1, jobs=("PLD",)),
        _action(3, "Pour tous", 1, "aptitude", 5.0, 1, jobs=("Toutes", "les", "classes", "AST")),
        _action(4, "Pour personne", 1, "aptitude", 5.0, 1, jobs=("Toutes", "les", "classes")),
    ]
    assert [a["id"] for a in actions_du_job(lignes, "AST")] == [1, 3]


def test_forme_du_guide():
    guide = _guide()
    assert guide["brouillon"] is True
    assert guide["sources"] == [SOURCE]
    assert guide["mode_d_emploi"] == FICHE["mode_d_emploi"]
    assert guide["familles"] == FAMILLES
    assert list(guide["paliers"]) == ["50", "60", "70", "80", "90", "100"]
    sort = _sort(guide, 100, "Horoscope")
    assert set(sort) == {
        "cle", "nom", "icone", "tempo", "pastille", "famille", "priorite",
        "fait", "quand", "memo", "officiel", "role", "niv",
    }
    assert sort["niv"] == 76 and sort["role"] is False and sort["memo"] is True
    assert sort["famille"] == "soin-groupe" and sort["priorite"] == "moment"
    assert sort["fait"] == "Soigne le groupe."


def test_titre_de_famille_propre_au_job():
    fiche = _copie(FICHE)
    fiche["titres_familles"] = {"bonus": "Kardia et jauge"}
    guide = _guide(fiche)
    assert [f["id"] for f in guide["familles"]] == [f["id"] for f in FAMILLES]
    titres = {f["id"]: f["titre"] for f in guide["familles"]}
    assert titres["bonus"] == "Kardia et jauge"
    assert titres["degats"] == "Dégâts"
    # les familles du rôle, partagées entre les jobs, ne sont pas modifiées
    assert FAMILLES[3] == {"id": "bonus", "titre": "Cartes et bonus"}


def test_sorts_selon_le_palier():
    guide = _guide()
    cles_50 = [s["cle"] for s in guide["paliers"]["50"]["sorts"]]
    cles_100 = [s["cle"] for s in guide["paliers"]["100"]["sorts"]]
    assert cles_50 == ["A", "B / C"]
    assert cles_100 == ["A", "B / C", "Horoscope"]
    # C (niv 92) n'est pas apprise à 90, et B / C reste au palier 100 sous un seul libellé
    assert _sort(guide, 90, "B / C")["niv"] == 15
    assert _sort(guide, 100, "B / C")["niv"] == 15


def test_lignee_affiche_la_derniere_apprise():
    guide = _guide()
    assert _sort(guide, 50, "A")["nom"] == "A"
    assert _sort(guide, 60, "A")["nom"] == "A II"
    assert _sort(guide, 100, "A")["nom"] == "A II"
    assert _sort(guide, 60, "A")["icone"] == 2
    for palier in PALIERS:
        noms = [a["nom"] for a in guide["paliers"][str(palier)]["autres"]]
        assert "A" not in noms and "A II" not in noms


def test_groupe_garde_son_libelle():
    sort = _sort(_guide(), 100, "B / C")
    assert sort["cle"] == "B / C"
    assert sort["nom"] == "B / C"
    assert sort["icone"] == 3  # celle de B, première action apprise


def test_autres_liste_les_actions_non_couvertes():
    autres = _guide()["paliers"]["50"]["autres"]
    assert [a["nom"] for a in autres] == ["Rôle X"]
    assert autres[0]["role"] is True
    assert autres[0]["niv"] == 18
    assert set(autres[0]) == {"nom", "icone", "tempo", "pastille", "officiel", "role", "niv"}
    # le doublon non joueur d'Horoscope n'y figure jamais
    for palier in PALIERS:
        assert "Horoscope" not in [a["nom"] for a in _guide()["paliers"][str(palier)]["autres"]]


def test_autres_triees_par_niveau():
    actions = ACTIONS + [_action(20, "Tôt", 5, "aptitude", 30.0, 9)]
    autres = _guide(actions=actions)["paliers"]["50"]["autres"]
    assert [a["nom"] for a in autres] == ["Tôt", "Rôle X"]


def test_tempo():
    guide = _guide()
    assert _sort(guide, 100, "A")["tempo"] == "gcd"
    assert _sort(guide, 100, "B / C")["tempo"] == "entre"


def test_pastille():
    guide = _guide()
    assert _sort(guide, 50, "A")["pastille"] == "GCD"
    assert _sort(guide, 50, "B / C")["pastille"] == "40 s"
    assert _sort(guide, 100, "Horoscope")["pastille"] == "carte"
    assert guide["paliers"]["50"]["autres"][0]["pastille"] == "90 s"


def test_officiel_seulement_au_palier_100():
    guide = _guide()
    assert _sort(guide, 100, "A")["officiel"] == "Texte officiel de A II."
    assert _sort(guide, 90, "A")["officiel"] is None
    assert guide["paliers"]["100"]["autres"][0]["officiel"] == "Texte officiel de Rôle X."
    assert guide["paliers"]["90"]["autres"][0]["officiel"] is None


def test_variante_par_palier():
    guide = _guide()
    assert _sort(guide, 50, "A")["quand"] == "Seulement ceci à 50."
    assert _sort(guide, 50, "A")["fait"] == "Inflige des dégâts."
    assert _sort(guide, 60, "A")["quand"] == "En boucle."


def test_palier_absent_de_la_fiche_sans_phase():
    guide = _guide()
    for palier in (60, 70, 80, 90):
        bloc = guide["paliers"][str(palier)]
        assert bloc["phases"] == []
        assert bloc["sorts"]
    phase = guide["paliers"]["50"]["phases"][0]
    assert phase == {
        "id": "ouverture", "titre": "Ouverture", "note": "Un début.", "source": SOURCE,
        "nature": "composee", "memo": True, "avant": ["B / C"],
        "pas": [{"gcd": "A", "entre": ["B / C"]}, {"repete": "× 8"}],
    }


def test_memo_faux_se_lit_dans_la_fiche():
    fiche = _copie(FICHE)
    fiche["actions"]["B / C"]["memo"] = False
    assert _sort(_guide(fiche), 100, "B / C")["memo"] is False
    assert _sort(_guide(), 100, "B / C")["memo"] is True


def test_nom_normalise():
    actions = [_action(1, "L'action", 1, "sort", 2.5, 7)]
    fiche = _copie(FICHE)
    fiche["actions"] = {"l’action": {
        "famille": "degats", "priorite": "toujours", "fait": "x", "quand": "y",
    }}
    fiche["paliers"] = {}
    guide = _guide(fiche, actions)
    assert _sort(guide, 50, "l’action")["nom"] == "L'action"
    assert _sort(guide, 50, "l’action")["icone"] == 7
    index = index_des_actions(actions)
    assert trouver(index, "l’action") is actions[0]
    assert trouver(index, "L'action") is actions[0]


def test_homonymes_prend_l_action_du_joueur():
    index = index_des_actions(ACTIONS)
    assert trouver(index, "Horoscope")["id"] == 2
    assert _sort(_guide(), 100, "Horoscope")["icone"] == 22


def test_avertit_des_actions_hors_aide_memoire():
    fiche = _copie(FICHE)
    fiche["actions"]["B / C"]["memo"] = False
    avertissements = construire("astromancien", fiche, ACTIONS, FAMILLES)[1]
    assert len(avertissements) == len(PALIERS)
    a100 = next(a for a in avertissements if "100" in a)
    assert "Rôle X" in a100 and "B / C" in a100 and "astromancien" in a100
    a50 = next(a for a in avertissements if "palier 50" in a)
    assert "Rôle X" in a50 and "B / C" in a50


def test_sans_avertissement_quand_tout_est_couvert():
    actions = [a for a in ACTIONS if not a["role"]]
    assert construire("astromancien", FICHE, actions, FAMILLES)[1] == []


def test_nom_inconnu_propose_le_plus_proche():
    fiche = _copie(FICHE)
    fiche["actions"]["Horoscop"] = fiche["actions"].pop("Horoscope")
    with pytest.raises(ErreurFiche, match="Horoscop.*Horoscope"):
        construire("astromancien", fiche, ACTIONS, FAMILLES)


def test_le_message_nomme_le_job_et_l_endroit():
    fiche = _copie(FICHE)
    fiche["actions"]["A"]["famille"] = "nulle-part"
    with pytest.raises(ErreurFiche, match=r"astromancien.*A.*famille"):
        construire("astromancien", fiche, ACTIONS, FAMILLES)


def action_inconnue(fiche):
    fiche["actions"]["Dignite esentielle"] = fiche["actions"].pop("Horoscope")
    return fiche


def action_pas_apprise_en_phase(fiche):
    fiche["paliers"][50]["phases"][0]["avant"] = ["Horoscope"]
    return fiche


def action_de_phase_sans_entree(fiche):
    fiche["paliers"][50]["phases"][0]["pas"] = [{"gcd": "Z", "entre": []}]
    return fiche


def phase_sans_source(fiche):
    del fiche["paliers"][50]["phases"][0]["source"]
    return fiche


def phase_sans_nature(fiche):
    del fiche["paliers"][50]["phases"][0]["nature"]
    return fiche


def fiche_sans_sources(fiche):
    fiche["sources"] = []
    return fiche


def famille_inconnue(fiche):
    fiche["actions"]["A"]["famille"] = "nulle-part"
    return fiche


def priorite_inconnue(fiche):
    fiche["actions"]["A"]["priorite"] = "jamais"
    return fiche


def cinq_phases_memo(fiche):
    modele = fiche["paliers"][50]["phases"][0]
    fiche["paliers"][50]["phases"] = [
        {**modele, "id": f"p{i}", "memo": True} for i in range(5)
    ]
    return fiche


def titre_de_famille_inconnue(fiche):
    fiche["titres_familles"] = {"nulle-part": "Titre"}
    return fiche


def titre_de_famille_vide(fiche):
    fiche["titres_familles"] = {"bonus": ""}
    return fiche


def palier_inconnu(fiche):
    fiche["paliers"][55] = {"phases": []}
    return fiche


@pytest.mark.parametrize("casse, attendu", [
    (action_inconnue, "Dignite esentielle"),
    (action_pas_apprise_en_phase, "palier 50"),
    (action_de_phase_sans_entree, "pas décrite"),
    (phase_sans_source, "source"),
    (phase_sans_nature, "nature"),
    (fiche_sans_sources, "sources"),
    (famille_inconnue, "famille"),
    (priorite_inconnue, "priorite"),
    (cinq_phases_memo, "4"),
    (palier_inconnu, "55"),
    (titre_de_famille_inconnue, "titres_familles.*nulle-part"),
    (titre_de_famille_vide, "titres_familles.*bonus"),
])
def test_refus(casse, attendu):
    with pytest.raises(ErreurFiche, match=attendu):
        construire("astromancien", casse(_copie(FICHE)), ACTIONS, FAMILLES)


def test_homonymes_de_meme_joueur_le_plus_petit_id_quel_que_soit_l_ordre():
    haut_puis_bas = [
        _action(5, "Jumeau", 10, "sort", 2.5, 50), _action(3, "Jumeau", 10, "sort", 2.5, 30),
    ]
    for ordre in (haut_puis_bas, haut_puis_bas[::-1]):
        assert trouver(index_des_actions(ordre), "Jumeau")["id"] == 3


def test_deux_homonymes_joueur_ne_doublent_pas_dans_autres():
    actions = [
        _action(5, "Jumeau", 10, "sort", 2.5, 50), _action(3, "Jumeau", 10, "sort", 2.5, 30),
    ]
    fiche = _copie(FICHE)
    fiche["actions"] = {"Jumeau": {
        "famille": "degats", "priorite": "toujours", "fait": "x", "quand": "y",
    }}
    fiche["paliers"] = {}
    guide = _guide(fiche, actions)
    assert _sort(guide, 50, "Jumeau")["icone"] == 30
    assert guide["paliers"]["50"]["autres"] == []


def test_charger_fiches(tmp_path):
    (tmp_path / "a.yaml").write_text("sources: [x]\n", encoding="utf-8")
    (tmp_path / "familles.yaml").write_text("soigneur: []\n", encoding="utf-8")
    (tmp_path / "README.md").write_text("pas une fiche\n", encoding="utf-8")
    fiches = charger_fiches(tmp_path)
    assert list(fiches) == ["a"]
    assert fiches["a"] == {"sources": ["x"]}


def test_pastille_par_palier_prioritaire():
    fiche = _copie(FICHE)
    fiche["actions"]["Horoscope"]["par_palier"] = {100: {"pastille": "40 s"}}
    guide = _guide(fiche)
    assert _sort(guide, 100, "Horoscope")["pastille"] == "40 s"
    fiche["actions"]["B / C"]["pastille"] = "entrée"
    fiche["actions"]["B / C"]["par_palier"] = {100: {"pastille": "palier"}}
    guide = _guide(fiche)
    assert _sort(guide, 100, "B / C")["pastille"] == "palier"
    assert _sort(guide, 50, "B / C")["pastille"] == "entrée"


def test_pastille_par_palier_laisse_la_valeur_calculee_ailleurs():
    fiche = _copie(FICHE)
    fiche["actions"]["B / C"]["par_palier"] = {100: {"pastille": "40 s"}}
    guide = _guide(fiche)
    assert _sort(guide, 100, "B / C")["pastille"] == "40 s"
    assert _sort(guide, 50, "B / C")["pastille"] == "40 s"  # calculée : recharge de B
    fiche["actions"]["B / C"]["par_palier"] = {100: {"pastille": "30 s"}}
    guide = _guide(fiche)
    assert _sort(guide, 100, "B / C")["pastille"] == "30 s"
    assert _sort(guide, 90, "B / C")["pastille"] == "40 s"


def test_par_palier_refuse_une_cle_inconnue():
    fiche = _copie(FICHE)
    fiche["actions"]["A"]["par_palier"] = {50: {"famille": "bonus"}}
    with pytest.raises(ErreurFiche, match="A.*famille"):
        construire("astromancien", fiche, ACTIONS, FAMILLES)


def _avec_pas(*pas):
    fiche = _copie(FICHE)
    fiche["paliers"][100]["phases"][0]["pas"] = list(pas)
    return fiche


def test_pas_valide_passe():
    guide = _guide(_avec_pas({"gcd": "A", "entre": ["Horoscope", "B / C"]}))
    assert guide["paliers"]["100"]["phases"][0]["pas"][0]["entre"] == ["Horoscope", "B / C"]


def test_gcd_doit_etre_une_action_de_gcd():
    with pytest.raises(ErreurFiche, match=r"astromancien.*palier 100.*rafale.*Horoscope"):
        construire("astromancien", _avec_pas({"gcd": "Horoscope"}), ACTIONS, FAMILLES)


def test_entre_doit_etre_une_action_entre_gcd():
    with pytest.raises(ErreurFiche, match=r"astromancien.*palier 100.*rafale.*« A »"):
        construire("astromancien", _avec_pas({"gcd": "A", "entre": ["A"]}), ACTIONS, FAMILLES)


def test_entre_de_plus_de_deux_elements_refuse():
    fiche = _avec_pas({"gcd": "A", "entre": ["Horoscope", "B / C", "Rôle X"]})
    fiche["actions"]["Rôle X"] = {
        "famille": "utilitaire", "priorite": "urgence", "fait": "x", "quand": "y",
    }
    with pytest.raises(ErreurFiche, match=r"astromancien.*palier 100.*rafale.*3 actions"):
        construire("astromancien", fiche, ACTIONS, FAMILLES)


def test_pas_sans_gcd_garde_ses_aptitudes():
    fiche = _copie(FICHE)
    fiche["paliers"][100]["phases"][0]["pas"] = [{"entre": ["Horoscope"]}, {"gcd": "A"}]
    pas = _guide(fiche)["paliers"]["100"]["phases"][0]["pas"]
    assert pas == [{"entre": ["Horoscope"]}, {"gcd": "A", "entre": []}]


def pas_vide(fiche):
    fiche["paliers"][100]["phases"][0]["pas"] = [{}]
    return fiche


def pas_sans_gcd_avec_une_action_de_gcd(fiche):
    fiche["paliers"][100]["phases"][0]["pas"] = [{"entre": ["A"]}]
    return fiche


def pas_sans_gcd_trop_charge(fiche):
    fiche["paliers"][100]["phases"][0]["pas"] = [{"entre": ["Horoscope"] * 3}]
    return fiche


@pytest.mark.parametrize("casse, attendu", [
    (pas_vide, "pas sans gcd, entre ni repete"),
    (pas_sans_gcd_avec_une_action_de_gcd, "est en entre mais est une action de GCD"),
    (pas_sans_gcd_trop_charge, "en début de phase"),
])
def test_refus_des_pas_sans_gcd(casse, attendu):
    with pytest.raises(ErreurFiche, match=attendu):
        construire("astromancien", casse(_copie(FICHE)), ACTIONS, FAMILLES)


def test_position_d_un_coup_de_cote_ou_par_derriere():
    fiche = _copie(FICHE)
    fiche["actions"]["A"]["position"] = "derriere"
    guide = _guide(fiche)
    assert _sort(guide, 50, "A")["position"] == "derriere"
    assert _sort(guide, 100, "A")["position"] == "derriere"
    # sans le champ, la clé est absente : les autres fiches ne changent pas
    assert "position" not in _sort(guide, 100, "Horoscope")


def test_position_inconnue_refusee():
    fiche = _copie(FICHE)
    fiche["actions"]["A"]["position"] = "dessus"
    with pytest.raises(ErreurFiche, match="actions / A : position inconnue « dessus »"):
        _guide(fiche)


def test_position_par_palier():
    fiche = _copie(FICHE)
    fiche["actions"]["A"]["par_palier"][50]["position"] = "derriere"
    guide = _guide(fiche)
    assert _sort(guide, 50, "A")["position"] == "derriere"
    # aux autres paliers, sans position sur l'entrée, la clé reste absente
    assert "position" not in _sort(guide, 60, "A")
    # celle du palier l'emporte sur celle de l'entrée
    fiche["actions"]["A"]["position"] = "cote"
    guide = _guide(fiche)
    assert _sort(guide, 50, "A")["position"] == "derriere"
    assert _sort(guide, 60, "A")["position"] == "cote"


def test_position_par_palier_inconnue_refusee():
    fiche = _copie(FICHE)
    fiche["actions"]["A"]["par_palier"][50]["position"] = "dessus"
    with pytest.raises(ErreurFiche, match="actions / A : par_palier 50 : position inconnue « dessus »"):
        _guide(fiche)


def test_aptitude_qui_occupe_le_gcd():
    fiche = _avec_pas({"gcd": "Horoscope", "entre": ["B / C"]})
    fiche["actions"]["Horoscope"]["occupe_gcd"] = True
    guide = _guide(fiche)
    assert _sort(guide, 100, "Horoscope")["tempo"] == "gcd"
    assert guide["paliers"]["100"]["phases"][0]["pas"] == [{"gcd": "Horoscope", "entre": ["B / C"]}]
    # la pastille écrite dans la fiche reste ; les autres entrées ne changent pas
    assert _sort(guide, 100, "Horoscope")["pastille"] == "carte"
    assert _sort(guide, 100, "B / C")["tempo"] == "entre"
    assert set(_sort(guide, 100, "Horoscope")) == set(_sort(_guide(), 100, "Horoscope"))


def test_aptitude_qui_occupe_le_gcd_refusee_entre_deux_gcd():
    fiche = _avec_pas({"gcd": "A", "entre": ["Horoscope"]})
    fiche["actions"]["Horoscope"]["occupe_gcd"] = True
    with pytest.raises(ErreurFiche, match="« Horoscope » est en entre mais est une action de GCD"):
        _guide(fiche)


def test_aptitude_en_gcd_sans_declaration_le_message_nomme_occupe_gcd():
    with pytest.raises(ErreurFiche, match=r"« Horoscope » est en gcd.*occupe_gcd: true"):
        _guide(_avec_pas({"gcd": "Horoscope"}))


def occupe_gcd_sur_une_action_de_gcd(fiche):
    fiche["actions"]["A"]["occupe_gcd"] = True
    return fiche


def occupe_gcd_qui_n_est_pas_un_booleen(fiche):
    fiche["actions"]["Horoscope"]["occupe_gcd"] = "oui"
    return fiche


@pytest.mark.parametrize("casse, attendu", [
    (occupe_gcd_sur_une_action_de_gcd, "actions / A : occupe_gcd inutile"),
    (occupe_gcd_qui_n_est_pas_un_booleen, "actions / Horoscope : occupe_gcd vaut true ou false, pas « oui »"),
])
def test_refus_d_occupe_gcd(casse, attendu):
    with pytest.raises(ErreurFiche, match=attendu):
        _guide(casse(_copie(FICHE)))


def test_occupe_gcd_faux_ne_change_rien():
    fiche = _copie(FICHE)
    fiche["actions"]["Horoscope"]["occupe_gcd"] = False
    assert _guide(fiche) == _guide()


def test_pas_libre():
    guide = _guide(_avec_pas(
        {"gcd": "A"},
        {"libre": "si allumée", "pas": [{"gcd": "A", "entre": ["Horoscope"]}]},
        {"libre": "au choix", "pas": [{"gcd": "A"}, {"repete": "ou"}, {"entre": ["B / C"]}]},
    ))
    assert guide["paliers"]["100"]["phases"][0]["pas"] == [
        {"gcd": "A", "entre": []},
        {"libre": "si allumée", "pas": [{"gcd": "A", "entre": ["Horoscope"]}]},
        {"libre": "au choix", "pas": [{"gcd": "A", "entre": []}, {"repete": "ou"}, {"entre": ["B / C"]}]},
    ]


def test_aptitude_qui_occupe_le_gcd_dans_un_pas_libre():
    fiche = _avec_pas({"libre": "au choix", "pas": [{"gcd": "Horoscope"}, {"repete": "ou"}, {"gcd": "A"}]})
    fiche["actions"]["Horoscope"]["occupe_gcd"] = True
    pas = _guide(fiche)["paliers"]["100"]["phases"][0]["pas"]
    assert pas[0]["pas"][0] == {"gcd": "Horoscope", "entre": []}


@pytest.mark.parametrize("pas, attendu", [
    ({"gcd": "A"}, "une liste de pas"),
    ("A", "une liste de pas"),
    (["A"], "une liste de pas"),
    ([{"libre": "au choix", "pas": {"gcd": "A"}}], "une liste de pas"),
    ([{"libre": "au choix", "pas": None}], "une liste de pas"),
    ([{"repete": "ou", "libre": "au choix", "pas": [{"gcd": "A"}]}], "repete ne se mêle à aucune autre clé"),
    ([{"gcd": "A", "pas": [{"gcd": "A"}]}], "clé inconnue « pas »"),
    ([{"gcd": "A", "si": "allumée"}], "clé inconnue « si »"),
])
def test_refus_des_pas_mal_formes(pas, attendu):
    fiche = _copie(FICHE)
    fiche["paliers"][100]["phases"][0]["pas"] = pas
    with pytest.raises(ErreurFiche, match=rf"astromancien : palier 100 / phase rafale : .*{attendu}"):
        _guide(fiche)


@pytest.mark.parametrize("pas, attendu", [
    ({"libre": "", "pas": [{"gcd": "A"}]}, "pas libre sans libellé"),
    ({"libre": True, "pas": [{"gcd": "A"}]}, "pas libre sans libellé"),
    ({"libre": "quand la touche s'allume enfin", "pas": [{"gcd": "A"}]}, "trop long .30 caractères, 20 au plus."),
    ({"libre": "au choix"}, "pas libre « au choix » sans action dans pas"),
    ({"libre": "au choix", "pas": [{"repete": "ou"}]}, "pas libre « au choix » sans action dans pas"),
    ({"libre": "au choix", "gcd": "A"}, "pas libre « au choix » : seuls libre et pas sont permis"),
    ({"libre": "au choix", "pas": [{"libre": "ordre libre", "pas": [{"gcd": "A"}]}]},
     "pas libre « ordre libre » dans un autre pas libre"),
    ({"libre": "au choix", "pas": [{"gcd": "Horoscope"}]}, "« Horoscope » est en gcd"),
    ({"libre": "au choix", "pas": [{"gcd": "Z"}]}, "« Z » pas décrite dans actions"),
    ({"libre": "au choix", "pas": [{}]}, "pas sans gcd, entre ni repete"),
])
def test_refus_des_pas_libres(pas, attendu):
    with pytest.raises(ErreurFiche, match=rf"astromancien : palier 100 / phase rafale : .*{attendu}"):
        _guide(_avec_pas(pas))
