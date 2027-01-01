# Sources — fiche d'instance : Worqor Lar Dor et Worqor Lar Dor (extrême)

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire du premier défi de l'épopée de Dawntrail. La fiche masque ce nom et la note carrefour ne l'écrit pas.

Deux missions du patch 7.0 : « Worqor Lar Dor » (défi d'épopée, niveau 93) et « Worqor Lar Dor (extrême) » (niveau 100).

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 7.0 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index, 24 pages lues) ; 7.1 : `…/topics/detail/6d522ecb4153f567f7d5f7a80891d8be0e407b0c/` ; 7.2 : `…/368fe4ca93995b762cc2d654536c86c20f5e3a36/` ; 7.4 : `…/4432a2b957590a2292334c1e1e8f84954a90b25f/` | 2027-01-01 | 7.0 à 7.58 | Recherche du nom de la mission : accès, Écho, monture, Renforts. Aucune mécanique du combat changée |
| XIVAPI v2 (`language=fr` et `en`) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/y6fa/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Missions, quêtes, Renforts, actions, effets, messages, carte |
| CGW — Worqor Lar Dor ; (Extreme) | https://ffxiv.consolegameswiki.com/wiki/Worqor_Lar_Dor (`?action=raw`) | 2027-01-01 | 7.0 | Normal : déroulé complet. Extrême : description des attaques, sans chronologie |
| Icy Veins — Worqor Lar Dor Trial Guide ; (Extreme) (Lyra) | https://www.icy-veins.com/ffxiv/worqor-lar-dor-trial-guide , `…/worqor-lar-dor-extreme-trial-guide` | 2027-01-01 | 7.0 (2024-06-29 et 2024-07) | Normal bref ; extrême détaillé |
| Thonky — Worqor Lar Dor | https://www.thonky.com/final-fantasy-xiv/duties/worqor-lar-dor | 2027-01-01 | 7.0 | Normal, rédigé séparément de CGW |
| Game8 (anglais) — Worqor Lar Dor (Normal) | https://game8.co/games/Final-Fantasy-XIV/archives/462892 | 2027-01-01 | 7.05 | Normal, avec captures |
| Game8 (japonais) — défi normal | https://game8.jp/ff14/621916 | 2027-01-01 | revu le 2026-09-07 | Normal, le plus récent, avec captures |
| WTFDIG — EX1 | https://wtfdig.info/70/ex1 (texte du fichier `chunks/*.js`, schémas `/70/ex1/hector-*.webp`) | 2027-01-01 | 7.0 | Extrême : stratégie de Hector, 26 schémas |
| MmoGah — Extreme Trial Mechanics Guide | https://www.mmogah.com/news/ffxiv/ffxiv-dawntrail-valigarmandaworqor-lar-dor-extreme-trial-mechanics-guide | 2027-01-01 | 7.0 (2024-07-11, revu le 2026-11-18) | Extrême, résumé de la vidéo de Mrhappy ; site marchand |
| BossMod (code source, modules T01 et Ex1) | https://github.com/awgil/ffxiv_bossmod (`BossMod.Modules/Dawntrail/`) | 2027-01-01 | 7.0 | Lu comme relevé de positions et d'ordre des attaques ; outil tiers non officiel, jamais conseillé aux lecteurs |

