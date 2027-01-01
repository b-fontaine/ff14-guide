# Sources — fiche d'instance : La Remontée de l'Ihuykatumu

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date de la mise à jour 7.0 (2024). Les notes officielles de 7.0 à 7.58 (24 pages) ont été cherchées pour « Ihuykatumu » : aucune n'annonce de changement des combats `[O]`. Seule la 7.58 cite le donjon, pour l'expérience gagnée par les PNJ de l'Adjuration.
Ce fichier ne raconte ni l'intrigue ni les scènes. La description officielle de la mission, l'introduction des guides, les sections « Dialogue » et « Journal » du Console Games Wiki et les répliques de InstanceContentTextData (lignes 38406 à 38420) racontent l'histoire : lues, non reprises. Le nom du dernier boss figure ici en clair ; la fiche le masque par prudence.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/259c37be2ea/ | 2027-01-01 | « Version : mise à jour 7.58 » | Noms et ordre des trois boss, récompenses |
| Lodestone FR — notes de la mise à jour 7.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/dfacdc73285bfbeca1d9abf632440e46d1c9a99d/ | 2027-01-01 | 7.0 | Ajout de donjons sans les nommer ; raccourci au début du donjon ; Renforts de Dawntrail |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Effet « Volonté inébranlable » en Renforts et en Adjuration |
| Lodestone FR — notes de la mise à jour 7.58 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/cd7e8b0606659ba1205161051924de7519399399/ | 2027-01-01 | 7.58 | Les PNJ de l'Adjuration gagnent plus d'expérience dans ce donjon |
| CGW — Ihuykatumu | https://ffxiv.consolegameswiki.com/wiki/Ihuykatumu (lu en texte brut, `action=raw`) | 2027-01-01 | non daté ; infobox 7.0 | Infobox, objectifs, attaques, coffres |
| CGW — For All Turali | https://ffxiv.consolegameswiki.com/wiki/For_All_Turali | 2027-01-01 | 7.0 | Quête (« unlocks = dg Ihuykatumu ») |
| Thonky — Ihuykatumu, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/ihuykatumu | 2027-01-01 | non daté | Parcours, attaques des trois boss |
| Icy Veins — Ihuykatumu Dungeon Guide | https://www.icy-veins.com/ffxiv/ihuykatumu-dungeon-guide | 2027-01-01 | 7.0, mis à jour le 27 juin 2024 | Écrit à la sortie ; seul à décrire les ennemis du chemin |
| Prima Games — Ihuykatumu Dungeon guide | https://primagames.com/gaming/ihuykatumu-dungeon-ffxiv-dawntrail-guide-encounters-mechanics-and-more | 2027-01-01 | 7.0, 29 juin 2024 | Attaques des trois boss ; décrit mal Razor Storm |
| Game8 — イフイカトゥムの攻略と装備 | https://game8.jp/ff14/621847 | 2027-01-01 | mis à jour le 12 mars 2026 | En japonais : attaques à surveiller, conseils de placement, échelle |
| いまさら攻略FF14 — イフイカ・トゥム | https://nowff14.blogspot.com/2024/07/FF14-Ihuykatumu.html | 2027-01-01 | 7.0, 12 juillet 2024, revu le 15 août 2024 | En japonais : le plus détaillé ; captures, schémas vus du dessus, cartes annotées (départ, boss) |
| Laughica — Ihuykatumu Dungeon Guide | https://laughica.pages.dev/posts/ihuykatumu-dungeon-guide-and-walkthrough-in-final-fantasy-xiv | 2027-01-01 | copie datée du 30 juillet 2025 | Site de recopie, auteur et origine incertains : n'est jamais seul à porter un `[V]` |
| BossMod — D011, D012, D013 | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Dawntrail/Dungeon/D01Ihuykatumu | 2027-01-01 | branche principale | Code d'un module tiers : n'a servi qu'à des mesures (centre et taille des salles, place de la tornade) |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, ContentTodo, InstanceContentTextData, DawnContent, TerritoryType, Map, MapMarker, ParamGrow, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | version de données a6763f1ad063eb10 | Noms officiels, objectifs, Renforts, formes et durées des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/y6d1/01 , `/02` | 2027-01-01 | même version | Les deux cartes, 2048 × 2048 |

Illisible : Gamer Escape (403). Vidéo liée par CGW non regardée.

Indépendance : CGW, Thonky, Icy Veins, Prima Games, Game8 et le blog japonais ont des textes rédigés séparément. Leur accord vaut recoupement.

