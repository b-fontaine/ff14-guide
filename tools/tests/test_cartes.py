import http.client
import io

import pytest
from PIL import Image
from cartes import nom_fichier, position, preparer

def test_position_zone_ouverte():          # Totonowa, Thanalan occidental
    assert position(23.2, 100) == 54.15
    assert position(16.6, 100) == 38.05

def test_position_ville_et_zone_heavensward():
    assert position(6.6, 200) == 27.32
    assert position(30.6, 95) == 68.59

def test_position_hors_image_ou_inconnue():
    assert position(43.0, 100) is None      # au-delà du bord
    assert position(0.5, 100) is None       # avant le bord
    assert position(None, 100) is None
    assert position(12.0, None) is None
    assert position(12.0, 0) is None

def test_nom_fichier():
    assert nom_fichier("w1f1/00") == "w1f1-00.webp"

@pytest.mark.parametrize("mauvais", ["", "../etc/passwd", "w1f1/00/..", "a b/00", "w1f1"])
def test_nom_fichier_refuse(mauvais):
    with pytest.raises(ValueError):
        nom_fichier(mauvais)


CARTES = {"w1f1/00": {"fichier": "w1f1-00.webp", "lieu": "Test"}}


def _jpeg(taille=2048):
    tampon = io.BytesIO()
    Image.new("RGB", (taille, taille), (120, 90, 60)).save(tampon, "JPEG")
    return tampon.getvalue()


class _Telechargeur:
    def __init__(self, reponse=None, erreur=None):
        self.appels = []
        self.reponse = reponse
        self.erreur = erreur

    def __call__(self, carte):
        self.appels.append(carte)
        if self.erreur:
            raise self.erreur
        return self.reponse


def _fichiers(dossier):
    return [p for p in dossier.rglob("*") if p.is_file()]


def test_preparer_telecharge_reduit_et_ne_redemande_pas(tmp_path):
    cache, sortie = tmp_path / "cache", tmp_path / "sortie"
    telecharger = _Telechargeur(reponse=_jpeg())
    assert preparer(CARTES, cache, sortie, telecharger) == []
    assert telecharger.appels == ["w1f1/00"]
    assert (cache / "w1f1-00.jpg").exists()
    with Image.open(sortie / "w1f1-00.webp") as image:
        assert image.format == "WEBP"
        assert image.size == (1024, 1024)
    assert preparer(CARTES, cache, sortie, telecharger) == []
    assert len(telecharger.appels) == 1


def test_preparer_signale_une_carte_en_echec(tmp_path):
    cache, sortie = tmp_path / "cache", tmp_path / "sortie"
    telecharger = _Telechargeur(erreur=OSError("réseau coupé"))
    assert preparer(CARTES, cache, sortie, telecharger) == ["w1f1/00"]
    assert _fichiers(tmp_path) == []


def test_preparer_signale_une_lecture_incomplete(tmp_path):
    cache, sortie = tmp_path / "cache", tmp_path / "sortie"
    telecharger = _Telechargeur(erreur=http.client.IncompleteRead(b""))
    assert preparer(CARTES, cache, sortie, telecharger) == ["w1f1/00"]
    assert _fichiers(tmp_path) == []


def test_preparer_refuse_une_reponse_qui_n_est_pas_une_image(tmp_path):
    cache, sortie = tmp_path / "cache", tmp_path / "sortie"
    telecharger = _Telechargeur(reponse=b"<html>erreur</html>")
    assert preparer(CARTES, cache, sortie, telecharger) == ["w1f1/00"]
    assert _fichiers(cache) == [] if cache.exists() else True
    assert _fichiers(sortie) == [] if sortie.exists() else True


def test_preparer_ne_laisse_pas_de_fichier_temporaire(tmp_path, monkeypatch):
    cache, sortie = tmp_path / "cache", tmp_path / "sortie"

    def echec(source, destination):
        raise OSError("remplacement impossible")

    monkeypatch.setattr("cartes.os.replace", echec)
    assert preparer(CARTES, cache, sortie, _Telechargeur(reponse=_jpeg())) == ["w1f1/00"]
    assert [p for d in (cache, sortie) if d.exists() for p in _fichiers(d)] == []


def test_preparer_ecrit_des_fichiers_lisibles_par_tous(tmp_path):
    cache, sortie = tmp_path / "cache", tmp_path / "sortie"
    preparer(CARTES, cache, sortie, _Telechargeur(reponse=_jpeg()))
    for fichier in (cache / "w1f1-00.jpg", sortie / "w1f1-00.webp"):
        assert fichier.stat().st_mode & 0o777 == 0o644


def test_preparer_refait_une_sortie_absente_sans_reseau(tmp_path):
    cache, sortie = tmp_path / "cache", tmp_path / "sortie"
    telecharger = _Telechargeur(reponse=_jpeg())
    preparer(CARTES, cache, sortie, telecharger)
    (sortie / "w1f1-00.webp").unlink()
    assert preparer(CARTES, cache, sortie, telecharger) == []
    assert len(telecharger.appels) == 1
    assert (sortie / "w1f1-00.webp").exists()
