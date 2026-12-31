# Sources — fiche d'instance : Le Praetorium

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon a été refait au patch 6.1 (12 avril 2022) : de 8 joueurs à 4, parcours raccourci, trois combats modifiés, deux combats retirés. Seules deux sources tierces lues décrivent cette version (Console Games Wiki, Thonky) ; la page « /Old » du Console Games Wiki décrit l'ancienne et n'a servi qu'à vérifier ce qui a disparu. Aucune n'a été revérifiée au patch 7.58.
Ce fichier ne raconte ni l'intrigue ni les scènes du donjon, et la fiche non plus.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2026-12-31 | 6.1 | Officiel : passage à 4 joueurs, Renforts, trois combats modifiés, deux combats retirés, nouveau défi « Porta Decumana », scènes |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/f6de0165484/ | 2026-12-31 | page actuelle | Composition, niveau, niveau d'objet, synchronisation, description |
| CGW — The Praetorium | https://ffxiv.consolegameswiki.com/wiki/The_Praetorium (lu en texte brut, `action=raw`) | 2026-12-31 | page actuelle, décrit la version d'après 6.1 | Infobox, Renforts, boss et attaques, ennemis ; les objectifs listés sont ceux d'avant 6.1 |
| CGW — pages liées | `…/The_Ultimate_Weapon`, `…/Mark_II_Magitek_Colossus`, `…/Nero_tol_Scaeva_(boss)`, `…/Gaius_van_Baelsar_(boss)`, `…/Cermet_Blast_Door`, `…/Phantom_Gaius`, `…/Patch_6.1`, `…/The_Praetorium/Old` (`action=raw`) | 2026-12-31 | 2.0 (infobox) ou 6.1 | Quête (donneur, lieu, « unlocks ») ; pas de coordonnées de boss ; coordonnées de la cloison et des spectres de Gaius ; ancienne version |
| Thonky — The Praetorium, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-praetorium | 2026-12-31 | « Page last updated October 1, 2023 » (après 6.1) | Déroulé par zone (terminaux, transporteur, armure magitek, cloison), attaques des trois boss, scènes |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, TerritoryType, Map, MapMarker, PlaceName, Quest, Action, Status, BNpcName, EObjName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, objectifs, formes et durées des attaques, cartes, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/w1d5/01 à `…/w1d5/07` | 2026-12-31 | même version | Les sept cartes du donjon, 2048 × 2048 |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json, actions.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Mission 16 ; quêtes 70058 et 66060 ; noms français de Portée de bras et de Stoïcisme |

Illisibles ou non lus : Gamer Escape (403 par WebFetch, page de contrôle anti-robot par `curl` ; non contournée). Aucun guide Icy Veins ou TheGamer de ce donjon n'a été trouvé par recherche web. Les autres résultats de recherche (Ten Ton Hammer, guides de guilde) décrivent la version à 8 joueurs : non lus.