Écartée : Skycoach (site marchand, texte très proche de celui d'Icy Veins). Non lue : Gamer Escape. Non regardées : les vidéos de MTQcapture, Hector Hectorson, Hope Productions et Mrhappy.

## worqor-lar-dor-spoiler

- SPOILER : l'adversaire s'appelle Valigarmanda, BNpcName 12854 `[O]`.
- Le titre de la mission est un nom de lieu, que la base ne marque pas : il reste en clair.
- Le nom du boss est masqué (`revelateur: true` dans les deux difficultés) : la description officielle de la mission le lie à un événement de l'épopée. Le jeu, lui, ne le masque pas.
- La quête est affichée : son nom, « Calamité déchaînée », ne cite pas le boss, son PNJ est connu d'avant l'extension et son lieu est la zone traversée à ce moment. La base publie déjà ce nom de quête.
- Les alliés des Renforts sont nommés par CGW : la fiche ne les cite pas.
- Plusieurs messages du jeu contiennent le nom du boss : la fiche les décrit sans les recopier.

## worqor-lar-dor-acces

Missions `[O]` (ContentFinderCondition) :

- 832 « Worqor Lar Dor » : niveau 93, synchronisé au niveau 94, aucun niveau d'objet demandé (ItemLevelRequired 0), 8 joueurs, 60 minutes, dans la mission aléatoire des défis et celle des mentors. Game8 (anglais) écrit 635 : contredit par les données et par CGW (champ vide), non repris.
- 833 « Worqor Lar Dor (extrême) » : niveau 100, niveau d'objet 690, 8 joueurs, 60 minutes. Dans aucune mission aléatoire.
- Plafond d'équipement : ItemLevelSync 0 pour les deux. La feuille ParamGrow donne 663 au niveau 94 et 690 au niveau 100 `[O]` ; la fiche n'en dit rien.
- Renforts : oui pour 832 (feuille DawnContent, ligne 26 ; notes 7.4) `[O]`. Rien pour 833.

Accès :

- Normal : quête d'épopée 70430 « Calamité déchaînée » (*The Skyruin*), niveau 93, donnée par Erenville à Urqopacha, prérequis 70429 « Suivez le gant » (*Pointing the Way*) `[O]`. Son paramètre INSTANCEDUNGEON0 vaut 20093, le contenu de la mission 832 `[O]`. Confirmé par CGW, Thonky, Game8 `[V]`. Icy Veins écrit « level 83 » : coquille.
- Extrême : 70540 « Un ménestrel au Tural » (*How the West Was Sung*), ménestrel errant, Tuliyollal, prérequis 70495 « Le sentier de l'aurore » (*Dawntrail*), dernière quête d'épopée de la 7.0 `[O]`. Il faut ensuite reparler au ménestrel et choisir ce combat `[V]` (CGW, Icy Veins, Skycoach). L'extrême n'a pas de quête à elle : pas d'entrée au catalogue du site.
- L'extrême est passé de l'outil de raid à l'outil de mission en 7.1 `[O]`.
- Écho, depuis la 7.1 `[O]` : normal, 10 % de plus par échec survenu au moins 3 minutes après le début, jusqu'à 50 % ; extrême, 5 %, jusqu'à 25 %, sauf si l'on recommence moins de 3 minutes après le début.
- Renforts : le combat commence avec un effet Volonté inébranlable (*Willful*), consommé à la place d'une mise à terre et remplacé par Persévérance absolue (*Will to Live*), qui immobilise quelques secondes ; tomber de l'arène fait recommencer `[R]` (CGW ; noms et description des effets `[O]`). La 7.4 y a ajouté une récupération de PV `[O]`.
- Monture de l'extrême : plus fréquente depuis la 7.2, échange contre 99 totems auprès de Uah'shepya, Solution Neuf (8.7, 13.5) `[O]`. Un totem par victoire et par joueur, dix pour une arme `[R]` (CGW). Décrite dans `.kb/game/systemes/montures/defis-extremes-endwalker-dawntrail.md`.

## worqor-lar-dor-noms

Actions `[O]` (numéros normal / extrême ; tailles en unités du jeu) :

| Anglais | Français | Numéros | Forme |
|---|---|---|---|
| Strangling Coil | Enroulement sinueux | 36160 / 36816 | anneau, 30 de rayon ; trou de 8 (BossMod) |
| Slithering Strike | Frappe sinueuse | 36158 / 36812 | demi-cercle, rayon 24 |
| Susurrant Breath | Souffle sinueux | 36156 / 36808 | cône, repère de 80° |
| Ice Talon | Serres de glace | 36185 / 36859 | cercle, rayon 6 |
| Skyruin | Désastre vivant | 36161 à 36163, 38338 / 36817 à 36820, 38339, 38340 | toute l'arène |
| Disaster Zone | Zone de désastre | 36164 à 36167 / 36821 à 36826 | toute l'arène |
| Thunderous Breath | Souffle du dragon | 36176 / 36835 | cône de 135°, portée 50 |
| Hail of Feathers | Déluge de plumes | 36361 / 36893 à 36898 | toute l'arène |
| Blighted Bolt | Éclairs de foudre catastrophiques | 36173, 36174 / 36832, 36833 | 3 par joueur ; 7 ou 8 par plume |
| Arcane Lightning | Éclairs foudroyants | 39001, 39002 | bande, largeur 5 |
| Northern Cross | Croix du nord | 36168, 36169 / 36827, 36828 | bande, largeur 25 |
| Freezing Dust | Poussière glaçante | 36177 / 36848 | toute l'arène |
| Chilling Cataclysm | Désastre glaçant | 39265 / 36803 | croix, largeur 5 |
| Ruinfall | Plongeon calamiteux | 36186 à 36189, 39129 / 36860 à 36863, 39130 | tour de rayon 6, poussée, cercles de rayon 6 |
| Ruin Foretold | Signe de désastre | 38545 / 38546 | toute l'arène |
| Calamitous Cry | Cri calamiteux | 36192 à 36194 / 36866 à 36869 | bande, largeur 6 |
| Calamitous Echo | Écho calamiteux | 36195 / 36870 | cônes de 20°, portée 40 |
| Tulidisaster | Désastre du Tural | 36197 à 36200 / 36872 à 36875, 37452 à 37455 | trois coups |
| Eruption | Éruption | 36191 / 36865 | cercle, rayon 6 |
| Spikesicle | Stalactopointe | — / 36850 à 36857 | quatre courbes et une ligne |
| Triscourge | Tri-fléau | — / 36839 | toute l'arène |
| Volcanic Drop | Obus volcanique | — / 36836 à 36838 | 20 (volcan), 2 (petits cercles) |
| Charring Cataclysm | Désastre brûlant | — / 36804 | cercle, rayon 4 |
| Crackling Cataclysm | Désastre foudroyant | — / 36801 | cercle, rayon 6 |
| Mountain Fire | Feu de montagne | — / 36876 à 36890 | tour de rayon 3, cône de 40 de portée |
| Wrath Unfurled | Rage déployée | — / 36871, 39237 | toute l'arène |

L'attribution d'un numéro au normal ou à l'extrême suit l'ordre des séries et BossMod `[?]`.

Effets `[O]` : Début de commotion cérébrale (*Trauma*, 3796) ; Commotion cérébrale (*Concussion*) ; Lévitation (*Levitation*, 4219) ; Réfrigération (*Freezing Up*) ; Congélation (*Deep Freeze*) ; Flammes catastrophiques (*Perpetual Conflagration*, 4122 : dégâts périodiques et dégâts reçus augmentés, jusqu'à la défaite du boss) ; Catastrophe de feu, Grande et Petite catastrophe de feu (*Calamity's Flames*, *Inferno*, *Embers*) ; Catastrophe de glace, Grande et Petite (*Calamity's Frost*, *Bite*, *Chill*) ; Catastrophe de foudre et Grande catastrophe de foudre (*Calamity's Bolt*, *Fulgur*).

Ennemis `[O]` : pylônes de feu, de glace et de foudre (12858 à 12860) ; sphère arcanique (12857) ; amas de glace (12856). Actions de rôle `[O]` : Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559).

