# Suivi des montures et mascottes — plan de réalisation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Une page `/collections/` où le joueur coche ses montures et mascottes, voit celles qui sont à sa portée, et lit comment obtenir chacune.

**Architecture:** `tools/cache_jeu.py` télécharge les noms des montures, des mascottes, des lieux et des PNJ. Un module `tools/montures_mascottes.py` lit le catalogue éditorial `tools/collections_catalogue.yaml`, le complète avec les données du jeu et refuse un catalogue incohérent ; `tools/site_data.py` l'appelle et écrit `site/src/data/collections.json`. La page Astro rend le tableau côté serveur ; `site/src/lib/collections.ts` porte les calculs purs (à ma portée, comptes, filtre, tri) que le script de la page applique dans le navigateur.

**Tech Stack:** Python 3 (uv, PyYAML, pytest), Astro statique, TypeScript, `node --test`, Taskfile, XIVAPI v2.

**Spec:** `docs/superpowers/specs/2026-12-30-montures-mascottes-design.md` (à lire en entier avant de commencer).

## Global Constraints

- Paliers, dans cet ordre et avec ces libellés : 1 « En suivant le jeu », 2 « Régulier, seul », 3 « Long ou à plusieurs », 4 « Peu réaliste en une heure par soir », 5 « Payant ou fermé ». Jamais un chiffre seul à l'écran.
- Identifiant de coche : `c:m<id>` (monture), `c:p<id>` (mascotte), `<id>` = identifiant de ligne du jeu.
- Tout nom français affiché (monture, mascotte, quête, lieu, PNJ) vient de `data/cache/`, jamais d'une saisie. Les noms du jeu ne sont pas « corrigés » (minuscules, mots anglais).
- Aucun texte anglais à l'écran, sauf le nom anglais officiel de l'entrée et de la quête, balisé `lang="en"`.
- Une monnaie n'est nommée en français que si une note de la base donne ce nom (gils, PGS, sceaux de compagnie, mémoquartz…). Sinon : « monnaie du peuple », « monnaie de l'activité ».
- Aucune image, icône ou capture de monture ou de mascotte.
- Aucun appel réseau à l'exécution ; la page n'ajoute aucun code Firebase.
- Phrases éditoriales : n'écrire que ce que la note citée confirme ; l'étiquette `fiab` de l'entrée est celle de la note (`O R V M ?`). Une entrée `M` ou `?` est formulée au conditionnel (« d'après la base, à vérifier en jeu »).
- Français pour tout texte visible et tout commentaire ; vocabulaire « vents éthérés », « peuples alliés ».
- Après toute modification de `.kb/` : `uv run tools/kb_index.py && uv run tools/kb_check.py`, qui doit finir sur `0 erreur(s)`.
- `data/` et `site/src/data/` sont absents d'un worktree neuf : lancer `task data` avant tout travail sur le site. Ne jamais lier `node_modules` depuis un autre worktree.
- Ne jamais lancer `task deploy` ni `task regles:deploy` ; ne pas toucher à `PUBLICATION_AUTO`.
- Messages de commit en français, à l'infinitif présent (« Ajoute … »), terminés par la ligne `Co-Authored-By` de la session.

## Review Focus

1. **Nom anglais écrit autrement dans le catalogue** (apostrophe `’`, casse, espace insécable) : accepté s'il correspond après `norm` ; sinon l'erreur cite le nom fautif. Test en tâche 2.
2. **Deux lignes du jeu portent le même nom anglais** : la génération s'arrête et demande un champ `id` dans l'entrée. Test en tâche 2.
3. **Profil jamais réglé** (`regle: false`, niveau 100 par défaut) : « À ma portée » invite à régler le profil au lieu de tout proposer. Contrôle en tâche 5 (point 1) ; la tâche 4 teste qu'une entrée sans exigence n'est jamais proposée.
4. **Rien à proposer** (tout coché, ou rien à portée) : un message, jamais une section vide ni une erreur. Tests en tâches 4 et 5.
5. **Recherche sans accent ni majuscule** (« adamankhelone ») : trouve « Adamankhélone » ; sans résultat, le tableau affiche « Aucune entrée ne correspond. ». Tests en tâches 4 et 5.

---

### Task 1 : Tables du jeu en cache

**Files:**
- Modify: `tools/cache_jeu.py`, `Taskfile.yml` (tâches `cache` et `data`)
- Test: `tools/tests/test_cache_collections.py`

