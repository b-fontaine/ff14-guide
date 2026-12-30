from cache_jeu import entree_objet, entree_parametre


def test_entree_parametre():
    ligne = {"row_id": 22, "fields": {"Name@fr": "Coups nets", "Name@en": "Direct Hit Rate"}}
    assert entree_parametre(ligne) == {"id": 22, "fr": "Coups nets", "en": "Direct Hit Rate"}


def test_entree_parametre_sans_nom_francais():
    assert entree_parametre({"row_id": 0, "fields": {"Name@fr": "", "Name@en": ""}}) is None
    assert entree_parametre({"row_id": 9, "fields": {"Name@en": "Unused"}}) is None


def test_entree_objet():
    ligne = {"row_id": 33, "fields": {"Name@fr": "Matéria de critique XII", "Name@en": "Critical Hit Materia XII"}}
    assert entree_objet(ligne) == {"id": 33, "fr": "Matéria de critique XII", "en": "Critical Hit Materia XII"}


def test_entree_objet_resultat_de_recherche():
    # la recherche renvoie la même forme de ligne que la feuille : row_id et fields
    ligne = {"score": 1.0, "sheet": "Item", "row_id": 4639, "fields": {"Name@fr": "Steak de marmotte", "Name@en": "Marmot Steak"}}
    assert entree_objet(ligne) == {"id": 4639, "fr": "Steak de marmotte", "en": "Marmot Steak"}


def test_entree_objet_sans_nom_francais():
    assert entree_objet({"row_id": 1, "fields": {"Name@fr": "", "Name@en": "Gil"}}) is None