## worqor-lar-dor-normal

Mission 832. CGW, Thonky, Icy Veins et les deux pages Game8 concordent, sauf sur les points signalés.

- Plateforme d'où l'on peut tomber, boss toujours au nord `[V]` (Icy Veins, CGW pour la chute ; Game8).
- Trois gestes sans barre d'incantation, zone affichée tard `[V]` (CGW, Game8) : il tourne, rester au centre ; il lève les griffes, sortir du grand cercle de ciblage ; il ouvre le bec, coins nord-est et nord-ouest `[V]` (CGW, Thonky, Game8).
- Un coup de ces gestes donne Début de commotion cérébrale ; deux, Commotion cérébrale, qui immobilise `[V]` (CGW, Icy Veins, Game8).
- Serres de glace : un cercle sur chaque tank, puis des dégâts périodiques `[V]` (CGW, Thonky).
- Désastre vivant : dégâts de groupe, puis sol de foudre ou de neige, dans un ordre variable `[V]` (Icy Veins, CGW, Game8 japonais).
- Foudre : 12 cases, les quatre coins et les deux du milieu font flotter `[R]` (CGW ; mêmes cases dans BossMod et sur les schémas de Hector). Game8 japonais en compte cinq : écarté. Souffle du dragon : flotter `[V]`. Quatre plumes, chacune blesse le groupe `[V]` (CGW, Game8). Ensuite la foudre frappe ceux qui flottent et chaque plume explose `[V]` (CGW, Game8 japonais et anglais) ; Thonky écrit que des joueurs au hasard reçoivent un cercle, à ne pas superposer, sans flotter. Cinq cercles violets, une rangée libre `[V]` (CGW, Thonky, Game8).
- Neige : avalanche en biais, annoncée par des flèches `[V]` ; repousse `[R]` (CGW). Poussière glaçante : bouger deux ou trois secondes `[V]` (deux pour CGW, trois pour Game8 japonais). Libérer les joueurs gelés `[V]` (Icy Veins, Game8). Deux sphères à huit lignes, ensemble `[V]` ; s'éloigner un peu `[R]` (Game8).
- Plongeon calamiteux : tour à deux tanks, poussée depuis le nord, cercles au fond `[V]` (CGW, Thonky, Game8). La tour se résout avant la poussée `[V]` (CGW, Game8 japonais). Poussée annulable `[V]` (CGW, Game8). Le nombre de cercles n'est donné qu'en extrême : la fiche dit « des cercles ».
- Trois pylônes à détruire avant 100, cônes alternés, ligne à partager `[V]` (CGW, Thonky, Icy Veins, Game8). Puis Désastre du Tural, trois coups `[V]`, avec le temps de soigner entre eux `[R]` (Game8 japonais).
- Flammes catastrophiques jusqu'à la fin `[V]`. Éruption : trois séries sur deux joueurs (CGW), trois joueurs (Game8) `[?]` : la fiche dit « quelques joueurs ».
- Deuxième passage : souffle et cercles violets, bec et cercles violets, avalanche et sphères, poussière et sphères ; puis tout recommence `[V]` (CGW, Game8 ; bec et cercles violets : CGW seul).

