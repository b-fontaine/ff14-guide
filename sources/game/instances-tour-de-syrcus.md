# Sources — fiche d'instance : La Tour de Cristal - Tour de Syrcus

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le raid date du patch 2.3 (2014). Les notes officielles de patch, de 2.3 à 7.58, ne signalent aucune refonte des combats : le seul changement de jeu relevé est celui des « indices visuels associés à certains mécanismes », au patch 6.1 (voir `syrcus-patchs`). Trois guides tiers ont été lus : un wiki tenu à jour (Console Games Wiki), un guide court et récent (Thonky) et une série de 2014 (GameSkinny), écrite à la sortie du raid. Aucun n'a été revérifié en jeu au patch 7.58.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 2.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/9a1cdcef809eda5127757f9b9ea6992b4b8aeed2/ | 2026-12-31 | 2.3 | Officiel : ajout du raid, niveau, IL, composition, quête d'accès, PNJ, quête préalable |
| Lodestone FR — notes des mises à jour 2.1 à 7.58 (136 pages) | liste : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | 2.1 à 7.58 | Officiel : toutes les pages ont été téléchargées et cherchées sur « Syrcus » et « Tour de Cristal » ; voir `syrcus-patchs` |
| Lodestone FR — notes de la mise à jour 5.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/c7292355899ba4a73a772acc2d349cb618657cfa/ | 2026-12-31 | 5.3 | Officiel : la série de la Tour de Cristal devient un préalable de l'épopée |
| Lodestone FR — notes de la mise à jour 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2026-12-31 | 6.1 | Officiel : indices visuels de certains mécanismes modifiés dans ce raid |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/47eb1d018b6/ | 2026-12-31 | « mise à jour 7.58 » | Officiel : composition, niveau, synchronisation, IL ; ne donne ni la quête ni les boss |
| CGW — Syrcus Tower | https://ffxiv.consolegameswiki.com/wiki/Syrcus_Tower (lu en texte brut, `action=raw`) | 2026-12-31 | page actuelle (cite le patch 7.0 et le niveau 90) | Infobox, objectifs, ennemis du chemin, quatre boss, butin, anecdote du patch 7.0 |
| CGW — Syrcus Tower (Quest), Crystal Tower, pages des quatre boss | `…/Syrcus_Tower_(Quest)`, `…/Crystal_Tower`, `…/Scylla`, `…/Glasya_Labolas`, `…/Amon`, `…/Xande` (`action=raw`) | 2026-12-31 | 2.3 (infobox), 5.3 pour l'épopée | Quête : donneur, lieu, coordonnées, quête précédente ; règle des tanks en alliance ; place dans l'épopée. Les pages des boss ne donnent aucune coordonnée |
| Thonky — Syrcus Tower - Alliance Raid Guide | https://www.thonky.com/final-fantasy-xiv/duties/syrcus-tower-duty | 2026-12-31 | page « last updated January 1, 2025 » (mention peut-être commune au site, qui liste les objets du patch 7.55) | Guide court : une ou deux consignes par boss et par passage |
| GameSkinny — FFXIV: Syrcus Tower, quatre guides de boss (GabrielKross) | https://www.gameskinny.com/tips/ffxiv-syrcus-tower-scylla-boss-guide/ , `…-glasya-labolas-boss-guide/` , `…-amon-boss-guide/` , `…-xande-boss-guide/` | 2026-12-31 | publiés du 13 au 16 juillet 2014 (patch 2.3) ; le site les signale comme anciens | Description des combats à la sortie du raid ; les schémas en image n'ont pas pu être lus |
| Siliconera — How to Unlock Syrcus Tower in FFXIV | https://www.siliconera.com/how-to-unlock-syrcus-tower-in-ffxiv/ | 2026-12-31 | 28 novembre 2023 | Déblocage : les deux quêtes, leurs donneurs, leurs coordonnées |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, TerritoryType, Map, MapMarker, PlaceName, Quest, BNpcName, Action, Status (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, objectifs, cartes et repères, formes et durées des attaques |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/l1r2/01 à `…/l1r2/07` | 2026-12-31 | même version | Les sept cartes du raid, 2048 × 2048 |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Mission 102 ; quêtes 66739, 67010, 66030, 66031 |

