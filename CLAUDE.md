# FF14 pour les papas

Guide de Final Fantasy XIV pour joueurs occasionnels. Le dépôt contient une base de connaissances (`.kb/`) et un site statique qui en est tiré (`site/`).

## Répondre à une question sur le jeu ou sur les API : chercher d'abord dans la base

Avant de répondre de mémoire ou de chercher sur le web, consulter `.kb/` :

1. `uv run tools/kb_search.py <mots>` (accents et casse ignorés ; `--base game|api`, `-n 20`).
2. Ou partir de `.kb/index.yaml`, choisir une famille, ouvrir `.kb/<base>/familles/<famille>.yaml` pour choisir un index par `titre` ou `mots_cles`, ouvrir `.kb/<base>/index/<theme>.yaml`, puis lire les notes listées.
3. Lire la note `carrefour.md` du sujet, puis suivre ses liens `[[id]]` (`game.jobs.paladin.rotation` → `.kb/game/jobs/paladin/rotation.md`).
4. Pour le détail brut ou l'URL d'origine, suivre le champ `sources` de la note vers `sources/`.

Ne chercher ailleurs que si la base ne répond pas, et le dire.

## Répondre

- Citer les notes utilisées (chemin) et reprendre leurs étiquettes de fiabilité : `[O]` officiel, `[R]` source tierce, `[V]` recoupé, `[M]` non revérifié, `[?]` incertain. Ne jamais présenter un `[M]` ou un `[?]` comme un fait.
- La base décrit le **patch 7.58 au 2026-12-06**. Signaler toute note dont `perime_apres` est dépassé (Evercold 8.0 sort le 2027-02-23).
- Public : un parent qui joue une heure le soir. Français, noms d'actions en français officiel suivis de l'anglais, pas de jargon de raid sans explication, pas de spoiler d'histoire.

## Organisation

| Chemin | Contenu |
|---|---|
| `.kb/game/` | guides par public, extensions, rôles, jobs, instances, artisanat, récolte, systèmes, vol, reliques, glossaire |
| `.kb/api/` | données du jeu, état du personnage, outils de l'éditeur, synchronisation |
| `.kb/index.yaml` | index racine : liste les familles d'index |
| `.kb/*/familles/*.yaml` | une famille = la liste de ses index (générés, ne pas éditer) |
| `.kb/*/index/*.yaml` | petits index thématiques : la liste de leurs notes |
| `.kb/registre-carrefours.yaml` | identifiants fixes des notes carrefour |
| `sources/` | compilations des sources lues, par thème |
| `tools/` | `kb_search.py`, `kb_check.py`, `kb_index.py`, `cartes.py`, `icones.py`, `maitrise.py`, `instances.py` ; `progression.py` situe un joueur à partir de ses quêtes lues sur le Lodestone |
| `site/` | site public Astro « Une heure en Éorzéa » : « Ce soir » (carnet du soir, première page de la navigation), parcours par niveau, épopée, jobs, vol, montures et mascottes (`/collections/`), donjons, raids et défis (`/instances/`), notes de guide |
| `tools/site_catalogue.yaml` | choix éditoriaux du site : quels déblocages, quelle priorité, quel conseil ; la section `ce_soir` (horaires de remise à zéro, plafonds de niveau, rendez-vous, paliers, liste du Gold Saucer) alimente `/ce-soir/` |
| `tools/collections_catalogue.yaml` | choix éditoriaux de la page des montures et mascottes : quelles entrées, quel palier, quelle phrase « comment l'obtenir » ; `tools/montures_mascottes.py` en résout les noms, quêtes, PNJ et lieux dans les données du jeu |
| `tools/jobs/` | fiches éditoriales des jobs : sorts, rotations par palier, mode d'emploi ; `brouillon: true` tant que le propriétaire n'a pas relu |
| `tools/instances/` | fiches éditoriales des donjons, défis et raids : déblocage, trajet, boss et passages, phases et consignes par rôle (et par équipe pour les raids à 24) ; `brouillon: true` tant que le propriétaire n'a pas relu |
| `tools/equipement.yaml` | choix éditoriaux de la rubrique Équipement : escalier d'équipement, ordre des statistiques par rôle, fiches de job ; chaque affirmation cite une note de la base et en recopie l'extrait ; `brouillon: true` par rôle tant que le propriétaire n'a pas relu |
| `tools/equipement.py` | valide ce fichier contre la base et les données du jeu, calcule les effets chiffrés et les paliers de Vivacité, signale la péremption (`alerte_peremption`) |
| `data/` | données personnelles du joueur et caches du jeu : ignoré par git, ne jamais le commiter ni le citer dans la base |

## Modifier la base

Suivre `.kb/CONVENTIONS.md` (une note = une idée, en-tête YAML, liens, étiquettes, sources). Après toute modification :

```bash
uv run tools/kb_index.py && uv run tools/kb_check.py
```

`kb_check.py` doit finir sur `0 erreur(s)`. Ne jamais inventer une coordonnée, un PNJ, un nom de quête ou un nom français : sans source lue, étiqueter `[M]` ou `[?]`. Les noms français officiels se lisent dans XIVAPI v2 (`language=fr`), voir `.kb/api/donnees/xivapi/carrefour.md`.

