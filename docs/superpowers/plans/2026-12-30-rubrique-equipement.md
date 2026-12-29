# Rubrique « Équipement », lot 1 (socle et tank) — plan de réalisation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**But :** mettre en ligne, en brouillon, la rubrique `/equipement/` en trois temps, avec le rôle de tank complet.

**Architecture :** la base reçoit d'abord les faits. Un fichier éditorial `tools/equipement.yaml` cite ces notes ; `tools/equipement.py` le valide, calcule les tables à la construction et `tools/site_data.py` écrit `site/src/data/equipement.json`. Les pages Astro lisent ce JSON ; le navigateur ne fait que lire des tables, par des fonctions pures de `site/src/lib/equipement.ts`.

**Outils :** Python (uv, pytest, pyyaml), Astro 7, TypeScript, `node --test`, Taskfile.

**Conception :** `docs/superpowers/specs/2026-12-30-rubrique-equipement-design.md` (à lire en entier, annexe « Relevés du 2026-12-30 » comprise). Maquette : `docs/superpowers/specs/2026-12-30-rubrique-equipement-maquette.dc.html`. En cas d'écart, la conception l'emporte.

## Contraintes globales

- Travailler dans la copie `.claude/worktrees/rubrique-equipement`, branche `rubrique-equipement`. Lancer `git status --short --branch` seul avant tout commit. Ne rien pousser, ne jamais lancer `task deploy`.
- `site/src/data/` est généré et ignoré par git : ne pas l'éditer, ne pas le commiter. Dans cette copie neuve, lancer `task build` une fois avant les contrôles du site. Ne pas lier `node_modules` depuis un autre dossier.
- Toute phrase de la rubrique doit exister dans une note de `.kb/` avec son étiquette. Jamais de `[M]` ni de `[?]` présenté comme un fait.
- Aucun nom français inventé : statistiques, matérias, repas et actions se lisent dans les données du jeu (XIVAPI v2, `language=fr`, voir `.kb/api/donnees/xivapi/carrefour.md`).
- Aucun appel réseau ajouté au site, aucune icône, capture ou police de Square Enix.
- Mots interdits sans traduction dans les pages : « GCD », « BiS », « overmeld », « cap ». Dire « délai entre deux actions », « palier », « plafond », « sertissage avancé ».
- Français avec accents ; noms d'actions en français officiel suivis de l'anglais.
- Après toute modification de la base : `uv run tools/kb_index.py && uv run tools/kb_check.py`, qui doit finir sur `0 erreur(s)`. Suivre `.kb/CONVENTIONS.md`.
- Le rôle de tank reste `brouillon: true` : seul le propriétaire lève le drapeau.
- Messages de commit en français, à l'indicatif, terminés par `Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>`.

## Points de vigilance

Cas que la conception implique et qu'un joueur rencontrera ; chacun a son test dans la tâche indiquée.

1. **Niveau d'objet saisi vide, non numérique ou hors de 690 à 800** : l'échelle s'affiche entière, sans marche mise en avant, sans erreur (tâche 7).
2. **`localStorage` indisponible** (navigation privée stricte) : la saisie vaut pour la page, rien ne casse (tâche 7).
3. **JavaScript désactivé** : les trois temps sont empilés et lisibles, l'escalier est un tableau, la jauge trois cas figés (tâche 8).
4. **Date du jour après `perime_apres`** : bandeau en tête de page, et alerte à la construction (tâches 6 et 7).
5. **Recoupement des seuils non fait ou échoué** : aucun nombre de points de vivacité dans le JSON ni dans la page (tâches 2, 5 et 8).

---

### Tâche 1 : la base d'abord

**Fichiers :**
- Créer : `sources/game/equipement.md`
- Créer : `.kb/game/roles/notions-de-combat/marches-de-statistiques.md`, `.kb/game/systemes/materias/plafond-par-piece.md`, `.kb/game/roles/tank/statistiques.md`
- Modifier : `.kb/game/roles/notions-de-combat/statistiques.md`, `.kb/game/jobs/{paladin,guerrier,chevalier-noir,pistosabreur}/statistiques-materias.md`, `.kb/game/glossaire/lexique/equipement-et-statistiques.md`, les carrefours qui doivent lier les nouvelles notes

