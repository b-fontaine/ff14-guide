from progression import norm, propre


def test_norm_retire_le_pictogramme_du_jeu():
    # Dans les données du jeu, certaines quêtes annexes commencent par un pictogramme (zone privée d'Unicode) ;
    # le Lodestone affiche une espace à la place.
    assert norm(" Le signe des carottes") == norm(" Le signe des carottes") == "le signe des carottes"


def test_norm_retire_cesures_et_apostrophes_typographiques():
    assert norm("L’heure du re­tour") == "l'heure du retour"


def test_propre_retire_le_pictogramme_du_jeu():
    assert propre(" De l’aide") == "De l’aide"
