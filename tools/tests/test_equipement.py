"""Tests des calculs de l'équipement : paliers de vivacité et effet des points."""
import pytest

from equipement import effet_points, marches_vivacite


def test_marches_vivacite():
    m = marches_vivacite()
    assert [x["delai"] for x in m] == [2.5, 2.49, 2.48, 2.47, 2.46, 2.45, 2.44, 2.43, 2.42, 2.41, 2.4]
    assert [x["seuil"] for x in m] == [420, 442, 527, 613, 698, 784, 870, 955, 1041, 1126, 1212]


def test_effet_de_54_points():
    assert effet_points("critique") == (0.3, 0.4)
    assert effet_points("coup-direct") == (1.0, 1.1)
    assert effet_points("determination") == (0.2, 0.3)
    assert effet_points("tenacite") == (0.1, 0.2)


def test_statistique_inconnue():
    with pytest.raises(ValueError):
        effet_points("vivacite")


# --- Fichier éditorial : validation et construction ---------------------------

import copy
import json
from pathlib import Path

from equipement import ErreurEquipement, charger, construire

RACINE = Path(__file__).resolve().parents[2]

PARAMETRES = [{"id": 27, "fr": "Critique", "en": "Critical Hit"},
              {"id": 22, "fr": "Coups nets", "en": "Direct Hit Rate"},
              {"id": 45, "fr": "Vivacité", "en": "Skill Speed"},
              {"id": 46, "fr": "Célérité", "en": "Spell Speed"}]
OBJETS = [{"id": 41772, "fr": "Matéria de la barbarie maîtrisée XII", "en": "Savage Aim Materia XII"},
          {"id": 49240, "fr": "Pop-corn au caramel", "en": "Caramel Popcorn"}]

NOTE_FIABLE = """---
id: game.essai.fiable
perime_apres: 2027-02-19
---
La Critique compte d'abord `[R]`.

Une affirmation douteuse `[M]`.

## Paliers `[R]`
1. **Première marche** : des objets 750.
"""

NOTE_PROCHE = """---
id: game.essai.proche
perime_apres: 2027-01-15
---
Les Coups nets ensuite `[O]`.
"""

FIABLE = {"note": "game.essai.fiable", "extrait": "La Critique compte d'abord"}
DOUTEUSE = {"note": "game.essai.fiable", "extrait": "Une affirmation douteuse"}


@pytest.fixture
def kb(tmp_path):
    dossier = tmp_path / "game" / "essai"
    dossier.mkdir(parents=True)
    (dossier / "fiable.md").write_text(NOTE_FIABLE, encoding="utf-8")
    (dossier / "proche.md").write_text(NOTE_PROCHE, encoding="utf-8")
    return tmp_path


def contenu_minimal():
    return copy.deepcopy({
        "vivacite": {"recoupe": True, "source": FIABLE},
        "echelle": [{"id": "mathematics", "titre": "Mathématique", "texte": "Des objets 750.",
                     "min": 750, "source": {"note": "game.essai.fiable", "extrait": "Première marche : des objets 750"}}],
        "essentiels": {"mathematics": {"titre": "Dépensez-les.", "texte": "Sans plafond.", "source": FIABLE}},
        "materia": {"nom": "Matéria de la barbarie maîtrisée XII", "points": 54, "source": FIABLE,
                    "effets": [{"stat": "critique", "nom": "Critique", "texte": "de chances de critique.",
                                 "source": FIABLE}]},
        "roles": {"tank": {
            "titre": "Tank",
            "brouillon": False,
            "essentiel": {"comprendre": {"titre": "Le niveau d'objet.", "texte": "Puis la Critique.", "source": FIABLE},
                          "regler": {"titre": "Critique partout.", "texte": "Sauf au rouge.", "source": FIABLE}},
            "ordre": [{"nom": "Critique", "rang": "1 · en premier", "texte": "Plus fort.", "source": FIABLE},
                      {"nom": "Vivacité", "rang": "À part", "texte": "Pour un palier.", "a_part": True, "source": FIABLE}],
            "jobs": [{"id": "paladin", "nom": "Paladin", "source": "Source : essai.",
                      "ordre": {"lignes": [{"nom": "Critique", "note": "partout", "source": FIABLE}],
                                "note": {"texte": "Note.", "source": FIABLE}, "source": FIABLE},
                      "paliers": {"delais": [2.5, 2.46], "source": FIABLE},
                      "pourquoi": {"texte": "Parce que.", "source": FIABLE}}],
            "jauge": [{"nom": "Critique", "base": 270, "max": 300}],
            "geste": [{"titre": "Sertir", "texte": "Critique.", "source": FIABLE,
                       "objets": ["Matéria de la barbarie maîtrisée XII"]}],
            "plus_loin": [{"titre": "Plus loin", "texte": "Simuler.", "source": FIABLE}],
        }},
    })