Illisibles ou introuvables : Gamer Escape (403, anti-robot), le wiki Fandom (403), Icy Veins, TheGamer et FFXIV Info (pas de page trouvée à l'adresse essayée). Les vidéos citées par CGW n'ont pas été regardées.

## syrcus-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Syrcus Tower | la Tour de Cristal - Tour de Syrcus | ContentFinderCondition 102 |
| Syrcus Tower (quête) | La Tour de Syrcus | Quest 67010 |
| For Prosperity | Le point sur la Tour | Quest 66739 |
| Labyrinth of the Ancients (quête) | Le Dédale antique | Quest 66738 |
| The World of Darkness (quête) | Le Monde des Ténèbres | Quest 66030 |
| The Light of Hope | Un avenir plus radieux | Quest 66031 |
| Scylla | Scylla | BNpcName 2809 |
| Glasya Labolas | Glasya Labolas | BNpcName 2815 |
| Amon | Amon | BNpcName 2821 |
| Xande | Xande | BNpcName 2824 |
| Staff of Eldering | bâton de l'ancien | BNpcName 2808 |
| shuddering soul / smoldering soul / shivering soul | âme foudroyante / âme flamboyante / âme frigorifiante | BNpcName 2804, 2805, 2806 |
| clockwork wright | ouvrier mécanique | BNpcName 2813 |
| clockwork squire | écuyer mécanique | BNpcName 2812 |
| spanner-rook | drone-clef | BNpcName 2810 |
| Moonring Blade | lune du chasseur | BNpcName 2814 |
| experimental by-product #33, #66, #99 | produit expérimental n°33, n°66, n°99 | BNpcName 2818, 2817, 2816 |
| dimensional compression | compresseur dimensionnel | BNpcName 2819 |
| ice cage | geôle de glace | BNpcName 2820 |
| Kum Kum | kum kum | BNpcName 2886 |
| Kichiknebik | Kichiknebik | BNpcName 2826 |
| stonefall circle | circonvolution brûlante | BNpcName 2822 |
| starfall circle | circonvolution glacée | BNpcName 2823 |
| aetherial mine | mine éthérée | BNpcName 2825 |
| Dark General, Oceanus, kunoichi, shinobi, yellow dragon | sombre général, océanus, kunoichi, shinobi, dragon jaune | BNpcName 2801, 2800, 2802, 2803, 2799 |
| Acheron, Gomory, green dragon, Doga's clone, Unei's clone | Achéron, gomory, dragon vert, clone de Doga, clone d'Unéi | BNpcName 2795, 2796, 2798, 2794, 2793 |
| Azer, red dragon, Haokah | azer, dragon rouge, haokah | BNpcName 2792, 2797, 2791 |
| Ancient Flare | Brasier ancien | Action 2317 (incantation 10 s) et 2347 (6 s) |
| Unholy | Sombre miracle | Action 2319 |
| Daybreak | Point du jour | Action 2326 (incantation 15 s), 2327, 2328 |
| Vile Utterance | Vil discours | Action 2353 (cône, 3 s) |
| Aura | Aura | Action 2348 (cercle de rayon 8, 3,5 s) |
| Blood Moon | Lune de sang | Action 2349 (cercle de rayon 60) |
| Deathstream | Rivière de la mort | Action 2351 (incantation 15 s) |
| Spiral Spin | Vrille tournoyante | Action 2408 (4 s) |
| Hunter's Moon | Lune du chasseur | Action 2344 (cercle de rayon 5), 2345 |
| Blizzaga Forte | Méga Glace forte | Action 2382 (autour du lanceur, 3 s) |
| Thundaga Forte | Méga Foudre forte | Action 2383, 2384 (cercle de rayon 6, 3,5 s) |
| Firaga Forte | Méga Feu forte | Action 2380 (cercle de rayon 60, sans incantation) |
| Coloratura | Colorature | Action 2379 (cône de rayon 8, sans incantation) |
| Curtain Call | Rappel | Action 2441 (incantation 15 s) |
| Knuckle Press | Pression impitoyable | Action 2355 (autour du lanceur, 3 s) |
| Burning Rave | Fahrenheit | Action 2356, 2357 (cercle de rayon 8, 3,5 s) |
| Aura Cannon | Rayon d'aura | Action 2358 (ligne longue de 60, large de 10, 3 s) |
| Ancient Quake | Séisme ancien | Action 2359 |
| Ancient Quaga | Méga Séisme ancien | Action 2361 (incantation 5 s) |
| Aetherochemical Explosion | Explosion magismologique | Action 2366 (cercle de rayon 3) |
| Esuna | Guérison | Action 7568 (soigneurs) |
| Limit Break | Transcendance | Action 209 |
| Heavy | Pesanteur | Status 14 (« La vitesse de déplacement est réduite. ») |
| Electrocution | Électrocution | Status 271 (« Des dégâts périodiques de foudre sont subis. ») |
| Pacification | Pacification | Status 6 (« L'utilisation de techniques d'arme est impossible. ») |
| Silence | Silence | Status 7 (« Le lancement de sorts est impossible. ») |
| Minimum | Mini | Status 438 (« Le nanisme réduit les dégâts infligés, la vitesse de déplacement, et augmente les dégâts subis ») |
| Aetherochemical Bomb | Magismobombe | Status 509 (« Des bombes magismologiques recouvrent le corps, explosant à intervalle régulier. ») |
| Fire Toad | Pyrocrapaud | Status 511 (« La transformation en crapaud rend uniquement capable de cracher du feu. ») |
| Deep Freeze | Congélation | Status 487 (« Le corps est entièrement gelé. Des dégâts périodiques de glace sont subis. ») |
| Petrification | Pétrification | Status 1 (« Une rigidité semblable à celle de la pierre empêche toute action. ») |
| Levitation | Lévitation | Status 12 (« Le corps flotte à quelques ilms du sol, défiant la loi de la gravité. ») |
| Fire Resistance Up | Résistance au feu accrue | Status 520 |
| Glasya Labolas Charge | Énergie accumulée | InstanceContentTextData 6307 (nom de la jauge du combat) |
| Mor Dhona | Mor Dhona | PlaceName 67 |

Les actions du raid forment un bloc continu de la feuille Action (2317 à 2386, puis 2408 et 2441), mêlé aux actions d'autres contenus du patch 2.3 `[O]`. Rien dans les données lues ne rattache une action à un boss : ce sont les noms, identiques à ceux des guides, qui font le lien (interprétation). Même remarque pour les trois « âmes » (BNpcName 2804 à 2806, juste avant le bâton de l'ancien et Scylla) : elles sont très probablement les trois orbes de Scylla, mais aucune source lue ne le dit ; la fiche parle donc d'orbes violet, bleu et rouge, comme les guides `[?]`. Plusieurs lignes Status portent le même nom (Pesanteur, Congélation, Mini…) : celle que le raid applique n'a pas été déterminée, seuls le nom et la description sont repris.

