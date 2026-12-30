from cache_jeu import entree_action, nettoyer_description

DIGNITE = {"Name@fr": "Dignité essentielle", "Name@en": "Essential Dignity", "ClassJobLevel": 15,
           "ClassJobCategory": {"fields": {"Name@fr": "AST"}}, "ActionCategory": {"fields": {"Name@fr": "Aptitude"}},
           "Recast100ms": 400, "Cast100ms": 0, "MaxCharges": 1, "Icon": {"id": 3141},
           "IsPlayerAction": True, "IsPvP": False, "IsRoleAction": False}


def test_entree_action():
    assert entree_action(3614, DIGNITE) == {
        "id": 3614, "fr": "Dignité essentielle", "en": "Essential Dignity", "niv": 15, "jobs": ["AST"],
        "type": "aptitude", "recharge": 40.0, "incantation": 0.0, "charges": 1, "icone": 3141,
        "joueur": True, "role": False, "desc": None}


def test_entree_action_de_role():
    f = {**DIGNITE, "ClassJobCategory": {"fields": {"Name@fr": "ÉLM OCC AST"}}, "IsRoleAction": True}
    assert entree_action(7561, f)["jobs"] == ["ÉLM", "OCC", "AST"] and entree_action(7561, f)["role"] is True


def test_entree_action_ecartee():
    for f in ({**DIGNITE, "IsPvP": True}, {**DIGNITE, "ClassJobLevel": 0}, {**DIGNITE, "Name@fr": ""},
              {**DIGNITE, "ClassJobCategory": {"fields": {"Name@fr": ""}}},
              {**DIGNITE, "ActionCategory": {"fields": {"Name@fr": "Transcendance"}}}):
        assert entree_action(1, f) is None


def test_nettoyer_description():
    assert nettoyer_description("Restaure les PV.\nPuissance\xa0: 400") == "Restaure les PV.\nPuissance\xa0: 400"
    assert nettoyer_description("<span>Soin</span> de <b>zone</b>") == "Soin de zone"
    assert nettoyer_description("") is None and nettoyer_description(None) is None
    assert nettoyer_description("<a><b></b></a>") is None


def test_entree_mission_aleatoire_garde_les_missions_et_le_challenge():
    from cache_jeu import entree_mission_aleatoire
    gain = {"Name@fr": "Mission aléatoire : gain de niveaux", "Name@en": "Duty Roulette: Leveling", "IsInDutyFinder": True}
    front = {"Name@fr": "Challenge quotidien : Front", "Name@en": "Daily Challenge: Frontline", "IsInDutyFinder": True}
    assert entree_mission_aleatoire(1, gain) == {"id": 1, "fr": "Mission aléatoire : gain de niveaux",
                                                 "en": "Duty Roulette: Leveling"}
    assert entree_mission_aleatoire(7, front)["en"] == "Daily Challenge: Frontline"


def test_entree_mission_aleatoire_ecarte_courses_jcj_et_lignes_vides():
    from cache_jeu import entree_mission_aleatoire
    course = {"Name@fr": "Course de chocobos : aléatoire", "Name@en": "Chocobo Race: Random", "IsInDutyFinder": True}
    cachee = {"Name@fr": "Mission aléatoire : x", "Name@en": "Duty Roulette: X", "IsInDutyFinder": False}
    assert entree_mission_aleatoire(21, course) is None
    assert entree_mission_aleatoire(99, cachee) is None
    assert entree_mission_aleatoire(0, {"Name@fr": "", "Name@en": "", "IsInDutyFinder": False}) is None
