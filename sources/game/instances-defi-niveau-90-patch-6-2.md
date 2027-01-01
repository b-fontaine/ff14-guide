# Sources — fiche d'instance : La Toison des tempêtes et La Toison des tempêtes (extrême)

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire d'un défi de l'épopée d'Endwalker (6.2). La fiche et la note carrefour n'en reprennent que ce que dit defi-niveau-90-patch-6-2-spoiler.

Deux missions du patch 6.2 : « La Toison des tempêtes » (défi d'épopée) et « La Toison des tempêtes (extrême) ».

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2027-01-01 | 6.2 | Ajout des deux missions (nom masqué « ??? »), accès, échange, mission aléatoire |
| Lodestone FR — 6.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/effe38bb429b553455582b9091a34d22bce2af9a/ | 2027-01-01 | 6.3 | Écho des deux versions ; extrême déplacé vers l'outil de mission |
| Lodestone FR — 6.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a25b89e87ce747f28fc45353fcb26b8e56333a86/ | 2027-01-01 | 6.4 | Monture plus fréquente, échange contre 99 totems |
| Lodestone FR — 7.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/dfacdc73285bfbeca1d9abf632440e46d1c9a99d/ | 2027-01-01 | 7.0 | Extrême ajouté aux Aventures imaginaires de Khloe |
| Lodestone FR — toutes les autres notes de 6.2 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index) | 2027-01-01 | 6.2 à 7.58 | Recherche du nom de la mission et du boss : aucun changement du combat |
| XIVAPI v2 (`language=fr` et `en`) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/z5fa/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Missions, quêtes, actions, effets, carte |
| CGW — Storm's Crown | https://ffxiv.consolegameswiki.com/wiki/Storm%27s_Crown (`action=raw`) | 2027-01-01 | 6.2 | Combat normal, déroulement complet |
| CGW — Storm's Crown (Extreme) | https://ffxiv.consolegameswiki.com/wiki/Storm%27s_Crown_(Extreme) (`action=raw`) | 2027-01-01 | 6.2 | Extrême : attaques, chronologie, explications |
| Icy Veins — Storm's Crown Trial Guide | https://www.icy-veins.com/ffxiv/storms-crown-trial-guide | 2027-01-01 | 6.2, mis à jour le 2022-08-24 | Combat normal, par Lyra |
| Icy Veins — Storm's Crown Extreme Trial Guide | https://www.icy-veins.com/ffxiv/storms-crown-extreme-trial-guide | 2027-01-01 | 6.2 (journal : 2022-08-23) | Extrême, par Lyra |
| The Balance — Storm's Crown (Extreme) | https://www.thebalanceffxiv.com/encounters/extreme/ex4/ | 2027-01-01 | 6.2, mis à jour le 2022-09-12 | Extrême ; texte très proche de celui d'Icy Veins, compté comme une seule source avec lui |
| Thonky — Storm's Crown | https://www.thonky.com/final-fantasy-xiv/duties/storms-crown | 2027-01-01 | 6.2 | Combat normal, rédigé séparément |
| Gamepur — défi normal | https://www.gamepur.com/guides/how-to-complete-the-storms-crown-trial-in-final-fantasy-xiv | 2027-01-01 | 6.2, 2022-08-23 | Combat normal, court |
| Gamepur — défi extrême | https://www.gamepur.com/guides/how-to-complete-barbariccia-ex-in-final-fantasy-xiv | 2027-01-01 | 6.2 | Extrême |
| TheGamer — défi extrême | https://www.thegamer.com/final-fantasy-14-ffxiv-barbariccia-storms-crown-extreme-guide/ | 2027-01-01 | 6.2 | Extrême, explications longues |
| Game8 (japonais) — défi normal | https://game8.jp/ff14/478420 | 2027-01-01 | 6.2, page mise à jour le 2026-09-07 | Combat normal |
| Game8 (japonais) — défi extrême | https://game8.jp/ff14/477950 | 2027-01-01 | 6.2, page mise à jour le 2026-09-29 | Extrême, schémas d'arène relevés |
| Elemental Raid Macros | https://meynananeytha.github.io/FFXIV-Elemental-Raid-Macros/6.0_endwalker/extreme_trials/barbariccia | 2027-01-01 | 6.2 | Extrême : reprend la macro de Game8, n'est donc pas une source indépendante |
| BossMod (code source) | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker (T04, Ex4) | 2027-01-01 | — | Formes, distances, ordre des attaques |

Non lues : Pro Game Guides (erreur 403). Non regardées : les vidéos liées par CGW et Icy Veins.