def construire_essai(contenu, kb):
    return construire(contenu, kb, PARAMETRES, OBJETS)


def test_contenu_minimal_se_construit(kb):
    resultat = construire_essai(contenu_minimal(), kb)
    job = resultat["roles"]["tank"]["jobs"][0]
    assert job["etiquette"] == "tierce" and job["ordre_du_role"] is False
    assert job["paliers"] == [2.5, 2.46]
    assert "698" in job["points"]
    assert resultat["materia"]["effets"][0]["min"] == 0.3
    assert resultat["vivacite"]["marches"][4] == {"delai": 2.46, "seuil": 698}


def test_refuse_entree_sans_source(kb):
    contenu = contenu_minimal()
    del contenu["roles"]["tank"]["geste"][0]["source"]
    with pytest.raises(ErreurEquipement, match="geste"):
        construire_essai(contenu, kb)


def test_refuse_note_inconnue(kb):
    contenu = contenu_minimal()
    contenu["echelle"][0]["source"] = {"note": "game.essai.absente", "extrait": "x"}
    with pytest.raises(ErreurEquipement, match="game.essai.absente"):
        construire_essai(contenu, kb)


def test_refuse_extrait_non_fiable(kb):
    contenu = contenu_minimal()
    contenu["roles"]["tank"]["ordre"][0]["source"] = DOUTEUSE
    with pytest.raises(ErreurEquipement, match="ordre"):
        construire_essai(contenu, kb)
    contenu["roles"]["tank"]["ordre"][0]["a_relire"] = True
    carte = construire_essai(contenu, kb)["roles"]["tank"]["ordre"][0]
    assert carte["a_relire"] is True


def test_refuse_extrait_absent_de_la_note(kb):
    contenu = contenu_minimal()
    contenu["roles"]["tank"]["ordre"][0]["source"] = {"note": "game.essai.fiable", "extrait": "jamais écrit"}
    with pytest.raises(ErreurEquipement, match="introuvable"):
        construire_essai(contenu, kb)


def test_job_a_relire_prend_l_ordre_du_role(kb):
    contenu = contenu_minimal()
    contenu["roles"]["tank"]["jobs"][0]["ordre"] = {"source": DOUTEUSE, "a_relire": True,
                                                     "note": {"texte": "Le guide ne donne pas d'ordre.",
                                                              "source": DOUTEUSE}}
    job = construire_essai(contenu, kb)["roles"]["tank"]["jobs"][0]
    assert job["ordre_du_role"] is True
    assert job["etiquette"] == "a-relire"
    assert [ligne["nom"] for ligne in job["ordre"]] == ["Critique"]


def test_refuse_nom_absent_du_jeu(kb):
    contenu = contenu_minimal()
    contenu["roles"]["tank"]["ordre"][0]["nom"] = "Coup direct"
    with pytest.raises(ErreurEquipement, match="Coup direct"):
        construire_essai(contenu, kb)
    contenu = contenu_minimal()
    contenu["roles"]["tank"]["geste"][0]["objets"] = ["Caramel Popcorn"]
    with pytest.raises(ErreurEquipement, match="Caramel Popcorn"):
        construire_essai(contenu, kb)