Une seule mission porte ce nom : la recherche de « Syrcus » dans ContentFinderCondition rend la ligne 102 et un donjon sans rapport (la Macle de Syrcus, ligne 655). Il n'existe pas d'autre difficulté `[O]`.

## syrcus-deblocage

Mission 102 `[O]` (ContentFinderCondition, Lodestone) : raid, niveau 50, synchronisé au niveau 50, IL moyen 70 au moins, pas de synchronisation d'IL (`ItemLevelSync` à 0), limite de 120 minutes, 3 équipes de 1 à 8 joueurs (1 tank, 2 soigneurs et 5 DPS chacune), soit 24 joueurs ; elle fait partie de la mission aléatoire des raids en alliance (`AllianceRoulette`). Le cache du dépôt donne « joueurs : 8 » pour cette mission : c'est la taille d'une équipe, pas celle de l'alliance.

Quête d'accès `[O]` (notes du patch 2.3 ; Quest 67010) : « La Tour de Syrcus » (*Syrcus Tower*), chronique d'une nouvelle ère de la série « Tour de Cristal », niveau 50, donnée par Rammbroes à Mor Dhona ; condition : avoir terminé « Le point sur la Tour » (*For Prosperity*). Coordonnées de Rammbroes : X:30.4 Y:12.2 d'après la feuille Level (446.835, −465.704 sur la carte `l1f1/01`, facteur 100) `[O]` ; CGW et Siliconera écrivent 30.4, 12.1, les notes du patch 2.3 « 30, 12 » `[V]`. Les données du jeu ne rattachent pas la quête à la mission (`InstanceContentUnlock` vide) : le lien vient des notes officielles et des guides `[V]`.

La chaîne `[O]` (champ `PreviousQuest`) : « Le Dédale antique » (66738), puis « Le point sur la Tour » (66739, donnée par G'raha Tia), puis « La Tour de Syrcus » (67010), puis « Le Monde des Ténèbres » (66030), puis « Un avenir plus radieux » (66031). Il faut donc avoir fini le premier raid, La Tour de Cristal - Dédale antique `[V]` (Siliconera : « Complete The Labyrinth of the Ancients »).

Place dans l'épopée : depuis le patch 5.3, la quête d'épopée « Boire et déboires » demande d'avoir fini « Un avenir plus radieux », dernière quête de la série `[O]` (notes du patch 5.3). CGW dit la même chose : la série est obligatoire pour avancer dans l'épopée au-delà du patch 2.55 `[V]`.

Entrée : Mor Dhona, 35.7, 20.0 d'après l'infobox de CGW `[R]` ; on s'inscrit par l'Outil de mission.

Tanks : dans un raid en alliance, chaque équipe n'a qu'un tank ; d'après CGW (page de la quête), tous les tanks gardent leur posture de tank active et il n'y a pas de tank secondaire au sens des raids à 8 `[R]`. Les équipes se séparent parfois pour suivre des routes ou des ennemis différents `[R]`.

## syrcus-patchs

Recherche de « Syrcus » et « Tour de Cristal » dans les 136 pages de notes officielles en français, de 2.1 à 7.58 `[O]` :

- 2.3 : ajout du raid (conditions ci-dessus).
- 2.35 : inscription possible en alliance déjà formée. 2.38, 2.4, 2.5, 3.1 : butin seulement (la limite hebdomadaire est levée en 2.4).
- 4.1 : entrée dans la mission aléatoire des raids en alliance. 4.15 : correction d'un défaut (l'effet de lévitation persistait parfois contre Xande).
- 5.3 : la série devient un préalable de l'épopée.
- 6.1 : « Les indices visuels associés à certains mécanismes ont été modifiés » dans ce raid, sans détail.
- 6.5, 7.0 : points d'expérience et carnet seulement.

