# Sources — fiche d'instance : La Tour de Cristal - Dédale antique (raid en alliance)

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Aucune refonte trouvée pour ce raid : les résumés de patch du Console Games Wiki (CGW) lus (2.2 à 2.5, 3.0, 3.1, 4.0, 4.1, 4.4, 5.0, 5.3, 6.0 à 6.5, 7.0 à 7.5) ne citent aucune retouche de ses combats ; le territoire du raid s'appelle toujours `l1r1` dans les données du jeu (un combat refait porte un nom en `_re`) et ses attaques sont dans la série d'origine de la feuille Action (1730 à 1756) `[O]`. C'est une absence de mention, pas une confirmation écrite ; les notes officielles de patch n'ont pas été relues une à une. Ce qui a changé autour du raid : limite d'un butin par semaine levée au patch 2.2 `[V]` (CGW, FFXIV Info) ; inscription à 24 en alliance déjà formée depuis le patch 2.35 `[R]` (Millenium) ; quête « L'héritage d'Allag » allégée au patch 4.4 `[R]` (CGW) ; série rendue obligatoire pour l'épopée au patch 5.3 `[R]` (CGW) ; restrictions de niveau d'objet sur la mission aléatoire des raids en alliance au patch 6.5 `[R]` (CGW).

Prima Games (2014) et le texte de FFXIV Info appellent le dernier boss « Acheron » : c'est Phlegethon (Phlégéthon), son nom actuel dans les données du jeu `[O]`.