def test_role_en_brouillon_marque(kb):
    # Tous les rôles sont écrits ; le site décide à la construction lesquels il publie.
    assert construire_essai(contenu_minimal(), kb)["roles"]["tank"]["brouillon"] is False
    contenu = contenu_minimal()
    contenu["roles"]["tank"]["brouillon"] = True
    assert construire_essai(contenu, kb)["roles"]["tank"]["brouillon"] is True


def test_perime_apres_est_la_date_la_plus_proche(kb):
    contenu = contenu_minimal()
    assert construire_essai(contenu, kb)["perime_apres"] == "2027-02-19"
    contenu["roles"]["tank"]["geste"][0]["source"] = {"note": "game.essai.proche", "extrait": "Les Coups nets ensuite"}
    assert construire_essai(contenu, kb)["perime_apres"] == "2027-01-15"


def test_sans_recoupement_aucun_seuil(kb):
    contenu = contenu_minimal()
    contenu["vivacite"]["recoupe"] = False
    resultat = construire_essai(contenu, kb)
    assert resultat["vivacite"]["recoupe"] is False
    assert all("seuil" not in marche for marche in resultat["vivacite"]["marches"])
    for role in resultat["roles"].values():
        for job in role["jobs"]:
            assert "698" not in job["points"] and "point" not in job["points"]


def test_refuse_mot_interdit(kb):
    contenu = contenu_minimal()
    contenu["roles"]["tank"]["plus_loin"][0]["texte"] = "Visez le bon GCD."
    with pytest.raises(ErreurEquipement, match="GCD"):
        construire_essai(contenu, kb)


def test_fichier_reel_se_construit():
    cache = RACINE / "data" / "cache"
    if not (cache / "parametres.json").exists() or not (cache / "objets-equipement.json").exists():
        pytest.skip("data/cache absent : lancer python3 tools/cache_jeu.py")
    parametres = json.loads((cache / "parametres.json").read_text(encoding="utf-8"))
    objets = json.loads((cache / "objets-equipement.json").read_text(encoding="utf-8"))
    contenu = charger(RACINE / "tools" / "equipement.yaml")
    resultat = construire(contenu, RACINE / ".kb", parametres, objets)
    assert resultat["perime_apres"] == "2027-02-19"
    tank = resultat["roles"]["tank"]
    assert [job["id"] for job in tank["jobs"]] == ["paladin", "guerrier", "chevalier-noir", "pistosabreur"]
    jobs = {job["id"]: job for job in tank["jobs"]}
    assert jobs["paladin"]["paliers"] == []
    assert jobs["chevalier-noir"]["paliers"] == [2.5, 2.46]
    assert "698" in jobs["chevalier-noir"]["points"] and "matéria" not in jobs["chevalier-noir"]["points"]
    assert jobs["pistosabreur"]["ordre_du_role"] is True
    assert jobs["pistosabreur"]["etiquette"] == "a-relire"
    assert [m["min"] for m in resultat["echelle"] if m["min"] is not None] == [750, 780]
    coups_nets = next(e for e in resultat["materia"]["effets"] if e["stat"] == "coup-direct")
    assert (coups_nets["nom"], coups_nets["min"], coups_nets["max"]) == ("Coups nets", 1.0, 1.1)
    assert tank["jauge_illustration"] is True
    assert "rouge" in tank["jauge_texte"]
    assert len(resultat["provenance"]) == 5 and "xivgear" in resultat["provenance"][3]["texte"]
    assert "Célérité" in resultat["provenance"][4]["texte"]
    tenacite = next(e for e in resultat["materia"]["effets"] if e["stat"] == "tenacite")
    assert tenacite["roles"] == ["tank"] and "roles" not in coups_nets
    soigneur = resultat["roles"]["soigneur"]
    assert soigneur["brouillon"] is False and soigneur["vitesse"] == "Célérité" and tank["vitesse"] == "Vivacité"
    assert [job["id"] for job in soigneur["jobs"]] == ["mage-blanc", "erudit", "astromancien", "sage"]
    soins = {job["id"]: job for job in soigneur["jobs"]}
    assert soins["erudit"]["points"] == "2,40 s demande 1 212 points de Célérité."
    assert soins["astromancien"]["paliers"] == [2.43] and soins["astromancien"]["ordre_du_role"] is True
    assert [l["nom"] for l in soins["astromancien"]["ordre"]] == ["Critique", "Coups nets", "Détermination"]
    assert soins["mage-blanc"]["paliers"] == [] and soins["sage"]["paliers"] == []
    assert [c["nom"] for c in soigneur["ordre"] if c["a_part"]] == ["Piété", "Célérité"]
    assert "13 ou 14 points" in resultat["vivacite"]["explications"][2]["texte"]
    assert tank["brouillon"] is False
    assert resultat["echelle_provenance"][0]["notes"] == ["game.guides.niveau-max.equipement-par-paliers"]
    plus_loin = {bloc["titre"]: bloc for bloc in tank["plus_loin"]}
    assert plus_loin["Simuler tout un équipement"]["a_relire"] is False
    repas = next(etape for etape in tank["geste"] if etape["titre"] == "Un repas, si vous voulez")
    assert repas["a_relire"] is True and "les guides citent" not in repas["texte"].lower()


