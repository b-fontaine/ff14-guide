# Sources — fiche d'instance : Le Laboratoire de magismologie

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 3.0 (Heavensward). Le patch 6.3 (janvier 2023) y a ajouté les Renforts et a retouché le premier, le troisième et le quatrième combat ; les notes ne citent pas Horemakhet. Aucun guide n'a été revérifié au patch 7.58.

Ce fichier ne raconte ni l'intrigue ni les scènes du donjon, et la fiche non plus. La description officielle de la mission, le journal de la quête, les répliques affichées pendant les combats et les sections « Lore » et « Dialogue » du Console Games Wiki racontent l'histoire : lus, non repris. Les noms que le jeu ne donne pas dans ses objectifs sont marqués SPOILER (voir « magismologie-spoiler »).

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/effe38bb429b553455582b9091a34d22bce2af9a/ | 2026-12-31 | 6.3 | Officiel : donjon ajouté aux Renforts ; trois combats ajustés ou modifiés ; indices visuels de certains mécanismes modifiés |
| Lodestone FR — index des notes de mise à jour | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | toutes | Les 136 liens relevés ont été téléchargés et cherchés pour « Laboratoire de magismologie » : huit pages le citent (3.1 à 3.5, 4.1, 6.1, 6.3), voir « magismologie-normal » |
| CGW — The Aetherochemical Research Facility | https://ffxiv.consolegameswiki.com/wiki/The_Aetherochemical_Research_Facility (`action=raw`) | 2026-12-31 | page mise à jour pour 6.3 | Infobox, objectifs, ennemis, attaques des quatre combats, récompenses |
| CGW — Heavensward (Quest) | https://ffxiv.consolegameswiki.com/wiki/Heavensward_(Quest) (`action=raw`) | 2026-12-31 | 3.0 | Quête : donneur, lieu, ce qu'elle ouvre, étapes |
| CGW — Patch 6.3 | https://ffxiv.consolegameswiki.com/wiki/Patch_6.3 (`action=raw`) | 2026-12-31 | 6.3 | Renforts et boss ajustés |
| Thonky — Aetherochemical Research Facility, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/aetherochemical-research-facility | 2026-12-31 | « Page last updated October 1, 2023 » (après 6.3) | Attaques des quatre combats, scène à la fin ; rien sur le chemin |
| GameSkinny — Aetherochemical Research Facility Dungeon Guide | https://www.gameskinny.com/2zrji/ffxiv-aetherochemical-research-facility-dungeon-guide | 2026-12-31 | publié le 3 juillet 2015 (3.0) | Avant la retouche : repris pour Horemakhet, et pour une attaque du premier boss signalée comme telle |
| Millenium — Le Laboratoire de Magismologie (en français, quatre pages) | https://www.millenium.org/news/221435.html | 2026-12-31 | publié le 14 janvier 2016 (3.1) | Avant la retouche : repris pour Horemakhet et pour l'attaque aux trois quarts de la salle du premier boss |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, TerritoryType, Map, MapMarker, PlaceName, Quest, Action, Status, BNpcName, ENpcResident, Item (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, objectifs, Renforts, formes et durées des attaques, cartes, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/a2d1/01 à /04 | 2026-12-31 | même version | Les quatre cartes du donjon, 2048 × 2048 (la troisième, un simple monte-charge, téléchargée mais non étudiée) |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Mission 38 ; quête 67205 |

Illisibles ou absents : guidestrats et Gamer Corner (404), Gamer Escape (protégé), ffxivguild (nomme le donjon sans le décrire). La vidéo liée par le Console Games Wiki n'a pas été regardée.

Indépendance des sources : le Console Games Wiki et Thonky décrivent les mêmes attaques avec des plans, un vocabulaire et des détails différents ; ils sont comptés comme deux sources indépendantes. GameSkinny et Millenium le sont aussi.