## praetorium-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Praetorium | le Praetorium | ContentFinderCondition 16 |
| Porta Decumana | Porta Decumana | ContentFinderCondition 830 |
| The Ultimate Weapon | L'ultime passe d'armes | Quest 70058 (et 66060, voir plus bas) |
| Rock the Castrum | Assaut sur Castrum Meridianum | Quest 69409 |
| Mark II magitek colossus | colosse magitek II | BNpcName 2134 |
| Nero tol Scaeva | Nero tol Scaeva | BNpcName 2135 |
| Gaius van Baelsar | Gaius van Baelsar | BNpcName 2136 |
| magitek death claw | griffe de mort magitek | BNpcName 2121 (et 10911) |
| phantom Gaius | spectre de Gaius | BNpcName 11285 |
| cermet bulkhead | cloison de cermet | BNpcName 2131 |
| cermet blast door | cloison de cermet renforcée | BNpcName 2132 |
| Terminus Est | Terminus Est | BNpcName 4489 (et d'autres lignes) ; Action 28486 à 28488 |
| magitek armor | armure magitek | EObjName 2000872 ; BNpcName 1487 |
| magitek terminal | terminal magitek | EObjName 2000116 |
| magitek transporter | transporteur magitek | EObjName 2000125 |
| Prototype Laser Alpha | Laser prototype α | Action 28468 (lancement, 5 s) |
| Prototype Laser Beta | Laser prototype β | Action 28471 (lancement, 5 s) |
| Iron Kiss | Impact de canon | Action 28469 (cercle de rayon 6, 7 s), 28470 (cercle de rayon 6, 9 s), 28472 (cercle de rayon 5, 5 s) |
| Grand Sword | Grande épée | Action 28473 (cône de rayon 25, 5 s) |
| Ceruleum Vent | Exutoire à céruleum | Action 28474 (cercle de rayon 40, 5 s) |
| Augmented Suffering | Intense souffrance | Action 28476 (cercle de rayon 40, 5 s) |
| Augmented Shatter | Intense brisure | Action 28477 (cercle de rayon 6, 5 s) |
| Augmented Uprising | Intense soulèvement | Action 28478 (cône de rayon 45, 7 s) |
| Activate | Activation | Action 28479 (3 s) |
| the Hand | La Main | Action 28480 (une cible, immédiat) |
| Wheel of Suffering | Roue de la souffrance | Action 28481 (cercle de rayon 7, 3,5 s) |
| Iron Uprising | Soulèvement de fer | Action 28482 (cône de rayon 7, 3 s) |
| Spine Shatter | Brisure d'échine | Action 28483 (une cible, 5 s) |
| Phantasmata | Phantasmata | Action 28484 (3 s) |
| Hand of the Empire | Main de l'Empire | Action 28491 (lancement, 3 s) et 28492 (cercle de rayon 5, 5 s) |
| Festina Lente | Festina Lente | Action 28493 (cercle de rayon 6, 5 s) |
| Innocence | Innocence | Action 28494 (une cible, 5 s) |
| Horrida Bella | Horrida bella | Action 28495 (cercle de rayon 40, 5 s) |
| Heirsbane | Fléau de l'héritier | Action 28498 (une cible, 5 s) |
| Veni Vidi Vici | Veni, vidi, vici | Action 28499 et 28500 (cercle de rayon 40, immédiat) |
| Ductus | Ductus | Action 29051 (lancement, 3 s) et 29052 (cercle de rayon 8, 5 s) |
| Electrocution | Électrocution | Status 271 (et d'autres lignes de même nom ; « Des dégâts périodiques de foudre sont subis. ») |
| Arm's Length | Portée de bras | Action 7548 (cache du jeu) |
| Surecast | Stoïcisme | Action 7559 (cache du jeu) |
| Sky Level | Niveau céleste | PlaceName 441 |
| Castrum Control | Niveau administratif | PlaceName 442 |
| Castrum Defense | Niveau des défenses | PlaceName 443 |
| Main Level | Niveau principal | PlaceName 444 |
| Ground Level | Niveau terrestre | PlaceName 445 |
| Research Level | Niveau des recherches | PlaceName 446 |
| Command Chamber | Salle de commandement | PlaceName 451 |
| The Echelon | L'Échelon | PlaceName 453 |
| Laboratorium Primum | Laboratoire premier | PlaceName 454 |
| Magitek Research | Atelier magitek | PlaceName 455 |
| Magitek Lift | Ascenseur magitek | PlaceName 456 |
| Northern Thanalan | Thanalan septentrional | PlaceName 46 |
| Arrive at the command chamber | Atteindre la salle de commandement | InstanceContentTextData 32910 |
| Clear the command chamber | Franchir la salle de commandement | InstanceContentTextData 32911 |
| Arrive at the Laboratorium Primum | Atteindre le laboratoire premier | InstanceContentTextData 32912 |
| Clear the Laboratorium Primum | Franchir le laboratoire premier | InstanceContentTextData 32913 |
| Arrive on the Echelon | Atteindre L'Échelon | InstanceContentTextData 32914 |
| Defeat Gaius van Baelsar | Vaincre Gaius van Baelsar | InstanceContentTextData 32915 |

Le bloc d'actions 28468 à 28500 `[O]` : ces lignes se suivent dans la feuille Action et portent les noms des attaques que les deux guides attribuent aux trois boss d'après 6.1 ; les lignes voisines portent les attaques d'autres instances refaites au même patch. Rien dans les données lues ne rattache une action à un boss : c'est la suite continue et la concordance des noms qui font penser que ce bloc est celui de la refonte (interprétation). Les formes et durées ci-dessus en viennent (`CastType` : 1 = une cible, 2 = cercle, 12 = ligne, 13 = cône ; `EffectRange` ; `Cast100ms`). Terminus Est y figure en ligne (28487 et 28488 : longue de 40, large de 4, 3 s). Les noms *Magitek Ray*, *Overheat* et *Exhaust*, que seule la page de l'ancienne version cite pour le premier boss, n'y figurent pas.

Une seule mission porte ce nom : la recherche de « Praetorium » dans ContentFinderCondition ne rend que la ligne 16 `[O]`. Il n'existe pas d'autre difficulté. La mission pointe sur le territoire 1044 (`w1d5_re`), le territoire refait `[O]`.

Quête `[O]` (XIVAPI et cache du jeu) : deux lignes de Quest portent le nom « L'ultime passe d'armes » (*The Ultimate Weapon*), niveau 50, lieu Thanalan septentrional, précédées de 69409 « Assaut sur Castrum Meridianum ».

- 70058 : genre « Chroniques de la 7e ère ombrale » (quête d'épopée), donnée par Raubahn. C'est celle que le Console Games Wiki référence (`id-gt = 70058`) : la fiche prend celle-ci.
- 66060 : sans genre ni donneur dans les données. Les notes de 6.1 disent qu'une quête en cours à la sortie du patch devait être abandonnée et recommencée : cette ligne est sans doute l'ancienne version de la quête (interprétation) `[?]`. Non reprise.
- Aucune des deux ne porte `ouvre_mission` dans le cache du jeu : que la quête ouvre le donjon vient des guides `[V]` (voir plus bas), pas des données.

Cartes `[O]` (XIVAPI Map 56, 99 à 104) : sept cartes, toutes du territoire 1044.

| Carte | Nom | SizeFactor | Repères (MapMarker), en % de l'image |
|---|---|---|---|
| `w1d5/01` | Niveau céleste | 200 | Plate-forme des aéronefs (57.0, 50.0) |
| `w1d5/02` | Niveau administratif | 200 | Section antiaérienne (68.7, 46.2) |
| `w1d5/03` | Niveau des défenses | 200 | Aire des armures magitek (65.2, 43.0) |
| `w1d5/04` | Niveau principal | 200 | Salle de commandement (69.0, 50.1) ; Couloir extérieur (60.2, 54.1) |
| `w1d5/05` | Niveau terrestre | 200 | Hall central, Salle d'identification de l'armement magitek, Quartier des soldats |
| `w1d5/06` | Niveau des recherches | 100 | Ascenseur magitek (56.4, 50.0) ; Atelier magitek (50.5, 48.8) ; Laboratoire premier (42.0, 50.0) ; L'Échelon (37.2, 50.0) ; Porta Decumana (8.8, 50.0) |
| `w1d5/07` | L'Échelon | 100 | aucun repère |

Le jeu ne rattache à la mission que la première carte. Une coordonnée du jeu *c* tombe à (c − 1) × SizeFactor / 100 / 41 × 100 % de l'image, la formule de `tools/cartes.py`.

## praetorium-normal

Le Praetorium, mission 16 : niveau 50, niveau d'objet 42, synchronisé au niveau d'objet 60, 4 joueurs (1 tank, 1 soigneur, 2 DPS) `[O]` (XIVAPI ; Lodestone : « 1 à 4 joueurs (1 tank, 1 soigneur, 2 DPS) », « Niveau 50 », « Niveau d'objet moyen 42 ou plus », « Niveau d'objet synchronisé : 60 »). Limite de 120 minutes `[O]` (XIVAPI, InstanceContent 86).

- Donjon de l'épopée, à la fin de A Realm Reborn `[V]` (genre de la quête ; CGW : « type = main scenario » ; Thonky : « level 50 Main Scenario Quest »).
- Déblocage : quête « L'ultime passe d'armes » (*The Ultimate Weapon*) `[V]` (CGW, infobox du donjon « req-quest » et page de la quête « unlocks = dg The Praetorium, tr The Porta Decumana » ; Thonky : « unlocked by the level 50 Main Scenario Quest The Ultimate Weapon »). Donnée par Raubahn, Thanalan septentrional, 15.5, 16.9 `[R]` (CGW) ; la page du site prend le PNJ et les coordonnées dans les données du jeu.
- Entrée : Thanalan septentrional (*Northern Thanalan*), 15, 16 `[R]` (CGW, infobox).
- Renforts (*Duty Support*) possibles depuis le patch 6.1 `[O]` (notes officielles, liste « Missions compatibles avec le système de renforts » : « Castrum Meridianum, Le Praetorium, Porta Decumana »). CGW donne les quatre PNJ (maraudeur, élémentaliste, occultiste, maître d'hast) `[R]`.
- Mission aléatoire « épopée » `[O]` (notes de 6.1 : la liste devient « Castrum Meridianum, Le Praetorium, Porta Decumana ») ; CGW : « roulette = main scenario ».
- Trois boss, dans l'ordre : le colosse magitek II, Nero tol Scaeva, Gaius van Baelsar `[V]` (notes de 6.1, CGW, Thonky).

Ce que le patch 6.1 a changé `[O]` (notes officielles, section « Le Praetorium ») :

- « Le nombre de participants requis a été modifié : 1 à 8 joueurs → 1 à 4 joueurs ».
- Le déroulement des combats contre le colosse magitek II, Nero tol Scaeva et Gaius van Baelsar « a été modifié ».
- Deux combats ont été « supprimé[s] au sein de la mission » : l'un est devenu « un nouveau défi appelé "Porta Decumana" », l'autre une instance de combat solo associée à la quête. D'après les étapes de la quête (CGW), le défi vient après le donjon, et le combat solo après le défi `[R]`. La fiche ne décrit ni l'un ni l'autre et renvoie à Porta Decumana d'une phrase.
- « La progression à l'intérieur du donjon a été grandement ajustée. » CGW précise : plusieurs sections retirées, surtout des groupes d'ennemis `[R]`.
- « Une partie des scènes cinématiques peut désormais être passée. »
- En conséquence, tout guide qui parle de 8 joueurs, de deux tanks, ou de boss après Gaius décrit l'ancienne version : non repris.

Scènes :

- Le donjon contient des scènes qui l'allongent `[V]` (Thonky : « one of a small number of duties […] that contains unskippable cutscenes », « this dungeon may take longer to complete than other dungeons » ; CGW : scènes impossibles à passer depuis le patch 4.2, « to let new players watch the story »).
- Lesquelles se passent : désaccord. Les notes de 6.1 disent qu'une partie peut être passée `[O]` ; CGW dit que seule celle d'après le dernier boss se passe `[R]` ; Thonky en signale cinq « unskippable » au fil du donjon `[R]`. La fiche dit seulement que la plupart ne se passent pas, d'après les guides, et l'étiquette `R`. « Longues scènes » et le conseil de garder le donjon pour un soir où l'on a du temps sont des formules de la fiche : les guides disent seulement que le donjon dure plus longtemps que les autres.
- Thonky : pendant ces scènes, le dialogue avance tout seul `[R]`.

Parcours (Thonky seul pour le déroulé `[R]` ; noms des zones et objectifs du jeu `[O]`) :

- Objectifs du jeu, dans l'ordre `[O]` : atteindre puis franchir la salle de commandement ; atteindre puis franchir le laboratoire premier ; atteindre L'Échelon ; vaincre Gaius van Baelsar. Les objectifs que liste CGW (« Secure the command chamber », « Make for the Laboratorium Primum », « Power and board magitek armor », « Defeat Nero tol Scaeva », « Defeat Gaius van Baelsar ») se retrouvent tels quels dans la liste de la page de l'ancienne version et diffèrent de ceux des données du jeu : sans doute antérieurs à 6.1, non repris.
- Vers la salle de commandement (Thonky) : vaincre les ennemis, utiliser le terminal magitek (*Magitek Terminal*) pour passer à la zone suivante ; vaincre les ennemis pour ouvrir le passage, en évitant de nombreuses zones d'attaque au sol ; au bout, utiliser le transporteur magitek (*Magitek Transporter*) ; entrer dans la zone du boss ; scène.
- Vers le laboratoire premier (Thonky) : utiliser un terminal magitek ; aller à l'armure magitek (*Magitek Armor*), devant un mur de lumières rouges clignotantes, et y monter ; frapper les ennemis du passage avec les actions de la barre de raccourcis ; zone suivante, vaincre les ennemis pour ouvrir le passage ; au bout, détruire la cloison avec ces mêmes actions ; scène ; avancer jusqu'à la zone du boss ; scène.
- Vers L'Échelon (Thonky) : aller à l'ouest et utiliser le terminal magitek de la salle suivante ; scène ; combat contre Gaius.
- L'armure magitek. Aucun guide lu ne dit ce que fait chacune de ses actions : Thonky dit seulement « Use the hotbar/crossbar actions » `[R]`. La page de CGW transcrit les répliques du donjon, dont une parle du canon de l'armure pour la cloison : ces répliques sont du texte de scène, volontairement laissées de côté. Les données du jeu ont des dizaines d'actions nommées Canon magitek (*Magitek Cannon*) et Courant photonique (*Photon Stream*), sans rien qui dise lesquelles servent ici `[?]` : la fiche ne les nomme pas. Que la barre d'actions habituelle soit remplacée par celle de l'armure est la lecture de « hotbar/crossbar actions » et le comportement ordinaire des véhicules du jeu : formulé prudemment dans la fiche.
- La cloison : Thonky écrit « Cermet Bulkhead » (cloison de cermet), CGW liste « Cermet Blast Door » (cloison de cermet renforcée) parmi les ennemis. La fiche écrit « cloison de cermet », début commun des deux noms français. CGW la situe en 20.1, 21.4 (page de l'ennemi, infobox datée du patch 2.0) `[R]`, soit 46.6 %, 49.8 % de la carte `w1d5/06` : dans le couloir entre l'Atelier magitek et le Laboratoire premier.
- Après la cloison : avancer jusqu'à la zone du boss `[R]` (Thonky : « Go forward to the boss area »).
- Coffres : aucune source lue n'en liste (CGW : butin de fin seulement). Non repris.

Tracé et salles (interprétation des cartes et des repères, aucun guide ne les décrit) `[?]` :

- Le donjon s'étend sur sept cartes, et aucune source lue ne dit lesquelles la version d'après 6.1 traverse avant le Niveau des recherches. La fiche ne trace donc pas le début (de l'arrivée à la Salle de commandement) : omis.
- La fiche trace seulement le Niveau des recherches (`w1d5/06`), où le plan n'offre qu'un chemin : de la salle de l'est, où tombe le repère « Ascenseur magitek » (56.4 %, 50.0 %), par la boucle du nord (salles en 53.6 %, 46.4 % et 50.5 %, 46.4 %) jusqu'à la salle de l'Atelier magitek (50.6 %, 49.6 %), puis le couloir vers l'ouest (cloison vers 46.6 %, 50.1 %), la salle ronde du Laboratoire premier, et la salle de l'ouest, où tombe le repère « L'Échelon » sur cette carte (38.9 %, 49.9 %) : c'est la « salle suivante, à l'ouest » de Thonky, celle du dernier terminal. Que l'on arrive bien par la salle de l'est, et que l'armure magitek se prenne sur ce niveau, n'est dit par aucune source : seule la position de la cloison (CGW, d'avant 6.1) le suggère.
- Colosse magitek II : aucune coordonnée. La fiche le place dans la salle ronde du Niveau principal (`w1d5/04`, centre 68.45 %, 50.35 %, rayon ≈ 1.2 %) où tombe le repère « Salle de commandement », d'après l'objectif du jeu « Franchir la salle de commandement » et le déroulé de Thonky (le premier boss clôt la partie « Arrive at the Command Chamber ») `[?]`. Thonky parle de « safe corners », ce qui s'accorde mal avec une salle ronde : à confirmer en jeu.
- Nero tol Scaeva : aucune coordonnée. La fiche le place dans la salle ronde du Niveau des recherches (`w1d5/06`, centre 41.8 %, 49.9 %, rayon ≈ 1.25 %) où tombe le repère « Laboratoire premier », d'après l'objectif « Franchir le laboratoire premier » `[?]`. Une salle ronde s'accorde avec le « bord électrifié » des guides.
- Gaius van Baelsar : aucune coordonnée du boss lui-même, mais CGW situe les spectres de Gaius (*Phantom Gaius*, infobox datée du patch 6.1) en 10.1, 25.8 `[R]`, soit 22.2 %, 60.5 % avec un SizeFactor de 100 : dans le rectangle ci-dessous. La fiche le place sur le rectangle de la carte `w1d5/07` « L'Échelon » (de 21.9 % à 23.3 % en largeur, de 59.8 % à 61.7 % en hauteur), seule forme de cette carte, d'après l'objectif « Atteindre L'Échelon » qui précède le combat et cette coordonnée `[R]` ; la carte à laquelle la coordonnée se rapporte n'est pas dite par CGW `[?]`. Les guides parlent d'une plate-forme (« platform ») avec un « long side » et un « short side », ce qui s'accorde avec un rectangle. Dans le recadrage (côté 8 %), il occupe de 41 à 59 en largeur et de 38 à 62 en hauteur : grand côté nord-sud.
- « Tenir le boss dos au groupe », quand la fiche le dit au tank, est un conseil général de la fiche, pas un fait tiré d'un guide de ce donjon.

Colosse magitek II (*Mark II Magitek Colossus*) :

- Exutoire à céruleum (*Ceruleum Vent*) : dégâts sur tout le groupe, inévitables `[V]` (CGW : « Unavoidable raidwide damage that must be healed through » ; Thonky : « damages all players » ; XIVAPI : cercle de rayon 40, 5 s).
- Laser prototype α (*Prototype Laser Alpha*) : des cercles au sol en deux temps, quatre près du centre puis quatre autres plus loin `[V]` (CGW : « Four circle AoEs will appear from the center and move toward the outside of the arena » ; Thonky : « four circle attack markers in the center, followed by another set of four next to the first four » ; XIVAPI : Impact de canon, deux cercles de rayon 6, à 7 s et à 9 s). Où se mettre, Thonky seul `[R]` : « Go to one of the safe corners ». La fiche reprend la formule de Thonky ; son schéma (cercles aux quatre points cardinaux, zones sûres en diagonale) en est une lecture, sans source `[?]`.
- Laser prototype β (*Prototype Laser Beta*) : un cercle sur chaque joueur ; s'écarter les uns des autres `[V]` (CGW : « requiring them to spread out » ; Thonky : « Avoid overlapping other players with your circle » ; XIVAPI : Impact de canon, cercle de rayon 5, 5 s).
- Grande épée (*Grand Sword*) : un cône qui vise un joueur au hasard `[V]` (CGW : « A cone AoE targeting a random player » ; Thonky : « large cone attack that targets a random player » ; XIVAPI : cône de rayon 25, 5 s). Qu'il faille en sortir : déduction (attaque annoncée, 5 s de préparation).
- La page de l'ancienne version citait *Magitek Ray*, *Overheat*, *Exhaust* : absents des deux guides de la version actuelle et du bloc d'actions. Non repris.

Nero tol Scaeva :

- Le bord de l'arène est électrifié : y entrer inflige des dégâts et Électrocution (*Electrocution*) `[V]` (CGW : « an electrical field on the outside of the arena », dégâts périodiques « until they leave » ; Thonky : « The outer edge will become electrified », « a 15 second Electrocution status » ; Status : dégâts périodiques de foudre). Désaccord mineur sur la durée (jusqu'à la sortie de la zone, ou 15 s) : non tranché.
- Brisure d'échine (*Spine Shatter*) : gros coup sur le tank `[V]` (CGW : « Tankbuster » ; Thonky : « high damage to the player highest in the enmity list » ; XIVAPI : une cible, 5 s).
- Soulèvement de fer (*Iron Uprising*) : cône devant lui `[V]` (CGW, Thonky ; XIVAPI : cône de rayon 7, 3 s), qui repousse `[R]` (CGW seul).
- Activation (*Activate*) : fait apparaître une griffe de mort magitek (*Magitek Death Claw*), reliée à un joueur `[V]` (CGW : « tethers to one player and slowly moves towards them, knocking player back when it gets to them. The players not tethered should kill it » ; Thonky : « tethers to a random player », l'attaque La Main (*The Hand*) repousse ce joueur loin, « Players should try to quickly kill the Magitek Death Claw »). Qu'elle avance lentement : CGW, version actuelle `[R]`. Que le joueur relié doive s'en éloigner, et que le danger soit d'être projeté dans le bord électrifié : page de l'ancienne version de CGW seulement (« The targeted player should move away from the Death Claw », « knocked into the electrical field ») `[?]` ; la fiche le dit en nommant cette origine.
- Intense brisure (*Augmented Shatter*) : une marque de regroupement sur un joueur au hasard ; se regrouper sur lui pour partager les dégâts `[V]` (CGW : « A stack on a random player » ; Thonky : « places a stack marker on a random player » ; XIVAPI : cercle de rayon 6, 5 s).
- Roue de la souffrance (*Wheel of Suffering*) : un cercle à éviter `[V]` (les deux ; XIVAPI : cercle de rayon 7, 3,5 s). Elle suit Intense brisure : CGW seul `[R]` (« followed by Wheel of Suffering », « Players should stack together then move out of the following AoE »). Son centre : désaccord. CGW écrit à la fois « centered on the targeted player » et « deals damage to all players near the boss » ; Thonky : « centered on the boss », et elle repousse. Thonky ajoute qu'elle repousse `[R]`. La fiche dit : sortez du cercle qui se dessine, sans dire où ; la phase est `R`, seul le regroupement étant recoupé.
- Intense soulèvement (*Augmented Uprising*) : Nero saute vers un bord de l'arène et frappe en cône une grande partie de la salle ; à éviter `[V]` (CGW : « hop to one side of the arena and attack a large portion of the arena with a cone AoE » ; Thonky : « dash to an edge of the area and cast […] a large cone attack » ; XIVAPI : cône de rayon 45, 7 s).
- Intense souffrance (*Augmented Suffering*) : Nero saute au centre et repousse tout le monde ; se placer près du centre pour ne pas être projeté dans le bord électrifié `[V]` (CGW : « jump to the center and cast a knockback attack. Players should get into the center » ; Thonky : « knocks all players back from the center. Go toward the center » ; XIVAPI : cercle de rayon 40, 5 s). Une action qui empêche d'être repoussé marche aussi : Portée de bras (*Arm's Length*) ou Stoïcisme (*Surecast*) `[R]` (Thonky seul).

Gaius van Baelsar :

- Innocence : gros coup sur le tank `[V]` (CGW : « Tankbuster » ; Thonky : « high-damage attack on the player highest on the enmity list » ; XIVAPI : une cible, 5 s).
- Horrida bella : dégâts sur tout le groupe, inévitables `[V]` (CGW, Thonky ; XIVAPI : cercle de rayon 40, 5 s).
- Terminus Est : des X de flammes bleues apparaissent ; après quelques secondes, chacun tire une ligne droite `[V]` (CGW : « several blue, flaming Xs. After a few seconds, a line AoE blast comes from the X dealing heavy damage to any players in its path » ; Thonky : « three floating Xs, each of which casts a line attack » ; XIVAPI : ligne longue de 40, large de 4, 3 s). Trois X : Thonky seul `[R]`. Le sens du tir : Thonky seul, « Don't be in front of where the Xs are curved toward » `[R]`.
- Phantasmata : des copies de Gaius apparaissent le long du grand côté de l'arène, chacune avec un X qui tire Terminus Est ; se placer entre deux lignes `[V]` (CGW : « Copies of Gaius will appear on the long side of the arena […] moving in between two of them » ; Thonky : « Go into one of the safe areas between where the Xs will hit »). Le grand côté : CGW seul `[R]`.
- Festina Lente : marque de regroupement sur un joueur au hasard `[V]` (CGW, Thonky ; XIVAPI : cercle de rayon 6, 5 s).
- Main de l'Empire (*Hand of the Empire*) : un cercle sur chaque joueur ; s'écarter `[V]` (CGW : « unavoidable circle AoE. Players should spread out » ; Thonky : « Don't overlap your circle with other players » ; XIVAPI : cercle de rayon 5, 5 s).
- Ductus : des cercles avancent en lignes le long de la plate-forme `[V]` (CGW : « Three circular AoEs appear on the short side of the arena and move along the length of the platform » ; Thonky : « circle attack markers to move in lines along the area » ; XIVAPI : cercle de rayon 8, 5 s). Trois lignes parties d'un petit côté : CGW `[R]`. Le sens : Thonky seul `[R]`, les deux lignes du bord avancent dans un sens, celle du milieu dans l'autre ; aller au bout de la plate-forme vers lequel avance la ligne du milieu, puis se décaler sur le bord. Désaccord : CGW fait partir les trois lignes du même petit côté. La fiche suit Thonky, seul à donner une parade, et la phase est `R`.
- La fin : quatre spectres de Gaius (*Phantom Gaius*) apparaissent ; tant qu'ils vivent, Gaius accumule de l'énergie (« Blade Energy »), puis lance Veni, vidi, vici ; il faut les tuer vite `[V]` (CGW, Thonky). À 5 % de la vie de Gaius : CGW seul `[R]`. Effet : désaccord. CGW : tue le groupe si la jauge atteint 100 % ; Thonky : les dégâts croissent avec l'énergie accumulée, et trop d'énergie ne laisse pas survivre. La fiche dit : plus il a accumulé d'énergie, plus le coup fait mal, et une charge complète tue le groupe d'après un guide. Pendant ce temps, chaque spectre lance Fléau de l'héritier (*Heirsbane*) sur un joueur au hasard `[V]` (les deux ; XIVAPI : une cible, 5 s), et les attaques déjà vues continuent `[V]` (CGW : Ductus et Phantasmata ; Thonky : « the attacks that you have seen throughout the fight »).
- Après Veni, vidi, vici : Gaius enchaîne des Horrida bella plus fortes jusqu'à sa défaite `[R]` (CGW seul).
- Après le combat : une scène, puis le défi Porta Decumana s'ouvre `[V]` (Thonky : « there is a cutscene, and The Porta Decumana is unlocked » ; CGW, page de la quête : « unlocks […] tr The Porta Decumana » ; notes de 6.1).
- La page de l'ancienne version citait *Sentence* et *Judgment* : absents des deux guides de la version actuelle et du bloc d'actions. Non repris.
