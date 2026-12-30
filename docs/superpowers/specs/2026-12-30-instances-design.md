# Guide des donjons, raids et défis — conception

Date : 2026-12-30. État : à valider.

Maquette de référence : `.superpowers/brainstorm/instances/maquette-finale.html` (sommaire, un donjon, un défi, avec les vraies cartes en fond). Les cinq pistes explorées sont dans `maquettes.html`, même dossier. Elle est jetable, ignorée par git, et son contenu est **un exemple écrit de mémoire, non vérifié** : on en reprend la forme, jamais les textes ni les schémas.

Vocabulaire de ce document : une **instance** est un donjon, un défi ou un raid ; une **fiche** est le fichier de données qui décrit une instance ; une **phase** est un moment d'un combat qui demande une réaction précise.

## Intention

Le site dit quoi débloquer, mais rien sur ce qui se passe une fois entré. Un parent qui joue une heure le soir veut :

1. **avant d'entrer**, lire en quelques minutes ce qui l'attend, pour son rôle et pour la difficulté qu'il vise ;
2. **pendant le combat**, garder sous les yeux un rappel visuel qu'il comprend d'un coup d'œil, sans toucher à la page : ses mains sont sur le jeu.

Les deux moments sont servis par la même page, en deux vues : **Lire** et **Rappel**.

## Buts

Décidés par le propriétaire du site le 2026-12-30 :

- Une page par instance qui guide le joueur **selon son rôle** (tank, soigneur, DPS) et **selon la difficulté**.
- La page dit **comment débloquer** l'instance pour la difficulté choisie.
- La page montre **la carte du donjon**, **la carte de chaque boss**, et un **guide graphique phase par phase**.
- Forme retenue : la piste E. Vue « Lire » = fiche complète, lue de haut en bas. Vue « Rappel » = toutes les phases d'un boss sur un écran, un schéma et une ligne courte pour le rôle choisi, rien à cliquer pendant le combat.
- Une page d'entrée (piste D) où l'on choisit l'instance et où l'on voit ce qui est ouvert pour soi.
- Contenu en **fiches structurées** : le site dessine les schémas à partir d'une description, il ne reçoit pas d'images dessinées à la main.
- Premier lot, qui couvre tous les cas de la page :

| Instance (nom officiel FR) | Type | Versions du jeu (ligne `ContentFinderCondition`) | Carte du jeu |
|---|---|---|---|
| Sastasha | donjon | normal (4 : niv. 15) ; brutal (28 : niv. 50, IL 80) | `s1d1/00` ; `s1d7/00` |
| le Cratère des tisons | défi | normal (56 : niv. 20) ; brutal (59 : IL 49) ; extrême (63 : IL 70) | `w1fa/00` pour les trois |
| Alexander - Le Poing du Père | raid à 8 | normal (112 : niv. 60, IL 170) ; sadique (116 : IL 190) | `d2a1/00` pour les deux |

Ces valeurs ont été lues dans XIVAPI v2 le 2026-12-30 `[O]`.

## Hors périmètre

- Les autres instances : elles viendront fiche par fiche, sans changement de code.
- Une liste de toutes les instances du jeu dans le sommaire : il ne montre que celles qui ont une fiche.
- Le fatal (*Ultimate*), le chaotique, les donjons sans fond, les donjons à embranchements, Eurêka, Bozja.
- Une chronologie minutée des combats, des barres de temps, des rotations par job, des conseils d'équipement.
- Un rôle plus fin que tank, soigneur, DPS (mêlée ou distance, premier ou second tank) : la consigne le précise dans son texte quand il le faut.
- La synchronisation du rôle choisi avec le compte : il reste dans le navigateur.
- Toute lecture automatique de l'état du personnage.
- Un éditeur de schémas dans le site : les fiches s'écrivent dans le dépôt.

## À éviter absolument

- **Une mécanique, un nom d'action, un PNJ, un lieu ou une coordonnée écrits de mémoire.** Chaque phase vient d'une source lue et porte son étiquette de fiabilité.
- Une étiquette `[M]` ou `[?]` présentée comme un fait : elle se voit sur la page.
- Une icône, une capture ou un logo de Square Enix. Les marques d'un schéma (boss, dangers, jetons, flèches) sont des formes géométriques dessinées par le site. Seules les cartes du jeu sont reprises, y compris comme fond des schémas.
- Un appel réseau à l'exécution ajouté par ces pages, en dehors de ce que le site fait déjà pour les coches d'un joueur connecté.
- Une vue Rappel qui demande un clic ou un défilement pendant un combat sur un écran d'ordinateur.
- Un joueur occasionnel envoyé sans avertissement dans un contenu difficile (extrême, sadique, irréel).
- Un texte d'histoire : pas de résumé d'intrigue, pas de dialogue. Le nom de l'instance et de ses boss est celui que le jeu affiche.
- Un `site/src/data/*.json` édité à la main.

