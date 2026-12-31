from cache_jeu import entree_mission


def test_entree_mission():
    champs = {"Name@fr": "le Cratère des tisons (brutal)", "Name@en": "the Bowl of Embers (Hard)",
              "ClassJobLevelRequired": 50, "ClassJobLevelSync": 50, "ItemLevelRequired": 49,
              "ContentType": {"fields": {"Name@fr": "Défis"}},
              "ContentMemberType": {"fields": {"TanksPerParty": 2, "HealersPerParty": 2, "MeleesPerParty": 2, "RangedPerParty": 2,
                                           "PartyCount": 1}},
              "TerritoryType": {"fields": {"Map": {"fields": {"Id": "w1fa/00"}}, "ExVersion": {"row_id": 0}}},
              "Content": {"row_id": 20004}}
    assert entree_mission(59, champs) == {"id": 59, "fr": "le Cratère des tisons (brutal)", "en": "the Bowl of Embers (Hard)",
        "niv": 50, "niv_sync": 50, "il": 49, "type": "Défis", "joueurs": 8, "equipes": 1, "carte": "w1fa/00", "ext": 0, "contenu": 20004}


def test_entree_mission_sans_nom():
    assert entree_mission(1, {"Name@fr": ""}) is None


def test_entree_mission_raid_en_alliance():
    """Trois équipes de 8 : l'effectif est celui de l'alliance, pas d'une équipe."""
    champs = {"Name@fr": "la Tour de Cristal - Dédale antique",
              "ContentMemberType": {"fields": {"TanksPerParty": 1, "HealersPerParty": 2, "MeleesPerParty": 3,
                                               "RangedPerParty": 2, "PartyCount": 3}}}
    m = entree_mission(92, champs)
    assert (m["joueurs"], m["equipes"]) == (24, 3)


def test_entree_mission_sans_nombre_d_equipes():
    """Sans `PartyCount` (ou à 0), la mission compte une équipe."""
    for effectif in ({"TanksPerParty": 1, "HealersPerParty": 1, "MeleesPerParty": 1, "RangedPerParty": 1},
                     {"TanksPerParty": 1, "HealersPerParty": 1, "MeleesPerParty": 1, "RangedPerParty": 1, "PartyCount": 0}):
        m = entree_mission(4, {"Name@fr": "Sastasha", "ContentMemberType": {"fields": effectif}})
        assert (m["joueurs"], m["equipes"]) == (4, 1)
