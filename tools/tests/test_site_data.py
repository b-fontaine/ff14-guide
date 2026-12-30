from datetime import date

import pytest

import site_data
from equipement import alerte_peremption
from site_data import (cartes_des_instances, ce_soir, champs_lieu, depart_sur_carte, instances_du_dossier,
                       montures_des_notes, notes_de_fiche)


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


# --- page « Ce soir »

MISSIONS = [{"id": 1, "fr": "Mission aléatoire : gain de niveaux", "en": "Duty Roulette: Leveling"}]


def _item(ident, cat, niv=15, priorite="utile", chapitre=0, essai=True, titre=None, texte="Pourquoi."):
    return {"id": ident, "cat": cat, "niv": niv, "priorite": priorite, "chapitre": chapitre, "essai": essai,
            "titre": titre or ident, "texte": texte}


def _section(rendez_vous=(), paliers=(), gold_saucer=(), plafonds=(50, 60, 70, 80, 90, 100)):
    return {"horaires": {"jour_utc": 15, "semaine": {"jour": 2, "heure_utc": 8}}, "plafonds": list(plafonds),
            "rendez_vous": list(rendez_vous), "paliers": list(paliers), "gold_saucer": list(gold_saucer)}


def test_ce_soir_rendez_vous_ouvert_par_une_entree_reprend_son_niveau_et_son_titre():
    items = [_item("mini-cactpot", "rendezvous", niv=15, chapitre=2, titre="Le Mini Cactpot", texte="Trois tickets.")]
    donnees, avert = ce_soir(_section([{"id": "mini-cactpot", "rythme": "jour", "ouvre": ["mini-cactpot"]}]), items, MISSIONS)
    assert avert == []
    assert donnees["horaires"] == {"jour_utc": 15, "semaine": {"jour": 2, "heure_utc": 8}}
    assert donnees["rendez_vous"] == [{"id": "mini-cactpot", "titre": "Le Mini Cactpot", "rythme": "jour", "niv": 15,
                                       "niv_max": None, "ch": 2, "essai": True, "ouvre": ["p:mini-cactpot"],
                                       "fenetre": None, "phrase": "Trois tickets.", "note": None}]


def test_ce_soir_mission_aleatoire_prend_son_nom_francais_du_jeu():
    rdv = {"id": "ma-gain-de-niveaux", "rythme": "jour", "mission_aleatoire": "Duty Roulette: Leveling", "niv": 16,
           "niv_max": 99, "phrase": "La plus rentable.", "note": "game/systemes/roulettes/lesquelles-faire-selon-niveau.md"}
    donnees, avert = ce_soir(_section([rdv]), [], MISSIONS)
    assert avert == []
    r = donnees["rendez_vous"][0]
    assert (r["titre"], r["niv"], r["niv_max"], r["ch"], r["essai"], r["ouvre"]) == (
        "Mission aléatoire : gain de niveaux", 16, 99, 0, True, [])


def test_ce_soir_fenetre_recopiee():
    items = [_item("rapport-de-mode", "loisirs")]
    rdv = {"id": "rapport-de-mode", "rythme": "semaine", "ouvre": ["rapport-de-mode"], "fenetre": {"du": 5, "au": 1}}
    donnees, _ = ce_soir(_section([rdv]), items, MISSIONS)
    assert donnees["rendez_vous"][0]["fenetre"] == {"du": 5, "au": 1}


@pytest.mark.parametrize("rdv, mot", [
    ({"id": "a", "rythme": "jour", "ouvre": ["inconnue"]}, "inconnue"),
    ({"id": "b", "rythme": "jour", "ouvre_cat": "inconnue", "titre": "T", "phrase": "P"}, "inconnue"),
    ({"id": "c", "rythme": "jour", "mission_aleatoire": "Duty Roulette: Nope", "niv": 1, "phrase": "P"}, "Duty Roulette: Nope"),
])
def test_ce_soir_reference_inconnue_avertit_et_n_ecrit_pas(rdv, mot):
    donnees, avert = ce_soir(_section([rdv]), [_item("connue", "allies")], MISSIONS)
    assert donnees["rendez_vous"] == []
    assert len(avert) == 1 and mot in avert[0] and rdv["id"] in avert[0]