Composition des équipes : les guides de 2014 (Prima Games, FFXIV Info, Millenium) décrivent deux tanks par équipe (un tank principal et un second, « un tank par tour » contre le béhémoth roi) ; le jeu donne aujourd'hui 1 tank, 2 soigneurs et 5 DPS par équipe `[O]` (Lodestone FR). Le patch de ce changement n'a pas été cherché `[?]`. Tout ce que ces guides confient au « second tank » d'une équipe revient aujourd'hui aux tanks des autres équipes ou aux DPS ; la fiche ne reprend pas « un tank par tour ».

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — The Labyrinth of the Ancients | https://ffxiv.consolegameswiki.com/wiki/The_Labyrinth_of_the_Ancients (lu en texte brut, `action=raw`) | 2026-12-31 | 2.1 (infobox), stratégie non datée mais tenue à jour (cite le job *Beastmaster*, récent) | Objectifs, ennemis, les sept rencontres, répartition A, B, C, entrée |
| CGW — pages des boss | `…/Bone_Dragon`, `…/Thanatos`, `…/King_Behemoth`, `…/Phlegethon` (`action=raw`) | 2026-12-31 | 2.1 | Fiches sans stratégie ; seule coordonnée : béhémoth roi (9.0, 3.6) |
| CGW — quêtes | `…/Legacy_of_Allag`, `…/Sanding_It_Down`, `…/A_Performance_for_the_Ages`, `…/Labyrinth_of_the_Ancients` (`action=raw`) | 2026-12-31 | 2.1, retouche 4.4 | Chaîne de déblocage, étapes, PNJ, conseils aux débutants |
| CGW — Crystal Tower | `…/Crystal_Tower` (`action=raw`) | 2026-12-31 | 2.1 à 6.5 | Série obligatoire depuis 5.3 ; pas de synchro de niveau d'objet ; donne un niveau d'objet 55, contre 50 dans le jeu (écarté) |
| CGW — résumés de patch | `…/Patch_2.2` à `…/Patch_7.5` (24 pages, `action=raw`) | 2026-12-31 | 2.2 à 7.5 | Aucune retouche des combats du raid |
| Gamer Escape — Labyrinth of the Ancients | https://ffxiv.gamerescape.com/wiki/Labyrinth_of_the_Ancients (`action=raw`) | 2026-12-31 | 2.1 (infobox), stratégie non datée | Tableaux des attaques des quatre boss, salles intermédiaires, répartition par points cardinaux |
| Thonky — The Labyrinth of the Ancients, Alliance Raid Guide | https://thonky.com/final-fantasy-xiv/duties/the-labyrinth-of-the-ancients | 2026-12-31 | page mise à jour le 2026-05-01 | Chemin (gauche, droite, milieu, raccourci), consignes courtes par rencontre, noms des attaques de Phlégéthon |
| FFXIV Info — Crystal Tower: Labyrinth of the Ancients Raid | https://www.ffxivinfo.com/?p=2600 | 2026-12-31 | publié le 2021-03-27, texte écrit pour 2.x | Six rencontres, ordre de priorité des cibles |
| Prima Games — How to Beat the Crystal Tower | https://primagames.com/tips/final-fantasy-14-realm-reborn-how-beat-crystal-tower | 2026-12-31 | publié le 2014-01-20 (2.1) | Stratégie d'époque, rencontre par rencontre |
| Millenium — Final Fantasy XIV : Le Dédale antique | https://www.millenium.org/guide/167843.html (huit pages, `?page=2` à `?page=8`) | 2026-12-31 | publié le 2014-08-26 (2.35) | Seul guide en français lu ; texte extrait sans les noms en lien (lacunes) |
| Lodestone FR — Base de données d'Éorzéa, La Tour de Cristal - Dédale antique | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/d9f4e986d0e/ | 2026-12-31 | 7.58 | Niveau, niveau d'objet, composition des équipes, temps limite |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, TerritoryType, Quest, Action, Status, BNpcName, ENpcResident, PlaceName, Map, MapMarker (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… , cartes : https://v2.xivapi.com/api/asset/map/l1r1/01 et `/02` | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français, objectifs, prérequis des quêtes, cartes et repères |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Mission 92, quêtes 67245, 66736, 66737, 66738 |

Illisibles ou sans page : Eorzean Tavern, FFXIV Guild (404 aux adresses essayées), Icy Veins. Les trois vidéos liées par CGW n'ont pas été regardées. La carte annotée de FFXIV Info (image) n'a pas été lue. Les pages `…pages.dev` et autres copies automatiques trouvées par la recherche ont été écartées.

Indépendance : CGW, Gamer Escape, Thonky, Prima Games et Millenium sont des textes distincts. FFXIV Info suit la même trame que Prima Games (même vocabulaire, même « Acheron ») : comptée avec elle pour une seule source.

## dedale-antique-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Labyrinth of the Ancients | la Tour de Cristal - Dédale antique | ContentFinderCondition 92 |
| Legacy of Allag | L'héritage d'Allag | Quest 67245 |
| Sanding It Down | Du sable ou rien | Quest 66736 |
| A Performance for the Ages | La chasse au sable | Quest 66737 |
| Labyrinth of the Ancients | Le Dédale antique | Quest 66738 |
| The Ultimate Weapon | L'ultime passe d'armes | Quest 70058 |
| outlandish man | homme étrangement vêtu | ENpcResident 1007753 |
| Rammbroes, G'raha Tia | (mêmes noms) | ENpcResident 1006725, 1007763 |
| Mor Dhona | Mor Dhona | PlaceName 26 |
| Saint Coinach's Find | Trouvaille de Saint-Coinach | PlaceName 416 |
| Labyrinth of the Ancients | Dédale antique | PlaceName 478 |
| (premier étage) | Premier niveau du Dédale | Map 71 (`l1r1/01`) |
| (second étage) | Deuxième niveau du Dédale | Map 135 (`l1r1/02`) |
| The Crossroads | Croisée des chemins | MapMarker 110.0 |
| Path of Decay, Path of Vice, Path of Redemption | Chemin de la Purulence, Chemin du Vice, Chemin de l'Expiation | MapMarker 110.1 à 110.3 |
| Pools of Folly, Pools of Demise, Pools of Oblivion | Cloaque de la Folie, Cloaque des Défunts, Cloaque des Oubliés | PlaceName 864, 862, 883 |
| Hall of the Tainted | Hall du Putride | MapMarker 110.7 |
| Walk of Lament | Couloir des Lamentations | PlaceName 866 |
| Hall of the Deviant | Hall de la Décadente | MapMarker 110.9 |
| Walk of Fire | Couloir des Flammes | PlaceName 868 |
| Hall of the Savage | Hall du Sauvage | MapMarker 110.11 |
| Walk of Ascension | Couloir de L'Ascension | MapMarker 111.0 |
| Hall of the Inexorable | Hall du Valeureux | MapMarker 111.1 |
| bone dragon | calcidragon | BNpcName 706 |
| platinal | Platinal | BNpcName 707 |
| rotting eye | œil putrescent | BNpcName 913 |
| Atomos | atomos | BNpcName 1872 |
| Thanatos | Thanatos | BNpcName 710 |
| magic pot | pot magique | BNpcName 712 |
| sandman | sablom | BNpcName 2000 |
| nemesis | Nemesis | BNpcName 711 |
| vassago | vassago | BNpcName 1876 |
| Allagan bomb, Allagan balloon, Allagan napalm | bombo allagois, ballon allagois, napalmo allagois | BNpcName 1873, 1874, 1875 |
| king behemoth | béhémoth roi | BNpcName 727 |
| Puroboros | Puroboros | BNpcName 728 |
| iron giant | géant d'acier | BNpcName 730 |
| comet | comète | BNpcName 731 |
| Phlegethon | Phlégéthon | BNpcName 732 |
| iron claws | griffe de fer | BNpcName 733 |
| Valefor | Valefor | BNpcName 820 |
| Astral Realignment | Alignement astral | Status 398 |
| Trounce | Écrabouillement | Action 1755 |
| Ecliptic Meteor | Météore écliptique | Action 1756 |
| Ancient Flare | Brasier ancien | Action 1730, 1731 |
| Vacuum Slash | Tranchant du vide | Action 1733, 1736 |
| Megiddo Flame | Flamme de Megiddo | Action 1735, 1741 à 1744 |
| Abyssal Slash | Tranchant abyssal | Action 1734, 1737 à 1740 |

Le « géant d'acier » est la ligne 730, voisine des autres ennemis du raid (727 à 733) ; une autre ligne « iron giant » (5636, « géant de fer ») appartient à un autre contenu. Les lignes Action retenues sont celles de la série du raid (1730 à 1756) ; d'autres attaques du même nom existent ailleurs.

Objectifs de la mission, dans l'ordre (InstanceContentTextData 4700 à 4707) `[O]` : Activer le téléporteur allagois ; Franchir le cloaque des Oubliés ; Vaincre le calcidragon ; Franchir le couloir des Lamentations ; Vaincre Thanatos ; Franchir le couloir des Flammes ; Vaincre le béhémoth roi ; Vaincre Phlégéthon. Aucun nom de boss n'est masqué. La ligne 4708 est le cri du béhémoth roi : « GRRRAAAAGRRH ! » (*Grrraaaaaarrrghhh!*).

## dedale-antique-mission

- Mission 92 : raid (ContentType « Raids »), niveau 50, niveau d'objet moyen 50 au moins, pas de synchronisation de niveau d'objet (`ItemLevelSync` 0), dans la mission aléatoire des raids en alliance, temps limite 120 minutes `[O]` (XIVAPI ; Lodestone FR).
- Trois équipes de 8 : 1 tank, 2 soigneurs, 5 DPS chacune `[O]` (Lodestone FR) ; `[V]` avec Gamer Escape (3 tanks, 6 soigneurs, 15 DPS). Une alliance de 24 déjà formée peut s'inscrire d'un bloc `[O]`.
- Pas de Renforts : la feuille DawnContent n'a pas de ligne pour la mission 92 `[O]`.
- Une seule version : aucune autre mission du même nom dans ContentFinderCondition `[O]`. Clé de difficulté de la fiche : `normal`.
- Faute de synchronisation du niveau d'objet, le raid se termine aujourd'hui très vite et plusieurs mécaniques sont ignorées ou n'ont pas le temps d'arriver ; CGW précise que son guide décrit aussi ce qu'on ne voit qu'avec l'option de niveau d'objet minimal `[R]` (CGW, pages du raid et de la série ; Gamer Escape note de même que les explosions des Platinals se survivent et que les phases arrivent très vite).
- La lettre de son équipe (A, B ou C) se lit au-dessus de la liste d'équipe `[V]` (Thonky : au-dessus de la liste ; CGW, légende d'image : « sur la liste d'équipe »).
- Au départ, l'équipe A apparaît à gauche, B au milieu, C à droite `[R]` (Millenium, 2014).
- Chaque équipe a son propre coffre après chaque boss ; on ne peut pas ouvrir celui d'une autre équipe `[R]` (CGW).
- Conseil aux tanks débutants : une équipe n'a qu'un tank, chaque tank garde sa posture de tank active ; les équipes sont parfois séparées sur des chemins ou des ennemis différents `[R]` (CGW, quête « Labyrinth of the Ancients »).

## dedale-antique-deblocage

- « L'héritage d'Allag » (Quest 67245) : niveau 50, catégorie « Tour de Cristal », à Mor Dhona, donnée par l'homme étrangement vêtu ; prérequis : « L'ultime passe d'armes » (Quest 70058) `[O]`. CGW donne la même quête, le même PNJ, Mor Dhona (X:21.8 Y:8.1) et le même prérequis : `[V]`.
- Une ancienne ligne du même nom (Quest 66735, sans catégorie de journal) est verrouillée par la 67245 (`QuestLock`) : c'est la version retirée, à ne pas utiliser `[O]`.
- Suite, chacune demandant la précédente `[O]` : « Du sable ou rien » (66736, Rammbroes, Mor Dhona) → « La chasse au sable » (66737, Rammbroes) → « Le Dédale antique » (66738, G'raha Tia). CGW donne le même ordre : `[V]`.
- C'est « Le Dédale antique » qui ouvre le raid `[V]` (CGW, infobox de la quête et du raid ; Gamer Escape ; Thonky ; FFXIV Info). La quête demande d'aller à la porte au sud-est de la Trouvaille de Saint-Coinach, de faire le raid, puis de parler à G'raha Tia `[R]` (CGW).
- Contenu des trois premières quêtes : aller chercher des cristaux puis des sables dans plusieurs régions (quelques ennemis à battre seul, un PNJ à secourir) ; depuis le patch 4.4, « L'héritage d'Allag » ne demande plus d'aléas (FATE) `[R]` (CGW).
- Entrée du raid : Mor Dhona (X:35.7 Y:20.0) `[R]` (CGW, infobox). On s'y inscrit par l'Outil de mission `[R]`.
- Depuis le patch 5.3, la série de la Tour de Cristal (ses trois raids) est demandée par l'épopée pour aller au-delà des quêtes du patch 2.55 `[R]` (CGW, page de la série).
- FFXIV Info ajoute « Hullbreaker Isle » (l'Île de Crèvecarène) parmi les prérequis : les données du jeu ne le confirment pas (seul prérequis de la 67245 : la 70058) ; écarté.

## dedale-antique-trajet

Lecture des deux cartes du jeu (`l1r1/01` et `l1r1/02`, 2048 × 2048, SizeFactor 200) et de leurs repères (MapMarker 110 et 111) `[O]` pour les noms ; positions du tracé posées à l'œil `[?]`.

- Carte 1, Premier niveau : l'entrée est au sud ; un couloir monte vers la Croisée des chemins (39 %, 77 % de l'image), d'où partent trois chemins : ouest (Chemin de la Purulence : les trois Cloaques puis le Hall du Putride, rond, au bout nord), est (Chemin du Vice : Couloir des Lamentations, trois couloirs parallèles, puis le Hall de la Décadente) et nord (Chemin de l'Expiation : Couloir des Flammes, grande salle ronde, puis le Hall du Sauvage, rond avec quatre excroissances aux coins).
- Carte 2, Deuxième niveau : le Couloir de L'Ascension, à l'emplacement de la Croisée des chemins, mène au Hall du Valeureux, salle ronde juste au nord.
- Ordre et chemins `[V]` : on prend d'abord le chemin de gauche jusqu'au calcidragon, puis celui de droite jusqu'à Thanatos, puis celui du milieu jusqu'au béhémoth roi (CGW : « left path », « right path », « center path from the entrance » ; Thonky, même ordre). Après chaque boss, un raccourci ramène à l'entrée `[V]` (Thonky ; Millenium). La salle de Phlégéthon s'ouvre une fois les trois autres boss vaincus `[R]` (CGW) ; on y va par le raccourci puis le chemin du milieu `[R]` (Thonky).
- Rattachement des boss aux salles : l'ordre des objectifs du jeu (Cloaque des Oubliés puis calcidragon ; couloir des Lamentations puis Thanatos ; couloir des Flammes puis béhémoth roi) et les chemins gauche, droite, milieu des guides désignent le Hall du Putride (calcidragon), le Hall de la Décadente (Thanatos) et le Hall du Sauvage (béhémoth roi). La coordonnée CGW du béhémoth roi (9.0, 3.6) tombe dans le Hall du Sauvage (39,1 %, 12,7 % de l'image) : `[V]` pour celui-ci. Le Hall du Valeureux pour Phlégéthon est une déduction (seule salle du second niveau, dernier objectif) `[?]`.
- Gauche et droite se lisent dans le sens de la marche : à la Croisée des chemins, en venant du sud, la gauche est l'ouest de la carte. Dans le Couloir des Lamentations, où l'on avance vers l'est, le couloir de gauche est celui du nord de la carte `[?]` (déduction, aucune source ne donne de point cardinal).
- Les sauts du tracé (du fond d'une salle de boss à l'entrée) figurent le raccourci, pas un couloir.