## worqor-lar-dor-extreme

Mission 833. Icy Veins, WTFDIG (Hector) et MmoGah (Mrhappy) écrivent séparément ; CGW décrit les attaques ; BossMod donne l'ordre.

- Deux groupes de quatre, paires d'un DPS et d'un tank ou soigneur `[V]` (Icy Veins, MmoGah, WTFDIG).
- Stalactopointe : des tracés en série, blocs de glace qui explosent dans l'ordre `[V]` (CGW, Icy Veins) ; dix tracés `[V]` (CGW, BossMod). Départ contre le mur du côté où va le deuxième tracé, traversée après deux coups `[V]` (WTFDIG, MmoGah). Icy Veins décrit le trajet autrement (suivre les courbes depuis le bord où elles commencent) `[?]` : la fiche suit les deux autres.
- Flammes toujours en premier ; neige ou foudre ensuite, ordre variable `[V]` (Icy Veins, MmoGah, BossMod).
- Volcan, puis petits cercles, deux séries `[V]` (Icy Veins, MmoGah, WTFDIG). Geste puis partage par deux `[V]`. Petite catastrophe de glace par moitié du groupe, bouger environ deux secondes `[V]` (CGW, Icy Veins, WTFDIG).
- Feu de montagne : six coups, tour pour un tank, cône sûr derrière lui à l'opposé du boss `[V]` (CGW, Icy Veins, MmoGah, WTFDIG). Alterner `[V]`. Icy Veins permet trois coups sous invulnérabilité, WTFDIG dit que les dégâts périodiques durent plus longtemps qu'elle `[?]` : la fiche ne la conseille pas.
- Trois partages à quatre avec flaques `[V]` ; sens de la marche : du fond vers le boss pour Icy Veins et WTFDIG `[V]`, l'inverse pour MmoGah.
- Catastrophe de foudre : un cercle sur chacun `[V]`.
- Pylônes : côtés d'abord, puis milieu ; lignes sur les deux tanks ou les deux soigneurs à tour de rôle, le plus proche du boss prend le plus `[V]` (Icy Veins, MmoGah). Au milieu, les deux groupes restent séparés `[R]` (MmoGah) ; le coup rend vulnérable à la magie `[R]` (Icy Veins). Les dégâts du boss montent à chaque cri `[V]` (CGW, Icy Veins, MmoGah).
- Neige : tanks dans les coins du côté du boss, soigneurs et DPS au fond, à trois `[V]` (Icy Veins, MmoGah, WTFDIG). Avalanche avec un geste `[V]`. Cinq sphères, deux abris possibles près du boss, à l'opposé de la sphère la plus au nord `[V]` (Icy Veins et MmoGah pour les deux places, WTFDIG pour la règle). Stalactopointe avec avalanche `[V]`. Geste, sphères, avalanche, Poussière glaçante, éclairs `[V]` (Icy Veins, MmoGah, BossMod). Serres de glace sur les deux premiers de la liste d'hostilité `[V]` (CGW, WTFDIG).
- Foudre : partage à quatre ; ne pas flotter pour Icy Veins, tous au même niveau pour WTFDIG `[?]` : rester au sol satisfait les deux. Six plumes dont le choc dépend de la distance, première à l'est ou à l'ouest, tourner, détruire la première `[V]` (Icy Veins, MmoGah, WTFDIG). Foudre au sol, glace en l'air, puis l'inverse `[V]`. Flotter pendant Éclairs de foudre catastrophiques tue `[R]` (MmoGah). Geste puis un cercle sous chacun `[V]`. Cinq lignes et Souffle du dragon `[V]`.
- Plongeon calamiteux : tour à deux tanks, trois cercles au fond `[V]` (CGW, schéma de Hector) ; annuler la poussée `[V]` (WTFDIG, Icy Veins, MmoGah).
- Fin : Rage déployée, Feu de montagne, Désastre du Tural fatal au troisième coup `[V]` (Icy Veins, BossMod ; CGW et WTFDIG pour le troisième coup). MmoGah place Désastre du Tural avant Feu de montagne `[?]`.

