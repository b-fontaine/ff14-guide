# Sources — fiche d'instance : Thok ast Thok (Ravana)

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Thok ast Thok est le défi contre Ravana, dans Heavensward. Deux versions existent, brutal et extrême, toutes deux sorties au patch 3.0 (2015). Aucune n'a été refaite : le seul changement officiel lu est celui du patch 6.1 (on peut être ranimé après une chute). Les guides de l'extrême datent de 2015 à 2017 et aucun ne dit avoir été revérifié au patch 7.58 ; ceux du brutal sont de 2015 (GameSkinny, FFXIV Info) ou non datés (CGW, Thonky). Les conseils datés (équipement à réunir, actions de joueur disparues) ne sont pas repris dans la fiche.

Le nom du boss n'est pas masqué par le jeu : la description officielle des deux missions nomme Ravana (voir thok-noms). La fiche le nomme donc, sans rien dire de l'histoire.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes des mises à jour 5.0 à 7.5 (les dix-huit notes des mises à jour majeures) | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ ; la 6.1 : `…/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/` ; la 6.0 : `…/topics/detail/ec1ebd5869e7f913e1e99a3e4f0db60e00c076c2/` | 2026-12-31 | 5.0 à 7.5 | Recherche de « Thok ast Thok » : deux mentions seulement (6.0 : coffres d'arme en extrême ; 6.1 : résurrection après une chute, brutal et extrême). Les notes des mises à jour intermédiaires (x.x1, x.x5…) n'ont pas été lues |
| Lodestone FR — Base de données d'Éorzéa, les deux défis | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/f55bdb9e34e/ , `…/83f028575c8/` | 2026-12-31 | « Version : mise à jour 7.58 » | Noms français, catégorie Défis |
| CGW — Thok ast Thok (Hard) | https://ffxiv.consolegameswiki.com/wiki/Thok_ast_Thok_(Hard) (lu en texte brut, `action=raw`) | 2026-12-31 | non daté (combat de 3.0) | Capacités, deux phases, l'attaque ultime, rotations |
| Thonky — Thok ast Thok (Hard), Trial Guide | https://www.thonky.com/final-fantasy-xiv/duties/thok-ast-thok-hard | 2026-12-31 | page non datée (site à jour du patch 7.55) | Déroulé du brutal, attaque par attaque |
| FFXIV Info — Ravana (Hard) Trial | https://www.ffxivinfo.com/?p=2662 | 2026-12-31 | non daté (écrit à la sortie, 2015) | Trois phases, durées d'incantation, placement |
| GameSkinny — FFXIV Heavensward: Ravana (Hard) Primal Fight Guide | https://www.gameskinny.com/tips/ffxiv-heavensward-ravana-hard-primal-fight-guide/ | 2026-12-31 | publié le 2015-06-25 | Liste des attaques d'après un enregistrement ; plusieurs descriptions hésitantes |
| CGW — Thok ast Thok (Extreme) | https://ffxiv.consolegameswiki.com/wiki/Thok_ast_Thok_(Extreme) (`action=raw`) | 2026-12-31 | non daté (combat de 3.0) | Tableau des capacités, six phases détaillées |
| GuideScroll — FFXIV Ravana Extreme Guide (par Yugl) | https://guidescroll.com/2015/06/ffxiv-ravana-extreme-guide/ (site injoignable, lu dans la copie de la Wayback Machine : `https://web.archive.org/web/2020/…`) | 2026-12-31 | juin 2015 | Les trois incarnations, l'ordre des attaques phase par phase, placements |
| Eldelphia's Blog — Bird Farming, Ravana Ex revision notes | https://eldelphia.wordpress.com/2017/01/25/bird-farming-ravana-ex-revision-notes/ | 2026-12-31 | 2017-01-25 | Aide-mémoire condensé d'un guide de midnightinsomnia.com (injoignable) |
| CGW — Lord of the Hive, Thok Around the Clock, Gods of Eld | https://ffxiv.consolegameswiki.com/wiki/Lord_of_the_Hive , `…/Thok_Around_the_Clock` , `…/Gods_of_Eld` (`action=raw`) | 2026-12-31 | 3.0 (infobox) | Quêtes de déblocage, donneur, quête précédente |
| Siliconera — How to Unlock Thok ast Thok (Extreme) in FFXIV | https://www.siliconera.com/how-to-unlock-thok-ast-thok-extreme-in-ffxiv/ | 2026-12-31 | non daté (récent) | Déblocage de l'extrême ; « players can run this Trial unsync'd » |
| XIVAPI v2, feuilles Action, Status, BNpcName, Quest, ContentFinderCondition, ContentFinderConditionTransient, Map, PlaceName, TerritoryType (en, fr) | https://v2.xivapi.com/api/search et `/api/sheet/…` ; carte : `/api/asset/map/d2fa/00` | 2026-12-31 | 7.58 | Noms français officiels, missions, description des missions, carte, forme des attaques |
| Cache du jeu du dépôt : quetes-jeu.json, missions.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Prérequis des quêtes, mission ouverte |

Lu mais non retenu : Eorzean Tavern « Thok ast Thok (Extreme) Trial Guide » (https://eorzeantavern.com/thok-ast-thok-extreme/, daté du 2026-12-27, « Current for Patch 7.58 ») : texte très général, qui contredit les autres sources sur deux points (huit phases « largement fixes » ; l'équipe serait perdue si le bouclier tient) sans rien détailler `[?]` ; rien n'en est repris. Illisibles : Gamer Escape (protégé contre la lecture automatique), BlueGartr (accès refusé), Guide Strats et Guildwork (pages introuvables ou vides), midnightinsomnia.com (injoignable). Non lues : les vidéos liées par les wikis.

## thok-noms

Noms officiels lus dans XIVAPI v2 `[O]`.

Lieu et ennemis :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Thok ast Thok | Thok ast Thok | PlaceName 2081 |
| Ravana | Ravana | BNpcName 3660 |
| moon gana | gana lunaire | BNpcName 3661 |
| spirit gana | gana spirituel | BNpcName 3662 |

Le boss est nommé par le jeu lui-même `[O]` : la description de la mission 86 (ContentFinderConditionTransient) parle de « leur dieu tutélaire, Ravana » et de « celui que l'on appelle le Maître des lames » ; celle de la mission 87 nomme aussi Ravana. La fiche reprend ce nom et ce surnom, et rien d'autre de ces descriptions.

Missions `[O]` (XIVAPI ContentFinderCondition, recoupé par le Lodestone) :

- 86 « Thok ast Thok (brutal) » (*Thok ast Thok (Hard)*) : niveau 53, synchronisé au niveau 54, pas de niveau d'objet requis, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS) ; territoire 432, `d2fa`.
- 87 « Thok ast Thok (extrême) » (*Thok ast Thok (Extreme)*) : niveau 60, niveau d'objet moyen 175, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS) ; territoire 446, `d2fa_2`.
- Il n'existe pas de version normale `[V]` : la recherche `Name~"Thok"` dans ContentFinderCondition ne rend que ces deux lignes `[O]` ; CGW présente le brutal comme le défi de l'épopée (« the story-mode Main Scenario trial ») `[R]`.
- Aucun des deux territoires ne porte le suffixe `_re` des combats refaits `[O]`.

Carte `[O]` (XIVAPI Map, lignes 256 et 404) : `d2fa/00`, « Thok ast Thok », SizeFactor 400, la même image pour les deux missions. L'arène y est un disque centré au milieu de l'image (50 %, 50 %), d'un rayon d'environ 3,9 % de l'image (mesuré sur l'image `[?]`). CGW : arène circulaire de 20 yalms de rayon `[R]`.

Quêtes `[O]` (XIVAPI Quest et cache du jeu) :

- 67151 « Un pari dangereux » (*Breaking into Hives*), genre « Chroniques ishgardaises » (l'épopée de Heavensward), Avant-pays dravanien : la quête d'épopée qui précède.
- 67152 « Le Maître des lames » (*Lord of the Hive*), niveau 53, même genre, Avant-pays dravanien, prérequis 67151. Donnée par Ysayle.
- 67153 « Les cimes de Sohm Al » (*Mourn in Passing*), même genre, prérequis 67152 : la quête d'épopée suivante.
- 67205 « Les yeux rivés au ciel » (*Heavensward*), même genre : la dernière quête de l'épopée de Heavensward (3.0).
- 67650 « Les Dieux d'autrefois » (*Gods of Eld*), niveau 60, genre « Primordiaux (Heavensward) », Ishgard, donnée par Torsefers, prérequis 67205.
- 67652 « La colère du Maître des lames » (*Thok Around the Clock*), niveau 60, genre « Primordiaux (Heavensward) », Refuge des roches, donnée par Unukalhai, prérequis 67205 et 67650.

Actions `[O]`. Les données portent trois séries pour ce combat : 3712 à 3742 et 5098 à 5127 (mêmes noms : Prélude du massacre, Massacre, Garde axiale…), et 3743 à 3778 (Élytres, Libérations). Les noms des deux premières sont ceux que les guides donnent au brutal, ceux de la troisième ceux de l'extrême. Laquelle des deux premières séries la mission 86 emploie aujourd'hui n'est dit par aucune source lue `[?]`.

| Anglais | Français | Ligne | Forme lue dans les données |
|---|---|---|---|
| Dragonfly Avatar | Incarnation de la libellule | 3712 | |
| Scorpion Avatar | Incarnation du scorpion | 3713 | |
| Beetle Avatar | Incarnation du scarabée | 3714 | |
| Blinding Blade | Lame aveuglante | 3715, 3743, 5098 | rayon 7 |
| the Seeing Tail | Garde axiale | 3716, 5099 | incantation de 1,5 s (brutal) |
| the Seeing Wing | Garde latérale | 3717, 5100 | incantation de 1,5 s (brutal) |
| the Seeing Left / Right / Wings | Élytre gauche / Élytre droit / Élytres bilatéraux | 3744, 3745, 3746 | incantation de 1,5 s (extrême) |
| Revengeance | Revengeance | 3718, 3747, 5101 | |
| Prelude to Slaughter | Prélude du massacre | 3719-3722, 5102-5105 | incantation de 15 s ; cercle de rayon 15, lignes de largeur 8, couronne jusqu'à 20 |
| Slaughter | Massacre | 3723-3726, 5106-5109 | incantation de 16 s ; ligne de largeur 8, cercle de rayon 12 |
| Swift Slaughter | Massacre rapide | 3741, 3742, 5123-5127 | incantation de 17 s ; couronne jusqu'à 20, cercle de rayon 15 |
| Tapasya | Tapasya | 3727, 3728, 3748, 3749 | cônes de portée 9 et 12 |
| Atma-Linga | Atma-Linga | 3729, 3750 | toute l'arène |
| Falling Laughter | Rire déstabilisant | 3730 | incantation de 10 s |
| Bloody Fuller | Entaille sanglante | 3731, 3763 | incantation de 5 s |
| Laughing Moon | Éclat lunaire | 3734, 3764 | |
| Chandrahas | Chandrahas | 3735, 3765 | toute l'arène |
| the Rose of Conviction | Rose de la conviction | 3736, 3766 | |
| the Rose of Conquest | Rose de la conquête | 3737, 3767 | cercle de rayon 6 |
| Pillars of Heaven | Piliers du ciel | 3738, 3768 | toute l'arène, incantation de 3 s |
| Surpanakha | Surpanakha | 3739, 3770 | cône (CastType 3), portée 40 |
| the Rose of Hate | Rose de la haine (3740) ; Rose de la célérité (3771, 5122) | | ligne de largeur 8, incantation de 3 s |
| Warlord Shell | Bouclier du Maître des lames | 3761 | incantation de 2 s |
| Warlord Flame | Flamme du Maître des lames | 3762 | toute l'arène |
| Laughing Rose | Rose rieuse | 3769 | cercle de rayon 6 |
| Prelude to Liberation | Prélude de la libération | 3772-3775 | incantation de 16 s ; cercle de rayon 15, lignes de largeur 8, cercles de rayon 12 |
| Liberation | Libération | 3776-3778 | incantation de 16 s ; cône de portée 40, cercles de rayon 12, lignes de largeur 16 |
| Swift Liberation | Libération rapide | 3751-3755 | incantation de 17 s ; lignes de largeur 8, cercles de rayon 12 |
| Final Liberation | Libération finale | 3757-3759 (la ligne 3756, l'incantation de 17 s, porte « Libération rapide » en français) | couronne jusqu'à 20, cercle de rayon 15 |
| Fire / Blizzard (des ganas) | Feu / Glace | 5129, 5130 | |

- *the Rose of Hate* a deux noms français dans les données, « Rose de la haine » et « Rose de la célérité », sans qu'on sache lequel le jeu affiche dans chaque version `[?]` : la fiche décrit cette attaque (une ligne droite) sans la nommer.
- La ligne 3756 (*Final Liberation*) porte « Libération rapide » en français, les lignes 3757 à 3759 « Libération finale » : la fiche écrit Libération finale, et signale que la barre d'incantation peut afficher autre chose `[?]`.
- Les rayons sont ceux des données, en unités du jeu. La forme (cercle, cône, couronne, ligne) se déduit du champ `CastType`, dont le sens n'est documenté par aucune source lue `[?]` : la fiche ne s'en sert que là où les guides décrivent la même forme.

Effets `[O]` (feuille Status) :

| Anglais | Français | Ligne | Description officielle |
|---|---|---|---|
| Prey | Marquage | 420 | « Fait l'objet du marquage d'un prédateur, qui sera transféré à un autre personnage s'il passe à proximité. » |
| Slippery Prey | Marquage impossible | 475 | « Il n'est plus possible d'être une proie et faire la cible d'un marquage. » |
| Blessing of Earth | Bénédiction de la terre | 683 | « Une barrière de terre réduit les dégâts subis. Si encore active à la fin de la durée d'effet, elle confère Bénédiction du feu. » |
| Blessing of Fire | Bénédiction du feu | 684 | « Les dégâts infligés et les chances de critiques sont augmentés. » |
| Directional Parry | Parade directionnelle | 680 | « Les chances de parade sont augmentées contre les attaques venant d'une direction précise. » |
| Burns | Brûlure | 250 | « Des dégâts périodiques de feu sont subis. » |
| Slow | Lenteur | 9 | temps de lancement et de recharge allongés |
| Vulnerability Up | Vulnérabilité augmentée | 64 | « Les dégâts reçus sont augmentés. » |
| Physical Vulnerability Up | Vulnérabilité physique augmentée | 56 | |
| Esuna (action de soigneur) | Guérison | Action 7568 | |

- Plusieurs effets portent le même nom anglais dans les données (Marquage, Brûlure, Lenteur, Vulnérabilité augmentée) : la ligne citée est la première, sans certitude que ce soit celle du combat `[?]`. Seules Bénédiction de la terre, Bénédiction du feu, Parade directionnelle et Marquage impossible sont uniques.
- La jauge que les guides appellent *Bloodlust* (affichée sous le nom de la mission) : son nom français n'a pas été lu dans les données `[?]` ; la fiche écrit « la jauge affichée sous le nom du défi ».

## thok-brutal

Thok ast Thok (brutal) (*Thok ast Thok (Hard)*), mission 86 : niveau 53, synchronisé au niveau 54, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS) `[O]` (Lodestone, XIVAPI).

- Refonte : aucune. Les notes officielles des mises à jour majeures 5.0 à 7.5 ne citent le brutal qu'une fois `[O]` : au patch 6.1, « il est désormais possible d'être ressuscité après une chute entraînant un KO » dans Thok ast Thok (brutal) et (extrême). Les guides de 2015 qui disent qu'un joueur tombé est perdu pour le combat (GameSkinny, FFXIV Info) sont donc dépassés sur ce point. Le territoire ne porte pas le suffixe `_re` `[O]`. Les notes intermédiaires n'ont pas été lues `[?]`.
- Déblocage : quête d'épopée « Le Maître des lames » (*Lord of the Hive*), niveau 53, donnée par Ysayle dans l'Avant-pays dravanien `[O]` (voir thok-noms) `[V]` (CGW `req-quest` et page de la quête : « type = main scenario », « unlocks : Thok ast Thok (Hard) » ; Thonky ; FFXIV Info). La quête d'épopée suivante l'exige `[O]` : le défi est sur le chemin de l'épopée de Heavensward.
- Malgré le mot « brutal », le défi n'est pas plus difficile qu'un autre défi de l'épopée, et se réussit sans le connaître `[R]` (CGW, page de la quête : « not actually more difficult than any other story-mode trial »).
- Renforts : l'infobox de CGW n'en mentionne pas (pas de `modes = duty support`, présent sur les pages des défis qui en ont) `[?]` (argument par le silence ; la fiche n'en déclare pas).
- La jauge : une jauge (*Bloodlust*) s'affiche sous le nom du défi ; tous les 100 points, Ravana gagne un bonus de dégâts qui se cumule, ce qui presse le groupe d'en finir `[R]` (CGW : « counts as a soft-enrage »).
- De face : Ravana frappe devant lui ; le tank le tient dos au groupe et personne d'autre ne passe devant `[V]` (CGW : « Ravana cleaves, keep him facing away from the raid » ; Thonky : « other party members should avoid being in front of Ravana »).
- Garde latérale (*the Seeing Wing*) et Garde axiale (*the Seeing Tail*) : Ravana se protège quelques secondes, sur ses deux flancs (Garde latérale) ou devant et derrière (Garde axiale) ; qui le frappe de ces côtés reçoit de faibles dégâts en retour `[V]` (Thonky, qui donne les côtés ; CGW, sous le nom « Revenge » : 5 s, « negligible damage… can generally be ignored »). Quels côtés pour quel nom ne vient que de Thonky `[R]`.
- Prélude du massacre (*Prelude to Slaughter*) : une très longue incantation (15 s `[O]` ; FFXIV Info : « 15 second cast time »), qui ne fait rien avant sa fin `[V]`. Puis trois temps `[V]` (CGW, Thonky, FFXIV Info, GameSkinny) : (1) un coup près de lui ; (2) il disparaît et des lignes de feu traversent l'arène en laissant des endroits sûrs ; (3) tout le bord de l'arène est frappé, le centre est sûr. Le premier temps diverge `[?]` : un grand cercle autour de lui pour CGW (« large melee AoE, negligible damage ») et FFXIV Info (qui ajoute une projection), les côtés que ses épées désignent pour Thonky, une projection sur toute l'arène pour GameSkinny. La fiche dit de s'écarter de lui à la fin de l'incantation.
- Massacre (*Slaughter*) : même longue incantation (16 s `[O]`). (1) un coup en ligne devant et derrière lui, qui repousse `[R]` (CGW ; Thonky : « avoid being on the sides where his swords are pointing » ; FFXIV Info : « his knockback attack from before ») ; (2) une croix de lignes de feu qui explose, puis reste au sol et inflige Brûlure à qui marche dedans `[V]` (CGW, Thonky, GameSkinny) ; (3) en même temps, deux joueurs sont marqués et portent un grand cercle qui les suit et blesse fort tous ceux qui s'y trouvent : ils vont chacun dans un quart différent de l'arène, à l'opposé l'un de l'autre, et les autres joueurs dans les quarts restants `[V]` (CGW : « spread to opposite sides of the arena and other players should run out of the circle » ; Thonky : « each pick a different corner » ; FFXIV Info). FFXIV Info : les dégâts du cercle augmentent avec le nombre de joueurs dedans `[R]`. CGW : le cercle explose deux secondes après la croix `[R]`.
- Dans la première partie, Ravana n'emploie que ces deux enchaînements `[V]` (CGW « Phase 1 » ; FFXIV Info « a warm up phase »).
- Les ganas : vers 60 % de la vie de Ravana (CGW ; « around 65% » pour FFXIV Info ; « when Ravana's Bloodlust gauge reaches 60 » pour Thonky `[?]`), des papillons arrivent, les ganas spirituels (*spirit gana*) et les ganas lunaires (*moon gana*), qui ont plus de vie `[V]` (CGW, Thonky, FFXIV Info). Ravana ne peut plus être blessé pendant ce temps `[R]` (FFXIV Info seul). Chaque gana finit par incanter Rire déstabilisant (*Falling Laughter*) : si l'incantation aboutit, il plante une épée dans le sol `[V]` (les trois ; GameSkinny inverse et fait sortir les ganas des épées `[?]`, non repris). Priorité : les ganas lunaires d'abord `[V]` (CGW : « these take priority » ; Thonky : « always kill Moon Ganas first ») ; FFXIV Info dit de les prendre dans l'ordre d'apparition `[?]` (non repris). CGW : deux ganas lunaires, à des moments différents ; environ 80 secondes en tout `[R]`.
- L'attaque ultime : Ravana incante Entaille sanglante (*Bloody Fuller*), soulève tous les joueurs, qui ne peuvent plus agir, et frappe une fois par épée plantée avec Éclat lunaire (*Laughing Moon*), chaque coup ajoutant un cumul de Vulnérabilité augmentée ; puis Chandrahas, de gros dégâts sur tout le groupe `[V]` (CGW, Thonky, FFXIV Info, GameSkinny). Trois épées ou plus : l'équipe est très probablement perdue `[V]` (CGW : « 3 or more swords… most likely cause a wipe » ; FFXIV Info : « you can survive one or two »).
- Après l'attaque ultime : des pans de la palissade qui entoure l'arène ont disparu, et l'on peut tomber par ces brèches `[V]` (CGW, Thonky, FFXIV Info, GameSkinny). Un joueur tombé peut désormais être ranimé `[O]` (notes 6.1).
- Piliers du ciel (*Pillars of Heaven*) : des dégâts sur tout le groupe et une projection loin de Ravana ; il faut avoir un pan de palissade intact dans le dos `[V]` (CGW : « make sure you will get knocked back into the wall » ; Thonky ; FFXIV Info ; GameSkinny). Plus on est loin de Ravana, moins on reçoit de dégâts `[R]` (Thonky). FFXIV Info conseille de tenir Ravana au centre dans cette partie `[R]`.
- Surpanakha : un joueur est marqué d'une icône rouge au-dessus de la tête et Ravana lance vers lui des attaques répétées, qui blessent aussi ceux qui sont sur leur trajet `[V]` (CGW : « throws linear AoE towards them… minimum of 3 » ; Thonky : « repeated hits » ; FFXIV Info). La cible est d'ordinaire le second tank, à défaut le second joueur en inimitié `[V]` (CGW, Thonky, FFXIV Info). Elle s'écarte des autres et se protège `[V]` (Thonky, FFXIV Info). CGW : 3 coups la première fois, 10 la seconde `[R]`. Forme `[?]` : lignes pour CGW, cône d'après les données et GameSkinny. GameSkinny ajoute que l'attaque abîme la palissade `[?]` (non repris, source hésitante).
- Les orbes : Ravana lance une attaque en ligne droite, facile à éviter (*the Rose of Hate*), pendant que quatre orbes apparaissent, chacun relié à un joueur ; un orbe touché explose, blesse fort et inflige Vulnérabilité augmentée à ceux qui sont près `[V]` (CGW, Thonky, FFXIV Info, GameSkinny). Que faire `[?]`, les guides divergent : CGW demande aux joueurs reliés de s'écarter et de prendre eux-mêmes leur orbe ; Thonky et FFXIV Info de fuir son orbe sans le toucher, loin du groupe ; FFXIV Info : les orbes disparaissent au bout d'une dizaine de secondes. Point commun : s'éloigner des autres. L'incantation s'appelle Rose de la conviction (*the Rose of Conviction*) et l'explosion Rose de la conquête (*the Rose of Conquest*) d'après les données `[O]` et le guide de l'extrême de CGW ; la page du brutal de CGW écrit « Rose of Hate/Rose of Conquest ».
- Massacre rapide (*Swift Slaughter*) : longue incantation (17 s `[O]`). Quatre joueurs sont marqués d'épées numérotées ; Ravana fonce sur chacun dans l'ordre, en blessant aussi ceux qui sont sur son chemin : les joueurs marqués s'écartent les uns des autres, les autres ne se tiennent pas entre Ravana et eux `[V]` (Thonky : « numbered swords… in the order » ; CGW : « spread around the room » ; FFXIV Info : « four players… and anyone inbetween »). Puis le bord de l'arène est frappé (aller au centre), puis le centre (aller au bord) `[V]` (CGW, Thonky, FFXIV Info) ; le cercle central projette ceux qu'il touche `[R]` (Thonky).
- Atma-Linga : des dégâts sur tout le groupe, parfois deux fois de suite `[V]` (CGW, GameSkinny).
- Lame aveuglante (*Blinding Blade*) et Tapasya : coups portés devant lui, forts sur le tank `[R]` (GameSkinny seul pour le brutal ; les données portent les deux actions dans la série du brutal `[O]`).
- Rythme de la seconde partie `[R]` (CGW seul) : Ravana alterne deux postures. Offensive : Massacre rapide puis Massacre. Défensive : Piliers du ciel, Surpanakha (3 coups), la ligne et les orbes, Surpanakha (10 coups), Piliers du ciel. Entre les deux, Atma-Linga. Il n'emploie plus Prélude du massacre.
- Positions : aucune source ne situe Ravana, les lignes de feu ni les brèches dans l'arène ; seuls repères lus, le centre et le bord, les « quarts » laissés par la croix de feu, et FFXIV Info qui tient Ravana au centre après l'attaque ultime.

## thok-extreme

Thok ast Thok (extrême) (*Thok ast Thok (Extreme)*), mission 87 : niveau 60, niveau d'objet moyen 175, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS) `[O]` (Lodestone, XIVAPI).

- Refonte : aucune lue. Notes officielles : coffres d'arme ajoutés au butin (6.0), résurrection possible après une chute (6.1) `[O]`. Les guides datent de 2015 (GuideScroll), 2017 (Eldelphia) ou ne sont pas datés (CGW) : aucun ne dit avoir été revérifié au patch 7.58.
- Déblocage : quête « La colère du Maître des lames » (*Thok Around the Clock*), donnée par Unukalhai au Refuge des roches (*The Rising Stones*) `[O]` `[V]` (CGW, Siliconera, GuideScroll). Elle demande d'avoir fini l'épopée de Heavensward (« Les yeux rivés au ciel ») et la quête « Les Dieux d'autrefois » (*Gods of Eld*), donnée par Torsefers à Ishgard `[O]` (voir thok-noms) `[V]` (CGW ; Siliconera). GuideScroll (2015) : « Requires: Bismarck Extreme » `[?]`, contredit par les prérequis actuels des données (non repris).
- Il suffit de réussir le défi, de n'importe quelle façon, pour finir la quête ; sans synchronisation de niveau, avec des joueurs de niveau supérieur, il devient très facile `[V]` (CGW, page de la quête : « only need to complete the trial using any means… Unrestricted Party » ; Siliconera : « unsync'd, which makes this fight a walk in the park »).
- L'arène : un disque de 20 yalms de rayon, entouré d'une palissade de bois dont des pans tombent en cours de combat ; un joueur qui tombe meurt `[R]` (CGW) et peut être ranimé `[O]` (notes 6.1 ; CGW : « their corpse returning to the arena after a short delay »). Limite de temps : 10 minutes `[R]` (CGW : « hard enrage timer of 10 minutes »).
- La jauge et les incarnations : le combat ne suit pas la vie de Ravana mais une jauge (*Bloodlust*) affichée sous le nom du défi ; à 100, Ravana change d'incarnation `[V]` (CGW ; GuideScroll : « The Bloodlust meter under the Duty objective indicates progress to the next phase »). Elle monte avec le temps et avec les dégâts infligés (8 points par pour cent de vie, CGW `[R]`), sauf exceptions : dans la première phase elle ne monte pas seule, et dans la phase des ganas seulement avec le temps (CGW `[R]`) ; GuideScroll dit qu'on ne peut pas hâter les phases du scorpion `[?]` (les deux ne se recouvrent pas). Chaque changement donne à Ravana un bonus de dégâts définitif `[R]` (CGW).
- Trois incarnations `[V]` (CGW, GuideScroll) : Incarnation de la libellule (*Dragonfly Avatar*), l'état de départ, sans force ni faiblesse ; Incarnation du scorpion (*Scorpion Avatar*), où il rougeoie, porte deux épées immenses, frappe plus fort et reçoit plus de dégâts (50 % de plus dans les deux sens, CGW `[R]`) ; Incarnation du scarabée (*Beetle Avatar*), où il devient argenté, perd épées et ailes, et reçoit moins de dégâts (moitié moins, CGW `[R]`).
- Ordre `[V]` (CGW phases 1 à 6, GuideScroll phases 1 à 7) : libellule, scorpion, libellule (avec les ganas et l'attaque ultime), scarabée, scorpion, puis la boucle libellule, scarabée, scorpion jusqu'à la fin.
- Lame aveuglante (*Blinding Blade*) : un coup devant lui dont les dégâts se partagent entre ceux qu'il touche ; les deux tanks se tiennent ensemble devant Ravana `[V]` (CGW : « a stack cleave » ; GuideScroll : « mitigate… by stacking two tanks in front of Ravana or by turning Ravana into the party »).
- Élytre gauche, Élytre droit, Élytres bilatéraux (*the Seeing Left / Right / Wings*) : Ravana pare sur trois de ses quatre côtés (Parade directionnelle). Le seul côté ouvert est à l'opposé du nom : Élytre gauche, on attaque par sa droite ; Élytre droit, par sa gauche ; Élytres bilatéraux, de face `[V]` (CGW ; GuideScroll, dans les mêmes termes). Frapper un côté protégé déclenche Revengeance : des dégâts, une projection et Lenteur `[V]`, que les soigneurs peuvent retirer `[R]` (CGW : « cleanse-able »). Ravana continue de se tourner vers le tank `[R]` (CGW). CGW : rengainer son arme le temps de rejoindre le bon côté ; le tank principal ne frappe pas, sauf pour Élytres bilatéraux `[R]`.
- Tapasya : un fort coup devant lui, suivi deux secondes après de deux autres cônes dans la même direction, sans marque au sol ; le tank se décale sur le côté après le premier coup `[V]` (CGW ; GuideScroll : « avoid the second strike by moving to the side »).
- Atma-Linga : des dégâts sur tout le groupe, inévitables `[V]` (CGW, GuideScroll).
- Première phase : ces quatre attaques en boucle jusqu'à 87,5 % de la vie de Ravana `[V]` (CGW ; GuideScroll : 87 %).
- Prélude de la libération (*Prelude to Liberation*), en scorpion : longue incantation (16 s `[O]`) pendant laquelle il faut le frapper le plus possible, puisqu'il reçoit plus de dégâts `[R]` (GuideScroll : « a burn phase »). Puis : (1) un grand cercle autour de lui, à quitter vers le bord `[V]` (CGW ; GuideScroll : « running to the edge of the arena ») ; (2) des lignes visant des joueurs et des flaques de feu (Brûlure) là où ils se tenaient : tout le monde se regroupe au centre pour que lignes et flaques se superposent `[V]` (CGW : « stack together during the line AoEs » ; Eldelphia : « immediately run to the center ») ; quatre flaques pour CGW, trois pour Eldelphia `[?]` ; (3) cinq joueurs portent un grand cercle : s'écarter `[V]` (CGW : « five 15y radius spread circles » ; GuideScroll : « Liberation Circles »).
- Libération (*Liberation*) : longue incantation (16 s `[O]`), puis un coup qui couvre tout sauf son dos : se placer derrière lui pendant l'incantation `[V]` (CGW : « 270-degree… from Ravana's front… stand behind » ; GuideScroll ; Eldelphia). Ravana se tourne vers le tank jusqu'au début de l'incantation `[R]` (CGW). Puis Ravana et ses doubles atterrissent au bord de l'arène, chacun avec un cercle à l'atterrissage : attendre au centre `[V]` (CGW : quatre doubles ; Eldelphia : Ravana et trois doubles `[?]`). Ils traversent ensuite l'arène par le centre, l'un après l'autre, dans l'ordre de leur arrivée `[V]` (CGW, GuideScroll). Le chemin `[?]`, les guides divergent dans le détail : CGW, se placer à côté du premier arrivé, puis tourner vers les suivants une fois sa charge passée ; Eldelphia, aller du côté vide quand le deuxième atterrit ; GuideScroll, longer le bord en évitant les charges, l'ordre étant toujours celui des aiguilles d'une montre ou l'inverse.
- Bouclier du Maître des lames (*Warlord Shell*), au retour en libellule : Ravana se couvre pour 20 secondes d'une barrière (Bénédiction de la terre) qui absorbe les dégâts ; si elle tient jusqu'au bout, il gagne Bénédiction du feu `[V]` `[O]` (CGW ; GuideScroll ; description officielle de l'effet). Conséquence `[?]` : dégâts très augmentés pour CGW, une attaque à plus de 20 000 points avec projection (Flamme du Maître des lames) pour GuideScroll. Pendant ce temps il lance deux Élytres de suite `[V]` (CGW, liste de GuideScroll).
- Les ganas (extrême) : une fois le bouclier brisé, cinq vagues de ganas tombent du ciel : 4 spirituels ; 1 lunaire et 1 spirituel ; 2 spirituels ; 1 lunaire et 1 spirituel ; 2 spirituels `[R]` (CGW). Les tuer avant qu'ils ne finissent Rire déstabilisant, sinon ils laissent une épée `[V]` (CGW, GuideScroll). Les ganas lunaires, qui ont bien plus de vie, d'abord `[R]` (CGW).
- L'attaque ultime (extrême) : après deux Atma-Linga de suite (Eldelphia, liste de GuideScroll), Ravana incante Entaille sanglante puis Chandrahas : le groupe est soulevé une quinzaine de secondes et reçoit de gros dégâts ; chaque épée ajoute un coup (Éclat lunaire) et un cumul de Vulnérabilité augmentée `[V]` (CGW, GuideScroll, Eldelphia) ; le cumul dure 3 minutes `[R]` (GuideScroll). Trois pans de la palissade sont détruits `[R]` (CGW).
- Piliers du ciel, en scarabée : dès l'atterrissage, se placer devant un pan de palissade intact ; l'attaque projette loin du centre et fait d'autant plus mal qu'on est près de Ravana `[V]` (CGW : « hug one of the wooden barriers » ; GuideScroll ; Eldelphia).
- Rose rieuse (*Laughing Rose*), aussitôt après : un joueur est marqué de blanc (gris pour Eldelphia) ; les dégâts se partagent, tout le groupe court au centre se serrer `[V]` (CGW, GuideScroll, Eldelphia).
- Surpanakha (extrême) : un joueur reçoit Marquage (*Prey*), qui se transmet en touchant un autre joueur ; l'ancien porteur reçoit Marquage impossible et ne peut plus le reprendre `[R]` `[O]` (CGW ; descriptions officielles). Ravana lance ensuite sur le porteur une longue série de coups qui touchent autour de lui : il faut passer le Marquage au tank principal, qui se tient à l'opposé du groupe pour le reste de la phase `[V]` (CGW : « carefully passed to the main tank, who will stay on the opposite side » ; GuideScroll : « pass prey to the MT » ; Eldelphia : « give to tank »). Six secondes de délai avant le premier coup `[R]` (CGW).
- Rose de la conviction (*the Rose of Conviction*) : cinq orbes apparaissent autour de Ravana et se relient à cinq joueurs autres que le tank principal ; un orbe touché explose et inflige Vulnérabilité augmentée `[R]` (CGW). Tout le groupe tourne ensemble le long du bord pour les fuir, le tank tournant dans le même sens de son côté `[V]` (CGW ; GuideScroll : « run along the edge of the arena as a group » ; Eldelphia : « gather up, run clockwise »). Puis une attaque en ligne droite vers le tank (*the Rose of Hate*) `[V]` (CGW, GuideScroll).
- Libération rapide (*Swift Liberation*), au second scorpion : longue incantation (17 s `[O]`). Quatre joueurs sont marqués d'une à quatre épées ; Ravana fonce sur eux dans l'ordre, chaque charge partant de là où la précédente a fini, et inflige Vulnérabilité physique augmentée à ceux qu'il touche `[V]` (CGW, GuideScroll). Méthode `[V]` dans son principe : chaque numéro va à un point convenu d'avance sur le bord (les quatre points cardinaux, numérotés dans l'ordre, pour CGW ; nord, est, sud… pour GuideScroll), de sorte que Ravana fasse le tour de l'arène ; les joueurs sans marque se tiennent au centre, et un joueur marqué y revient dès qu'il a été touché. Puis deux lignes de feu en croix coupent l'arène en quatre quarts, et quatre joueurs portent un grand cercle : s'écarter le long du bord, deux joueurs par quart au plus `[V]` (CGW ; GuideScroll : « assign two people to each area »). La page de CGW place une couronne puis un cercle central à la fin de cette attaque dans son déroulé, mais à la fin de Libération finale dans son tableau `[?]` : la fiche suit le tableau, que GuideScroll recoupe.
- Libération finale (*Final Liberation*) : deux joueurs reçoivent Marquage ; Ravana et un double foncent chacun sur l'un d'eux, puis une seconde fois huit secondes plus tard, sur ceux qui portent alors le Marquage, en partant de là où la première charge a fini ; entre-temps trois joueurs portent un grand cercle `[V]` (CGW, GuideScroll). Les deux porteurs vont à deux bords opposés, les autres hors de l'axe qui les relie `[V]` (CGW : « opposite edges » ; GuideScroll : points A et C, le reste en B). Qui reprend le Marquage avant la seconde charge `[?]`, les guides divergent : deux joueurs sans cercle pour CGW, deux des trois joueurs à cercle pour GuideScroll ; les deux font ensuite se décaler les nouveaux porteurs le long du bord, et CGW dit lui-même qu'il existe plusieurs méthodes. Les premiers porteurs reviennent au centre après la première charge `[R]` (CGW). Fin : une couronne qui épargne le centre, puis un cercle au centre : rester au centre, puis en sortir aussitôt `[V]` (tableau de CGW : « a static donut AoE in the arena's center, then a 15y radius static circle AoE » ; GuideScroll : « when the Lunar Dynamo goes off, run out of the center immediately »).
- La boucle : ensuite libellule (de nouveau le Bouclier du Maître des lames, sans ganas, avec davantage d'Atma-Linga, GuideScroll `[R]`), scarabée, puis scorpion, où Ravana lance deux des quatre Libérations au hasard `[V]` (CGW : « randomly cast two of the four types » ; GuideScroll : « Random Liberation »).
- Positions : aucune source ne place précisément Ravana ni ses doubles ; repères lus : le centre, le bord, les points cardinaux convenus pour Libération rapide, les pans de palissade intacts.
