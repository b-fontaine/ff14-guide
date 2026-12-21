# Cartes des zones — plan de réalisation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**But :** chaque coordonnée affichée par le site peut être vue sur la vraie carte de sa zone, avec un repère au bon endroit.

**Architecture :** les outils Python calculent tout : identifiant de carte et position du repère en pourcentage, écrits dans les JSON générés. Un nouvel outil télécharge les cartes une fois depuis XIVAPI v2 et en écrit une version réduite dans `site/public/cartes/`. Le site ne fait qu'afficher : un bouton, une fenêtre `<dialog>` unique par page, des repères posés en pourcentage.

**Outils :** Python 3.10+ lancé par `uv run` (Pillow pour les images, pytest pour les tests), Astro 7, Taskfile.

**Conception :** `docs/superpowers/specs/2026-12-21-cartes-zones-design.md` — à lire avant de commencer.

## Contraintes générales

- Français partout : code, commentaires, messages de commit, textes du site.
- `site/src/data/*.json` est généré : ne jamais l'éditer à la main.
- Aucune image du jeu dans git : `site/public/cartes/` et `data/` sont ignorés.
- Aucune requête vers un tiers à l'affichage du site.
- Aucune donnée personnelle (`data/personnage/`) dans un JSON, une image ou un nom de fichier du site.
- Seules les cartes de zone sont admises ; logos, icônes, captures et polices du jeu restent interdits.
- Requêtes XIVAPI : en-tête `User-Agent: kb-tools`, une seconde entre deux requêtes.
- Un point dont la carte ou la position est inconnue n'a pas de bouton carte.
- Carte publiée : WebP 1024x1024, moins de 120 ko environ.
- Formule de placement, avec `c = SizeFactor / 100` : pourcentage = `(coordonnée − 1) × c / 41 × 100`.
- Après toute modification de `.kb/` : `uv run tools/kb_index.py && uv run tools/kb_check.py`, qui finit sur `0 erreur(s)`.

## Écart assumé par rapport à la conception

La conception dit que l'outil « retire de `cartes.json` » une carte non téléchargée. Ici, `cartes.json` n'est écrit que par `site_data.py` ; c'est le site qui, à la construction, n'affiche le bouton que si le fichier image existe (`cartePrete`). Le comportement visible est le même, et un seul outil écrit chaque fichier.

## Points de vigilance

Cas que la conception implique sans les détailler ; chacun a son test dans la tâche indiquée.

