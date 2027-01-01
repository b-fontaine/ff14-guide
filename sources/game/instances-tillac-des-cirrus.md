# Sources — fiche d'instance : Le Tillac des Cirrus et Le Tillac des Cirrus (extrême)

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire et les quêtes de la série facultative « La Complainte de Werlyt ». La fiche et la note carrefour n'en reprennent que ce que dit tillac-des-cirrus-spoiler.

Deux missions du patch 5.5 : « Le Tillac des Cirrus » et « Le Tillac des Cirrus (extrême) ».

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 5.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/c2f38826a8787c3690c5246530e5fcfd1ad28136 | 2027-01-01 | 5.5 | Ajout des deux missions, accès, échange, mission aléatoire |
| Lodestone FR — 5.55 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/f4726b6fba1f4ad20aa4007a2744911f68d7c961 | 2027-01-01 | 5.55 | Extrême : monture plus fréquente |
| Lodestone FR — 5.58 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a168a966a54f2a157fd28123e34437ca09e36677 | 2027-01-01 | 5.58 | Extrême dans l'outil de mission, monture contre 99 totems |
| Lodestone FR — 6.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/ec1ebd5869e7f913e1e99a3e4f0db60e00c076c2/ | 2027-01-01 | 6.0 | Écho dans les deux versions, coffre d'arme |
| Lodestone FR — 5.57, 6.01 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index) | 2027-01-01 | 5.57 à 7.58 | Recherche du nom de la mission dans chaque note : aucune mention |
| XIVAPI v2 (`language=fr` et `en`) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/n4fh/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Missions, quêtes, actions, effets, répliques, carte |
| CGW — The Cloud Deck, The Cloud Deck (Extreme), Weapon of Choice, The Sorrow of Werlyt | https://ffxiv.consolegameswiki.com/wiki/The_Cloud_Deck (`action=raw`) | 2027-01-01 | 5.5 | Les deux combats, l'accès |
| Digital Trends — How to defeat… | https://digitaltrends.com/?p=2648482 | 2027-01-01 | 5.5, mis à jour le 2021-06-22 | Normal |
| Prima Games — Cloud Deck guide | https://primagames.com/gaming/final-fantasy-diamond-weapon-guide | 2027-01-01 | 5.5, publié le 2021-04-14 | Normal |
| Nerds & Scoundrels — The Cloud Deck | https://www.nerdsandscoundrels.com/the-cloud-deck-ffxiv/ | 2027-01-01 | 5.5, publié le 2021-04-17 | Normal ; très proche de Prima Games, non compté comme source indépendante |
| Game Ranbu (japonais) | https://gameranbu.jp/ff14/b7953685f327f0a448e0 | 2027-01-01 | 5.5, mis à jour le 2021-04-14 | Normal, ordre des attaques |
| Game8 (japonais) | https://game8.jp/ff14/381003 | 2027-01-01 | 5.5 | Extrême, un schéma à l'échelle pour presque chaque attaque |
| AkhMorning — Diamond Weapon (Ex) | https://akhmorning.com/raids/diamond-weapon | 2027-01-01 | 5.5 (page marquée 7.0) | Extrême, chronologie commentée |
| Millenium — How to unlock… | https://us.millenium.gg/guide/23356.html | 2027-01-01 | 5.5, publié le 2021-04-13 | Accès |

