# Guide pour maîtriser un job — plan de réalisation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Une page `/jobs/<job>/` qui apprend à jouer le job et un aide-mémoire plein écran `/jobs/<job>/aide-memoire/`, livrés avec l'Astromancien en brouillon.

**Architecture:** `tools/cache_jeu.py` télécharge les actions du jeu dans `data/cache/actions.json`. Un module `tools/maitrise.py` lit les fiches éditoriales `tools/jobs/<job>.yaml`, les complète avec les actions du jeu et refuse les fiches incohérentes ; `tools/site_data.py` écrit le résultat dans `site/src/data/maitrise.json`. `tools/icones.py` copie les icônes dans `site/public/icones/` (ignoré par git). Deux pages Astro statiques rendent tous les paliers ; un petit script choisit le palier affiché et ajuste la taille du texte.

**Tech Stack:** Python 3 (uv, PyYAML, Pillow, pytest), Astro 7 statique, TypeScript côté navigateur, Taskfile, XIVAPI v2.

**Spec:** `docs/superpowers/specs/2026-12-28-guide-des-jobs-design.md` (à lire en entier avant de commencer). Maquette de référence, hors git, dans le dossier principal du dépôt : `/home/bfontaine/github/ff14-guide/.superpowers/brainstorm/235969-1798410891/content/aide-memoire-v3.html`, vue 1 ; son contenu est illustratif.

## Global Constraints

- Paliers : `50, 60, 70, 80, 90, 100`. L'Astromancien décrit les six.
- Priorités, dans cet ordre et avec ces libellés : `toujours` « Toujours », `pret` « Dès que c'est prêt », `moment` « Au bon moment », `urgence` « Urgence ».
- Familles du soigneur, dans cet ordre : `degats` « Dégâts », `soin-cible` « Soigner une cible », `soin-groupe` « Soigner le groupe », `bonus` « Cartes et bonus », `utilitaire` « Utilitaire ».
- Noms, niveaux, types, recharges, icônes et descriptions officielles viennent de `data/cache/actions.json`, jamais d'une saisie à la main.
- Aucun appel réseau à l'exécution du site ; aucune icône dans git ; rien de `data/` cité dans le site ou la base.
- Un job dont la fiche porte `brouillon: true` n'est construit que si la variable d'environnement `JOBS_BROUILLONS=1` est présente. La publication ne la définit jamais.
- Textes éditoriaux : n'écrire que ce que la base confirme ; étiquettes `[O] [R] [V] [M] [?]` de `.kb/CONVENTIONS.md` ; français, nom officiel français des actions.
- La base décrit le patch 7.58 au 2026-12-06 (`PATCH`, `MAJ` de `tools/site_data.py`).
- Après toute modification de `.kb/` : `uv run tools/kb_index.py && uv run tools/kb_check.py`, qui doit finir sur `0 erreur(s)`.
- Ne jamais lancer `task deploy` ; ne pas créer ni modifier la variable de dépôt `PUBLICATION_AUTO`.
- Messages de commit en français, à l'infinitif présent comme l'historique (« Ajoute … »).
- `data/` et `site/src/data/` sont absents d'un worktree neuf : lancer `task data` avant tout travail sur le site (télécharge les tables, quelques minutes la première fois).

## Review Focus