1. **Coordonnée hors de l'image** (facteur faux, coordonnée de la base erronée) : pas de repère hors cadre, la position vaut `None` et le bouton disparaît. → tâche 1.
2. **Cache ancien sans champ de carte** (`quetes-lieux.json`, `courants.json` d'avant ce travail) : les entrées sont relues, le site ne se construit pas sur des données à moitié présentes. → tâches 2 et 5.
3. **Téléchargement interrompu** : pas de fichier tronqué pris pour une carte au lancement suivant ; écriture dans un fichier temporaire puis renommage, et réponse qui n'est pas une image refusée. → tâche 4.
4. **Site servi sous un sous-dossier** (`BASE_PATH=/sous-dossier/`) : l'adresse de l'image passe par `u()`. → tâche 6.
5. **Identifiant de carte inattendu** (autre chose que lettres, chiffres, `/`) : refusé, il ne devient jamais un chemin de fichier. → tâche 1.

## Fichiers

| Fichier | Rôle |
|---|---|
| `tools/cartes.py` (créé) | géométrie, nom de fichier, téléchargement et réduction des cartes |
| `tools/tests/test_cartes.py`, `tools/tests/test_lieux.py` (créés) | tests des outils |
| `tools/guide_perso.py` | `lire_lieux` garde la carte et le facteur de chaque quête |
| `tools/cache_jeu.py` | `courants.json` garde la carte et le facteur de chaque zone de vol |
| `tools/site_data.py` | ajoute `carte`, `px`, `py` aux quêtes et aux courants ; écrit `cartes.json` |
| `site/src/lib/site.ts` | `cartes`, `cartePrete`, `urlCarte`, type `PointCarte` |
| `site/src/components/BoutonCarte.astro` (créé) | le bouton « Voir sur la carte » |
| `site/src/layouts/Base.astro` | la fenêtre de carte et son script |
| `site/src/components/Quete.astro`, `site/src/pages/vol.astro` | emploi du bouton |
| `Taskfile.yml`, `.gitignore` | tâches `test`, `cartes` ; dossier d'images ignoré |
| `CLAUDE.md`, `site/src/pages/a-propos.astro`, `site/README.md`, `.kb/api/donnees/xivapi/icones-et-cartes.md` | règles et textes |

## Avant de commencer

La branche `firebase-hebergement` porte des modifications non commitées de `Taskfile.yml`, `CLAUDE.md`, `.gitignore` et `site/README.md`, quatre fichiers que ce plan modifie aussi. Ce travail se fait sur une branche `cartes-zones` créée **depuis `firebase-hebergement` une fois ces modifications commitées par le propriétaire**. Ne pas utiliser de worktree séparé : `data/cache/` est ignoré par git et n'y serait pas.

---

### Tâche 1 : géométrie et noms de fichier

**Fichiers :**
- Créer : `tools/cartes.py`, `tools/tests/test_cartes.py`

**Interfaces :**
- Produit : `position(coordonnee: float | None, facteur: int | None) -> float | None` ; `nom_fichier(carte: str) -> str`

- [ ] **Étape 1 : écrire les tests**

```python
import pytest
from cartes import nom_fichier, position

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
```

- [ ] **Étape 2 : lancer, constater l'échec**

Lancer : `uv run --no-project --with pytest --with pillow pytest tools/tests -q` (ajouter `tools/tests/conftest.py` qui met `tools/` dans `sys.path`).
Attendu : échec, module `cartes` introuvable.

- [ ] **Étape 3 : écrire `position` et `nom_fichier` dans `tools/cartes.py`**

En-tête de script `uv` comme `tools/site_data.py`, dépendance `pillow`. `position` arrondit à 2 décimales et rend `None` hors de `[0, 100]`. `nom_fichier` n'accepte que la forme `^[a-z0-9]+/[0-9]+$`. Pillow n'est importé que dans la fonction de réduction (tâche 4), pour que `site_data.py` puisse importer ce module sans Pillow.

- [ ] **Étape 4 : relancer** — attendu : tous les tests passent.

- [ ] **Étape 5 : commit** — `Ajoute le calcul de position sur une carte`

---

### Tâche 2 : garder la carte de chaque quête et de chaque zone de vol

**Fichiers :**
- Modifier : `tools/guide_perso.py:96-123`, `tools/cache_jeu.py:103-110`
- Créer : `tools/tests/test_lieux.py`

**Interfaces :**
- Produit : `guide_perso.entree_lieu(champs: dict) -> dict` aux clés `pnj, lieu, x, y, carte, facteur` ; `cache_jeu.entree_zone(champs: dict) -> dict | None` aux clés `zone, quetes, carte, facteur`. `lire_lieux(ids)` rend ces entrées, indexées par identifiant de quête en texte.

- [ ] **Étape 1 : écrire les tests**

```python
from guide_perso import entree_lieu
from cache_jeu import entree_zone

CARTE = {"fields": {"Id": "w1f1/00", "OffsetX": 0, "OffsetY": 0, "SizeFactor": 100,
                    "PlaceName": {"fields": {"Name@fr": "Thanalan occidental"}}}}

def test_entree_lieu():
    e = entree_lieu({"IssuerStart": {"fields": {"Singular@fr": "Totonowa"}},
                     "IssuerLocation": {"fields": {"X": 85.0, "Z": -245.0, "Map": CARTE}}})
    assert e == {"pnj": "Totonowa", "lieu": "Thanalan occidental", "x": 23.2, "y": 16.6,
                 "carte": "w1f1/00", "facteur": 100}

def test_entree_lieu_sans_position():
    e = entree_lieu({"IssuerStart": None, "IssuerLocation": None})
    assert e == {"pnj": None, "lieu": None, "x": None, "y": None, "carte": None, "facteur": None}

def test_entree_zone():
    z = entree_zone({"Territory": {"fields": {"PlaceName": {"fields": {"Name@fr": "Les Marges"}},
                                              "Map": {"fields": {"Id": "g3f1/00", "SizeFactor": 100}}}},
                     "AetherCurrents": [{"fields": {"Quest": {"row_id": 68001}}}, {"fields": {"Quest": {"row_id": 0}}}]})
    assert z == {"zone": "Les Marges", "quetes": [68001], "carte": "g3f1/00", "facteur": 100}

def test_entree_zone_sans_nom():
    assert entree_zone({"Territory": None, "AetherCurrents": []}) is None
```

- [ ] **Étape 2 : lancer, constater l'échec** (fonctions introuvables).

- [ ] **Étape 3 : extraire `entree_lieu` de `lire_lieux`**

Même calcul qu'aujourd'hui, plus `carte` (`Map.Id`) et `facteur` (`Map.SizeFactor`). Ajouter `IssuerLocation.Map.Id` à la liste `champs`. Dans `lire_lieux`, une entrée du cache sans clé `carte` compte comme manquante et est relue.

- [ ] **Étape 4 : extraire `entree_zone` dans `cache_jeu.py`**

Champs demandés à `AetherCurrentCompFlgSet` : ajouter `Territory.Map.Id,Territory.Map.SizeFactor`.

- [ ] **Étape 5 : relancer les tests** — attendu : tout passe.

- [ ] **Étape 6 : refaire le cache et contrôler**

Lancer : `python3 tools/cache_jeu.py --force` (plusieurs minutes).
Contrôle : dans `data/cache/courants.json`, « Hautes terres du Coerthas occidental » porte `"carte": "r2f1/00", "facteur": 95` et « Les Marges » `"carte": "g3f1/00", "facteur": 100`.

- [ ] **Étape 7 : commit** — `Garde la carte de chaque quête et de chaque zone de vol`

---

### Tâche 3 : écrire la carte et la position dans les données du site

**Fichiers :**
- Modifier : `tools/site_data.py` (les trois `q.update(...)` des lignes 229, 269, 296 ; le bloc vol ; les `ecrire(...)` finaux)
- Modifier : `tools/tests/test_lieux.py`

**Interfaces :**
- Consomme : `cartes.position`, `cartes.nom_fichier`, entrées de `lire_lieux` (tâche 2).
- Produit, dans les JSON :
  - chaque quête de `parcours.json` et `vol.json` : `carte: str | null`, `px: number | null`, `py: number | null` ;
  - chaque zone de `vol.json` : `carte: str | null` ; chaque courant de `terrain` : `px`, `py` ;
  - `cartes.json` : `{ "<id de carte>": { "fichier": "w1f1-00.webp", "lieu": "Thanalan occidental" } }`, pour les seules cartes utilisées.
- Produit : `site_data.champs_lieu(l: dict) -> dict` aux clés `pnj, lieu, x, y, carte, px, py`.

- [ ] **Étape 1 : écrire le test**

```python
from site_data import champs_lieu

def test_champs_lieu():
    c = champs_lieu({"pnj": "totonowa", "lieu": "Thanalan occidental", "x": 23.2, "y": 16.6,
                     "carte": "w1f1/00", "facteur": 100})
    assert c == {"pnj": "Totonowa", "lieu": "Thanalan occidental", "x": 23.2, "y": 16.6,
                 "carte": "w1f1/00", "px": 54.15, "py": 38.05}

def test_champs_lieu_point_hors_image():
    c = champs_lieu({"pnj": "x", "lieu": "L", "x": 43.0, "y": 5.0, "carte": "w1f1/00", "facteur": 100})
    assert (c["carte"], c["px"], c["py"]) == (None, None, None)

def test_champs_lieu_vide():
    assert champs_lieu({}) == {"pnj": None, "lieu": None, "x": None, "y": None, "carte": None, "px": None, "py": None}
```

Pour que `site_data` soit importable sans s'exécuter, son corps est déjà sous `main()` : vérifier, sinon l'y mettre. Ajouter `pyyaml` et `markdown` à la commande de test.

- [ ] **Étape 2 : lancer, constater l'échec.**

- [ ] **Étape 3 : écrire `champs_lieu` et l'employer aux trois endroits** (remplace les trois `q.update` recopiés).

- [ ] **Étape 4 : bloc vol**

La zone prend `carte` de `courants.json`. Chaque courant de terrain prend `px`, `py` par `position(x, facteur_de_la_zone)`. Si un courant de la zone a une position `None`, la zone perd sa `carte` et un `AVERT vol : repère hors carte pour « … »` est émis. Si `courants.json` n'a pas de clé `carte`, arrêter avec le message « cache ancien : python3 tools/cache_jeu.py --force ».

- [ ] **Étape 5 : écrire `cartes.json`** — toutes les cartes citées par une quête ou une zone, triées par identifiant.

- [ ] **Étape 6 : lancer tests et génération**

Lancer : la commande de test, puis `uv run tools/site_data.py`.
Attendu : tests verts ; `site/src/data/cartes.json` existe ; dans `parcours.json`, la quête de Totonowa porte `"carte": "w1f1/00", "px": 54.15, "py": 38.05` ; aucun `AVERT` nouveau autre que ceux de repères hors carte, à relever pour la tâche 8.

- [ ] **Étape 7 : commit** — `Écrit la carte et la position des repères dans les données du site`

---

### Tâche 4 : télécharger et réduire les cartes

**Fichiers :**
- Modifier : `tools/cartes.py`, `tools/tests/test_cartes.py`

**Interfaces :**
- Consomme : `site/src/data/cartes.json` (tâche 3), `nom_fichier`.
- Produit : `preparer(cartes: dict, cache: Path, sortie: Path, telecharger: Callable[[str], bytes]) -> list[str]` qui rend les identifiants manquants ; commande `uv run tools/cartes.py [--strict]`, code de sortie 1 avec `--strict` s'il manque une carte.
- Dossiers : originaux dans `data/cache/cartes/<nom>.jpg`, sorties dans `site/public/cartes/<nom>.webp`.

- [ ] **Étape 1 : écrire les tests** (aucun réseau : `telecharger` est une fonction factice ; images fabriquées avec Pillow dans `tmp_path`)

```python
def test_preparer_telecharge_reduit_et_ne_redemande_pas(tmp_path):
    # jpeg 2048x2048 factice ; 1er appel : 1 téléchargement, sortie WebP 1024x1024, liste vide
    # 2e appel : 0 téléchargement (original déjà en cache)

def test_preparer_signale_une_carte_en_echec(tmp_path):
    # telecharger lève OSError -> preparer rend ["w1f1/00"], aucun fichier écrit

def test_preparer_refuse_une_reponse_qui_n_est_pas_une_image(tmp_path):
    # telecharger rend b"<html>erreur</html>" -> carte manquante, rien en cache ni en sortie

def test_preparer_ne_laisse_pas_de_fichier_temporaire(tmp_path):
    # après un échec, cache et sortie ne contiennent aucun fichier

def test_preparer_refait_une_sortie_absente_sans_reseau(tmp_path):
    # original présent, sortie supprimée -> sortie refaite, 0 téléchargement
```

Écrire chaque test en entier, avec ces assertions.

- [ ] **Étape 2 : lancer, constater l'échec.**

- [ ] **Étape 3 : écrire `preparer` et `main`**

Adresse : `https://v2.xivapi.com/api/asset/map/<id>`. Écriture dans un fichier temporaire du même dossier puis `os.replace`. L'original est validé en l'ouvrant avec Pillow avant d'être gardé. Réduction : `resize((1024, 1024))` en LANCZOS, WebP qualité 80. Une seconde entre deux téléchargements réels. `main` affiche le nombre de cartes prêtes, le poids total de la sortie, et une ligne `AVERT carte manquante : <id>` par échec.

- [ ] **Étape 4 : relancer les tests** — attendu : tout passe.

- [ ] **Étape 5 : lancer pour de vrai**

Lancer : `uv run tools/cartes.py --strict`
Attendu : code 0 ; relever le nombre de cartes et le poids total affichés ; aucune carte au-dessus de 120 ko (`find site/public/cartes -size +120k`, sinon baisser la qualité).

- [ ] **Étape 6 : commit** — `Ajoute l'outil qui copie les cartes des zones`

---

### Tâche 5 : tâches et fichiers ignorés

**Fichiers :**
- Modifier : `Taskfile.yml`, `.gitignore`

- [ ] **Étape 1 : `.gitignore`** — ajouter `site/public/cartes/` sous « Site ».

- [ ] **Étape 2 : `Taskfile.yml`**

- `test` : lance les tests des outils (commande de la tâche 3).
- `cartes` : `uv run tools/cartes.py`, dépend de `data`. `cartes:strict` : la même avec `--strict`.
- `dev` dépend de `cartes` ; `build` dépend de `cartes:strict` (donc `verify`, `deploy` et `deploy:preview` échouent s'il manque une carte).
- `verify` commence par `test`.
- `data` : ajouter `tools/cartes.py` et `data/cache/quetes-lieux.json` à `sources`.
- `cache` : ajouter au `status` la ligne `grep -q '"carte"' data/cache/courants.json`, pour qu'un cache ancien soit refait.
- `clean` ne touche pas aux cartes.

- [ ] **Étape 3 : contrôler**

Lancer : `task --list` (les tâches `test`, `cartes`, `cartes:strict` y sont), `task test` (vert), `git status --short` (aucun fichier sous `site/public/cartes/`).

- [ ] **Étape 4 : commit** — `Branche les cartes dans le Taskfile`

---

### Tâche 6 : le bouton et la fenêtre de carte

**Fichiers :**
- Modifier : `site/src/lib/site.ts`, `site/src/layouts/Base.astro`, `site/src/components/Quete.astro`, `site/src/pages/vol.astro`
- Créer : `site/src/components/BoutonCarte.astro`

**Interfaces :**
- Consomme : champs `carte`, `px`, `py` et `cartes.json` (tâche 3) ; fichiers de `site/public/cartes/` (tâche 4).
- Produit dans `site.ts` :
  - `type PointCarte = { px: number; py: number; nom: string; n?: number; fait?: string }` (`fait` = valeur `data-fait` de la case à cocher liée) ;
  - `cartePrete(id: string | null | undefined): boolean` — vrai si l'identifiant est dans `cartes.json` et si le fichier existe dans `public/cartes/` au moment de la construction (`node:fs`) ;
  - `urlCarte(id: string): string` — `u('cartes/' + fichier)`.
- `BoutonCarte.astro`, props `{ carte: string; titre: string; points: PointCarte[]; libelle?: string }` : ne rend rien si `!cartePrete(carte)` ou si `points` est vide ; sinon un `<button type="button" class="bouton-carte" data-carte={urlCarte(carte)} data-carte-titre={titre} data-carte-points={JSON.stringify(points)}>`. Libellé par défaut : « Voir sur la carte ».

- [ ] **Étape 1 : `site.ts`** — importer `cartes.json`, écrire `cartePrete`, `urlCarte`, `PointCarte`.

- [ ] **Étape 2 : `BoutonCarte.astro`**, dans le style du bouton `.coords` existant.

- [ ] **Étape 3 : fenêtre dans `Base.astro`**

Un `<dialog data-dialogue-carte>` à côté de celui du profil, vide d'image au chargement de la page. Contenu : titre, bouton « Fermer », un cadre carré contenant l'`<img>` et les repères, une légende, la ligne « Carte © SQUARE ENIX ». Script, à côté de celui du profil :
- au clic sur `[data-carte]` : remplir titre, `src` et `alt` de l'image (« Carte de <titre>, repère sur <nom> » ou « …, <n> repères »), créer un repère par point en `left: px%; top: py%`, puis `showModal()` ;
- un repère avec `n` affiche son numéro ; un repère dont la case `[data-fait="<fait>"]` est cochée reçoit la classe `fait` (atténué) ;
- légende : pour un point, « <nom> » ; pour plusieurs, rien de plus que les numéros ;
- fermeture par le bouton, Échap (natif) et clic sur le fond ; à la fermeture, vider `src` et les repères.

Les repères sont des éléments HTML dessinés en CSS dans la palette du site (`var(--…)` existantes) : aucune image.

- [ ] **Étape 4 : `Quete.astro`**

Sous le bouton de copie : `<BoutonCarte carte={q.carte} titre={q.lieu} points={[{ px: q.px, py: q.py, nom: q.pnj ?? q.fr }]} />`, seulement si `q.carte`, `q.px` et `q.py` sont présents.

- [ ] **Étape 5 : `vol.astro`**

Dans le titre du bloc « Sur le terrain » de chaque zone : `<BoutonCarte carte={z.carte} titre={z.zone} libelle={`Voir les ${z.terrain.length} courants sur la carte`} points={…} />`, avec pour chaque courant `{ px, py, n: t.n, nom: `Courant ${t.n}`, fait: `v:${z.id}:t${t.n}` }`.

- [ ] **Étape 6 : contrôler dans le navigateur**

Lancer `task dev`, puis vérifier :
- page parcours : la quête de Totonowa a le bouton ; la fenêtre montre le Thanalan occidental, repère dans Horizon ;
- page vol, « Hautes terres du Coerthas occidental » : dix repères numérotés ; cocher le courant 1, rouvrir : le repère 1 est atténué ;
- Échap, bouton et clic sur le fond ferment ; le focus revient sur le bouton ;
- vue mobile (375 px) : la carte tient dans l'écran, les repères restent en place ;
- onglet réseau : aucune requête d'image de carte avant l'ouverture, aucune requête hors du site après ;
- console : aucune erreur.

- [ ] **Étape 7 : contrôler le sous-dossier**

Lancer : `BASE_PATH=/essai/ task build && grep -o 'data-carte="[^"]*"' -r site/dist | head -3`
Attendu : chaque adresse commence par `/essai/cartes/`.

- [ ] **Étape 8 : commit** — `Affiche les repères sur la carte de la zone`

---

### Tâche 7 : règles et textes

**Fichiers :**
- Modifier : `CLAUDE.md`, `site/src/pages/a-propos.astro:96-103`, `site/README.md`, `.kb/api/donnees/xivapi/icones-et-cartes.md`

- [ ] **Étape 1 : `CLAUDE.md`**

- Section « Le site », remplacer « aucun logo, image ou police de Square Enix » par : « aucun logo, icône, capture ou police de Square Enix. Seule exception : les cartes de zone, copiées par `tools/cartes.py` dans `site/public/cartes/` (ignoré par git), le site restant non commercial, sans publicité ni dons. »
- Tableau « Organisation », ligne `tools/` : ajouter `cartes.py`.
- Bloc de commandes : ajouter `task cartes` et `task test`.

- [ ] **Étape 2 : `a-propos.astro`**

Remplacer le premier paragraphe du bloc « Droits » par :

> Ce site est un projet de fans, **non officiel**, gratuit et sans publicité. Il n'a aucun lien avec Square Enix, qui ne l'a ni approuvé ni vérifié. Il n'utilise aucun logo, aucune capture d'écran, aucune icône ni aucune police du jeu. Seule exception : les cartes des zones, qui sont des images du jeu, lues par XIVAPI et réduites, affichées pour situer un point.

Garder les deux lignes suivantes telles quelles.

- [ ] **Étape 3 : note de la base**

Dans la section « Cartes », remplacer la phrase finale étiquetée `[?]` par la formule (`c = SizeFactor / 100` ; fraction de l'image = `(coordonnée − 1) × c / 41` sur chaque axe, décalages `OffsetX/Y` déjà compris dans la coordonnée affichée) et l'essai du 2026-12-21 : Totonowa, `X: 23.2 Y: 16.6`, carte `w1f1/00`, facteur 100, repère dans Horizon ; étiquette `[V]` seulement si la tâche 8 confirme deux autres facteurs, sinon `[M]`. Mettre `maj: 2026-12-21`. Suivre `.kb/CONVENTIONS.md`.

Lancer : `uv run tools/kb_index.py && uv run tools/kb_check.py` — attendu : `0 erreur(s)`.

- [ ] **Étape 4 : `site/README.md`** — une ligne sur `task cartes` et sur le dossier ignoré.

- [ ] **Étape 5 : commit** — `Met à jour les règles et les textes pour les cartes de zone`

---

### Tâche 8 : contrôle final

- [ ] **Étape 1 :** `task verify` — attendu : tests verts, `0 erreur(s)`, site construit.

- [ ] **Étape 2 : trois facteurs, à l'œil**, dans `task preview` : une quête en ville (facteur 200, par exemple Madelle à la Vieille Gridania, `X: 6.6 Y: 11.0`), une en zone ouverte (facteur 100), une zone de vol d'Heavensward (facteur 95). Le repère doit tomber sur un lieu praticable et cohérent avec le texte.

- [ ] **Étape 3 : les 30 zones de vol**, une par une : les repères tombent sur la terre ferme et collent au champ `acces`. Toute zone douteuse est notée, signalée au propriétaire, et perd son bouton (liste d'exclusion dans `tools/site_catalogue.yaml`, clé `vol_sans_carte`, lue par `site_data.py`) plutôt que d'être publiée fausse.

- [ ] **Étape 4 : relevés** — nombre de cartes, poids de `site/public/cartes/`, poids de `site/dist` ; les donner au propriétaire.

- [ ] **Étape 5 :** `git status --short` ne montre aucune image ; `grep -r "personnage" site/src/data/cartes.json` ne trouve rien.

- [ ] **Étape 6 : commit** des éventuelles exclusions, puis relecture de la branche entière par un relecteur neuf.