## defi-niveau-90-patch-6-2-spoiler

- La base marque le nom de la mission `SPOILER` ; la fiche porte `titre_revelateur: true` et un `slug` neutre. Les notes 6.2 et 6.3 elles-mêmes masquent d'abord la mission (« ??? »).
- SPOILER : l'adversaire s'appelle Barbariccia, « maîtresse du vent », BNpcName 10298 (normal) et 11398 (extrême) `[O]`. Son nom et la description de la mission racontent l'histoire : la fiche écrit « le boss », au masculin.
- SPOILER : le boss se bat avec sa chevelure. Les attaques dont le nom le dit ne sont pas citées dans la fiche : Raid capillaire (*Hair Raid*), Tresse laquée (*Hair Spray*), Fouet capillaire (*Hair Flay*), Repassage capillaire (*Iron Out*). Barbarie sauvage (*Savage Barbery*) ne l'est pas non plus : ce nom joue sur celui du boss. Deux sont données dans une seule langue : « Boucle de fer » (*Curling Iron*) et *Upbraid* (« Natte sermonneuse »).
- SPOILER : la quête du normal est donnée par Zero, dans le « Territoire de Zero » `[O]` : la fiche ne nomme ni la quête, ni le PNJ, ni le lieu.
- Le totem et les armes de l'extrême portent un titre du boss : non repris dans la fiche ni dans la note.

## defi-niveau-90-patch-6-2-acces

Missions `[O]` (ContentFinderCondition) :