# --- Attribution de l'étiquette qui régit un extrait --------------------------

NOTE_ATTRIBUTION = """---
id: game.essai.attribution
perime_apres: 2027-02-19
---
- Le guide conseille d'éviter la Vivacité `[R]` ; d'où le délai de base de 2,50 s, déduction `[M]` (voir plus bas).

**Équipement sans raid** `[?]` : guide illisible. Vu : des objets 770 `[R]`.

**Palier de vitesse** `[R]` (guide relu) : 2,50 s par défaut.

Les Coups nets reviennent `[O]` ; le bonus reste fixe `[O]`.

## Paliers `[R]`
1. **Mathématique** : objets 750-760.
"""


@pytest.fixture
def kb_attribution(kb):
    (kb / "game" / "essai" / "attribution.md").write_text(NOTE_ATTRIBUTION, encoding="utf-8")
    return kb


def avec_source_de_geste(extrait, a_relire=False):
    contenu = contenu_minimal()
    etape = contenu["roles"]["tank"]["geste"][0]
    etape["source"] = {"note": "game.essai.attribution", "extrait": extrait}
    if a_relire:
        etape["a_relire"] = True
    return contenu


def test_ligne_r_puis_m_refuse_ce_qui_suit_le_r(kb_attribution):
    construire_essai(avec_source_de_geste("Le guide conseille d'éviter la Vivacité"), kb_attribution)
    with pytest.raises(ErreurEquipement, match=r"\[M\]"):
        construire_essai(avec_source_de_geste("d'où le délai de base de 2,50 s"), kb_attribution)


def test_extrait_qui_contient_une_etiquette_douteuse_est_refuse(kb_attribution):
    with pytest.raises(ErreurEquipement, match=r"\[M\]"):
        construire_essai(avec_source_de_geste("d'où le délai de base de 2,50 s, déduction [M] ("),
                         kb_attribution)


def test_etiquette_douteuse_en_tete_de_paragraphe_regit_la_suite(kb_attribution):
    with pytest.raises(ErreurEquipement, match=r"\[\?\]"):
        construire_essai(avec_source_de_geste("guide illisible"), kb_attribution)


def test_etiquette_fiable_en_tete_de_paragraphe(kb_attribution):
    construire_essai(avec_source_de_geste("2,50 s par défaut"), kb_attribution)


def test_repli_sur_l_etiquette_du_titre(kb_attribution):
    construire_essai(avec_source_de_geste("Mathématique : objets 750-760"), kb_attribution)