## dedale-antique-cloaques

Les salles d'ennemis avant le calcidragon (Cloaque de la Folie, des Défunts, des Oubliés).

- Le sol se remplit de poison par moments ; des dalles vertes surélevées restent hors du poison : s'y tenir `[V]` (CGW ; Thonky ; Prima ; Millenium). Le poison inflige des dégâts continus à qui reste dedans `[R]` (Thonky).
- Les Valefors frappent en cône devant et derrière eux : la queue (grand cône arrière annoncé) et un cône avant sans annonce `[V]` (CGW ; Prima ; Millenium). Le tank les tient tournés de façon à n'avoir personne devant ni derrière.
- Les Dira frappent en cône devant eux sans annonce ; les grands démons repoussent leur cible `[R]` (CGW). Non repris dans la fiche.
- Répartition d'époque : l'équipe A prend le Valefor de gauche, C le second, B les autres ennemis du milieu `[R]` (Millenium, 2014).

## dedale-antique-calcidragon

- Le calcidragon doit être vaincu trois fois : il se relève deux fois avec toute sa vie `[V]` (CGW ; FFXIV Info/Prima ; Millenium ; Gamer Escape).
- Même sol que les Cloaques : dalles surélevées, poison par moments `[V]` (CGW ; Thonky ; Gamer Escape).
- Des squelettes, les Platinals, apparaissent pendant les deux premières vies : il faut les tuer, et loin les uns des autres `[V]` (CGW ; Gamer Escape ; Prima ; Millenium). Le dragon ne doit pas mourir avant eux `[V]` (Prima ; Gamer Escape). Les tanks les emmènent chacun au bout d'une rangée de dalles `[V]` (Prima ; Gamer Escape ; Millenium).
- Quand le dragon tombe, les Platinals se relèvent et marchent vers lui : chacun de ceux qui l'atteignent inflige de lourds dégâts à toute l'alliance ; deux Platinals morts trop près l'un de l'autre repartent trop vite pour être arrêtés `[V]` (CGW ; Gamer Escape ; Prima ; Millenium). Chiffres divergents (1000 selon CGW, environ 1500 selon FFXIV Info) : non repris.
- Troisième vie : des yeux putrescents remplacent les Platinals ; on les ignore et on finit le dragon, les tanks qui ne tiennent pas le boss les gardent sur eux `[V]` (CGW ; Gamer Escape ; FFXIV Info/Prima ; Millenium).
- Vague de ténèbres (*Dark Wave*) : zone autour du boss, à intervalles ; les joueurs à distance restent en retrait `[R]` (Gamer Escape seul ; le nom français est celui de la ligne Action 736, non rattachée au boss par les données : `[?]` pour le nom).
- Où tenir le dragon : au centre (serveurs japonais) ou au fond de la salle (Amérique du Nord, Europe) selon CGW ; au nord ou au centre selon Prima : pas de règle unique, suivre le tank qui tient le boss `[R]`.
- Avec l'équipement actuel, beaucoup de groupes laissent exploser les Platinals `[R]` (Gamer Escape).

