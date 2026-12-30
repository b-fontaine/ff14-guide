# Sources — fiche d'instance : Les Mille Gueules de Toto-Rak

Compilé le 2026-12-30, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon a été refait au patch 6.1 (parcours et carte) : les trois guides lus décrivent la version d'après 6.1 (sauf la liste d'objectifs de CGW, voir toto-rak-normal), mais aucun ne dit avoir été revérifié au patch 7.58.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — The Thousand Maws of Toto-Rak | https://ffxiv.consolegameswiki.com/wiki/The_Thousand_Maws_of_Toto-Rak (lu en texte brut, `action=raw`) | 2026-12-30 | non daté (page actuelle : Renforts, carte « As of Patch 6.1 ») | Infobox, boss et leurs attaques, coffres ; la liste d'objectifs semble antérieure à 6.1 (voir toto-rak-normal) |
| CGW — pages des boss | https://ffxiv.consolegameswiki.com/wiki/Coeurl_O'_Nine_Tails , `…/Graffias` (`action=raw`) | 2026-12-30 | 2.0 (infobox) | Fiches sans stratégie ni coordonnées |
| Thonky — The Thousand Maws of Toto-Rak, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-thousand-maws-of-toto-rak | 2026-12-30 | page non datée (parcours d'après 6.1) | Déblocage, parcours, les trois combats |
| Icy Veins — The Thousand Maws of Toto-Rak Dungeon Guide and Loot List | https://www.icy-veins.com/ffxiv/the-thousand-maws-of-toto-rak-dungeon-guide | 2026-12-30 | « Last Updated: Apr 25, 2022 » (après 6.1) | Refonte de 6.1, les combats, seuils de vie de Graffias |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/cf7612fa294/ | 2026-12-30 | « mise à jour 7.58 » | Composition, niveau, synchronisation, coordonnées des coffres ; ne donne pas la quête de déblocage |
| XIVAPI v2, feuilles ContentFinderCondition, Quest, Action, Status, BNpcName, EObjName, PlaceName, InstanceContentTextData, Map, MapMarker (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-30 | version de données a6763f1ad063eb10 | Noms français officiels, carte, repères de la carte |
| XIVAPI v2, image de la carte | https://v2.xivapi.com/api/asset/map/f1r1/00 | 2026-12-30 | même version | Carte du donjon, 2048 × 2048 |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-30 | 7.58 | Mission 1 ; quête 66050 |

Illisibles ou non lus : Gamer Escape (403 sur les trois pages), Final Fantasy Wiki de Fandom (page de contrôle anti-robot), FFXIV Guild (404, pas de page sur ce donjon).

## toto-rak-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Thousand Maws of Toto–Rak | les Mille Gueules de Toto-Rak | ContentFinderCondition 1 |
| Coeurl o' Nine Tails | flagellotyugh | BNpcName 442 |
| warden's whip | fléau du gardien | BNpcName 441 |
| Graffias | Graffias | BNpcName 444 |
| Graffias's tail | aiguillon de Graffias | BNpcName 440 |
| comesmite | acarus compagnon | BNpcName 443 |
| fleshy pod | cocon d'otyugh | BNpcName 437 |
| Acid Mist | Brume acide | Action 364 (même nom français sur toutes les lignes de ce nom) |
| Realm Shaker | Secousse tellurique | Action 697 (idem) |
| Silkscreen | Écran de soie | Action 701 (idem) |
| Sticky Web | Toile gluante | Action 698 (idem) |
| Pod Burst | Gousse explosive | Action 730 |
| Deadly Thrust | Transpercement mortel | Action 702 (idem) |
| Poison | Poison | Status 18 (« Des dégâts périodiques de poison sont subis. ») |
| Leaden | Plombé | Status 67 (« La vitesse de déplacement est réduite. ») |
| Pollen | Poison violent | Status 19 (« Des dégâts périodiques de poison sont subis. ») |
| Vulnerability Up | Vulnérabilité augmentée | Status 64 (« Les dégâts reçus sont augmentés. ») |
| Esuna | Guérison | Action 126 |
| South Shroud | Forêt du sud | PlaceName 56 |
| Confession Chamber | Repos du démuni | PlaceName 523 |
| The Fool's Rest | Repos du sot | PlaceName 522 |
| Abacination Chamber | Chambre de torture | PlaceName 612 |
| abacination chamber door | porte de la chambre de torture | EObjName 2000385 |
| Arrive at the abacination chamber | Atteindre la chambre de torture | InstanceContentTextData |
| Open the abacination chamber door | Ouvrir la porte de la chambre de torture | InstanceContentTextData |

Plusieurs lignes d'Action portent le même nom anglais (attaques de monstres réutilisées) ; rien dans les données lues ne dit laquelle sert dans ce donjon. Toutes ont le même nom français : seul le nom est repris, pas les portées.

Une seule mission porte ce nom : la recherche de « Toto » dans ContentFinderCondition (anglais et français) ne rend que la ligne 1. Il n'existe pas de version brutale `[O]`.

Quête `[O]` (XIVAPI et cache du jeu) :

- 66050 « Dans les mille gueules du loup » (*Into the Beast's Maw*), niveau 24, épopée (genre « Chroniques de la 7e ère ombrale »), donnée par Buscarron en Forêt du sud, prérequis 69398 « Le nouveau riche » (*Nouveau Riche*). Son champ `missions` est vide dans le cache ; le lien avec le donjon vient des guides (ci-dessous).

Description officielle de la mission `[O]` (XIVAPI, ContentFinderCondition 1, texte français ; même texte sur le Lodestone) : les Mille Gueules ont été « bâties dans un réseau de grottes naturelles » sous la Charmille silencieuse ; cet « austère pénitencier » a été fermé il y a une trentaine d'années, et des monstres l'ont envahi.

Carte `[O]` (XIVAPI Map 9) : `f1r1/00`, SizeFactor 200, sans décalage. Une coordonnée du jeu *c* tombe à (c − 1) × 200 / 100 / 41 × 100 % de l'image, la formule de `tools/cartes.py`.

Repères de la carte `[O]` (XIVAPI MapMarker 21, positions en pixels de l'image 2048 × 2048, puis en %) :

| Lieu | Position | En % de l'image |
|---|---|---|
| Corridor de la pénitence (*The Way of Penance*) | 600, 1256 | 29.3, 61.3 |
| Repos du démuni (*Confession Chamber*) | 799, 1251 | 39.0, 61.1 |
| Repos du sot (*The Fool's Rest*) | 863, 927 | 42.1, 45.3 |
| Corridor du pardon (*The Torn's Rest*) | 960, 774 | 46.9, 37.8 |
| Cachot de sire Aucheforne de l'Èbe | 780, 850 | 38.1, 41.5 |
| Cachot de Bergand le benêt | 943, 1106 | 46.0, 54.0 |
| Cachot de Joukil le fangeux | 1033, 872 | 50.4, 42.6 |
| Chambre d'accusation | 545, 802 | 26.6, 39.2 |

Les deux derniers cachots et la Chambre d'accusation tombent hors des couloirs dessinés (repères sans doute restés de la carte d'avant 6.1 `[?]`) : non utilisés. La Chambre de torture n'a pas de repère dans cette feuille ; son nom est écrit sur l'image à côté de la grande salle ronde de l'est.

## toto-rak-normal

Les Mille Gueules de Toto-Rak, mission 1 : niveau 24, synchronisé au 27, 4 joueurs `[O]` (cache du jeu ; Lodestone : « 1 à 4 joueurs (1 tank, 1 soigneur, 2 DPS) », « Niveau 24 », « Synchronisation au niveau 27 », 90 minutes).

- Entrée en Forêt du sud (*South Shroud*), 19, 18 `[V]` (CGW, infobox `entrance-coordinates` ; Icy Veins : « Entrance: South Shroud (x19, y18) »).
- Déblocage : quête d'épopée de niveau 24 *Into the Beast's Maw* (« Dans les mille gueules du loup ») `[V]` (CGW `req-quest`, Thonky « unlocked by the level 24 Main Scenario Quest », Icy Veins « Prerequisite quest »).
- Renforts (*Duty Support*) possibles `[R]` (CGW : `modes = command, duty support, explorer` et tableau des quatre PNJ).
- Roulette « gain de niveaux » `[R]` (CGW, `roulette = leveling`).
- Trois combats de boss : Coeurl o' Nine Tails (flagellotyugh), rencontré deux fois, puis Graffias, le dernier `[V]` (CGW : « encountered twice in the instance » ; Thonky : « Another Coeurl O' Nine Tails » ; Icy Veins : « This fight will occur twice »).

Parcours :

- Refonte au patch 6.1 `[V]` (CGW : « Map layout and progression was significantly overhauled in patch 6.1 » ; Icy Veins : l'ancien labyrinthe et ses orbes vertes ont disparu, remplacés par un tracé simple). La liste d'objectifs de CGW (« Activate Confession Chamber terminal », « Activate the Fool's Rest terminal ») parle de terminaux qu'aucun des deux autres guides ne mentionne ; Thonky donne « Arrive at the Confession Chamber », « Arrive at the Fool's Rest », « Arrive at the Abacination Chamber », et les données du jeu ont « Atteindre la chambre de torture », mais aussi « Ouvrir la porte de la chambre de torture », ce qui ne départage pas. Les terminaux semblent donc dater d'avant 6.1 `[?]` : non repris dans la fiche.
- Le chemin est bloqué par endroits ; vaincre les ennemis qui précèdent ouvre le passage `[V]` (Thonky, pour chacun des trois tronçons : « Kill the enemies along the path to open the barriers along the way » ; Icy Veins : « spiderwebs will hinder your path », ouvertes « simply by killing the mobs prior to the webbing »). Que les barrières soient des toiles d'araignée vient d'Icy Veins seul `[R]`. Tracé simple `[R]` (Icy Veins : « very straightforward and easy to decipher map layout ») ; l'image de la carte ne montre qu'un seul couloir, sans embranchement `[O]`.
- Ordre des salles `[V]` (Thonky, titres des sections ; noms de lieux de la carte) : Repos du démuni (*Confession Chamber*) et premier flagellotyugh ; Repos du sot (*The Fool's Rest*) et second flagellotyugh ; Chambre de torture (*Abacination Chamber*) et Graffias.
- Coffres `[V]` (Lodestone et CGW, mêmes coordonnées) : 10.3, 13.3 ; 12.2, 12.4 ; 11.4, 10.3 ; 12.3, 9.2. Soit, sur l'image de la carte : 45.4 %, 60.0 % ; 54.6 %, 55.6 % ; 50.7 %, 45.4 % ; 55.1 %, 40.0 %. Les quatre tombent sur le couloir dessiné, dans cet ordre le long du chemin.
- Sens du parcours (interprétation, à partir de la carte et de ce qui précède) : le couloir dessiné n'a que deux bouts, l'extrémité ouest (17.3 %, 41.2 %) et la grande salle ronde de l'est, à côté de laquelle la carte écrit *Abacination Chamber*, où se tient le dernier boss. L'entrée est donc à l'ouest ; le chemin descend vers le sud, longe le bas par le Repos du démuni, remonte par l'est, revient à l'ouest par le Repos du sot, monte et repart vers l'est par le Corridor du pardon jusqu'à la Chambre de torture. Aucun guide lu ne décrit ce tracé en mots `[?]` pour le détail ; l'ordre des salles nommées, lui, est recoupé (ci-dessus).
- Salles des boss (interprétation) : aucun guide ne donne les coordonnées des boss. Les repères officiels de la carte placent le Repos du démuni en 39.0 %, 61.1 % et le Repos du sot en 42.1 %, 45.3 % ; à chacun de ces deux points, le couloir dessiné s'élargit en une petite salle (38 à 39.7 %, 59.8 à 62.5 % ; 41 à 43.5 %, 44 à 46.7 %). La fiche y situe les deux flagellotyughs. La Chambre de torture est la salle ronde de l'est (69 à 73.7 %, 33.6 à 38.2 %).

Coeurl o' Nine Tails (flagellotyugh), deux rencontres :

- Brume acide (*Acid Mist*) : inflige Poison à tous les joueurs proches du boss `[V]` (CGW : « Poisons all nearby party members » ; Thonky : « inflicting poison on everyone nearby » ; Icy Veins : « a poison debuff on anyone nearby »). Il l'utilise régulièrement `[V]` (Thonky et Icy Veins : « periodically »).
- Les joueurs qui attaquent à distance peuvent rester loin pour l'éviter `[V]` (Thonky : « Ranged players should keep their distance » ; Icy Veins : « Ranged classes can opt to stand far away in an effort to assist healing »).
- Thonky : ce poison ne peut pas être retiré, le soigneur n'a pas à s'en occuper (« The poison cannot be healed, so healers should ignore it ») `[R]`.
- Pour le reste, un combat sans particularité (Icy Veins : « a traditional tank-n-spank encounter ») `[R]`.
- Seconde rencontre : deux fléaux du gardien (*Warden's Whip*) rejoignent le combat `[V]` (CGW : « The second Coeurl also spawns two Warden's Whip adds » ; Thonky). Vers 50 % de la vie du boss, et il faut les tuer avant de revenir sur lui : Thonky seul `[R]`. Icy Veins n'en parle pas.

Graffias :

- De la boue verte entoure la salle ; marcher dedans inflige Plombé (*Leaden*), qui ralentit `[V]` (CGW : « puddles of green goo surrounding the arena » ; Thonky : « If you walk on the edge of the area » ; Icy Veins : « green sludge covering a large portion of the room », ce qui rend les esquives plus difficiles).
- Secousse tellurique (*Realm Shaker*) : cercle instantané autour du boss, dégâts moyens (CGW) ; touche les joueurs proches de Graffias (Thonky) `[V]` pour la zone autour du boss. Icy Veins la décrit comme des dégâts sur tout le groupe (« raidwide damage ») : désaccord sur la portée, la fiche suit CGW et Thonky et le dit.
- Écran de soie (*Silkscreen*) : attaque en ligne `[V]` (les trois), sur un joueur au hasard `[R]` (CGW) ; repousse ceux qu'elle touche `[V]` (Thonky : « will be knocked back » ; Icy Veins : « will push the player backwards ») ; s'écarter sur le côté `[R]` (Thonky : « be sure to sidestep this » ; Icy Veins : « avoidable »).
- Toile gluante (*Sticky Web*) : vise un joueur au hasard et fait apparaître un cocon d'otyugh (*Fleshy Pod*) à sa place `[V]` (CGW, Thonky ; Icy Veins : « a web sac onto the players position ») ; le cocon ne peut pas être ciblé `[R]` (CGW : « untargetable ») ; après quelques secondes il explose (Gousse explosive, *Pod Burst*, nommée par CGW seul) en cercle, dégâts et Poison `[V]` (CGW, Thonky) ; s'en éloigner `[R]` (Thonky : « Move away from the Fleshy Pods »).
- Acarus compagnons (*Comesmite*) : des renforts arrivent pendant le combat `[V]`, mais les guides ne s'accordent ni sur le nombre ni sur le moment : quatre à 50 % (CGW) ; deux, « eventually » (Thonky) ; deux à 70 % puis deux autres à 30 % (Icy Veins, qui écrit « two adds » sans les nommer) `[R]` chacun. Le tank les prend sur lui `[R]` (Icy Veins : « picked up by the tank ») ; les tuer avant de revenir sur Graffias `[R]` (Thonky).
- L'aiguillon : vers la moitié de la vie de Graffias, sa queue, l'aiguillon de Graffias (*Graffias's Tail*), devient une cible à part `[V]` (CGW : à 50 % ; Thonky : « about 50% » ; Icy Veins : 40 %). Dès lors, Transpercement mortel (*Deadly Thrust*) : une grande flaque de poison verte est posée sous un joueur visé, et inflige des dégâts sur la durée à qui reste dedans `[V]` (CGW : « a large green poison puddle », effet *Pollen* ; Icy Veins : « extremely large poison puddles », « if stood in »). Détruire l'aiguillon supprime cette attaque et donne à Graffias Vulnérabilité augmentée (*Vulnerability Up*) pendant 60 secondes `[V]` (CGW, Icy Veins) ; Icy Veins ajoute que Graffias est étourdi et qu'il faut viser l'aiguillon tout de suite `[R]`. Thonky : tuer l'aiguillon, puis revenir sur Graffias `[R]`.
- La mort de Graffias valide un objectif de la quête *Into the Beast's Maw* `[R]` (Thonky).