def test_etiquette_officielle_par_champ(kb_attribution):
    contenu = contenu_minimal()
    officielle = {"note": "game.essai.attribution", "extrait": "le bonus reste fixe"}
    contenu["roles"]["tank"]["jobs"][0]["ordre"]["source"] = officielle
    contenu["roles"]["tank"]["jobs"][0]["paliers"]["source"] = officielle
    contenu["roles"]["tank"]["jobs"][0]["ordre"]["lignes"][0]["source"] = officielle
    contenu["roles"]["tank"]["jobs"][0]["ordre"]["note"]["source"] = officielle
    contenu["roles"]["tank"]["jobs"][0]["pourquoi"]["source"] = officielle
    assert construire_essai(contenu, kb_attribution)["roles"]["tank"]["jobs"][0]["etiquette"] == "officielle"


@pytest.mark.parametrize("bloc", [
    lambda c: c["essentiels"]["mathematics"],
    lambda c: c.setdefault("evercold", {"texte": "Evercold.", "source": FIABLE}),
    lambda c: c["materia"],
    lambda c: c["materia"]["effets"][0],
    lambda c: c["materia"].setdefault("vivacite", {"nom": "Vivacité", "titre": "Rien", "texte": "x", "source": FIABLE}),
    lambda c: c["roles"]["tank"]["essentiel"]["comprendre"],
])
def test_a_relire_refuse_la_ou_la_page_ne_l_affiche_pas(kb, bloc):
    contenu = contenu_minimal()
    entree = bloc(contenu)
    entree["source"] = DOUTEUSE
    entree["a_relire"] = True
    with pytest.raises(ErreurEquipement, match="a_relire"):
        construire_essai(contenu, kb)


# --- Provenance, explications de l'escalier, phrase de la jauge ---------------

def avec_textes_de_provenance():
    contenu = contenu_minimal()
    contenu["provenance"] = [{"texte": "L'ordre vient des guides.", "source": FIABLE},
                             {"texte": "Seuils recoupés.", "si_recoupe": True, "source": FIABLE}]
    contenu["vivacite"]["explications"] = [
        {"texte": "Une marche de Critique tous les {pas_critique} points.", "source": FIABLE}]
    contenu["roles"]["tank"]["jauge_texte"] = {"texte": "La valeur passe au rouge.", "source": FIABLE}
    return contenu


def test_provenance_explications_et_jauge_portees(kb):
    resultat = construire_essai(avec_textes_de_provenance(), kb)
    assert resultat["provenance"] == [{"texte": "L'ordre vient des guides."}, {"texte": "Seuils recoupés."}]
    assert resultat["vivacite"]["explications"] == [{"texte": "Une marche de Critique tous les 13 ou 14 points."}]
    assert resultat["roles"]["tank"]["jauge_texte"] == "La valeur passe au rouge."


def test_provenance_sans_recoupement_retire_la_phrase_du_recoupement(kb):
    contenu = avec_textes_de_provenance()
    contenu["vivacite"]["recoupe"] = False
    assert construire_essai(contenu, kb)["provenance"] == [{"texte": "L'ordre vient des guides."}]


def test_pas_de_critique_calcule():
    from equipement import pas_critique
    assert pas_critique() == "13 ou 14"


@pytest.mark.parametrize("bloc", [
    lambda c: c["provenance"][0],
    lambda c: c["vivacite"]["explications"][0],
    lambda c: c["roles"]["tank"]["jauge_texte"],
])
def test_textes_de_provenance_exigent_une_source_fiable(kb, bloc):
    contenu = avec_textes_de_provenance()
    del bloc(contenu)["source"]
    with pytest.raises(ErreurEquipement, match="source"):
        construire_essai(contenu, kb)
    contenu = avec_textes_de_provenance()
    entree = bloc(contenu)
    entree["source"] = DOUTEUSE
    entree["a_relire"] = True
    with pytest.raises(ErreurEquipement, match="a_relire"):
        construire_essai(contenu, kb)