## dedale-antique-lamentations

Le Couloir des Lamentations : trois atomos, un par équipe.

- Chaque équipe prend son couloir : A à gauche, B au milieu, C à droite `[V]` (CGW ; Gamer Escape ; Thonky). Ne pas franchir la ligne violette (CGW) ni entrer dans la zone de combat (Thonky) avant que toute l'alliance soit en place : le combat démarrerait et les retardataires seraient envoyés dans le couloir de gauche `[V]` pour l'attente, `[R]` pour la conséquence (CGW).
- Dans chaque couloir, une dalle près de l'entrée et un atomos au fond `[V]` (Prima ; Gamer Escape ; Millenium). Quatre joueurs au moins doivent se tenir sur la dalle : elle s'illumine et retire la protection de l'atomos d'une autre équipe `[V]` (CGW ; Gamer Escape ; Thonky ; Prima).
- Rester sur la dalle tant qu'elle brille : quand elle s'éteint, l'atomos qu'elle commandait est mort `[V]` (Gamer Escape ; Thonky ; Prima).
- Qui va sur la dalle : les deux soigneurs et deux DPS à distance selon Thonky, FFXIV Info/Prima et Gamer Escape `[V]` ; CGW propose plutôt les deux soigneurs, le tank et un DPS : divergence, la fiche retient la majorité et dit de suivre son équipe.
- L'atomos n'attaque pas et n'a pas besoin d'être tenu ; il fait apparaître sans cesse des ennemis (Valefors, Dira) que le tank prend et que l'on tue `[V]` (CGW ; FFXIV Info ; Gamer Escape). Les DPS qui ne sont pas sur la dalle frappent l'atomos `[V]` (CGW ; Gamer Escape ; Prima).
- Le tank tient ces ennemis à mi-chemin entre l'atomos et la dalle, de profil : ils frappent en cône devant ou derrière `[V]` (Gamer Escape ; Millenium).
- S'il manque du monde sur une dalle : des géants d'acier apparaissent et balaient l'alliance (CGW) ; un ennemi très puissant apparaît (Gamer Escape) `[V]` sur le fond, détails divergents.
- Si son atomos reste invulnérable, demander aux autres équipes de monter sur leur dalle `[R]` (Thonky).