**Interfaces:**
- Produces: `data/cache/montures.json` et `data/cache/mascottes.json` : listes de `{"id": int, "fr": str, "en": str}` ; `data/cache/lieux-noms.json` et `data/cache/pnj-noms.json` : dictionnaires `{nom anglais normalisé: [noms français distincts]}`.
- Produces: `entree_collection(row_id: int, champs: dict) -> dict | None` ; `noms_par_anglais(lignes: list, champ_fr: str, champ_en: str) -> dict[str, list[str]]`.

- [ ] **Step 1 : tests qui échouent**

```python
from cache_jeu import entree_collection, noms_par_anglais

def test_entree_collection():
    assert entree_collection(25, {"Singular@fr": "gros chocobo", "Singular@en": "fat chocobo"}) == \
        {"id": 25, "fr": "gros chocobo", "en": "fat chocobo"}

def test_entree_collection_sans_nom():
    assert entree_collection(3, {"Singular@fr": "", "Singular@en": ""}) is None

def test_noms_par_anglais_regroupe_et_normalise():
    lignes = [{"fields": {"Name@fr": "Thanalan méridional", "Name@en": "Southern Thanalan"}},
              {"fields": {"Name@fr": "Thanalan méridional", "Name@en": "southern thanalan"}},
              {"fields": {"Name@fr": "", "Name@en": "X"}}]
    assert noms_par_anglais(lignes, "Name@fr", "Name@en") == {"southern thanalan": ["Thanalan méridional"]}
```

- [ ] **Step 2 :** `uv run --with pytest pytest tools/tests/test_cache_collections.py -v` → échec à l'import.
- [ ] **Step 3 :** écrire les deux fonctions et `telecharger_collections()` : feuilles `Mount` et `Companion` (`Singular@fr,Singular@en`), `PlaceName` (`Name@fr,Name@en`), `ENpcResident` (`Singular@fr,Singular@en`). Normalisation : `norm` de `tools/guide_perso.py`. Une seconde entre deux feuilles. `main()` l'appelle si `montures.json` manque ou avec `--force`. Mettre à jour la docstring du module.
- [ ] **Step 4 :** `Taskfile.yml` : ajouter `test -f data/cache/montures.json` au `status` de `cache` ; ajouter les quatre fichiers, `tools/montures_mascottes.py` et `tools/collections_catalogue.yaml` aux `sources` de `data`.
- [ ] **Step 5 :** les tests passent ; `python3 tools/cache_jeu.py` affiche quatre lignes `… : N lignes` avec N > 0. Vérifier : `gros chocobo` est dans `montures.json` (id 25), `Carbuncle péridot` dans `mascottes.json` (id 151).
- [ ] **Step 6 :** commit « Télécharge les noms des montures, mascottes, lieux et PNJ ».

### Task 2 : Résolution du catalogue

**Files:**
- Create: `tools/montures_mascottes.py`
- Test: `tools/tests/test_montures_mascottes.py`

**Interfaces:**
- Consumes: les quatre fichiers de la tâche 1 (passés en arguments, pas lus sur disque).
- Produces: `class ErreurCatalogue(Exception)` ; `PALIERS = {1: "En suivant le jeu", …}` ;
  `construire(catalogue: dict, montures: list, mascottes: list, lieux: dict, pnj: dict, quete: Callable[[str], dict | None], note_existe: Callable[[str], bool]) -> tuple[dict, list[str]]` : renvoie `(donnees, avertissements)`.
- `quete(nom_en)` renvoie `{"id", "fr", "en", "niv", "chapitre", "essai", "pnj", "lieu", "x", "y"}` ou `None`.
- Forme de `donnees` :

```json
{"paliers": {"1": "En suivant le jeu"},
 "familles": [{"id": "gold-saucer", "titre": "Au Gold Saucer", "intro": "…", "palier": 2, "note": "game/systemes/montures/gold-saucer.md"}],
 "entrees": [{"id": "c:m25", "type": "monture", "fr": "…", "en": "…", "famille": "gold-saucer", "palier": 2,
              "comment": "…", "fiab": "R", "cout": {"n": 200000, "monnaie": "PGS"}, "marchand": null, "lieu": null,
              "quetes": [], "exigence": {"niv": 15, "ch": 0, "essai": true}, "spoiler": false, "places": null,
              "note": "game/systemes/montures/gold-saucer.md"}]}
```