# --- Étiquette d'un extrait présent plusieurs fois : la pire l'emporte ---------

NOTE_DOUBLE = """---
id: game.essai.double
perime_apres: 2027-02-19
---
- Paladin : d'où le délai de base de 2,50 s, déduction `[M]` ;
- Guerrier : 2,50 s conseillé `[R]` ;

Une fois 2,50 s `[R]`, puis encore 2,50 s `[?]`.
"""


@pytest.fixture
def kb_double(kb):
    (kb / "game" / "essai" / "double.md").write_text(NOTE_DOUBLE, encoding="utf-8")
    return kb


def avec_source_double(extrait):
    contenu = contenu_minimal()
    contenu["roles"]["tank"]["geste"][0]["source"] = {"note": "game.essai.double", "extrait": extrait}
    return contenu


def test_extrait_dans_plusieurs_unites_prend_la_pire_etiquette(kb_double):
    # « 2,50 s » figure sous [M] (Paladin), sous [R] (Guerrier) et sous [?] : la pire l'emporte.
    with pytest.raises(ErreurEquipement, match=r"\[\?\]"):
        construire_essai(avec_source_double("2,50 s"), kb_double)


def test_extrait_unique_reste_accepte(kb_double):
    construire_essai(avec_source_double("Guerrier : 2,50 s conseillé"), kb_double)


def test_extrait_repete_dans_une_meme_unite_prend_la_pire_etiquette(kb):
    (kb / "game" / "essai" / "meme.md").write_text(
        "---\nid: game.essai.meme\nperime_apres: 2027-02-19\n---\n"
        "Une fois 2,50 s `[R]`, puis encore 2,50 s `[?]`.\n", encoding="utf-8")
    contenu = contenu_minimal()
    contenu["roles"]["tank"]["geste"][0]["source"] = {"note": "game.essai.meme", "extrait": "Une fois"}
    construire_essai(contenu, kb)
    # « 2,50 s » paraît deux fois dans le paragraphe, sous [R] puis sous [?] : le [?] l'emporte.
    contenu["roles"]["tank"]["geste"][0]["source"] = {"note": "game.essai.meme", "extrait": "2,50 s"}
    with pytest.raises(ErreurEquipement, match=r"\[\?\]"):
        construire_essai(contenu, kb)


# --- Source obligatoire : essentiels, effets de la matéria, plus loin, essentiel du rôle

@pytest.mark.parametrize("bloc", [
    lambda c: c["essentiels"]["mathematics"],
    lambda c: c["materia"]["effets"][0],
    lambda c: c["roles"]["tank"]["plus_loin"][0],
    lambda c: c["roles"]["tank"]["essentiel"]["comprendre"],
])
def test_source_obligatoire(kb, bloc):
    contenu = contenu_minimal()
    bloc(contenu).pop("source", None)
    with pytest.raises(ErreurEquipement, match="source manquant"):
        construire_essai(contenu, kb)


# --- Sans date de péremption ---------------------------------------------------

def test_refuse_un_resultat_sans_perime_apres(kb):
    (kb / "game" / "essai" / "fiable.md").write_text(
        NOTE_FIABLE.replace("perime_apres: 2027-02-19\n", ""), encoding="utf-8")
    with pytest.raises(ErreurEquipement, match="perime_apres"):
        construire_essai(contenu_minimal(), kb)


# --- Provenance de l'échelle ---------------------------------------------------

def test_provenance_de_l_echelle_portee_avec_ses_notes(kb):
    contenu = contenu_minimal()
    contenu["echelle_provenance"] = [{"texte": "Les marches viennent d'une source tierce.",
                                      "source": [FIABLE, {"note": "game.essai.proche", "extrait": "Les Coups nets ensuite"}]}]
    assert construire_essai(contenu, kb)["echelle_provenance"] == [
        {"texte": "Les marches viennent d'une source tierce.", "notes": ["game.essai.fiable", "game.essai.proche"]}]