**Produit :** les identifiants `game.roles.notions-de-combat.marches-de-statistiques`, `game.systemes.materias.plafond-par-piece`, `game.roles.tank.statistiques`, que la tâche 5 cite.

- [ ] **Étape 1 : relire chaque page de l'annexe « Relevés du 2026-12-30 »** (The Balance pour les quatre tanks, Allagan Studies, Console Games Wiki `Materia` et `Attributes`) et consigner dans `sources/game/equipement.md` ce qui est lu, avec adresse, patch affiché et date de lecture. Une page illisible est notée comme telle ; son contenu n'est pas repris.
- [ ] **Étape 2 : écrire les trois notes nouvelles.** Une idée par note, en-tête YAML complet, `perime_apres: 2027-02-19` pour ce qui dépend des valeurs de la 7.x.
  - `marches-de-statistiques` : le jeu arrondit vers le bas ; une marche de critique tous les 13 ou 14 points ; les formules sont de la communauté et non revérifiées pour Dawntrail par leur auteur. Les seuils de vivacité n'y entrent qu'après la tâche 2.
  - `plafond-par-piece` : maximum par statistique et par pièce, valeur en rouge dans la fenêtre de sertissage, matérias XI à +18 et XII à +54.
  - `roles/tank/statistiques` : ce que les notes du Paladin, du Guerrier et du Chevalier noir ont en commun (Critique, Coup direct, Détermination, Ténacité rarement), la Vivacité à part, liens vers les quatre notes de job.
- [ ] **Étape 3 : compléter les notes existantes.** `statistiques.md` : remplacer le tableau `[M]` par les effets sourcés (critique : chances et force ; coup direct : bonus fixe de 25 % ; ténacité réservée au tank). Notes des quatre tanks : ajouter une section « Palier de vitesse » avec les valeurs de l'annexe, étiquetées `[R]`, patch et date du guide. Pistosabreur : l'ordre reste `[?]`. Lexique : « palier de vitesse », « plafond », « marche », avec l'anglais.
- [ ] **Étape 4 : vérifier.** `uv run tools/kb_index.py && uv run tools/kb_check.py` → `0 erreur(s)`. `uv run tools/kb_search.py "palier de vitesse"` renvoie les notes des tanks.
- [ ] **Étape 5 : commit** (`sources/`, `.kb/`).

### Tâche 2 : recouper les seuils de vivacité (point d'arrêt)

**Fichiers :** modifier `sources/game/equipement.md`, `.kb/game/roles/notions-de-combat/marches-de-statistiques.md`.

**Produit :** la décision `recoupe: true` ou `false`, que la tâche 5 inscrit dans `tools/equipement.yaml`.

- [ ] **Étape 1 :** dans le navigateur, ouvrir xivgear.app, composer un équipement de tank de niveau 100 et faire varier la vivacité (matérias) pour lire le délai affiché à au moins trois valeurs encadrant des seuils calculés : 441 et 442 (2,50 → 2,49 s), 697 et 698 (2,47 → 2,46 s), 783 et 784 (2,46 → 2,45 s). Ne créer aucun compte, ne rien enregistrer sur le site.
- [ ] **Étape 2 :** consigner les valeurs lues et la date dans `sources/game/equipement.md`. Trancher le cas du guide du Guerrier (« 532 pour 2,47 s » ; le calcul donne 2,48 s).
- [ ] **Étape 3 :** si les lectures confirment le calcul, écrire les dix seuils dans la note `marches-de-statistiques`, étiquetés `[V]`. Sinon, n'écrire aucun seuil et noter l'écart `[?]`.
- [ ] **Étape 4 :** `kb_index` et `kb_check` → `0 erreur(s)`. Commit.
- [ ] **Étape 5 : s'arrêter et rendre compte au propriétaire** du résultat avant de poursuivre.

### Tâche 3 : les calculs

**Fichiers :**
- Créer : `tools/equipement.py`
- Test : `tools/tests/test_equipement.py`

**Produit :**
- `marches_vivacite(sub: int = 420, div: int = 2780, base_ms: int = 2500, plus_lent: float = 2.50, plus_rapide: float = 2.40) -> list[dict]` : une entrée `{"delai": float, "seuil": int}` par centième, du plus lent au plus rapide ; `seuil` est le premier nombre de points qui donne ce délai.
- `effet_points(stat: str, points: int = 54, sub: int = 420, div: int = 2780) -> tuple[float, float]` : écart minimal et maximal, en points de pourcentage, pour `stat` parmi `critique`, `coup-direct`, `determination`, `tenacite`.