## dedale-antique-thanatos

- Thanatos est fantomatique : on ne peut le blesser qu'avec l'effet Alignement astral (*Astral Realignment*) `[V]` (CGW ; Gamer Escape ; Thonky ; Prima). Description de l'effet dans le jeu : les dégâts infligés sont réduits de moitié, mais il devient possible d'attaquer les êtres fantomatiques `[O]` (Status 398).
- Trois pots magiques, amis, au bord de la salle, donnent cet effet à une équipe à la fois : A d'abord `[V]` (CGW ; Gamer Escape ; Millenium), puis B, puis C, et ainsi de suite `[R]` (Gamer Escape seul pour la suite de l'ordre). L'effet dure une minute `[V]` (Gamer Escape ; Prima) ; il passe à l'équipe suivante une dizaine de secondes avant la fin `[R]` (Gamer Escape).
- Avec l'effet : frapper Thanatos. Sans l'effet : tuer les ennemis qui apparaissent (sabloms, Nemesis) `[V]` (CGW ; Thonky ; Gamer Escape ; Prima).
- Les pots se soignent ; si les trois meurent, plus personne ne peut blesser le boss : échec `[V]` (CGW ; Gamer Escape ; FFXIV Info ; Thonky dit qu'un seul pot détruit suffit à priver tout le monde d'effet, FFXIV Info que l'équipe du pot mort ne peut plus blesser le boss : divergence, la fiche dit de n'en perdre aucun).
- Les sabloms avancent vers un pot et le frappent ; quand une ligne rouge relie des ennemis à un pot, Thanatos tire ce pot vers lui avec une chaîne et le tue s'il l'atteint : tuer ces ennemis tout de suite et soigner le pot, qui retourne alors à sa place `[V]` (CGW ; Gamer Escape ; FFXIV Info ; Thonky).
- Tank : celui qui a l'effet prend le boss ; quand l'effet passe à une autre équipe, son tank reprend le boss. Thanatos frappe en zone devant lui : le tourner dos au groupe et aux pots `[R]` (CGW ; Gamer Escape pour la relève avec Provocation).
- Ne pas engager le combat avant que l'équipe A soit là : certains de ses joueurs manqueraient le premier effet `[R]` (CGW).
- Place des pots et des équipes : A au sud-ouest, B au nord, C au sud-est (Gamer Escape) ; A à gauche, B au fond, C à droite (Millenium) `[V]` sur la répartition relative. Sur la carte du jeu, on entre par l'ouest : « au fond » est l'est. La place des pots dans les trois renfoncements de la salle (nord-ouest, est, sud-ouest de la carte) est une lecture de la carte `[?]`.
- Avec l'équipement actuel, le boss meurt d'ordinaire avant qu'il faille soigner les pots `[R]` (CGW).