@pytest.mark.parametrize("ident", ["Majuscule", "avec|barre", "a@b", "", "é", "fin\n"])
def test_ce_soir_identifiant_invalide(ident):
    donnees, avert = ce_soir(_section([{"id": ident, "rythme": "jour", "titre": "T", "phrase": "P"}]), [], MISSIONS)
    assert donnees["rendez_vous"] == [] and len(avert) == 1


def test_ce_soir_identifiant_en_double():
    rdv = {"id": "x", "rythme": "jour", "titre": "T", "phrase": "P"}
    donnees, avert = ce_soir(_section([rdv, dict(rdv)]), [], MISSIONS)
    assert [r["id"] for r in donnees["rendez_vous"]] == ["x"]
    assert len(avert) == 1 and "x" in avert[0]


def test_ce_soir_rythme_ou_phrase_manquants():
    donnees, avert = ce_soir(_section([{"id": "a", "rythme": "mois", "titre": "T", "phrase": "P"},
                                       {"id": "b", "rythme": "jour", "titre": "T"}]), [], MISSIONS)
    assert donnees["rendez_vous"] == [] and len(avert) == 2


def test_ce_soir_peuples_allies_toutes_les_entrees_et_le_plus_bas():
    items = [_item("serie-60", "allies", niv=41, chapitre=3), _item("serie-70", "allies", niv=20, chapitre=5, essai=False),
             _item("autre", "loisirs", niv=1)]
    rdv = {"id": "peuples-allies", "rythme": "jour", "titre": "Quêtes des peuples alliés", "ouvre_cat": "allies",
           "phrase": "P"}
    donnees, avert = ce_soir(_section([rdv]), items, MISSIONS)
    r = donnees["rendez_vous"][0]
    assert avert == []
    assert (r["ouvre"], r["niv"], r["ch"], r["essai"], r["titre"]) == (
        ["p:serie-60", "p:serie-70"], 20, 3, True, "Quêtes des peuples alliés")


def test_ce_soir_partage_des_tuiles():
    items = [
        _item("pilier", "combat", niv=61),
        _item("gold-saucer", "loisirs", niv=15),
        _item("mini-cactpot", "rendezvous", niv=15),
        _item("dans-les-deux", "rendezvous", niv=15),
        _item("serie-18", "raids", niv=50, priorite="essentiel"),
        _item("mission-2", "missions", niv=30, priorite="epopee"),
        _item("donjon-3", "missions", niv=20, priorite="utile"),
        _item("donjon-4", "missions", niv=10, priorite="utile"),
        _item("chocobo", "depart", niv=20, priorite="essentiel"),
        _item("teintures", "equipement", niv=15, priorite="utile"),
        _item("servants", "depart", niv=17, priorite="essentiel"),
        _item("estheticien", "equipement", niv=10, priorite="facultatif"),
        _item("collectionnables", "metiers", niv=50, priorite="utile"),
        _item("eureka", "exploration", niv=70, priorite="utile"),
    ]
    section = _section(paliers=[{"niv_min": 61, "niv_max": 70, "etapes": ["pilier", "dans-les-deux"], "rendez_vous": None}],
                       gold_saucer=["gold-saucer", "mini-cactpot", "dans-les-deux"])
    donnees, avert = ce_soir(section, items, MISSIONS)
    assert avert == []
    t = donnees["tuiles"]
    assert t["niveau"]["plafonds"] == [50, 60, 70, 80, 90, 100]
    assert t["niveau"]["paliers"] == [{"niv_min": 61, "niv_max": 70, "etapes": ["p:pilier", "p:dans-les-deux"],
                                       "rendez_vous": None}]
    assert t["gold_saucer"] == ["p:gold-saucer", "p:mini-cactpot"]
    assert t["donjons"] == ["p:mission-2", "p:serie-18", "p:donjon-4", "p:donjon-3"]
    assert t["confort"] == ["p:servants", "p:chocobo", "p:teintures", "p:collectionnables"]
    toutes = [i for p in t["niveau"]["paliers"] for i in p["etapes"]] + t["gold_saucer"] + t["donjons"] + t["confort"]
    assert len(toutes) == len(set(toutes))


