# Sources — fiche d'instance : L'Arbre du jugement (Ramuh)

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Le défi existe en deux versions, sans version normale : brutal (le combat de l'épopée) et extrême. Les deux datent du patch 2.3 (2014) et aucune n'a été refaite : voir `arbre-patchs`. Les guides lus vont de 2014 à 2023 ; aucun ne dit avoir été revérifié au patch 7.58. Les conseils datés (équipement à réunir, composition à trois soigneurs, jobs à placer selon leurs anciennes contraintes) ne sont pas repris dans la fiche.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes des mises à jour 6.1 à 7.58 (46 pages) | index : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | 6.1 à 7.58 | Aucune ne contient « Arbre du jugement » (contrôle témoin : la 6.2 contient bien « Lisière de ronces ») |
| Lodestone FR — Base de données d'Éorzéa, les deux défis | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/520ffafb60d/ , `…/4d8cae741db/` | 2026-12-31 | page courante | Noms français, boss nommé « Ramuh », niveau 50, IL 65 / 85, 2 tanks, 2 soigneurs, 4 DPS |
| CGW — The Striking Tree (Hard) | https://ffxiv.consolegameswiki.com/wiki/The_Striking_Tree_(Hard) (lu en texte brut, `action=raw`) | 2026-12-31 | infobox : 2.3, aucune mention de refonte | Liste des attaques, quatre conseils |
| CGW — The Striking Tree (Extreme) | https://ffxiv.consolegameswiki.com/wiki/The_Striking_Tree_(Extreme) (`action=raw`) | 2026-12-31 | infobox : 2.3 ; renvoie à une vidéo de 2021 | Attaques, deux phases, stratégie par tâche, stratégie en solo |
| CGW — Levin an Impression, Judgment Bolts and Lightning | https://ffxiv.consolegameswiki.com/wiki/Levin_an_Impression , `…/Judgment_Bolts_and_Lightning` (`action=raw`) | 2026-12-31 | 2.3 (infobox) | Quêtes de déblocage, donneur, quête précédente, conseil sur la Recherche d'équipe |
| Gamer Escape — The Striking Tree (Hard), (Extreme) | https://ffxiv.gamerescape.com/wiki/The_Striking_Tree_(Hard) , `…_(Extreme)` (`action=raw`) | 2026-12-31 | 2.3 (infobox) | Composition, quêtes, ennemis. Le tableau des attaques du brutal est presque mot pour mot celui du CGW (sans la ligne Shock Strike ni les noms des effets ; « heavy » au lieu de « moderate » pour Judgment Bolt) : une seule source |
| Gamer Escape — Guide:The Striking Tree (Extreme) | https://ffxiv.gamerescape.com/wiki/Guide:The_Striking_Tree_(Extreme) (`action=raw`) | 2026-12-31 | non daté (combat de 2.3) | Première phase seulement (100 % à 66 %), texte propre, distinct du CGW |
| Thonky — The Striking Tree (Hard), Trial Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-striking-tree-hard | 2026-12-31 | page datée du 2023-01-15 | Déblocage, déroulé du brutal |
| GameSkinny — FFXIV: The Striking Tree – Ramuh Fight Guide | https://www.gameskinny.com/3k1eo/ffxiv-the-striking-tree-ramuh-fight-guide | 2026-12-31 | 2014 (sortie du patch 2.3) | Version de l'épopée, attaque par attaque ; l'auteur dit lui-même ne pas avoir tout compris des orbes |
| FFXIV Info — Ramuh (Extreme) Trial | https://www.ffxivinfo.com/ramuh-extreme | 2026-12-31 | publié le 2021-03-27, modifié le 2021-04-02 | Déblocage, mécaniques, trois phases |
| XIVMine — EX7 - Ramuh | https://xivmine.pages.dev/arr-ex7 | 2026-12-31 | non daté | Déroulé de l'extrême, repères au sol |
| FandomSpot — How To Unlock The Striking Tree (Extreme) in FFXIV | https://www.fandomspot.com/ffxiv-unlock-striking-tree-extreme/ | 2026-12-31 | publié le 2022-05-17 | Déblocage de l'extrême, pas à pas |
| XIVAPI v2, feuilles Action, Status, BNpcName, Quest, ContentFinderCondition, Map, PlaceName, TerritoryType (en, fr) | https://v2.xivapi.com/api/search et `/api/sheet/…` | 2026-12-31 | 7.58 | Noms français officiels, missions, carte, forme des attaques |
| Cache du jeu du dépôt : quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Chaîne des quêtes d'épopée |

Illisibles ou introuvables : Guide Strats (`guidestrats.com/ffxiv-the-striking-tree-hard/` et `…-extreme/`, pages introuvables), Thonky pour l'extrême (page introuvable), FFXIV Guild (page introuvable), Guildwork (page vide). Non lues : les vidéos liées par les wikis.

## arbre-patchs

Le combat a-t-il été refait ? Non, d'après trois indices concordants `[V]` :

- Les notes officielles françaises des mises à jour 6.1 à 7.58 (46 pages lues une à une, texte entier) ne mentionnent jamais « Arbre du jugement » `[O]`. La même recherche trouve « Lisière de ronces » dans la 6.2, où ce défi-là a été refait.
- Les deux territoires du lieu s'appellent `f1fb` (brutal, TerritoryType 374) et `f1fb_2` (extrême, 375) `[O]`. Un combat refait porte un nom finissant par `_re` (constat de la fiche de la Lisière de ronces, `f1fa_re`).
- Les pages du CGW donnent le patch 2.3 et ne signalent aucune refonte `[R]`.

Les actions du combat sont dans des séries anciennes de la feuille Action (2274 à 2292, 2635 à 2644), pas dans une série récente `[O]`.

## arbre-noms

Noms officiels lus dans XIVAPI v2 `[O]`.

Lieu, missions et ennemis :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| The Striking Tree | Arbre du jugement | PlaceName 1363 |
| the Striking Tree (Hard) | l'Arbre du jugement (brutal) | ContentFinderCondition 77 |
| the Striking Tree (Extreme) | l'Arbre du jugement (extrême) | ContentFinderCondition 78 |
| Ramuh | Ramuh | BNpcName 2832 |
| grey arbiter | arbitre gris | BNpcName 2833 |
| Lord of Levin (surnom de Ramuh) | Patriarche fulgurant | nom des quêtes 66984 et 67066 ; description officielle du défi |

- Missions `[O]` : 77 et 78, toutes deux niveau 50 (synchronisé à 50), 2 tanks, 2 soigneurs, 4 DPS, catégorie Défis, carte `f1fb/00` (Map 166, SizeFactor 400). IL minimal 65 (brutal) et 85 (extrême).
- Pas de version normale `[V]` : la recherche des missions dont le lieu est « The Striking Tree » ne rend que les lignes 77 et 78 `[O]` ; le CGW appelle le brutal « the story-mode Main Scenario trial » `[R]`.
- Le nom du boss n'est pas masqué : la Base de données d'Éorzéa l'affiche (« Boss : Ramuh ») et la description officielle des deux défis le nomme `[O]`.

Quêtes `[O]` :

| Quête | Français | Ligne | Donneur, lieu | Quête précédente |
|---|---|---|---|---|
| Levin an Impression | L'éclair du jugement | Quest 69421 | envoyé des Deux Vipères (*serpent lieutenant*), Forêt de l'est | Le Patriarche fulgurant (*Lord of Levin*, 66984) |
| Judgment Bolts and Lightning | Les foudres du Patriarche fulgurant | Quest 67066 | Scarlet, Gridania (lieu des données ; Nouvelle Gridania d'après le CGW et FandomSpot) | Les protecteurs d'Éorzéa (*Brave New Companions*, 66996) |

- « L'éclair du jugement » existe en deux lignes : 69421 (genre de journal « Chroniques de la 7e ère astrale », donneur nommé, suit 66984) et 66988 (sans genre de journal ni donneur nommé, suit 66987). La fiche cite 69421, celle que le CGW donne aussi (`id-gt = 69421`) ; 66988 est tenue pour une ancienne ligne `[?]`.
- « Les foudres du Patriarche fulgurant » : genre de journal « Primordiaux (A Realm Reborn) ». Sa seule quête précédente dans les données est « Les protecteurs d'Éorzéa », une quête d'épopée (genre « Chroniques de la 7e ère astrale ») qui vient six quêtes après « L'éclair du jugement » dans la chaîne (69421, 66989, 66992, 66993, 66994, 66995, 66996).

Actions `[O]`. Trois séries de lignes portent les mêmes noms ; les données ne disent pas laquelle sert à quelle version `[?]` :

| Anglais | Français | Lignes | Forme lue dans les données |
|---|---|---|---|
| Shock Strike | Frappe de choc | 2274, 2284, 2635 | sans incantation ; rayon 5 autour de la cible (2274, 2284) |
| Thunderspark | Étincelle de foudre | 2275, 2285, 2636 | incantation de 3 s ; rayon 3 autour du lanceur (sans compter sa taille) |
| Thunderstorm | Tempête de foudre | 2276 à 2278, 2286 à 2288, 2637 à 2639 | incantation de 4 s ; cercles de rayon 5 |
| Judgment Bolt | Éclair du jugement | 2279, 2289, 2640 | incantation de 3 s ; rayon 50 (toute l'arène) |
| Chaotic Strike | Frappe chaotique | 2280, 2290, 2641 | incantation de 3 s |
| Rolling Thunder | Roulement de tonnerre | 2281, 2291, 2642 | incantation de 2 s |
| Thunderbolt | Éclair | 2282, 2292, 2643 | incantation de 3 s ; bande de largeur 4 |
| Increased Sentence | Sentence aggravée | 2283, 2644 | incantation de 3 s |
| Conductivity | Conductivité | 2388 | rayon 22 |

Effets `[O]` :

| Anglais | Français | Ligne | Description officielle (résumée) |
|---|---|---|---|
| Electroconductivity | Électroconductivité | Status 512 | devient Parafoudre au troisième cumul |
| Surge Protection | Parafoudre | Status 517 | réduit les dégâts des attaques de foudre |
| Static Condensation | Charge électrostatique | Status 513 | les soins reçus diminuent d'autant plus que l'effet est cumulé |
| Terror | Terreur | Status 66 | la peur empêche tout mouvement |
| Chaos | Chaos | Status 516 | d'abord un étourdissement, puis une envie irrésistible de s'approcher de Ramuh |
| Seduced | Séduction | Status 227 | volonté perdue, mouvements erratiques |
| Causality | Causalité | Status 514 | des dégâts sont subis chaque fois qu'une action est utilisée |
| Thunderclap | Roulement de tonnerre | Status 515 | dégâts périodiques qui augmentent avec le temps |

- Plusieurs lignes Status portent les noms Terror, Seduced et Surge Protection ; la fiche retient celles dont la description colle au combat, sans preuve que ce sont bien celles-là `[?]`. Les noms français sont les mêmes d'une ligne à l'autre, sauf Static Condensation (513 « Charge électrostatique », 2229 « Charge électrique ») : la fiche écrit « Charge électrostatique », de la ligne voisine des autres effets du combat.
- Les orbes n'ont pas de nom français lu dans les données : les sources anglaises disent *Lightning Orbs* ou *static orbs*. La fiche écrit « orbes de foudre », un nom descriptif `[?]`.
- Les rayons sont ceux des données, en unités du jeu. La forme (cercle, bande) se déduit du champ `CastType`, dont le sens n'est documenté par aucune source lue `[?]` : la fiche ne s'en sert que là où les guides décrivent la même forme.

Carte et arène :

- La carte `f1fb/00` montre un disque clair centré au milieu de l'image (50 %, 50 %), de rayon d'environ 4,3 % de l'image, soit à peu près 22 unités du jeu à l'échelle de la carte (SizeFactor 400, 512 unités de large) `[O]` pour l'image, `[?]` pour la mesure. Le recadrage de la fiche (`salle`, côté 10,4) place ce disque à un rayon d'environ 41 % du recadrage.
- La carte ne distingue pas l'eau de la terre ferme. Les guides de l'extrême parlent d'une eau au bord de l'arène et d'une partie plus haute, circulaire, près de Ramuh (voir `arbre-extreme`) ; aucune source ne dit où passe la limite sur la carte. Les schémas ne la dessinent donc pas `[?]`.
- Aucune source ne situe Ramuh, les orbes, les arbitres ni les joueurs dans l'arène, sauf : en extrême, le tank au nord de Ramuh et le point de rendez-vous au sud, avant l'eau (XIVMine ; CGW pour le sud) ; six arbitres « au bord de l'arène » (CGW), « autour de l'arène » (XIVMine). Les positions des schémas montrent le principe, pas des emplacements exacts `[?]`.

## arbre-brutal

Sources indépendantes : CGW (dont Gamer Escape reprend le texte), Thonky, GameSkinny.

Déblocage :

- La quête d'épopée « L'éclair du jugement » ouvre le défi `[V]` (CGW : `unlocks = The Striking Tree (Hard)` ; Thonky ; Gamer Escape). Elle fait partie des « Chroniques de la 7e ère astrale » `[O]`.
- CGW, page de la quête : malgré le « (Hard) » du nom, le défi n'est pas plus difficile qu'un autre défi de l'histoire et se réussit sans préparation avec l'outil de mission `[R]`.

Attaques :

- Tempête de foudre (*Thunderstorm*) : des cercles marquent des joueurs au hasard et des endroits du sol `[V]` (CGW : joueurs et sol ; Thonky : un contour de foudre autour de joueurs au hasard ; GameSkinny : un cercle autour de plusieurs joueurs, environ 1 000 points de dégâts en 2014). Dégâts modérés (CGW).
- Orbes : les cercles tombés sur le sol laissent des orbes (CGW) ; Thonky dit que Ramuh en place de plus en plus. Toucher un orbe donne un cumul d'Électroconductivité ; au troisième, l'effet devient Parafoudre `[V]` (CGW, Thonky « exactly three », données). Parafoudre dure environ 60 s, réduit les dégâts subis et empêche ou annule Roulement de tonnerre (CGW) `[R]`. Toucher un orbe de plus sous Parafoudre donne Charge électrostatique, qui diminue les soins reçus `[V]` (CGW ; description officielle de l'effet). Plus il y a d'orbes au sol, plus les attaques de Ramuh font mal (CGW seul) `[R]`. GameSkinny, écrit à la sortie, dit ne pas avoir compris l'effet des orbes et constate seulement qu'on les fait disparaître en marchant dessus.
- Frappe chaotique (*Chaotic Strike*) : un joueur est visé et reçoit Terreur, qui l'empêche de bouger et d'agir, environ 60 s (CGW ; GameSkinny : une cible posée sur un joueur, puis Terreur qui le fige) `[V]`. On le libère en le touchant avec une Tempête de foudre : un cercle tombé au sol, ou celui d'un joueur qui vient se placer contre lui `[V]` (CGW, Thonky, GameSkinny). Étincelle de foudre le libère aussi s'il est près de Ramuh (CGW, GameSkinny) `[V]`. Un soigneur ne peut pas retirer Terreur, et l'Éclair des arbitres ne la retire pas (GameSkinny seul) `[R]`. D'après le CGW, l'effet reste même une fois le combat fini `[R]`.
- Divergence : Thonky parle de deux joueurs atteints de « Fear » qui marchent lentement vers Ramuh avant son attaque en cercle. C'est la description de l'extrême (Chaos puis Séduction) ; le CGW et GameSkinny disent pour le brutal un joueur figé sur place, et l'effet Terreur des données dit la même chose. La fiche suit le CGW et GameSkinny, et écrit « un joueur (deux d'après un guide) ».
- Étincelle de foudre (*Thunderspark*) : attaque en cercle centrée sur Ramuh `[V]` (CGW, Thonky, GameSkinny). On l'évite en se tenant à la limite de portée du corps à corps (CGW) `[R]`.
- Frappe de choc (*Shock Strike*) : attaque de zone sur le tank qui tient Ramuh, sans incantation ni marque au sol ; dégâts modérés pour le tank, élevés pour les autres ; le groupe se tient à l'écart de ce tank (CGW seul) `[R]`. Les données donnent un rayon de 5 autour de la cible et aucune incantation `[O]`.
- Roulement de tonnerre (*Rolling Thunder*) : relie deux joueurs par un trait de foudre ; chacune de leurs actions les blesse (effet Causalité), et une incantation leur inflige des dégâts continus ; l'un des deux doit toucher trois orbes pour obtenir Parafoudre, ce qui rompt le lien `[V]` (CGW, Thonky ; description officielle de Causalité). Laisser au moins trois orbes au sol pour cela (CGW) `[R]`. GameSkinny suppose à tort qu'il faut s'écarter l'un de l'autre : non retenu.
- Arbitres gris (*Grey Arbiters*) : trois apparaissent autour de l'arène ; il faut les vaincre avant la fin de l'incantation d'Éclair du jugement `[V]` (CGW, Thonky, GameSkinny). Le groupe cesse d'attaquer Ramuh et passe sur eux aussitôt (CGW) `[R]`. Ils tirent en ligne droite sur des joueurs au hasard ; la ligne est annoncée par un trait de foudre peu visible, et on l'évite d'un pas de côté `[V]` (CGW, Thonky, GameSkinny, qui nomme l'attaque *Thunderbolt*). GameSkinny ajoute que Sentence aggravée (*Increased Sentence*) semble peser sur Éclair du jugement `[R]`.
- Éclair du jugement (*Judgment Bolt*) : la grande attaque de Ramuh, sur tout le groupe `[V]`. S'il reste un arbitre, toute l'équipe est mise K.-O. `[V]` (CGW ; GameSkinny ; Thonky : « you will not survive the battle », et les dégâts augmentent tant qu'un arbitre vit). Les arbitres tous vaincus, les guides divergent sur les dégâts restants : modérés (CGW), lourds (Gamer Escape, « heavy », seul écart relevé avec le texte du CGW sur ce tableau), environ 2 000 points en 2014 (GameSkinny), « a large amount » (Thonky).
- Moment : GameSkinny situe Éclair du jugement à 50 % de la vie de Ramuh ; aucune autre source lue ne donne de seuil pour le brutal `[?]`. D'autres arbitres peuvent revenir plus tard (Thonky ; GameSkinny en a vu un après Éclair du jugement) `[V]`.
- Aucune source du brutal ne demande de s'écarter pendant Tempête de foudre : la consigne « ne pas superposer les cercles » vient des guides de l'extrême. Pour le brutal, la fiche dit seulement que le cercle blesse aussi les voisins (GameSkinny).
- « Seule la foudre libère » : GameSkinny seul `[R]`.
- Aucune source lue ne demande d'échange de tank en brutal.
- L'ordre des attaques n'est donné par aucune source lue : la fiche les présente une par une, sans chronologie.

## arbre-extreme

Sources indépendantes : CGW, guide de Gamer Escape (première phase), FFXIV Info, XIVMine. FandomSpot pour le déblocage.

Déblocage :

- Quête « Les foudres du Patriarche fulgurant », donnée par Scarlet à Nouvelle Gridania (X:9.9 Y:11.4), après la quête d'épopée « Les protecteurs d'Éorzéa » `[V]` (données ; CGW ; FandomSpot ; FFXIV Info).
- Divergence : FFXIV Info ajoute qu'il faut avoir vaincu Léviathan et Moggle Mog XII en extrême. Les données ne donnent qu'une quête précédente, et le CGW comme FandomSpot ne demandent que « Les protecteurs d'Éorzéa » : la fiche ne retient pas cette condition.
- CGW, page de la quête : les extrêmes se lancent par la Recherche d'équipe plutôt que par l'outil de mission ; un groupe « sans restriction » (sans synchronisation de niveau) rend la quête facile `[R]`. CGW, page du défi : au niveau 70 et plus, bien équipé, le combat se fait seul ou en petit groupe sans synchronisation ; il reste conseillé de tuer les arbitres `[R]`.
- CGW : l'un des extrêmes les plus difficiles de A Realm Reborn, pour la coordination qu'il demande, surtout entre les deux tanks `[R]`.

Mécaniques :

- Tempête de foudre : des cercles sur des joueurs au hasard et sur le sol `[V]` (les quatre sources ; Gamer Escape : sept cercles, trois sur des joueurs et quatre au sol, chiffres marqués « à vérifier » par le wiki lui-même). Les dégâts d'un joueur dépendent du nombre de cercles où il se trouve et du nombre d'orbes au sol : on s'écarte pour ne jamais être dans deux cercles `[V]` (Gamer Escape, CGW, FFXIV Info, XIVMine). Il ne faut pas se trouver dans l'eau qui borde l'arène `[V]` (les quatre) : elle s'électrise quand la foudre frappe d'après le CGW (qui nomme les dégâts *Conductivity*) et Gamer Escape ; d'après FFXIV Info et XIVMine, la foudre fait bien plus mal à qui s'y tient. Les cercles tombés au sol laissent des orbes `[V]`.
- Orbes : trois orbes donnent Parafoudre `[V]`, pour 55 s (CGW, XIVMine) ou une minute (Gamer Escape). Tout orbe de plus donne Charge électrostatique : soins reçus réduits `[V]` (25 % par cumul d'après Gamer Escape ; trois cumuls au plus d'après FFXIV Info). Chaque orbe resté au sol augmente les dégâts de Ramuh `[V]` (CGW, Gamer Escape, FFXIV Info, XIVMine). D'après le CGW seul, les cercles de Tempête de foudre laissent eux aussi un cumul d'Électroconductivité à qui est touché, et Charge électrostatique inflige en plus des dégâts continus `[R]` ; la fiche signale le premier point « d'après un guide » et ne reprend pas le second.
- Frappe de choc : attaque de zone sur le joueur que Ramuh vise, elle tue un tank sans Parafoudre `[V]` (CGW, FFXIV Info, XIVMine ; Gamer Escape parle de dégâts massifs que Parafoudre réduit). Sans incantation ni marque : CGW seul `[R]`, que les données appuient (aucune incantation). D'après le CGW, elle traverse même les actions d'invulnérabilité des tanks `[R]`. Le joueur visé se tient à l'écart des autres (CGW) `[R]` ; Gamer Escape dit seulement que l'attaque est centrée sur le tank.
- Échange des tanks : le tank qui ne tient pas Ramuh ramasse trois orbes, obtient Parafoudre, puis reprend Ramuh avec Provocation ; l'autre fait de même quand l'effet du premier approche de sa fin, et ainsi tout le combat `[V]` (les quatre). Au tout début, le second tank ramasse ses trois orbes dès la première Tempête de foudre (CGW) `[R]`. Divergence sur le rythme : XIVMine prévient de ne pas échanger trop vite, faute d'orbes le moment venu ; le CGW fait ramasser et échanger à chaque nouvelle série d'orbes `[?]`. Ne pas ramasser plus de trois orbes : Charge électrostatique protège encore de Frappe de choc mais réduit les soins (CGW) `[R]`.
- Les autres joueurs ramassent les orbes en trop, sans en prendre plus de trois chacun, et en laissent assez pour les tanks et pour Roulement de tonnerre `[V]` (CGW, FFXIV Info, XIVMine). FFXIV Info : le tank annonce quand le groupe peut ramasser le reste `[R]`.
- Frappe chaotique : deux joueurs sont marqués d'un viseur (orange d'après le CGW seul), puis immobilisés (effet Chaos) ; quelques secondes plus tard ils marchent malgré eux vers Ramuh (Séduction), qui les tue avec Étincelle de foudre `[V]` (les quatre). Cibles : jamais le joueur que Ramuh vise `[V]` (CGW, XIVMine) ; le CGW précise « le plus éloigné et un autre au hasard » `[R]`. On les libère en les touchant avec le cercle de Tempête de foudre d'un autre joueur `[V]` (les quatre) ; un seul cercle : deux qui se recouvrent sur eux peuvent les tuer `[V]` (CGW, Gamer Escape). Les joueurs marqués vont à un point convenu d'avance, au sud, sur la terre ferme avant l'eau, pour qu'on les trouve tout de suite `[V]` (CGW : repère au sud du centre, hors de l'eau ; XIVMine : repère B à l'extrémité sud de la terre ferme ; FFXIV Info : un repère « sous » Ramuh, pas trop près ; Gamer Escape : un point de rendez-vous). Les groupes conviennent aussi d'un ordre de priorité pour savoir qui libère (FFXIV Info : cinq joueurs numérotés ; Gamer Escape : une « hiérarchie ») `[V]`. Le tank qui ne tient pas Ramuh peut être visé : le libérer tout de suite (CGW) `[R]`.
- Étincelle de foudre : cercle centré sur Ramuh, dégâts modérés, mortel sous Séduction `[V]` (CGW, Gamer Escape, FFXIV Info, XIVMine).
- Arbitres gris : six apparaissent au bord de l'arène `[V]` (CGW, FFXIV Info, XIVMine), quand Ramuh arrive vers 64 % de sa vie (CGW, XIVMine ; Gamer Escape dit 66 %). Il faut tous les vaincre avant Éclair du jugement, sinon toute l'équipe est mise K.-O. `[V]` (CGW, FFXIV Info, XIVMine). Un à la fois (XIVMine) ; en commençant par celui du sud puis dans le sens des aiguilles d'une montre (CGW seul) `[R]`. Ils tirent en ligne droite, à éviter d'un pas de côté `[V]` (CGW, XIVMine) ; leurs dégâts sont faibles (FFXIV Info) `[R]`. Ils lancent Sentence aggravée sur Ramuh, ce qui raccourcit le délai avant Éclair du jugement (CGW) `[R]`. Tempête de foudre, Frappe chaotique et Frappe de choc continuent pendant ce temps `[V]` (CGW, FFXIV Info, XIVMine) ; le tank qui tient Ramuh veille à ne toucher personne avec Frappe de choc (CGW) `[R]` ; rester en vie compte plus que quelques dégâts de plus (FFXIV Info) `[R]`. Un joueur qui n'est pas tank peut ramasser quelques orbes pour réduire les dégâts de Tempête de foudre, fréquente à ce moment (CGW) `[R]`.
- Éclair du jugement : dégâts modérés si les arbitres sont morts (CGW) `[R]`.
- Roulement de tonnerre : après Éclair du jugement (XIVMine ; CGW et FFXIV Info : dernière phase), deux joueurs sont reliés et reçoivent Causalité (chaque action les blesse) et Roulement de tonnerre (dégâts continus qui grandissent tant que le lien dure) `[V]` (CGW, XIVMine ; FFXIV Info pour le lien et les dégâts à chaque action). Un seul des deux ramasse trois orbes : Parafoudre rompt le lien `[V]` (CGW, FFXIV Info, XIVMine). Si les deux ramassent, les orbes viennent à manquer (FFXIV Info) ; lequel des deux : convenu d'avance (FFXIV Info : le numéro le plus élevé) `[R]`. Relié, éviter d'agir sauf urgence (FFXIV Info) `[R]`. Les deux joueurs ne sont jamais le tank qui tient Ramuh (FFXIV Info) `[R]`. Une Frappe chaotique suit aussitôt (XIVMine) `[R]`.
- Fin du combat : les mêmes attaques reviennent, Tempête de foudre plus souvent, ce qui rend le partage des orbes plus délicat `[V]` (CGW, XIVMine ; FFXIV Info et Gamer Escape : le manque d'orbes est la première cause d'échec). À 29 %, des arbitres qu'on ne peut pas viser apparaissent et ajoutent un peu de dégâts (CGW seul) `[R]`.
- Limite de temps : vers 11 minutes, Ramuh relance Éclair du jugement et met toute l'équipe K.-O. `[V]` (CGW, XIVMine) ; FFXIV Info juge cette limite large `[R]`.
- Placement : XIVMine pose un repère A juste au nord de Ramuh, où se tient le tank, et un repère B au sud pour les joueurs marqués `[R]`. D'après le CGW, les joueurs se tiennent sur la partie haute et circulaire près de Ramuh pour rester hors de l'eau `[R]`.
- Récompense : le coffre peut donner le Cor de Markab (*Markab Whistle*), une monture (CGW ; Base de données d'Éorzéa pour le nom français) `[V]`.