## dedale-antique-flammes

Le Couloir des Flammes : trois vassagos et un bombo allagois au centre.

- Chaque équipe prend un vassago : A celui de gauche (sud-ouest), B celui du nord, C celui de droite (sud-est) `[V]` (CGW ; Gamer Escape ; Thonky).
- Ne pas attaquer le bombo allagois du centre tant que les trois vassagos vivent `[V]` (Gamer Escape ; Thonky ; Prima). On ne peut le blesser qu'ensuite selon CGW et FFXIV Info ; il explose s'il est trop frappé selon Gamer Escape : même consigne.
- Le bombo grossit et finit par exploser et mettre toute l'alliance K.-O. `[V]` (CGW ; Millenium). Pourquoi il grossit diverge : avec le temps (Millenium), quand un ballon atteint le centre (CGW).
- Tenir les vassagos éloignés les uns des autres et du centre `[V]` (Gamer Escape ; Thonky). Le tank se place devant le sien pour qu'il ne parte pas au centre `[R]` (CGW).
- Les vassagos frappent en cône devant eux sans annonce : seuls les tanks se tiennent devant `[R]` (CGW).
- Par deux fois, les vassagos lancent une grande zone qui laisse une flaque de lave : le tank déplace alors le sien, dans le sens des aiguilles d'une montre `[V]` pour la flaque et le déplacement (Gamer Escape ; FFXIV Info), `[R]` pour « deux fois » et pour le sens (Gamer Escape seul).
- Des ballons allagois et des napalmos allagois apparaissent : les tuer en priorité, napalmo d'abord, ballon ensuite, vassago en dernier `[V]` (CGW ; FFXIV Info/Prima). Ce qu'ils font diverge (ils gagnent le centre et font grossir ou exploser le bombo) ; la consigne est la même.
- Une fois les trois vassagos morts, tuer vite le bombo `[V]` (CGW ; Gamer Escape ; Thonky ; FFXIV Info).
- Un vassago dont la vie est très en dessous de celle du mieux portant devient invulnérable : extrêmement rare `[R]` (CGW).

