import pytest

import site_data
from site_data import champs_lieu, depart_sur_carte, instances_du_dossier, montures_des_notes, notes_de_fiche


def test_champs_lieu():
    c = champs_lieu({"pnj": "totonowa", "lieu": "Thanalan occidental", "x": 23.2, "y": 16.6,
                     "carte": "w1f1/00", "facteur": 100})
    assert c == {"pnj": "Totonowa", "lieu": "Thanalan occidental", "x": 23.2, "y": 16.6,
                 "carte": "w1f1/00", "px": 54.15, "py": 38.05}


def test_champs_lieu_point_hors_image():
    c = champs_lieu({"pnj": "x", "lieu": "L", "x": 43.0, "y": 5.0, "carte": "w1f1/00", "facteur": 100})
    assert (c["carte"], c["px"], c["py"]) == (None, None, None)


def test_champs_lieu_vide():
    assert champs_lieu({}) == {"pnj": None, "lieu": None, "x": None, "y": None,
                              "carte": None, "px": None, "py": None}


def _note(kb, ident, titre, sources):
    chemin = kb / (ident.replace(".", "/") + ".md")
    chemin.parent.mkdir(parents=True, exist_ok=True)
    lignes = "".join(f"  - {s}\n" for s in sources)
    chemin.write_text(f"---\nid: {ident}\ntitre: \"{titre}\"\nsources:\n{lignes}---\n\nCorps.\n", encoding="utf-8")


def _fiche(sources, *phases):
    return {"sources": sources, "paliers": {100: {"phases": [{"id": f"p{i}", "source": s} for i, s in enumerate(phases)]}}}


def test_notes_de_fiche_rend_titre_et_adresses_externes(tmp_path):
    _note(tmp_path, "game.jobs.ast.rotation", "Astromancien — rotation",
          ["sources/game/x.md#a", "https://exemple.org/guide/", "http://autre.net/page"])
    _note(tmp_path, "game.jobs.ast.a-lancer-des-que-possible", "Astromancien — à lancer dès que possible", [])
    notes = notes_de_fiche("ast", _fiche(["game.jobs.ast.rotation"], "game.jobs.ast.a-lancer-des-que-possible",
                                         "https://guide.example/opener"), tmp_path)
    assert notes == {
        "game.jobs.ast.rotation": {"titre": "Astromancien — rotation",
                                   "externes": ["https://exemple.org/guide/", "http://autre.net/page"]},
        "game.jobs.ast.a-lancer-des-que-possible": {"titre": "Astromancien — à lancer dès que possible", "externes": []},
    }


def test_notes_de_fiche_refuse_une_source_de_phase_inconnue(tmp_path):
    _note(tmp_path, "game.jobs.ast.rotation", "R", [])
    with pytest.raises(SystemExit) as e:
        notes_de_fiche("ast", _fiche(["game.jobs.ast.rotation"], "game.jobs.ast.rotation", "game.jobs.ast.absente"), tmp_path)
    message = str(e.value)
    assert "ast.yaml" in message and "palier 100" in message and "phase p1" in message and "game.jobs.ast.absente" in message


def test_notes_de_fiche_refuse_une_adresse_qui_n_est_pas_http(tmp_path):
    _note(tmp_path, "game.jobs.ast.rotation", "R", [])
    with pytest.raises(SystemExit) as e:
        notes_de_fiche("ast", _fiche(["game.jobs.ast.rotation"], "ftp://exemple.org/x"), tmp_path)
    assert "phase p0" in str(e.value)


def test_notes_de_fiche_refuse_une_source_de_fiche_inconnue(tmp_path):
    with pytest.raises(SystemExit) as e:
        notes_de_fiche("ast", _fiche(["game.jobs.ast.absente"]), tmp_path)
    assert "game.jobs.ast.absente" in str(e.value)


