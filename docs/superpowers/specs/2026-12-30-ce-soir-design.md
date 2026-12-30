# Page « Ce soir » — conception

Date : 2026-12-30. État : à valider.

Maquette de référence : `.superpowers/brainstorm/ce-soir/ce-soir-f.html` (jetable, ignorée par git, données fictives). Les six pistes explorées sont dans `maquettes.html`, même dossier.

## Intention

Le site dit ce qui est à portée d'un joueur, mais pas **quoi faire maintenant**. Un parent qui a une heure le soir doit ouvrir une page, voir en un écran ce qui vaut le coup ce soir, le cocher, et constater au fil des semaines qu'il avance.

Deux natures de choses à faire, que la page sépare :

- **ce qui se répète** (missions aléatoires, Mini Cactpot, carnets de la semaine) : le jeu le remet à zéro chaque jour ou chaque semaine. Une coche d'hier ne vaut plus ce soir, mais elle reste dans l'historique ;
- **ce qui avance** (déblocages, épopée, vents éthérés) : fait une fois, coché pour toujours. Ce sont les coches que le site a déjà.

## Buts

Décidés par le propriétaire du site les 2026-12-29 et 2026-12-30 :

- Une page « Ce soir » qui couvre cinq objectifs : monter en niveau (avec le donjon sans fond et les missions aléatoires adaptés au niveau), débloquer les donjons et raids manquants, préparer la prochaine extension (les deux prochaines choses à faire), débloquer de la qualité de vie, se faire une soirée Gold Saucer.
- Le format de la maquette F : des indicateurs de régularité, un carnet de ce qui se répète sur les sept derniers soirs, une tuile par objectif.
- Les remises à zéro sont gérées par le site : ce qui a été coché hier est de nouveau à faire ce soir.
- L'historique sert à quelques statistiques.
- **Sur un écran 1080p ou 1440p, navigateur en plein écran, toute la page tient sans défilement.**
- **L'historique est synchronisé avec le compte dès la première version**, comme les coches.

## Hors périmètre

- Un plan minuté de la soirée et des durées par activité (maquette A) : la base n'a pas de durées fiables.
- Le choix d'un « objectif du soir » qui filtrerait la page : les cinq tuiles sont toujours là.
- Toute lecture automatique de l'état du personnage (Lodestone) : le joueur coche lui-même.
- Plusieurs personnages, notifications, rappels.
- La synchronisation du profil et du choix des lignes du carnet : ils restent dans le navigateur.
- Le suivi en direct entre deux appareils ouverts : comme les coches, on se met d'accord à l'arrivée sur la page.
- Des compteurs de gils, de points du Gold Saucer ou de temps de jeu.

## À éviter absolument

- Une page qui donne un sentiment de devoir : pas de rouge, pas de « manqué », pas d'alerte quand une série s'arrête. Un soir sans jeu est une case en pointillés, rien de plus.
- Un nom de mission, de quête, de PNJ ou une heure inventés. Les noms viennent des données du jeu ; les phrases de conseil ne disent que ce que la base confirme.
- Un visiteur sans compte dont le navigateur contacte Firebase à cause de cette page.
- Un joueur qui peut lire ou écrire l'historique d'un autre ; un compte supprimé dont l'historique reste en base.
- Un historique du compte qui reste lisible dans le navigateur après la déconnexion.
- Une page Confidentialité qui ne mentionne pas l'historique : il dit **quels soirs le joueur a joué**, c'est une donnée personnelle de plus.
- Une même activité affichée à deux endroits de la page.

## Contraintes

