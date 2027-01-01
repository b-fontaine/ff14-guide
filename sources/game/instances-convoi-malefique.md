# Sources — fiche d'instance : Le Convoi maléfique

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Deux missions du patch 7.4 : « Le Convoi maléfique » (*Hell on Rails*, normal) et « Le Convoi maléfique (extrême) » (*Hell on Rails (Extreme)*). Le combat change de lieu : cinq wagons en normal, six en extrême, et une salle ronde entre-temps.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 7.4, 7.41, 7.45, 7.5, 7.51, 7.55, 7.56, 7.57, 7.58 | index : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ ; 7.4 : `…/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/` ; 7.41 : `…/b30ac1bd02e427be5bef3b6acebb71a03a1d96b7/` ; 7.45 : `…/7b8f9a263bb78cde1a1f3cd4ac388ad7d585ee8b/` ; 7.5 : `…/08da97d52cca7f154f6fd1238a8744f9586bff0d/` ; 7.55 : `…/9a3e50f8942b9e064d54aacf3d5d19c3d431160c/` | 2027-01-01 | 7.4 à 7.58 | Recherche de « Convoi maléfique » : cité dans la 7.4, la 7.41, la 7.45, la 7.5 et la 7.55 |
| CGW — Hell on Rails ; Hell on Rails (Extreme) | https://ffxiv.consolegameswiki.com/wiki/Hell_on_Rails , `…/Hell_on_Rails_(Extreme)` (`action=raw`) | 2027-01-01 | 7.4 | Normal : déroulé wagon par wagon. Extrême : tableau des attaques et ordre par wagon |
| Icy Veins — Hell on Rails Trial Guide ; Extreme Trial Guide (Lyra) | https://www.icy-veins.com/ffxiv/hell-on-rails-trial-guide , `…/hell-on-rails-extreme-trial-guide` | 2027-01-01 | 7.4 ; extrême corrigé le 2026-11-23 | Lisible avec `curl` |
| Thonky — Hell on Rails, Trial Guide | https://www.thonky.com/final-fantasy-xiv/duties/hell-on-rails | 2027-01-01 | 7.4 (2025-12-18) | Normal seulement |
| Thaliak — Hell on Rails (Extreme) | https://thaliak.com/extremes/hell-on-rails/ | 2027-01-01 | 7.4 | Ordre des attaques daté, consignes |
| Game8 (japonais) — 極グラシャラボラス討滅戦 | https://game8.jp/ff14/750586 | 2027-01-01 | 7.4 | Extrême, avec schémas (regardés, non repris) |
| MmoGah — Hell on Rails (Extreme) Mechanics Guide | https://www.mmogah.com/news/ffxiv/ffxiv-patch-74-hell-on-rails-extreme-mechanics-guide | 2027-01-01 | 7.4, revu le 2026-11-05 | Site marchand ; résume une vidéo de Rainesama. Appui secondaire seulement |
| Eorzean Tavern — Hell on Rails (Extreme) | https://eorzeantavern.com/hell-on-rails-extreme/ | 2027-01-01 | 7.58 (2026-10-23) | Suit CGW de près : non compté comme indépendant |
| XIV JP Raids — Doomtrain EX | https://xivjpraids.com/7.0_dawntrail/extreme_trials/doomtrain/ | 2027-01-01 | 7.4 | Aide-mémoire ; renvoie à Game8 |
| BossMod Reborn et BossMod (code source, modules T07Doomtrain et Ex7Doomtrain) | https://github.com/FFXIV-CombatReborn/BossmodReborn , https://github.com/awgil/ffxiv_bossmod | 2027-01-01 | 7.4 | Lu comme relevé de positions et d'ordre des attaques ; outil tiers non officiel, jamais conseillé aux lecteurs |
| XIVAPI v2 : ContentFinderCondition, ContentFinderConditionTransient, InstanceContent, InstanceContentTextData, LogMessage, ContentGauge, DawnContent, Quest, Action, Status, BNpcName, Item, Map (fr, en) | https://v2.xivapi.com/api/ ; cartes : `/api/asset/map/x6fg/01` à `/12` | 2027-01-01 | 7.58 | Noms officiels, formes des attaques, cartes |