Non lus : Icy Veins et Thonky (pas de page à l'adresse attendue), Gamer Escape (page vide). Non regardées : les vidéos liées par CGW et AkhMorning. BossMod n'a pas de module pour ce combat.

## tillac-des-cirrus-spoiler

- Le titre de la mission n'est pas masqué : c'est un nom de lieu, qui ne dit rien de l'histoire ; la base et les notes officielles 5.5 l'écrivent sans réserve. Le `slug` est donc celui du titre.
- SPOILER : l'adversaire s'appelle Arme Diamant (*the Diamond Weapon*), BNpcName 9953 `[O]`. Son nom dit quel est le dernier adversaire de la série : la fiche porte `revelateur: true` dans les deux difficultés, par prudence.
- SPOILER : les quêtes 69516 « À la poursuite du joyau vert », 69517 « Memento Mori », 69567 « Les diamants sont immuables » (*Duty in the Sky with Diamond*) et 69568 « Toujours près de toi » (*Forever at Your Side*) ont un nom ou un PNJ évocateur : la fiche et la note ne les nomment pas. Les quêtes 69319 et 69378 ne dévoilent rien : elles sont affichées.
- Aucun objectif « Vaincre … » parmi les textes de la mission (InstanceContentTextData 26900 à 26928) : seulement des répliques `[O]`, qui racontent l'histoire. Aucune n'est reprise.
- Attaques décrites sans être nommées : Bombardement adamantin (*Diamond Rain*), Éclair de diamant (*Diamond Flash*), Tir diamantaire (*Diamond Shot*), Salve adamantine (*Diamond Shrapnel*), Sphère de diamant (*Adamant Sphere*). Armure adaptative (*Adamant Purge*) n'est donnée qu'en français.
- Le totem, les armes et la monture de l'extrême portent un nom révélateur : non repris dans la fiche.

## tillac-des-cirrus-acces

Missions `[O]` (ContentFinderCondition) :

- 781 « Le Tillac des Cirrus » (*the Cloud Deck*) : niveau 80, niveau d'objet 495, 8 joueurs, 60 minutes. Dans la mission aléatoire des défis (données et note 5.5).
- 782 « Le Tillac des Cirrus (extrême) » (*the Cloud Deck (Extreme)*) : niveau 80, niveau d'objet 510, 8 joueurs, 60 minutes. Dans la mission aléatoire des mentors seulement.
- Patch 5.5 confirmé par la note officielle `[O]`.
- Plafond d'équipement : `ItemLevelSync` vaut 0 pour les deux missions ; la feuille ParamGrow donne 530 au niveau 80, le niveau auquel elles synchronisent `[O]`. Un équipement plus fort est donc ramené à 530.
- Renforts ni Adjuration : aucun `[O]`. La feuille DawnContent ne contient ni 781 ni 782.
- « Sans restriction » : permis pour les deux (`AllowUndersized`) `[O]`. Un groupe déjà formé y joue à son vrai niveau (voir `.kb/game/systemes/defis/lancer-en-recherche-equipe.md`) `[R]`. CGW note que le normal se réussit seul avec un personnage de niveau 90 `[R]`.

Accès :

- Série « La Complainte de Werlyt » (*The Sorrow of Werlyt*), nom français lu dans la note 5.5 et dans JournalGenre 28 `[O]`. Six quêtes, chacune demandant la précédente `[O]` : 69319, 69431, 69516, 69517, 69567, 69568. Toutes de niveau 80 ; les cinq premières partent des Lacs.
- 69319 « Une bataille en rouge » (*Ruby Doomsday*), officier mhigois, Les Lacs (36.5, 31.9) ; prérequis 69297 (*Old Enemies, New Threats*), quête d'épopée `[O]`. Celle-ci est la première du patch 5.2 `[V]` (CGW : patch 5.2 ; données : elle suit 69218, *Vows of Virtue, Deeds of Cruelty*, dernière quête du 5.1).
- Normal : pendant la quête 69567, officier mhigois, Les Lacs (11.3, 22.5) `[O]` (note 5.5) ; un de ses paramètres vaut 20075, le contenu de la mission 781 `[O]`. Confirmé par CGW et Millenium `[V]`.
- Extrême : la note 5.5 dit « parler au maquettiste des Forges aux Lacs (11.5, 22.5) » après une quête masquée « ??? » `[O]` ; les données du jeu donnent (11.6, 22.6), affiché sur la page `[O]`. CGW précise : 69568, puis 69378 « Un chef-d'œuvre de technologie » (*Weapon of Choice*) `[R]`. Millenium et AkhMorning citent seulement la réussite du normal `[R]`. La quête 69378 ouvre les trois extrêmes de la série ; si elle est déjà faite, reparler au PNJ `[R]` (CGW). Elle n'est donc pas propre à cet extrême : aucune entrée au catalogue du site.
- À la sortie, l'extrême passait par l'outil de raid ; depuis la 5.58, par l'outil de mission `[O]`.
- Écho depuis la 6.0 : après un échec survenu au moins 3 minutes après le début, 10 % de plus par échec, jusqu'à 50 % en normal ; 5 %, jusqu'à 25 % en extrême `[O]`.
- Récompense de l'extrême : échange auprès de C'intana, au Mor Dhona (22.7, 6.7) `[O]` (5.5). Monture plus fréquente depuis la 5.55, encore plus depuis la 5.58, qui l'échange aussi contre 99 totems `[O]`. Deux totems par victoire, dix pour une arme `[V]` (CGW, AkhMorning).
- Aucune mécanique changée depuis la sortie d'après les notes 5.55 à 7.58 `[O]` : les guides d'avril 2021 restent valables.

Carte `[O]` : `n4fh/00`, SizeFactor 400, la même pour les deux territoires (950 et 951). Deux rectangles de 20 sur 40 unités, séparés de 20, centrés sur l'image (50 %, 50 %) : mesuré sur l'image, et 20 × 40 pour CGW `[V]`. Dans la fiche, `cote: 14` : une unité vaut 1,4 sur les schémas. La plateforme bleue est à l'ouest, la rouge à l'est `[V]` (CGW, Game8). Téléporteurs : deux par plateforme, près du bord intérieur, à 10 unités au nord et au sud du milieu (schémas de Game8) `[R]`.

Actions `[O]` (rayon, longueur et largeur en unités du jeu ; numéros normal / extrême quand on les distingue) :

| Anglais | Français | Numéros | Forme |
|---|---|---|---|
| Diamond Rain | Bombardement adamantin | 24487, 24521, 24543 | tout le groupe |
| Adamant Purge | Armure adaptative | 24474 à 24477, 24482 à 24485 | |
| Claw Swipe | Ruée de griffes | 24514, 24515 / 24537, 24538 | bande de 22 sur 42, une plateforme |
| Photon Burst | Salve photonique | 24488, 24522 / 24544 | cercle, dégâts selon la distance |
| Diamond Flash | Éclair de diamant | 24481, 24532 | bande de 40, largeur 6 |
| Homing Laser | Laser auto-guidé | 24516 / 24539 | cercle, rayon 5 |
| Code Chi-Xi-Stigma | Code Chi-Xi-Stigma | 24493 | |
| Auri Cyclone | Tornade aoranne | 24529, 24530 / 24550, 24551 | cercle, rayon 5 |
| Diamond Shot | Tir diamantaire | 24512 | extrême seulement |
| Airship's Bane | Fléau aérien | 24531 / 24552 | bande de 22 sur 42, une plateforme |
| Outrage | Indignation | 24508 / 24535 | tout le groupe |
| Auri Arts | Art martial aoran | 24525 à 24527, 24547, 24548, 24914, 24921, 24922 | bandes de largeur 10 ; cercle, rayon 16 |
| Auri Doomstead | Calamité aoranne | 24509 / 24536 | cercle, rayon 5 |
| Vertical Cleave | Fente verticale | 24528 / 24549 | tout le groupe, recul |
| Articulated Bits | Bras autonome | 24489, 24513 | |
| Aetherial Bullet | Rayon éthéré | 24491 / 24533 | bande de 40, largeur 5 |
| Flood Ray | Déluge de rayons | 24486, 24519 ; fin : 24557, 24558 | cône |
| Diamond Shrapnel | Salve adamantine | 24492, 24523, 24524 / 24545, 24546 | cercle, rayon 8 |
| Adamant Sphere | Sphère de diamant | 24900 ; impact 24517, 24540 ; cercle vide 24518, 24541 | cercle, rayon 3 |

Effet `[O]` : Téléportation impossible (*System Lock*), Status 2578. Actions de rôle `[O]` : Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559), Provocation (*Provoke*, 7533).