- [ ] **Étape 1 : écrire les tests qui échouent.**

```python
def test_marches_vivacite():
    m = marches_vivacite()
    assert [x["delai"] for x in m] == [2.5, 2.49, 2.48, 2.47, 2.46, 2.45, 2.44, 2.43, 2.42, 2.41, 2.4]
    assert [x["seuil"] for x in m] == [420, 442, 527, 613, 698, 784, 870, 955, 1041, 1126, 1212]

def test_effet_de_54_points():
    assert effet_points("critique") == (0.3, 0.4)
    assert effet_points("coup-direct") == (1.0, 1.1)
    assert effet_points("determination") == (0.2, 0.3)
    assert effet_points("tenacite") == (0.1, 0.2)

def test_statistique_inconnue():
    with pytest.raises(ValueError):
        effet_points("vivacite")
```

- [ ] **Étape 2 :** `task test` → échec, `equipement` introuvable.
- [ ] **Étape 3 : écrire les deux fonctions.** Formules de l'annexe de la conception, en arithmétique entière. Délai : `f = 1000 + 130 * (v - sub) // div`, puis `((2000 - f) * base_ms // 1000) // 10 / 100`. Effet : nombre de marches gagnées, entre `⌊k × points / div⌋` et ce nombre plus un, avec `k` = 200, 550, 130, 100, chaque marche valant 0,1 point.
- [ ] **Étape 4 :** `task test` → tout passe.
- [ ] **Étape 5 : commit.**

### Tâche 4 : les noms français dans le cache

**Fichiers :**
- Modifier : `tools/cache_jeu.py`
- Test : `tools/tests/test_cache_equipement.py` (même forme que `tools/tests/test_cache_actions.py`)

**Produit :** `data/cache/parametres.json` (liste de `{"id": int, "fr": str, "en": str}`, les statistiques du jeu) et `data/cache/objets-equipement.json` (même forme, les matérias et les repas).

- [ ] **Étape 1 :** lire `.kb/api/donnees/xivapi/` pour choisir les feuilles et les champs (`BaseParam`, `Item` filtré par catégorie). Si la base ne répond pas, le dire et consulter la documentation de XIVAPI v2.
- [ ] **Étape 2 : test qui échoue** : deux fonctions pures, `entree_parametre(ligne) -> dict | None` et `entree_objet(ligne) -> dict | None`, testées sur des lignes factices ; une ligne sans nom français rend `None`.
- [ ] **Étape 3 :** les écrire, et `telecharger_equipement()` appelée par `main()` quand `parametres.json` manque ou avec `--force`. Une requête par seconde, comme le reste du fichier.
- [ ] **Étape 4 :** `task test` passe ; `python3 tools/cache_jeu.py` crée les deux fichiers ; y retrouver « Critique », la matéria de critique de grade XII et les deux repas cités par les guides (*Caramel Popcorn*, *Popoto Potage*). Reporter leurs noms français dans les notes des tanks, étiquetés `[O]`, puis `kb_index` et `kb_check`.
- [ ] **Étape 5 : commit** (pas `data/`, ignoré par git).

### Tâche 5 : le fichier éditorial et sa validation

**Fichiers :**
- Créer : `tools/equipement.yaml`
- Modifier : `tools/equipement.py`
- Test : `tools/tests/test_equipement.py`

**Utilise :** `marches_vivacite`, `effet_points` (tâche 3) ; les caches de la tâche 4 ; les notes des tâches 1 et 2.

**Produit :**
- `class ErreurEquipement(Exception)`
- `charger(chemin: Path) -> dict`
- `construire(contenu: dict, kb: Path, parametres: list[dict], objets: list[dict], brouillons: bool = False) -> dict` : le contenu de `equipement.json`, de la forme