## worqor-lar-dor-schemas

- Carte `[O]` : `y6fa/00`, SizeFactor 400, la même pour les deux territoires (1195 et 1196). L'arène y est un rectangle centré (50 %, 50 %) de 7,8 % sur 5,9 % de l'image, soit 40 sur 30 unités (mesuré sur l'image ; même taille dans BossMod).
- Tailles des attaques : feuille Action. Le sens de ses champs CastType, EffectRange et Omen n'est documenté par aucune source lue `[?]` ; les formes concordent avec les guides.
- Points d'origine du demi-cercle et du cône, places des pylônes, des tanks, des paires, des flaques, des dalles vertes et des cinq sphères : relevés à l'œil sur les schémas de Hector et ramenés à l'échelle `[?]`. Le motif des cinq sphères a été vérifié par le calcul : l'abri est hors de toutes les lignes, avec une marge d'une unité seulement.
- En normal, la place des quatre plumes, des deux sphères, des cercles du fond et de la rangée libre est un exemple `[?]` ; les cercles du fond reprennent le schéma de l'extrême.
- L'avalanche couvre une moitié de l'arène, coupée selon une diagonale du nord-ouest au sud-est, côté nord-est ou sud-ouest (BossMod, schéma de Hector) `[R]`.
- Cônes des pylônes : ouverture de 20° `[R]` (BossMod), orientation relevée sur le schéma de Hector, qui coupe l'arène en dix bandes d'environ 18° `[?]`. La fiche dessine des cônes de 18°.
- Poussée de Plongeon calamiteux : 21 unités en normal, 25 en extrême `[R]` (BossMod).
- Bec ouvert pendant une avalanche : la limite de l'avalanche passe par le coin nord-ouest ; rester en retrait contre le bord est une déduction du calcul `[?]`.