## tillac-des-cirrus-normal

Le Tillac des Cirrus, mission 781. CGW, Digital Trends, Prima Games et Game Ranbu concordent sur les attaques et leur ordre.

- Places : attaques normales en ligne droite sur les deux tanks, qui se tiennent à l'écart du groupe et l'un de l'autre `[V]` (les quatre). Tanks aux deux bouts, groupe sur le côté du boss `[R]` (Digital Trends). Quatre téléporteurs `[V]`. On peut tomber `[V]` (Prima, CGW).
- Coup sur tous dès l'ouverture `[V]` ; environ 80 % des PV `[R]` (Digital Trends, au niveau d'objet de 2021).
- Griffes : la main qui brille désigne la plateforme frappée ; K.-O. `[V]` (CGW, Game Ranbu) ; compte à rebours de 3 `[V]` (Game Ranbu, répliques). S'arrêter sur le téléporteur `[R]` (Prima).
- Attente de 20 secondes entre deux passages : lue pour l'extrême seulement (CGW, Game8, AkhMorning) ; non documentée en normal `[?]` : la fiche n'en parle que dans l'extrême.
- Salve photonique : dégâts selon la distance, sur les deux tanks `[V]` ; ils passent sur l'autre plateforme et s'écartent `[R]` (Prima). Un tank par plateforme, comme en extrême : adaptation de la fiche `[?]`.
- Rayon à partager : canon jaune sur la poitrine, joueur au hasard `[V]` (CGW, Game Ranbu, Digital Trends, Prima).
- Changement de forme : un cercle bleu par plateforme, se coller au cercle, vers le côté long, puis quitter la plateforme marquée `[V]` (CGW, Digital Trends, Prima, Game Ranbu). Place exacte du cercle en normal : supposée identique à l'extrême (schémas de Game8) `[?]`.
- Zigzag : trajet affiché, trou entre deux bandes, puis une bande droite sur une moitié `[V]` (Prima, Game Ranbu, CGW). Refuge dans le dos du boss, sur le côté `[R]` (Game Ranbu). Schéma : trajet de l'exemple de Game8 (extrême), mêmes largeurs dans les données.
- Bande du milieu puis grand cercle `[V]` (CGW, Game Ranbu, Prima). Bout frappé par le cercle dans le schéma : exemple `[?]`.
- Fente verticale : recul depuis un grand côté ; près du repère, vers un coin ou en diagonale `[V]` (CGW, Prima, Digital Trends) ; Stoïcisme marche `[R]` (Digital Trends ; Portée de bras d'après les guides de l'extrême).
- Retour de la seconde plateforme `[V]`. Cercles qui poursuivent deux joueurs `[V]` ; cinq coups `[R]` (CGW). Autre plateforme, ou le long du bord `[V]` (Prima, Game Ranbu).
- Mains : cinq par plateforme, une moitié couverte, puis un second tir ailleurs ; souvent avec les griffes `[V]` (CGW, Prima, Game Ranbu).
- Quatre cercles à météore, deux par plateforme, un joueur chacun `[V]`. Aux DPS `[R]` (Digital Trends). Places dans le schéma : exemples `[?]`.
- Laser auto-guidé : épaules ouvertes, un cercle par joueur, s'écarter `[V]` (Game Ranbu, Prima, CGW).
- Pas de limite de temps vue par Prima `[R]` : la fiche n'en parle pas.
- Positions des joueurs sur les schémas : exemples `[?]`.