Règles que les tests fixent :
- `palier` et `comment` : ceux de l'entrée, sinon ceux de la famille ; ni l'un ni l'autre → `ErreurCatalogue`.
- `exigence` : la plus basse (niveau, puis chapitre) des `quete` de l'entrée (chaîne ou liste) ; sinon celle de `ouvre_par` de l'entrée, sinon de la famille ; sinon `None`.
- `lieu_en` et `marchand_en` sont traduits par `lieux` et `pnj`. Absent, ou plusieurs noms français : le champ vaut `None` et un avertissement nomme l'entrée.
- Quête inconnue (`quete` ou `ouvre_par`) : avertissement, pas d'arrêt, comme le catalogue des déblocages.
- `ErreurCatalogue` (message citant l'entrée) : nom anglais introuvable après `norm` ; nom anglais porté par plusieurs lignes sans champ `id` ; entrée en double ; famille inconnue ; palier hors de 1 à 5 ; `fiab` hors de `O R V M ?` ; note absente ; `type` autre que `monture` ou `mascotte`.

- [ ] **Step 1 : tests qui échouent.** Un test par règle ci-dessus, sur un catalogue de deux familles et trois entrées. Valeurs à utiliser : monture id 25 « gros chocobo » / « fat chocobo », mascotte id 151 « Carbuncle péridot » / « Peridot Carbuncle », quête `It Could Happen to You` (niveau 15, chapitre 0, essai vrai). Tests nommés des points 1 et 2 du Review Focus :

```python
def test_nom_anglais_normalise():      # « Fat Chocobo » dans le catalogue → id "c:m25"
def test_nom_anglais_inconnu():        # pytest.raises(ErreurCatalogue, match="Fat Chocobu")
def test_nom_anglais_ambigu():         # deux lignes « Bomb » sans id → ErreurCatalogue, match="id" ; avec id: 2 → accepté
```

- [ ] **Step 2 :** lancer, constater l'échec.
- [ ] **Step 3 :** écrire le module. Pas de lecture de fichier ni de `sys.exit` dedans.
- [ ] **Step 4 :** `uv run --with pytest --with pyyaml pytest tools/tests/test_montures_mascottes.py -v` → tout passe.
- [ ] **Step 5 :** commit « Ajoute la résolution du catalogue des montures et mascottes ».

### Task 3 : Catalogue de départ et génération

**Files:**
- Create: `tools/collections_catalogue.yaml`
- Modify: `tools/site_data.py`, `site/src/lib/site.ts`
- Test: `tools/tests/test_site_data.py`

**Interfaces:**
- Consumes: `construire`, `ErreurCatalogue` (tâche 2).
- Produces: `site/src/data/collections.json` (forme de la tâche 2) ; dans `site.ts` : `export { collections }`, `export type Entree = (typeof collections.entrees)[number]`, `export type Famille`.
- Produces: `montures_des_notes(dossier: Path) -> set[str]` dans `site_data.py` : noms anglais normalisés des lignes de tableau `| **Nom** (*English*) …` des notes de `.kb/game/systemes/montures/`.

- [ ] **Step 1 :** test de `montures_des_notes` sur une note d'essai de deux lignes, dont une avec « (2 places) » après le nom ; attendu `{"company chocobo", "landerwaffe"}`.
- [ ] **Step 2 :** écrire `collections_catalogue.yaml` : en-tête de commentaire décrivant chaque champ (comme `site_catalogue.yaml`), toutes les familles de la spec avec `palier` par défaut selon `.kb/game/systemes/montures/realistes.md`, `comment` par défaut, `note` et `ouvre_par` quand une quête ouvre l'activité (nom lu dans la note carrefour de l'activité ; sinon omis). Entrées de cette tâche : les 22 montures de `epopee-et-quetes.md`, avec `spoiler: true` pour celles que la note marque SPOILER.
- [ ] **Step 3 :** dans `site_data.py`, charger les quatre caches et le catalogue, appeler `construire` avec `quete` bâtie sur `par_en`, `fiche` et `champs_lieu` existants ; `ErreurCatalogue` → `sys.exit` avec le message ; avertissements ajoutés à `avert` ; un avertissement « collections : N montures de la base absentes du catalogue » si `montures_des_notes` en trouve ; `ecrire("collections.json", …)`.
- [ ] **Step 4 :** `uv run tools/site_data.py` : `collections.json` écrit, 22 entrées, aucune erreur ; l'avertissement d'absentes est attendu à ce stade.
- [ ] **Step 5 :** exporter depuis `site.ts` ; `task test` passe.
- [ ] **Step 6 :** commit « Génère les données des montures et mascottes ».

### Task 4 : Calculs de la page

