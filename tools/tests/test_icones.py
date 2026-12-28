import io
import json

from PIL import Image

import icones
from icones import adresse, icones_utiles, preparer


def test_adresse():
    assert adresse(3141).endswith("path=ui/icon/003000/003141_hr1.tex&format=png")
    assert adresse(865).endswith("path=ui/icon/000000/000865_hr1.tex&format=png")


def _guide(brouillon, par_palier):
    return {
        "brouillon": brouillon,
        "paliers": {
            palier: {"sorts": [{"icone": i} for i in sorts], "autres": [{"icone": i} for i in autres]}
            for palier, (sorts, autres) in par_palier.items()
        },
    }


MAITRISE = {
    "astromancien": _guide(False, {"50": ([3141, 865], [20]), "100": ([3141, 7], [20, 9])}),
    "guerrier": _guide(True, {"50": ([500], [600])}),
}


def test_icones_utiles_ecarte_les_brouillons():
    # numéros distincts, triés, de tous les paliers, sorts et autres
    assert icones_utiles(MAITRISE, brouillons=False) == [7, 9, 20, 865, 3141]
    assert icones_utiles({"guerrier": MAITRISE["guerrier"]}, brouillons=False) == []
    assert icones_utiles(MAITRISE, brouillons=True) == [7, 9, 20, 500, 600, 865, 3141]


def _png(taille=160):
    tampon = io.BytesIO()
    Image.new("RGBA", (taille, taille), (200, 50, 50, 255)).save(tampon, "PNG")
    return tampon.getvalue()


class _Telechargeur:
    def __init__(self, reponse=None, erreur=None):
        self.appels = []
        self.reponse = reponse
        self.erreur = erreur

    def __call__(self, icone):
        self.appels.append(icone)
        if self.erreur:
            raise self.erreur
        return self.reponse


def _fichiers(dossier):
    return [p for p in dossier.rglob("*") if p.is_file()]


def test_preparer_telecharge_convertit_et_ne_redemande_pas(tmp_path):
    cache, sortie = tmp_path / "cache", tmp_path / "sortie"
    telecharger = _Telechargeur(reponse=_png())
    assert preparer([3141], cache, sortie, telecharger) == []
    assert telecharger.appels == [3141]
    assert (cache / "003141.png").exists()
    with Image.open(sortie / "003141.webp") as image:
        assert image.format == "WEBP"
        assert image.size == (80, 80)
    assert preparer([3141], cache, sortie, telecharger) == []
    assert len(telecharger.appels) == 1


def test_preparer_supprime_les_icones_devenues_inutiles(tmp_path):
    cache, sortie = tmp_path / "cache", tmp_path / "sortie"
    sortie.mkdir()
    (sortie / "000001.webp").write_bytes(b"ancienne")
    (sortie / "notes.txt").write_text("à garder", encoding="utf-8")
    cache.mkdir()
    (cache / "000001.png").write_bytes(_png())
    assert preparer([3141], cache, sortie, _Telechargeur(reponse=_png())) == []
    assert not (sortie / "000001.webp").exists()
    assert (sortie / "003141.webp").exists()
    assert (sortie / "notes.txt").exists()
    assert (cache / "000001.png").exists()


def test_preparer_signale_une_icone_en_echec(tmp_path):
    cache, sortie = tmp_path / "cache", tmp_path / "sortie"
    telecharger = _Telechargeur(erreur=OSError("réseau coupé"))
    assert preparer([3141], cache, sortie, telecharger) == [3141]
    assert _fichiers(tmp_path) == []


def test_preparer_refuse_une_reponse_qui_n_est_pas_une_image(tmp_path):
    cache, sortie = tmp_path / "cache", tmp_path / "sortie"
    telecharger = _Telechargeur(reponse=b"<html>erreur</html>")
    assert preparer([3141], cache, sortie, telecharger) == [3141]
    assert _fichiers(tmp_path) == []


def test_main_strict_echoue_s_il_manque_une_icone(tmp_path, monkeypatch, capsys):
    fichier = tmp_path / "maitrise.json"
    fichier.write_text(json.dumps({"astromancien": _guide(False, {"50": ([3141], [])})}), encoding="utf-8")
    monkeypatch.setattr(icones, "MAITRISE_JSON", fichier)
    monkeypatch.setattr(icones, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(icones, "SORTIE", tmp_path / "sortie")
    monkeypatch.setattr(icones, "telecharger_xivapi", _Telechargeur(erreur=OSError("coupé")))
    monkeypatch.delenv("JOBS_BROUILLONS", raising=False)
    assert icones.main(["--strict"]) == 1
    assert "AVERT icône manquante : 3141" in capsys.readouterr().out
    assert icones.main([]) == 0


def test_main_lit_jobs_brouillons(tmp_path, monkeypatch, capsys):
    fichier = tmp_path / "maitrise.json"
    fichier.write_text(json.dumps({"guerrier": _guide(True, {"50": ([500], [])})}), encoding="utf-8")
    monkeypatch.setattr(icones, "MAITRISE_JSON", fichier)
    monkeypatch.setattr(icones, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(icones, "SORTIE", tmp_path / "sortie")
    telecharger = _Telechargeur(reponse=_png())
    monkeypatch.setattr(icones, "telecharger_xivapi", telecharger)
    monkeypatch.delenv("JOBS_BROUILLONS", raising=False)
    assert icones.main([]) == 0
    assert telecharger.appels == []
    monkeypatch.setenv("JOBS_BROUILLONS", "1")
    assert icones.main([]) == 0
    assert telecharger.appels == [500]
    assert "1 icône(s) prête(s)" in capsys.readouterr().out


def test_main_n_accepte_que_jobs_brouillons_1(tmp_path, monkeypatch):
    """Même règle que le site (maitrise.ts) : seule la valeur « 1 » fait copier les icônes des brouillons."""
    fichier = tmp_path / "maitrise.json"
    fichier.write_text(json.dumps({"guerrier": _guide(True, {"50": ([500], [])})}), encoding="utf-8")
    monkeypatch.setattr(icones, "MAITRISE_JSON", fichier)
    monkeypatch.setattr(icones, "CACHE", tmp_path / "cache")
    monkeypatch.setattr(icones, "SORTIE", tmp_path / "sortie")
    telecharger = _Telechargeur(reponse=_png())
    monkeypatch.setattr(icones, "telecharger_xivapi", telecharger)
    for valeur in ("0", "oui", "true", " 1"):
        monkeypatch.setenv("JOBS_BROUILLONS", valeur)
        assert icones.main([]) == 0
    assert telecharger.appels == []
