# Suivi des montures et mascottes — conception

Date : 2026-12-30. État : à valider.

## Intention

Le site « Une heure en Éorzéa » suit déjà les déblocages utiles et le vol. Le propriétaire veut une page qui suive les **montures et mascottes** : celles que le joueur a, celles qui lui manquent, et comment obtenir chacune.

Le lecteur est un parent qui joue une heure le soir. La page doit d'abord répondre à « qu'est-ce que je peux obtenir ce soir ? », puis seulement servir de catalogue.

## Buts

Décidés par le propriétaire les 2026-12-29 et 2026-12-30 :

- Une page unique, en trois étages, dans cet ordre :
  1. **À ma portée** : les montures et mascottes manquantes que le joueur peut obtenir maintenant, les plus simples d'abord.
  2. **Par activité** : une carte par façon d'obtenir (épopée, gils, Gold Saucer, peuples alliés…), avec le nombre obtenu sur le total.
  3. **Tout le catalogue** : un tableau avec recherche, filtres et tri.
- Chaque entrée dit **comment** l'obtenir.
- Le joueur coche ce qu'il possède.
- **Première version : une sélection.** Toutes les montures que la base documente, et les mascottes faciles de `game/systemes/mascottes/ou-en-obtenir-facilement.md`. Le catalogue complet des mascottes (587) viendra après un travail de sources, hors de cette conception.

## Hors périmètre