**Files:**
- Create: `site/src/lib/collections.ts`
- Test: `site/tests/collections.test.ts`

**Interfaces:**
- Ne pas importer `profil.ts` (il touche `window` au chargement) : la portée est passée en fonction.
- Produces:

```ts
export type Exigence = { niv: number; ch: number; essai: boolean };
export type Entree = { id: string; type: 'monture' | 'mascotte'; fr: string; en: string; famille: string; palier: number;
  cout: { n: number; monnaie: string } | null; exigence: Exigence | null; spoiler: boolean };
export type Type = 'tous' | 'monture' | 'mascotte';
export type Filtre = { texte: string; manquantes: boolean; type: Type; famille: string; seul: boolean };
export function sansAccent(s: string): string;
export function aProposer(entrees: Entree[], faits: Set<string>, portee: (e: Exigence) => boolean, type: Type, max?: number): Entree[];
export function comptes(entrees: Entree[], faits: Set<string>, type: Type): Map<string, { fait: number; total: number }>;
export function prochaine(entrees: Entree[], faits: Set<string>, portee: (e: Exigence) => boolean, famille: string, type: Type): Entree | null;
export function filtrer(entrees: Entree[], f: Filtre, faits: Set<string>): Entree[];
export function trier(entrees: Entree[], cle: 'palier' | 'nom' | 'famille'): Entree[];
export function masquee(e: Entree, chapitre: number): boolean;
export function prix(c: { n: number; monnaie: string }): string;
```

Règles que les tests fixent :
- `aProposer` : non cochée, palier 1 ou 2, `exigence` non nulle et à portée ; tri par palier, puis coût (sans coût = 0), puis nom français (`localeCompare` `'fr'`) ; au plus `max` (défaut 10).
- `prochaine` : la moins chère des manquantes à portée de la famille ; sans exigence connue, jamais.
- `filtrer` : `texte` cherché dans `fr` et `en` par `sansAccent` ; `seul` = palier 1 à 3 ; `famille` vide = toutes.
- `masquee` : `spoiler` et (`exigence` nulle ou `exigence.ch > chapitre`).
- `prix` : `prix({ n: 200000, monnaie: 'PGS' }) === '200 000 PGS'` (espace insécable fine acceptée : comparer après remplacement des espaces).
- Le script de la page (tâche 5), pas cette bibliothèque, décide de l'invitation quand le profil n'est pas réglé ; le test du point 3 du Review Focus est ici : `aProposer(…, () => true, …)` ne renvoie jamais une entrée d'exigence nulle, et la tâche 5 teste l'invitation.

- [ ] **Step 1 :** tests qui échouent, un par règle, plus : `aProposer` renvoie `[]` quand tout est coché ; `filtrer` avec `texte: 'adamankhelone'` trouve « Adamankhélone » ; `filtrer` sans correspondance renvoie `[]`.
- [ ] **Step 2 :** `node --test site/tests/collections.test.ts` → échec.
- [ ] **Step 3 :** écrire le module.
- [ ] **Step 4 :** `task test:site` → tout passe.
- [ ] **Step 5 :** commit « Ajoute les calculs de la page des collections ».

### Task 5 : Page `/collections/`

**Files:**
- Create: `site/src/pages/collections.astro`
- Modify: `site/src/layouts/Base.astro` (entrée `{ id: 'collections', href: 'collections/', libelle: 'Collections' }` après `vol` dans `NAV`)

**Interfaces:**
- Consumes: `collections`, `Entree`, `Famille`, `u`, `coords` de `site.ts` ; les fonctions de la tâche 4 ; `lireProfil`, `lireFaits`, `aPortee`, `EVT_PROFIL`, `EVT_FAIT` de `profil.ts` ; composant `Quete.astro` ; les cases `input[data-fait]` gérées par `Base.astro`.