## Contraintes

- Site statique Astro ; `site/src/data/*.json` est généré par `tools/site_data.py` à partir des données du jeu (`data/cache/`, remplies par `tools/cache_jeu.py`), de `tools/site_catalogue.yaml` et de `.kb/`.
- Les cartes passent par `tools/cartes.py` : téléchargées depuis XIVAPI, réduites, copiées dans `site/public/cartes/` (ignoré par git). Le composant `BoutonCarte.astro` les affiche déjà pour les zones.
- La base suit `.kb/CONVENTIONS.md` ; `uv run tools/kb_index.py && uv run tools/kb_check.py` doit finir sur `0 erreur(s)`.
- Noms français officiels lus dans XIVAPI v2 (`language=fr`), suivis de l'anglais.
- Public : français, pas de jargon de raid sans explication.
- La base décrit le patch 7.58 ; Evercold (8.0) sort le 2027-02-23.
- Le profil du joueur (`site/src/lib/profil.ts`) connaît son niveau, son chapitre d'épopée et l'essai gratuit, pas son rôle.

## Façons de construire envisagées

1. **Fiches structurées (retenue par le propriétaire).** Un fichier de données par instance ; le site en tire les deux vues, le filtre par rôle et par difficulté, et dessine les schémas. Coût : un format et un dessinateur à écrire avant la première fiche.
2. **Notes en prose** avec un schéma dessiné à la main par phase. Écartée : une prose ne se filtre pas par rôle, ne donne pas la vue Rappel, et les dessins ne tiennent pas au-delà de quelques instances.
3. **Schémas importés d'un outil de la communauté.** Écartée : ces outils utilisent les icônes du jeu.

Pour la forme de la page, cinq pistes ont été maquettées (A fiche longue, B pas à pas, C la carte d'abord, D sommaire, E fiche + rappel). E a été retenue parce que le propriétaire lit avant d'entrer **et** garde la page sous la main pendant le combat ; B a été écartée parce qu'elle demande de cliquer en plein combat.

## Ce qui a été décidé

### Les difficultés dépendent de l'instance

Le sélecteur de difficulté n'est pas une liste fixe. Il montre les versions que le jeu connaît pour cette instance : normal et brutal pour un donjon ; normal, brutal, extrême, irréel pour un défi ; normal et sadique pour un raid. Une version sans contenu dans la fiche n'apparaît pas.

Deux cas à porter par le même format :

- **même combat, plus dur** (défis, raids) : la version difficile reprend des phases de la version normale, en modifie, en ajoute. La page signale les phases propres à la difficulté choisie (bord orange dans la maquette) ;
- **autre instance sous le même nom** (Sastasha brutal) : autre carte, autres boss. Rien n'est partagé.

Extrême, sadique et irréel portent un avertissement clair et sobre : contenu difficile, à faire en groupe organisé, plusieurs soirées d'essais. Toutes les notes et tous les résumés d'index de la base qui disent l'extrême, le sadique ou l'irréel « hors périmètre » sont reformulés : difficile, facultatif, mais guidé. Cela touche une dizaine de notes (`types-de-defis.md`, `sadique-et-fatal.md`, les listes de défis par extension, `raids/carrefour.md`, les index `systeme-raids` et `systeme-donjons`…). Le fatal, le chaotique et les donjons alternatifs restent hors périmètre.

### La fiche

Une fiche par instance, dans la base, sous un nouveau domaine `instances`. Elle contient :

- l'instance : type, et pour chaque difficulté le numéro de ligne `ContentFinderCondition` (d'où viennent nom, niveau, IL, nombre de joueurs, carte) ;
- le déblocage par difficulté : les étapes, dans l'ordre, avec la quête (par son numéro dans les données du jeu quand elle existe) ; ce que le jeu ne donne pas est écrit avec sa source et son étiquette ;
- pour un donjon : le trajet (une suite de points sur la carte), les étapes notables du trajet, et pour chaque boss sa salle (un point et un zoom sur la carte) ;
- pour chaque boss et chaque difficulté, ses phases dans l'ordre. Une phase a : un titre, « quand elle arrive », une description du schéma, et pour chacun des trois rôles une **consigne longue** (une à deux phrases) et une **consigne courte** (40 caractères au plus) ; elle peut avoir à la place une consigne commune « tout le monde » ;
- pour chaque phase : sa source (ancre dans `sources/`) et son étiquette de fiabilité ;
- patch et date de mise à jour.