## dedale-antique-behemoth

- Écrabouillement (*Trounce*) : un cône très long devant le boss ; on le tient au nord, tourné vers le mur `[R]` (Gamer Escape) ; `[V]` pour « au bord de la salle, dos au groupe » avec Millenium. Dans les données : cône de 100 de portée, 3 s d'incantation (Action 1755) `[O]`.
- Des géants d'acier apparaissent : les tanks qui ne tiennent pas le boss les prennent et les tiennent tournés loin des joueurs et des comètes (ils frappent en cône devant eux et abîment les comètes) `[V]` (CGW ; Gamer Escape ; Prima ; Millenium).
- Quatre tours aux coins de la salle (nord-ouest, nord-est, sud-ouest, sud-est) `[R]` (Gamer Escape). L'électricité du sol blesse tout le monde en continu ; un joueur par tour l'active quand elle s'allume (rouge) pour limiter ces dégâts `[V]` (Gamer Escape ; Prima ; Millenium ; CGW). Qui s'en charge diverge (un DPS à distance ou un soigneur selon CGW, un tank selon Prima et Millenium). Avec trois tanks dans l'alliance, « un tank par tour » n'est plus possible : la fiche retient CGW. En groupe ordinaire, cette mécanique peut être ignorée `[R]` (CGW).
- Des Puroboros (bombes) vont vers les tours et s'y font exploser : les tuer avant `[V]` (CGW ; Gamer Escape ; Prima ; Millenium).
- Comètes : quelques joueurs reçoivent une marque verte au-dessus de la tête ; une comète tombe sur eux et reste au sol. La poser à l'écart du boss, hors de son cercle de ciblage : une comète posée dedans ne protège pas `[V]` (CGW ; Gamer Escape ; Thonky ; Prima).
- Météore écliptique (*Ecliptic Meteor*) : le béhémoth se dresse sur ses pattes arrière et crie (« GRRRAAAAGRRH ! ») ; chacun doit avoir une comète entre lui et le boss, sinon K.-O. `[V]` (CGW ; Gamer Escape ; Thonky ; Prima ; Millenium). L'attaque détruit les comètes `[R]` (Gamer Escape). Dans les données : 10 s d'incantation (Action 1756) `[O]`.
- Où poser la comète diverge : loin du centre et pas sous le boss (Gamer Escape), au bord du cercle central (Prima), dans la zone centrale (Millenium) ; tous s'accordent sur « pas sous le béhémoth ». Une fois tombée, s'en écarter `[R]` (Prima).
- Priorités divergentes : les bombes avant les géants (FFXIV Info) ; les Puroboros moins importants que les géants (CGW). La fiche ne tranche pas.
- Si toutes les comètes sont détruites avant le Météore, c'est l'échec `[V]` (CGW ; FFXIV Info).
- Tornades au bord de la salle : ne pas rester dedans `[R]` (Gamer Escape).
- Les quatre excroissances aux coins du Hall du Sauvage, sur la carte, sont prises pour les quatre tours `[?]` (lecture de la carte, cohérente avec les points cardinaux de Gamer Escape).
- Avec l'équipement actuel, les comètes et le Météore arrivent très vite `[R]` (Gamer Escape).