Décisions :
- `<Base titre="Montures et mascottes" page="collections" description="…">`, en-tête `surtitre` « Collections », `h1` « Montures et mascottes ».
- Le tableau est rendu côté serveur : une ligne par entrée, avec `data-id`, `data-type`, `data-famille`, `data-palier`, et une case `input[data-fait]`. Colonnes : case, nom (français, anglais en `lang="en"`), type, comment (phrase, coût par `prix`, marchand et lieu, quête par `Quete compacte`, étiquette `fiab` avec la classe `fiab` existante), palier (libellé).
- En tête : trois compteurs (montures obtenues, mascottes obtenues, à ma portée), remplis par le script.
- Au-dessus du tableau : champ de recherche (`type="search"`, libellé « Rechercher une monture ou une mascotte »), bascule « Manquantes seulement », liste « Activité » (toutes les familles), bascule « Seul et sans argent réel », liste « Trier par » (palier, nom, activité ; palier par défaut). Un `role="status"` annonce « N entrées » ou « Aucune entrée ne correspond. ». Le script masque les lignes par l'attribut `hidden` et réordonne les `tr`.
- Les cartes d'activité sont rendues côté serveur (titre, total, jauge vide) ; le script remplit obtenues, jauge et « prochaine ». Les familles de palier par défaut 4 ou 5 vont dans un `<details>` « En groupe, payant ou fermé ».
- « À ma portée » est rempli par le script, en clonant le contenu des lignes du tableau ; les cases clonées portent le même `data-fait` (pas d'attribut `id` dupliqué). Dix lignes, bouton « En voir plus » par tranches de dix.
- Sans JavaScript : le tableau entier reste lisible ; « À ma portée » dit « Activez JavaScript pour voir ce qui est à votre portée. ».
- Profil non réglé : « À ma portée » affiche « Réglez votre niveau et votre avancée dans l'épopée pour voir ce qui est à votre portée. » avec le lien de réglage que les autres pages utilisent.
- Rien à proposer : « Rien de plus à votre portée pour l'instant. Regardez les activités ci-dessous. ».
- Clic sur une carte : règle le filtre `famille`, fait défiler jusqu'au tableau, déplace le focus sur son titre.
- Interrupteur Montures / Mascottes / Les deux : boutons radio ; choix gardé dans `localStorage` sous `ff14g:collections-type` (local, non synchronisé).
- Entrée masquée (`masquee`) : nom remplacé par « Monture de l'épopée (nom masqué) » et bouton « Afficher le nom » ; elle ne sort pas de la recherche par son nom tant qu'elle est masquée.
- Sous 700 px : chaque ligne devient un bloc empilé (`display: block` sur `tr` et `td`, libellé de colonne par `data-libelle`), sans défilement horizontal.
- Légende sous le titre : sens des paliers, « avis du site » avec l'étiquette `M`. Pied de page : « Cette sélection n'est pas le catalogue complet du jeu. » et lien vers `a-propos/`.
- Styles dans le `<style>` de la page, avec les variables de `global.css` ; reprendre `.zone-jauge`, `.etat`, `.coords`, `.encadre`, `.bascule` existants plutôt que d'en créer.

- [ ] **Step 1 :** `task data`, puis écrire la page et l'entrée de navigation.
- [ ] **Step 2 :** `task build` → construction sans erreur ; `grep -c 'data-fait="c:m' site/dist/collections/index.html` = 22.
- [ ] **Step 3 :** `grep -ril firebase site/dist/collections/` ne trouve rien de plus que sur `site/dist/vol/` (comparer les deux listes).
- [ ] **Step 4 : contrôle dans le navigateur** (`task dev`, Chrome sans écran si besoin), à 1280 px puis 375 px, thème sombre puis clair. Vérifier et noter chaque point :
  1. profil non réglé → invitation ; profil réglé niveau 30, épopée non commencée → la Licorne proposée, pas le Chocobo noir ;
  2. cocher la Licorne en haut → cochée dans le tableau, compteur et carte « Épopée et quêtes » à jour, la ligne quitte « À ma portée » ;
  3. tout cocher → message « Rien de plus à votre portée » ;
  4. recherche « licorne » sans majuscule → une ligne ; « zzz » → « Aucune entrée ne correspond. » ;
  5. clic sur une carte → tableau filtré ;
  6. une monture SPOILER est masquée au chapitre 0 et se révèle au bouton ;
  7. à 375 px, `document.documentElement.scrollWidth <= innerWidth` ;
  8. console sans erreur ; aucune requête réseau hors du site (onglet réseau).
- [ ] **Step 5 :** commit « Ajoute la page des montures et mascottes ».

### Task 6 : Montures des paliers 1 à 3

**Files:**
- Modify: `tools/collections_catalogue.yaml`

Notes à couvrir, une entrée par ligne de tableau : `premier-chocobo`, `quetes-tribales`, `aventures-imaginaires`, `gold-saucer`, `felicite-insulaire`, `artisanat-recolte-assignats`, `hauts-faits`, `chasse`, `cartes-aux-tresors`, `donjons-et-donjons-sans-fond`, `aleas-et-gemmes-bicolores`, `jcj`, `plusieurs-places` (champ `places` seulement, pas de doublon).

Règles de rédaction, en plus des Global Constraints :
- `comment` : une phrase, au plus 140 caractères, qui dit quoi faire et où (« S'achète auprès du marchand des Sylphes, une fois le rang 4 atteint. »). Pas de nom de PNJ ni de lieu dans la phrase : ils vont dans `marchand_en` et `lieu_en`, traduits par la génération.
- `cout` : nombre et monnaie quand la note les donne.
- `palier` propre à l'entrée quand elle s'écarte de sa famille (Fenrir à 1 000 000 PGS : 3 ; un haut fait de centaines de tâches : 4). Chaque écart est un avis `M`.
- `ouvre_par` par peuple allié : la quête qui ouvre ses quêtes, lue dans `.kb/game/systemes/quetes-tribales/` ; absente de la base → omise (l'entrée ne sera jamais proposée) et listée dans le message de commit.
- Une ligne de note marquée `[?]` ou « non obtenable » : `fiab: "?"`, ou famille `fermees`.

- [ ] **Step 1 :** saisir les entrées, note par note ; `uv run tools/site_data.py` après chaque note, sans erreur.
- [ ] **Step 2 :** traiter chaque avertissement de lieu ou de PNJ non traduit : corriger le nom anglais d'après la note, sinon retirer le champ.
- [ ] **Step 3 : relecture séparée.** Un relecteur qui n'a pas saisi compare chaque entrée à la ligne de sa note : nom, coût, rang, palier, étiquette. Corriger tout écart.
- [ ] **Step 4 :** `task build`, puis contrôle visuel du tableau filtré sur trois familles.
- [ ] **Step 5 :** commit « Ajoute les montures accessibles au catalogue des collections ».

### Task 7 : Montures des paliers 4 et 5, et mascottes faciles

**Files:**
- Modify: `tools/collections_catalogue.yaml`

- Montures : `defis-extremes*` (quatre notes), `raids-sadiques`, `eureka-bozja-occult-crescent`, `evenements-saisonniers`, `station-mog`, `parrainage-et-collector`, `gil-et-divers`. Pas de `comment` propre : celui de la famille, plus `cout` quand la note donne un prix en gils. Événements : palier 5, `comment` de famille « Lors de l'événement saisonnier, s'il revient. ».
- Mascottes : chaque mascotte nommée dans `.kb/game/systemes/mascottes/ou-en-obtenir-facilement.md`, avec `comment`, `cout`, `quete` ou `ouvre_par`, palier 1 ou 2 entrée par entrée. Les lignes que la note marque `[?]` (mini-jeu d'Idyllée) portent `fiab: "?"`.

- [ ] **Step 1 :** saisir ; `uv run tools/site_data.py` sans erreur et **sans** l'avertissement « montures de la base absentes du catalogue ».
- [ ] **Step 2 :** relecture séparée, comme en tâche 6.
- [ ] **Step 3 :** `task build` ; le nombre d'entrées de `collections.json` est noté dans le message de commit.
- [ ] **Step 4 :** commit « Complète le catalogue des collections ».

### Task 8 : Documentation et contrôle complet

**Files:**
- Modify: `CLAUDE.md`, `site/README.md`, `site/src/compte/pages/confidentialite.astro`, `site/src/pages/a-propos.astro`, `site/src/pages/index.astro`

- [ ] **Step 1 :** ajouter « collections » à la liste des pages qui se servent des coches, partout où elle figure (`CLAUDE.md`, `site/README.md` lignes sur le compte, page Confidentialité). Dans `CLAUDE.md` : `tools/collections_catalogue.yaml` dans le tableau d'organisation, et la page dans la description de `site/`.
- [ ] **Step 2 :** `a-propos.astro` : un paragraphe sur l'origine des données de collection (noms : données du jeu ; obtention : base du site, sources tierces ; paliers : avis du site) et sur la sélection.
- [ ] **Step 3 :** `index.astro` : un lien vers la page, à côté de celui du vol, dans le même style.
- [ ] **Step 4 :** `task verify` → tout vert, y compris le contrôle « pas de code Firebase sans configuration ».
- [ ] **Step 5 :** refaire les points 1, 2, 4 et 7 du contrôle de la tâche 5 sur le catalogue complet ; le tableau complet reste fluide à la frappe dans la recherche.
- [ ] **Step 6 :** chercher dans le diff de la branche `TODO`, `FIXME`, `test.skip`, `.only` : aucun.
- [ ] **Step 7 :** commit « Documente la page des montures et mascottes ».