- Site statique Astro ; `site/src/data/*.json` est généré par `tools/site_data.py` à partir de `tools/site_catalogue.yaml`, des données du jeu (`data/cache/`) et de `.kb/`. On ne l'édite pas à la main.
- Les coches uniques passent par `site/src/lib/profil.ts` (`estFait`, `marquerFait`, événement `ff14g:fait`) et le moteur pur `site/src/lib/coches.ts` (liste locale ou liste du compte, jamais mélangées ; la base fait référence quand on est connecté).
- Le compte est facultatif à la construction : sans configuration Firebase, aucun code Firebase (alias `@compte/*` dans `site/astro.config.mjs`). Firestore en version allégée (`firebase/firestore/lite`).
- Le profil ne connaît que le niveau, le chapitre d'épopée et l'essai gratuit. Il ne connaît pas la quête en cours.
- Heures de remise à zéro, d'après `.kb/game/systemes/roulettes/reinitialisation.md` : quotidien à 15:00 UTC `[V]`, hebdomadaire le mardi à 08:00 UTC `[R]`. La conversion en heure de Paris y est `[M]` : le site ne l'écrit donc pas en dur, il convertit l'instant UTC dans le fuseau du navigateur.
- La base décrit le patch 7.58. L'extension Evercold (8.0, 2027-02-23) changera les paliers de niveau : tout ce qui dépend d'un niveau vit dans le catalogue, pas dans le code.
- Les textes éditoriaux ajoutés au catalogue doivent être relus par le propriétaire (règle de `CLAUDE.md`).

## Approches envisagées

**Forme de la page.** Cinq maquettes ont été montrées : A feuille de route minutée, B cockpit en tuiles, C trois choses, D carnet de la semaine, E pistes parallèles. Le propriétaire a retenu un mélange de B et D (maquette F), puis demandé qu'il tienne sur un écran. A est écartée faute de durées fiables ; C et E cachent ce qui se répète, que le propriétaire veut garder à l'œil.

**Où vit l'historique.**

1. **Synchronisé avec le compte dès le départ — retenue (choix du propriétaire).** Les statistiques suivent le joueur partout.
2. Navigateur seul d'abord, synchronisation plus tard — écartée par le propriétaire.
3. Dans la liste de coches existante — écartée : la liste grossirait chaque soir et mélangerait deux natures de coches.

**Comment synchroniser (choix du concepteur, à confirmer à la relecture).** Un second document par joueur, mais **le même moteur** que les coches : une entrée d'historique est une chaîne, l'historique est un ensemble de chaînes, donc `creerCoches` sait déjà le gérer (deux listes séparées, base de référence, écritures en file, retour arrière sur refus). Il suffit de lui passer ses clés de stockage en option. L'autre voie, un document structuré jour par jour avec son propre moteur, demanderait de réécrire et de retester toute la logique de synchronisation pour un gain nul à cette échelle.

## Conception

### La page

- Adresse `/ce-soir/`, première entrée de la navigation (`Base.astro`). L'accueil ne change pas.
- À partir de 1250 px de large : deux colonnes, comme la maquette F. À gauche, le bandeau d'indicateurs puis le carnet « Ce qui se répète ». À droite, « Ce qui avance » : six tuiles sur deux colonnes.
- Cette page dépasse la largeur habituelle du site (72 rem) et sa taille de texte suit la largeur de la fenêtre, pour garder la même composition en 1080p et en 1440p. Mesures à tenir, en-tête du site compris : la page tient dans 1920 × 940 et dans 2560 × 1300. Pour cela : **au plus huit lignes dans le carnet et deux étapes par tuile**.
- Sous 1250 px : une colonne, défilement normal. Sous 700 px, le carnet ne montre que la colonne du soir, et résume les six soirs précédents par une rangée de points.
- La ligne du titre porte la date et les deux prochaines remises à zéro, à l'heure du navigateur.
- Profil non réglé : la page invite à le régler (bouton existant) et n'affiche ni tuiles ni lignes dépendant du niveau.

### Le temps du jeu

Module pur, sans DOM, testé :

- **jour de jeu** d'un instant : la date UTC de (instant − 15 h). Un soir joué de 21 h à 1 h du matin est un seul jour de jeu ;
- **semaine de jeu** : commence le mardi à 08:00 UTC ;
- prochaine remise à zéro quotidienne et hebdomadaire.

