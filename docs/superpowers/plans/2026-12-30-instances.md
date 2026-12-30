# Guide des donjons, raids et défis — plan de construction

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Donner au site un sommaire des instances et une page par instance (vues Lire et Rappel, par rôle et par difficulté, déblocage, cartes du jeu, schémas par phase), avec trois fiches : Sastasha, le Cratère des tisons, Alexander - Le Poing du Père.

**Architecture:** Une fiche YAML par instance vit dans `tools/instances/<slug>.yaml`, comme les fiches de job de `tools/jobs/` ; une courte note carrefour par instance vit dans la base. `tools/instances.py` valide la fiche et la joint aux données du jeu, appelé par `site_data.py` (qui s'arrête sur une fiche invalide, comme pour les fiches de job) pour écrire `site/src/data/instances.json`. `tools/cartes.py` recadre les salles de boss dans les cartes d'origine. Le site rend tout le contenu en HTML statique ; un petit script bascule rôle, difficulté et vue par attributs `data-`, sans appel réseau. Les schémas sont du SVG produit par une fonction pure, sur fond de carte.

**Tech Stack:** Python 3.10+ (uv, pyyaml, pillow, pytest), Astro 7, TypeScript, `node --test`, XIVAPI v2.

**Spec:** `docs/superpowers/specs/2026-12-30-instances-design.md`. Maquette : `.superpowers/brainstorm/instances/maquette-finale.html` (forme seulement ; son contenu est un exemple non vérifié, ne rien en recopier).

## Global Constraints

- Le travail se fait dans le worktree `.claude/worktrees/instances` (branche `worktree-instances`, créée depuis `origin/main`). Ne pas en sortir, ne pas toucher au dossier principal. Ne pas lier `node_modules` entre worktrees. `site/src/data/` et `site/public/cartes/` sont ignorés par git : lancer `task build` pour les produire.
- Ne jamais éditer `site/src/data/*.json` à la main. Ne jamais lancer `task deploy` ni `task regles:deploy`.
- Aucune mécanique, aucun nom d'action, de PNJ, de lieu, aucune coordonnée écrits de mémoire : chaque phase a une source lue (ancre dans `sources/`) et une étiquette `O`, `R`, `V`, `M` ou `?`.
- Noms français officiels lus dans XIVAPI v2 (`language=fr`), suivis de l'anglais. Français partout, accents compris ; pas de jargon de raid sans explication ; pas de texte d'histoire.
- Aucune icône, capture ou logo de Square Enix ; seules les cartes du jeu sont reprises. Aucun appel réseau à l'exécution ajouté par ces pages, hors lecture des coches déjà en place.
- Toute fiche du lot porte `brouillon: true` : le propriétaire relit puis retire ce champ lui-même, hors de ce plan. Une instance en brouillon n'est construite qu'avec `JOBS_BROUILLONS=1` (variable et marqueur `ff14g-brouillon` déjà en place pour les jobs : les réutiliser tels quels, ne modifier ni `tools/garde_publication.sh`, ni `.github/workflows/`, ni la tâche `deploy`).
- Suivre les usages de `main` : lire `tools/jobs/README.md`, `tools/maitrise.py` et `site/src/pages/jobs/[job]/aide-memoire.astro` avant d'inventer une forme.
- Toute coordonnée affichée ouvre la carte de sa zone (`champs_lieu`, `BoutonCarte.astro`).
- Consigne courte : 40 caractères au plus. Vue Rappel : 8 vignettes au plus par écran (par boss ou par partie).
- Difficultés admises : `normal`, `brutal`, `extreme`, `irreel`, `sadique`. Sont « difficiles » : `extreme`, `irreel`, `sadique`.
- Rôles : `tank`, `soin`, `dps`. Sans choix enregistré : `tank`.
- Après toute modification de la base (`.kb/`) : `uv run tools/kb_index.py && uv run tools/kb_check.py` finit sur `0 erreur(s)`.
- Messages de commit en français, à l'indicatif présent, comme l'historique (« Ajoute… », « Indique… »).

## Review Focus

1. **Fiche dont une phase citée n'existe pas, ou dont un rôle manque** : `site_data.py` doit s'arrêter en nommant la fiche et l'identifiant en cause, pas produire une page à trous. (Tâches 1 et 3)
2. **Cache du jeu ancien, sans `missions.json`** : `site_data.py` doit s'arrêter sur « cache ancien : python3 tools/cache_jeu.py --force », comme il le fait déjà pour les cartes. (Tâche 3)
3. **Adresse avec une difficulté inconnue ou une vue inconnue** (`?d=fatal&vue=x`) : la page retombe sur la première difficulté et la vue Lire, sans erreur. (Tâche 6)
4. **Profil non réglé** (visiteur qui n'a rien saisi) : aucune pastille ne dit « à débloquer » ; elles sont ouvertes par preuve ou neutres. (Tâche 6)
5. **Carte d'origine absente ou recadrage qui sort de l'image** : `cartes.py --strict` échoue et nomme la salle ; sans `--strict`, la page s'affiche sans fond plutôt qu'avec une image cassée. (Tâches 4 et 5)

---

## Structure des fichiers

| Fichier | Rôle |
|---|---|
| `tools/instances.py` (nouveau) | lire, valider, assembler les fiches |
| `tools/tests/test_instances.py` (nouveau) | tests de ce module |
| `tools/cache_jeu.py` | + table `missions.json` |
| `tools/site_data.py` | valide les fiches, écrit `instances.json`, ajoute les cartes d'instance à `cartes.json` |
| `tools/instances/README.md` (nouveau) | format d'une fiche |
| `tools/cartes.py`, `tools/tests/test_cartes.py` | recadrages des salles |
| `Taskfile.yml` | sources et statut du cache |
| `site/src/lib/schema.ts` (nouveau) | SVG d'un schéma, fonction pure |
| `site/src/lib/instances.ts` (nouveau) | état de la page et des pastilles, fonctions pures |
| `site/tests/schema.test.ts`, `site/tests/instances.test.ts` (nouveaux) | tests |
| `site/src/components/Schema.astro`, `CarteDonjon.astro`, `Deblocage.astro` (nouveaux) | briques de la page |
| `site/src/pages/instances/index.astro`, `[slug].astro` (nouveaux) | sommaire et page d'instance |
| `site/src/scripts/instance.ts` (nouveau) | bascule rôle, difficulté, vue |
| `site/src/layouts/Base.astro`, `site/src/styles/global.css`, `site/src/lib/site.ts` | navigation, styles, export des données |
| `tools/instances/<slug>.yaml` (nouveaux, ×3) | fiches |
| `.kb/game/instances/<slug>/carrefour.md` (nouveaux, ×3) | notes d'entrée dans la base |
| `.kb/game/index/instance-fiches.yaml`, `.kb/registre-carrefours.yaml` | index et registre |
| `sources/game/instances-lot-1.md` (nouveau) | sources lues |

## Format d'une fiche

Référence pour toutes les tâches. Les positions sont des pourcentages (0 à 100) : de l'image de la carte pour `trajet` et `salle`, du recadrage de la salle pour `schema`.

```yaml
brouillon: true                   # tant que le propriétaire n'a pas relu
slug: cratere-des-tisons          # = nom du fichier sans extension
type: defi                        # donjon | defi | raid
patch: "7.58"
maj: 2026-12-30
difficultes:                      # ordre = ordre d'affichage ; la première est la référence
  normal:
    mission: 56                   # row_id de ContentFinderCondition
    renforts: true                # facultatif
    autre_instance: false         # facultatif ; true = rien de commun avec la première difficulté
    deblocage:                    # étapes dans l'ordre, chacune « quete » ou « texte »
      - {texte: "…", fiab: R, source: "sources/game/instances-lot-1.md#tisons"}
      - {quete: 66584}            # row_id de Quest : nom, PNJ, lieu, coordonnées viennent du jeu
    trajet:                       # facultatif (donjons)
      points: [[90.0, 15.5], [77.9, 19.3]]
      consignes: {tank: "…", soin: "…", dps: "…", tous: "…"}   # chaque clé facultative
      fiab: R
      source: "sources/game/instances-lot-1.md#sastasha"
    boss:
      - id: ifrit
        nom: {fr: "Ifrit", en: "Ifrit"}
        salle: {x: 50.0, y: 50.0, cote: 9.3}   # centre et côté du recadrage carré ; cote ≥ 8
        point: 11                 # facultatif (donjons) : indice dans trajet.points
        phases: [souffle, eruption, clou]       # ou : parties: [{titre: "…", phases: […]}]
phases:
  souffle:
    titre: "Le souffle"
    quand: "Dès le début"
    fiab: R
    source: "sources/game/instances-lot-1.md#tisons"
    schema:
      boss: {x: 50, y: 40}
      dangers:                    # forme : cercle | cone | bande | anneau
        - {forme: cone, x: 50, y: 40, angle: 0, ouverture: 70, rayon: 35}   # angle 0 = nord, sens horaire
        - {forme: cercle, x: 60, y: 60, r: 8}
        - {forme: bande, x1: 50, y1: 5, x2: 50, y2: 95, largeur: 18}
        - {forme: anneau, x: 50, y: 50, r_int: 15, r_ext: 40}
      surs: [{x: 20, y: 50, r: 10}]
      objets: [{x: 50, y: 80, etiquette: "clou"}]
      fleches: [[45, 55, 50, 75]]
      roles: {tank: [[50, 28]], soin: [[70, 58]], dps: [[45, 55], [55, 55]]}
    consignes:                    # les trois rôles, ou « tous » seul
      tank: {long: "…", court: "…"}
      soin: {long: "…", court: "…"}
      dps:  {long: "…", court: "…"}
```

---

### Task 1: Lire et valider une fiche

**Files:**
- Create: `tools/instances.py`, `tools/tests/test_instances.py`, `tools/instances/README.md`

**Interfaces:**
- Produces :
  - `DIFFICULTES = ("normal", "brutal", "extreme", "irreel", "sadique")`, `DIFFICILES = {"extreme", "irreel", "sadique"}`, `ROLES = ("tank", "soin", "dps")`, `COURT_MAX = 40`, `VIGNETTES_MAX = 8`, `COTE_MIN = 8`
  - `chemins_fiches(dossier: Path) -> list[Path]` : les `<dossier>/*.yaml`, triés (`dossier` = `tools/instances`)
  - `lire(chemin: Path) -> dict` : YAML chargé (lève `ValueError` avec le chemin si le YAML est invalide)
  - `valider(fiche: dict, nom: str, ancre_existe: Callable[[str], bool]) -> list[str]` : messages d'erreur, liste vide si tout va bien ; `nom` est le nom du fichier sans extension ; `brouillon`, s'il est présent, doit être un booléen
  - `ancres_des_sources(racine: Path) -> Callable[[str], bool]` : dit si `sources/….md#ancre` existe, avec la même règle d'ancre que `anchors_of` de `tools/kb_check.py` (l'importer plutôt que la recopier)
  - `phases_de(boss: dict) -> list[list[str]]` : une liste d'identifiants par partie (un seul élément si le boss a `phases`)

- [ ] **Step 1: Écrire les tests qui échouent**

Dans `tools/tests/test_instances.py`, une fonction `fiche_valide()` qui rend le dictionnaire de l'exemple « Format d'une fiche » (une difficulté `normal`, un boss, trois phases complètes), puis :

```python
OK = lambda s: True

def test_fiche_valide():
    assert valider(fiche_valide(), "cratere-des-tisons", OK) == []

def test_slug_different_du_fichier():
    assert any("slug" in e for e in valider(fiche_valide(), "autre", OK))

def test_phase_citee_inexistante():
    f = fiche_valide(); f["difficultes"]["normal"]["boss"][0]["phases"].append("fantome")
    assert any("fantome" in e for e in valider(f, "cratere-des-tisons", OK))

def test_role_manquant():
    f = fiche_valide(); del f["phases"]["souffle"]["consignes"]["soin"]
    assert any("souffle" in e and "soin" in e for e in valider(f, "cratere-des-tisons", OK))

def test_tous_remplace_les_trois_roles():
    f = fiche_valide(); f["phases"]["souffle"]["consignes"] = {"tous": {"long": "Sortez du cercle.", "court": "Sortir"}}
    assert valider(f, "cratere-des-tisons", OK) == []

def test_court_trop_long():
    f = fiche_valide(); f["phases"]["souffle"]["consignes"]["tank"]["court"] = "x" * 41
    assert any("40" in e for e in valider(f, "cratere-des-tisons", OK))

def test_neuf_phases_sans_parties():
    f = fiche_valide()
    for i in range(9):
        f["phases"][f"p{i}"] = dict(f["phases"]["souffle"])
    f["difficultes"]["normal"]["boss"][0]["phases"] = [f"p{i}" for i in range(9)]
    assert any("parties" in e for e in valider(f, "cratere-des-tisons", OK))

def test_source_introuvable():
    assert any("source" in e for e in valider(fiche_valide(), "cratere-des-tisons", lambda s: False))

@pytest.mark.parametrize("cle,valeur", [("fiab", "X"), ("type", "fatal")])
def test_valeurs_refusees(cle, valeur): ...   # fiab d'une phase ; type de la fiche

def test_difficulte_inconnue(): ...           # clé « fatal » dans difficultes → erreur
def test_position_hors_cadre(): ...           # roles.tank [[120, 50]] → erreur qui nomme la phase
def test_salle_trop_petite(): ...             # cote: 5 → erreur citant 8
def test_etape_deblocage_ni_quete_ni_texte(): ...
def test_etape_texte_sans_source(): ...
def test_point_de_boss_hors_trajet(): ...     # point: 99 avec 2 points
def test_phase_definie_jamais_citee(): ...    # erreur : phase orpheline
def test_phases_de_parties(): ...             # parties → [[a, b], [c]] ; phases → [[a, b, c]]
```

- [ ] **Step 2: Vérifier l'échec** — `uv run --no-project --with pytest --with pillow --with pyyaml --with markdown pytest tools/tests/test_instances.py -q` ; attendu : erreur d'import.

- [ ] **Step 3: Écrire `tools/instances.py`** avec les constantes et les quatre fonctions de « Produces ». Chaque message d'erreur commence par l'endroit (`phase souffle : …`, `normal / boss ifrit : …`). `valider` ne lit ni le réseau ni `data/`.

- [ ] **Step 4: Vérifier le succès** — même commande ; attendu : tout passe.

- [ ] **Step 5: Écrire `tools/instances/README.md`** : le format d'une fiche (reprendre le bloc « Format d'une fiche » du plan, commenté), les règles que `valider` applique, et le sens de `brouillon`. Modèle de ton : `tools/jobs/README.md`.