1. **Nom d'action écrit autrement dans la fiche** (apostrophe typographique `’` au lieu de `'`, majuscule, espace insécable) : la fiche est acceptée si le nom correspond après normalisation ; sinon l'erreur cite le nom fautif et le nom officiel le plus proche. Test : tâche 2.
2. **Deux actions du jeu portent le même nom** (les deux « Horoscope », identifiants 16557 et 16558) : la fiche désigne celle que le joueur lance (`joueur` vrai, puis plus petit identifiant), de façon déterministe. Test : tâche 2.
3. **Icône introuvable à la construction** (XIVAPI en panne) : sans `--strict`, le site se construit et le sort s'affiche avec ses initiales à la place de l'image ; avec `--strict`, la construction échoue en nommant l'icône. Test : tâche 4 (outil) et tâche 6 (repli à l'écran).
4. **Profil sous le niveau 50, profil absent, ou `localStorage` inaccessible** (navigation privée) : palier 50 dans le premier cas, 100 dans les deux autres, sans erreur. Test : tâche 6.
5. **Fenêtre plus petite que 1920×1080** (aide-mémoire ouvert dans une demi-fenêtre) : le texte ne descend pas sous 11 px ; en dessous, la page défile au lieu de devenir illisible. Test : tâche 7.

---

## Structure des fichiers

| Fichier | Rôle |
|---|---|
| `tools/cache_jeu.py` (modifié) | télécharge aussi les actions et leurs descriptions |
| `tools/maitrise.py` (créé) | lit, complète et valide les fiches de job ; aucune entrée-sortie réseau |
| `tools/jobs/familles.yaml` (créé) | colonnes de l'aide-mémoire par rôle |
| `tools/jobs/astromancien.yaml` (créé) | fiche éditoriale du pilote |
| `tools/jobs/README.md` (créé) | format d'une fiche, et ce que le schéma ne sait pas encore décrire |
| `tools/site_data.py` (modifié) | écrit `maitrise.json` |
| `tools/icones.py` (créé) | copie les icônes dans `site/public/icones/` |
| `tools/tests/test_cache_actions.py`, `test_maitrise.py`, `test_icones.py` (créés) | tests |
| `site/src/lib/maitrise.ts` (créé) | lecture de `maitrise.json` côté rendu, filtre des brouillons |
| `site/src/lib/palier.ts` (créé) | choix du palier dans le navigateur |
| `site/src/lib/ajuste.ts` (créé) | plus grande taille de texte qui tient |
| `site/src/components/Frise.astro`, `Sort.astro`, `Paliers.astro` (créés) | frise, fiche de sort, sélecteur de palier |
| `site/src/pages/jobs/[job].astro`, `site/src/pages/jobs/[job]/aide-memoire.astro` (créés) | les deux pages |
| `site/src/pages/jobs.astro`, `a-propos.astro` (modifiés) | lien vers le guide ; mention des icônes |
| `Taskfile.yml`, `.gitignore`, `.github/actions/preparer/action.yml`, `.github/workflows/controles.yml`, `apercu.yml` (modifiés) | chaîne de construction |
| `CLAUDE.md`, `site/README.md` (modifiés) | règle des icônes, organisation |

---

### Task 1 : Actions du jeu dans le cache

**Files:**
- Modify: `tools/cache_jeu.py`, `Taskfile.yml` (tâches `cache` et `data`)
- Test: `tools/tests/test_cache_actions.py`

**Interfaces:**
- Produces: `data/cache/actions.json`, liste d'objets
  `{"id": int, "fr": str, "en": str|None, "niv": int, "jobs": [str], "type": "sort"|"technique"|"aptitude", "recharge": float, "incantation": float, "charges": int, "icone": int, "joueur": bool, "role": bool, "desc": str|None}`.
  `jobs` : sigles français tirés de `ClassJobCategory.Name@fr` (« AST », ou douze sigles pour une action de rôle). `recharge` et `incantation` en secondes. `icone` : numéro de l'icône (3141 pour Dignité essentielle).
- Produces: `entree_action(row_id: int, champs: dict) -> dict | None` et `nettoyer_description(texte: str | None) -> str | None` dans `tools/cache_jeu.py`.

Champs XIVAPI vérifiés le 2026-12-28 sur la feuille `Action` : `Name@fr`, `Name@en`, `ClassJobCategory.Name@fr`, `ClassJobLevel`, `ActionCategory.Name@fr` (« Sort », « Technique d'arme », « Aptitude »), `Recast100ms`, `Cast100ms`, `MaxCharges`, `Icon` (objet avec `id`, `path_hr1`), `IsPlayerAction`, `IsPvP`, `IsRoleAction`. Les descriptions sont dans la feuille `ActionTransient`, champ `Description@fr`, même `row_id`.

- [ ] **Step 1 : écrire les tests qui échouent**

```python
from cache_jeu import entree_action, nettoyer_description

DIGNITE = {"Name@fr": "Dignité essentielle", "Name@en": "Essential Dignity", "ClassJobLevel": 15,
           "ClassJobCategory": {"fields": {"Name@fr": "AST"}}, "ActionCategory": {"fields": {"Name@fr": "Aptitude"}},
           "Recast100ms": 400, "Cast100ms": 0, "MaxCharges": 1, "Icon": {"id": 3141},
           "IsPlayerAction": True, "IsPvP": False, "IsRoleAction": False}

def test_entree_action():
    assert entree_action(3614, DIGNITE) == {
        "id": 3614, "fr": "Dignité essentielle", "en": "Essential Dignity", "niv": 15, "jobs": ["AST"],
        "type": "aptitude", "recharge": 40.0, "incantation": 0.0, "charges": 1, "icone": 3141,
        "joueur": True, "role": False, "desc": None}

def test_entree_action_de_role():
    f = {**DIGNITE, "ClassJobCategory": {"fields": {"Name@fr": "ÉLM OCC AST"}}, "IsRoleAction": True}
    assert entree_action(7561, f)["jobs"] == ["ÉLM", "OCC", "AST"] and entree_action(7561, f)["role"] is True

def test_entree_action_ecartee():
    for f in ({**DIGNITE, "IsPvP": True}, {**DIGNITE, "ClassJobLevel": 0}, {**DIGNITE, "Name@fr": ""},
              {**DIGNITE, "ClassJobCategory": {"fields": {"Name@fr": ""}}},
              {**DIGNITE, "ActionCategory": {"fields": {"Name@fr": "Transcendance"}}}):
        assert entree_action(1, f) is None

def test_nettoyer_description():
    assert nettoyer_description("Restaure les PV.\nPuissance\xa0: 400") == "Restaure les PV.\nPuissance\xa0: 400"
    assert nettoyer_description("<span>Soin</span> de <b>zone</b>") == "Soin de zone"
    assert nettoyer_description("") is None and nettoyer_description(None) is None
    assert nettoyer_description("<a><b></b></a>") is None