**Description d'un schéma.** Le fond est **la vraie carte du jeu, recadrée sur la salle du boss** (décidé par le propriétaire le 2026-12-30) : on y voit la forme réelle de la salle, sa taille, son orientation et ses accès. Le nord est en haut, comme sur la carte. Par-dessus, le site dessine : le boss (position, direction du regard), des zones de danger (cercle, cône, bande, anneau), des zones sûres, des objets à détruire ou à toucher (avec une étiquette courte), des flèches de déplacement, et la place de chaque rôle (un ou plusieurs jetons par rôle). Positions en pourcentage du recadrage. Les marques doivent rester lisibles sur le fond clair de la carte. Un schéma issu d'une source écrite porte la mention « schéma indicatif » : la mécanique est sourcée, sa mise en image et les placements par rôle sont une interprétation relue par le propriétaire. Ce vocabulaire suffit pour le premier lot ; il s'étendra quand une fiche en aura besoin.

Chaque instance a aussi une courte note carrefour dans la base, pour que `kb_search.py` la trouve et que l'index la couvre.

### La page d'une instance

- En-tête : type, extension, nom officiel FR puis EN, et les faits de la difficulté choisie (niveau, IL, joueurs, Renforts possibles ou non).
- Trois réglages : **vue** (Lire, Rappel), **rôle**, **difficulté**. Le rôle est gardé dans le navigateur et vaut pour toutes les instances. La difficulté et la vue sont dans l'adresse, pour qu'un lien ouvre la bonne.
- **Vue Lire**, dans l'ordre : débloquer cette difficulté ; pour un donjon, la carte avec le trajet et les boss numérotés, et les consignes de trajet du rôle ; puis chaque boss : sa salle sur la carte, puis ses phases, chacune avec son schéma et la consigne longue du rôle choisi. Les consignes des autres rôles sont repliées, pas absentes.
- **Vue Rappel** : un onglet par boss (et la carte pour un donjon). Pour le boss choisi, toutes ses phases en vignettes numérotées : titre, schéma, consigne courte dans la couleur du rôle. Sur un écran 1080p en plein écran, **jusqu'à huit vignettes tiennent sans défilement** ; un combat plus long est découpé en parties, chacune dans son onglet. Sur téléphone, les vignettes passent sur deux colonnes et le défilement est admis.
- Dans les schémas, le jeton du rôle choisi est mis en avant, les autres estompés.
- Une légende des couleurs (danger, zone sûre, boss, trois rôles). La couleur n'est jamais le seul signal : lettre dans le jeton, texte alternatif sur chaque schéma.
- Chaque phase montre son étiquette de fiabilité, comme le reste du site.

### Le sommaire

Liste des instances qui ont une fiche, groupées par extension, triées par niveau. Chaque ligne : niveau, nom, type, nombre de joueurs, et une pastille par difficulté. Une pastille a un **état** parmi trois, et peut porter en plus la **marque « difficile »** (extrême, sadique, irréel), qui ne remplace jamais l'état :

- **ouverte** : le site peut le prouver, par le chapitre d'épopée du profil ou par une coche existante ;
- **à débloquer** : le site sait que la condition n'est pas remplie (niveau, chapitre, coche absente) ;
- **neutre** : le site ne peut pas savoir. La pastille donne alors la condition (« niv. 50 · 1 quête ») sans dire ouverte ni fermée.

Les coches du site portent sur des entrées du catalogue (`p:<id>`), pas sur des quêtes du jeu. Quand le déblocage d'une difficulté du lot est une quête sans entrée au catalogue, on ajoute l'entrée à `tools/site_catalogue.yaml` (choix éditorial, relu par le propriétaire) ; quand il n'y a pas de quête, la pastille reste neutre.

Filtres : type d'instance, « à ma portée » (niveau et chapitre du profil). Une version difficile ouverte est « à ma portée » et garde sa marque. Entrée « Donjons » dans la navigation du site.

### Les cartes

La carte d'un donjon suit le circuit des cartes de zone. Le jeu n'a pas de carte par boss : la « carte d'un boss » est un recadrage de la carte de l'instance sur sa salle, et ce même recadrage sert de fond à tous les schémas de ce boss. Le trajet, les numéros des boss et les salles sont posés par-dessus par le site.

Vérifié le 2026-12-30 sur les trois cartes du lot (essais dans `.superpowers/brainstorm/instances/fonds-cartes.jpg`) :

- les cartes d'origine font 2048 × 2048 ; une salle de boss y occupe 200 à 300 pixels de côté. Recadrée à cette taille, elle reste lisible. **Le recadrage se fait donc sur l'original**, pas sur la version réduite à 1024 que `tools/cartes.py` produit aujourd'hui pour les zones ;
- la carte donne la forme de la salle (irrégulière pour Sastasha, ronde pour le Cratère des tisons, carrée pour Alexander) et ses accès. Elle ne montre **pas** le décor ni les marques au sol que le joueur voit en jeu : un repère de ce genre, quand une mécanique en dépend, est dessiné par le site comme un objet du schéma ;
- chaque carte du lot n'a qu'un étage (`/00`).