```json
{"perime_apres": "2027-02-19",
 "echelle": [{"id": "mathematics", "titre": "…", "texte": "…", "min": 750, "facultatif": false}],
 "essentiels": {"mathematics": {"titre": "…", "texte": "…"}},
 "vivacite": {"recoupe": true, "marches": [{"delai": 2.5, "seuil": 420}]},
 "materia": {"nom": "…", "points": 54, "effets": [{"stat": "critique", "nom": "Critique", "min": 0.3, "max": 0.4, "texte": "…"}]},
 "roles": {"tank": {"titre": "Tank", "essentiel": {"comprendre": {"titre": "…", "texte": "…"}, "regler": {"titre": "…", "texte": "…"}},
   "ordre": [{"nom": "Critique", "rang": "1 · en premier", "texte": "…", "a_part": false}],
   "jobs": [{"id": "paladin", "nom": "Paladin", "etiquette": "tierce", "ordre_du_role": false,
             "ordre": [{"nom": "Critique", "note": "…"}], "ordre_note": "…",
             "paliers": [2.5], "points": "…", "pourquoi": "…", "source": "…"}],
   "jauge": [{"nom": "Critique", "base": 270, "max": 300}],
   "geste": [{"titre": "…", "texte": "…", "facultatif": false}],
   "plus_loin": [{"titre": "…", "texte": "…"}]}}}
```

  `etiquette` vaut `officielle`, `tierce` ou `a-relire`. Sans recoupement, `vivacite` vaut `{"recoupe": false, "marches": [{"delai": 2.5}, …]}` (pas de `seuil`) et aucun champ `points` de job ne contient de nombre de points.

**Règles de validation** (chacune lève `ErreurEquipement` avec le chemin de l'entrée fautive) :
- toute entrée porteuse d'une affirmation (marche de l'échelle, carte d'ordre, champ `ordre` ou `paliers` d'un job, étape du geste) a un champ `source: {note: <id>, extrait: "<texte>"}` ;
- la note existe sous `kb` ;
- `extrait` figure dans la note, dans un paragraphe ou une ligne de liste qui porte `[O]`, `[R]` ou `[V]` ; sinon l'entrée doit porter `a_relire: true`. Un job dont l'ordre est `a_relire` reçoit l'ordre du rôle, `ordre_du_role: true` et `etiquette: a-relire` ;
- tout nom de statistique existe dans `parametres`, tout nom de matéria ou de repas dans `objets` ;
- un rôle `brouillon: true` est absent du résultat quand `brouillons` est faux ;
- `perime_apres` du résultat est la plus petite date `perime_apres` des notes citées.