```

- [ ] **Step 2 : lancer `task test`** — attendu : échec, `cannot import name 'entree_action'`.
- [ ] **Step 3 : écrire `entree_action` et `nettoyer_description`** dans `tools/cache_jeu.py`. `type` : « Sort » → `sort`, « Technique d'arme » → `technique`, « Aptitude » → `aptitude`, tout autre → `None` (action écartée). `nettoyer_description` retire toute balise `<…>`, garde les retours à la ligne, rend `None` si rien ne reste.
- [ ] **Step 4 : étendre `main()`** : parcourir la feuille `Action` avec `feuille()` existante (toute la feuille, filtrée par `entree_action` ; compter environ deux minutes), puis lire `ActionTransient` par paquets de 100 identifiants (`?rows=1,2,…&fields=Description@fr`, une requête par seconde) pour remplir `desc`. Écrire `actions.json` avec `ecrire()`.
- [ ] **Step 5 : `Taskfile.yml`** : ajouter `test -f data/cache/actions.json` au `status` de `cache` ; ajouter `data/cache/actions.json`, `tools/maitrise.py` et `tools/jobs/*.yaml` aux `sources` de `data`.
- [ ] **Step 6 : vérifier** : `task test` passe ; `python3 tools/cache_jeu.py --force` puis
  `python3 -c "import json;a=json.load(open('data/cache/actions.json'));print(len(a), sum('AST' in x['jobs'] for x in a))"` affiche plusieurs centaines d'actions dont au moins 50 pour `AST`, et l'entrée 3614 a une `desc` qui commence par « Restaure les PV de la cible. ».
- [ ] **Step 7 : commit** — `git add tools/cache_jeu.py tools/tests/test_cache_actions.py Taskfile.yml` ; « Télécharge les actions du jeu dans le cache ».

---

### Task 2 : Lire, compléter et valider une fiche de job

**Files:**
- Create: `tools/maitrise.py`, `tools/jobs/familles.yaml`, `tools/jobs/README.md`
- Test: `tools/tests/test_maitrise.py`

**Interfaces:**
- Consumes: la forme d'une action de la tâche 1.
- Produces, dans `tools/maitrise.py` :
  - `PALIERS = [50, 60, 70, 80, 90, 100]`, `PRIORITES = ["toujours", "pret", "moment", "urgence"]`
  - `class ErreurFiche(Exception)` : son message nomme le job, l'endroit de la fiche et la cause.
  - `actions_du_job(actions: list[dict], sigle: str) -> list[dict]`
  - `construire(job: str, fiche: dict, actions_job: list[dict], familles: list[dict]) -> tuple[dict, list[str]]` : rend le guide du job (forme ci-dessous) et la liste des avertissements.
- Produces: `tools/jobs/familles.yaml`, clé par rôle, valeur = liste `{id, titre}` ; seul `soigneur` est rempli (cinq familles des contraintes globales).

**Forme d'une fiche** (`tools/jobs/<job>.yaml`) :

```yaml
brouillon: true
sources: [game.jobs.astromancien.rotation]      # identifiants de notes de la base, au moins un
mode_d_emploi:
  - {titre: "À quoi sert l'Astromancien", texte: "…"}
actions:                                         # clé = libellé affiché
  Dignité essentielle:                           # une action du jeu : la clé est son nom officiel
    famille: soin-cible
    priorite: moment
    fait: "…"
    quand: "…"
    par_palier: {50: {quand: "…"}}               # facultatif : variante de fait ou quand
    pastille: "carte"                            # facultatif : remplace la recharge affichée
    memo: true                                   # défaut true ; false = page du job seulement
  Malfaisance:
    lignee: [Malfaisance, Malfaisance II, Malfaisance III, Malfaisance IV, Malfaisance en chute]
    famille: degats
    …
  Tirage astral / ombral:
    groupe: [Tirage astral, Tirage ombral]
    …
paliers:
  100:
    phases:
      - id: ouverture
        titre: "Ouverture"
        note: "…"
        source: "https://… ou game.jobs.astromancien.rotation"
        nature: composee                         # publiee | composee | derivee
        memo: true                               # affichée sur l'aide-mémoire ; 4 au plus par palier
        avant: [Étoile terrestre]
        pas:
          - {gcd: Malfaisance, entre: [Vitesse de la lumière]}
          - {repete: "× 8"}
```

Une entrée d'`actions` est soit une action seule (clé = nom officiel), soit une `lignee` (à un palier, c'est la dernière action apprise de la liste qui s'affiche, avec son nom et son icône), soit un `groupe` (libellé = la clé, icône de la première action apprise). Les phases désignent des entrées par leur clé.

**Forme du guide rendu par `construire`** (une valeur de `maitrise.json`) :

```
{"brouillon": bool, "sources": [str], "mode_d_emploi": [{"titre","texte"}], "familles": [{"id","titre"}],
 "paliers": {"50": {"sorts": [Sort], "autres": [Action], "phases": [Phase]}, … "100": {…}}}
Sort   = {"cle": str, "nom": str, "icone": int, "tempo": "gcd"|"entre", "pastille": str, "famille": str,
          "priorite": str, "fait": str, "quand": str, "memo": bool, "officiel": str|None, "role": bool, "niv": int}
Action = {"nom": str, "icone": int, "tempo": …, "pastille": str, "officiel": str|None, "role": bool, "niv": int}
Phase  = {"id","titre","note","source","nature","memo": bool, "avant": [cle], "pas": [{"gcd": cle, "entre": [cle]} | {"repete": str}]}
```

`sorts` : entrées de la fiche qui ont au moins une action apprise au palier, dans l'ordre de la fiche. `autres` : actions apprises au palier qu'aucune entrée ne couvre (triées par niveau) ; une action plus ancienne d'une `lignee` est couverte et n'y figure pas. `tempo` : `gcd` pour `sort` et `technique`, `entre` pour `aptitude`. `pastille` : celle de la fiche, sinon « GCD » si `tempo` est `gcd` et la recharge est de 2,5 s au plus, sinon la recharge en secondes entières (« 60 s »). `officiel` : la `desc` du jeu, seulement au palier 100, sinon `None`. Les phases d'un palier absent de la fiche valent `[]`.

- [ ] **Step 1 : écrire les tests qui échouent.** Monter dans le fichier de test un jeu de six actions fictives du sigle `AST` (`A` niv 1 sort 2,5 s ; `A II` niv 54 sort ; `B` niv 15 aptitude 40 s ; `C` niv 92 aptitude 1 s ; `Horoscope` niv 76 deux fois, identifiants 2 et 1, `joueur` vrai puis faux ; plus une action de rôle niv 18) et une fiche minimale valide `FICHE` à deux paliers (50 et 100). Tests, un par comportement :

```python
def test_sorts_selon_le_palier():           # C (niv 92) absent à 50, présent à 100
def test_lignee_affiche_la_derniere_apprise():   # entrée A : nom "A" à 50, "A II" à 60 et 100 ; "A" n'est pas dans autres
def test_groupe_garde_son_libelle():        # cle == nom == "B / C", icône de B
def test_autres_liste_les_actions_non_couvertes():   # l'action de rôle est dans autres, role True
def test_pastille():                        # "GCD", "40 s", et la pastille de la fiche quand elle existe
def test_officiel_seulement_au_palier_100()
def test_variante_par_palier()              # par_palier[50].quand remplace quand à 50 seulement
def test_palier_absent_de_la_fiche_sans_phase()   # paliers 60 à 90 : sorts calculés, phases == []
def test_nom_normalise():                   # "l’action" (apostrophe typographique, espace insécable) trouve "L'action"
def test_homonymes_prend_l_action_du_joueur():   # "Horoscope" → identifiant 2
def test_avertit_des_actions_hors_aide_memoire():   # un avertissement par palier citant les actions de `autres` et les sorts memo False
@pytest.mark.parametrize("casse, attendu", [
    (action_inconnue,            "Dignite esentielle"),      # le message cite le nom fautif et le plus proche
    (action_pas_apprise_en_phase, "palier 50"),
    (action_de_phase_sans_entree, "pas décrite"),
    (phase_sans_source,           "source"),
    (phase_sans_nature,           "nature"),
    (fiche_sans_sources,          "sources"),
    (famille_inconnue,            "famille"),
    (priorite_inconnue,           "priorite"),
    (cinq_phases_memo,            "4"),
    (palier_inconnu,              "55"),
])
def test_refus(casse, attendu):
    with pytest.raises(ErreurFiche, match=attendu):
        construire("astromancien", casse(FICHE), ACTIONS, FAMILLES)
```

  Chaque `casse` est une petite fonction qui copie `FICHE` et y introduit le défaut nommé.
- [ ] **Step 2 : lancer `task test`** — attendu : échec à l'import de `maitrise`.
- [ ] **Step 3 : écrire `tools/maitrise.py`.** Normalisation des noms : minuscules, `’` → `'`, espaces insécables → espaces, espaces repliés. Nom le plus proche : `difflib.get_close_matches`. Aucune lecture de fichier ni appel réseau dans `construire`.
- [ ] **Step 4 : écrire `tools/jobs/familles.yaml`** (rôle `soigneur`, cinq familles).
- [ ] **Step 5 : lancer `task test`** — attendu : tout passe.
- [ ] **Step 6 : essai du schéma sur papier.** Lire `.kb/game/jobs/paladin/rotation.md` et la note de rotation d'un DPS de mêlée (`.kb/game/jobs/samourai/rotation.md`). Écrire dans `tools/jobs/README.md` : le format d'une fiche (repris de ce plan), puis une section « Ce que le format ne décrit pas encore » qui liste, pour ces deux jobs, ce qu'une frise `{gcd, entre}` ne sait pas dire (combos à embranchements, déclenchements aléatoires, jauges) et les familles qu'il faudrait pour un tank et un DPS. Ne pas étendre le code.
- [ ] **Step 7 : commit** — « Ajoute la lecture et la validation des fiches de job ».

---

### Task 3 : `maitrise.json` dans les données du site

**Files:**
- Modify: `tools/site_data.py`
- Test: `tools/tests/test_maitrise.py` (ajout)

**Interfaces:**
- Consumes: `actions_du_job`, `construire`, `ErreurFiche` (tâche 2).
- Produces: `site/src/data/maitrise.json` : objet `{"<id de job>": guide}`, l'identifiant étant celui de `jobs.json` du site (`astromancien`). `{}` quand aucune fiche n'existe.
- Produces: `charger_fiches(dossier: Path) -> dict[str, dict]` dans `tools/maitrise.py` (une entrée par `*.yaml` sauf `familles.yaml`, clé = nom du fichier sans extension).

- [ ] **Step 1 : test qui échoue** — `test_charger_fiches(tmp_path)` : deux fichiers `a.yaml` et `familles.yaml` → `list(charger_fiches(tmp_path)) == ["a"]`.
- [ ] **Step 2 : écrire `charger_fiches`**, puis dans `site_data.py`, après la section des jobs : pour chaque fiche, retrouver le job par son identifiant dans la liste `jobs` (identifiant inconnu → `sys.exit` qui le nomme), prendre son `sigle` et son `role`, appeler `construire` avec les familles du rôle (rôle sans familles → `sys.exit`), ajouter les avertissements à `avert`, et transformer une `ErreurFiche` en `sys.exit(str(e))`. Vérifier que chaque identifiant de `sources` est une note existante de `.kb/` (sinon `sys.exit`). Écrire `maitrise.json` avec `ecrire()`.
- [ ] **Step 3 : vérifier** : `task test` passe ; sans fiche, `task data:force` écrit `site/src/data/maitrise.json` valant `{}`.
- [ ] **Step 4 : commit** — « Génère maitrise.json à partir des fiches de job ».

---

### Task 4 : Icônes des actions

**Files:**
- Create: `tools/icones.py`
- Modify: `Taskfile.yml`, `.gitignore`, `.github/actions/preparer/action.yml`
- Test: `tools/tests/test_icones.py`

**Interfaces:**
- Consumes: `maitrise.json` (tâche 3) ; `_ecrire` de `tools/cartes.py`.
- Produces: `site/public/icones/<numéro sur 6 chiffres>.webp` (80×80, WebP qualité 90), par exemple `003141.webp`.
- Produces: `icones_utiles(maitrise: dict, brouillons: bool) -> list[int]` (numéros distincts, triés, de tous les `sorts` et `autres` de tous les paliers ; les jobs en brouillon seulement si `brouillons`), `adresse(icone: int) -> str`, `preparer(icones, cache: Path, sortie: Path, telecharger) -> list[int]` (rend les manquantes, et supprime de `sortie` tout `.webp` qui n'est pas dans `icones`, pour qu'une icône d'un brouillon copiée par `task dev` ne parte pas dans une construction sans brouillons), `main(argv) -> int`.

Adresse d'une icône : `https://v2.xivapi.com/api/asset?path=ui/icon/<millier sur 6 chiffres>/<numéro sur 6 chiffres>_hr1.tex&format=png` (3141 → `ui/icon/003000/003141_hr1.tex`). Cache : `data/cache/icones/<numéro sur 6 chiffres>.png`. Une requête toutes les 0,3 s, en-tête `User-Agent: kb-tools`.

- [ ] **Step 1 : tests qui échouent**, sur le modèle de `tools/tests/test_cartes.py` (faux téléchargeur, `tmp_path`) :

```python
def test_adresse():
    assert adresse(3141).endswith("path=ui/icon/003000/003141_hr1.tex&format=png")
    assert adresse(865).endswith("path=ui/icon/000000/000865_hr1.tex&format=png")
def test_icones_utiles_ecarte_les_brouillons()      # brouillons=False → [] pour un job brouillon, ses icônes avec True
def test_preparer_telecharge_convertit_et_ne_redemande_pas(tmp_path)
def test_preparer_supprime_les_icones_devenues_inutiles(tmp_path)   # un 000001.webp présent, absent de la liste → supprimé ; le cache est gardé
def test_preparer_signale_une_icone_en_echec(tmp_path)          # OSError du téléchargeur → [numéro], pas d'exception
def test_preparer_refuse_une_reponse_qui_n_est_pas_une_image(tmp_path)
def test_main_strict_echoue_s_il_manque_une_icone(tmp_path, monkeypatch)   # code de retour 1, le numéro est affiché
```

- [ ] **Step 2 : `task test`** — échec à l'import.
- [ ] **Step 3 : écrire `tools/icones.py`** (en-tête `uv run --script` avec `pillow`, comme `cartes.py`). `main` lit `JOBS_BROUILLONS` dans l'environnement, accepte `--strict`, affiche « N icône(s) prête(s) » et une ligne `AVERT icône manquante : <numéro>` par échec.
- [ ] **Step 4 : `Taskfile.yml`** : tâches `icones` et `icones:strict` calquées sur `cartes` et `cartes:strict` (dépendance `data`) ; `dev` dépend aussi de `icones` et définit `env: {JOBS_BROUILLONS: '1'}` ; `build` dépend aussi de `icones:strict`.
- [ ] **Step 5 : `.gitignore`** : ajouter `site/public/icones/` sous `site/public/cartes/`. **`.github/actions/preparer/action.yml`** : ajouter `'tools/icones.py'` à la liste de `hashFiles` de la clé de cache.
- [ ] **Step 6 : vérifier** : `task test` passe ; `git status --short` ne montre aucun fichier sous `site/public/`.
- [ ] **Step 7 : commit** — « Copie les icônes des actions dans le site ».

---

### Task 5 : Fiche de l'Astromancien (brouillon)

**Files:**
- Create: `tools/jobs/astromancien.yaml`
- Modify: `.kb/game/jobs/astromancien/rotation.md`, `sources/game/` (compilation de la source lue), index de la base

**Interfaces:**
- Consumes: le format de fiche (tâche 2). Produit le contenu que les tâches 6 et 7 affichent.

Cette tâche est éditoriale. Tout ce qu'elle écrit sera relu par le propriétaire avant publication : `brouillon: true` reste dans la fiche.

- [ ] **Step 1 : lire la base.** `uv run tools/kb_search.py astromancien`, puis les notes `carrefour`, `specificites`, `rotation`, `a-garder`, `a-lancer-des-que-possible`, `competences-1-50`, `competences-51-100` de `.kb/game/jobs/astromancien/`.
- [ ] **Step 2 : chercher l'ouverture publiée.** Lire le guide de l'Astromancien de The Balance (`https://www.thebalanceffxiv.com/jobs/healers/astrologian/`, pages « basic guide » et « openers »). Si une séquence d'ouverture y est lisible en texte : la consigner dans la compilation de sources du job sous `sources/game/` (avec l'adresse et la date de lecture) et dans une section « Ouverture » de `rotation.md`, étiquetée `[R]` ; la phase sera `nature: publiee`. Si elle n'est publiée qu'en image ou reste illisible : l'écrire dans `rotation.md` comme `[?]` non lue, et composer la phase à partir des priorités de la base (`nature: composee`, `source: game.jobs.astromancien.rotation`).
- [ ] **Step 3 : écrire `tools/jobs/astromancien.yaml`** avec `brouillon: true`.
  - `mode_d_emploi` : quatre à six paragraphes courts titrés, tirés de `carrefour.md`, `specificites.md` et de la « version minimum viable » de `rotation.md` : à quoi sert le job ; les cartes ; soins gratuits d'abord, sorts de soin ensuite ; la version simple qui suffit en donjon ; les erreurs fréquentes.
  - `actions` : environ 25 entrées `memo: true` au niveau 100, réparties dans les cinq familles, priorité tirée de `a-lancer-des-que-possible.md` (`toujours` ou `pret`) et de `a-garder.md` (`moment` ou `urgence`). Lignées à déclarer : Malfaisance (cinq rangs), Conjonction supérieure (trois), Gravité (deux), Hélios aspecté → Hélios combiné. Groupe : « Tirage astral / ombral ». Cartes avec `pastille: carte`. `fait` : une phrase, fidèle à la description officielle de `actions.json`. `quand` : une phrase tirée d'une note. Ajouter `par_palier` partout où une phrase cite une action pas encore apprise (Signe solaire avant 100, Oracle avant 92, Macrocosme avant 90).
  - `paliers` : les six. Au palier 100, les phases « Ouverture », « Toutes les 2 minutes » et « Plusieurs ennemis » avec `memo: true`, plus « Boucle » avec `memo: false`. Paliers 50 à 90 : dérivés du 100 en retirant les actions non apprises et en appliquant le tableau « Par palier » de `rotation.md` (`nature: derivee`, `source: game.jobs.astromancien.rotation`). Divination s'apprend au niveau 50 : la phase « Toutes les 2 minutes » existe à tous les paliers.
- [ ] **Step 4 : construire.** `task data:force` : aucune erreur ; lire les lignes `AVERT` et vérifier que chaque action laissée hors de l'aide-mémoire l'est volontairement (Bienfaisance, Hélios, Microcosme, Guérison, les cartes défensives… ; une action utile oubliée se rajoute).
- [ ] **Step 5 : base.** `uv run tools/kb_index.py && uv run tools/kb_check.py` → `0 erreur(s)`.
- [ ] **Step 6 : commit** — `tools/jobs/astromancien.yaml`, `.kb/`, `sources/` ; « Ajoute la fiche de l'Astromancien en brouillon ».

---

### Task 6 : Page du job

**Files:**
- Create: `site/src/lib/maitrise.ts`, `site/src/lib/palier.ts`, `site/src/components/Frise.astro`, `Sort.astro`, `Paliers.astro`, `site/src/pages/jobs/[job].astro`
- Modify: `site/src/pages/jobs.astro`, `site/src/styles/global.css`

**Interfaces:**
- Consumes: `maitrise.json` (tâche 3), icônes `public/icones/<6 chiffres>.webp` (tâche 4).
- Produces, dans `site/src/lib/maitrise.ts` (rendu statique) : `BROUILLONS: boolean` (`process.env.JOBS_BROUILLONS === '1'`), `guidesJobs: Record<string, Guide>` (les brouillons en sont retirés quand `BROUILLONS` est faux), types `Guide`, `Sort`, `Phase`, `PALIERS`, `PRIORITES` (id → libellé), `iconePrete(n: number): boolean`, `urlIcone(n: number): string`, `initiales(nom: string): string` (deux lettres), `libelleSource(source: string): { texte: string; href: string }` (note de la base → son titre et le lien `/notes/…` ; adresse → nom de domaine et lien).
- Produces, dans `site/src/lib/palier.ts` (navigateur) : `palierPourNiveau(niveau: number | null): number` (plus haut palier ≤ niveau ; 50 sous 50 ; 100 si `null`), `lirePalier(job: string): number` (choix gardé dans `localStorage` sous `ff14g:palier:<job>`, sinon `palierPourNiveau` du profil lu par `lireProfil()`, 100 si le profil n'a jamais été réglé ou si `localStorage` lève une exception), `choisirPalier(job: string, palier: number): void`, `brancherPaliers(racine: HTMLElement, job: string, apresChangement?: () => void): void`.
- Produces: composants `<Frise phase={Phase} sorts={Sort[]} taille="3em" />`, `<Sort sort={Sort} officiel={boolean} />`, `<Paliers />`.

**Mécanisme des paliers** : la page rend les six paliers l'un après l'autre, chacun dans `<section data-palier="50">` … ; l'élément racine porte `data-palier-actif`. `brancherPaliers` pose cet attribut, met `hidden` sur les sections des autres paliers, `aria-pressed` sur les boutons de `<Paliers />` et écoute leurs clics. Sans JavaScript, seul le palier 100 est visible (les autres portent `hidden` dans le HTML).

**Contenu de la page**, dans l'ordre de la conception : fil d'Ariane vers `/jobs/` ; titre, rôle ; bandeau « Brouillon, non relu » si `brouillon` ; bouton « Aide-mémoire plein écran » (lien vers `aide-memoire/`, `target="_blank"`) ; mode d'emploi ; sélecteur de palier ; rotation (une frise par phase, avec titre, note, et « Ordre conseillé, d'après <source> » pour `composee` et `derivee`, « D'après <source> » pour `publiee`) ; liste des sorts par famille puis par priorité, puis « Autres actions » (`autres`) ; pied « Patch 7.58 · sources : … » avec les notes de `sources`. Un palier sans phase affiche la liste des sorts sans titre « Rotation ».

**Frise** : reprendre le rendu de la maquette (`.frise` dans `aide-memoire-v3.html`) : GCD sur la ligne du bas ; actions `entre` décalées vers le haut à 78 % de la taille, placées après leur GCD ; bloc `avant` à gauche d'un trait vertical ; `repete` en texte. Chaque icône a pour `alt` le nom du sort. Sous chaque frise, la légende « En bas : sorts liés au GCD. Au-dessus : actions à glisser entre deux GCD. » une seule fois par page. **Icône absente** (`iconePrete` faux) : un carré de même taille avec `initiales(nom)`.

- [ ] **Step 1 : écrire `maitrise.ts`, `palier.ts` et les trois composants.**
- [ ] **Step 2 : écrire `site/src/pages/jobs/[job].astro`** avec `getStaticPaths()` sur les clés de `guidesJobs`, dans le gabarit `Base.astro` (`page="jobs"`).
- [ ] **Step 3 : `jobs.astro`** : sur la carte d'un job présent dans `guidesJobs`, un lien « Apprendre à le jouer » vers `jobs/<id>/`.
- [ ] **Step 4 : construire sans brouillons.** `task build` ; attendu : `test ! -e site/dist/jobs/astromancien` réussit et `grep -rl "Apprendre à le jouer" site/dist` ne rend rien.
- [ ] **Step 5 : vérifier dans le navigateur.** `task dev`, ouvrir `/jobs/astromancien/` :
  - les icônes s'affichent, la console est sans erreur, l'onglet Réseau ne montre aucune requête hors de `localhost` ;
  - cliquer sur « 50 » : Oracle, Macrocosme et Signe solaire disparaissent, « Malfaisance II » remplace « Malfaisance en chute », la frise change ; recharger : le palier 50 est conservé ;
  - `localStorage.clear()` puis recharger → palier 100 ; avec le stockage du site bloqué dans les réglages du navigateur → palier 100 et console sans erreur ; régler le profil au niveau 35 → palier 50 ; au niveau 74 → palier 70 ;
  - renommer temporairement `site/public/icones/003141.webp` : Dignité essentielle affiche « Di » dans un carré, la page reste construite ; remettre le fichier.
- [ ] **Step 6 : commit** — « Ajoute la page qui apprend à jouer un job ».

---

### Task 7 : Aide-mémoire plein écran

**Files:**
- Create: `site/src/lib/ajuste.ts`, `site/src/pages/jobs/[job]/aide-memoire.astro`

**Interfaces:**
- Consumes: `guidesJobs`, `Frise`, `Sort`, `Paliers`, `brancherPaliers` (tâche 6).
- Produces: `ajuster(zone: HTMLElement, scene: HTMLElement, min?: number, max?: number): number` dans `site/src/lib/ajuste.ts` : pose sur `zone` la variable CSS `--z` la plus grande, entre `min` (défaut 0,5) et `max` (défaut 2,5), pour laquelle ni `scene` ni aucune `.boite` de `zone` ne déborde ; recherche par dichotomie en 12 pas ; rend la valeur posée.

**Disposition** (vue 1 de la maquette, à reprendre pour les proportions et les couleurs) : page sans `Base.astro` (document complet, `lang="fr"`, feuille de style du site importée pour les polices), fond `#0d1017` quel que soit le thème, hauteur `100vh`, `overflow: hidden`, taille de base `calc(100vw / 120)`.
1. En-tête : nom du job, rôle, lien discret « ← Page du job », bouton « Plein écran », `<Paliers />` à droite.
2. Bandeau : les phases `memo` du palier (quatre au plus), côte à côte, largeur de chacune proportionnelle à son nombre de pas ; la légende de la frise sous la première.
3. Grille : une colonne par famille du guide, dans l'ordre ; dans chaque colonne, les sorts `memo` du palier groupés par priorité dans l'ordre des contraintes globales, chaque groupe sous son libellé, les groupes vides omis ; chaque sort : icône, nom, pastille, `fait`, `quand` (couleur distincte). C'est la grille qui porte `--z`.
4. Pied d'une ligne, petit : « D'après <sources>, patch 7.58 » et « Brouillon, non relu » si `brouillon`.

**Comportement** : `ajuster` est appelé au chargement, après chaque changement de palier (`apresChangement` de `brancherPaliers`), à chaque `resize` et quand les polices sont prêtes (`document.fonts.ready`). Si, à `--z` minimal, le texte des descriptions reste sous 11 px, poser `overflow: auto` sur la page au lieu de réduire davantage. Le bouton « Plein écran » et la touche `F` appellent `document.documentElement.requestFullscreen()` ou `document.exitFullscreen()` ; si l'API manque, le bouton est masqué. `<meta name="robots" content="noindex">`.

- [ ] **Step 1 : écrire `ajuste.ts` et la page.**
- [ ] **Step 2 : vérifier dans le navigateur**, `task dev`, `/jobs/astromancien/aide-memoire/`, fenêtre de 1920×1080 puis de 2560×1440. Pour chacun des six paliers, exécuter dans la console :

```js
const s = document.documentElement;
[s.scrollHeight <= s.clientHeight, s.scrollWidth <= s.clientWidth,
 [...document.querySelectorAll('.boite')].every(b => b.scrollHeight <= b.clientHeight + 1),
 [...document.querySelectorAll('img')].every(i => i.naturalWidth > 0)]
```

  attendu : `[true, true, true, true]`. Relever la taille calculée d'une description (`getComputedStyle(…).fontSize`) : au moins 14 px en 1080p au palier 100, et plus grande au palier 50 qu'au palier 100.
- [ ] **Step 3 : petite fenêtre.** À 960×540 : la taille des descriptions ne descend pas sous 11 px et la page défile. Revenir à 1920×1080 : plus de défilement.
- [ ] **Step 4 : plein écran et réseau.** Le bouton et la touche `F` entrent en plein écran et en sortent ; l'onglet Réseau ne montre aucune requête hors de `localhost` ; la console est sans erreur. Joindre au compte rendu une capture en 1920×1080 au palier 100.
- [ ] **Step 5 : commit** — « Ajoute l'aide-mémoire plein écran d'un job ».

---

### Task 8 : Règles, documentation et intégration continue

**Files:**
- Modify: `CLAUDE.md`, `site/README.md`, `site/src/pages/a-propos.astro`, `.github/workflows/controles.yml`, `.github/workflows/apercu.yml`

- [ ] **Step 1 : `CLAUDE.md`.** Dans « Le site », remplacer la phrase d'exception par : « Seules exceptions : les cartes de zone, copiées par `tools/cartes.py` dans `site/public/cartes/`, et les icônes d'actions, copiées par `tools/icones.py` dans `site/public/icones/` (dossiers ignorés par git), le site restant non commercial, sans publicité ni dons. » Dans le tableau « Organisation » : ligne `tools/jobs/` (« fiches éditoriales des jobs : sorts, rotations par palier, mode d'emploi ; `brouillon: true` tant que le propriétaire n'a pas relu ») et ajout d'`icones.py`, `maitrise.py` à la ligne `tools/`. Dans la liste des tâches : `task icones`. Ajouter la règle : « Un job en brouillon n'est construit qu'avec `JOBS_BROUILLONS=1` (`task dev`, contrôles, aperçus) ; ne jamais définir cette variable dans la publication, ni retirer `brouillon` sans relecture du propriétaire. »
- [ ] **Step 2 : `site/README.md`.** Décrire `task icones`, le dossier `public/icones/`, `maitrise.json`, la variable `JOBS_BROUILLONS`, et renvoyer à `tools/jobs/README.md` pour écrire une fiche.
- [ ] **Step 3 : `a-propos.astro`**, section « Droits » : « Il n'utilise aucun logo, aucune capture d'écran ni aucune police du jeu. Seules exceptions : les cartes des zones et les icônes des actions, qui sont des images du jeu, lues par XIVAPI, affichées pour situer un point ou reconnaître un sort. »
- [ ] **Step 4 : flux.** `controles.yml` : `env: { JOBS_BROUILLONS: '1' }` sur l'étape « Contrôle complet », et une étape après elle : `test -f site/dist/jobs/astromancien/aide-memoire/index.html`. `apercu.yml` : même `env` sur l'étape « Construction (sans compte) ». Ne pas toucher à `publication.yml`.
- [ ] **Step 5 : contrôle complet.** `JOBS_BROUILLONS=1 task verify` passe ; puis `task build` (sans la variable) et `test ! -e site/dist/jobs/astromancien && ! ls site/dist/icones 2>/dev/null | grep -q .` réussit ; `sh tools/garde_publication.sh site/dist` passe ; `git status --short` ne montre ni `data/`, ni `site/public/icones/`, ni `site/src/data/`.
- [ ] **Step 6 : commit** — « Documente le guide des jobs et construit les brouillons dans les contrôles ».

---

### Task 9 : Publication de l'Astromancien (seconde livraison, après relecture)

À ne commencer que lorsque le propriétaire a relu `/jobs/astromancien/` et son aide-mémoire (en local ou sur l'aperçu de la pull request) et donné ses corrections.

**Files:**
- Modify: `tools/jobs/astromancien.yaml`, et `.kb/game/jobs/astromancien/*.md` si une correction contredit une note

- [ ] **Step 1 : appliquer les corrections** du propriétaire dans la fiche ; reporter dans la note de la base toute correction de fond, avec son étiquette ; `uv run tools/kb_index.py && uv run tools/kb_check.py` → `0 erreur(s)`.
- [ ] **Step 2 : retirer `brouillon: true`**, uniquement sur accord explicite du propriétaire.
- [ ] **Step 3 : vérifier** : `task verify` (sans `JOBS_BROUILLONS`) passe et `test -f site/dist/jobs/astromancien/index.html` réussit ; dans `controles.yml`, l'étape de la tâche 8 reste vraie.
- [ ] **Step 4 : commit** — « Publie le guide de l'Astromancien ». La mise en ligne elle-même (`task deploy` ou le flux de publication) reste une décision du propriétaire.