def test_montures_des_notes(tmp_path):
    (tmp_path / "essai.md").write_text(
        "---\nid: x\n---\nTexte.\n\n| Monture | Patch | Source |\n|---|---|---|\n"
        "| **Chocobo destrier** (*Company Chocobo*) | 2.0 | quête |\n"
        "| **Landerwaffe** (*Landerwaffe*) (2 places) | 5.5 | quête |\n"
        "| Amalj'aa | **Draconide de cavalerie** (*Cavalry Drake*) | 2.1 | vendeur |\n"
        "- **Pas un tableau** (*Not A Row*)\n",
        encoding="utf-8")
    assert montures_des_notes(tmp_path) == {"company chocobo", "landerwaffe", "cavalry drake"}


def test_depart_sur_carte_prend_la_carte_d_une_quete_du_meme_lieu():
    lieux = {"1": {"lieu": "Ailleurs", "carte": "x1f1/00", "facteur": 200},
             "2": {"lieu": "Thanalan septentrional", "carte": None, "facteur": None},
             "3": {"lieu": "Thanalan septentrional", "carte": "w1f5/00", "facteur": 100}}
    d = depart_sur_carte({"pnj": "Raubahn", "lieu": "Thanalan septentrional", "x": 15.6, "y": 17.0}, lieux)
    assert champs_lieu(d) == {"pnj": "Raubahn", "lieu": "Thanalan septentrional", "x": 15.6, "y": 17.0,
                              "carte": "w1f5/00", "px": 35.61, "py": 39.02}


def test_depart_sur_carte_sans_quete_dans_le_lieu():
    d = depart_sur_carte({"pnj": "Raubahn", "lieu": "Thanalan septentrional", "x": 15.6, "y": 17.0}, {})
    assert (champs_lieu(d)["carte"], champs_lieu(d)["px"]) == (None, None)


def test_main_sans_missions_json(tmp_path, monkeypatch):
    monkeypatch.setattr(site_data, "CACHE", tmp_path)
    with pytest.raises(SystemExit) as e:
        site_data.main()
    assert "cache ancien" in str(e.value)


FICHE_ESSAI = """\
brouillon: {brouillon}
slug: essai
type: defi
patch: "7.58"
maj: 2026-12-30
difficultes:
  normal:
    mission: 56
    boss:
      - {{id: b, nom: {{fr: B, en: B}}, salle: {{x: 50, y: 50, cote: 10}}, phases: [p]}}
phases:
  p:
    titre: P
    quand: Q
    fiab: R
    source: sources/s.md#a
    consignes: {{tous: {{long: Long, court: Court}}}}
"""
MISSION = {56: {"id": 56, "fr": "Essai", "en": "Test", "niv": 20, "niv_sync": 20, "il": 0, "joueurs": 4,
                "carte": "w1fa/00", "ext": 0, "contenu": 1}}


def _instances(tmp_path, texte, brouillons=False, nom="essai"):
    (tmp_path / "sources").mkdir(exist_ok=True)
    (tmp_path / "sources" / "s.md").write_text("# A\n", encoding="utf-8")
    (tmp_path / "fiches").mkdir(exist_ok=True)
    (tmp_path / "fiches" / f"{nom}.yaml").write_text(texte, encoding="utf-8")
    return instances_du_dossier(tmp_path / "fiches", tmp_path, brouillons, MISSION,
                                lambda i: None, lambda i: None, lambda c: None, lambda c: [])


def test_instances_fiche_invalide_arrete(tmp_path):
    with pytest.raises(SystemExit) as e:
        _instances(tmp_path, FICHE_ESSAI.format(brouillon="false").replace("type: defi", "type: nimporte"))
    assert "fiche d'instance" in str(e.value) and "essai.yaml" in str(e.value)


def test_instances_brouillon_ecarte_sauf_demande(tmp_path):
    assert _instances(tmp_path, FICHE_ESSAI.format(brouillon="true"))[0] == []
    liste, avert = _instances(tmp_path, FICHE_ESSAI.format(brouillon="true"), brouillons=True)
    assert [(i["slug"], i["brouillon"], i["extension"]) for i in liste] == [("essai", True, "A Realm Reborn")]
    assert avert == []
    assert _instances(tmp_path, FICHE_ESSAI.format(brouillon="false"))[0][0]["brouillon"] is False