- [ ] **Step 6: Commit** — `git add tools/instances.py tools/instances/README.md tools/tests/test_instances.py && git commit -m "Valide les fiches d'instance"`

### Task 2: Missions du jeu dans le cache

**Files:**
- Modify: `tools/cache_jeu.py`, `Taskfile.yml` (tâches `cache` et `data`)
- Test: `tools/tests/test_cache_jeu.py` (nouveau)

**Interfaces:**
- Produces : `entree_mission(row_id: int, champs: dict) -> dict | None` dans `cache_jeu.py`, et `data/cache/missions.json` : liste de
  `{"id", "fr", "en", "niv", "niv_sync", "il", "type", "joueurs", "carte", "ext", "contenu"}` où `type` est `ContentType.Name@fr` (« Donjons », « Défis », « Raids »), `joueurs` la somme des quatre champs `…PerParty` de `ContentMemberType`, `carte` = `TerritoryType.Map.Id`, `ext` = `TerritoryType.ExVersion.row_id`, `contenu` = `Content.row_id` (clé de jointure avec `ouvre_mission.id` et `missions[].id` des quêtes). `None` sans nom français.

- [ ] **Step 1: Test qui échoue** — avec les champs lus dans XIVAPI le 2026-12-30 pour la ligne 59 :

```python
def test_entree_mission():
    champs = {"Name@fr": "le Cratère des tisons (brutal)", "Name@en": "the Bowl of Embers (Hard)",
              "ClassJobLevelRequired": 50, "ClassJobLevelSync": 50, "ItemLevelRequired": 49,
              "ContentType": {"fields": {"Name@fr": "Défis"}},
              "ContentMemberType": {"fields": {"TanksPerParty": 2, "HealersPerParty": 2, "MeleesPerParty": 2, "RangedPerParty": 2}},
              "TerritoryType": {"fields": {"Map": {"fields": {"Id": "w1fa/00"}}, "ExVersion": {"row_id": 0}}},
              "Content": {"row_id": 20004}}
    assert entree_mission(59, champs) == {"id": 59, "fr": "le Cratère des tisons (brutal)", "en": "the Bowl of Embers (Hard)",
        "niv": 50, "niv_sync": 50, "il": 49, "type": "Défis", "joueurs": 8, "carte": "w1fa/00", "ext": 0, "contenu": 20004}

def test_entree_mission_sans_nom():
    assert entree_mission(1, {"Name@fr": ""}) is None
```