def test_ce_soir_palier_qui_nomme_une_entree_ou_un_rendez_vous_inconnus():
    section = _section(paliers=[{"niv_min": 61, "niv_max": 70, "etapes": ["absente", "pilier"], "rendez_vous": "nulle-part"}],
                       gold_saucer=["absente-aussi"])
    donnees, avert = ce_soir(section, [_item("pilier", "combat")], MISSIONS)
    assert donnees["tuiles"]["niveau"]["paliers"] == [{"niv_min": 61, "niv_max": 70, "etapes": ["p:pilier"],
                                                       "rendez_vous": None}]
    assert donnees["tuiles"]["gold_saucer"] == []
    assert len(avert) == 3


def test_ce_soir_niveau_saisi_l_emporte_sur_ouvre_cat():
    items = [_item("serie-48", "allies", niv=1, chapitre=1), _item("serie-44", "allies", niv=41, chapitre=1)]
    rdv = {"id": "peuples-allies", "rythme": "jour", "titre": "T", "ouvre_cat": "allies", "niv": 41, "phrase": "P"}
    donnees, avert = ce_soir(_section([rdv]), items, MISSIONS)
    r = donnees["rendez_vous"][0]
    assert avert == [] and (r["niv"], r["ch"], r["ouvre"]) == (41, 1, ["p:serie-48", "p:serie-44"])


def test_ce_soir_plafonds_lus_dans_le_catalogue():
    donnees, avert = ce_soir(_section(plafonds=[50, 60, 70, 80, 90, 100, 110]), [], MISSIONS)
    assert avert == [] and donnees["tuiles"]["niveau"]["plafonds"] == [50, 60, 70, 80, 90, 100, 110]


@pytest.mark.parametrize("plafonds", [None, [], [60, 50], [50, 50], [50, "60"], "50"])
def test_ce_soir_plafonds_absents_ou_invalides(plafonds):
    section = _section()
    if plafonds is None:
        del section["plafonds"]
    else:
        section["plafonds"] = plafonds
    donnees, avert = ce_soir(section, [], MISSIONS)
    assert donnees["tuiles"]["niveau"]["plafonds"] == [] and len(avert) == 1 and "plafonds" in avert[0]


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


def _instances(tmp_path, texte, nom="essai"):
    (tmp_path / "sources").mkdir(exist_ok=True)
    (tmp_path / "sources" / "s.md").write_text("# A\n", encoding="utf-8")
    (tmp_path / "fiches").mkdir(exist_ok=True)
    (tmp_path / "fiches" / f"{nom}.yaml").write_text(texte, encoding="utf-8")
    return instances_du_dossier(tmp_path / "fiches", tmp_path, MISSION,
                                lambda ids: {}, lambda i: None, lambda c: None, lambda c: [])


def test_instances_fiche_invalide_arrete(tmp_path):
    with pytest.raises(SystemExit) as e:
        _instances(tmp_path, FICHE_ESSAI.format(brouillon="false").replace("type: defi", "type: nimporte"))
    assert "fiche d'instance" in str(e.value) and "essai.yaml" in str(e.value)


def test_instances_garde_les_brouillons_avec_leur_drapeau(tmp_path, monkeypatch):
    """instances.json contient toutes les fiches valides : le filtre des brouillons se fait à la construction."""
    monkeypatch.delenv("JOBS_BROUILLONS", raising=False)
    liste, avert = _instances(tmp_path, FICHE_ESSAI.format(brouillon="true"))
    assert [(i["slug"], i["brouillon"], i["extension"]) for i in liste] == [("essai", True, "A Realm Reborn")]
    assert avert == []
    monkeypatch.setenv("JOBS_BROUILLONS", "1")
    assert _instances(tmp_path, FICHE_ESSAI.format(brouillon="true"))[0] == liste
    assert _instances(tmp_path, FICHE_ESSAI.format(brouillon="false"))[0][0]["brouillon"] is False


def test_instances_yaml_invalide_arrete_en_nommant_la_fiche(tmp_path):
    with pytest.raises(SystemExit) as e:
        _instances(tmp_path, "slug: [essai\n")
    assert "essai.yaml" in str(e.value)