Lu et non utilisé : Onlyfarms (site marchand, sans apport). Écarté : leprestore.com (aperçu dont les noms d'attaques n'existent pas dans le jeu). Illisibles : Gamer Escape et Final Fantasy Wiki (403). Non regardées : les vidéos liées par CGW (dont celle de Hector Hectorson).

## convoi-spoiler

- Le nom « Le Convoi maléfique » n'est pas marqué SPOILER dans la base.
- Le jeu ne masque pas le nom de l'adversaire `[O]` : aucune ligne « Vaincre … » ni « ??? » dans InstanceContentTextData (43400 à 43414, seulement des répliques), et la description française de la mission le nomme « Glasya-Labolas », « un train blindé ». La fiche écrit donc « Glasya-Labolas » et rien d'autre de cette description, qui raconte le contexte.
- L'anglais l'appelle *Doomtrain* : c'est l'écart entre les deux langues (BNpcName 14284 `[O]`). À ne pas confondre avec Glasya Labolas, boss de la Tour de Syrcus.
- La quête du normal est une quête d'épopée de la 7.4 : le site affiche son nom, son PNJ et son lieu, comme pour les autres instances.

## convoi-noms

Missions `[O]` :

- 1076 « Le Convoi maléfique » : niveau 100, niveau d'objet 745, 8 joueurs, 60 minutes ; dans la mission aléatoire des défis (notes 7.4). Pas de plafond d'équipement propre (ItemLevelSync 0). La feuille ParamGrow donne 690 au niveau 100, moins que les 745 exigés : ce champ ne décrit donc pas un plafond réel au niveau maximum `[?]`, et la fiche ne parle pas de plafond.
- 1077 « Le Convoi maléfique (extrême) » : niveau 100, niveau d'objet 760, 8 joueurs, 60 minutes.
- Ni l'une ni l'autre dans DawnContent : pas de Renforts.

Quêtes `[O]` :