### Le contenu du premier lot

Les trois fiches font partie du projet. Pour chacune : lire des sources (ordre de préférence de `.kb/CONVENTIONS.md`), les compiler dans `sources/game/`, écrire les phases, lire les noms d'actions FR dans XIVAPI. Une phase recoupée par deux sources porte `[V]`, sinon `[R]`. Le propriétaire relit chaque fiche avant publication.

## Mes choix, à vérifier en lisant

Ces points n'ont pas été discutés ; je les ai tranchés.

1. **Le raid du lot est Alexander - Le Poing du Père**, premier raid du jeu qui existe en sadique.
2. **Les cartes de donjon sont couvertes par l'exception « cartes de zone »** de `CLAUDE.md` (même nature, même circuit, site non commercial). La phrase de `CLAUDE.md` est élargie pour le dire.
3. **Le rôle n'est pas synchronisé avec le compte** et ne fait pas partie du profil : une simple préférence du navigateur. Sans choix, la page montre le tank.
4. **Adresses** : `/instances/` pour le sommaire, `/instances/<slug>/` par instance. Sastasha brutal vit sur la page de Sastasha, comme une difficulté.
5. **Limite de huit vignettes** par écran en vue Rappel, et 40 caractères par consigne courte, contrôlés par `kb_check.py`.
6. **« Ouvert pour vous »** se déduit du niveau, du chapitre et des coches du site, avec un état neutre quand le site ne peut pas savoir. Les pages d'instance n'ont pas de case à cocher ; les déblocages manquants s'ajoutent au catalogue, donc au Parcours.
7. **Les positions sur la carte** (trajet, salles, cadre du recadrage) sont posées à l'œil sur l'image : ce sont des repères de dessin, pas des coordonnées du jeu, et la page ne les affiche pas en chiffres.
8. **Les noms des boss** sont affichés tels que le jeu les donne, sans masquage anti-spoiler ; aucun texte d'histoire autour.
9. **« Hors périmètre »** est retiré partout dans la base pour l'extrême, le sadique et l'irréel, pas seulement dans deux notes.
10. **« Difficile » est une marque**, pas un état : un extrême déjà débloqué est ouvert *et* marqué difficile.
11. **`CLAUDE.md` et `.kb/CONVENTIONS.md`** sont mis à jour : nouveau domaine `instances`, pages qui lisent les coches.

## Laissé à qui construit

- Le format exact de la fiche (YAML attendu, noms des champs) et son emplacement précis sous `.kb/game/instances/`.
- Comment `kb_check.py` valide une fiche et comment `site_data.py` la joint aux données du jeu ; quelles tables ajouter à `cache_jeu.py` (au moins `ContentFinderCondition`).
- Si la quête de déblocage se lit dans les données du jeu (champ à vérifier dans XIVAPI) ou se saisit dans la fiche.
- Le dessinateur de schémas (SVG) et son découpage en composants ; les tests (outils Python, fonctions JavaScript pures).
- La mise en plein écran de la vue Rappel sur téléphone.
- Les étages multiples d'une carte de donjon, quand une instance en a (aucune dans le lot).
- Comment `tools/cartes.py` produit les recadrages à partir de l'original.
- La mise en page fine, dans le style actuel du site.

## Réussite

- Les trois instances du lot ont leur page, dans toutes leurs difficultés, avec déblocage, carte, boss et phases.
- Changer de rôle change les consignes et les jetons mis en avant ; changer de difficulté change le déblocage et les phases.
- En vue Rappel, sur un écran 1080p, un boss tient sur un écran sans défilement.
- Chaque phase publiée a une source lue et une étiquette ; `kb_check.py` finit sur `0 erreur(s)` ; `task verify` passe.
- Ajouter une quatrième instance ne demande qu'une fiche et ses sources.

## Écarts décidés à l'exécution (2026-12-30)

Le document a été écrit en lisant la branche `vol-hauts-faits`, en retard de 147 commits sur `main`. À l'exécution, le plan suit les usages de `main` ; le propriétaire n'a pas encore confirmé ces points.

1. **Les fiches vivent dans `tools/instances/<slug>.yaml`**, comme les fiches de job dans `tools/jobs/`, et non sous `.kb/game/instances/`. La base garde une note carrefour par instance. La validation est faite par `tools/site_data.py` (qui s'arrête sur une fiche invalide), pas par `kb_check.py`.
2. **Chaque fiche du lot porte `brouillon: true`.** Elle n'est construite qu'avec `JOBS_BROUILLONS=1` (développement, contrôles, aperçus) et la garde de publication existante la refuse en ligne. La relecture du propriétaire consiste à retirer ce champ ; elle remplace le « relu avant publication » de ce document.
3. **L'entrée « Donjons » du menu** se place après « Collections ».