def test_provenance_de_l_echelle_absente_donne_une_liste_vide(kb):
    assert construire_essai(contenu_minimal(), kb)["echelle_provenance"] == []


def test_provenance_de_l_echelle_exige_une_source_fiable(kb):
    contenu = contenu_minimal()
    contenu["echelle_provenance"] = [{"texte": "Sans source."}]
    with pytest.raises(ErreurEquipement, match="echelle_provenance.*source"):
        construire_essai(contenu, kb)
    contenu["echelle_provenance"] = [{"texte": "Douteux.", "source": DOUTEUSE, "a_relire": True}]
    with pytest.raises(ErreurEquipement, match="a_relire"):
        construire_essai(contenu, kb)


# --- Fiches de job : pourquoi, note de l'ordre et notes de ligne sont sourcés ---

def job_minimal(contenu):
    return contenu["roles"]["tank"]["jobs"][0]


def test_textes_de_fiche_rendus_en_clair(kb):
    job = construire_essai(contenu_minimal(), kb)["roles"]["tank"]["jobs"][0]
    assert job["pourquoi"] == "Parce que."
    assert job["ordre_note"] == "Note."
    assert job["ordre"] == [{"nom": "Critique", "note": "partout"}]


@pytest.mark.parametrize("modifier, lieu", [
    (lambda j: j.__setitem__("pourquoi", "Parce que."), "pourquoi"),
    (lambda j: j["pourquoi"].pop("source"), "pourquoi"),
    (lambda j: j["ordre"].__setitem__("note", "Note."), "ordre / note"),
    (lambda j: j["ordre"]["note"].pop("source"), "ordre / note"),
    (lambda j: j["ordre"]["lignes"][0].pop("source"), r"ordre / lignes\[0\]"),
])
def test_texte_de_fiche_sans_source_refuse(kb, modifier, lieu):
    contenu = contenu_minimal()
    modifier(job_minimal(contenu))
    with pytest.raises(ErreurEquipement, match=lieu + ".*source"):
        construire_essai(contenu, kb)


def test_ligne_sans_note_se_passe_de_source(kb):
    contenu = contenu_minimal()
    job_minimal(contenu)["ordre"]["lignes"] = [{"nom": "Critique"}]
    assert construire_essai(contenu, kb)["roles"]["tank"]["jobs"][0]["ordre"] == [{"nom": "Critique", "note": ""}]


@pytest.mark.parametrize("champ, parent, bloc", [
    ("pourquoi", "paliers", lambda j: j["pourquoi"]),
    ("ordre / note", "ordre", lambda j: j["ordre"]["note"]),
    ("ordre / lignes", "ordre", lambda j: j["ordre"]["lignes"][0]),
])
def test_texte_de_fiche_douteux_demande_a_relire_sur_son_champ(kb, champ, parent, bloc):
    contenu = contenu_minimal()
    job = job_minimal(contenu)
    bloc(job)["source"] = DOUTEUSE
    with pytest.raises(ErreurEquipement, match=champ + r".*\[M\]"):
        construire_essai(contenu, kb)
    # a_relire se pose sur ordre ou paliers, que la fiche sait afficher « À relire ».
    job[parent]["a_relire"] = True
    rendu = construire_essai(contenu, kb)["roles"]["tank"]["jobs"][0]
    assert rendu["etiquettes"][parent] == "a-relire" and rendu["etiquette"] == "a-relire"


def test_etiquette_d_un_champ_compte_ses_textes(kb_attribution):
    # ordre sourcé [O], mais sa note sourcée [R] : le champ n'est plus « officiel ».
    contenu = contenu_minimal()
    job = job_minimal(contenu)
    officielle = {"note": "game.essai.attribution", "extrait": "le bonus reste fixe"}
    job["ordre"]["source"] = officielle
    job["ordre"]["lignes"][0]["source"] = officielle
    job["ordre"]["note"]["source"] = officielle
    assert construire_essai(contenu, kb_attribution)["roles"]["tank"]["jobs"][0]["etiquettes"]["ordre"] == "officielle"
    job["ordre"]["note"]["source"] = FIABLE
    assert construire_essai(contenu, kb_attribution)["roles"]["tank"]["jobs"][0]["etiquettes"]["ordre"] == "tierce"