- [ ] **Step 2: Vérifier l'échec**, puis **Step 3: implémenter** `entree_mission` et une fonction `telecharger_missions()` qui appelle `feuille("ContentFinderCondition", "Name@fr,Name@en,ClassJobLevelRequired,ClassJobLevelSync,ItemLevelRequired,ContentType.Name@fr,ContentMemberType.TanksPerParty,ContentMemberType.HealersPerParty,ContentMemberType.MeleesPerParty,ContentMemberType.RangedPerParty,TerritoryType.Map.Id,TerritoryType.ExVersion.row_id,Content.row_id")` et écrit `ecrire("missions.json", …)` ; dans `main`, l'appeler `if force or not (CACHE / "missions.json").exists()`, à la suite des trois appels existants. Mettre à jour la docstring du module.
- [ ] **Step 4: `Taskfile.yml`** — `cache.status` : ajouter `test -f data/cache/missions.json` ; `data.sources` : ajouter `tools/instances.py`, `tools/instances/*.yaml`, `data/cache/missions.json`.
- [ ] **Step 5: Vérifier** — `task test` passe ; `task cache` retélécharge ; `python3 -c "import json;d={m['id']:m for m in json.load(open('data/cache/missions.json'))};print(d[4]['carte'],d[63]['il'],d[116]['contenu'])"` affiche `s1d1/00 70 30025`.
- [ ] **Step 6: Commit** — `git commit -m "Met en cache les missions du jeu"`

### Task 3: Assembler `instances.json`

**Files:**
- Modify: `tools/instances.py`, `tools/tests/test_instances.py`, `tools/site_data.py`, `tools/tests/test_site_data.py`

