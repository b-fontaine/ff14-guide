from datetime import date

import pytest

from equipement import alerte_peremption
from site_data import champs_lieu, notes_de_fiche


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


def test_alerte_peremption_silencieuse_jusqu_a_la_date():
    assert alerte_peremption("2027-02-19", date(2027, 2, 19)) is None
    assert alerte_peremption("2027-02-19", date(2026, 12, 30)) is None


def test_alerte_peremption_le_lendemain():
    message = alerte_peremption("2027-02-19", date(2027, 2, 20))
    assert message is not None and "2027-02-19" in message