# --- Tableaux markdown : une ligne est une unité ---------------------------------

NOTE_TABLEAU = """---
id: game.essai.tableau
perime_apres: 2027-02-19
---
| Job | Délai |
|---|---|
| Paladin | 2,50 s `[R]` |
| Guerrier | 2,47 s |
| Sage | 2,45 s `[M]` |

## Seuils `[V]`

| Délai | Points |
|---|---|
| 2,49 s | 442 |
"""


@pytest.fixture
def kb_tableau(kb):
    (kb / "game" / "essai" / "tableau.md").write_text(NOTE_TABLEAU, encoding="utf-8")
    return kb


def avec_source_de_tableau(extrait):
    contenu = contenu_minimal()
    contenu["roles"]["tank"]["geste"][0]["source"] = {"note": "game.essai.tableau", "extrait": extrait}
    return contenu


def test_ligne_de_tableau_etiquetee_acceptee(kb_tableau):
    construire_essai(avec_source_de_tableau("Paladin | 2,50 s"), kb_tableau)


def test_ligne_de_tableau_sans_etiquette_n_herite_pas_de_ses_voisines(kb_tableau):
    # « Guerrier » suit une ligne [R] et précède une ligne [M] : elle n'a aucune étiquette à elle.
    with pytest.raises(ErreurEquipement, match=r"\[\?\]"):
        construire_essai(avec_source_de_tableau("Guerrier | 2,47 s"), kb_tableau)


def test_extrait_a_cheval_sur_deux_lignes_de_tableau_introuvable(kb_tableau):
    with pytest.raises(ErreurEquipement, match="introuvable"):
        construire_essai(avec_source_de_tableau("2,50 s [R] | | Guerrier"), kb_tableau)


def test_ligne_de_tableau_sous_un_titre_etiquete(kb_tableau):
    construire_essai(avec_source_de_tableau("2,49 s | 442"), kb_tableau)


# --- Plusieurs rôles : statistique de vitesse du rôle, effets réservés à un rôle ----

def avec_soigneur():
    contenu = contenu_minimal()
    soigneur = copy.deepcopy(contenu["roles"]["tank"])
    soigneur.update({"titre": "Soigneur", "vitesse": "Célérité"})
    contenu["roles"]["soigneur"] = soigneur
    return contenu


def test_vitesse_du_role_nommee_dans_les_points(kb):
    roles = construire_essai(avec_soigneur(), kb)["roles"]
    assert roles["tank"]["vitesse"] == "Vivacité"
    assert "698 points de Vivacité" in roles["tank"]["jobs"][0]["points"]
    assert roles["soigneur"]["vitesse"] == "Célérité"
    assert "698 points de Célérité" in roles["soigneur"]["jobs"][0]["points"]


def test_vitesse_du_role_absente_du_jeu_refusee(kb):
    contenu = avec_soigneur()
    contenu["roles"]["soigneur"]["vitesse"] = "Vitesse de sort"
    with pytest.raises(ErreurEquipement, match="soigneur / vitesse.*Vitesse de sort"):
        construire_essai(contenu, kb)


def test_effet_reserve_a_un_role(kb):
    contenu = avec_soigneur()
    assert "roles" not in construire_essai(contenu, kb)["materia"]["effets"][0]
    contenu["materia"]["effets"][0]["roles"] = ["tank"]
    assert construire_essai(contenu, kb)["materia"]["effets"][0]["roles"] == ["tank"]
    contenu["materia"]["effets"][0]["roles"] = ["mage"]
    with pytest.raises(ErreurEquipement, match="effets.*mage"):
        construire_essai(contenu, kb)