Aucune de ces notes ne parle d'une refonte des combats, de Renforts ni d'un changement de boss. Les guides de 2014 décrivent donc les mêmes combats, à ceci près que les repères au sol ont pu changer d'aspect en 6.1 `[O]`.

CGW ajoute, hors notes de patch `[R]` : à la sortie du patch 7.0 (28 juin 2024), la protection par les blocs de glace contre le Rappel d'Amon ne marchait plus ; le défaut a été corrigé le 29 juin 2024.

CGW, en tête de la section des combats `[R]` : faute de synchronisation d'IL, les deux premiers raids de la Tour de Cristal sont devenus très faciles, au point que des mécaniques de plusieurs boss sont ignorées ou n'ont pas le temps d'arriver ; son guide décrit donc aussi des mécaniques qu'on ne voit d'ordinaire qu'avec l'option de niveau d'objet minimum. La note `.kb/game/systemes/raids/raids-alliance.md` dit la même chose.

## syrcus-salles

Objectifs du jeu `[O]` (InstanceContentTextData 6300 à 6306), dans l'ordre : Franchir les Marches de l'ascension (*Clear the Ladder of Ascension*) ; Vaincre Scylla ; Franchir La Torsade (*Clear the Braid*) ; Vaincre Glasya Labolas ; Franchir la Sacristie dorée (*Clear the Golden Sacristy*) ; Vaincre Amon ; Vaincre Xande. Le jeu nomme les quatre boss dans ses objectifs : la fiche les nomme aussi.

Le raid a sept cartes `[O]` (Map 158 à 164, territoire `l1r2`, 2048 × 2048, facteur 200), une par étage ; le jeu ne rattache à la mission que la première. Repères nommés de chaque carte (MapMarker 112 à 118), en pourcentage de l'image :

