from cache_jeu import entree_mission


def test_entree_mission():
    champs = {"Name@fr": "le Cratère des tisons (brutal)", "Name@en": "the Bowl of Embers (Hard)",
              "ClassJobLevelRequired": 50, "ClassJobLevelSync": 50, "ItemLevelRequired": 49,
              "ContentType": {"fields": {"Name@fr": "Défis"}},
              "ContentMemberType": {"fields": {"TanksPerParty": 2, "HealersPerParty": 2, "MeleesPerParty": 2, "RangedPerParty": 2}},
              "TerritoryType": {"fields": {"Map": {"fields": {"Id": "w1fa/00"}}, "ExVersion": {"row_id": 0}}},
              "Content": {"row_id": 20004}}
    assert entree_mission(59, champs) == {"id": 59, "fr": "le Cratère des tisons (brutal)", "en": "the Bowl of Embers (Hard)",
        "niv": 50, "niv_sync": 50, "il": 49, "type": "Défis", "joueurs": 8, "carte": "w1fa/00", "ext": 0, "contenu": 20004}


def test_entree_mission_sans_nom():
    assert entree_mission(1, {"Name@fr": ""}) is None