- 70969 « Solidarité entre voisins » (*Where We Call Home*), niveau 100, Lumull, Tréno, genre « Les machinations des Hivernautes », prérequis 70968. Son script cite la mission (INSTANCEDUNGEON0 = 20106, l'InstanceContent de la 1076) ; Thonky : le défi y remplit un objectif. La suivante, 70970, la demande : le défi normal est donc sur le chemin de l'épopée.
- L'extrême n'a pas de quête : « Celle-ci peut être débloquée en parlant au ménestrel errant à Tuliyollal (11.1, 14.6) », après une quête d'épopée masquée par « ??? » (notes 7.4) ; CGW et Icy Veins nomment *Where We Call Home*. Pas d'entrée au catalogue du site.

Cartes `[O]`, SizeFactor 400 (1 % de l'image = 5,12 unités du jeu) :

| Carte | Mission | Lieu |
|---|---|---|
| x6fg/01 à x6fg/05 | 1076 | wagons 1 à 5 (Voie ferroviaire) |
| x6fg/06 à x6fg/11 | 1077 | wagons 1 à 6 (Voie ferroviaire) |
| x6fg/12 | rattachée à 1307, le territoire du normal | la salle ronde, nommée « ??? » |

- Chaque wagon est un rectangle centré de 20 unités sur 30 (x 48,05 à 51,95 %, y 47,1 à 52,9 % de l'image). La salle ronde a un rayon d'environ 15 unités. L'ordre des cartes suit celui des wagons : les plateformes dessinées sur 03, 05, 09 et 11 sont celles que décrivent les guides.
- La même salle ronde sert de fond à l'extrême : aucune carte propre au territoire 1308 `[?]`, mais forme et taille identiques dans les relevés (BossMod Reborn).

Ennemis et objets `[O]` : Glasya-Labolas (*Doomtrain*, 14284), double de Glasya-Labolas (*ghost train*, 14406), halo électrique (*levin signal*, 14285), tourelle d'escorte (*kinematic turret*, 14286), sphère éthérée (*aether*, 14287). Jauge : Puissance magique de Glasya-Labolas (*Doom-engine Power*).

Messages à l'écran `[O]` (LogMessage 11280 à 11285) :

- « L'éther de foudre s'accumule dans la gueule de Glasya-Labolas... » (*Energy crackles between the Doomtrain's jaws...*)
- « Le phare de Glasya-Labolas émet une lumière menaçante... » (*The Doomtrain's headlamp glows ominously...*)
- « Glasya-Labolas concentre son énergie éthérée dans ses bras... » (*Aether condenses between the Doomtrain's hands...*)
- « Vous êtes aspiré(e) dans une dimension parallèle... » (*You are transported...*)
- « Le hurlement de Glasya-Labolas résonne de plus en plus fort ! » (*You hear the scream of metal...and it's coming closer!*)

Actions `[O]` (rayon, longueur et largeur en unités du jeu ; lignes normal / extrême) :

| Anglais | Français | Lignes | Forme |
|---|---|---|---|
| Lightning Burst | Explosion électrique | 45660, 45661 / 45715 | cercle, rayon 5, sur les tanks |
| Lightning Express | Express éclair | 45618 / — | tout le wagon, 6 s |
| Dead Man's Express | Express turbo | — / 45670 | tout le wagon, 6 s |
| Plasma Beam | Rayon plasma | 45619-45622 / 45671-45674 | bande, largeur 5 |
| Windpipe | Aspirateur de brume | 45625, 45667 / — | aspiration, 6 s |
| Dead Man's Windpipe | Aspirateur turbo | — / 45677, 45696 | aspiration, 6 s |
| Blastpipe | Émission de brume | 45627 / — | 10 sur 20, à l'avant |
| Dead Man's Blastpipe | Émission turbo | — / 45679 | 10 sur 20, à l'avant |
| Unlimited Express | Express illimité | 45623, 45624 / 45680 | tout le wagon |
| Turret Crossing | Tourelles croisées | 45628 | |
| Electray | Rayon électrique | 45629-45633 / 45681-45686 | bande, largeur 5 |
| Head-on Emission | Charge annihilante | 45634, 45636 / — | |
| Thunderous Breath | Souffle électrique | 45635 / 45687-45689 | le sol |
| Headlight | Regard glacial | 45637 / 45690-45692 | les plateformes |
| Runaway Train | Train fou | 45638, 45644, 45645 | |
| Aether Surge | Déferlante éthérée | 45642, 45643 / — | cônes, 6 s |
| Aetherial Ray | Rayon éthéré | 45640 / 45693 | cône, longueur 50 |
| Aetherosote | Choc éthéré | — / 45698 | cercle, rayon 6 |
| Aetherochar | Rayon éthéré | — / 45697 | cercle, rayon 6 |
| Shockwave | Onde de choc | 45646, 45647 / 45699 | tout le wagon, sans incantation |
| Arcane Revelation | Déploiement arcanique | 47179 (47527 selon BossMod Reborn) | |
| Hail of Thunder | Déluge électrique | 45656-45659 / 45713 | cercle, rayon 16 |
| Hyperconductive Plasma | Plasma hyperconducteur | — / 45714 | cercle, rayon 13 |
| Derailment Siege | Déraillement violent | 45648-45651 / 45700-45707 | cercle, rayon 5 |
| Battering Arms | Raclée de bras | 47236, 47237 | cercle, rayon 5 |
| Derail | Déraillement | 45653, 45654 / 45709-45712 | tout le wagon ; 10 s en normal ; 5 s, puis 15 s la dernière fois en extrême |
| Dead Man's Overdraught | Surcharge turbo | — / 45663, 45664 | |
| Plasma ; Hyperexplosive Plasma | Plasma explosif ; Plasma destructeur | — / 45675, 45676 | cercles, rayon 5 |
| Third Rail | Troisième rail | — / 45665, 45666 | cercle, rayon 4 |
| Psychokinesis | Psychokinésie | — / 45668 | |
| Plummet | Chute | — / 45669 | cercle, rayon 8 |

Effets `[O]` : Vulnérabilité augmentée (*Vulnerability Up*), Portée de plasma hyperconducteur (*Designated Conductor*, 4719). Actions de rôle `[O]` : Portée de bras (*Arm's Length*), Stoïcisme (*Surecast*).

- La forme se déduit du champ `CastType`, dont le sens n'est documenté par aucune source lue `[?]` : la fiche ne s'en sert que là où les guides décrivent la même forme.

## convoi-patchs

- 7.4 : ajout des deux missions `[O]`.
- 7.41 : correction de Train fou, qui n'infligeait parfois pas de dégâts `[O]`.
- 7.45 : volume des effets sonores ajusté dans les deux versions pour mieux reconnaître certaines attaques `[O]`. En cas de sons absents, les notes conseillent de désactiver les améliorations audio de Windows.
- 7.5 : l'extrême passe de l'outil de raid à l'outil de mission. Écho après un anéantissement du groupe survenu au moins 3 minutes après le début : +10 % par échec en normal, jusqu'à 50 % ; +5 % en extrême, jusqu'à 25 % `[O]`.
- 7.5 et 7.55 : la monture tombe plus souvent ; à la 7.55, elle s'échange aussi contre 99 totems de Glasya-Labolas `[O]`.
- Aucune note ne modifie les attaques elles-mêmes : les guides de la 7.4 restent valables `[O]`.

## convoi-normal

Le Convoi maléfique, mission 1076. CGW, Icy Veins et Thonky sont rédigés séparément. Ordre des attaques des wagons 1 à 5 : CGW, confirmé par BossMod Reborn.

- Repères : on tombe par les côtés est et ouest `[R]` (CGW ; Thonky dit seulement de ne pas tomber du bord). Wagon découpé en quatre colonnes `[V]` (CGW, Icy Veins) et six rangées `[R]` (CGW). Le train est toujours à l'avant et n'a ni dos ni flanc `[R]` (Icy Veins).
- Explosion électrique : cercle sur les deux tanks `[V]` (CGW, Icy Veins ; Thonky : les deux premiers en inimitié).
- Express éclair : quatre halos, un par colonne `[V]` (Icy Veins ; Game8 en extrême), hauts ou bas. Au sol, seuls les bas touchent `[V]` (CGW, Thonky ; MmoGah en extrême). Partir près du train `[R]` (Thonky). En même temps le train percute le wagon : dégâts à tous et projection vers l'arrière, que l'immunité annule `[V]` (CGW, Icy Veins). Rayon plasma part environ 2 s après la projection `[R]` (BossMod Reborn).
- Aspirateur de brume : tous attirés vers l'avant, puis les deux premières rangées touchées `[V]` (CGW, Icy Veins, Thonky). Se placer au fond `[V]` (CGW, Thonky), ou immunité `[R]` (CGW).
- Express illimité : dégâts à tous et passage au wagon suivant `[V]` (CGW, Icy Veins).
- Wagon 2 : tourelles des deux côtés ; celles qui s'allument tirent en ligne ; se mettre derrière une caisse `[V]` (CGW, Icy Veins, Thonky). Les caisses arrêtent aussi la projection et l'aspiration `[V]` (CGW, Icy Veins). Suite : tir, Express éclair, tir de l'autre côté, Aspirateur de brume, tir `[V]` (CGW, BossMod Reborn). Places des deux caisses : 3e colonne et 3e rangée, 2e colonne et 5e rangée `[R]` (BossMod Reborn).
- Wagon 3 : deux plateformes, au sud-ouest et au sud-est, accessibles par téléporteur `[V]` (CGW, Icy Veins, Thonky, carte). Gueule : le sol est touché ; phare : les plateformes `[V]` (les trois). Deux fois de suite `[R]` (BossMod Reborn). Halos : quatre au sol et un en hauteur ; aller sur la plateforme sans halo haut `[R]` (CGW) ; le sol ou le haut visé `[V]` (Icy Veins, Thonky).
- Salle ronde : détruire la sphère éthérée avant que la jauge atteigne 100, sinon le groupe est anéanti `[V]` (CGW, Icy Veins ; Thonky : le plus vite possible). Quatre cônes partent du centre, d'abord ; un train tourne autour et vise un tank d'un grand cône, l'un puis l'autre `[V]` (CGW, Icy Veins, Thonky). Tank près du train, cône tourné à l'opposé du groupe `[R]` (Icy Veins) ; tourner le cône loin du groupe `[V]`. Pas de bord mortel `[R]` (CGW). Fin : forts dégâts à tous `[V]` (CGW, Thonky), selon la vitesse à laquelle la sphère est détruite `[R]` (Thonky).
- Wagon 4 : Train fou dès l'arrivée, puis retour ici. Onde de choc sans incantation, quand les bras apparaissent `[R]` (CGW ; `[V]` avec CGW extrême, Thaliak et Game8). Déploiement arcanique : premier cercle à l'avant, l'arrière est sûr ; puis il suit un losange et explose quand les mains se touchent `[V]` (CGW, Icy Veins, Thonky). Il s'arrête à l'un de quatre endroits `[V]` (CGW, Icy Veins). Le côté opposé est sûr : arrière si le cercle est devant, avant s'il est derrière, coins opposés s'il est sur un côté (déduit des zones sûres de CGW et Icy Veins et des positions de BossMod Reborn).
- Déraillement violent : se grouper dans la zone à l'avant, plusieurs coups `[V]` (les trois), trois `[R]` (CGW). Puis Déraillement détruit le wagon : téléporteur à l'arrière `[V]` (les trois).
- Wagon 5 : plateformes à l'est et au sud-ouest `[V]` (CGW, carte) ; Icy Veins n'en cite qu'une, à droite. Déploiement arcanique, deux explosions `[R]` (CGW ; BossMod Reborn en compte aussi deux au wagon 4). Tourelles hautes ou basses, avec Charge annihilante, qui ne laissent qu'un niveau sûr `[R]` (CGW). Raclée de bras : plusieurs coups à partager `[V]` (CGW, Thonky), sans destruction du wagon `[R]` (CGW). Express éclair y revient `[R]` (Icy Veins, BossMod Reborn). Puis tout se répète `[V]` (CGW, Icy Veins : « combines the fight's mechanics »).
- Positions des joueurs dans les schémas : placées en exemple `[?]`.

## convoi-extreme

Le Convoi maléfique (extrême), mission 1077. CGW, Icy Veins, Thaliak et Game8 sont rédigés séparément et concordent sur l'ordre des six wagons.

- Surcharge turbo : quatre orbes, cercles à prendre par deux ; huit orbes, chacun seul `[V]` (CGW, Icy Veins, Game8, MmoGah). Thaliak inverse les deux noms, pas la règle. Se déclenche juste après l'Express turbo ou l'Aspirateur turbo suivant `[V]`. Le second stockage est le contraire du premier `[V]` (Icy Veins, MmoGah).
- Wagon 1 : deux cases protégées par une barrière électrique arrêtent la projection et l'aspiration `[V]` (Icy Veins, MmoGah, Game8), mais pas les tirs des tourelles au wagon 2 `[V]` (Icy Veins, Thaliak, MmoGah). Places : 3e colonne et 3e rangée, 2e colonne et 5e rangée `[R]` (Game8).
- Wagon 2 : grosses caisses en 4e colonne, 3e rangée, et 1re colonne, 5e rangée ; barrières en 2e et 3e colonnes `[V]` (Game8, BossMod Reborn). Suite : tir, Express ou Aspirateur, orbes ; tir de l'autre côté et Explosion électrique ; tir, l'autre des deux, orbes `[V]` (CGW, Icy Veins, Thaliak, Game8).
- Wagon 3 : Explosion électrique, puis Train fou `[V]`. Salle ronde : deux trains. Celui du bas vise les deux tanks d'un cône ; celui du haut lâche deux bouffées (se grouper par trois avec un soigneur) ou trois bouffées (s'écarter) `[V]` (Icy Veins, Thaliak, Game8, MmoGah). CGW et Icy Veins échangent les noms *Aetherosote* et *Aetherochar* `[?]` : la fiche ne les nomme pas. Cible de l'écartement : trois joueurs au hasard hors tanks `[V]` (Icy Veins, Thaliak, Game8) ; tous sauf les tanks pour CGW `[?]`. Tanks de part et d'autre du train du bas, le groupe entre les deux `[V]` (Icy Veins, Game8, Thaliak, MmoGah). Ouverture des cônes : 45° pour BossMod Reborn, 35° pour BossMod `[?]` ; le schéma prend la plus large. Trois ou quatre séries `[V]` (CGW, MmoGah).
- Retour au wagon 3 : Onde de choc sans incantation, Explosion électrique, Déraillement violent `[V]`.
- Déraillement violent : 3, 4, 5, puis 6 coups `[V]` (CGW, Thaliak, MmoGah). Un tank peut le prendre seul, invulnérable `[V]` (CGW, Icy Veins, Thaliak, Game8) ; conseillé aux 2e et 3e `[V]` (Icy Veins, Thaliak, XIV JP Raids).
- Troisième rail : claquement de doigts, sans incantation ; cercle sous chaque joueur, invisible. Se grouper, attendre le claquement, s'écarter `[V]` (Icy Veins, Thaliak, Game8).
- Wagon 4 : plateformes au nord-est et au sud-ouest `[V]` (MmoGah, Icy Veins, carte). Souffle électrique (gueule bleue, le sol) et Regard glacial (phare orange, les plateformes), l'un juste après l'autre `[V]` (CGW, Thaliak, Game8). Monter par le téléporteur immobilise un moment `[R]` (Thaliak). Une barrière coupe le milieu du wagon `[V]` (Game8, BossMod Reborn). Déploiement arcanique, trois explosions `[V]` ; un tank et un soigneur explosent en même temps, à partager à plusieurs `[V]` (CGW, Icy Veins, Thaliak). Deux groupes : tanks et mêlée au nord-est, soigneurs et distance au sud-ouest `[V]` (Icy Veins, Thaliak, MmoGah). Autre méthode : tout encaisser à l'avant à grand renfort de réductions de dégâts `[V]` (Icy Veins, Game8, XIV JP Raids) : signalée comme demandant un accord du groupe.
- Wagon 5 : rempli de caisses (quatre sur quatre `[R]`, BossMod Reborn). Psychokinésie en retire et vise deux, puis trois, puis cinq joueurs d'un grand cercle ; ne pas être dans deux cercles, les autres à la place d'une caisse disparue (Icy Veins) `[V]` (CGW pour les nombres, Icy Veins, Thaliak, MmoGah, Game8). Troisième rail après la première et la troisième, Explosion électrique après la deuxième `[V]`. Les caisses restantes forment un dédale : repérer la sortie `[V]` (Icy Veins, MmoGah, Game8).
- Wagon 6 : longue plateforme à l'ouest, caisses à l'est `[V]` (Icy Veins, MmoGah, carte). Orbes, tourelles, deux Charges de niveau, tourelles, Psychokinésie (quatre joueurs) et Troisième rail, tourelles avec Express ou Aspirateur, orbes, Explosion électrique ; puis orbes, Déploiement arcanique (deux explosions), Troisième rail, Express ou Aspirateur, orbes, deux niveaux, Explosion électrique, Troisième rail, Déraillement violent (6 coups) `[V]` (CGW, Icy Veins, Thaliak, Game8). Les tourelles d'un côté tirent au sol, celles de l'autre en hauteur `[V]` (Icy Veins, Game8).
- Fin : le dernier Déraillement n'a pas de téléporteur ; il anéantit le groupe si le train n'est pas vaincu `[V]` (CGW, Icy Veins, Game8).
- Récompenses : armes de niveau d'objet 775, deux totems de Glasya-Labolas par victoire, dix pour une arme chez Uah'shepya, à Solution Neuf `[V]` (CGW, Icy Veins ; lieu et 99 totems pour la monture `[O]`, notes 7.4 et 7.55).
- Positions des joueurs dans les schémas : placées en exemple `[?]`, sauf les deux tanks de part et d'autre du train et les deux groupes du Déploiement arcanique.