**Interfaces:**
- Consumes : `lire`, `phases_de`, `DIFFICILES` (tâche 1) ; `missions.json` (tâche 2) ; dans `site_data.py` : `fiche(q)`, `champs_lieu`, `lire_lieux`, `chapitre`, `quetes`, `items`, `nom_fichier`, `slug`, `EXTENSIONS`.
- Produces :
  - `nom_recadrage(carte: str, salle: dict) -> str` dans `tools/cartes.py` : `"s1d1-00_x7.9_y81.6_c13.2.webp"` (une décimale, à partir de `nom_fichier`)
  - `assembler(fiche: dict, missions: dict[int, dict], quete: Callable[[int], dict | None], coche: Callable[[int], str | None], epopee: Callable[[int], int | None]) -> tuple[dict, list[str]]` : l'instance pour le site et des avertissements. `quete(id)` rend la quête prête à afficher (champs de `fiche(q)` + `champs_lieu`) ; `coche(id_quete)` rend `"p:<id d'item>"` si un item du parcours contient cette quête ; `epopee(contenu)` rend le chapitre de la quête d'épopée qui exige cette mission.
  - `site/src/data/instances.json` : liste triée par (`ext`, `niv`, `nom.fr`) de

```json
{"slug": "…", "type": "defi", "nom": {"fr": "…", "en": "…"}, "ext": 0, "extension": "A Realm Reborn", "niv": 20,
 "patch": "7.58", "maj": "2026-12-30",
 "difficultes": [{
   "cle": "normal", "difficile": false, "autre_instance": false, "renforts": true,
   "nom": {"fr": "…", "en": "…"}, "niv": 20, "niv_sync": 22, "il": 0, "joueurs": 4, "carte": "w1fa/00",
   "ouverture": {"niv": 20, "chapitre": 2, "epopee": 2, "coche": null, "quetes": 0},
   "deblocage": [{"texte": "…", "fiab": "R"}, {"quete": {…}}],
   "trajet": null,
   "boss": [{"id": "ifrit", "nom": {"fr": "…", "en": "…"}, "point": null,
             "salle": {"carte": "w1fa/00", "x": 50.0, "y": 50.0, "cote": 9.3, "fichier": "salles/w1fa-00_x50.0_y50.0_c9.3.webp"},
             "parties": [{"titre": null, "phases": [{"id": "souffle", "titre": "…", "quand": "…", "fiab": "R", "propre": false,
                          "schema": {…}, "consignes": {…}}]}]}]}]}
```

Règles : `nom`, `niv`, `ext` de l'instance viennent de la première difficulté. `ouverture.niv` = niveau de la mission ; `ouverture.chapitre` = le plus grand chapitre parmi les quêtes de déblocage et `epopee` ; `ouverture.coche` = coche de la dernière étape `quete` qui en a une ; `ouverture.quetes` = nombre d'étapes `quete`. `propre` vaut vrai pour une phase absente de toutes les phases de la première difficulté, sauf si la difficulté est la première ou porte `autre_instance`. Avertissements : mission inconnue du jeu ; quête inconnue ; quête du jeu qui ouvre cette mission (`ouvre_mission.id == contenu`) absente du déblocage de la fiche.

- [ ] **Step 1: Tests qui échouent** dans `test_instances.py`, avec `fiche_valide()` étendue à trois difficultés (`normal` 56, `brutal` 59 avec `{quete: 66584}`, `extreme` 63 avec une phase `clous4` en plus) et des faux `missions`, `quete`, `coche`, `epopee` :

```python
def test_assembler_noms_et_ordre():      # nom.fr de l'instance = nom de la mission 56 ; cles == ["normal", "brutal", "extreme"]
def test_assembler_difficile():          # [False, False, True]
def test_assembler_phase_propre():       # « clous4 » propre en extrême ; « souffle » non ; rien de propre en normal
def test_assembler_autre_instance():     # autre_instance: true → aucune phase propre
def test_assembler_ouverture():          # brutal : coche == "p:mission-20004", quetes == 1, niv == 50
def test_assembler_epopee():             # epopee(20001) == 2 → normal.ouverture.epopee == 2
def test_assembler_avert_quete_oubliee():# quête 66584 ouvre 20004 mais absente du déblocage → avertissement qui la nomme
def test_assembler_mission_inconnue():   # mission 9999 → avertissement, difficulté omise
def test_nom_recadrage():                # nom_recadrage("s1d1/00", {"x": 7.94, "y": 81.6, "cote": 13.2}) == "s1d1-00_x7.9_y81.6_c13.2.webp"
```

- [ ] **Step 2: Vérifier l'échec. Step 3: implémenter** `nom_recadrage` et `assembler`.
- [ ] **Step 4: Brancher `site_data.py`** : charger `missions.json` au début de `main` (absent → `sys.exit("cache ancien : python3 tools/cache_jeu.py --force")`) ; après la section des guides, pour chaque fiche de `tools/instances/` : `valider` (une erreur → `sys.exit(f"fiche d'instance {nom}.yaml : {erreur}")`, comme les fiches de job), écarter une fiche `brouillon: true` sauf si `JOBS_BROUILLONS=1` (même test que pour les jobs), puis `assembler` ; chaque instance écrite porte `"brouillon": true|false` ; ajouter chaque `carte` de difficulté à `cartes` (`lieu` = nom français de la mission) ; `ecrire("instances.json", …)` ; `meta.compte.instances` ; ajouter les avertissements à `avert` préfixés par `instances <slug> :`. Tests dans `test_site_data.py` : une fiche invalide arrête `main()` avec un message qui contient « fiche d'instance » et le nom du fichier ; sans `missions.json`, `main()` lève `SystemExit` dont le message contient « cache ancien » (monkeypatch de `CACHE` vers un dossier temporaire garni des autres fichiers vides utiles).
- [ ] **Step 5: Vérifier** — `task test` passe ; `uv run tools/site_data.py` écrit `site/src/data/instances.json` contenant `[]`.
- [ ] **Step 6: Commit** — `git commit -m "Assemble les instances pour le site"`

### Task 4: Recadrer les salles de boss

**Files:**
- Modify: `tools/cartes.py`, `tools/tests/test_cartes.py`

**Interfaces:**
- Consumes : `nom_recadrage` (tâche 3), `preparer`, `_ecrire`, `CACHE`, `SORTIE`.
- Produces :
  - `TAILLE_SALLE = 640`
  - `boite(salle: dict, taille: int) -> tuple[int, int, int, int]` : boîte de recadrage en pixels dans l'original ; lève `ValueError` si elle sort de l'image ou si `cote < 8`
  - `preparer_salles(salles: list[dict], cache: Path, sortie: Path) -> list[str]` : pour chaque `{"carte", "x", "y", "cote", "fichier"}`, recadre **l'original** du cache (jamais la version réduite), redimensionne à 640 × 640 en LANCZOS, écrit `sortie / fichier` en WebP qualité 80 ; rend les `fichier` qui ont échoué. Ne télécharge rien : `preparer` a déjà mis l'original en cache.
  - `main` : après `preparer`, lit `site/src/data/instances.json` s'il existe, appelle `preparer_salles`, affiche `AVERT salle manquante : <fichier>` ; avec `--strict`, code de sortie 1 s'il en manque.

