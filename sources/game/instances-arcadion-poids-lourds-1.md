# Sources — fiche d'instance : Poids lourds CCA - match 1

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Premier des quatre combats du troisième et dernier palier de l'Arcadion, le raid à 8 joueurs de Dawntrail (niveau 100). Un seul adversaire, sur un ring carré dont le décor change.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — AAC Heavyweight M1 | https://ffxiv.consolegameswiki.com/wiki/AAC_Heavyweight_M1 (`action=raw`) | 2027-01-01 | combat de 7.4 | Déroulé complet du normal |
| CGW — AAC Heavyweight M1 (Savage) | https://ffxiv.consolegameswiki.com/wiki/AAC_Heavyweight_M1_(Savage) (`action=raw`) | 2027-01-01 | combat de 7.4 ; Écho de 17 %, donc à jour de 7.58 | Tableau des attaques et déroulé du sadique |
| CGW — Feral Fandom, AAC Heavyweight Tier, AAC Heavyweight Tier (Savage), Gabbro | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | 7.4 | Déblocage |
| Icy Veins — AAC Heavyweight M1 Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-heavyweight-m1-normal-raid-guide | 2027-01-01 | mis à jour le 2025-12-19 (7.4) | Attaques et stratégie du normal |
| Icy Veins — AAC Heavyweight M1 Savage Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-heavyweight-m1-savage-raid-guide | 2027-01-01 | mis à jour le 2026-01-12 (7.4) | Stratégie complète du sadique |
| Icy Veins — Savage Catchup: M9S | https://www.icy-veins.com/ffxiv/news/savage-catchup-all-the-must-knows-for-tackling-m9s/ | 2027-01-01 | 7.4 | Points clés ; même site, non compté comme indépendant du précédent |
| Gamer Escape — FFXIV Dawntrail Guide: AAC Heavyweight M1 (Michelle Folts) | https://gamerescape.com/2025/12/28/ffxiv-dawntrail-guide-aac-heavyweight-m1/ | 2027-01-01 | 2025-12-28 (7.4) | Déroulé du normal, vécu et filmé par l'autrice |
| Game8 — ヘビー級1層(ノーマル)の攻略 | https://game8.jp/ff14/750310 | 2027-01-01 | mis à jour le 2026-03-12 | Normal, en japonais |
| Game8 — ヘビー級零式1層の攻略 | https://game8.jp/ff14/754895 | 2027-01-01 | mis à jour le 2026-12-11 | Sadique, en japonais, d'après une vidéo de « Nukemaru » |
| BEAR GAME — ヘビー級 ノーマル１層 簡易解説 | https://www.blogbear.xyz/article/post-51604.html | 2027-01-01 | 2025-12-17 (7.4) | Normal, court ; l'auteur prévient qu'il n'a fait le combat que deux fois |
| Hardcore Gamer — AAC Heavyweight M9S (Savage) Raid Guide (Adam Beck) | https://hardcoregamer.com/ffxiv-dawntrail-aac-heavyweight-m1-savage-guide/ | 2027-01-01 | 7.4 | Sadique |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/6da40c894e4/ , `…/3ea058f9348/` | 2027-01-01 | 7.58 | Boss, conditions, butin en français |
| Lodestone — notes 7.4, 7.41, 7.45, 7.5, 7.51, 7.55, 7.58 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/06944d892fd98cc00b2a28ff77edbafa4f7eef54`, `…/fa89e48b03a6bf6deac50a23fdfc39f7df64fb2a`, `…/2e8a10c44121af50ce86e1b605e10608e15f24d6`, `…/07320affa7e0fcd9685afcbe54fbf55405b6d822`, `…/c46881a31a2c90d0965493c921b434eca09113f8`, `…/99b6bfb8ecac428c7d3bb37dcb84b52f1064320b`, `…/27a249e737d7b041332c7018949035b03d62c081` | 2027-01-01 | 7.4 à 7.58 | Accès, butin, retouches |
| XIVAPI v2, feuilles ContentFinderCondition, ContentFinderConditionTransient, InstanceContent, InstanceContentTextData, InstanceContentBuff, TerritoryType, Map, PlaceName, Quest, Level, Action, Status, BNpcName, ENpcResident, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/x6r9/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Trouvé mais non lu : Eorzean Tavern (https://eorzeantavern.com/m9n-vamp-fatale/), qui réécrit d'habitude CGW.

## match1-notes

Notes officielles `[O]` :

- 7.4 : ajout du palier, niveau 100, niveau d'objet 745 ou plus, 8 joueurs, 90 minutes ; il faut avoir fini la quête « Feral Fandom ». Les coffres donnent des jetons à échanger auprès de Hhihwi, Solution Neuf (X:8.7 Y:13.4) ; un jeton par match et par semaine à la sortie.
- 7.4, sadique (ouvert le 2026-01-06) : niveau d'objet 760 ou plus pour ce match ; accès par l'outil de raid (*Raid Finder*) seulement ; pas deux fois le même job ; il faut parler à Gabbro, Solution Neuf (X:22.3 Y:17.1), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet.
- 7.41 : effets visuels des deux versions retouchés pour mieux distinguer les actions des alliés ; correction de l'affichage d'Entaille funèbre et d'un cas où Griffure sanguine ne partait pas (sadique).
- 7.5 : la limite hebdomadaire sur les récompenses du palier normal est supprimée, sauf pour la récompense de fin du match 4, libérée en 7.58.
- 7.58 : l'Écho du sadique passe à 17 % (PV, dégâts, soins), dès le début du combat, sans augmenter après une défaite. Les données le confirment (InstanceContentBuff 14).

Note officielle 7.56 (lue le 2027-01-01, https://na.finalfantasyxiv.com/lodestone/topics/detail/a8a526ad64db45c8ca8d1c7fdcce8a5eedaa18bc/) : pour le palier sadique des poids lourds, plus de limite hebdomadaire d'entrée ni de butin, coffres toujours complets, accès direct à n'importe quel match, Écho activé `[O]`.

Aucune note lue ne retouche les mécaniques elles-mêmes. La note 7.57 n'a été vue que par sa page CGW.

## match1-noms

Missions `[O]` (ContentFinderCondition) : 1068 « Poids lourds CCA - match 1 », niveau 100, IL 745, dans l'outil de mission et la mission aléatoire des raids normaux ; 1069 « Poids lourds CCA - match 1 (sadique) », niveau 100, IL 760, outil de raid. 8 joueurs, 90 minutes. Plafond d'équipement : `ItemLevelSync` à 0, et la valeur de ParamGrow au niveau 100 (690) est inférieure au minimum demandé ; le plafond réel n'est donc pas établi `[?]`, la fiche n'en parle pas.

Adversaire : l'objectif français est « Vaincre Vamp Fatale » (InstanceContentTextData 43500), le même dans les deux versions, et la fiche officielle du Lodestone le nomme aussi `[O]`. C'est un nom de scène ; la fiche le donne et ne dit rien du personnage.

Déblocage du normal :

- « Le loup solitaire » (*The Lone Wolf*, 70830), dernière quête du palier précédent, précède « L'écho des fans » `[O]`. Icy Veins : il faut avoir fini le quatrième match des poids lourds-légers `[R]`.
- « L'écho des fans » (*Feral Fandom*, 70971), niveau 100, Yaana, Solution Neuf : ouvre le palier `[O]`. Elle ne lance pas encore le combat.
- « Bâillon, domination, sans modération » (*The Breathtaker*, 70972), Yaana, Locaux de la Société de l'Arcadion : c'est elle qui porte la mission (INSTANCEDUNGEON0 = 30154) `[O]`, confirmé par CGW, Icy Veins et Gamer Escape `[V]`.

Déblocage du sadique : aucune quête des données ne porte la mission 30155 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Gabbro à Solution Neuf `[O]` après avoir fini le palier en normal `[V]` (note 7.4, CGW, Icy Veins). SPOILER : la quête finale demandée est « Le serpent séculaire » (*Glory Incarnate*, 70976) `[R]` ; la note officielle masque son nom (« ??? »), la fiche aussi. CGW : aucun sadique antérieur n'est exigé `[R]`. Icy Veins écrit IL 770 pour ce match ; les données et la note 7.4 disent 760 `[O]`.

Carte `[O]` : x6r9/00, « Ring fatal », SizeFactor 400. Le ring est le carré clair central, de 46,1 % à 53,9 % de l'image, soit 40 unités de côté ; les guides le décrivent comme 4 × 4 cases `[V]`, donc 10 unités par case.

Ennemis `[O]` (BNpcName) : torture fatale (*coffinmaker*, 14301), fléau fatal (*fatal flail*, 14302), sceptre fatal (*deadly doornail*, 14303), geôle fatale (*charnel cell*, 14304).

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Voix mortelle | Killer Voice | 45921, 45956 | tout le ring |
| Demi-lunes | Half Moon | 45902 à 45913, 45943 et suivants | demi-cercle, portée 60 ou 64 |
| Piétinement fatal | Vamp Stomp | 45899, 45940 | cercle, rayon 10 |
| Vague de résonance | Blast Beat | 45901, 45941, 45942 | cercle, rayon 8 |
| Attaque extrême | Hardcore | 45915 et 45951 ; 45916 et 45952 | cercle, rayon 6 puis 15 |
| Crissement sadique | Sadistic Screech | 45875, 45876, 45926 | tout le ring |
| Avancée | Dead Wake | 45877, 45927 | bande de 20 × 10 |
| Entaille funèbre | Coffinfiller | 45878 à 45880, 45928 à 45930 | colonne, largeur 5 |
| Vol écorcheur | Flaying Fry | 45923, 45957 | cercle, rayon 5 |
| Cri pénétrant | Penetrating Pitch | 45925, 45958 | cercle, rayon 5 |
| Fauchage du public | Crowd Kill | 45886, 45887, 45933 | tout le ring |
| Final fatal | Finale Fatale | 45888 à 45891, 45934 à 45937 | tout le ring |
| Pulsation pulvérisante | Pulping Pulse | 45894, 45939 | cercle, rayon 5 |
| Libération d'éther | Aetherletting | 45895 à 45897, 45967 à 45972 | cercle de rayon 6, puis croix ; cônes en sadique |
| Pluie brutale | Brutal Rain | 45917, 45920, 45955 | cercle, rayon 6 |
| Soif insatiable | Insatiable Thirst | 45892, 45893, 45938 | tout le ring |
| Fauchage | Gravegrazer | 45881, 45882, 45931, 45932 | bande |
| Chute | Plummet | 45883, 45963 | cercle, rayon 3 |
| Explosion de pointes | Barbed Burst | 45885, 45965 | tout le ring, 16 s d'incantation |
| Enfer carcéral | Hell in a Cell | 45973 | — |
| Bondage sanglant | Bloody Bondage | 45974, 45985 | cercle, rayon 4 ou 6 |
| Onde étalée | Ultrasonic Spread | 45980, 45982, 47235 | cône |
| Onde agrégée | Ultrasonic Amp | 45981, 45983 | cône |
| Chiroptère mortel | Undead Deathmatch | 45984 | — |
| Griffure sanguine | Sanguine Scratch | 45988 à 45991 | cône |
| Fracas dévastateur | Breakdown Drop | 45992, 45994 | cercle, rayon 7 |
| Rythme dévastateur | Breakwing Beat | 45993, 45995 | anneau, rayon 15 |

États `[O]` (Status) : Éther amplifié (*Satisfied*, 4727), Éther décuplé (*More than Satisfied*, 4728), Bombe ailée (*Curse of the Bombpyre*, 4729), Enfer carcéral : séquelles (*Hell Awaits*, 4730 : une seconde prise met à terre), Enfer carcéral : défi (*Heel of the Cell*, 4739 à 4746 : seul le joueur désigné peut blesser la geôle), Libération directionnelle (*Directional Disregard*, 3808), Blessure physique (*Flesh Wound*), Dégâts continus (*Sustained Damage*).

Butin (Lodestone) `[O]` : normal, 20 mémoquartz mathématiques et 10 mnémoniques, jetons « Holo-… des poids lourds » (casque, armure, gantelet, jambard, chausse, accessoire) ; sadique, 30 mémoquartz mnémoniques, un « Registre des poids lourds - tome 1 » et des coffres d'accessoires de niveau d'objet 790.

## match1-normal

CGW = Console Games Wiki, IV = Icy Veins, GE = Gamer Escape, G8 = Game8, BG = BEAR GAME.

- Ring de 4 × 4 cases ; on peut tomber (CGW, IV, BG) `[V]` ; la chute tue (CGW) `[R]`.
- Dégâts sur tout le groupe, fréquents, sous plusieurs noms (CGW, IV, GE, G8, BG) `[V]`.
- Demi-lunes : le côté de l'orbe est frappé en premier, l'autre aussitôt après (les cinq) `[V]`. Si le tank ne tient pas le boss plein nord, la coupe est de travers (GE) `[R]`.
- Piétinement fatal : cercle central, chauves-souris qui tournent, anneau qui les fait exploser (les cinq) `[V]`. Les deux du milieu d'abord, puis trois, puis cinq (CGW) `[R]` ; rester près du centre, à la perpendiculaire des deux premières, puis au centre, sûr ensuite (GE) ; rester au milieu et aller là où il n'y en a pas (IV) `[V]`.
- Attaque extrême : cercles sur les deux tanks (CGW, IV, GE, BG), juste après les chauves-souris `[V]`.
- Crissement sadique : colonnes extérieures détruites, torture fatale au nord (les cinq) `[V]`. Toucher ses cases tue (CGW, G8) `[V]`. La détruire avant qu'elle ait tout couvert (CGW, G8, BG) `[V]`.
- Entaille funèbre : deux colonnes sur quatre, puis les deux autres (CGW, IV, GE) `[V]`.
- Vol écorcheur avec la première Avancée ; Cri pénétrant avec la deuxième (CGW, GE, BG) `[V]`. Restent alors 2 × 2 cases, puis 2 × 1 (CGW) `[R]`. Un joueur pris dans les deux coups de Cri pénétrant meurt (CGW) `[R]` ; un partage à cinq et trois passe aussi (GE) `[R]`.
- Ensuite, Entaille funèbre avec Demi-lunes, le boss étant au bord sud (CGW, IV, GE) `[V]`. Boss de nouveau attaquable, puis ring réparé (CGW, IV, GE) `[V]`. Libération directionnelle : pendant ce moment, les attaques de dos ou de flanc réussissent de partout (CGW) `[R]` ; la fiche ne le dit pas.
- Fauchage du public, puis Final fatal : ring rond au bord dangereux (CGW, BG) `[V]` ; cercles au sol par vagues (CGW, IV, GE, G8, BG) `[V]`.
- Libération d'éther : quatre joueurs (CGW, IV, GE, G8), puis lignes en + ou en X (CGW, IV, G8 ; GE ne cite que le X, BG des lignes) `[V]` ; deux fois, les quatre autres ensuite (GE, IV) `[V]`. GE pense que la direction du regard oriente les lignes, sans en être sûr `[?]` : omis de la fiche.
- Pluie brutale : quatre coups à partager (CGW, GE) `[V]` ; sur un soigneur (IV, BG), sur un joueur au hasard (CGW) : sources divergentes `[?]`.
- Soif insatiable : dégâts sur tous, fin du bord dangereux (CGW) `[R]`.
- Deuxième Crissement sadique : lames qui passent d'est en ouest et du nord au sud, saignement (CGW, IV, GE) ; deux tours à la fois, un joueur suffit (les cinq) ; fléaux fatals à détruire (les cinq) `[V]`. Une tour ratée laisse aussi Dégâts continus (GE) `[R]`. Voix mortelle pendant ce passage (CGW, GE) `[V]`.
- Deuxième Fauchage du public : Demi-lunes agrandies (les cinq), Attaque extrême aussi (CGW, IV, GE, BG) `[V]` ; Pluie brutale à cinq coups (CGW, GE) `[V]` ; Final fatal avec Piétinement fatal (CGW, GE, G8) `[V]` ; puis répétition (CGW, IV, GE) `[V]`.

## match1-sadique

CGW, IV, G8 comme ci-dessus ; HG = Hardcore Gamer.

- Éther amplifié : le boss gagne un cumul quand un joueur est touché par une zone évitable (CGW, IV, G8) et quatre par Fauchage du public (CGW, IV, HG) ; à huit, Attaque extrême et Demi-lunes s'agrandissent (CGW, IV, G8) `[V]`.
- Préparation : deux équipes de quatre et des places fixes (IV, HG, G8) `[V]`.
- Attaque extrême : les deux premiers en inimitié, cercle non affiché (CGW), donc deux postures de tank (IV, G8) `[V]`.
- Bombe ailée : l'anneau fait exploser aussi les joueurs (les quatre) ; corps à corps tôt et près du centre, distance ensuite vers les coins (IV, G8, HG) `[V]`. L'ordre exact varie selon les groupes.
- Pluie brutale : trois coups au début, puis davantage (IV, G8) ; sur un soigneur (IV, G8) `[V]`.
- Torture fatale : lames qui brillent par deux, dans l'ordre (les quatre) ; Entaille funèbre et Demi-lunes ensemble, le boss d'un côté, puis de l'autre, puis au sud (IV, HG, G8) `[V]`. Quatre séries d'après CGW et IV, dont deux depuis le sud ; trois d'après G8 : la fiche ne donne pas de nombre `[?]`. IV dit que les colonnes ne sont pas dessinées au sol ; la note 7.41 et les données (même tracé qu'en normal) en font douter `[?]` : la fiche conseille seulement de ne pas compter dessus. Les Demi-lunes partent même si la machine est détruite (G8) `[R]`. Avancée tue (les quatre) `[V]`.
- Libération d'éther : cônes tournants, marques à tour de rôle, cercles posés entre deux cônes, puis tous au centre (IV, G8, HG) `[V]`. Une autre méthode, en tournant par groupes de rôles, existe et recule (IV) `[R]`.
- Ring rond au bord mortel (CGW : « death wall ») `[R]`. Un joueur mort donne aussi un cumul (IV) `[R]`. Deux explosions de Bombe ailée qui se chevauchent tuent (G8) ; CGW et IV citent la Vulnérabilité magique augmentée `[V]`.
- Ensuite Attaque extrême, Piétinement fatal, Demi-lunes, Pluie brutale (CGW, IV, HG) `[V]`.
- Deuxième Crissement sadique : trois vagues de deux tours de tank et d'un sceptre fatal dont la zone grandit (CGW, IV, HG ; G8 sans le nombre) ; un tank au nord, l'autre au sud (IV, G8) ; distance sur le sceptre, corps à corps sur les fléaux (HG, G8) `[V]`. IV fait aussi frapper le sceptre par le corps à corps tant que sa zone est petite `[R]`. La zone du sceptre fait exploser plus tôt un fléau qu'elle atteint (CGW) `[R]`. Un ennemi encore debout au Crissement final explose (HG, IV) `[V]`.
- Enfer carcéral : quatre tours, une équipe puis l'autre, chacun détruit sa geôle (les quatre) `[V]`. L'ordre d'entrée diffère : tank, soigneur, corps à corps, distance (IV) ; tank, corps à corps, distance, soigneur (HG, G8). La fiche dit « fixé d'avance ».
- Ondes : étalée, un cône par rôle, celui du tank plus large ; agrégée, cône partagé à quatre ; le tank au plus grand espace (IV, HG, G8) `[V]`. La place du soigneur et du DPS change d'un guide à l'autre. Effet d'un cône sur un joueur déjà sorti : mortel (HG), pas mortel (G8) `[?]`, omis.
- Chiroptère mortel : deux tours, une par équipe ; lien à ne pas trop étirer ; cinq cônes ; signe au-dessus de la chauve-souris au quatrième (IV, G8) et attaque après le cinquième ; cercle, aller au boss ; anneau, aller sous la chauve-souris ; deux fois, sens variable (IV, HG, G8) `[V]`. Tours au nord et au sud (IV), à l'est et à l'ouest (HG) : non précisé dans la fiche. CGW attribue l'anneau à Breakdown Drop et le cercle à Breakwing Beat ; les données disent l'inverse `[O]` : la fiche ne nomme pas ces deux attaques.
- Puis Pluie brutale, Piétinement fatal, Demi-lunes et Attaque extrême agrandies (CGW, HG ; IV sans Demi-lunes), et Griffure sanguine `[V]`.
- Griffure sanguine : cinq séries, première seule affichée (CGW), entrer dans la zone qui vient de frapper (IV, HG, G8) `[V]`.
- Fin : troisième Fauchage du public, puis Final fatal mortel vers 10 min 05 s (IV) ou 10 min 07 s (CGW) `[V]`. HG nomme Fauchage du public comme limite.