- [ ] **Étape 1 : tests qui échouent**, un par règle, sur un contenu minimal construit dans le test et une base factice écrite dans `tmp_path` : `test_refuse_entree_sans_source`, `test_refuse_note_inconnue`, `test_refuse_extrait_non_fiable`, `test_job_a_relire_prend_l_ordre_du_role`, `test_refuse_nom_absent_du_jeu`, `test_role_en_brouillon_absent`, `test_perime_apres_est_la_date_la_plus_proche`, `test_sans_recoupement_aucun_seuil` (avec `recoupe: false`, aucune entrée de `marches` n'a de clé `seuil`).
- [ ] **Étape 2 :** `task test` → échecs attendus.
- [ ] **Étape 3 : écrire `charger` et `construire`.**
- [ ] **Étape 4 : écrire `tools/equipement.yaml`** pour l'échelle et le tank, textes repris de la maquette et corrigés selon la conception : seuils de l'échelle 750 et 780 ; « notre conseil » pour les marches facultatives ; coup direct « +1,0 à 1,1 % » ; fiche du Chevalier noir sans équivalent en matérias ; Pistosabreur avec `a_relire: true` sur son ordre ; jauge marquée comme illustration ; `recoupe` selon la tâche 2 ; `brouillon: true` sur le tank.
- [ ] **Étape 5 :** `task test` passe, et un test `test_fichier_reel_se_construit` charge le vrai fichier contre la vraie base (sauté proprement si `data/cache` est absent). Commit.

### Tâche 6 : brancher la génération

**Fichiers :** modifier `tools/site_data.py`, `Taskfile.yml`, `site/src/lib/site.ts` ; test dans `tools/tests/test_site_data.py`.

**Produit :** `site/src/data/equipement.json` ; `export { equipement }` et `export const EQUIPEMENT_BROUILLONS: boolean` dans `site/src/lib/site.ts`.

- [ ] **Étape 1 : test qui échoue** : `alerte_peremption(perime_apres: str, aujourd_hui: date) -> str | None` rend `None` le 2027-02-19 et un message qui contient la date le 2027-02-20.
- [ ] **Étape 2 :** l'écrire dans `tools/equipement.py`. Dans `site_data.py`, charger les deux caches, appeler `construire(…, brouillons=os.environ.get("EQUIPEMENT_BROUILLONS") == "1")`, sortir avec `sys.exit` sur `ErreurEquipement` (comme pour `ErreurFiche`), afficher l'alerte, écrire `equipement.json`.
- [ ] **Étape 3 :** ajouter `tools/equipement.py`, `tools/equipement.yaml` et les deux caches aux `sources` de la tâche `data` du `Taskfile.yml`, et les deux caches à ce que `task cache` vérifie.
- [ ] **Étape 4 :** `task test` passe. `EQUIPEMENT_BROUILLONS=1 task data:force` écrit un `equipement.json` avec `roles.tank` ; sans la variable, `roles` est vide. Commit.

### Tâche 7 : les fonctions du navigateur

**Fichiers :**
- Créer : `site/src/lib/equipement.ts`
- Test : `site/tests/equipement.test.ts`

**Produit** (fonctions pures, sans accès au DOM ; le stockage est passé en paramètre, comme dans `site/src/lib/coches.ts`) :
- `export const CLE_EQUIPEMENT = 'ff14g:equipement'`
- `lireIl(stockage: Stockage): number | null` et `ecrireIl(stockage: Stockage, valeur: unknown): number | null` : entier de 690 à 800, sinon `null` (et la clé est retirée)
- `marcheEchelle(il: number | null, echelle: { min?: number }[]): number | null` : indice de la prochaine marche
- `marcheVivacite(marches: { delai: number; seuil?: number }[], vivacite: number): { rang: number; delai: number; manque: number | null }`
- `actionsEnCinqMinutes(delai: number): number` : `Math.floor(300 / delai)`
- `materiasPour(points: number, parMateria: number): number` : arrondi supérieur, 0 pour 0
- `partMateria(base: number, max: number, points: number): { gagne: number; perdu: number }`
- `estPerime(perimeApres: string, aujourdHui: Date): boolean`

- [ ] **Étape 1 : tests qui échouent.**

```ts
const echelle = [{}, { min: 750 }, { min: 780 }, {}, {}];
assert.equal(marcheEchelle(742, echelle), 1);
assert.equal(marcheEchelle(750, echelle), 2);
assert.equal(marcheEchelle(779, echelle), 2);
assert.equal(marcheEchelle(780, echelle), 3);
assert.equal(marcheEchelle(null, echelle), null);

for (const v of ['', 'abc', 689, 801, null]) assert.equal(ecrireIl(memoire(), v), null);
assert.equal(ecrireIl(memoire(), '742'), 742);
assert.equal(lireIl(stockageQuiEchoue()), null);          // getItem lève : pas d'exception
assert.equal(ecrireIl(stockageQuiEchoue(), 742), 742);    // setItem lève : la valeur vaut pour la page

const m = [{ delai: 2.5, seuil: 420 }, { delai: 2.49, seuil: 442 }, { delai: 2.48, seuil: 527 }];
assert.deepEqual(marcheVivacite(m, 420), { rang: 0, delai: 2.5, manque: 22 });
assert.deepEqual(marcheVivacite(m, 300), { rang: 0, delai: 2.5, manque: 142 });
assert.deepEqual(marcheVivacite(m, 9999), { rang: 2, delai: 2.48, manque: null });

assert.equal(actionsEnCinqMinutes(2.5), 120);
assert.equal(actionsEnCinqMinutes(2.46), 121);
assert.equal(materiasPour(86, 54), 2);
assert.equal(materiasPour(0, 54), 0);
assert.deepEqual(partMateria(270, 300, 54), { gagne: 30, perdu: 24 });
assert.deepEqual(partMateria(0, 300, 54), { gagne: 54, perdu: 0 });
assert.deepEqual(partMateria(300, 300, 54), { gagne: 0, perdu: 54 });

assert.equal(estPerime('2027-02-19', new Date('2027-02-19T12:00:00')), false);
assert.equal(estPerime('2027-02-19', new Date('2027-02-20T00:30:00')), true);
```

- [ ] **Étape 2 :** `task test:site` → échec, module introuvable.
- [ ] **Étape 3 :** écrire le module.
- [ ] **Étape 4 :** `task test:site` passe. Commit.

### Tâche 8 : les pages et les trois images

**Fichiers :**
- Créer : `site/src/pages/equipement/index.astro`, `site/src/pages/equipement/[role].astro`
- Créer : `site/src/components/equipement/Echelle.astro`, `Escalier.astro`, `Jauge.astro`, `FicheJob.astro`
- Modifier : `site/src/layouts/Base.astro` (entrée « Équipement » entre « Jobs » et « Vol », `id: 'equipement'`), `site/src/pages/jobs/[job].astro` (lien vers `/equipement/<role>/#comprendre` quand le rôle est publié), `site/src/styles/global.css` seulement si un style manque

**Utilise :** `equipement` et `EQUIPEMENT_BROUILLONS` (tâche 6), toutes les fonctions de la tâche 7.

- [ ] **Étape 1 : `index.astro`.** En-tête, temps 1 complet (champ de niveau d'objet, bloc « L'essentiel », échelle, bandeau Evercold), puis les rôles publiés en liens. Sans rôle publié, la page ne propose que le temps 1.
- [ ] **Étape 2 : `[role].astro`.** `getStaticPaths` sur les rôles de `equipement.roles`. Sélecteur de rôle, trois sections `#viser`, `#comprendre`, `#regler` dans l'ordre de la conception. Le sélecteur de job et celui de la jauge sont des groupes de boutons `aria-pressed`.
- [ ] **Étape 3 : les composants.** Chaque image a son équivalent texte. `Escalier` rend un tableau des marches (délai, et seuil s'il existe) que le script remplace par l'image manipulable ; `Jauge` rend les trois cas figés ; `FicheJob` rend toutes les fiches, le script n'en montre qu'une. Sans `seuil` dans les données, l'escalier n'a ni curseur chiffré ni points manquants : seulement les délais et les paliers conseillés.
- [ ] **Étape 4 : le script de page.** Onglets (un temps visible, bouton « suite »), ancre honorée à l'arrivée, saisie du niveau d'objet par `lireIl` / `ecrireIl`, bandeau de péremption par `estPerime`, équivalent en matérias compté depuis la valeur du curseur. Tout passe par `site/src/lib/equipement.ts` ; aucune formule dans la page.
- [ ] **Étape 5 : construire et contrôler.** `EQUIPEMENT_BROUILLONS=1 task build` réussit. Puis :
  - `grep -rIwE "GCD|BiS|overmeld|cap" site/dist/equipement` ne renvoie rien ;
  - `grep -rIl "firebase" site/dist/equipement` ne renvoie rien de plus que pour `site/dist/vol` ;
  - sans la variable, `site/dist/equipement/tank/` n'existe pas et `site/dist/equipement/index.html` existe.
- [ ] **Étape 6 : contrôle de rendu** dans le navigateur, sur l'aperçu local : les trois temps du tank, les quatre jobs, le curseur, la jauge ; largeur de téléphone ; JavaScript désactivé (tout est lisible, empilé) ; aucune erreur en console ; aucune requête hors du site. Joindre une capture de chaque temps au compte rendu.
- [ ] **Étape 7 : commit.**

### Tâche 9 : documentation et contrôle complet

**Fichiers :** modifier `CLAUDE.md` (tableau « Organisation » : `tools/equipement.yaml`, `tools/equipement.py` ; ligne sur `EQUIPEMENT_BROUILLONS`), `site/README.md`, `site/src/pages/a-propos.astro` (sources des formules et leurs limites).

- [ ] **Étape 1 :** écrire ces trois mises à jour.
- [ ] **Étape 2 :** `task verify` va au bout sans erreur ; `kb_check.py` finit sur `0 erreur(s)`.
- [ ] **Étape 3 :** relire les fichiers modifiés : aucun marqueur de travail en suspens, aucun test sauté sans raison écrite.
- [ ] **Étape 4 : commit, puis s'arrêter.** Remettre au propriétaire l'aperçu local et la liste des phrases à relire. Le drapeau `brouillon` du tank, la poussée de la branche et la publication attendent sa demande.