- 870 « La Toison des tempêtes » (*Storm's Crown*) : niveau 90, niveau d'objet 585, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS), 60 minutes. Dans la mission aléatoire des défis (données et note 6.2) et celle des mentors.
- 871 « La Toison des tempêtes (extrême) » (*Storm's Crown (Extreme)*) : niveau 90, niveau d'objet 600, 8 joueurs, 60 minutes. Dans la mission aléatoire des mentors, pas dans celle des défis.
- Patch 6.2 confirmé : la note 6.2 ajoute deux défis « ??? » et « ??? (extrême) » aux mêmes niveaux d'objet (585 et 600), et CGW nomme ce patch `[V]`.
- Plafond d'équipement : `ItemLevelSync` 0 pour les deux missions ; la feuille ParamGrow donne 660 au niveau 90, plafond appliqué par la synchronisation de niveau `[O]`.
- Renforts : aucun `[O]`. La feuille DawnContent (missions proposées avec des Renforts ou l'Adjuration) ne contient ni 870 ni 871.

Accès :

- Normal : pendant la quête d'épopée 70133 « Qui sème le vent récolte la tempête » (*The Wind Rises*), niveau 90, prérequis 70132 « Nulle part où fuir » `[O]` ; son paramètre INSTANCEDUNGEON0 vaut 20084, le contenu de la mission 870 `[O]`. Confirmé par CGW, Thonky, Icy Veins et Game8 `[V]`.
- Extrême : avoir terminé la quête d'épopée (« ??? » dans la note 6.2), puis parler au ménestrel errant à Vieille Sharlayan (12.7, 14.2) `[O]`. Icy Veins nomme *The Wind Rises* `[R]`. CGW donne comme quête requise « Vers sharlayanais » (*I Wandered Sharlayan as a Minstrel*, 69707) `[R]`, prérequis 70000 « Arpenteur des finitudes » `[O]`. Elle sert à tous les extrêmes d'Endwalker : la mission n'a pas de quête à elle, donc aucune entrée au catalogue du site.
- À la sortie, l'extrême passait par l'outil de raid ; depuis la 6.3, par l'outil de mission `[O]`.
- Écho depuis la 6.3 : après un échec survenu au moins 3 minutes après le début, 10 % de plus par échec, jusqu'à 50 % en normal ; 5 %, jusqu'à 25 % en extrême `[O]`.
- Récompense de l'extrême : échange auprès de Nesvaaz, à Radz-at-Han (10.6, 10.0) `[O]` (6.2). Deux totems par victoire, dix pour une arme `[V]` (CGW, Icy Veins ; Game8 pour les deux totems). La monture tombe plus souvent depuis la 6.4 et s'échange depuis contre 99 totems `[O]`.
- Aucune mécanique changée depuis la 6.2 dans les notes lues : les guides d'août et septembre 2022 restent valables.

Carte `[O]` : `z5fa/00`, SizeFactor 400, la même pour les deux territoires (1071 et 1072). Le disque dessiné est centré (50 %, 50 %) ; son rayon, mesuré sur l'image, est de 80 pixels sur 2048, soit 20 unités du jeu : c'est exactement l'arène de 20 unités de rayon donnée par CGW et BossMod `[V]`. Sur un recadrage de côté 8, le disque a un rayon de 48,8 et une unité vaut 2,44.

Actions `[O]` (rayon et largeur en unités du jeu ; numéros normal / extrême) :

| Anglais | Français | Numéros | Forme |
|---|---|---|---|
| Void Aero IV | Giga Vent du néant | 30134 / 30064 | toute l'arène |
| Void Aero III | Méga Vent du néant | 30135 / 30065 | cercle, rayon 5 |
| Void Aero | Vent du néant | 29802, 29803 / — | cercle, rayon 4 |
| Raging Storm | Tempête enragée | 30136 / 30066 | toute l'arène |
| Savage Barbery | Barbarie sauvage | 30144, 30145, 30138, 30139 / 30074, 30075, 30068, 30069 | bande, largeur 12 ; anneau, rayon extérieur 20 (intérieur 6 : BossMod) ; épée : cercle, rayon 20 |
| Hair Raid | Raid capillaire | 30147 / 30077 (éventail), 30079 (anneau) | éventail de 120° (modèle de zone `gl_fan120` en normal) |
| Hair Spray | Tresse laquée | 30171 / 30118 | cercle, rayon 4 puis 5 |
| Deadly Twist | Nœud fatal | 30172 / 30119 | cercle à partager, rayon 6 |
| Teasing Tangles, Tangle | Emmêlement railleur, Emmêlement | 30174, 30176 / 30121, 30123 | cercles, rayon 6 |
| Secret Breeze | Brise secrète | 30149 / 29717, 30081 | éventails de 30° en normal, de 45° en extrême |
| Hair Flay | Fouet capillaire | — / 29715 | cercle, rayon 10 |
| Upbraid | Natte sermonneuse | (30173) / 30120 | cercle à partager, rayon 3 |
| Entanglement | Enchevêtrement | — / 30125 | |
| Curling Iron, Voidstrom | Boucle de fer, Tempête du néant | 30130, 30178, 30141 / 30130, 30131, 30071 | toute l'arène ; cercle central, rayon 6 |
| Catabasis | Catabase | 30140 / 30070 | toute l'arène |
| Brutal Rush, Brutal Gust | Ruée brutale, Rafale brutale | 30150 à 30152 / 30083 à 30085 | bande, largeur 4 |
| Warning Gale, Winding Gale | Vent alarmant, Vent sinueux | 30153, 29831, 30155 / 30087, 29830, 30089 | cercle, rayon 6 ; bras courbes ; bandes, largeur 4 |
| Boulder | Conglomérat | 30167 / 30109 | cercle, rayon 10 (CGW écrit 12) |
| Brittle Boulder | Petit conglomérat | — / 30110 | cercle, rayon 5 |
| Boulder Break | Conglomérat pesant | 29647 / 29571 | cercle, rayon 5 / 6 |
| Bold Boulder | Grand conglomérat | 30166 / 30107 | dégâts qui baissent avec la distance |
| Trample | Martèlement | 30170 / 30114 | cercle à partager, rayon 6 |
| Knuckle Drum | Batterie de poings | 30164, 30165 / 30104, 30105 | toute l'arène |
| Blow Away | Coups convulsifs | 30163 / 30102 | cercle, rayon 6 |
| Impact | Impact | 30168, 30169 / 30112, 30113 | cercle, rayon 6 ; repoussement |
| Touchdown | Atterrissage | 29805 / — | repoussement |
| Blustery Ruler, Tousle | Despote venteux, Ébourrifage | 30160, 30161 / 30096, 30098 | cercle, rayon 6 ; tornades, rayon 2 |
| Dry Blows | Coups secs | 30162 / 30099, 30100 | cercle, rayon 3 |
| Tornado Chain | Chaîne de tornades | 30158, 30159 / 30092, 30093 | cercle, rayon 11, puis anneau, rayon extérieur 20 |
| Iron Out | Repassage capillaire | — / 30133, 29781 | toute l'arène |
| Maelstrom | Charybde | — / 30142 | incantation de 9 secondes |

Effets `[O]` : Enchevêtrement (*Tangled*, Status 3284) : marche ralentie et dégâts continus, plus forts si l'on veut trop s'éloigner. Brûlure du vent (*Windburn*).

## defi-niveau-90-patch-6-2-normal

La Toison des tempêtes, mission 870. CGW, Thonky, Icy Veins, Gamepur et Game8 écrivent séparément et concordent sur les attaques.

- Arène ronde. Un anneau de vent dangereux en occupe le bord dès la deuxième partie `[V]` (CGW, Thonky, Icy Veins) ; brûlure de 12 secondes `[R]` (CGW). Sa largeur en normal n'est pas mesurée : 5 unités d'après l'extrême (CGW), estimation de BossMod pour le normal `[?]`.
- Barbarie sauvage : flèche courbe vers un bord, l'épée y tombe avec un grand cercle ; lames en arc au-dessus = ligne, lames en cercle autour = anneau, seuls les pieds du boss sont sûrs `[V]` (les cinq guides). L'une ou l'autre version vient en premier (CGW) ; Thonky et Icy Veins ne fixent pas d'ordre sûr, Thonky décrit la ligne d'abord. La ligne est perpendiculaire à la flèche `[R]` (CGW pour l'extrême ; Gamepur : se mettre sur les côtés).
- Raid capillaire : le boss saute à son épée et balaie l'arène ; sûr au mur, à gauche ou à droite de l'épée `[V]`. Plus tard, des cercles sur des joueurs s'ajoutent `[V]` (CGW : quatre ; Thonky : tous). Game8 signale deux partages à la place `[R]`.
- Méga Vent du néant : partagé par les deux tanks `[V]`. Mortel pour les autres, probablement `[R]` (CGW).
- Emmêlement railleur : quatre cercles, deux joueurs attachés par cercle, ralentis ; ramenés au centre et blessés s'ils sortent `[V]`. Brise secrète : deux séries d'éventails, entre les premiers puis à leur place `[V]`. Centres à 12 unités du milieu, rayon permis 8 unités (BossMod ; CGW écrit 8 pour l'extrême) `[R]`.
- Nœud fatal : partage de groupe `[V]`. Vent du néant : cercles sous les joueurs `[V]` (CGW, Thonky, Game8).
- Boucle de fer : recul et étourdissement, sortir du centre ; puis scène et Catabase, très forte `[V]`. Transcendance du tank en secours `[R]` (Icy Veins). Passage vers 70 % des PV `[R]` (CGW).
- Ruée brutale et Rafale brutale : charge faible sur un joueur, puis ligne rapide `[V]`.
- Vent sinueux : cercle central et six bras courbes, doubles au bord, deux séries de lignes, puis de nouveau cercle et bras `[V]` (CGW, Thonky).
- Ensuite : partage et rocher en même temps, sortir du grand cercle, puis Conglomérat pesant sur les deux tanks, séparés `[V]` (CGW, Thonky, Icy Veins). Ce coup revient après le deuxième Emmêlement `[R]` (CGW). Places du schéma : exemple `[?]`.
- Batterie de poings : dix coups puis un plus fort `[V]` (BossMod et CGW pour l'extrême ; CGW : coups répétés en normal).
- Grand conglomérat sur un tank, partage en même temps, côtés opposés `[V]` (Thonky, Icy Veins, Game8, CGW).
- Despote venteux : tornades lentes depuis le centre, qui projettent en l'air `[V]`. Chaîne de tornades : cercle puis anneau ; puis cercles sur des joueurs `[V]` (CGW, Thonky, Icy Veins).
- Coups convulsifs, avec les charges `[V]` (Icy Veins, CGW).
- Deuxième Emmêlement : Chaîne de tornades et Atterrissage ; se rapprocher du repère sans sortir du cercle, ou annuler le recul `[V]` (Thonky, Game8, Icy Veins). CGW dit au contraire d'aller vers le bord de son cercle, pour ne pas toucher l'anneau de vent : c'est le même but, la formule de Thonky et Game8 est retenue.
- Impact : recul depuis le centre `[V]` (CGW, Icy Veins) ; mortel sous le boss `[R]` (Icy Veins ; CGW n'en parle pas). Coups secs `[V]`.
- Troisième Emmêlement : tornades et Chaîne de tornades, puis Batterie de poings `[V]` (CGW, Icy Veins, Game8). Puis tout se répète `[V]`.

## defi-niveau-90-patch-6-2-extreme

La Toison des tempêtes (extrême), mission 871. CGW, Game8, Icy Veins (avec The Balance), Gamepur et TheGamer concordent ; BossMod confirme l'ordre et les formes.

- Places : tanks au nord et au sud, soigneurs à l'est et à l'ouest, DPS dans les diagonales ; deux groupes d'un tank, un soigneur, deux DPS `[V]`. Paires : chaque DPS avec le tank ou soigneur suivant dans le sens des aiguilles d'une montre `[V]` (Icy Veins, Game8, Gamepur).
- Barbarie sauvage : épée levée = ligne, baissée = anneau ; deux fois de suite, versions inverses `[V]`.
- Raid capillaire : accroupi = éventail depuis le mur, en l'air = anneau ; avec partages sur les soigneurs ou cercles sur chacun ; seconde fois inverse `[V]`. Le coup part plus tard que la fin de l'incantation `[V]` (CGW, BossMod). Au mur avec les cercles : tanks près de l'épée contre le mur, mêlée vers l'intérieur après le coup, les autres le long du mur `[V]` (Game8, TheGamer, CGW).
- Méga Vent du néant : premier tank, perte de résistance au vent pendant 30 secondes, échange `[V]`. Provocation pendant l'incantation `[R]` (Icy Veins, The Balance). Game8 propose une variante où le second tank encaisse le coup puis rend le boss.
- Premier Emmêlement : quatre grands cercles, deux partages à deux, deux joueurs sans marque `[V]`. Partages et sans marque au nord-est et au sud-ouest, grands cercles au nord-ouest et au sud-est `[V]` (Game8, Gamepur). TheGamer place ses repères autrement, et donc ses paires au nord-ouest et au sud-est : à fixer avant. Puis un éventail de 45° vers chaque joueur `[V]`. Places du schéma : relevées sur celui de Game8 `[R]`.
- Boucle de fer, disparition, Catabase : protections pendant l'absence `[V]` (CGW, The Balance). L'anneau de vent couvre 5 unités `[R]` (CGW), confirmé à l'œil par les schémas de Game8.
- Ruée brutale : quatre joueurs d'un même groupe de rôles, tanks et soigneurs d'abord, puis DPS, en alternance `[V]` (Icy Veins, The Balance, TheGamer).
- Vent sinueux avec Conglomérat pesant (partagé par les deux tanks, ou invincibilité), puis tous au centre, rochers au centre, places fixes `[V]`. Le coup des tanks tombe juste après la disparition des bras (CGW, BossMod) ; les bras reviennent pendant la pose des rochers `[V]` (CGW, Game8, TheGamer).
- Chaîne de tornades et quatre partages à deux sur tanks et soigneurs ; les DPS tournent dans le sens horaire `[V]`.
- Batterie de poings, puis quatre séries de Coups convulsifs, en tournant dans le sens horaire `[V]`. Départ au nord à petits pas (Icy Veins, The Balance) ou au sud par quarts de tour (Game8) ; dans les deux cas le groupe finit au sud `[V]`.
- Impact, Grand conglomérat sur les deux tanks, Martèlement sur un soigneur : tanks au nord, groupe au sud, près du cercle sans y entrer `[V]`. Cercle central mortel `[R]` (Icy Veins, The Balance). Recul : 6 unités (BossMod) ou 5 (CGW) `[?]`.
- Deuxième Emmêlement : tornades, petits cercles, Chaîne de tornades, quatre partages à deux, un joueur à gauche et un à droite de chaque cercle `[V]` (CGW, Icy Veins, Game8). DPS sens horaire, tanks et soigneurs sens inverse `[R]` (Game8) : simple convention. Icy Veins et The Balance ajoutent une Brise secrète après ; ni CGW, ni Game8, ni BossMod ne la voient : omise `[?]`.
- Enchevêtrement : quatre symboles, un DPS avec un tank ou soigneur, 5 unités au plus `[V]` (distance : CGW `[R]`). Première fois avec Brise secrète, en diagonale, puis écartés ; deuxième fois avec deux duos marqués, à mêler aux deux duos sans marque `[V]`. Game8 préfère que tanks et soigneurs restent à leur place et que les DPS se laissent tirer vers eux : variante non décrite dans la fiche.
- Quatrième partie : charges, Batterie de poings, quatre séries de cercles, rochers au centre, places fixes avec charges sur les DPS `[V]`. Puis Chaîne de tornades, Impact, cercles sur chacun `[V]`. Puis charges, tornades, Chaîne de tornades, Conglomérat pesant, Vent sinueux, Chaîne de tornades, Grand conglomérat et Martèlement sans recul, Batterie de poings `[V]`.
- Fin : Enchevêtrement et Brise secrète, un lancer d'épée, Giga Vent du néant, puis Charybde, 9 secondes `[V]`. À 11 min 14 `[R]` (Icy Veins, The Balance) ; CGW dit 11 minutes.
- Schémas : formes et rayons des données du jeu et de BossMod, places relevées à l'œil sur les schémas de Game8 et ramenées à l'échelle `[R]`. Les bras courbes de Vent sinueux ne se dessinent pas avec les formes de la fiche : ils sont décrits dans le texte.
