import http.client
import io
import os

import pytest
from PIL import Image
from cartes import _salles, boite, nom_fichier, nom_recadrage, position, preparer, preparer_salles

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
    assert not cache.exists() or _fichiers(cache) == []
    assert not sortie.exists() or _fichiers(sortie) == []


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


def test_boite():
    assert boite({"x": 50.0, "y": 50.0, "cote": 10.0}, 2048) == (922, 922, 1126, 1126)


@pytest.mark.parametrize("salle", [{"x": 2.0, "y": 50.0, "cote": 10.0}, {"x": 50.0, "y": 50.0, "cote": 5.0}])
def test_boite_refuse(salle):
    with pytest.raises(ValueError):
        boite(salle, 2048)


def _salle(**changements):
    salle = {"carte": "w1f1/00", "x": 50.0, "y": 50.0, "cote": 10.0}
    salle.update(changements)
    salle["fichier"] = "salles/" + nom_recadrage(salle["carte"], salle)
    return salle


def _original(cache):
    cache.mkdir(parents=True, exist_ok=True)
    (cache / "w1f1-00.jpg").write_bytes(_jpeg())


def test_preparer_salles(tmp_path):
    cache, sortie = tmp_path / "cache", tmp_path / "sortie"
    _original(cache)
    salle = _salle()
    assert preparer_salles([salle], cache, sortie) == []
    with Image.open(sortie / salle["fichier"]) as image:
        assert image.format == "WEBP"
        assert image.size == (640, 640)


def test_preparer_salles_sans_original(tmp_path):
    cache, sortie = tmp_path / "cache", tmp_path / "sortie"
    salle = _salle()
    assert preparer_salles([salle], cache, sortie) == [salle["fichier"]]
    assert _fichiers(tmp_path) == []


def test_preparer_salles_hors_image(tmp_path):
    cache, sortie = tmp_path / "cache", tmp_path / "sortie"
    _original(cache)
    salle = _salle(x=2.0)
    assert preparer_salles([salle], cache, sortie) == [salle["fichier"]]
    assert not sortie.exists() or _fichiers(sortie) == []


def test_preparer_salles_deja_la(tmp_path):
    cache, sortie = tmp_path / "cache", tmp_path / "sortie"
    _original(cache)
    salle = _salle()
    preparer_salles([salle], cache, sortie)
    fichier = sortie / salle["fichier"]
    os.utime(fichier, (1_000_000, 1_000_000))
    assert preparer_salles([salle], cache, sortie) == []
    assert fichier.stat().st_mtime == 1_000_000


def test_salles_ignore_boss_sans_salle_ou_sans_carte():
    avec = _salle()
    sans_carte = {**_salle(x=40.0), "carte": None, "fichier": None}
    instances = [{"difficultes": [{"boss": [{"salle": avec}, {"salle": None}, {"salle": sans_carte}]}]}]
    assert _salles(instances) == [avec]