- [ ] **Step 1: Tests qui échouent** (réutiliser `_jpeg` du fichier de tests) :

```python
def test_boite():
    assert boite({"x": 50.0, "y": 50.0, "cote": 10.0}, 2048) == (922, 922, 1126, 1126)

@pytest.mark.parametrize("salle", [{"x": 2.0, "y": 50.0, "cote": 10.0}, {"x": 50.0, "y": 50.0, "cote": 5.0}])
def test_boite_refuse(salle):
    with pytest.raises(ValueError):
        boite(salle, 2048)

def test_preparer_salles(tmp_path):      # original 2048 présent → fichier 640 × 640 écrit, liste vide
def test_preparer_salles_sans_original(tmp_path):   # → ["salles/…webp"], rien d'écrit
def test_preparer_salles_hors_image(tmp_path):      # salle x=2 → fichier dans la liste, pas d'exception
def test_preparer_salles_deja_la(tmp_path):         # fichier présent → pas réécrit (mtime inchangé)
```

- [ ] **Step 2: Vérifier l'échec. Step 3: implémenter. Step 4: `task test` passe.**
- [ ] **Step 5: Commit** — `git commit -m "Recadre les salles de boss dans les cartes d'origine"`

### Task 5: Dessiner un schéma

**Files:**
- Create: `site/src/lib/schema.ts`, `site/tests/schema.test.ts`, `site/src/components/Schema.astro`
- Modify: `site/src/styles/global.css`

