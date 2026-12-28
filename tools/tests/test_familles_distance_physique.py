"""Colonnes de l'aide-mémoire du DPS à distance physique (tools/jobs/familles.yaml)."""
from pathlib import Path

import yaml

from site_data import ROLE

FAMILLES = yaml.safe_load(
    (Path(__file__).resolve().parents[1] / "jobs" / "familles.yaml").read_text(encoding="utf-8")
)


def test_le_role_du_machiniste_a_ses_colonnes():
    # site_data.py cherche les colonnes d'un job sous la clé de son rôle.
    assert ROLE["MCH"] == ROLE["BRD"] == ROLE["DNS"] == "dps-distance-physique"
    colonnes = FAMILLES["dps-distance-physique"]
    assert 1 <= len(colonnes) <= 5  # cinq colonnes au plus : au-delà, l'aide-mémoire défile en 1080p
    ids = [c["id"] for c in colonnes]
    assert len(set(ids)) == len(ids)
    assert all(c["titre"].strip() for c in colonnes)