def test_instances_demande_les_quetes_de_toutes_les_fiches_en_une_fois(tmp_path):
    appels = []
    deblocage = "    deblocage: [{{quete: {}}}, {{quete: {}}}]\n    boss:"
    for nom, ids in (("un", (12, 7)), ("deux", (7, 30))):
        (tmp_path / "fiches").mkdir(exist_ok=True)
        texte = FICHE_ESSAI.format(brouillon="false").replace("slug: essai", f"slug: {nom}")
        (tmp_path / "fiches" / f"{nom}.yaml").write_text(texte.replace("    boss:", deblocage.format(*ids), 1),
                                                          encoding="utf-8")
    (tmp_path / "sources").mkdir()
    (tmp_path / "sources" / "s.md").write_text("# A\n", encoding="utf-8")
    quete = {"id": 7, "fr": "Q", "carte": None}
    liste, _ = instances_du_dossier(tmp_path / "fiches", tmp_path, MISSION,
                                    lambda ids: appels.append(ids) or {7: quete}, lambda i: None, lambda c: None,
                                    lambda c: [])
    assert appels == [[7, 12, 30]]
    assert [e for i in liste for e in i["difficultes"][0]["deblocage"]] == [{"quete": quete}] * 2


def _inst(brouillon, carte, *deblocage):
    etapes = [{"quete": {"carte": c, "lieu": lieu}} for c, lieu in deblocage] + [{"texte": "T", "fiab": "R"}]
    return {"brouillon": brouillon,
            "difficultes": [{"carte": carte, "nom": {"fr": "Donjon " + carte}, "deblocage": etapes}]}


def test_cartes_des_instances_et_de_leurs_quetes_de_deblocage():
    cartes = {"s1t1/01": {"fichier": "s1t1-01.webp", "lieu": "Limsa"}}
    instances = [_inst(False, "s1d1/00", ("s1t1/01", "Limsa"), ("l1f1/01", "Mor Dhona"), (None, None)),
                 _inst(True, "w1fa/00", ("w1e6/00", "Refuge"), ("l1f1/01", "Mor Dhona")),
                 _inst(True, "d2a1/00", ("s1t1/01", "Limsa"))]
    cartes_des_instances(cartes, instances)
    assert cartes == {
        "s1t1/01": {"fichier": "s1t1-01.webp", "lieu": "Limsa"},
        "s1d1/00": {"fichier": "s1d1-00.webp", "lieu": "Donjon s1d1/00"},
        "l1f1/01": {"fichier": "l1f1-01.webp", "lieu": "Mor Dhona"},
        # citées par des brouillons seulement : marquées, cartes.py ne les copie qu'avec JOBS_BROUILLONS=1
        "w1fa/00": {"fichier": "w1fa-00.webp", "lieu": "Donjon w1fa/00", "brouillon": True},
        "w1e6/00": {"fichier": "w1e6-00.webp", "lieu": "Refuge", "brouillon": True},
        "d2a1/00": {"fichier": "d2a1-00.webp", "lieu": "Donjon d2a1/00", "brouillon": True},
    }


def test_cartes_des_instances_une_carte_publiee_perd_la_marque_de_brouillon():
    cartes = {}
    cartes_des_instances(cartes, [_inst(True, "w1fa/00"), _inst(False, "w1fa/00")])
    assert cartes == {"w1fa/00": {"fichier": "w1fa-00.webp", "lieu": "Donjon w1fa/00"}}


def test_cartes_des_instances_carte_d_etage_d_une_salle():
    inst = _inst(False, "w1d1/03")
    inst["difficultes"][0]["boss"] = [{"salle": {"carte": "w1d1/02"}}, {"salle": None}, {"salle": {"carte": "w1d1/03"}}]
    cartes = {}
    cartes_des_instances(cartes, [inst])
    assert cartes == {"w1d1/03": {"fichier": "w1d1-03.webp", "lieu": "Donjon w1d1/03"},
                      "w1d1/02": {"fichier": "w1d1-02.webp", "lieu": "Donjon w1d1/03"}}