**Interfaces:**
- Produces dans `schema.ts` :
  - types `Role = 'tank' | 'soin' | 'dps'`, `Danger`, `Schema` (calqués sur « Format d'une fiche »)
  - `cheminCone(d: { x: number; y: number; angle: number; ouverture: number; rayon: number }): string`
  - `svgSchema(s: Schema, o: { fond: string | null; alt: string }): string` : un `<svg class="schema" viewBox="0 0 100 100" role="img" aria-label="…">` ; ordre des couches : fond (`<image>` si `fond`, sinon `<rect class="schema-sans-fond">`), dangers (`class="schema-danger"`), zones sûres (`schema-sur`), objets (`schema-objet` + étiquette), flèches (`schema-fleche`), boss (`schema-boss`, lettre B), jetons (`<g class="jeton" data-role="tank">` avec la lettre T, S ou D). Tout texte est échappé.
- `Schema.astro` : props `{ schema: Schema; fond: string | null; alt: string }`, rend `svgSchema` avec `set:html`. `fond` est l'adresse du recadrage, ou `null` si le fichier manque à la construction : ajouter à `site/src/lib/site.ts` `urlSalle(fichier: string): string | null`, qui rend `u('cartes/' + fichier)` si `public/cartes/<fichier>` existe, sinon `null`.

- [ ] **Step 1: Tests qui échouent** (`node --test`, style de `site/tests/stockage.test.ts`) :

```ts
test('cône vers le nord : pointe au boss, arc au-dessus', () => {
  assert.equal(cheminCone({ x: 50, y: 40, angle: 0, ouverture: 90, rayon: 20 }), 'M50 40 L35.86 25.86 A20 20 0 0 1 64.14 25.86 Z');
});
test('un jeton par position, avec son rôle et sa lettre', () => { /* 2 dps → 2 × data-role="dps", lettre D */ });
test('fond présent : une image ; fond absent : un rectangle', () => {});
test('les quatre formes de danger sont rendues', () => { /* circle, path du cône, bande, anneau en fill-rule evenodd */ });
test("le texte alternatif et les étiquettes sont échappés", () => { /* alt: 'a"<b' → &quot;&lt; */ });
test('un schéma sans dangers ni objets reste valide', () => {});
```

- [ ] **Step 2: Vérifier l'échec** — `node --test "site/tests/schema.test.ts"`. **Step 3: implémenter. Step 4: vérifier le succès.**
- [ ] **Step 5: Styles** dans `global.css`, section « Schémas » : couleurs lisibles sur le fond clair des cartes (danger rouge orangé à contour sombre, zone sûre verte en pointillés, boss sombre à lettre blanche, jetons aux couleurs des rôles avec contour sombre). Variables `--role-tank`, `--role-soin`, `--role-dps`. Le jeton du rôle choisi est mis en avant et les autres estompés par `[data-role-choisi="tank"] .jeton[data-role="tank"]` (attribut posé sur `<html>` par la tâche 6). Reprendre les proportions de la maquette finale.
- [ ] **Step 6: Commit** — `git commit -m "Dessine les schémas de phase sur fond de carte"`

### Task 6: État de la page et des pastilles

**Files:**
- Create: `site/src/lib/instances.ts`, `site/tests/instances.test.ts`, `site/src/scripts/instance.ts`
- Modify: `site/src/lib/site.ts` (importer et exporter `instances`, type `Instance`)

**Interfaces:**
- Produces dans `instances.ts` (aucun accès au DOM ni au stockage) :
  - `CLE_ROLE = 'ff14g:role'`
  - `type Vue = 'lire' | 'rappel'`, `type EtatPage = { d: string; vue: Vue; role: Role }`
  - `lireEtat(recherche: string, difficultes: string[], roleStocke: string | null): EtatPage`
  - `ecrireRecherche(e: EtatPage, difficultes: string[]): string` : `''` pour l'état par défaut, sinon `'?d=extreme&vue=rappel'` (le rôle n'est jamais dans l'adresse)
  - `type Ouverture = { niv: number; chapitre: number; epopee: number | null; coche: string | null; quetes: number }`
  - `etatPastille(o: Ouverture, p: { niveau: number; chapitre: number; regle: boolean }, faits: Set<string>): 'ouverte' | 'a-debloquer' | 'neutre'`
  - `condition(d: { niv: number; il: number; ouverture: Ouverture }): string` : `'niv. 50 · IL 70 · 1 quête'` (parties nulles omises)
- `scripts/instance.ts` : au chargement, lit l'adresse et `localStorage[CLE_ROLE]`, pose `data-role-choisi` sur `<html>` et `data-d`, `data-vue` sur `[data-instance]` ; les boutons `[data-regle="role|d|vue"]` changent l'état, mettent `aria-pressed`, réécrivent l'adresse par `history.replaceState` ; le rôle est écrit dans `localStorage` (échec silencieux). Sur le sommaire, calcule l'état de chaque `[data-pastille]` à partir de `lireProfil()` et `lireFaits()` de `profil.ts`, et le recalcule sur `EVT_PROFIL` et `EVT_FAIT`.

Règle de `etatPastille`, dans cet ordre :
1. `o.coche` cochée → `ouverte` ;
2. profil réglé et (`p.niveau < o.niv` ou `p.chapitre < o.chapitre`) → `a-debloquer` ;
3. `o.epopee != null` et `p.regle` et `p.chapitre > o.epopee` → `ouverte` ;
4. `o.coche` non cochée et profil réglé → `a-debloquer` ;
5. sinon → `neutre`.

- [ ] **Step 1: Tests qui échouent** :

```ts
const D = ['normal', 'brutal', 'extreme'];
test('adresse vide : première difficulté, vue Lire, tank', () =>
  assert.deepEqual(lireEtat('', D, null), { d: 'normal', vue: 'lire', role: 'tank' }));
test('adresse complète', () =>
  assert.deepEqual(lireEtat('?d=extreme&vue=rappel', D, 'soin'), { d: 'extreme', vue: 'rappel', role: 'soin' }));
test('valeurs inconnues ignorées', () =>
  assert.deepEqual(lireEtat('?d=fatal&vue=x', D, 'mage'), { d: 'normal', vue: 'lire', role: 'tank' }));
test('aller-retour', () => assert.equal(ecrireRecherche({ d: 'extreme', vue: 'rappel', role: 'dps' }, D), '?d=extreme&vue=rappel'));
test('état par défaut : adresse nue', () => assert.equal(ecrireRecherche({ d: 'normal', vue: 'lire', role: 'dps' }, D), ''));

const O = { niv: 50, chapitre: 2, epopee: null, coche: 'p:mission-20004', quetes: 1 };
test('coche faite : ouverte', () => assert.equal(etatPastille(O, { niveau: 60, chapitre: 5, regle: true }, new Set(['p:mission-20004'])), 'ouverte'));
test('niveau insuffisant : à débloquer', () => assert.equal(etatPastille(O, { niveau: 30, chapitre: 5, regle: true }, new Set()), 'a-debloquer'));
test('coche absente : à débloquer', () => assert.equal(etatPastille(O, { niveau: 60, chapitre: 5, regle: true }, new Set()), 'a-debloquer'));
test('épopée dépassée : ouverte', () => assert.equal(etatPastille({ ...O, coche: null, epopee: 2 }, { niveau: 60, chapitre: 3, regle: true }, new Set()), 'ouverte'));
test('chapitre en cours : neutre', () => assert.equal(etatPastille({ ...O, coche: null, epopee: 2 }, { niveau: 60, chapitre: 2, regle: true }, new Set()), 'neutre'));
test('ni coche ni épopée : neutre', () => assert.equal(etatPastille({ ...O, coche: null }, { niveau: 60, chapitre: 5, regle: true }, new Set()), 'neutre'));
test('profil non réglé : jamais à débloquer', () => assert.equal(etatPastille(O, { niveau: 100, chapitre: 15, regle: false }, new Set()), 'neutre'));
test('condition', () => assert.equal(condition({ niv: 50, il: 70, ouverture: O }), 'niv. 50 · IL 70 · 1 quête'));
test('condition sans IL ni quête', () => assert.equal(condition({ niv: 15, il: 0, ouverture: { ...O, quetes: 0 } }), 'niv. 15'));
```

- [ ] **Step 2: Vérifier l'échec. Step 3: implémenter `instances.ts`, puis `scripts/instance.ts`. Step 4: `task test:site` passe.**
- [ ] **Step 5: Commit** — `git commit -m "Calcule l'état des pages d'instance et des pastilles"`

### Task 7: Page d'une instance

**Files:**
- Create: `site/src/pages/instances/[slug].astro`, `site/src/components/Deblocage.astro`, `site/src/components/CarteDonjon.astro`
- Modify: `site/src/styles/global.css`
- Fixture temporaire : `tools/instances/essai.yaml` (retirée à l'étape 6)

**Interfaces:**
- Consumes : `instances`, `Instance`, `u`, `cartePrete`, `urlCarte`, `LIBELLE_FIAB` de `site.ts` ; `Schema.astro` ; `Quete.astro` (pour une étape `quete`) ; `scripts/instance.ts` ; `condition`.
- Produces : la page `/instances/<slug>/`, avec `data-instance`, et pour chaque difficulté un bloc `[data-d-bloc="<cle>"]` ; dans chacun, un bloc `[data-vue-bloc="lire"]` et un `[data-vue-bloc="rappel"]`. Chaque consigne porte `data-role="tank|soin|dps|tous"`.

Tout est rendu dans le HTML ; le CSS affiche le bloc qui correspond aux attributs `data-d`, `data-vue` et `data-role-choisi`. Sans script, la page montre la première difficulté, la vue Lire et le tank.

- [ ] **Step 1: Fixture** — écrire une fiche `essai` (type `defi`, missions 56 et 63, une phase `tous`, une phase à trois rôles, une phase propre à l'extrême, positions quelconques, sources pointant vers une ancre existante de `sources/`). Lancer `uv run tools/site_data.py && uv run tools/cartes.py`.
- [ ] **Step 2: Composants** — `Deblocage.astro` (props `{ difficulte }`) : liste ordonnée des étapes ; une étape `texte` avec son étiquette de fiabilité, une étape `quete` rendue par `Quete.astro` ; l'avertissement sobre si `difficile` : « Contenu difficile : à faire en groupe organisé, comptez plusieurs soirées d'essais. » `CarteDonjon.astro` (props `{ carte, trajet, boss }`) : `<svg viewBox="0 0 100 100">` avec l'image de la carte, le trajet en pointillés, « Entrée » au premier point, un numéro par boss à `trajet.points[boss.point]` ; rien si la carte n'est pas prête.
- [ ] **Step 3: Page** — `getStaticPaths` sur `instances`. Passer `brouillon={instance.brouillon}` à `Base` et afficher le bandeau « Brouillon, non relu. » comme `jobs/[job].astro`. En-tête (type, extension, nom FR puis EN, faits de la difficulté). Barre de réglages collante : vue, rôle, difficulté (boutons `data-regle`). Vue Lire : déblocage ; note « autre donjon sous le même nom » si `autre_instance` ; carte et consignes de trajet ; par boss : salle recadrée, puis par phase le schéma, la mention « Schéma indicatif », l'étiquette de fiabilité, « propre à cette difficulté » si `propre`, la consigne longue du rôle, les autres rôles dans un `<details>`. Vue Rappel : onglets (Carte si trajet, puis un par boss, un par partie au-delà de la première) ; vignettes numérotées : titre, schéma, consigne courte ; bord d'alerte si `propre`. Légende des couleurs. Fil d'Ariane vers le sommaire.
- [ ] **Step 4: Styles** — grille des vignettes : 4 colonnes à partir de 1200 px de large, 2 sur téléphone ; à 1920 × 1080 et à 2560 × 1440, 8 vignettes plus les réglages tiennent dans la hauteur de la fenêtre (les vignettes se dimensionnent sur la hauteur disponible ; `ajuster` de `site/src/lib/ajuste.ts` et la mise en page de l'aide-mémoire des jobs font déjà ce travail : s'en servir). En vue Rappel, l'en-tête et le pied du site sont masqués, sur ordinateur comme sur téléphone ; les réglages restent visibles. Styles dans la section existante de `global.css`, variables du site.
- [ ] **Step 5: Vérifier dans le navigateur** — `task dev` (qui pose `JOBS_BROUILLONS=1`), ouvrir `/instances/essai/` : changer de rôle change les consignes et le jeton en avant ; `?d=extreme&vue=rappel` ouvre la bonne vue ; `?d=fatal` retombe sur normal ; fenêtre 1920 × 1080, vue Rappel : aucun défilement (`document.documentElement.scrollHeight <= innerHeight`) ; console sans erreur ; onglet réseau : aucune requête hors du site ; renommer le fichier du recadrage dans `site/public/cartes/salles/` puis recharger : la page s'affiche sans fond, sans image cassée.
- [ ] **Step 6: Retirer la fixture**, régénérer, `task build` passe avec zéro instance.
- [ ] **Step 7: Commit** — `git commit -m "Ajoute la page d'une instance, vues Lire et Rappel"`

### Task 8: Sommaire et navigation

**Files:**
- Create: `site/src/pages/instances/index.astro`
- Modify: `site/src/layouts/Base.astro` (entrée `{ id: 'instances', href: 'instances/', libelle: 'Donjons' }` après `collections`), `site/src/styles/global.css`

**Interfaces:**
- Consumes : `instances`, `meta.extensions`, `condition`, `scripts/instance.ts` (pastilles).

- [ ] **Step 1: Page** — titre « Où allez-vous ce soir ? » ; filtres par type (Tout, Donjons, Défis, Raids) et bascule « À ma portée » ; instances groupées par extension, triées par niveau ; par ligne : niveau, nom FR puis EN, type, joueurs, et une pastille par difficulté : `<a data-pastille data-ouverture='{…}' href="…/?d=<cle>">` contenant le libellé de la difficulté et `condition(…)`. Marque « difficile » en plus de l'état (bord en pointillés et le mot « difficile » en texte caché visuellement). Légende des quatre formes. « À ma portée » masque une instance dont toutes les difficultés sont « à débloquer ». Rendu sans script : toutes les pastilles neutres. Liste vide : « Les premières fiches arrivent. »
- [ ] **Step 2: Vérifier dans le navigateur** avec la fixture de la tâche 7 remise le temps du contrôle : profil non réglé → aucune pastille « à débloquer » ; profil niveau 30 → l'extrême passe « à débloquer » ; le filtre par type masque la ligne ; « À ma portée » garde une difficulté difficile ouverte. Retirer la fixture.
- [ ] **Step 3: `task build` et `task test:site` passent. Commit** — `git commit -m "Ajoute le sommaire des instances et son entrée de navigation"`

### Task 9: Fiche du Cratère des tisons

**Files:**
- Create: `sources/game/instances-lot-1.md`, `tools/instances/cratere-des-tisons.yaml`, `.kb/game/instances/cratere-des-tisons/carrefour.md`, `.kb/game/index/instance-fiches.yaml`
- Modify: `.kb/registre-carrefours.yaml` (clé `instances: [cratere-des-tisons]`), `.kb/CONVENTIONS.md` (domaine `instances` : une note `carrefour.md` par instance ; la fiche vit dans `tools/instances/`, voir son README)

- [ ] **Step 1: Lire les sources**, dans l'ordre de préférence de `.kb/CONVENTIONS.md`, pour les trois versions (missions 56, 59, 63). Les compiler dans `sources/game/instances-lot-1.md` sous les ancres `#tisons-normal`, `#tisons-brutal`, `#tisons-extreme` : URL, date de consultation, patch couvert, faits reformulés. Noter pour chaque mécanique si une seconde source la confirme.
- [ ] **Step 2: Lire les noms officiels** dans XIVAPI v2 (`language=fr`) : actions du boss citées, quêtes de déblocage (la 66584 « Quand la flamme se ravive » ouvre le brutal ; chercher celles du normal et de l'extrême, absentes de `ouvre_mission`). Voir `.kb/api/donnees/xivapi/carrefour.md`. Un nom non trouvé reste en anglais avec `fiab: "?"`.
- [ ] **Step 3: Écrire la fiche** avec `brouillon: true` : trois difficultés, déblocage de chacune, une salle (`x: 50, y: 50`, `cote` à régler sur la carte `w1fa/00` pour que l'arène remplisse le cadre), les phases avec consignes longues et courtes. `fiab: V` seulement si deux sources indépendantes concordent. Les positions des schémas traduisent le texte des sources, rien de plus.
- [ ] **Step 4: Écrire `carrefour.md`** (type `carrefour`, 15 à 30 lignes : ce qu'est l'instance, ses versions, où est le guide sur le site, liens vers `game.systemes.defis.carrefour` et `game.systemes.defis.deblocage-extremes`) et l'index `instance-fiches.yaml`. Ajouter un lien entrant depuis `.kb/game/systemes/defis/carrefour.md`.
- [ ] **Step 5: Coches manquantes** — dans `site/src/data/instances.json`, pour chaque difficulté où `ouverture.quetes > 0` et `ouverture.coche` est `null` : ajouter à `tools/site_catalogue.yaml` une entrée pour cette quête (catégorie `combat`, `priorite: facultatif`, `pourquoi` d'une phrase qui ne dit que ce que la base confirme), signalée dans le rapport de la tâche. Régénérer et vérifier que la coche est trouvée.
- [ ] **Step 6: Vérifier** — `uv run tools/kb_index.py && uv run tools/kb_check.py` : `0 erreur(s)` ; `JOBS_BROUILLONS=1 uv run tools/site_data.py` : aucun `AVERT instances` ; `task build` (sans brouillon : zéro instance, aucune erreur) ; `task dev`, ouvrir la page et le sommaire dans le navigateur, les trois difficultés, les deux vues.
- [ ] **Step 7: Préparer la relecture du propriétaire** — écrire dans le rapport de la tâche la liste des phases avec leur étiquette et leur source, les noms restés en anglais ou en `?`, et toute entrée ajoutée au catalogue. La fiche reste en brouillon.
- [ ] **Step 8: Commit** — `git commit -m "Ajoute la fiche du Cratère des tisons"`

### Task 10: Fiche de Sastasha

**Files:**
- Create: `tools/instances/sastasha.yaml`, `.kb/game/instances/sastasha/carrefour.md`
- Modify: `sources/game/instances-lot-1.md` (ancres `#sastasha-normal`, `#sastasha-brutal`), `.kb/registre-carrefours.yaml`, `.kb/game/index/instance-fiches.yaml`

Mêmes étapes que la tâche 9, avec ces différences :
- [ ] **Step 1: Sources et noms** pour les missions 4 et 28 ; noms des boss lus dans une source, étiquetés.
- [ ] **Step 2: Trajet** — ouvrir `data/cache/cartes/s1d1-00.jpg` (et `s1d7-00.jpg` pour le brutal) ; poser les points du trajet et les salles en pourcentage de l'image, **d'après les sources** qui situent l'entrée et les boss ; si aucune source ne situe un boss, ne pas le placer (`point` absent) et le dire dans la fiche par un commentaire.
- [ ] **Step 3: Fiche** — `normal` avec `renforts: true`, `trajet`, trois boss ; `brutal` avec `autre_instance: true`, sa propre carte, ses boss. Déblocage du brutal : « Les oubliés de Sastasha » (*It's Definitely Pirates*), dont le numéro de quête se lit dans `data/cache/quetes-jeu.json`.
- [ ] **Step 4: Carrefour, index, lien entrant** depuis `.kb/game/systemes/donjons/carrefour.md`.
- [ ] **Step 5: Vérifier** comme la tâche 9, plus : la carte du donjon montre le trajet et les numéros ; la note « autre donjon sous le même nom » apparaît en brutal ; aucune phase n'y est marquée « propre ».
- [ ] **Step 6: Préparer la relecture du propriétaire** (comme la tâche 9). **Step 7: Commit** — `git commit -m "Ajoute la fiche de Sastasha"`

### Task 11: Fiche d'Alexander - Le Poing du Père

**Files:**
- Create: `tools/instances/alexander-poing-du-pere.yaml`, `.kb/game/instances/alexander-poing-du-pere/carrefour.md`
- Modify: `sources/game/instances-lot-1.md` (ancres `#alexander-1-normal`, `#alexander-1-sadique`), registre, index

Mêmes étapes que la tâche 9, avec ces différences :
- [ ] **Step 1: Sources et noms** pour les missions 112 et 116. Déblocage du normal : « Un danger mécanique » (*Disarmed*), Slowfix, Idyllée (`.kb/game/systemes/raids/liste-raids-a-8-anciens.md`, coordonnées `[?]` à lire dans le jeu) ; du sadique : quête 67644 « La ballade du géant mécanique » (*A Song of Steam and Steel*).
- [ ] **Step 2: Fiche** — si le sadique dépasse 8 phases, le découper en `parties` titrées. Expliquer en une phrase tout terme de raid employé (échange de tanks, limite de temps).
- [ ] **Step 3: Carrefour, index, lien entrant** depuis `.kb/game/systemes/raids/carrefour.md`.
- [ ] **Step 4: Vérifier** comme la tâche 9, plus : en sadique, vue Rappel à 1920 × 1080, chaque partie tient sans défilement ; la pastille du sadique porte la marque « difficile ».
- [ ] **Step 5: Préparer la relecture du propriétaire** (comme la tâche 9). **Step 6: Commit** — `git commit -m "Ajoute la fiche d'Alexander - Le Poing du Père"`

### Task 12: « Hors périmètre », documentation, contrôle complet

**Files:**
- Modify : les notes et index trouvés par `grep -rn -i "hors périmètre\|hors-perimetre\|hors de portée" .kb/game` qui visent l'extrême, le sadique ou l'irréel ; `CLAUDE.md` ; `site/README.md` ; `site/src/pages/a-propos.astro` et la page Confidentialité si elles énumèrent les pages qui lisent les coches.

- [ ] **Step 1: Base** — pour chaque occurrence : si elle vise l'extrême, le sadique ou l'irréel, reformuler en « difficile et facultatif ; le site le guide » avec un lien vers `game.instances.<slug>.carrefour` quand une fiche existe ; si elle vise le fatal, le chaotique, les donjons alternatifs ou l'Arsenal de Baldesion, ne pas y toucher. Mettre à jour `resume`, `tags` (retirer `hors-perimetre` là où il ne vaut plus) et la colonne « Accessible à un occasionnel ? » de `types-de-defis.md`. Ne changer aucun fait ni aucune étiquette.
- [ ] **Step 2:** `uv run tools/kb_index.py && uv run tools/kb_check.py` → `0 erreur(s)`.
- [ ] **Step 3: `CLAUDE.md`** — ligne `.kb/game/` du tableau : ajouter « instances » ; ligne `tools/` : ajouter `instances.py` ; ligne `site/` : ajouter « donjons, raids et défis (`/instances/`) » ; nouvelle ligne `tools/instances/` sur le modèle de celle de `tools/jobs/` ; règle des cartes : « les cartes de zone et d'instance, entières ou recadrées sur une salle de boss » ; liste des pages qui se servent des coches : ajouter « instances » ; règle des brouillons : dire qu'elle vaut aussi pour une instance.
- [ ] **Step 4: `site/README.md`** — où vivent les fiches, comment en ajouter une (fiche, sources, `task build`), d'où viennent les recadrages.
- [ ] **Step 5: Contrôle complet** — `task verify` passe ; `task test:site` passe ; `grep -rn "TODO\|FIXME\|test.skip\|\.only(" tools/instances.py tools/instances site/src/pages/instances site/src/lib/schema.ts site/src/lib/instances.ts site/tests .kb/game/instances` ne rend rien ; aucune fixture `essai` ne reste ; la construction de production (`task build`, sans `JOBS_BROUILLONS`) ne contient aucune page d'instance en brouillon.
- [ ] **Step 6: Commit** — `git commit -m "Retire « hors périmètre » pour les contenus guidés et documente les fiches d'instance"`