Les deux heures sont des données générées (catalogue), pas des constantes dans le code.

### Ce qui se répète : le carnet

- Colonnes : les sept derniers jours de jeu, celui du soir en dernier, plus une colonne de régularité. **Seule la colonne du soir se coche** ; le passé est en lecture.
- Lignes : des « rendez-vous », décrits dans une nouvelle section `ce_soir.rendez_vous` de `tools/site_catalogue.yaml`. Pour chacun : identifiant stable, rythme (`jour` ou `semaine`), ce qui l'ouvre (une entrée existante du catalogue, dont le niveau et le chapitre viennent du jeu, ou à défaut un niveau), une plage de niveaux facultative, une fenêtre d'ouverture facultative dans la semaine, une phrase courte, la note de la base.
- Première liste, à faire confirmer par la base ligne à ligne : mission aléatoire « gain de niveaux » et les autres missions aléatoires selon le niveau (`.kb/game/systemes/roulettes/lesquelles-faire-selon-niveau.md`), Mini Cactpot, quêtes des peuples alliés, contrats de chasse, une série de donjon sans fond adaptée au niveau, « épopée : au moins une quête » (habitude personnelle, pas une remise à zéro du jeu) ; à la semaine : Aventures imaginaires de Khloe, Carnet d'objectifs, Rapport de mode, livraisons personnalisées.
- Les noms des missions aléatoires se lisent dans les données du jeu (XIVAPI, `language=fr`), jamais saisis à la main.
- Ce qui ouvre un rendez-vous : une entrée du catalogue, plusieurs (l'une suffit), ou aucune. Les missions aléatoires n'ont pas d'entrée : leur niveau suffit, et la phrase de la ligne rappelle la condition que donne la base. Les peuples alliés tiennent en **une seule ligne** « Quêtes des peuples alliés », ouverte par n'importe laquelle des vingt séries de la catégorie `allies`.
- Une ligne est proposée dès que le rendez-vous est à portée du profil (niveau, chapitre, essai). Si ce qui l'ouvre n'est pas coché, elle porte la mention « à débloquer » avec un lien vers l'entrée ; cocher la ligne coche aussi cette entrée, puisqu'on ne peut pas l'avoir faite sans l'avoir ouverte. Un joueur qui n'a jamais rien coché sur Parcours a donc un carnet dès le premier soir.
- Le site choisit huit lignes au plus par défaut, dans l'ordre du catalogue ; « Choisir mes lignes » permet d'en retirer ou d'en ajouter, dans la limite de huit. Ce choix reste dans le navigateur.
- Une ligne à la semaine est faite pour toute la semaine de jeu dès qu'elle est cochée un soir ; elle affiche un mot d'état à la place des six cases passées. En dehors de sa fenêtre d'ouverture, sa case du soir est en pointillés.
- Toutes les lignes à la semaine suivent la semaine de jeu (mardi 08:00 UTC). Une fenêtre d'ouverture se donne **au jour de jeu près, sans heure** : le Rapport de mode « ouvre vendredi », rien de plus précis, parce que la base n'a son heure qu'en `[M]`.
- **Le Méga Cactpot n'a pas de ligne dans la première version** : son cycle va de tirage en tirage, le samedi, et l'heure européenne du tirage est `[?]` dans la base. Il reste une étape à ouvrir dans la tuile Gold Saucer. Il aura sa ligne quand l'heure sera vérifiée ; le catalogue prévoit pour cela un début de cycle propre à un rendez-vous.
- Régularité par ligne : au jour, « n soirs sur m » sur trente jours, m étant le nombre de soirs joués ; à la semaine, quatre cases pour les quatre dernières semaines.

### Ce qui avance : les tuiles

Les étapes des tuiles sont des entrées du catalogue qui existent déjà : les cocher ici, c'est la même coche que sur Parcours ou Vol. Chaque tuile montre ses **deux premières étapes à portée et non cochées**, une barre d'avancement, et un lien vers la page détaillée. Une étape cochée laisse la place à la suivante.

| Tuile | D'où viennent les étapes | Avancement |
|---|---|---|
| Par quoi commencer | Aucune étape : une phrase composée par gabarit à partir du premier rendez-vous du jour non coché, puis de la première étape de « Monter en niveau » | — |
| Monter en niveau | Table de paliers du catalogue (`ce_soir.paliers`) : pour une plage de niveaux, les entrées à ouvrir (donjon sans fond du palier) et le rendez-vous à ajouter au carnet | Niveau du profil vers le plafond de son extension |
| Donjons et raids manquants | Entrées de la catégorie `missions` (type `mission`) et de la catégorie `raids` (type `serie`), réunies, triées par priorité puis niveau | Cochées sur à portée ; « n plus tard » pour le reste |
| Préparer la prochaine extension | Lien vers le chapitre d'épopée du profil (non cochable), puis zones de vol de l'extension en cours non terminées | Chapitres d'épopée de l'extension en cours |
| Qualité de vie | Entrées `essentiel` puis `utile` des catégories `depart`, `equipement`, `rendezvous`, `metiers` | Cochées sur à portée |

**Une entrée n'appartient qu'à une tuile.** Quand elle pourrait aller dans plusieurs, l'ordre est : Monter en niveau (paliers), Soirée Gold Saucer (liste nommée), Donjons et raids, Qualité de vie. `tools/site_data.py` fait ce partage et le site le reçoit tout fait. Une entrée à ouvrir dans une tuile, puis sa ligne au carnet une fois ouverte, ne sont pas un doublon : l'une se fait une fois, l'autre revient.

La tuile « Préparer la prochaine extension » prend son titre par gabarit : « Préparer » suivi du nom de l'extension suivante quand `meta.extensions` la connaît, « Terminer » suivi du nom de l'extension en cours sinon (joueur en Dawntrail : Evercold n'est pas dans les données). Sans zone de vol (A Realm Reborn), elle n'a que le lien vers l'épopée. Pour un essai gratuit arrivé à son plafond, elle le dit en une phrase et renvoie à la page existante. Aucun texte éditorial nouveau pour cette tuile.

La tuile « Monter en niveau » porte un bouton « +1 niveau » qui met le profil à jour sans ouvrir la fenêtre du profil : sans lui, la barre et l'indicateur « niveaux gagnés » resteraient figés tant que le joueur n'y pense pas.
| Soirée Gold Saucer | Liste d'entrées nommée dans le catalogue (`ce_soir.gold_saucer`) | Cochées sur la liste |

Quand une étape ouvre un rendez-vous (Pilier des Cieux, livraisons personnalisées), la cocher fait apparaître la ligne parmi celles qu'on peut ajouter au carnet. Une tuile sans étape restante le dit en une phrase et garde son lien.

### L'historique

- Une entrée est une chaîne : `AAAA-MM-JJ` (jour de jeu), un séparateur, puis l'une de trois choses : l'identifiant d'un rendez-vous coché ; un marqueur « soir joué », écrit à la première coche du jour sur cette page, y compris une étape de tuile (un soir passé à ouvrir un donjon compte) ; le niveau du profil, écrit à la première coche du jour et à chaque « +1 niveau ».
- Le niveau n'est pas synchronisé (le profil reste local) : si deux appareils notent deux niveaux pour un même jour, le plus haut fait foi. Les niveaux gagnés sur une période sont le plus haut niveau de la période moins le plus haut d'avant, jamais moins de zéro.
- L'historique est un ensemble de chaînes, géré par une seconde instance du moteur de `coches.ts`, auquel on ajoute en option ses clés de stockage (aujourd'hui des constantes). Comportement identique aux coches : liste locale sans compte ; connecté, la base fait référence, lue à l'arrivée sur la page ; deux listes jamais mélangées ; retour arrière et message si la base refuse.
- En base : collection `journal`, un document par compte, champs `ids` et `maj`, mêmes règles que `coches/{uid}` avec une borne de taille propre. Accès par un module frère de `coches-distant.ts`, derrière un alias `@compte/journal` vide quand le site est construit sans compte.
- On garde 400 jours. Les entrées plus anciennes sont retirées à la synchronisation.
- La suppression du compte efface aussi ce document (`suppression.ts`), avec la même remise en place si la suppression du compte échoue.
- La reprise des coches du navigateur dans le compte, proposée sur `/compte/`, s'étend à l'historique.

### Les indicateurs

Tous calculés à l'affichage à partir de l'historique, par des fonctions pures testées :

- soirs de suite (un soir = un jour de jeu qui porte le marqueur « soir joué » ; la série tient si le dernier soir est aujourd'hui ou hier) et record ;
- soirées du mois et du mois précédent ;
- niveaux gagnés dans le mois ;
- rendez-vous de la semaine passée tenus, sur ceux affichés.

### Textes et règles du dépôt à mettre à jour

- Page Confidentialité : l'historique, ce qu'il contient, où il est gardé, comment l'effacer.
- `CLAUDE.md` et `site/README.md` : `/ce-soir/` rejoint les pages qui contactent Firebase pour un joueur connecté ; la nouvelle collection.
- `firestore.rules` et ses tests à l'émulateur (`task regles:test`). Leur publication (`task regles:deploy`) reste une action du propriétaire.

### Vérification

- Tests des fonctions pures : temps du jeu (bords de 15:00 UTC et du mardi 08:00 UTC), indicateurs, choix des lignes et des étapes.
- Tests du moteur avec les nouvelles clés : les deux instances ne se marchent pas dessus.
- Tests des règles Firestore pour `journal/{uid}`.
- `uv run tools/site_data.py` signale un rendez-vous ou un palier qui nomme une entrée inconnue ; `task verify` reste vert, y compris le contrôle « pas de code Firebase sans configuration ».
- Rendu contrôlé dans un navigateur à 1920 × 940 et 2560 × 1300 (pas de défilement), puis à 375 px.

## Laissé au constructeur

- Le découpage en composants et fichiers, les noms des champs générés, le séparateur des entrées d'historique, la borne de taille du document.
- Les gabarits de phrase de « Par quoi commencer », tant qu'ils n'affirment rien que la base ne dit pas.
- La forme du réglage « Choisir mes lignes » (fenêtre comme le profil, ou panneau).
- La manière de lire les noms des missions aléatoires dans les données du jeu (`tools/cache_jeu.py`).

## Choix du concepteur, à contester à la relecture

1. Même moteur que les coches, second document `journal/{uid}`.
2. Seule la colonne du soir se coche ; on ne corrige pas un soir passé.
3. Huit lignes au plus dans le carnet, deux étapes par tuile, pour tenir sur l'écran.
4. Le choix des lignes n'est pas synchronisé.
5. « Épopée : au moins une quête » est une ligne du carnet, bien que le jeu ne la remette pas à zéro.
6. Les heures de remise à zéro s'affichent dans le fuseau du navigateur.
7. Historique gardé 400 jours.
8. Pas de sélecteur d'objectif ni de durée : la tuile « Par quoi commencer » en tient lieu.
9. Pas de ligne Méga Cactpot tant que l'heure européenne du tirage n'est pas vérifiée ; le Rapport de mode « ouvre vendredi », sans heure.
10. Une seule ligne pour tous les peuples alliés.
11. Une ligne à portée s'affiche même si son déblocage n'est pas coché ; la cocher coche aussi le déblocage.
12. Un bouton « +1 niveau » sur la tuile « Monter en niveau ».
13. Un soir compte comme joué dès qu'on coche quoi que ce soit sur cette page, carnet ou tuile.
14. Une entrée n'appartient qu'à une tuile, dans l'ordre : niveau, Gold Saucer, donjons et raids, qualité de vie.