| Carte | Étage (PlaceNameSub) | Salle nommée | Position |
|---|---|---|---|
| `l1r2/01` | Niveau inférieur I (*First Lower Ring*) | aucune (départ) | — |
| `l1r2/02` | Niveau inférieur II | Marches de l'ascension (*The Ladder of Ascension*) | 50.0, 54.9 |
| `l1r2/03` | Niveau inférieur III | L'Assemblée (*The Gathering*) | 50.0, 30.4 |
| `l1r2/04` | Niveau médian I (*First Central Ring*) | La Torsade (*The Braid*) | 50.0, 30.4 |
| `l1r2/05` | Niveau médian II | L'Anneau du Protecteur (*The Ring of the Protector*) | 50.0, 30.4 |
| `l1r2/06` | Niveau médian III | Sacristie dorée (*The Golden Sacristy*) | 50.0, 30.4 |
| `l1r2/07` | Niveau supérieur (*Upper Ring*) | Le Dernier rideau (*The Final Curtain*) ; Trône impérial (*The Emperor's Throne*) | 50.0, 30.4 ; 10.9, 30.4 |

Les objectifs nomment les salles de passage, pas celles des boss. Aucune source lue ne situe un boss sur une carte (les pages CGW des boss n'ont pas de coordonnées). Les salles de la fiche sont donc déduites de l'ordre des objectifs et des cartes `[?]` :

- Scylla dans L'Assemblée (`l1r2/03`) : c'est la salle ronde qui suit les Marches de l'ascension et précède La Torsade. Cercle d'un rayon d'environ 3,9 % de l'image, centré vers 50.0, 30.9.
- Glasya Labolas dans L'Anneau du Protecteur (`l1r2/05`), entre La Torsade et la Sacristie dorée. La carte y montre une grande plate-forme ronde (rayon d'environ 2,9 %, centre 50.0, 30.4) entourée de neuf petites, ce qui correspond à la description de CGW (une grande plate-forme centrale entourée de plus petites).
- Amon dans Le Dernier rideau et Xande dans le Trône impérial (`l1r2/07`), les deux salles rondes qui suivent la Sacristie dorée (rayon d'environ 2,8 % et 2,9 %). CGW dit que Xande, pendant ses intermèdes, attend sur son trône.

Ces placements sont vraisemblables mais restent à confirmer en jeu `[?]`. Aucun trajet n'est tracé : le parcours traverse sept cartes et aucune source lue ne le décrit.

## syrcus-chemin

Ce que les guides disent des passages entre les boss :

- Marches de l'ascension `[R]` (CGW) : un premier groupe d'ennemis sans mécanique notable ; les tanks les rassemblent pour les attaques de zone.
- La Torsade `[V]` : les ennemis se rassemblent de la même façon ; ensuite un dragon vert se pose en infligeant des dégâts et en repoussant les joueurs proches (*Touchdown*) ; une fois vaincu, trois clones de Doga apparaissent, puis trois clones d'Unéi (CGW). Thonky : les tanks prennent l'inimitié des clones de Doga.
- Sacristie dorée `[V]` : trois azers à rassembler et à vaincre ; puis un dragon rouge, d'abord impossible à cibler, marque un joueur au hasard d'un repère vert et charge sur lui en ligne, sans zone affichée au sol, en blessant un peu et en repoussant ceux qui sont sur le passage ; il se pose ensuite, devient ciblable, et deux haokahs apparaissent (CGW). Thonky : le joueur qui porte un grand repère vert au-dessus de la tête va au bord de la zone.

## syrcus-scylla

Premier boss. Sources : CGW (deux phases), Thonky (consignes), GameSkinny 2014.

- Placement `[R]` : Scylla se tient au milieu ou au nord ; la plupart des groupes choisissent le milieu, CGW préfère le nord pour la place (CGW).
- Trois piliers de foudre et trois plates-formes `[V]` : CGW parle de trois piliers de foudre dans la salle, un par équipe (A tout à gauche, B au centre, C tout à droite), près desquels des panneaux lumineux au sol montrent la charge. GameSkinny parle de trois cercles au sol, un par équipe, et de piliers violets placés à mi-chemin entre ces plates-formes ; il conseille de poser un repère par équipe. L'attribution A gauche, B centre, C droite ne vient que de CGW `[R]`.
- Orbes `[V]` : des joueurs (DPS et soigneurs d'après CGW) sont suivis par un orbe : violet (foudre), bleu (glace) ou rouge (feu), tout au long du combat.
  - Orbe violet `[V]` : on l'emmène à un pilier de foudre, ce qui le charge ; il faut trois charges, un repère rouge signale le pilier plein ; un orbe violet qui n'atteint pas de pilier explose au bout d'environ 15 secondes et blesse lourdement tout le raid (CGW). GameSkinny : on porte ces orbes aux piliers violets, ce qui permet aux plates-formes de s'activer pendant Point du jour. Thonky : on tire l'orbe de foudre vers l'un des cercles lumineux au sol (formulation différente, même geste).
  - Orbe bleu `[V]` : il gèle le joueur qu'il suit, sans qu'on puisse l'empêcher ; il ne faut pas se tenir dans une flaque à ce moment-là, sinon tous ceux qui sont dans la flaque sont gelés aussi (CGW, Thonky). Le gel dure 30 secondes s'il n'est pas levé (CGW) et inflige des dégâts dans la durée (Thonky). GameSkinny : s'écarter un peu de Scylla avant de le laisser arriver ; il parle de s'éloigner de Scylla, pas des autres joueurs.
  - Orbe rouge `[V]` : il explose au bout d'environ 15 secondes (CGW) ; on l'emmène sur un joueur gelé pour le dégeler (CGW, Thonky, GameSkinny). Le dégel laisse au sol une flaque d'eau qui donne une très forte résistance au feu (CGW ; « cercle bleu » chez GameSkinny). Un orbe rouge qui explose dans une flaque la fait disparaître (CGW, Thonky, GameSkinny). Sans joueur gelé, on laisse l'orbe rouge arriver sur soi, hors d'une flaque (GameSkinny).
- Brasier ancien (*Ancient Flare*) `[V]` : gros dégâts de feu sur tout le raid ; on se tient dans une flaque pour les réduire (CGW, Thonky, GameSkinny). Règle de CGW : tant qu'un orbe nous suit, on reste hors des flaques ; quand l'incantation commence, on entre dans une flaque. En seconde phase, l'incantation est longue et revient régulièrement ; le sort fait évaporer la flaque (CGW).
- Sombre miracle (*Unholy*) `[R]` : dégâts assez lourds sur tout le raid (CGW).
- Bâtons de l'ancien (*Staff of Eldering*) `[?]` : Scylla en fait apparaître pendant le combat. CGW : leur zone est en anneau, on est à l'abri tout contre le bâton, et c'est une gêne plus qu'un danger tant que personne n'est gelé dedans. GameSkinny : des zones rondes faciles à éviter ; on peut tuer les bâtons ou les ignorer. Les deux guides ne s'accordent pas sur la forme.
- Point du jour (*Daybreak*) `[V]` : il pétrifie tout le monde pendant 30 secondes (CGW ; « immobilise » chez GameSkinny), ce qui peut faire échouer le combat. Pour y échapper, chaque équipe se regroupe sur sa petite plate-forme, chargée par les orbes violets : un bouclier se lève et bloque le sort ; sans assez de charges ou sans assez de joueurs sur la plate-forme, le bouclier ne tient pas (CGW, GameSkinny). GameSkinny situe le sort à 25 % de la vie de Scylla ; CGW dit que la plupart des groupes de l'Outil de mission tuent le boss avant. Incantation de 15 secondes `[O]`. Une Transcendance de soigneur de niveau 3 peut rattraper un raid pétrifié (CGW) `[R]`.
- Seconde phase `[R]` : des renforts apparaissent, les tanks qui ne tiennent pas Scylla les prennent et les DPS les tuent ; les orbes bleus et rouges continuent, les violets n'apparaissent plus (CGW ; GameSkinny : plusieurs monstres apparaissent après Point du jour).

## syrcus-glasya

Deuxième boss. Sources : CGW, GameSkinny 2014, Thonky (deux phrases), carte `l1r2/05`.

- Lieu `[V]` : une grande plate-forme ronde entourée de plus petites, reliées par des tremplins à sens unique (CGW) ; la carte du jeu montre la grande plate-forme et neuf petites `[O]`. Le boss se tient au centre (CGW). GameSkinny : trois tremplins dans la salle, un par équipe.
- Attaques courantes `[V]` : Vil discours (*Vile Utterance*), un cône ; Aura, trois zones rondes sous des joueurs au hasard ; Lune de sang (*Blood Moon*), petits dégâts sur tout le raid (CGW). GameSkinny : un cône étroit, trois cercles au sol, un grand cercle centré sur le boss, tous faciles à éviter. Aucun des deux ne dit vers où part le cône ; pour Lune de sang, CGW parle de dégâts sur tout le raid et GameSkinny d'une attaque évitable `[?]`.
- Jauge `[R]` : une jauge de charge s'affiche avec les objectifs ; elle se remplit par les liens qui relient le boss à certains éléments du combat, et une jauge pleine est une mauvaise nouvelle (GameSkinny). Son nom dans le jeu : Énergie accumulée `[O]`.
- Ouvriers mécaniques (*Clockwork Wright*) `[?]` : ils apparaissent après une minute (CGW) ou vers 60 à 70 % de vie (GameSkinny), chacun relié au boss par une ligne. CGW et GameSkinny : un joueur (DPS ou soigneur d'après CGW) se place dans la petite zone à côté de l'ouvrier pour couper la ligne ; il est alors étourdi ou immobilisé, et l'alliance tue l'ouvrier. Thonky, plus récent, dit l'inverse : ne pas entrer dans les champs électriques autour des ouvriers, les ignorer et concentrer les attaques sur le boss. CGW précise que les groupes de la mission aléatoire tuent en général le boss à ce stade.
- Rivière de la mort (*Deathstream*), première fois `[R]` : après environ deux minutes, de gros dégâts sur tout le raid (CGW). GameSkinny : le boss va au centre pour une attaque sur toute la salle, dont les dégâts dépendent de la jauge ; on se regroupe sur le repère de son équipe.
- Écuyers mécaniques (*Clockwork Squire*) `[V]` : ils apparaissent avec six sphères d'énergie ; tant que ces sphères sont reliées au boss, il renvoie tous les dégâts, physiques et magiques (CGW). Les écuyers peuvent couper ces liens en se plaçant dessus, et il le faut : ils ne descendent pas sous 1 PV tant qu'ils ne sont pas reliés (CGW). GameSkinny : six piliers, trois sur les tremplins et trois entre eux ; ceux qui ne sont pas sur un tremplin se relient au boss et chargent sa jauge ; trois écuyers apparaissent, et les tanks les placent entre le repère de leur équipe et le lien, ce qui détourne le lien vers le tremplin et le charge ; l'équipe du tank qui tient le boss désigne un autre joueur pour cette tâche. Si les trois écuyers ont été reliés puis tués, trois téléporteurs jusque-là éteints s'allument sur la plate-forme centrale (CGW).
- Intermède sur les plates-formes `[V]` : le boss revient au centre et relance Rivière de la mort ; tout joueur encore sur la plate-forme centrale à la fin de l'incantation meurt (CGW). On prend le tremplin pour y échapper (CGW, GameSkinny). Chaque équipe reste groupée, tue les drones-clefs (*Spanner-rook*) de sa plate-forme, puis passe à la suivante ; les tremplins sont à sens unique. L'équipe A commence en haut à gauche, la B en bas au centre, la C en haut à droite. Le boss bombarde de temps en temps une plate-forme extérieure d'électricité, ce qui blesse lourdement ceux qui s'y trouvent. Après trois ou quatre plates-formes, tout le monde revient au centre (CGW). GameSkinny : on tue ce qui apparaît sur chaque petit cercle, jusqu'à un cercle qui ramène au combat. Incantation de 15 secondes `[O]`.
- Seconde phase `[V]` : les attaques continuent, avec en plus Vrille tournoyante (*Spiral Spin*), des dégâts sur tout le raid qu'on évite en se tenant sous le boss (CGW), et Lune du chasseur (*Hunter's Moon*), trois disques orange qui se promènent dans la salle et blessent en continu ceux qu'ils touchent (CGW ; GameSkinny : deux puis trois disques qui font de gros dégâts).

Sur la carte, les trois plates-formes de départ de CGW (« en haut à gauche », « en bas au centre », « en haut à droite ») ne sont pas désignées précisément : sur le schéma de la fiche, les lettres A, B et C sont posées sur la petite plate-forme du nord-ouest, celle du sud et celle du nord-est, ce qui est une lecture de la carte `[?]`.

## syrcus-amon

Troisième boss. Sources : CGW, Thonky, GameSkinny 2014.

- Placement `[V]` : Amon se tient au centre (CGW, Thonky). Colorature (*Coloratura*), son coup frontal, fait très mal : personne d'autre que le tank qui le tient ne se place devant lui (CGW, Thonky).
- Sorts `[V]` : Méga Glace forte (*Blizzaga Forte*), autour d'Amon, gros dégâts et Pesanteur ; Méga Foudre forte (*Thundaga Forte*), des zones sous des joueurs au hasard, qui peuvent se superposer et laissent Électrocution ; Méga Feu forte (*Firaga Forte*), sur tout le raid, moins fort que les deux autres (CGW). GameSkinny : mêmes trois sorts ; le sort de foudre pose trois cercles violets ; le sort de feu n'a pas de barre d'incantation et ne s'évite pas.
- Produits expérimentaux `[V]` : ils apparaissent aux coins et marchent vers Amon (n°33, n°66, n°99…) ; s'ils l'atteignent, tout le raid reçoit Pacification ou Silence ; le mieux est de les étourdir et de les tuer vite (CGW). Thonky : les étourdir et les tuer avant qu'ils n'atteignent le boss, à chaque fois qu'ils reviennent. GameSkinny (2014) ne savait pas ce qui se passe quand ils arrivent.
- Orbes violets et kum kums `[V]` : des orbes violets (*Dimensional Compression*, compresseur dimensionnel) se lient à un joueur et lui donnent Mini s'ils le touchent ; au même moment apparaissent de forts ennemis, les kum kums, que prennent les tanks qui ne tiennent pas Amon ; un orbe qui touche un kum kum le rétrécit et le rend bien plus facile à tuer ; sans cible, les orbes finissent par disparaître (CGW). Thonky : tirer l'orbe sur l'un des trois kum kums ; s'il a déjà l'effet, en viser un autre. GameSkinny : même geste ; les orbes reviennent tant que les kum kums vivent.
- Bombe `[V]` : une attaque pose sur un joueur un effet de bombe, qui explose plusieurs fois pour de petits dégâts en repoussant ; Guérison (*Esuna*) l'enlève, et il faut le faire vite car le recul est grand (CGW). Thonky : les soigneurs utilisent Guérison sur les joueurs qui ont l'effet de bombe. Nom de l'effet dans le jeu : Magismobombe `[O]` (rattachement par le nom et la description, interprétation).
- Glace, crapauds et serpents `[R]` : de temps en temps, Amon gèle trois joueurs, un par équipe, et change un joueur par équipe en crapaud de feu, qui n'a plus qu'une action, un souffle de feu ; ce souffle peut dégeler un joueur pris dans la glace (CGW). Des Kichiknebiks apparaissent en même temps, chacun poursuit un crapaud ; les DPS doivent les tuer vite, car ils frappent très fort s'ils rattrapent leur cible, même redevenue normale (CGW). Thonky : changé en grenouille, fuir les Kichiknebiks ; sinon, les tuer vite ; ne pas souffler le feu sur les joueurs gelés, qui doivent le rester pour protéger les autres d'une attaque à venir. GameSkinny : le crapaud a une attaque forte qui aide à tuer les serpents qui ne le poursuivent pas. Les guides divergent sur le dégel en cours de combat (CGW : possible ; Thonky : à ne pas faire) `[?]`.
- Rappel (*Curtain Call*) `[V]` : Amon enferme trois joueurs au hasard dans des blocs de glace puis incante Rappel ; c'est la seule mécanique du combat qui tue vraiment les joueurs non prévenus. On se cache derrière un joueur gelé, comme pour le météore d'un boss du raid précédent (*King Behemoth*) ; un bloc trop près d'Amon ne protège pas (CGW). Thonky : se cacher derrière un bloc de glace qui n'est pas sous le boss ; sans bloc, tout le monde est vaincu et le combat recommence. Les crapauds ne doivent pas souffler sur un bloc, qui fondrait ; sans aucun bloc à la fin de l'incantation, le raid est anéanti (CGW). GameSkinny : vers 20 % de vie ; les joueurs gelés subissent des dégâts continus et doivent être maintenus en vie, car leur mort détruit le bloc `[R]`. Thonky : un joueur qui porte un repère de cible évite de se tenir sous le boss `[R]`. Incantation de 15 secondes `[O]`.

## syrcus-xande

Dernier boss. Sources : CGW, Thonky, GameSkinny 2014.

- Placement `[R]` : Xande se tient au centre (CGW).
- Attaques courantes `[V]` : une zone ciblée sous des joueurs, dangereuse si deux se superposent (CGW) : Fahrenheit (*Burning Rave*), plusieurs cercles au sol (GameSkinny) ; Pression impitoyable (*Knuckle Press*), centrée sur lui, dégâts moyens et fort recul, à surveiller au corps à corps (CGW, GameSkinny) ; Rayon d'aura (*Aura Cannon*), une large ligne droite qui part de Xande (GameSkinny ; ligne large de 10 d'après la feuille Action `[O]`) ; Séisme ancien (*Ancient Quake*), dégâts légers sur tout le raid (CGW, GameSkinny), en fin de combat d'après CGW.
- Orbes dorés, Explosion magismologique (*Aetherochemical Explosion*) `[V]` : Xande crée par moments des orbes dorés entourés d'un petit cercle doré, une douzaine à la fois ; ils explosent après 10 à 15 secondes et blessent tout le raid, sauf si un joueur se tient dans le cercle : l'orbe ne blesse alors que lui, très peu (CGW). Thonky : quand des cercles jaunes apparaissent, il faut quelqu'un dans chacun. GameSkinny : chaque cercle vide ajoute des dégâts à tout le monde. Ils reviennent tout le combat (CGW).
- Intermèdes des météores `[V]` : à 70 % de vie, Xande quitte l'arène, s'installe sur son trône et fait tomber des météores. Trois attracteurs apparaissent au bord de l'arène et un géant au centre ; il faut tuer vite ceux du bord, puis le grand, tous ensemble. Un petit météore qui tombe blesse lourdement tout le raid ; le grand anéantit le raid (CGW). Second intermède à 40 %, identique, sauf que chaque équipe a deux petits attracteurs au lieu d'un ; personne ne prend de dégâts pendant un intermède, les soigneurs remontent le groupe et aident à frapper (CGW). Thonky : quand le boss disparaît, plusieurs circonvolutions brûlantes (*Stonefall Circle*) et une circonvolution glacée (*Starfall Circle*) apparaissent ; les vaincre avant que les comètes ne tombent. GameSkinny : d'abord l'anneau extérieur, puis le centre ; la seconde fois, il y en a beaucoup plus.
- Marqueurs de regroupement et Méga Séisme ancien (*Ancient Quaga*) `[V]` : après le premier intermède, un joueur de chaque équipe porte un marqueur de regroupement ; au bout d'environ 15 secondes, il inflige de gros dégâts, partagés entre tous ceux qui sont dedans. L'explosion laisse une zone sans gravité où l'on flotte. Aussitôt après, Xande incante Méga Séisme ancien, plus de 5 000 points de dégâts sur tout le raid, que la lévitation annule : tout le monde entre dans une zone sans gravité. Juste après, des zones apparaissent sous des joueurs au hasard : on se disperse (CGW). CGW demande à chaque équipe de se regrouper près de Xande sans superposer les cercles ; Thonky et GameSkinny disent que les 24 joueurs peuvent se regrouper au même endroit `[?]`. Thonky : après l'attaque, rester sur place pour léviter. Incantation de Méga Séisme ancien : 5 secondes `[O]`.

## syrcus-limites

Ce que la fiche ne dit pas, faute de source ou de place dans le format :

- Aucun trajet : sept cartes, une seule acceptée pour un trajet, et aucun guide ne décrit le parcours.
- Les trois passages sans boss (Marches de l'ascension, La Torsade, Sacristie dorée) sont recadrés sur la salle que la carte de leur étage nomme (repères MapMarker du tableau de `syrcus-salles`) `[O]`.
- Les schémas de Scylla, d'Amon et de Xande ne placent ni les piliers, ni les plates-formes, ni les attracteurs : aucune source lue ne donne leur position (les images de GameSkinny sont illisibles).
- Les routes séparées des équipes en chemin (« separate routes » chez CGW) ne sont décrites par aucun guide lu pour ce raid.
- Les pourcentages de vie et les durées viennent des guides (CGW pour la plupart) et n'ont pas été mesurés.