## dedale-antique-phlegethon

- Trois dalles au bord de la salle, une par équipe : A à l'ouest, B au sud, C à l'est `[V]` (Gamer Escape ; Thonky ; CGW dit A à gauche, B au centre, C à droite). Chaque équipe repère la sienne avant le combat `[V]` (CGW ; Millenium). Pendant le combat, elles sont recouvertes de lave et se découvrent juste avant Brasier ancien `[V]` (Gamer Escape ; Millenium).
- Brasier ancien (*Ancient Flare*) : Phlégéthon va au centre et incante ; chaque équipe court sur sa dalle. Avec assez de joueurs sur chacune (quatre au moins selon Prima), une barrière se forme et protège ; sinon toute l'alliance est mise K.-O. `[V]` (CGW ; Gamer Escape ; Thonky ; Prima). Rester au centre avec le boss tue `[R]` (Gamer Escape). Dans les données : 7 s d'incantation (Action 1730) `[O]`.
- Il le lance deux fois ; les seuils de vie divergent (40 à 50 % puis 5 à 15 % selon CGW ; environ 60 % puis 30 % selon Gamer Escape) : non repris. Si la seconde incantation commence avec très peu de vie, les groupes préfèrent parfois achever le boss `[R]` (CGW).
- Après la barrière, un géant d'acier apparaît sur chaque dalle : le tank le tient dos à son équipe, on le tue, puis on retourne au boss `[V]` (CGW ; Gamer Escape ; Thonky ; Prima), une fois la barrière disparue `[R]` (Thonky) : le centre blesse encore juste après l'attaque `[R]` (Gamer Escape).
- Zones au sol, toutes annoncées, de plus en plus nombreuses au fil du combat `[V]` (Gamer Escape ; FFXIV Info ; CGW) : Tranchant du vide (*Vacuum Slash*), des cônes ; Flamme de Megiddo (*Megiddo Flame*), des cercles en ligne ; Tranchant abyssal (*Abyssal Slash*), des arcs `[R]` pour les noms et leur forme (Thonky seul), `[O]` pour leur traduction. Gamer Escape décrit quatre formes sans les nommer, dont une grande zone de 150°, non reprise.
- Phlégéthon frappe aussi devant lui sans annonce : seuls les tanks se tiennent devant `[R]` (CGW).
- Griffes de fer : elles attrapent un joueur et l'immobilisent ; les tuer pour le libérer `[V]` (CGW ; Gamer Escape ; Thonky ; Prima). Divergences non reprises : un groupe de griffes annonce Brasier ancien (Prima ; Millenium) ; la barrière se crée en tuant trois griffes (FFXIV Info, seul contre tous).
- Tenir le boss sur la dalle B plutôt qu'au centre lui fait perdre du temps à revenir avant Brasier ancien : facultatif `[R]` (CGW).
- Les soigneurs peuvent tirer à eux un retardataire avec Secours (*Rescue*) `[R]` (CGW).
- Place des dalles dans le schéma : ouest, sud, est de la salle ronde du Hall du Valeureux ; que l'entrée soit au sud est une lecture de la carte `[?]`, comme la position exacte (la carte du jeu ne dessine pas les dalles).

## dedale-antique-limites

- Salles : centres et côtés mesurés sur les images des cartes. Hall du Putride (5,9 %, 52,4 %), Hall de la Décadente (93,3 %, 77,1 %), Couloir des Lamentations (72,7 %, 77,3 %), Couloir des Flammes (39,3 %, 33,7 %), Hall du Sauvage (39,3 %, 14,2 %) sur `l1r1/01` ; Hall du Valeureux (39,3 %, 67,9 %) sur `l1r1/02`. Les noms viennent des repères du jeu `[O]` ; le rattachement des combats aux salles est discuté dans #dedale-antique-trajet.
- Schémas : indicatifs. La place des pots, des vassagos, des dalles, des tours et des comètes vient des points cardinaux ou des « gauche, fond, droite » des guides, reportés sur la carte : `[?]` pour toute position précise.
- Non vérifié en jeu : rien de cette fiche n'a été joué ; tout vient des sources ci-dessus.