## ihuykatumu-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Ihuykatumu | La Remontée de l'Ihuykatumu | ContentFinderCondition 826 |
| For All Turali | Pour le bien de tous | Quest 70415 (non nommée dans la fiche) |
| — | Cours inférieur de l'Ihuykatumu | PlaceName 4900 (carte `y6d1/01`) |
| — | Cours moyen de l'Ihuykatumu | PlaceName 4901 (carte `y6d1/02`) |
| Arrive at the punutiy pool | Atteindre le bassin aux punutiy | InstanceContentTextData 38400 (objectif 1) |
| Clear the punutiy pool | Franchir le bassin aux punutiy | 38401 (objectif 2) |
| Arrive at Drowsie's grotto | Atteindre la Caverne assoupie | 38402 (objectif 3) |
| Clear Drowsie's grotto | Franchir la Caverne assoupie | 38403 (objectif 4) |
| Arrive at Breathcatch | Atteindre le Cœur de la Selve | 38404 (objectif 5) |
| Defeat Apollyon | Vaincre l'apollyon | 38405 (objectif 6) |
| prime punutiy | punutiy alpha | BNpcName 12723 |
| Drowsie | Somnolent | BNpcName 12716 |
| Apollyon | apollyon (« Apollyon » dans la Base de données d'Éorzéa) | BNpcName 12711 |
| prodigious / petit punutiy, punutiy | gros / petit punutiy, punutiy | BNpcName 12724, 12726, 12725 |
| Ihuykatumu flytrap | piège-mouche de l'Ihuykatumu | BNpcName 12727 |
| Ihuykatumu ivy | lierre de l'Ihuykatumu | BNpcName 12721 |
| mimiclot | caillot mimique | BNpcName 12720 |
| Ihuykatumu treant | tréant de l'Ihuykatumu | BNpcName 12722, 12772 |
| Ihuykatumu widowmaker | endeuilleur de l'Ihuykatumu | BNpcName 12769 |
| Ihuykatumu puma, maip, wivre | puma, maip, wivre de l'Ihuykatumu | BNpcName 12774, 12775, 12768 |
| Punutiy Press | Aplatissement punutiy | Action 36492 (rayon 60, 5 s) |
| Hydrowave | Hydro-vague | Action 36493 (cône de rayon 60, 4 s, `gl_fan030` : 30°) ; 36509, 36512 (celle d'un petit, cône) |
| Resurface | Turbinage | Action 36494 (cône, 5 s, `gl_fan060` : 60°), 36495 (7 s) |
| Bury | Impact | Action 36497 à 36504 (cercles de rayon 12, 8, 4, 6 ; rectangles 25 × 6 et 35 × 10 ; 4 s) |
| Decay | Décomposition | Action 36505 (anneau de rayon 40, 7 s ; `er_sircle_4006` : trou de rayon 6) |
| Song of the Punutiy | Appel punutiy | Action 36506 (5 s) |
| Punutiy Flop | Bond punutiy | Action 36508 (cercle de rayon 14, 8 s), 36513 (rayon 6, 8 s) |
| Shore Shaker | Secousse côtière | Action 36515 (cercle de rayon 10, 5 s), 36516 (anneau 10 à 20, 7 s), 36517 (anneau 20 à 30, 9 s) |
| Uppercut | Uppercut | Action 39132 (une cible, 5 s) |
| Sow | Semence | Action 36476 (3 s) |
| Drowsy Dance | Danse de Somnolent | Action 36477 (3,5 s) |
| Wallop | Rossée | Action 36479 (rectangle 40 × 10, 7 s), 36482 (40 × 16, 7 s) |
| Sneeze | Éternuement | Action 36475 (cône, 5 s, `gl_fan150` : 150°) |
| Spit | Crachat morbide | Action 36483 (5 s) |
| Flagrant Spread | Dispersion fragrante | Action 36485 (cercle de rayon 6 dessiné au sol), 36522 (rayon 6, sans dessin), 38658 |
| Razor Zephyr | Vent tranchant | Action 36340 (rectangle 50 × 12, 4 s) |
| Blade | Ravisseuse | Action 36347 (une cible, 4,5 s), 36356 et 36357 (cercle de rayon 6, 5 s) |
| High Wind | Grands vents | Action 36341 (rayon 60, 5 s) |
| Swarming Locust | Nuée de locustes | Action 36343 (3 s) |
| Blades of Famine | Lames locustes | Action 36345 (2,2 s), 36346 (rectangle 50 × 12, 3 s) |
| Levinsickle | Faucilles foudroyantes | Action 36348, 36350 (cercle de rayon 4, 5 s) ; 36349, « Furie de faucilles foudroyantes » |
| Wing of Lightning | Décharge en éventail | Action 36351 (cône de rayon 40, 8 s) |
| Thunder III | Méga Foudre | Action 36352, 36353 (cercle de rayon 6, 5 s) |
| Wind Sickle | Faucilles foudroyantes | Action 36358 (anneau, 4 s ; `gl_sircle_6005` : trou de rayon 5) |
| Razor Storm | Vent tranchant massif | Action 36355 (rectangle 40 × 40, 5 s) |
| Windwhistle | Appel du vent | Action 36359 (4 s) |
| Cutting Wind | Lame du vent | Action 36360 (rectangle, largeur 8) |
| Biting Wind | Tornade | Action 36761 |
| Arboreal Storm | Tempête arboricole | Action 39762 (cercle de rayon 6, 4 s ; rattachée au tréant d'après Icy Veins) |
| Gnaw | Grignotement | Action, plusieurs lignes de même nom |
| Vulnerability Up, Heavy, Windburn | Vulnérabilité augmentée, Pesanteur, Brûlure du vent | Status, plusieurs lignes de même nom |
| Rampart, Swiftcast | Rempart, Magie prompte | Action 7531, 7561 (actions de rôle) |

Écarts entre le français et l'anglais `[O]` : la salle du deuxième boss porte son nom en anglais (*Drowsie's grotto*) et pas en français (« la Caverne assoupie »). En français, deux attaques différentes du dernier boss s'appellent « Faucilles foudroyantes » (*Levinsickle* et *Wind Sickle*) : la fiche ne nomme ainsi que la première. Aucun boss n'est masqué par « ??? ».

Lecture des feuilles : `CastType` 2 = cercle, 10 = anneau, 12 = rectangle, 13 = cône ; `EffectRange` = rayon ou longueur ; `XAxisModifier` = largeur ; `Cast100ms` ; `Omen.Path` = dessin au sol.

Cartes `[O]` (XIVAPI Map 897 et 898), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. `y6d1/01` ne montre que le pont du bateau. Repères de `y6d1/02` (MapMarker 598), en % : Koza'uyuy (45.1, 27.7), Grotte de l'Automne (65.6, 36.6), Kozaligaka (49.7, 67.6), et avec une icône Bassin aux punutiy (49.1, 32.0), Caverne assoupie (53.5, 46.6), Cœur de la Selve (35.0, 67.3).

## ihuykatumu-normal

La Remontée de l'Ihuykatumu, mission 826 : niveau 91, synchronisé à 92, niveau d'objet moyen 630 ou plus, 4 joueurs (1 tank, 1 soigneur, 2 DPS), 90 minutes `[O]`.

- Plafond d'équipement : `ItemLevelSync` vaut 0 pour la mission ; le plafond est celui du niveau 92, 660 (ParamGrow 91 et 92, `ItemLevelSync`) `[O]`.
- Ouvert pendant la quête d'épopée « Pour le bien de tous » (*For All Turali*, Quest 70415), niveau 91 `[V]` (CGW, Thonky, Icy Veins, Game8).
- Entrée : Tuliyollal, vers 16.7, 14.1 `[R]` (CGW). Ni la quête ni l'entrée ne sont nommées dans la fiche.
- Renforts `[V]` (CGW « duty support » ; blog japonais ; DawnContent 24 pointe sur la mission 826). Adjuration `[O]` (notes 7.58, qui citent ce donjon). Mode exploration `[O]` (`AllowExplorerMode`).
- En Renforts ou en Adjuration, un K.O. contre un boss donne à l'essai suivant « Volonté inébranlable », un degré par K.O. (5 au plus), chaque degré évitant un K.O. `[O]` (notes 7.4).
- Mission aléatoire « gain de niveaux » `[O]` (`LevelingRoulette`).
- Après un échec contre un boss, un raccourci au début du donjon ramène à sa salle `[O]` (notes 7.0).
- Récompenses : équipement « fluviatile » de niveau d'objet 650 `[O]` (Base de données d'Éorzéa).
- Trois boss : punutiy alpha, Somnolent, Apollyon `[O]` (Base de données d'Éorzéa, objectifs).

Parcours (carte `y6d1/02`) :

- Départ sur le pont d'un bateau. Les ennemis montent à bord, à l'avant, par groupes ; le suivant n'arrive que quand le précédent est vaincu `[V]` (Icy Veins, blog japonais ; Prima Games : plusieurs vagues, dont deux wivres plus grosses).
- Bateau arrêté : descendre du côté est `[V]` (Thonky ; carte ; cartes annotées du blog japonais). Chemin unique jusqu'au premier boss, puis grotte, deuxième boss, extérieur et dernier boss `[O]` (carte). Le blog japonais marque le départ à l'ouest et les trois salles aux mêmes places.
- Entre les deux premiers boss : le tréant lance Tempête arboricole au sol ; l'endeuilleur mord le tank très fort, sans zone dessinée ; après deux groupes, une échelle, puis deux groupes, dont un avec deux endeuilleurs et un avec des caillots mimiques et leur Dispersion fragrante `[R]` (Icy Veins).
- Échelle : il suffit de se placer devant, dans le cercle lumineux `[V]` (Thonky, Game8).
- Quatre caillots du chemin prennent l'apparence des membres du groupe `[R]` (blog japonais).
- Avant le dernier boss : le maip et le puma frappent un cône devant eux ; le reste n'est pas dangereux `[R]` (Icy Veins).
- Coffres d'après CGW : (13.3, 9.0), (14.4, 11.8), (10.5, 12.4), (8.4, 16.2) `[R]`. Non repris.

Salles des boss : repères à icône de la carte `[O]`, aux mêmes places que les centres de BossMod convertis (49.1, 32.1 ; 53.5, 46.6 ; 35.3, 67.3). Première salle carrée, côté ≈ 3,8 % (demi-côté 19,5 unités) ; deux suivantes rondes, rayon ≈ 1,95 % (20 unités).

Commun aux trois combats : chaque erreur donne Vulnérabilité augmentée une minute, cumulable `[R]` (CGW).

Punutiy alpha :

- Aplatissement punutiy (*Punutiy Press*) : dégâts sur tous `[V]` (CGW, Thonky, Icy Veins, Prima Games, blog japonais).
- Hydro-vague (*Hydrowave*) : cône vers un joueur au hasard `[V]` (CGW, Thonky, Icy Veins, blog japonais ; données : 30°).
- Turbinage (*Resurface*) : le boss va au bord, dans l'eau, et aspire dans un grand cône ; la zone reste quelques secondes `[V]` (CGW, Icy Veins, blog japonais, Laughica ; données : 60°). Bord ouest `[R]` (CGW). Pesanteur si l'on y est `[R]` (CGW).
- Il recrache pierres et troncs : beaucoup de cercles et de bandes, qui frappent dans l'ordre où ils apparaissent `[V]` (Prima Games, blog japonais ; CGW, Thonky, Icy Veins, Game8 pour les zones). Joueurs à sorts : garder une action qui rend le sort instantané `[R]` (Game8).
- Un piège-mouche apparaît et lance Décomposition (*Decay*) : tout sauf un petit cercle autour de lui `[V]` (Thonky, Game8, Prima Games, blog japonais). Il reste parfois une bande à ce moment ; on a juste le temps de bouger quand elle disparaît `[R]` (blog japonais). Hydro-vague suit aussitôt `[V]` (CGW, blog japonais).
- Appel punutiy (*Song of the Punutiy*) : quatre punutiy, un lié à chaque joueur ; deux grands cercles, un petit, un cône ; s'écarter `[V]` (CGW, Thonky, Game8, blog japonais). Chacun dans un coin de la salle `[R]` (Laughica ; schéma du blog japonais). Écart : Icy Veins donne toujours le cône au tank, depuis le boss ; Game8 conseille au tank et au corps à corps de rester près du boss : non repris. Cône dirigé vers l'extérieur `[R]` (blog japonais). Les punutiy deviennent ensuite attaquables : les vaincre d'abord `[V]` (CGW, Thonky, Icy Veins, blog japonais).
- Secousse côtière (*Shore Shaker*) : cercle autour du boss, puis deux anneaux de plus en plus grands ; attendre juste hors du cercle et y entrer dès qu'il a frappé `[V]` (Thonky, blog japonais, CGW, Laughica).

Somnolent :

- Dort jusqu'à ce qu'on l'attaque `[R]` (CGW).
- Uppercut : gros coup sur le tank `[V]` (CGW, Thonky, Icy Veins, blog japonais). Prima Games parle d'un cône : contredit par les données (une cible).
- Semence puis Danse de Somnolent (*Sow*, *Drowsy Dance*) : quatre cercles au sol, d'où sortent quatre lianes ; chacune a au sol un repère qui montre sa direction et frappe une bande devant elle (Rossée, *Wallop*) `[V]` (CGW, Thonky, Icy Veins, Game8, blog japonais). La bande s'affiche tard `[R]` (CGW).
- Il danse encore : les lianes grandissent et frappent une seconde fois, plus large `[V]` (CGW, Thonky, Game8, blog japonais ; données : largeur 10 puis 16). Elles peuvent se tourner autrement `[V]` (CGW, Thonky).
- Éternuement (*Sneeze*) : cône très large, juste après les lianes `[V]` (Game8, blog japonais, Prima Games, CGW ; données : 150°). Vers un joueur `[R]` (blog japonais). Passer derrière `[R]` (Laughica), ce que la forme confirme.
- Crachat morbide (*Spit*) : des caillots (dix d'après le blog japonais) deviennent des ennemis à vaincre ; cercles au sol et cercle sur un joueur, Dispersion fragrante `[V]` (CGW, Thonky, Icy Veins, Laughica). Attaques de zone ; laisser le tank les attirer `[R]` (Game8).

Apollyon (nom masqué dans la fiche) :

- Vent tranchant (*Razor Zephyr*) : large bande vers un joueur `[V]` (CGW, Thonky, Icy Veins, blog japonais). Ravisseuse (*Blade*) : gros coup sur le tank `[V]` (les mêmes).
- Des bêtes arrivent ; Grands vents (*High Wind*) blesse tout le groupe et les tue ; le boss les mange et devient plus fort `[V]` (CGW, Thonky, Icy Veins, Laughica). On ne peut pas les cibler `[V]` (CGW, Thonky).
- Nuée de locustes (*Swarming Locust*) : trois bonds le long du bord, puis quatre bandes à la fois depuis le dernier point, Lames locustes (*Blades of Famine*) ; deux endroits sûrs ; l'ensemble se répète `[V]` (CGW, blog japonais ; Icy Veins, Game8, Laughica). S'éloigner de son point d'arrivée, l'attaque est rapide `[R]` (Game8 ; Prima Games pour la rapidité). L'angle exact des bandes n'est donné par aucune source.
- Faucilles foudroyantes (*Levinsickle*) : quatre cercles, dont deux restent ; de chacun partent quatre cônes, puis quatre autres dans les espaces ; attendre dans un espace libre puis entrer là où les premiers ont frappé `[V]` (CGW, Thonky, Game8, blog japonais). Rester près d'un des deux cercles `[R]` (Game8). Le schéma suit celui du blog japonais ; la disposition varie `[R]`.
- Méga Foudre (*Thunder III*) : un cercle sur chaque joueur, s'écarter `[V]` (CGW, Laughica, blog japonais). Attendre la fin des cônes `[R]` (blog japonais).
- Des vers des sables arrivent, Grands vents les tue, il les mange `[V]` (CGW, Thonky, Laughica, Icy Veins).
- Ravisseuse renforcée : cercle autour du tank, qui reçoit Brûlure du vent, puis tout devient dangereux sauf un petit cercle centré sur lui ; se tenir juste dehors puis entrer `[V]` (Thonky, CGW, Laughica, Game8, Icy Veins, blog japonais).
- Vent tranchant massif (*Razor Storm*) : il saute au bord et frappe toute la salle devant lui ; courir jusqu'à lui, puis derrière `[V]` (Thonky, Game8, CGW, Laughica, blog japonais ; données : 40 × 40).
- Appel du vent (*Windwhistle*) : une tornade se déplace et lance trois fois huit bandes en étoile ; se placer entre les branches ; la toucher blesse et repousse `[V]` pour l'étoile (CGW, Thonky, Game8, blog japonais) et pour le recul au contact (CGW, Icy Veins). Le dessin se voit faiblement à l'avance `[V]` (Game8, blog japonais). Pendant ce temps : Vent tranchant, puis Méga Foudre `[V]` (CGW, blog japonais). Ordre complet : étoile, Vent tranchant, étoile, étoile, Méga Foudre `[R]` (blog japonais). On survit à une ou deux branches `[R]` (Laughica), mais chacune augmente les dégâts suivants `[V]` (CGW, Laughica).