- Le catalogue complet des mascottes.
- La lecture automatique de la collection sur le Lodestone depuis le site (interdit : aucun appel réseau à l'exécution). Un remplissage par l'outil local `tools/progression.py` est une suite possible, pas cette version.
- Les images, icônes ou captures des montures et mascottes (interdit par `CLAUDE.md`).
- Les autres collections (emotes, rouleaux d'orchestrion, cartes Triple Triad).
- Les prix du tableau des ventes entre joueurs.

## À éviter absolument

- Un nom français, un PNJ, un lieu, un prix ou une coordonnée qui ne vient ni des données du jeu ni d'une note de la base.
- Une information `[M]` ou `[?]` affichée comme un fait : l'étiquette de fiabilité de la note suit l'entrée jusqu'à l'écran.
- Un nom de monture d'épopée qui dévoile l'histoire, affiché à un joueur qui n'a pas atteint le chapitre (la base marque ces noms SPOILER).
- Une monture ou mascotte devenue inaccessible, ou payante en argent réel, présentée comme un objectif.
- Un texte d'obtention resté en anglais à l'écran (les notes de la base en contiennent).
- Un appel réseau de plus pour un visiteur non connecté.
- Une page de plus de quelques centaines de lignes illisible sur téléphone.

## Contraintes

- Site statique Astro. `site/src/data/*.json` est généré par `tools/site_data.py` à partir de `tools/site_catalogue.yaml`, de la base et du cache du jeu (`data/cache/`, rempli par `tools/cache_jeu.py` depuis XIVAPI v2).
- XIVAPI donne le nom d'une monture (feuille `Mount`) ou d'une mascotte (feuille `Companion`) dans `Singular`, en français et en anglais. Il ne dit pas comment l'obtenir. Certains noms sortent en minuscules ou mêlés d'anglais : on ne les corrige pas.
- Le « comment » des montures est dans les 26 notes de `.kb/game/systemes/montures/`, étiquetées `[R]` pour la plupart, avec des cellules en anglais. L'avis d'accessibilité est dans `realistes.md` (`[M]`, cinq paliers).
- Les coches passent toutes par `site/src/lib/profil.ts` (`estFait`, `marquerFait`, événement `ff14g:fait`) et `Base.astro` coche toute case portant `data-fait`. Connecté, elles vont dans Firestore, au plus 5 000 identifiants par joueur (`firestore.rules`).
- « À ma portée » existe déjà : `aPortee`, `bientot`, `etat` et `raison` de `profil.ts` comparent une exigence (niveau, chapitre, essai gratuit) au profil du joueur.
- Toute phrase éditoriale du catalogue doit être confirmée par la base et relue.

## Approches

**Retenue : un catalogue éditorial des collections, complété par les données du jeu.** Un fichier YAML liste chaque entrée par son nom anglais exact, avec sa famille d'obtention, son palier et la note de la base qui la justifie. `tools/site_data.py` y ajoute le nom français et l'identifiant depuis le cache du jeu, et la quête (niveau, PNJ, lieu, chapitre) quand l'entrée en cite une. C'est le fonctionnement actuel du catalogue des déblocages : même outil, mêmes contrôles, même relecture.

Écartées :

- **Lire les tableaux Markdown des notes à la génération.** Aucune saisie, mais les cellules sont libres, en partie en anglais, et une note réécrite casserait la page sans prévenir.
- **Interroger une source tierce à l'exécution.** Interdit par la règle du site sur les appels réseau, et dépendant d'un service extérieur.
- **Tout cocher sans « comment ».** Livrable tout de suite avec les seules données du jeu, mais contraire au but de la page.

Choix du propriétaire : il a laissé le « comment construire » à l'appréciation du concepteur ; cette approche est donc une décision de conception, non une demande de sa part.

## Conception

### Données

- `tools/cache_jeu.py` télécharge deux feuilles de plus, `Mount` et `Companion` (identifiant, `Singular@fr`, `Singular@en`), dans `data/cache/montures.json` et `data/cache/mascottes.json`. Les lignes sans nom sont ignorées.
- Nouveau fichier `tools/collections_catalogue.yaml`, séparé de `site_catalogue.yaml` pour rester lisible :
  - `familles` : identifiant, titre, phrase d'introduction, note carrefour. Les familles reprennent celles de la base (épopée et quêtes, gils, Gold Saucer, peuples alliés, grandes compagnies, Aventures imaginaires, artisanat et récolte, félicité insulaire, hauts faits, chasse et cartes aux trésors, aléas, donjons, défis et raids, zones d'exploration, JcJ, événements, boutique et éditions, fermées).
    Une famille porte aussi un `palier` par défaut, un `comment` par défaut et, si une quête ouvre l'activité, `ouvre_par` (nom anglais de cette quête, par exemple « It Could Happen to You » pour la Gold Saucer).
  - `entrees` : `type` (monture ou mascotte), `en` (nom anglais exact), `famille`, `note` (chemin de la note source), `fiab` (étiquette reprise de la note), puis, facultatifs : `palier` et `comment` (remplacent ceux de la famille), `cout` (nombre et monnaie), `quete` (nom anglais de la quête qui donne l'entrée), `ouvre_par` (remplace celui de la famille, par exemple la quête qui ouvre un peuple allié), `marchand_en` et `lieu_en` (noms anglais de la note, traduits à la génération par les données du jeu ; `id` pour départager deux lignes du jeu de même nom), `spoiler`, `places`.

### Exigence, palier et volume

- **Exigence d'une entrée** (niveau, chapitre, essai gratuit) : celle de sa `quete`, sinon celle de son `ouvre_par`, toutes deux lues dans les données du jeu comme pour le catalogue des déblocages. Aucun niveau ni chapitre n'est saisi à la main. Une entrée sans l'une ni l'autre n'a pas d'exigence connue : elle n'apparaît jamais dans « À ma portée », seulement dans les cartes et le tableau. Exception : une entrée marquée `sans_prerequis` (achat direct en gils auprès d'un PNJ, sans condition dans la base) est à la portée de tous.
- **Palier** : avis éditorial du site, donc `[M]`. La famille donne le palier par défaut, d'après `realistes.md` ; une entrée le remplace quand elle s'en écarte (une mascotte à 2 400 gils est de palier 1, une monture à 50 000 000 gils de palier 5 ; un haut fait simple et un haut fait de centaines de tâches n'ont pas le même palier). Les mascottes de la sélection reçoivent leur palier entrée par entrée. Tous les paliers sont relus avant fusion. L'écran les présente comme « l'avis du site », avec l'étiquette `[M]` dans la légende de la page.
- **Événements saisonniers** : le site ne sait pas quel événement est ouvert. Ces entrées sont de palier 5, jamais proposées, avec un « comment » qui dit « lors de l'événement, s'il revient ».
- **Volume** : les tableaux de la base comptent 350 à 400 montures, plus une trentaine de mascottes. Une phrase « comment » propre est rédigée pour chaque entrée de palier 1 à 3. Les entrées de palier 4 et 5 (défis extrêmes, raids, boutique, fermées) reprennent la phrase de leur famille, complétée par ce que la note donne sans rédaction (nom du défi, prix).
- **Coordonnées** : seulement celles d'une quête, lues dans les données du jeu. Pour un marchand, la page affiche son nom et son lieu en français, traduits depuis le nom anglais de la note par les données du jeu (feuilles `ENpcResident` et `PlaceName`), sans coordonnées. Un nom que le jeu ne traduit pas sans ambiguïté n'est pas affiché. Une monnaie n'est nommée que si la base en donne le nom français.
- `tools/site_data.py` produit `site/src/data/collections.json`. Il s'arrête sur une erreur si un nom anglais n'existe pas dans le cache, si une note citée n'existe pas, ou si une entrée apparaît deux fois ; il signale les quêtes inconnues comme il le fait déjà.
- Identifiant de coche : `c:m<id>` pour une monture, `c:p<id>` pour une mascotte, où `<id>` est l'identifiant de ligne du jeu. Il ne dépend ni du nom ni de la langue, et survit à un renommage.
- Une entrée à plusieurs sources (exemple : Pod 602) a une famille principale et peut citer une seconde source dans `comment`. Elle n'apparaît qu'une fois partout.

### Page `/collections/`

Titre : « Montures et mascottes ». Entrée dans la navigation, après « Vol ».

En tête : trois compteurs (montures obtenues, mascottes obtenues, à ma portée) et un interrupteur Montures / Mascottes / Les deux, qui agit sur les trois étages.

1. **À ma portée.** Les entrées non cochées, de palier 1 ou 2, dont l'exigence est satisfaite par le profil. Triées par palier puis par coût. Dix au plus, avec « en voir plus ». Chaque ligne : case, nom français, nom anglais, phrase « comment », coût, marchand et lieu s'il y en a, coordonnées copiables si une quête donne l'entrée. Si le profil n'est pas réglé, la section invite à le régler, comme les autres pages.
2. **Par activité.** Une carte par famille : titre, obtenues sur total, jauge, prochaine entrée conseillée. Un clic sur une carte filtre le tableau sur cette famille et y fait défiler la page. Les familles de palier 4 et 5 sont regroupées dans une carte repliée « En groupe, payant ou fermé ».
3. **Tout le catalogue.** Recherche sur les deux noms. Filtres : manquantes seulement, type, famille, « seul et sans argent réel » (paliers 1 à 3). Tri : palier, nom, famille. Colonnes : case, nom, type, comment, palier. Sous 700 px de large, chaque ligne devient un bloc empilé, sans défilement horizontal.

Les trois étages lisent les mêmes coches : cocher une ligne met à jour les compteurs, les cartes et les autres étages par l'événement `ff14g:fait`.

Paliers affichés en clair, jamais en chiffre seul : « En suivant le jeu », « Régulier, seul », « Long ou à plusieurs », « Peu réaliste en une heure par soir », « Payant ou fermé ».

Noms à ne pas dévoiler : une entrée `spoiler` dont le chapitre n'est pas atteint affiche « Monture de l'épopée (nom masqué) » avec un bouton pour la révéler.

Étiquette de fiabilité affichée à côté du « comment », avec le composant existant. Une entrée `[M]` ou `[?]` porte son étiquette et une formulation prudente.

Pied de page : d'où viennent les données, et la mention que la sélection n'est pas le catalogue complet du jeu.

### Compte et confidentialité

Aucun changement de mécanisme. La page s'ajoute à la liste des pages qui lisent les coches d'un joueur connecté, dans `CLAUDE.md`, `site/README.md` et la page Confidentialité. Quelque 430 identifiants au plus dans cette version, loin de la limite de 5 000.

### Tests

- Outils (`task test`) : le catalogue des collections se résout contre un cache d'exemple ; nom inconnu, doublon et note absente arrêtent la génération.
- Site (`task test:site`) : le calcul « à ma portée », le tri et le filtrage sont des fonctions pures dans `site/src/lib/collections.ts`, testées sans navigateur.
- `task verify` reste vert, y compris le contrôle « pas de code Firebase sans configuration ».
- Contrôle de rendu sur téléphone (375 px) et en thème clair.

## Laissé au constructeur

- Le découpage exact des composants Astro et le nom des classes CSS.
- La rédaction de chaque phrase « comment », à partir des notes ; chaque phrase est relue par un second passage avant fusion.
- Le choix de la « prochaine entrée conseillée » d'une carte (proposition : la moins chère des manquantes à portée).
- L'ordre des familles (proposition : par palier le plus bas).

## Décisions de conception à vérifier par le propriétaire

1. Adresse `/collections/` et titre « Montures et mascottes ».
2. Les cinq paliers de `realistes.md` servent d'échelle d'effort, à la place de « 5 min / une soirée » de la maquette : la base ne donne pas de durées.
3. Les montures payantes ou fermées restent dans le catalogue (on peut les posséder et vouloir les cocher), repliées et jamais proposées.
4. Fichier de catalogue séparé plutôt qu'une section de `site_catalogue.yaml`.
5. Noms d'épopée masqués tant que le chapitre n'est pas atteint.
6. Une entrée dont on ne connaît ni la quête ni la quête d'ouverture n'est jamais proposée dans « À ma portée ».
7. Les montures de palier 4 et 5 n'ont pas de phrase propre : elles reprennent celle de leur famille.
8. Pas de coordonnées pour les marchands dans cette version.
9. Les montures d'événement saisonnier ne sont jamais proposées.
