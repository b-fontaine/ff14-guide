# Sources — fiche d'instance : Poids lourds CCA - match 3

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Troisième des quatre combats du dernier palier de l'Arcadion, le raid à 8 joueurs de Dawntrail (niveau 100). Un seul adversaire, sur un ring carré qui se coupe en deux puis se répare.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — AAC Heavyweight M3 | https://ffxiv.consolegameswiki.com/wiki/AAC_Heavyweight_M3 (`action=raw`) | 2027-01-01 | combat de 7.4 | Déroulé complet du normal |
| CGW — AAC Heavyweight M3 (Savage) | https://ffxiv.consolegameswiki.com/wiki/AAC_Heavyweight_M3_(Savage) (`action=raw`) | 2027-01-01 | Écho de 17 %, donc à jour de 7.58 | Accès et butin seulement : la partie stratégie est vide |
| Icy Veins — AAC Heavyweight M3 Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-heavyweight-m3-normal-raid-guide | 2027-01-01 | mis à jour le 2025-12-19 (7.4) | Attaques et stratégie du normal |
| Icy Veins — AAC Heavyweight M3 Savage Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-heavyweight-m3-savage-raid-guide | 2027-01-01 | en-tête : 2026-01-19 ; historique : revu le 2026-03-03 pour 7.45 | Stratégie complète du sadique |
| Gamer Escape — FFXIV Dawntrail Guide: AAC Heavyweight M3 (Michelle Folts) | https://gamerescape.com/2025/12/28/ffxiv-dawntrail-guide-aac-heavyweight-m3/ | 2027-01-01 | 2025-12-28 (7.4) | Déroulé du normal, vécu et filmé par l'autrice |
| Game8 — ヘビー級3層(ノーマル)の攻略 | https://game8.jp/ff14/750327 | 2027-01-01 | 7.4 | Normal, en japonais |
| Game8 — ヘビー級零式3層の攻略 | https://game8.jp/ff14/755154 | 2027-01-01 | corrigé le 2026-01-22 (7.4) | Sadique, en japonais, d'après une vidéo de « Nukemaru » |
| BEAR GAME — ヘビー級 ノーマル３層 簡易解説 | https://www.blogbear.xyz/article/post-51637.html | 2027-01-01 | 2025-12-18 (7.4) | Normal, court ; l'auteur prévient qu'il n'a fait le combat que deux fois |
| Hardcore Gamer — The Arcadion M11S (Savage) Guide (Adam Beck) | https://hardcoregamer.com/ffxiv-dawntrail-aac-heavyweight-m3-savage-guide/ | 2027-01-01 | 2026-01-14 (7.4) | Sadique |
| WowCarry — M11S Guide (John Langan) | https://wowcarry.com/blog/final-fantasy-xiv/guides/m11s-guide-to-aac-heavyweight-m3-savage-tyrant | 2027-01-01 | mis à jour le 2026-05-27 ; se dit de 7.1, à tort | Sadique ; site de vente de services, texte peu sûr : sert d'appui, jamais seul |
| BossmodReborn — modules M11NTheTyrant et M11STheTyrant | https://github.com/FFXIV-CombatReborn/BossmodReborn (`BossMod/Modules/Dawntrail/`) | 2027-01-01 | 7.4 et suivants | Code d'un outil tiers : tailles, positions et ordre des attaques relevés en jeu |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/670eb3e2b6a/ , `…/83e7eae649b/` | 2027-01-01 | 7.58 | Boss, conditions, butin en français |
| Lodestone — notes 7.4, 7.41, 7.45, 7.5, 7.51, 7.55, 7.58 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/06944d892fd98cc00b2a28ff77edbafa4f7eef54`, `…/fa89e48b03a6bf6deac50a23fdfc39f7df64fb2a`, `…/2e8a10c44121af50ce86e1b605e10608e15f24d6`, `…/07320affa7e0fcd9685afcbe54fbf55405b6d822`, `…/c46881a31a2c90d0965493c921b434eca09113f8`, `…/99b6bfb8ecac428c7d3bb37dcb84b52f1064320b`, `…/27a249e737d7b041332c7018949035b03d62c081` | 2027-01-01 | 7.4 à 7.58 | Accès, butin, retouches |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, Map, Quest, Action, BNpcName, ENpcResident (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/x6rb/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

## match3-notes

Notes officielles `[O]` :

- 7.4 : ajout du palier ; un jeton par match et par semaine à la sortie, à échanger auprès de Hhihwi, Solution Neuf (X:8.7 Y:13.4).
- 7.4, sadique (ouvert le 2026-01-06) : niveau d'objet 770 ou plus pour ce match, 90 minutes ; accès par l'outil de raid (*Raid Finder*) seulement.
- 7.41 : correction de Météore du champion en sadique, qui s'affichait parfois mal et ne blessait pas les joueurs liés au-delà d'une certaine distance.
- 7.5 : la limite hebdomadaire sur les récompenses du palier normal est supprimée, sauf pour la récompense de fin du match 4, libérée en 7.58.
- 7.58 : l'Écho du sadique passe à 17 % (PV, dégâts, soins), dès le début du combat, sans augmenter après une défaite. Les données le confirment (InstanceContentBuff 14).

Note officielle 7.56 (lue le 2027-01-01, https://na.finalfantasyxiv.com/lodestone/topics/detail/a8a526ad64db45c8ca8d1c7fdcce8a5eedaa18bc/) : pour le palier sadique des poids lourds, plus de limite hebdomadaire d'entrée ni de butin, coffres toujours complets, accès direct à n'importe quel match, Écho activé `[O]`.

Aucune note lue ne change les mécaniques elles-mêmes. La note 7.57 n'a pas été lue.

## match3-noms

Missions `[O]` (ContentFinderCondition) : 1072 « Poids lourds CCA - match 3 », niveau 100, IL 745, dans l'outil de mission et la mission aléatoire des raids normaux ; 1073 « Poids lourds CCA - match 3 (sadique) », niveau 100, IL 770, outil de raid. 8 joueurs, 90 minutes. `ItemLevelSync` à 0 : le plafond réel d'équipement n'est pas établi `[?]`, la fiche n'en parle pas.

Adversaire : l'objectif français est « Vaincre The Tyrant » (InstanceContentTextData 44130), le même dans les deux versions, et le Lodestone FR le nomme aussi `[O]`. Le jeu laisse ce nom de scène en anglais. La fiche le donne et ne dit rien du personnage.

Déblocage du normal :

- Série facultative : elle commence par « Le nouveau challenger de l'Arcadion » (*A New Challenger Appears*, 70496, voir `sources/game/audit-extensions.md`) ; les deux paliers précédents, poids mi-lourds et poids lourds-légers, comptent quatre combats chacun. Les finir, puis « L'écho des fans » (*Feral Fandom*, 70971), Yaana, Solution Neuf, qui ouvre le palier : Icy Veins demande d'avoir fini le palier précédent `[R]`.
- Suite de quêtes, chacune demandant la précédente (PreviousQuest) `[O]` : 70971 ; « Bâillon, domination, sans modération » (*The Breathtaker*, 70972, match 1) ; « Ni chaud ni froid » (*Daring Devils*, 70973) ; « Challenger contre Champion » (*Challenger and Champion*, 70974), qui ne porte aucune mission ; « Le despote destructeur » (*Iron Fist*, 70975). Ces quatre dernières se prennent auprès de Yaana, Locaux de la Société de l'Arcadion.
- « Le despote destructeur » porte la mission de ce match (INSTANCEDUNGEON0 = 30158) `[O]`, confirmé par CGW, Icy Veins et Gamer Escape `[V]`.

Déblocage du sadique : pas de quête propre connue, donc pas d'entrée au catalogue du site. Il faut parler à Gabbro, Solution Neuf (X:22.3 Y:17.1), après avoir fini le palier en normal (note 7.4, CGW, Icy Veins) `[V]`. SPOILER : la quête finale demandée est « Le serpent séculaire » (*Glory Incarnate*, 70976) `[R]` ; la note officielle masque son nom (« ??? »), la fiche aussi.

Aucun sadique d'un palier antérieur n'est demandé (CGW, page du palier) `[R]`. Faut-il battre les matchs 1 et 2 en sadique avant celui-ci ? Aucune source lue ne le dit `[?]` : la fiche n'en parle pas.

Carte `[O]` : x6rb/00, « Ring du champion », SizeFactor 400. Le ring est le carré clair central, de 46,1 % à 53,9 % de l'image, soit 40 unités de côté. Une fois coupé, il devient deux plateformes de 20 × 40, séparées par un vide de 12, et s'étend de 6 unités vers l'est et vers l'ouest (BossmodReborn) `[R]` ; Hardcore Gamer dit aussi qu'il s'agrandit `[V]`.

Attaques `[O]` (Action ; taille en unités du jeu ; numéros du normal, puis du sadique) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Souverain de l'Arcadion | Crown of Arcadia | 46006, 46086 | tout le ring |
| Génération d'arme : assaut | Draw Steel | 46007 à 46009 | — |
| Assaut du tyran | Smashdown | 46011, 46013, 46015 | hache : cercle de 8 ; faux : anneau ; épée : croix, branches de 10 de large |
| Pluie de comètes | Void Stardust | 46024, 46098 | — |
| Comète, Petite comète | Comet, Cometite | 46025 à 46027, 46099, 46100 | cercle de 4 ; de 6 en sadique |
| Armes trophées | Trophy Weapons | 46028, 46102 | — |
| Arsenal d'assaut | Assault Evolved | 46029 à 46032, 46103 à 46106 | mêmes formes qu'Assaut du tyran |
| Danse de la domination | Dance of Domination | 46033 à 46036, 46110 à 46113 | tout le ring, puis bandes de 10 |
| Écrasement du tyran | Raw Steel | 46016 à 46023, 46090 à 46097 | cercles de 6, ou cônes |
| Maelström | Charybdistopia | 46039, 46117 | tout le ring |
| Ouragan violent | Powerful Gust | 46041, 46119 | cônes |
| Seul et unique | One and Only | 46044, 46122 | tout le ring |
| Pluie de météorites | Meteorain | 46045, 46132 | tours de 4 |
| Pluie fatale | Foregone Fatality | 46048, 46134 | un joueur |
| Météore imposant | Massive Meteor | 46051, 46152 | cercle de 6 |
| Double, triple annihilation tyrannique | Double, Triple Tyrannhilation | 46053, 46140 | tout le ring, arrêté par les rochers |
| Dernière ligne | Flatliner | 46056, 46143 | — |
| Météore du champion | Majestic Meteor | 46058, 46145 | cercle de 6 |
| Pluie de météores du champion | Majestic Meteorain | 46059, 46146 | bande de 10 |
| Météore gigantesque | Mammoth Meteor | 46060, 46163 | dégâts selon la distance |
| Queue enflammée | Fire and Fury | 46072, 46073, 46128, 46129 | deux cônes de 90° |
| Explosion (tours) | Explosion | 46061, 46148 | cercle de 4 |
| Écrasement de l'Arcadion | Arcadion Avalanche | 46063 à 46070, 46154 à 46161 | bande de 40 × 40 |
| Talon déchirant | Heartbreak Kick | 46080, 46174 | cercle de 4 |
| Courants de feu | Great Wall of Fire | 46075, 46124 | bande de 6 |
| Pluie orbitale | Orbital Omen | 46131 | bande de 10 |
| Rayon incandescent | Fearsome Fireball | 46138 | bande de 6 |
| Souffle enflammé | Fire Breath | 46151 | bande de 6 |
| Ruée de météores | Ecliptic Stampede | 46162 | — |
| Flammes tournoyante croisées (sic) | Four-way Fireball | 46171 | bande de 6 |
| Double spirale enflammée | Two-way Fireball | 47037, 47038 | bande de 6 |
| Ruine-cœur | Heartbreaker | 46178 | tout le ring |

Trou central de la faux : 5 unités (BossmodReborn) `[R]` ; CGW dit que le cercle affiché sous le boss est sûr `[V]`.

Butin (Lodestone) `[O]` : normal, 20 mémoquartz mathématiques et 10 mnémoniques, jetons « Holo-… des poids lourds » (casque, armure, gantelet, jambard, accessoire), parfois un rouleau de musique ; sadique, 30 mémoquartz mnémoniques, un « Registre des poids lourds - tome 3 », coffres d'équipement de torse et de jambes de niveau d'objet 790.

## match3-normal

CGW = Console Games Wiki, IV = Icy Veins, GE = Gamer Escape, G8 = Game8, BG = BEAR GAME, BMR = BossmodReborn.

- On peut tomber du ring (CGW, BG) ; la chute tue (CGW) `[V]`.
- Trois armes : hache, cercle ; faux, anneau ; épée, croix orientée selon le regard du boss (les cinq) `[V]`. Zone affichée tard (CGW) `[R]`.
- Pluie de comètes : trois comètes par joueur, chacune suivie d'un second impact au même endroit (CGW, G8, BMR ; GE décrit la même alternance) `[V]`. G8 : rester compact, ne pas courir. L'épée suit (CGW, BG) `[V]`.
- Armes trophées : liens du boss à la première arme, puis d'arme en arme (CGW, IV, GE, G8, BG) `[V]`. La croix suit la direction du saut (GE) `[R]`. Repérer la faux d'abord (G8).
- Danse de la domination : huit coups (CGW), sept annoncés en sadique ; la fiche dit « plusieurs fois ». Endroit sûr : au milieu des deux grands triangles (CGW), sur l'axe nord-sud ou est-ouest sans entaille (GE, G8) `[V]`. GE cite aussi un bord sans entaille `[R]`, omis.
- Écrasement du tyran : coup partagé par les deux tanks, cercle sur chaque autre joueur (les cinq, G8 excepté) `[V]`. Cible : l'autre tank (CGW) ou le tank principal (IV) `[?]` ; la fiche dit « un tank ».
- Maelström : 1 PV (CGW, IV, GE, BG) `[V]` ; rien ne frappe aussitôt (IV) `[R]`.
- Six armes dans l'ordre d'apparition, sans lien (CGW, GE, G8, BG) ; deux laissent un tourbillon (CGW, GE, G8, BG ; IV : ceux de la seconde moitié) ; deux séries de cônes, la seconde dans les intervalles de la première (CGW, GE, G8) `[V]`. Les quatrième et cinquième armes portent le vent (GE) `[R]`.
- Seul et unique : dégâts sur tous (les cinq), élevés (CGW, IV, G8) `[V]`. Le boss n'emploie plus les armes ensuite (IV) `[R]`.
- Pluie de météorites : quatre tours d'au moins un joueur, deux fois ; chacune laisse un rocher (CGW, IV, GE, BG) `[V]`. Deux près du boss et deux plus loin, en diagonale (CGW) `[R]`.
- Pluie fatale : deux portails, au nord et au sud (CGW ; IV : bords opposés), liens à prendre par les tanks (les cinq) `[V]`. Coup de zone ou non : non (CGW), cercle (G8, BMR) `[?]` ; la fiche conseille l'écart par prudence. Coup partagé au même moment : sur un soigneur (IV, G8, BG), sur un joueur qui n'est pas tank (CGW) ; au centre (IV, G8) `[V]`. Le coup partagé fait exploser un rocher touché (G8) `[R]`.
- Double annihilation : derrière le second de deux rochers alignés (les cinq) `[V]`.
- Dernière ligne : bande centrale détruite, projection depuis le boss, au moins deux joueurs par côté (CGW, IV, G8, BG), partir du pied du boss (IV, GE, G8, BG) `[V]`. Vers l'est ou l'ouest seulement (CGW, et la géométrie relevée par BMR) `[V]` ; GE croit toutes les directions sûres de près : non suivi. Recul impossible à annuler (CGW) `[R]`. On peut rester sur la bande (CGW) `[R]`, confirmé en sadique par IV et G8 `[V]`. Projection de 15 unités (BMR). Soigneurs séparés si possible (G8).
- Météore du champion : trois vagues de cercles (CGW, GE), bandes depuis des portails du bord (les cinq) `[V]`.
- Queue enflammée et deux météores géants (CGW, IV, GE, BG), dans deux coins opposés (CGW, IV) `[V]`. Tout près d'un météore, mort certaine (G8) `[R]`. G8 conseille de fuir même à travers les bandes, GE d'attendre qu'elles soient passées : la fiche suit GE `[?]`. Devant et derrière le boss (BG ; IV et HG en sadique) `[V]`. Orientation vers l'est et l'ouest quand le ring est coupé : déduite d'IV (chaque plateforme est coupée en deux parties) et de GE (les cônes balaient les deux plateformes) `[?]` ; le schéma la montre, le texte ne la dit pas.
- Tours d'envol : quatre, deux par plateforme (CGW, IV, GE, BG), un joueur au moins par tour, projection à l'opposé du centre `[V]` ; 25 unités (BMR). Recul impossible à annuler (CGW) `[R]`.
- Avant les deux dernières tours, cercles, bandes et météores reviennent (CGW, GE, G8) `[V]` ; les cônes aussi d'après CGW, pas d'après IV `[?]`, la fiche ne les annonce pas.
- Écrasement de l'Arcadion : deux tours ; la plateforme regardée est détruite, ses joueurs passent sur l'autre (les cinq) ; elle est abattue sur l'autre (CGW, GE, BG) `[V]`. Une tour accepte plusieurs joueurs (CGW : au moins un ; BMR : un à huit) `[V]`. À la réparation, les 6 unités extérieures de chaque côté disparaissent et sont dangereuses (BMR) `[R]` ; IV dit en sadique de revenir vers le boss. Seul un bord est sûr (GE) `[R]`, confirmé en sadique par IV et G8 `[V]`. Souverain de l'Arcadion répare le ring (CGW, IV, GE) `[V]`.
- Talon déchirant : tour centrale à cinq coups (CGW, GE), deux fois de suite (CGW, G8) ; coups espacés (GE) `[V]`. Tour vide : gros dégâts (CGW) `[R]`.
- Ensuite Météore du champion et Queue enflammée sur le ring entier (IV, GE, G8, BG) `[V]`, et Pluie de comètes avec les bandes et les météores (GE seul) `[R]`. Rester près du boss pour fuir les météores (BG) `[R]`.
- Courants de feu : ligne partagée par les tanks, qui laisse un tracé explosif (CGW, GE) `[V]`.
- Le tout, Talon déchirant compris (GE, G8), se répète jusqu'à la fin (CGW, IV, GE) `[V]`.

## match3-sadique

IV, G8 et BMR comme ci-dessus ; HG = Hardcore Gamer, WC = WowCarry (appui seulement).

- Deux équipes de quatre, places fixes comptées selon le regard du boss, repères au sol utiles au milieu du combat (IV, G8, WC) `[V]`. Une zone évitable baisse les dégâts infligés de 35 % pendant 30 s (CGW, IV) `[V]`.
- Écrasement du tyran : hache, tanks ensemble et autres écartés ; faux, tanks séparés et groupe derrière le boss (IV, HG, WC) `[V]`. Cible : les deux premiers en inimitié (IV, G8) `[V]`. La seconde fois, l'autre arme (IV, HG) `[V]`.
- Armes : hache et coup partagé à huit, faux et huit cônes, épée et deux coups en ligne à quatre (IV, HG, G8) `[V]`. L'épée vise les deux soigneurs (IV) `[R]`.
- Ordre des trois armes : la première est celle que le boss regarde, puis sens horaire (IV, HG, G8) `[V]`.
- Pluie de comètes : trois cercles, puis groupés ou écartés ; l'inverse la seconde fois, sans incantation (IV, HG, G8) `[V]`. Point de départ : sud de la carte ou dos du boss selon les groupes.
- Danse de la domination : quatre abris, deux près du boss et deux au bord, à deux joueurs (IV, G8, HG) `[V]`. Repère : le bord sans trait (HG, G8) `[V]` ; IV parle au contraire du seul trait du bord `[?]`, non suivi.
- Six armes : ordre d'apparition, toujours dans le même sens (IV, WC ; G8 pour le début), la sixième au nord (IV, G8) `[V]` ; tourbillons à partir de la troisième (IV, G8 ; HG : après la troisième), Ouragan violent sur les deux joueurs les plus proches de chacun des quatre tourbillons (IV, HG, G8) `[V]`.
- Courants de feu : deux coups, les tanks échangent la première place ou l'un est invulnérable ; chaque coup est partagé par les deux (IV, G8) ; éviter l'invulnérabilité du paladin, qui ne revient pas pour la fin (IV, G8 ; HG pour l'échange) `[V]`.
- Pluie orbitale : quatre paires de bandes, nord et est, dans l'ordre ; deuxième croisement dans les quatre cases centrales ; aller-retour en diagonale vers le premier (IV, HG, G8, WC) `[V]`. Boss au nord (IV, G8). Les cônes partent environ 0,6 s après la première paire (BMR) `[R]` : le signal du départ est la fin de Queue enflammée (IV, HG, G8) `[V]`. Pendant le combat, deux fois (IV, HG) `[V]`.
- Pluie de météorites : trois poses de deux rochers par les deux joueurs les plus proches, quatre rayons à partager, trois séries de liens (IV, HG, G8) `[V]`. Le rayon vise un joueur non marqué, et les marqués restent hors du partage (IV, BMR) `[V]`. Ordre des rôles : corps à corps, soigneurs, distance (IV) ; soigneurs, distance, corps à corps (G8) ; la fiche dit « fixé d'avance ». Premier rayon pris de face par les tanks (IV, G8, WC) ; les suivants derrière un rocher (IV, HG, G8) `[V]`.
- Triple annihilation : trois rochers alignés, au sud-ouest dans les trois guides (IV, HG, G8) `[V]`.
- Dernière ligne : une équipe de chaque côté (IV, G8) `[V]`.
- Tours à deux joueurs, quatre liens à étirer ; lien venu de sa plateforme, traverser ; venu d'en face ou pas de lien, rester (G8, HG ; IV pour les liens à étirer) `[V]`. Quatre joueurs par plateforme (IV).
- Souffle enflammé : les quatre plus proches ; trois cercles ; un joueur lié et un marqué à chaque bout de plateforme ; une bande du nord au sud sur la moitié de chaque plateforme (IV, HG, G8) `[V]`. Le tout deux fois.
- Météore imposant : coups multiples partagés à quatre sur chaque plateforme (IV, G8, HG) ; cinq coups (BMR) `[R]`, non donné.
- Écrasement de l'Arcadion : deux joueurs par tour, quitter la plateforme regardée, puis aller du côté où la plateforme soulevée penche vers le bas (HG) ou à l'opposé du côté levé (IV) `[V]`. Autres repères dans G8.
- Ruée de météores : deux joueurs marqués parmi les plus éloignés, deux météores géants dans des coins opposés, flaques hors des coins, six cercles pour les six autres (IV, HG, G8, WC) `[V]`.
- Quatre tours : deux de tank, deux à deux joueurs (les quatre). Ordre de recherche variable. Liens sur quatre de ceux qui les ont prises, un par tour (IV, G8) ; HG dit « au hasard » `[V]`. Les étirer au bord opposé, puis au coin dans le sens horaire (IV, HG, G8) `[V]`.
- Flammes : quatre lignes à deux joueurs ou deux lignes à quatre, est et ouest (IV, G8) ; HG propose nord et sud pour deux lignes. Devant, les joueurs sans lien (IV, G8) `[V]`.
- Talon déchirant : cinq, six et sept coups (IV, WC ; HG et G8 : davantage à chaque fois) ; invulnérabilités des tanks (IV, G8, HG, WC) `[V]`.
- Ruine-cœur, limite de temps (G8, IV, WC) `[V]` ; vers 11 min (IV) `[R]`.