## magismologie-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Aetherochemical Research Facility | le Laboratoire de magismologie | ContentFinderCondition 38 |
| Heavensward | Les yeux rivés au ciel | Quest 67205 |
| guidance node | sphère de guidage | ENpcResident 1012848 (donneur de la quête) |
| Azys Lla | Azys Lla | PlaceName 2101 |
| Clear Analysis and Proving (objectif 1) | Franchir Analyse et Essai | InstanceContentTextData 8600 |
| Clear Bioweapon Research (objectif 2) | Franchir le secteur de bioarmement | InstanceContentTextData 8601 |
| Defeat Harmachis (objectif 3) | Vaincre Horemakhet | InstanceContentTextData 8602 |
| Defeat all opposition (objectif 4) | Vaincre la menace gênante | InstanceContentTextData 8603 |
| Defeat the Ascian Prime (objectif 5) | Vaincre le Primo-Ascien | InstanceContentTextData 8604 |
| Harmachis | Horemakhet | BNpcName 3821 |
| Ascian Prime | Primo-Ascien | BNpcName 3823 |
| Automachina Research | Secteur d'automachinerie | Map 231 (a2d1/01) |
| Bioweapon Research | Secteur de bioarmement | Map 232 (a2d1/02) |
| Autolift | Monte-charge | Map 233 (a2d1/03) |
| Triad Control | Secteur de commande de la Triade | Map 234 (a2d1/04) |
| Main Portal | Porte principale | MapMarker 170:1 |
| Marvyn | Sphère de Marvyn | MapMarker 170:4 |
| Analysis and Proving | Analyse et Essai | MapMarker 170:5 |
| Incubation Bay VII, VIII | Aire d'incubation VII, VIII | MapMarker 171:5, 171:6 |
| Evaluation and Authentication | Évaluation et Authentification | MapMarker 171:7 |
| Neurolink Nacelle | Nacelle neurolien | MapMarker 173:3 |
| magitek turret I | tourelle magitek TM-I | BNpcName 3819 |
| magitek turret II | tourelle magitek TM-II | BNpcName 3820 |
| bioculture node | sphère d'incubation | BNpcName 3830 |
| burning star | globe de feu | BNpcName 12293 |
| frozen star | globe de glace | BNpcName 12292 |
| arcane sphere | sphère arcanique | BNpcName 12294 et autres |
| Phoenix Down | Queue de phénix | Item 4570 |
| Bastardbluss | Lacération vicieuse | Action 4314 |
| Magitek Slug | Projectile magitek | Action 4315 (ligne de 60 sur 4, 2,5 s) |
| Magitek Spread | Ensemencement magitek | Action 4316 (cône de rayon 30, marque au sol de 240°, 4,5 s) |
| Judgment | Jugement | Action 4317, 4318 (cercle de rayon 8, 3 s) |
| Aetherochemical Laser | Laser magitek | Action 4321 (ligne de 50 sur 4, 3 s) ; d'autres lignes, hors de ce donjon, disent « Laser magismologique » |
| Aetherochemical Grenado | Grenade magitek | Action 4322 (cercle de rayon 8, 3 s) |
| Self-detonate | Auto-atomisation | Action 4323 (rayon 40, 5 s) |
| Riddle of the Sphinx | Énigme du Sphinx | Action 4324 (3 s) ; le cercle est sans doute la ligne 4325 (Paradox, « Paradoxe », rayon 5, 3 s) |
| Ka | Ka | Action 4326 (cône de rayon 40, marque au sol de 60°, 3 s) |
| Chthonic Hush | Silence chthonien | Action 4327 (cône de rayon 12, immédiat) |
| Weighing of the Heart | Pesée du cœur | Action 4328 (3 s) |
| Hood Swing | Coup de capot | Action 4329 (cône de rayon 8, immédiat) |
| Steel Scales | Écailles d'acier | Action 4330 |
| Petrifaction | Pétrification | Action 4331 (rayon 60, 3 s) |
| Circle of Flames | Cercle de flammes | Action 4332 (cercle de rayon 5, immédiat) |
| Inertia Stream | Courant indolent | Action 4333 |
| Ballistic Missile | Missile balistique | Action 4334 (3 s), 4335 (rayon 4) |
| Gaseous Bomb | Bombe gazeuse | Action 4336 (cercle de rayon 5, immédiat) |
| Circle of Ice | Cercle de glace | Action 31878, 31879 (anneau de rayon extérieur 15, 3 s) |
| Circle of Ice Prime | Cercle de glace fusionné | Action 31881, 31882, 31898, 31899 (marque au sol « 4005 ») |
| Esoteric Fusion | Fusion magique | Action 31880, 31888 (3 s) |
| Fire Sphere | Sphère de feu | Action 31886, 31887 (cercle de rayon 8, 3 s) |
| Fire Sphere Prime | Sphère de feu fusionnée | Action 31889, 31890, 31896, 31897 (rayon absent des données) |
| Shadow Flare | Éruption ténébreuse | Action 31885, 31893, 31910, 31925, 31926 (rayon 40, 5 s) |
| Grip of Night | Étreinte de la nuit | Action 32790, 32690, 29337 (cône de rayon 40, marque au sol de 150°, 6 s) : ligne de ce donjon non identifiée, toutes identiques |
| End of Days | Flamme de Megiddo | Action 31891 (5 s), 33029 (ligne de 50 sur 8) ; d'anciennes lignes disent « Jugement dernier » |
| Dark Fire II | Extra Feu ténébreux | Action 32687, 32688 et 31920, 31921 (cercle de rayon 6, 6 s) |
| Dualstar | Double sphère | Action 31894 (4 s) |
| Fusion Prime | Multifusion magique | Action 31895 (3 s) |
| Height of Chaos | Apogée du chaos | Action 31911 (cercle de rayon 5, 5 s) |
| Universal Manipulation | Manipulation universelle | Action 31900 (rayon 40, 5 s) |
| Ancient Circle | Cercle ancien | Action 31901 (anneau de rayon extérieur 20) ; Status 3534 |
| Dark Whispers | Malédiction du feu ténébreux | Status 3535 |
| Ancient Frost | Givre ancien | Action 31904 (cercle de rayon 6) ; Status 3506 |
| Burning Chains | Malédiction des flammes enchaînées | Status 3505 (l'action 31905 dit « Chaînes brûlantes ») |
| Entropic Flame | Flamme entropique | Action 31906 (5 s), 32555 (ligne de 50 sur 8) |
| Ancient Eruption | Éruption ancienne | Action 31908, 31909 (cercle de rayon 5, 5 s) |
| Arcane Revelation | Déploiement arcanique | Action 31913 (3 s) |
| Dark Blizzard III | Méga Glace ténébreuse | Action 31914 à 31919 (cinq cônes de rayon 41, 6 s) |
| Chilling Cross | Givre cruciforme | Action 31922 à 31924 (deux croix de 40 sur 5, 6 s) |
| Annihilation | Annihilation | Action 31927, 31928, 33024, 33025 (rayon 40) |
| Vulnerability Up | Vulnérabilité augmentée | Status 64 et autres |
| Bleeding | Saignement | Status 273 et autres |
| Poison | Poison | Status 18 et autres |
| Petrification | Pétrification | Status 1 et autres |
| Esuna | Guérison | Action 7568 |
| Sprint | Sprint | Action 3 |

## magismologie-spoiler

SPOILER (noms que la fiche ne donne pas). Deux combats du donjon ne sont pas nommés par les objectifs, ni en français ni en anglais `[O]` ; le nom des adversaires s'affiche en combat.

| Combat | SPOILER — anglais | SPOILER — français | Feuille, ligne |
|---|---|---|---|
| Premier (Analyse et Essai) | Regula van Hydrus | Regula van Hydrus | BNpcName 3818 |
| Troisième (la menace gênante), adversaire de feu | Lahabrea | Lahabrea | BNpcName 2143, 11444 |
| Troisième (la menace gênante), adversaire de glace | Igeyorhm | Igeyorhm | BNpcName 3822 |
| Dernier, silhouettes | Lahabrea's shade, Igeyorhm's shade | spectre de Lahabrea, spectre d'Igeyorhm | BNpcName 12295, 12296 |

Non repris dans la fiche, ni dans la note, ni dans l'index : qui sont ces adversaires, le lien entre les deux derniers combats et la scène qui les sépare, les répliques, les compagnons proposés par les Renforts, le nom du défi qui suit et son adversaire. « L'adversaire de feu » et « l'adversaire de glace » sont des mots de la fiche, tirés de leurs attaques. La fiche ne dit pas non plus à combien de vie finit le troisième combat, ni qui lance les attaques pendant la sphère.

## magismologie-normal

### Données du jeu `[O]`

- Mission 38 (ContentFinderCondition) : donjon, niveau 60, niveau d'objet moyen 142, synchronisé à 180, 4 joueurs, 90 minutes. Aucune autre mission ne porte ce nom : une seule version.
- Renforts : DawnContent 219 pointe sur la mission 38. Les notes 6.3 le confirment.
- Cinq objectifs, voir « magismologie-noms ». Les lignes suivantes d'InstanceContentTextData sont des annonces et des répliques. Deux annonces, données chacune deux fois, disent que des organismes en incubation sont libérés, puis d'autres encore.
- Quatre cartes de facteur 200 : a2d1/01 (celle que le jeu donne à la mission) à /04.
- Repères (MapMarker 170 à 173, en % de l'image) : carte 01, Porte principale 19.0, 41.0 ; Sphère de Marvyn 25.0, 35.9 ; Analyse et Essai 37.2, 35.4 ; passage vers le Secteur de bioarmement 43.6, 41.8. Carte 02, passage vers la carte 01 43.4, 48.6 ; Aire d'incubation VII 50.9, 69.3 ; Aire d'incubation VIII 61.4, 74.8 ; Évaluation et Authentification 72.7, 74.7 ; Monte-charge 84.5, 74.8. Carte 04, Monte-charge 58.5, 72.1 ; Neurolien 48.4, 32.2 ; Nacelle neurolien 49.9, 26.1.
- Quête 67205 « Les yeux rivés au ciel » : épopée de Heavensward, niveau 60, donnée par une sphère de guidage à Azys Lla. Le cache du dépôt ne lie pas la quête à la mission (`ouvre_mission` vide) : le lien vient des guides.

### Notes officielles `[O]`

- 6.3 : donjon ajouté aux Renforts. Le déroulement du premier combat « a été ajusté », celui du quatrième aussi ; le troisième combat a été « modifié ». Horemakhet n'est pas cité. Les indices visuels de certains mécanismes ont été modifiés.
- 6.1 : mode exploration. 3.4 : la Pétrification d'Horemakhet n'atteint plus les familiers. 3.2 : synchronisation du niveau d'objet à 180. 4.1 : comportement anormal d'ennemis corrigé. 3.1, 3.3, 3.5 : récompenses et missions aléatoires.
- Conclusion (interprétation) : un guide de 2015 ou 2016 vaut encore pour Horemakhet, pas pour les trois autres combats.

### Déblocage et suite

- Quête « Heavensward », niveau 60, qui ouvre le donjon : CGW (quête et donjon), Thonky `[V]`. Donnée à Azys Lla, 16.1, 22.4 (CGW) `[R]` ; 16.2, 22.5 dans les données du jeu, que la page affiche `[O]`.
- Entrée : Azys Lla, 21.4, 22.5 (CGW) `[R]`.
- La même quête demande ensuite un défi puis une conversation (étapes de la quête, CGW) `[R]` ; une scène suit le donjon, que Thonky recommande de regarder `[R]`.
- Le donjon ne donne pas d'équipement (CGW, GameSkinny) `[V]`.

### Chemin

- Aucun guide lu ne décrit le chemin. Lecture des cartes (interprétation) `[?]` : carte 01, d'ouest en est ; l'entrée est supposée au bout ouest, mais le repère « Porte principale » est plus près de la petite avancée du sud-ouest (22.8, 39.6) : à confirmer. Un détour par le nord relie la salle de la Sphère de Marvyn à la salle Analyse et Essai, puis un couloir descend au sud vers la carte 02. Carte 02 : deux aires d'incubation, puis la salle ronde Évaluation et Authentification, puis le Monte-charge. Carte 04 : des plateformes vers le nord jusqu'à la Nacelle neurolien.
- Place des combats `[?]` : l'objectif 1 nomme la salle Analyse et Essai ; Horemakhet est placé dans Évaluation et Authentification, seule salle ronde après les aires d'incubation (ses annonces parlent d'une évaluation) ; les deux derniers dans la Nacelle neurolien, seule grande salle de la fin. Aucune source ne donne de coordonnées de boss.
- CGW : le dernier combat peut poser problème aux nouveaux venus ; avoir des queues de phénix `[R]`.

### Premier combat (Analyse et Essai)

- Judgment : étourdit un joueur au hasard (CGW, Thonky) `[V]`, puis une attaque en cercle sur lui, sans marque au sol, dont on s'éloigne (CGW seul) `[R]`. GameSkinny (2015, avant la retouche) place ce cercle autour du boss : écart. Les données (4318, cercle de rayon 8, portée 50) vont dans le sens du CGW, avec une marque au sol possible : non tranché.
- Tourelles à chaque palier, une de plus à chaque fois (CGW) `[R]`. Magitek Turret I : se lie à un joueur et tire (Thonky, GameSkinny) ; ligne visible, sans arrêt (CGW) ; un autre joueur prend le lien en passant entre les deux ; le joueur lié tourne la ligne à l'opposé du groupe (Thonky) `[V]`. Non détruites à temps, elles explosent et touchent toute la salle (les deux) `[V]`.
- Pendant ce temps, Magitek Slug, en ligne (les deux) `[V]` ; ruées vers les murs (CGW ; Millenium, avant la retouche) et leur arrêt quand les tourelles sont détruites (CGW seul) `[R]`.
- Deuxième série : Magitek Turret I et II ; la II vise des joueurs au hasard avec des cercles, Aetherochemical Grenado (les deux) `[V]`.
- Ensuite, Magitek Spread : cône de 270° (CGW) ; le boss va au centre, l'abri est derrière lui (Thonky ; Millenium : trois quarts de la salle) `[V]`. L'angle diverge : 240° dans les données ; la fiche dit « presque toute la salle ».
- Bastardbluss : coup frontal (GameSkinny, 2015) ; aucun guide d'après 6.3 ne le cite : repris comme prudence, signalé `[?]`.

### Horemakhet

- Forme de départ : Riddle of the Sphinx, cercle ; Chthonic Hush, cône sans marque sur le tank, qui empoisonne (CGW, Thonky, GameSkinny) `[V]` ; se retire avec Esuna (CGW) `[R]`. Ka : cône (Thonky, après la forme de naga ; GameSkinny) `[V]`, large (GameSkinny seul) `[R]`.
- Weighing of the Heart : change de forme ; serpent (Anti-Cobra), naga (Anti-Naga), machine (Anti-Machina), avec retour à la forme de départ entre deux (Thonky, Millenium) `[V]`.
- Serpent : Hood Swing, gros coup sur le tank (CGW : sans marque ; Thonky) `[V]` ; Steel Scales augmente ses dégâts (Thonky ; GameSkinny : bonus de dégâts) `[V]`.
- Naga : Petrifaction, se détourner du boss (CGW : 10 secondes ; Thonky ; Millenium : trop tard, on est parfois pétrifié quand même) `[V]`. Circle of Flames : plusieurs joueurs, rester écartés (CGW, Thonky) `[V]`.
- Machine : Inertia Stream immobilise un joueur (Thonky, CGW, Millenium), puis Ballistic Missile à partager (CGW, Thonky) `[V]` ; le nombre d'orbes dit combien de joueurs il faut (CGW ; Millenium : un petit cercle demande une personne) `[V]`. Gaseous Bomb : à partager, tout le groupe (CGW ; Millenium : « laser » à partager, qui suit) `[V]` ; Thonky le dit en cône : écart, tranché par les données (cercle de rayon 5).

### La menace gênante (deux adversaires)

- Depuis 6.3, les deux sont ciblables tout du long et le combat finit quand les deux sont à 0,1 % ; si l'écart de vie est trop grand, le mieux portant en donne à l'autre (CGW seul) `[R]`.
- Shadow Flare : dégâts sur tous, inévitables (CGW, Thonky) `[V]`.
- Fire Sphere : cinq globes non ciblables (CGW) qui explosent en cercle (les deux) `[V]`. Esoteric Fusion, feu : deux paires (CGW) reliées, qui se rejoignent et explosent au contact, en grand cercle (Thonky) `[V]`.
- Grip of Night : cône frontal (CGW) ; large, aller derrière ou sur le côté (Thonky) `[V]`.
- Circle of Ice : quatre globes (CGW), anneau autour de chacun, sûr dessous (les deux) `[V]`. Esoteric Fusion, glace : deux globes reliés, anneau plus grand qui couvre les abris des autres ; se placer au point de rencontre (les deux) `[V]`.
- End of Days : ligne à partager, se placer entre l'adversaire et le joueur visé (les deux) `[V]`.
- Dark Fire II : un cercle sur chacun, s'écarter (les deux) `[V]`.
- Extra Glace ténébreuse (*Dark Blizzard II*, Action 31883, 31884) figure dans le bloc d'actions du combat, mais aucun guide ne l'y décrit : omise.

### Primo-Ascien

- Les erreurs donnent Vulnerability Up (CGW) `[R]`. Shadow Flare : dégâts sur tous (les deux) `[V]`. Height of Chaos : gros coup sur le tank (les deux), cercle autour de lui, à éviter par les autres (Thonky) `[V]`.
- Dualstar, puis Fusion Prime (CGW) : paires de feu et de glace ; le lien le plus court frappe d'abord (Thonky ; CGW : juger à la distance des liens et à la couleur) `[V]`. Glace d'abord : au point de rencontre, vers le centre (CGW), puis fuir le feu, vers le mur. Feu d'abord : loin du feu, pas collé au mur, puis au centre. Marques orange très brèves ; sol sûr dès qu'elles disparaissent ; Sprint aide (CGW) `[R]` pour ces détails.
- Universal Manipulation : toute la salle, plusieurs effets de durées différentes (les deux) `[V]`. On ne peut plus s'en abriter depuis 6.3 (CGW) `[R]`. Bleeding (CGW) `[R]`. Ancient Circle : grand anneau autour de chacun, se regrouper (les deux), au centre (CGW) `[V]`. Dark Whispers : cercles, s'écarter (les deux) `[V]`. Ancient Frost : attaque à partager (les deux) `[V]`. Burning Chains : par paires, s'éloigner (les deux) `[V]`. L'ordre des effets n'est donné par aucune source : la fiche ne l'affirme pas.
- Entropic Flame : ligne à partager (les deux) `[V]`.
- Arcane Revelation : le boss n'est plus ciblable (CGW), une grande sphère au centre (Thonky), une jauge ; attaquer la sphère (Thonky) ; puis Annihilation, plus forte si la jauge est haute (les deux) ; à 100 %, tout le groupe meurt (CGW) `[V]`. Pendant ce temps, Shadow Flare des deux silhouettes à la fois (CGW) `[R]`.
- Chilling Cross : lignes en croix depuis le centre, avec Dark Fire II (CGW seul) `[R]` ; Thonky parle de lignes visant des joueurs au hasard `[?]`. Données : deux croix.
- Dark Blizzard III : cônes depuis une silhouette (Thonky) ; CGW l'appelle Dark Blizzard II et parle de lignes gelées, avec Dark Fire II ; les données ont cinq cônes nommés Dark Blizzard III `[V]`.
- Ancient Eruption : cercle sous chaque joueur, en sortir (les deux), après la sphère ; puis tout recommence (CGW) `[V]`.
