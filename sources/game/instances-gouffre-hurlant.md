# Sources — fiche d'instance : Le Gouffre hurlant

Compilé le 2026-12-30, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon a été ajusté au patch 7.3 (Renforts, sables mouvants, les trois combats de boss) : seule la page du CGW décrit l'état d'après 7.3. Les guides d'Icy Veins (2023), de TheGamer (2022) et de Gamer Escape décrivent l'état d'avant : ils ne servent à recouper que ce que le CGW, relu après 7.3, décrit encore de la même façon. Aucun ne dit avoir été revérifié au patch 7.58.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Cutter's Cry | https://ffxiv.consolegameswiki.com/wiki/Cutter's_Cry (lu en texte brut, `action=raw`) | 2026-12-30 | après 7.3 (section « History » sur le patch 7.3 ; dernière révision le 2026-07-08) | Infobox, Renforts, objectifs, parcours, boss, coffres, changements du patch 7.3 |
| CGW — la même page, révision du 2025-06-12 (n° 955140) | API MediaWiki du même site (`prop=revisions`) | 2026-12-30 | avant 7.3 | Comparée à la page actuelle pour savoir ce qui a été réécrit après 7.3 |
| CGW — pages des boss et de la quête | `…/Myrmidon_Princess`, `…/Giant_Tunnel_Worm`, `…/Chimera_(Boss)`, `…/Dishonor_Before_Death` (`action=raw`) | 2026-12-30 | 2.0 (infobox) | Fiches sans stratégie ; une coordonnée pour la princesse ; étapes de la quête |
| Lodestone FR — notes de la mise à jour 7.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/38e630fc438d4d506464fc8b043e22b06a7dc839/ | 2026-12-30 | 7.3 | Ajout aux Renforts, ajustements du donjon |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/d601f85dc1e/ | 2026-12-30 | « mise à jour 7.58 » | Composition, niveau, synchronisation, boss, coordonnées des coffres ; ne donne pas la quête de déblocage |
| Icy Veins — Cutter's Cry Dungeon Guide and Loot List | https://www.icy-veins.com/ffxiv/cutters-cry-dungeon-guide | 2026-12-30 | « Last Updated: Jul 13, 2023 » (avant 7.3) | Déblocage, entrée, parcours, les trois combats |
| TheGamer — Final Fantasy 14: Cutter's Cry Dungeon Guide | https://www.thegamer.com/final-fantasy-14-cutters-cry-dungeon-guide-walkthrough/ | 2026-12-30 | « Published May 15, 2022 » ; l'introduction, qui parle de *Duty Support*, a été retouchée après 7.3, mais les combats sont décrits comme avant (*Haste*, *Rehabilitation*, *The Ram's Keeper*) | Déblocage, parcours, les trois combats |
| Gamer Escape — Cutter's Cry | https://ffxiv.gamerescape.com/w/index.php?title=Cutter%27s_Cry&action=raw | 2026-12-30 | non daté (le texte des boss parle encore de *Haste* : avant 7.3) | Objectifs, attaques des boss, coffres |
| XIVAPI v2, feuilles ContentFinderCondition, DawnContent, TerritoryType, Quest, Action, Status, BNpcName, EObjName, PlaceName, InstanceContentTextData, LogMessage, Map, MapMarker (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-30 | version de données a6763f1ad063eb10 | Noms français officiels, cartes, repères des cartes |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/w1r1/01 , `…/02` , `…/03` | 2026-12-30 | même version | Les trois cartes du donjon, 2048 × 2048 |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-30 | 7.58 | Mission 12 ; quête 66457 |

Illisibles ou non lus : Thonky (404, pas de page sur ce donjon), Gamer Escape en page normale (403 ; lu en texte brut), Final Fantasy Wiki de Fandom (403), guidestrats.com (404). La vidéo liée par le CGW est marquée « Outdated as of Patch 7.3 » : non regardée.

## gouffre-hurlant-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Cutter's Cry | le Gouffre hurlant | ContentFinderCondition 12 |
| myrmidon princess | princesse myrmidone | BNpcName 1585 |
| myrmidon soldier | soldat myrmidon | BNpcName 1588 |
| myrmidon guard | garde myrmidon | BNpcName 1587 |
| myrmidon marshal | maréchal myrmidon | BNpcName 1586 |
| giant tunnel worm | ver des tunnels géant | BNpcName 1589 |
| chimera | chimère | BNpcName 1590 (le boss que désigne InstanceContent 12, `BNpcBaseBoss` 1590) |
| cacophony | cacophonie | BNpcName 1848 |
| shifting sands | sable mouvant | EObjName 2000460 (et cinq autres lignes du même nom) |
| Stone II | Extra Terre | Action 44226, 44227 |
| Silence | Silence | Action 44228 |
| Mandible Bite | Morsure mandibulaire | Action 44229 |
| Trap Jaws | Mandibules piégeantes | Action 44231 |
| Formic Pheromones | Phéromones formiques | Action 1110, 45008 |
| Sand Pillar | Pilier de sable | Action 44232 |
| Earthbreak | Brisement de terre | Action 44233 |
| Bottomless Desert | Désert sans fond | Action 44234 |
| Sandstorm | Tempête de sable | Action 44235 |
| Sand Cyclone | Cyclone de sable | Action 44236 |
| the Ram's Voice | Voix du bélier | Action 44237 |
| the Dragon's Voice | Voix du dragon | Action 44238 |
| Cacophony | Cacophonie | Action 44239 |
| Chaotic Chorus | Chœur chaotique | Action 44240 |
| the Lion's Breath | Pyrosouffle | Action 44241 (voir ci-dessous) |
| the Ram's Breath | Souffle du bélier | Action 44242 |
| the Dragon's Breath | Souffle du dragon | Action 44243 |
| Lightning Storm | Pluie d'éclairs | Action 44244, 44245 |
| Esuna | Guérison | Action 7568 (action de rôle des soigneurs, niveau 10) |
| Interject | Interjection | Action 7538 (action de rôle des tanks, niveau 18) |
| Head Graze | Écorche-tête | Action 7551 (action de rôle : archer, barde, machiniste, danseur ; niveau 24) |
| Silence | Silence | Status 7 (« Le lancement de sorts est impossible. ») |
| Sludge | Emboué | Status 270 (« Des dégâts périodiques de terre sont subis. ») |
| Heavy | Pesanteur | Status 14 (« La vitesse de déplacement est réduite. ») |
| Paralysis | Paralysie | Status 17 (« Une paralysie empêche parfois d'effectuer des actions. ») |
| Vulnerability Down | Vulnérabilité diminuée | Status 63 (« Les dégâts reçus sont réduits. ») |
| Central Thanalan | Thanalan central | PlaceName 43 |
| The Dry Sands | Les Sables secs | PlaceName 838 |
| The Wet Sands | Les Sables humides | PlaceName 839 |
| The Blue Sands | Les Sables bleus | PlaceName 840 |
| Feeding Pit | Fosse de nourrissage | PlaceName 841 |
| Sunken Antechamber | Antichambre engloutie | PlaceName 842 |
| Craver's Den | Antre de l'Affamé | PlaceName lu par le repère MapMarker 65 |
| Clear the Feeding Pit | Franchir la fosse de nourrissage | InstanceContentTextData 3401 |
| Clear the Sunken Antechamber | Franchir l'antichambre engloutie | InstanceContentTextData 3402 |
| The ram's eyes now burn blue. | Les yeux du bélier brillent d'une lueur bleue ! | LogMessage 2097 |
| The dragon's eyes now burn violet. | Les yeux du dragon brillent d'une lueur violette ! | LogMessage 2098 |
| (nom)'s eyes focus on a single target. | (nom) se tourne vers sa cible ! | LogMessage 2099 |

Choix des lignes d'Action (interprétation `[?]`) : les lignes 44226 à 44245 se suivent et portent, dans l'ordre des combats, les noms des attaques que le CGW donne aux trois boss après le patch 7.3 (y compris Extra Terre et Pluie d'éclairs, ajoutées à ce patch), à deux exceptions près : Phéromones formiques (lignes 1110 et 45008, hors du bloc) et l'attaque que le CGW appelle « Sludge », absente du bloc ; à l'inverse, la ligne 44230, Carapace (*Protection*), n'est citée par aucun guide ; rien dans les données lues ne dit en toutes lettres qu'elles servent dans ce donjon. Pour chaque nom anglais, toutes les lignes d'Action portent le même nom français, à deux exceptions près : *Trap Jaws* (« Mâchoires piégeantes » sur les lignes 523 et 11739, « Mandibules piégeantes » sur 42548 et 44231) et *the Lion's Breath* (« Pyrosouffle » sur 902, 2294, 2726, 20541, 20542 et 44241 ; « Souffle du lion » sur les autres). La fiche retient le nom de la ligne du bloc 44226 à 44245. Seuls les noms sont repris, pas les portées. Les lignes de Status portant un même nom anglais ont toutes le même nom français.

Formes lues sur ces mêmes lignes `[?]` (même réserve) : Morsure mandibulaire, Souffle du bélier et Souffle du dragon sont des cônes avec marque au sol et temps d'incantation ; Extra Terre (44227) et Pluie d'éclairs (44245) des cercles avec marque au sol ; Pyrosouffle un cône sans incantation ; Voix du bélier un cercle autour du lanceur, Voix du dragon un anneau, tous deux sans marque au sol ; Tempête de sable (44235) est notée comme une attaque sur une seule cible, sans forme de cône : la fiche dessine un cône devant le ver d'après les guides seulement.

Une seule mission porte ce nom : la recherche de « Cutter » (anglais) et de « Gouffre » (français) dans ContentFinderCondition ne rend que la ligne 12. Il n'existe pas de version brutale `[O]`.

Renforts `[O]` : la mission 12 figure dans la feuille DawnContent (ligne 234), la liste des missions jouables avec des Renforts.

Quête `[O]` (XIVAPI et cache du jeu) :

- 66457 « Une vie de déshonneur » (*Dishonor Before Death*), niveau 35 dans les données du jeu (`ClassJobLevel` ; cache : `niv` 35), genre « Thanalan », donnée par Sibold à Ul'dah, sans quête préalable. Le cache du jeu la relie à la mission (`ouvre_mission` : 12, « le Gouffre hurlant »). Le CGW et TheGamer écrivent niveau 38 pour cette quête : le site affiche la valeur des données du jeu.

Description officielle de la mission `[O]` (Lodestone FR) : l'entrée d'une profonde caverne, près de la route que prennent les bûcherons pour aller au Coerthas ; ceux qui s'y réfugient disparaissent « en ne laissant entendre qu'un dernier cri de terreur » ; elle serait l'antre de la chimère.

Cartes `[O]` (XIVAPI Map 52, 96, 97 ; territoire 1303, `w1r1_re`) : `w1r1/01` Les Sables secs, `w1r1/02` Les Sables humides, `w1r1/03` Les Sables bleus ; SizeFactor 200, sans décalage. La mission ne désigne que la première. Une coordonnée du jeu *c* tombe à (c − 1) × 200 / 100 / 41 × 100 % de l'image, la formule de `tools/cartes.py`.

Repères des cartes `[O]` (XIVAPI MapMarker, sous-lignes 63:0 et 63:1, ligne 64 vide, sous-ligne 65:0 ; positions en pixels de l'image 2048 × 2048, puis en %) :

| Carte | Lieu | Position | En % de l'image |
|---|---|---|---|
| `w1r1/01` | Fosse de nourrissage (*Feeding Pit*) | 969, 1431 | 47.3, 69.9 |
| `w1r1/01` | Antichambre engloutie (*Sunken Antechamber*) | 737, 1339 | 36.0, 65.4 |
| `w1r1/02` | aucun repère | | |
| `w1r1/03` | Antre de l'Affamé (*Craver's Den*) | 668, 623 | 32.6, 30.4 |

Ce que montrent les images des cartes `[O]` :

- `w1r1/01` : quatre salles sans couloir entre elles. D'est en ouest : une salle avec un appendice au sud (72 à 79 %, 56 à 67 %) ; une salle ronde (56.5 à 62.5 %, 63.5 à 69.5 %) ; un ensemble de galeries (41 à 53 %, 59.5 à 65 %) qui débouche au sud sur une grande salle ronde (43.5 à 51.3 %, 65.8 à 73.7 %), où est écrit *Feeding Pit* ; une salle ronde à l'ouest (33.5 à 38.6 %, 62.5 à 67.8 %, plus un appendice au sud), où est écrit *Sunken Antechamber*.
- `w1r1/02` : deux salles en anneau, sans couloir entre elles (76 à 86.5 %, 26 à 36.5 % ; 72.5 à 85 %, 38.5 à 50 %).
- `w1r1/03` : un seul réseau de couloirs. Une poche à l'est (47 à 49.5 %, 34 à 40.5 %) ; le couloir monte, tourne à l'ouest, redescend vers le sud, longe le bas vers l'ouest, puis remonte au nord jusqu'à une grande salle (28.7 à 36.8 %, 26 à 34.2 %) où est écrit *Craver's Den*. Deux embranchements en cul-de-sac : l'un part vers le nord-ouest (jusqu'à 37.5 %, 28.5 %), l'autre prolonge le couloir du bas vers l'ouest (jusqu'à 27 %, 42 %).

## gouffre-hurlant-normal

Le Gouffre hurlant, mission 12 : niveau 38, synchronisé au 40, 4 joueurs `[O]` (XIVAPI ; Lodestone : « 1 à 4 joueurs (1 tank, 1 soigneur, 2 DPS) », « Niveau 38 », « Synchronisation au niveau 40 »).

- Entrée en Thanalan central (*Central Thanalan*), 15, 14 `[V]` (CGW, infobox `entrance-coordinates` ; Icy Veins : « Entrance: Central Thanalan (x15, y14) » ; Gamer Escape).
- Déblocage : quête annexe *Dishonor Before Death* (« Une vie de déshonneur ») `[V]` (CGW `req-quest` ; Icy Veins « Prerequisite quest » ; TheGamer : Sibold, Ul'dah - Steps of Thal ; cache du jeu). Donjon optionnel, hors épopée `[V]` (Icy Veins : « This dungeon is optional » ; TheGamer : « an optional level 38 dungeon » ; la quête n'est pas du genre de l'épopée `[O]`).
- Renforts (*Duty Support*) possibles `[O]` (notes de la mise à jour 7.3 : « Des missions ont été ajoutées au système de renforts », « Le Gouffre hurlant » ; feuille DawnContent ; CGW : `modes = explorer, duty support`).
- Roulette « gain de niveaux » `[R]` (CGW, `roulette = leveling`).
- Trois boss, dans cet ordre : Myrmidon Princess (princesse myrmidone), Giant Tunnel Worm (ver des tunnels géant), Chimera (chimère), le dernier `[V]` (CGW, Icy Veins, TheGamer, Gamer Escape ; Lodestone pour la liste).

Ajustements du patch 7.3 `[O]` (notes de la mise à jour 7.3, « ajustements apportés au donjon instancié "Le Gouffre hurlant" ») : il faut désormais vaincre certains monstres pour que le sable mouvant menant à la zone suivante apparaisse ; le déroulement des combats contre la princesse myrmidone, le ver des tunnels géant et la chimère a été ajusté. Les notes ne disent pas en quoi.

Ce que le CGW en détaille `[R]` (section « History ») : entre le premier et le deuxième boss, les sables mouvants étaient auparavant là dès le départ ; princesse : myrmidons appelés désormais à intervalles de temps et non selon sa vie, plus de *Haste*, le maréchal lui donne *Vulnerability Down* au lieu d'un soin continu, et elle utilise *Stone II* ; chimère : elle se replace au centre avant *Cacophony*, le joueur visé porte une marque orange, et *The Ram's Keeper* (flaques de glace) est remplacé par *Lightning Storm*. Le CGW ne dit rien d'un changement du ver : la comparaison avec la révision du 2025-06-12 montre que son texte sur le ver n'a pas été réécrit, alors que ceux de la princesse et de la chimère l'ont été. Ce que le patch 7.3 a changé au combat du ver n'est donc documenté par aucune source lue `[?]`.

Parcours :

- Objectifs `[V]` (CGW et Gamer Escape, même liste) : « Slay all the enemies: 0/8 », deux fois ; « Clear the Feeding Pit » ; « Clear the Sunken Antechamber » ; « Defeat the chimera ». Les deux objectifs nommés existent dans les données du jeu `[O]` (voir gouffre-hurlant-noms).
- On passe d'une salle à l'autre en touchant un sable mouvant (*Shifting Sands*) `[V]` (CGW, Icy Veins, TheGamer). Dans les deux premières salles, il n'apparaît qu'une fois tous les ennemis vaincus `[V]` (CGW : « the party must defeat all enemies » ; TheGamer : « defeat all enemies in each room » ; Icy Veins : « clear out the two waves of monsters », puis même mécanisme dans la salle suivante).
- Troisième salle : au croisement, le chemin de gauche mène au premier boss ; celui de droite est un cul-de-sac, sans coffre `[R]` (CGW seul).
- Entre le premier et le deuxième boss, on avance encore par des sables mouvants, qui n'apparaissent qu'après avoir vaincu assez d'ennemis dans la salle, « around 2 packs » `[V]` pour la condition (CGW ; notes 7.3 `[O]`), `[R]` pour le nombre. Cette partie compte deux salles, les Sables humides (*The Wet Sands*) `[V]` (Icy Veins : « In both areas of The Wet Sands » ; la carte `w1r1/02` montre deux salles `[O]`). On y croise des pampas (TheGamer : « an area with Cactuar enemies » ; CGW, liste des ennemis : *Sabotender Desertor*) `[V]`.
- Coffres `[V]` (Lodestone et CGW, mêmes coordonnées) : coffres 1 et 2 dans les Sables humides, 16.0, 9.9 et 16.7, 7.2 ; coffres 3 et 4 dans les Sables bleus, 8.8, 6.8 et 6.5, 9.7. Soit, sur l'image de `w1r1/02` : 73.2 %, 43.4 % et 76.6 %, 30.2 % ; sur l'image de `w1r1/03` : 38.0 %, 28.3 % et 26.8 %, 42.4 %. Les deux derniers tombent au bout des deux embranchements en cul-de-sac de la carte.
- Dernière partie, avant la chimère : deux embranchements, un coffre dans chacun ; beaucoup de groupes les laissent `[R]` (CGW : « two branching paths with a treasure coffer in each one. Many parties will skip these » ; Icy Veins : « Off the main path, you can find treasure coffers 3 and 4 »), `[V]` pour les deux coffres hors du chemin.
- Dangers du sol, chacun d'après un seul guide d'avant 7.3 `[R]` : des cercles de sable au sol, dans tout le donjon, blessent qui marche dessus (Icy Veins) ; dans la dernière partie, des flammes bleues infligent *Burn* à qui marche dessus et explosent de temps en temps (TheGamer).
- Sens du parcours dans les Sables bleus (interprétation, à partir de la carte et de ce qui précède) : le réseau de `w1r1/03` n'a que quatre bouts. Deux portent les coffres 3 et 4, donnés hors du chemin ; un troisième est la grande salle où la carte écrit *Craver's Den* et où le jeu place le repère de l'Antre de l'Affamé. On arrive donc par le quatrième, la poche de l'est (vers 48.8 %, 39.8 %), et le chemin suit le couloir jusqu'à la grande salle. Aucun guide lu ne décrit ce tracé en mots `[?]` pour le détail.
- Ordre et sens des salles de `w1r1/01` : aucune source lue ne dit par quelle salle on commence ni où l'on arrive dans chacune `[?]`. Pour `w1r1/02`, Icy Veins place le coffre 1 dans la première salle et le coffre 2 dans la seconde ; si sa numérotation est celle du Lodestone, on traverse l'anneau du sud puis celui du nord `[?]`. La fiche ne trace aucune de ces salles.
- Salles des boss (interprétation `[?]`) : aucun guide ne donne les coordonnées du ver ni de la chimère. La fiche situe la princesse dans la Fosse de nourrissage, le ver dans l'Antichambre engloutie et la chimère dans l'Antre de l'Affamé, parce que les objectifs du donjon se suivent ainsi (deux salles à vider, « Franchir la fosse de nourrissage », « Franchir l'antichambre engloutie », vaincre la chimère), dans l'ordre des trois boss, et que le jeu pose un repère de lieu à ces trois noms sur les cartes. La page CGW de la princesse lui donne les coordonnées 16.0, 14.0, soit 73.2 %, 63.4 % de l'image de `w1r1/01` : un point de la salle de l'est, pas de la Fosse de nourrissage. Désaccord non tranché ; la fiche suit les objectifs et les repères du jeu, ce qui reste à confirmer en jeu.

Myrmidon Princess (princesse myrmidone) :

- Morsure mandibulaire (*Mandible Bite*) : cône devant elle, annoncé au sol ; en sortir `[V]` (CGW : « a telegraphed frontal conal AoE » ; Icy Veins : « A telegraphed conal AoE targeted at the tank, move out to dodge » ; TheGamer : « Move outside the AoE indicator »).
- Extra Terre (*Stone II*) : cercle annoncé sous un joueur `[R]` (CGW seul, attaque ajoutée au patch 7.3 ; « aimed at a random player » dans sa section History).
- Silence : sort lancé sur un joueur, qui l'empêche un court moment de lancer des sorts `[V]` (CGW ; Icy Veins : « preventing the use of spells » ; TheGamer). L'incantation peut être interrompue `[V]` (CGW : « Can be interrupted to stop » ; Icy Veins : « An interruptable cast »). L'effet se retire avec Guérison (*Esuna*) `[R]` (Icy Veins, TheGamer, tous deux d'avant 7.3 ; le CGW n'en parle pas pour Silence ; dans XIVAPI, Status 7 porte `CanDispel: true`, comme Emboué 270, Pesanteur 14 et Paralysie 17 `[O]`). Les actions qui interrompent une incantation, Interjection (*Interject*) pour les tanks et Écorche-tête (*Head Graze*) pour les DPS à distance physiques, sont lues dans XIVAPI `[O]` ; aucun guide ne les nomme pour ce combat.
- Mandibules piégeantes (*Trap Jaws*) : attaque de mêlée instantanée en plusieurs coups `[R]` (CGW). Non reprise dans la fiche : rien à faire de particulier.
- Myrmidons appelés à l'aide (à ne pas confondre avec les Renforts, les équipiers PNJ) : elle appelle régulièrement trois sortes de myrmidons `[V]` (CGW, TheGamer, Gamer Escape) : le soldat myrmidon (*Myrmidon Soldier*) n'a qu'une attaque de base ; le garde myrmidon (*Myrmidon Guard*) utilise aussi Morsure mandibulaire ; le maréchal myrmidon (*Myrmidon Marshal*) aussi, et il se relie à la princesse par un trait (Phéromones formiques, *Formic Pheromones*) `[V]` (CGW, TheGamer). Depuis 7.3, ces myrmidons arrivent à intervalles de temps ; d'abord quatre soldats, puis un garde, puis un maréchal ; ensuite deux soldats ou un garde, sans nouveau maréchal ; le lien du maréchal donne à la princesse Vulnérabilité diminuée (*Vulnerability Down*) `[R]` (CGW seul, qui ne dit pas si l'effet cesse à la mort du maréchal).
- Ordre de priorité : avant 7.3, les guides étaient partagés : éliminer le maréchal d'abord, puis le garde, puis les soldats (TheGamer, ancienne révision du CGW ; Gamer Escape, comme seconde option) ; ou ne frapper que la princesse, en ignorant le maréchal (Icy Veins) ou pendant que le soigneur promène les myrmidons (Gamer Escape, première option). La page actuelle du CGW ne donne plus de priorité `[?]` : la fiche le dit sans trancher.

Giant Tunnel Worm (ver des tunnels géant) : combat « ajusté » au patch 7.3 sans qu'aucune source lue dise comment (ci-dessus). Tout ce qui suit est donc `[R]` au mieux, même quand plusieurs guides s'accordent.

- Tempête de sable (*Sandstorm*) : attaque frontale instantanée, sans marque au sol ; le tank tient le ver dos au groupe (CGW : « an instant frontal attack » ; TheGamer : « no AoE indicator, so the Tank should face the boss away » ; Icy Veins, qui l'appelle « Sandstone » : « Keep the boss facing away from players »).
- Cyclone de sable (*Sand Cyclone*) : vise un joueur au hasard, peu de dégâts, et inflige Emboué (*Sludge*), des dégâts qui durent ; Guérison (*Esuna*) le retire (TheGamer, Icy Veins ; CGW : dégâts qui durent pour *Sand Cyclone*, et une attaque « Sludge » décrite à part, qui inflige le même effet, à retirer au plus vite).
- Le ver s'enfouit dans le sable à plusieurs reprises ; c'est là qu'il est le plus dangereux (CGW, Gamer Escape, Icy Veins, TheGamer). Enfoui, Pilier de sable (*Sand Pillar*) blesse ceux qui sont au-dessus de lui : des jets de sable montrent où il est (CGW : « damages any player standing on top of the sand trap » ; Icy Veins : « bursts of sand that damage players will denote where the boss is » ; TheGamer). Puis il ressort avec Brisement de terre (*Earthbreak*), qui frappe fort autour de l'endroit où il émerge (CGW : « heavily damages anyone near it » ; TheGamer). S'écarter les uns des autres limite le nombre de joueurs touchés (CGW : « Spreading out when the worm submerges ») ; s'éloigner de son passage et rester loin jusqu'à ce qu'il ressorte (TheGamer).
- Désert sans fond (*Bottomless Desert*) : enfoui, il crée un tourbillon qui attire tout le groupe vers son centre, puis il ressort au centre ; il faut s'éloigner du centre dès qu'on a été attiré (CGW : « move out of the center to not get hit when the worm emerges » ; TheGamer : « quickly run to the edges of the arena » ; Icy Veins : la deuxième fois qu'il s'enfouit, il attire le groupe vers le milieu). TheGamer ajoute que les dégâts sont plus forts près du centre.
- TheGamer seul : plus tard, le ver se déplace de façon désordonnée puis frappe toute l'arène ; non repris.

Chimera (chimère) :

- Pyrosouffle (*the Lion's Breath*) : attaque frontale instantanée, sans marque au sol ; le tank tient la chimère dos au groupe `[V]` (CGW : « An instant, untelegraphed frontal cleave. Tank should face boss away from party » ; Icy Veins ; TheGamer).
- Souffle du bélier (*the Ram's Breath*) et Souffle du dragon (*the Dragon's Breath*) : deux cônes, le premier sur le flanc droit de la chimère (glace, Pesanteur, *Heavy*), le second sur son flanc gauche (foudre, Paralysie, *Paralysis*) `[V]` pour les côtés (CGW ; TheGamer : « to the right of the boss », « to the left of the boss that inflicts Paralysis »). Se tenir derrière elle les évite `[V]` (CGW : « Non-tanks can stand directly behind the Chimera » ; TheGamer : « Stand behind the Chimera »). Le tank fait un pas de côté `[R]` (CGW : « the tank will have to move left or right to sidestep ») ; aucune source ne donne l'angle exact des cônes, que le schéma dessine vers l'avant et le côté `[?]`. Annoncés au sol d'après le CGW (page d'après 7.3) et Icy Veins, sans annonce d'après TheGamer (2022) : la fiche suit les deux premiers `[R]`.
- Voix du bélier (*the Ram's Voice*) : quand le message « The ram's eyes now burn blue » paraît (CGW : « eyes glow blue »), la chimère frappe en cercle autour d'elle, sans marque au sol ; s'éloigner d'elle `[V]` (CGW, Icy Veins : « Be away from the boss », TheGamer, Gamer Escape). Effet : Pesanteur d'après le CGW et Gamer Escape, *Frostbite* d'après TheGamer : la fiche suit les deux premiers `[R]`.
- Voix du dragon (*the Dragon's Voice*) : quand le message « The dragon's eyes now burn violet » paraît, la chimère frappe en anneau tout ce qui n'est pas près d'elle, sans marque au sol ; se coller à elle. Inflige Paralysie `[V]` (CGW : « a donut thunder AoE », « All players should move toward the boss immediately » ; Icy Veins : « Be near the boss » ; TheGamer ; Gamer Escape).
- Aucune des deux Voix n'a de marque au sol : il faut lire la barre d'incantation ou le message `[V]` (CGW : « Neither of these attacks have orange ground AoE indicators » ; Icy Veins : « not telegraphed », « pay close attention to the cast bar »). Le texte français des deux messages vient de XIVAPI `[O]`.
- Cacophonie (*Cacophony*) : la chimère vise un joueur, marqué au-dessus de la tête, et envoie vers lui une boule d'énergie qui le suit ; la boule finit par exploser (Chœur chaotique, *Chaotic Chorus*, nommé par TheGamer) : dégâts et Paralysie. Le joueur visé s'éloigne du groupe et de la boule `[V]` (CGW ; Icy Veins : « move away from the party while avoiding the orb » ; TheGamer ; Gamer Escape : « kite the ball away from other players »). Depuis 7.3, la chimère se replace d'abord au centre et la marque est orange `[R]` (CGW). Les guides divergent sur le détail de l'explosion : au contact d'un joueur pendant le trajet (CGW), au contact du joueur visé ou après un délai (Gamer Escape), quand la boule s'arrête (Icy Veins, TheGamer) `[?]`. Message du jeu `[O]` : « (nom) se tourne vers sa cible ! ».
- Pluie d'éclairs (*Lightning Storm*) : cercles annoncés au sol sous deux joueurs au hasard `[R]` (CGW seul ; remplace *The Ram's Keeper* depuis 7.3 et ne laisse pas de flaque).
- Les effets infligés par les attaques évitables se retirent avec Guérison (*Esuna*) `[R]` (CGW : « cleansable status effects that the healer should remove with Esuna »).