## tillac-des-cirrus-extreme

Le Tillac des Cirrus (extrême), mission 782. CGW, AkhMorning et Game8 écrivent séparément et concordent ; les schémas suivent ceux de Game8.

- Deux groupes de quatre ; le groupe de l'est se téléporte dès le début `[V]`. Le coup sur tous affaiblit chacun selon le nombre de joueurs sur sa plateforme `[V]` ; cinq se survivent, au-delà c'est la mort `[R]` (CGW ; Game8 : six, de justesse).
- Téléportation impossible : 20 secondes `[V]`. Le groupe qui n'a pas l'effet bouge ensuite `[V]`.
- Griffes : première et troisième fois suivies de l'un puis de l'autre (rayon à partager, cercles) ; la deuxième, du coup de groupe `[V]`.
- Salve photonique : tanks au nord, groupe au sud, un tank par plateforme `[V]` (AkhMorning, Game8) ; 20 unités suffisent `[R]` (CGW).
- Changement de forme : quatre mains par plateforme, un lien par joueur, à étirer grâce au recul (environ 25 unités) ; pas de téléporteur avant la destruction d'une plateforme `[V]`. Couleurs du lien `[R]` (CGW ; les schémas de Game8 montrent les mêmes). La fiche appelle « unités » des mètres.
- Zigzag : boule du milieu dans le dos du boss `[V]` ; quatrième boule du côté visé `[V]` (CGW, schéma de Game8). Puis moitié balayée selon la boule que regarde la tête du boss `[V]`.
- Calamité aoranne : 50 secondes de fragilité aux coups physiques, échange des tanks `[V]` (durée : CGW).
- Grand cercle : une boule, rester du côté du départ ; deux boules, aller à l'opposé par un bord `[V]` (les trois).
- Fente verticale : environ 20 unités de recul `[R]` (CGW), vers un coin `[V]` ; garder l'action contre le recul pour la seconde `[R]` (Game8).
- Zigzag avec mains : refuge selon que le boss regarde ou non la moitié libre `[V]` (AkhMorning, CGW, Game8) ; un tir de main n'est pas mortel à pleine vie `[R]` (Game8).
- Grand cercle avec mains : la version non vue la première fois `[R]` (CGW) ; moitié est ou ouest, puis nord ou sud `[V]` (CGW, schémas de Game8 ; son texte inverse les deux).
- Numéros : impairs à l'ouest, pairs à l'est ; 1 à 4 dans les coins intérieurs, 5 à 8 au milieu, échange un pour un `[V]` (les trois).
- Griffes avec mains : attendre le premier tir, puis se téléporter, ou partir avant le compte de 2 `[V]` (CGW, Game8).
- Cercles qui poursuivent : huit joueurs, du côté des mains, au bord extérieur, puis téléporteur et bord opposé ; quatre explosions `[V]` (CGW, Game8 ; AkhMorning conseille de longer le milieu de l'autre plateforme).
- Tours : huit au plus, une par joueur en vie ; éviter les mains avant d'entrer `[V]` (Game8, AkhMorning, CGW). Cercle vide : coup sur tous `[V]` (AkhMorning, Action 24541).
- Limite : environ 12 minutes `[V]` (CGW, AkhMorning).
- Positions des schémas : relevées à l'œil sur ceux de Game8 `[?]`.