## Le site

`site/src/data/*.json` est généré : ne pas l'éditer à la main. Pour changer ce que le site affiche, modifier `tools/site_catalogue.yaml` ou la base, puis régénérer.

Tout passe par le `Taskfile.yml` de la racine (`task` sans argument liste les tâches) :

```bash
task dev            # site en développement, données régénérées si besoin
task build          # construction dans site/dist
task verify         # index et validation de la base, données, construction
task cartes         # copie les cartes des zones dans site/public/cartes/ (ignoré par git)
task icones         # copie les icônes des actions dans site/public/icones/ (ignoré par git)
task test           # tests des outils
task test:site      # tests JavaScript du site
task regles:test    # règles Firestore, contre l'émulateur (demande Java)
task patch          # après un patch du jeu : tables retéléchargées, données et site refaits
task deploy:preview # publication sur une adresse provisoire Firebase
task deploy         # contrôle complet puis publication en ligne (demande confirmation)
```

L'hébergement est décrit dans `firebase.json` ; la mise en place est dans `site/README.md`. Ne jamais lancer `task deploy` ni `task regles:deploy` sans demande explicite : c'est une publication.

L'intégration continue est dans `.github/workflows/` (contrôles, aperçu par pull request, publication) et décrite dans `site/README.md`. La publication automatique à chaque mise à jour de `main` ne s'active que par la variable de dépôt `PUBLICATION_AUTO` : ne jamais la créer ni la modifier sans demande explicite.

Les commandes sous-jacentes restent utilisables : `python3 tools/cache_jeu.py [--force]`, `uv run tools/site_data.py` (signale les quêtes du catalogue que le jeu ne connaît pas), `npm --prefix site run build`.

- Les noms, niveaux, PNJ, lieux et coordonnées viennent des données du jeu. Les phrases de conseil du catalogue sont éditoriales : n'y écrire que ce que la base confirme, et faire relire tout ajout. Même règle pour `tools/collections_catalogue.yaml` : les noms viennent des tables du jeu (`data/cache/` : `montures.json`, `mascottes.json`, `lieux-noms.json`, `pnj-noms.json`, téléchargées par `tools/cache_jeu.py`), les phrases « comment l'obtenir » sont éditoriales, tirées d'une note de la base dont elles reprennent l'étiquette de fiabilité, et tout ajout est relu.
- Le site est public : aucune donnée personnelle, aucun logo, icône, capture ou police de Square Enix. Seules exceptions : les cartes de zone et d'instance, entières ou recadrées sur une salle de boss, copiées par `tools/cartes.py` dans `site/public/cartes/`, et les icônes d'actions, copiées par `tools/icones.py` dans `site/public/icones/` (dossiers ignorés par git), le site restant non commercial, sans publicité ni dons. Aucun appel réseau à l'exécution, sauf le compte facultatif (Firebase, `site/src/compte/`) : un visiteur non connecté ne contacte Firebase que s'il ouvre `/compte/` ; un joueur connecté le contacte (Authentication et Firestore) sur `/compte/` et sur les pages qui se servent des coches (accueil, parcours, vol, jobs, collections, `/ce-soir/`). Jamais depuis l'en-tête, qui ne lit que le marqueur local. Sans configuration Firebase, le site n'a ni compte ni code Firebase (voir `site/README.md`, « Compte facultatif »).
- Un job ou une instance en brouillon n'est construit qu'avec `JOBS_BROUILLONS=1` (`task dev`, contrôles, aperçus de pull request, qui sont publics) ; ne jamais définir cette variable dans la publication (sans elle, la garde de publication refuse un `dist` qui contient un brouillon ; `task deploy` refuse de démarrer si elle est définie), ni retirer `brouillon` sans relecture du propriétaire. Même règle pour `EQUIPEMENT_BROUILLONS=1` (rôles en brouillon de `tools/equipement.yaml`) : `equipement.json` contient tous les rôles avec leur drapeau `brouillon`, et un rôle en brouillon n'est construit qu'avec la variable (`task dev`, contrôles, aperçus) ; ses pages portent le même marqueur `<meta name="ff14g-brouillon">`, que la garde de publication refuse ; `task deploy` refuse de démarrer si la variable est définie.
- Toute coordonnée affichée par une page ou un composant ouvre la carte de sa zone (les coordonnées citées dans le texte d'une note de guide ne sont pas concernées) : transmettre `carte`, `px`, `py` (`champs_lieu` dans `tools/site_data.py`) et réutiliser `BoutonCarte.astro`. Sans carte pour la zone, les coordonnées s'affichent seules.
- Pour changer ce que la rubrique Équipement affiche, modifier `tools/equipement.yaml` ou la base, jamais le JSON généré. Une affirmation n'est acceptée que si son extrait figure dans la note citée sous une étiquette `[O]`, `[R]` ou `[V]`, à chaque endroit où il paraît.
- Seul ce que les données du jeu prouvent porte la priorité `epopee` (calculée, jamais saisie à la main).
