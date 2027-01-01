# Sources — fiche d'instance : deuxième combat des Accords d'Éden

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Deuxième des quatre combats du deuxième palier d'Éden, le raid à 8 joueurs de Shadowbringers (niveau 80, patch 5.2).

**`SPOILER`** : ce fichier nomme le combat, ses adversaires, des personnages et des quêtes de la série. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Eden's Verse: Furor | https://ffxiv.consolegameswiki.com/wiki/Eden%27s_Verse:_Furor (`action=raw`) | 2027-01-01 | combat de 5.2 | Normal, attaque par attaque |
| CGW — Eden's Verse: Furor (Savage) | https://ffxiv.consolegameswiki.com/wiki/Eden%27s_Verse:_Furor_(Savage) (`action=raw`) | 2027-01-01 | 5.2, Écho de 20 % à jour | Sadique, déroulé complet |
| CGW — Patch 5.2, 5.3, 5.4 | `https://ffxiv.consolegameswiki.com/wiki/Patch_5.2`, `…/Patch_5.3`, `…/Patch_5.4` (`action=raw`) | 2027-01-01 | 5.2 à 5.4 | Adresses des notes officielles |
| Game8 — 共鳴編2層の攻略方法 | https://game8.jp/ff14/321595 | 2027-01-01 | 5.2 (page revue en 2025-11) | Normal, en japonais, captures |
| Game8 — エデン零式共鳴編2層の攻略 | https://game8.jp/ff14/322833 | 2027-01-01 | 5.2 (page revue en 2025-11) | Sadique, en japonais, schémas |
| ゲーム乱舞 — エデン共鳴編【2層】 | https://gameranbu.jp/ff14/1852fd04f5184ba22b44 | 2027-01-01 | 2020-02-21 (5.2) | Normal, en japonais |
| ゲーム乱舞 — エデン零式 共鳴編【2層】 | https://gameranbu.jp/ff14/752f14efe5f308ed0307 | 2027-01-01 | 2020-02-22 (5.2) | Sadique, en japonais |
| cactbot, `e6n.txt`, `e6n.ts`, `e6s.txt` | https://github.com/OverlayPlugin/cactbot/tree/main/ui/raidboss/data/05-shb/raid | 2027-01-01 | 5.2 et suivants | Outil tiers, lu pour l'ordre des attaques et les durées |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/cdc9ff33eff/ , `…/8e7439e713d/` | 2027-01-01 | 7.58 | Conditions, butin en français, Écho |
| Lodestone — notes 5.2, 5.21, 5.25, 5.3, 5.31, 5.35, 5.4, 5.41, 5.45, 5.5, 5.57, 5.58, 6.0 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/b0151eaed1faecb46061b947cf9c08bed75d230d` (5.2), `…/b1a1fb2c812285a29a27bf477b0c895c78666296` (5.25) ; les autres adresses sont sur les pages de patch de CGW | 2027-01-01 | 5.2 à 6.0 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, DawnContent, Map, Quest, Action, Status, BNpcName, PlaceName, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/n4g6/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles, carte |

Non lus : Prima Games, Twinfinite et PC Invasion refusent la lecture automatique (403 ou renvoi vers Prima) ; Blue Academy et Tuufless n'ont pas de page sur ce combat. Les notes postérieures à 6.0 n'ont pas été relues : l'état actuel est lu dans les données et sur le Lodestone, à jour de 7.58.

## accords2-notes

Notes officielles `[O]` :

- 5.2 (2020-02-18) : ajout du palier, niveau 80, après la quête « Away with the Faerie ». Les coffres du normal donnent des jetons, à échanger auprès de Ghul Gul, Amh Araeng (X:26.6 Y:16.4) ou de Yhal Yal, Eulmore (X:10.0 Y:11.5), un par combat et par semaine à l'époque.
- 5.2, sadique : IL 475 pour ce combat, 90 minutes ; parler à Lewrey, Amh Araeng (X:26.8 Y:16.4), après une quête dont la note masque le nom. L'IL et les rôles ne sont pas contrôlés pour un groupe complet ; le Lodestone le dit toujours en 7.58.
- 5.25 : corrections, sans effet sur les mécaniques (affichage des ennemis en sadique, familiers renvoyés aussitôt invoqués).
- 5.3 : plus de limite par semaine sur les récompenses du normal.
- 5.31, sadique : deux coffres toujours présents, plus de limite par semaine, ni sur les coffres ni sur l'entrée ; accès direct à n'importe quel combat du palier.
- 5.41 : Écho de 10 % en sadique, dès l'entrée, sans augmenter après une défaite. 5.45 : 15 %.

État en 7.58 `[O]` : Écho de 20 % dans les données (InstanceContentBuff 6 : 20 au départ, 0 par défaite) et « utilisé par défaut » sur le Lodestone ; la note qui passe de 15 à 20 % n'a pas été trouvée. Les deux missions sont dans l'outil de mission (`IsInDutyFinder`). Le champ `ReqInstance` du sadique vaut 30089 (le premier combat sadique), alors que la note 5.31 annonce l'accès direct : la fiche suit la note, et l'écart est signalé `[?]`. Aucune note lue ne retouche les mécaniques.

## accords2-noms

Missions `[O]` (ContentFinderCondition), `SPOILER` : 719 « Les Accords d'Éden - Fureur » (*Eden's Verse: Furor*), niveau 80, IL 455, 90 minutes, dans la mission aléatoire des raids normaux ; 720, la même « (sadique) », IL 475, 90 minutes. 8 joueurs. Pas de Renforts : aucune ligne de DawnContent ne cite ces missions. Plafond d'équipement : pas de plafond propre, mais le niveau 80 plafonne à 530 (ParamGrow).

Adversaires, `SPOILER` (InstanceContentTextData 24500) : « Vaincre Garuda et Ifrit » (*Defeat Garuda and Ifrit*) `[O]`. Ils fusionnent ensuite en Raktapaksa (dialogue 24510, et liste des boss du Lodestone) `[O]`. Le jeu masque ce troisième nom dans son premier dialogue (« ??? », CGW).

Ce que la fiche tait ou masque :

- le titre, masqué par `titre_revelateur` : la base ne liste pas les noms des combats d'Éden, jugés révélateurs ;
- les trois adversaires : la fiche écrit « Le boss », « l'adversaire de vent », « de feu », « le dernier adversaire ». Pas de `revelateur` : les deux premiers noms servent à d'autres guides du site, qui seraient masqués. La fusion n'est pas racontée ;
- la quête du combat, celles qui suivent et leurs PNJ ; le lieu (Bassin cendreux, *Ashfall*) ;
- les deux malédictions du sadique, dont le nom français désigne les adversaires : « marque rouge », « marque verte » ;
- Panache radiant (*Radiant Plume*), Éruption (*Eruption*) et Rugissement ardent (*Inferno Howl*), décrits sans être cités : ce sont des attaques connues d'un des adversaires.

Déblocage du normal `[O]` (Quest) :

- La série commence par « Le vrai visage du premier reflet » (*In the Middle of Nowhere*, 68791), soldat zélé, Cristarium, après « Porteurs d'ombre » (*Shadowbringers*, 69190).
- « Nouvelles inconnues » (*Away with the Faerie*, 69323), Yalfort, Amh Araeng X:26.8 Y:16.7, ouvre le palier, sans combat. Une seule quête préalable : « À la recherche de sa propre voie » (68796), fin du premier palier. La fiche la cite en texte : en étape `quete`, le titre masqué aurait masqué son nom sur tout le site.
- Puis, `SPOILER`, « Tonnerre sur la plaine » (*Blood and Thunder*, 69324, Gaïa, premier combat, INSTANCEDUNGEON0 = 30088) et « Tempête ardente » (*Into the Firestorm*, 69325, Urianger, ce combat, 30090), confirmé par CGW et ゲーム乱舞 `[V]`. « Jardin d'espoir » (*Life Finds a Way*, 69328, Ryne) vient après le quatrième combat.

Déblocage du sadique : aucune quête ne porte la mission 30091 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Lewrey `[O]`, après « Jardin d'espoir » (CGW) `[R]`.

Carte `[O]` : n4g6/00 pour les deux missions, SizeFactor 400, un disque clair centré de 7,8 % de l'image, soit 40 unités de diamètre ; CGW donne un rayon de 20 `[V]`, entouré d'un mur mortel `[R]`.

Attaques `[O]` (Action ; rayon ou largeur en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Tempête déchaînée (normal), Tempête dévastatrice (sadique) | Superstorm | 19415, 19447 | toute l'arène |
| Tempête déchaînée | Ferostorm | 19421, 19429, 19453, 19462 | cônes |
| Tempête déchaînée | Storm of Fury | 19424, 19430, 19456, 19463 ; cônes 19425, 19457 | cercle de 11 ; cônes |
| Rafale ascendante | Air Bump | 19417, 19449 | cercle de 4 |
| Lardoir | Thorns | 19418, 19450 | cercle de 4 (second coup) |
| Rafale descendante | Downburst | 19419, 19420, 19451, 19452 | cercle de 8, puis poussée |
| Lacération du vide | Vacuum Slice | 19413, 19445 | bande de 8 |
| Front occlus | Occluded Front | 19410, 20044 | — |
| Force d'aspiration | Irresistible Pull | 19414, 19446 | poussée |
| Explosion de vent | Explosion | 19426, 19459 | cercle de 8 (sphère) |
| Trancheur de vent | Wind Cutter | 19458 | ligne de 2 |
| Atterrissage | Touchdown | 19432, 19465 | dégâts selon la distance |
| Frappe enflammée | Hands of Flame | 19710, 19433, 19712, 19466 | charge |
| Frappe purgatrice | Hands of Hell | 19711, 19434, 19713, 19467 | charge |
| Vague de chaleur | Heat Burst | 19436, 19469 | deux grandes bandes |
| Uppercut enflammé | Instant Incineration | 19437, 19470 | cercle de 4 |
| Frappe de météore | Meteor Strike | 19471 | cercle de 4 (sadique) |
| Éruption | Eruption | 19444, 19479 | cercle de 8 |
| Ignescences / Jet d'ignescence | Strike Spark / Hot Foot | 19411, 19439, 19473 | — |
| Explosion de feu | Spike of Flame | 19440, 19475 | cercle de 10 (boule) |
| Rugissement ardent | Inferno Howl | 19441, 19476 | toute l'arène |
| Tempête de feu | Firestorm | 19416, 19448 | toute l'arène |
| Panache radiant | Radiant Plume | 19442, 19477 | cercles de 8 |
| Ekpurosis | Conflag Strike | 19438, 19472 ; fin 19484 | cône de 270°, 31 s et 35 s ; fin 12 s |
| Océan de feu | Spread of Fire | 19480 | anneau, sûr au centre (rayon 5) |
| Fournaise | Torch | 19483 | cône (tornade) |

Écarts : CGW donne 12,5 au cercle de Storm of Fury (11 dans les données) et 10 à la bande de Vacuum Slice (8 dans les données), et 10 au cercle d'Eruption en sadique (8 dans les données) ; les schémas suivent les données, avec des places assez loin pour les deux. Yalfort est à X:26.7 dans la note 5.2, X:26.8 calculé depuis les données.

« Tempête déchaînée » traduit donc trois attaques en normal : la fiche donne l'anglais à chaque fois, et décrit Superstorm sans son nom français.

États `[O]` (Status) : Titubation (*Lightheaded*, 2250, 2501), Commotion cérébrale (*Concussion*, 996), Chaîne du purgatoire (*Irons of Purgatory*, 2237), et, `SPOILER`, Malédiction du Seigneur des flammes (*Hated of Embers*, 2236), Malédiction de la Souffleuse de rafales (*Hated of the Vortex*, 2235).

Compétences de joueur `[O]` : Provocation (*Provoke*, 7533), Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559).

Butin (Lodestone) `[O]` : normal, 10 mémoquartz poétiques, des jetons « … antique des Accords » et un rouleau d'orchestrion ; sadique, 15 mémoquartz poétiques, un « Codex des Accords - Tome 2 », deux coffres avec des pièces des chœurs édéniques d'IL 500 (tête, mains, pieds).

## accords2-normal

CGW = Console Games Wiki, G8 = Game8, GR = ゲーム乱舞, CB = cactbot.

- Mur de flammes mortel : CGW ; visible sur les captures de G8 `[R]`.
- Griffes : deux cônes là où sont les griffes (CGW, G8, GR) `[V]`.
- Cercles bleus : deux joueurs au hasard, au moins deux par cercle, seul on meurt (les trois) ; second coup au même endroit, ne pas superposer les deux cercles (CGW) `[V]`.
- Poussée du centre : au ras du cercle, compétences d'annulation (CGW) ; présente dans CB ; même mécanique en sadique (G8, GR) `[V]`.
- Liens de vent : cercle sous le boss, cône sur chaque joueur relié, s'écarter (les trois) ; deux joueurs (CGW) `[V]`.
- Bande violette : mortelle (CGW, GR), persiste (les trois) `[V]`. Sphères : poussée vers le centre, puis explosion ; rester loin des sphères (les trois) `[V]`.
- Arrivée du second : dégâts selon la distance (les trois) `[V]`.
- Charge sur le tank et Titubation ; un second coup l'immobilise 10 s ; il ne prend pas de lien ensuite (CGW, GR) `[V]`.
- Trois liens : un par personne (les trois), mortel à trois (CGW, G8) ; s'écarter (GR) `[V]`.
- Uppercut : coup lourd sur le tank (CGW, G8 ; GR dit « un joueur marqué ») `[V]`.
- Cercles de feu (les trois) `[V]`. Boules : sûr aux pieds du boss, qui envoie une boule vers le centre (les trois) `[V]`.
- Les deux à la fois : un par tank (CGW, GR) ; bande, cercles de feu, sphères, coup de pied dans une sphère, place près de lui (CGW, GR) ; puis cercles bleus, liens, griffes (CGW, GR, CB) `[V]`. Grosse attaque de transition (CGW, GR) `[V]`.
- Dernier adversaire : sol en feu avec places libres au bord, puis griffes (CGW, GR, CB) ; charge avec explosion à gauche et à droite (les trois) ; cercles et liens, puis abri à l'endroit du boss avant la charge (G8 ; CGW : « petite zone sûre ») `[V]`. Poussée, Ekpurosis avec deux vagues de feu, derrière le boss (CGW, CB ; GR, G8 sans la poussée) `[V]`.
- Boucle finale : CB ; G8 et GR confirment que les attaques se combinent `[V]`.

Schémas `[?]` : places des griffes, des joueurs reliés et des boules données à titre d'exemple. Ouverture des cônes : 90° d'après CGW (sadique). Disposition des boules reprise du sadique (G8). Bande dessinée d'est en ouest ; en normal, aucune source ne dit si elle varie.

## accords2-sadique

- Places fixes : quatre paires et deux groupes de quatre (CGW, G8, GR) `[V]`.
- Liens de vent : quatre DPS, deux lignes qui coupent les liens, cône sur un joueur au hasard si coupé (CGW, G8) `[V]`. Diagonales (G8).
- Cercles à deux sur les deux tanks et les deux soigneurs (CGW, GR ; G8 : quatre joueurs) ; second cercle (les trois) `[V]`, mortel (CGW) `[R]`.
- Griffes : presque mortelles, difficiles à voir de face (G8) `[R]`, cônes opposés (CGW, G8) `[V]`.
- Poussée et cercles ensemble ; centre mortel (G8) ; annulation (G8, GR) `[V]`.
- Bande nord-sud ou est-ouest, trois ou quatre sphères, places (CGW, G8) `[V]`.
- Charge, uppercut, dernier coup : échange obligatoire (CGW, G8, GR) `[V]`. Le dernier coup vise l'endroit du tank au début de l'incantation (CGW).
- Quatre liens : soigneur puis DPS ; trois transférables une fois ; soigneurs et DPS à distance (CGW, G8) `[V]`.
- Boules : huit boules, doubles, cercle de feu sur chacun, une seule place, jamais le centre (CGW, G8) `[V]` ; remonter la chaîne (CGW), double tourné de côté (G8) : deux façons de la trouver `[R]`.
- Couleurs : aux quatre plus proches ; rouge pour le feu, vert pour le vent (CGW, G8) `[V]` ; à distance côté feu (G8) `[R]`.
- Tank du feu : invulnérabilité (G8, CGW) ou lien coupé par une ligne (CGW) `[V]`. Même côté de la bande (CGW, G8 : nord-est) `[V]`.
- Sphères avec un double par côté, qui bouche la place où il regarde ; cercles de feu d'abord (CGW, G8) `[V]`.
- Deux séries de liens : tanks et soigneurs, puis DPS ; abri au point de départ ; à 10 unités du boss au moins (CGW ; G8 et GR : « assez loin ») `[V]`. Côtés : G8 nord puis sud, GR nord-ouest puis sud-est : simple convention.
- Paires puis griffes (les trois), 3 s d'écart (CB) `[V]`.
- Boules puis charge : au bord, tank un peu devant, traverser le boss (CGW, G8) `[V]`.
- Ekpurosis : poussée, places à l'ouest et à l'est, chaînes tank-soigneur et DPS-DPS (CGW, G8) ; rupture mortelle (les trois), à plus de 10 unités (CGW) `[V]`. Côtés : DPS à l'ouest (G8) ou à l'est (GR) : convention, la fiche dit « exemple ».
- Tornades au nord et au sud, cinq cônes sur le plus proche, trois lignes vers les DPS (CGW, G8, CB) `[V]` ; tank du côté opposé à la sphère (G8) `[R]`.
- Anneau, cercle sur un joueur de chaque paire enchaînée, puis derrière le boss (CGW, G8) `[V]` ; second cercle : absent d'après CGW, présent d'après GR `[?]`, la fiche n'en parle pas. Le cône final : 270° (CGW et données), 300° (G8).
- Fin : paires et liens de vent ; carré de lignes et liens des tanks et soigneurs ; liens des DPS et paires ; charge ; deux fois les griffes ; poussée ; attaque finale (CGW, G8, CB) `[V]`. Limite vers 10 min 20 s (CB) `[R]`.

Divergences : GR (normal) annonce IL 445 et 60 minutes, contre 455 et 90 dans les données et sur le Lodestone : erreur de GR. GR écrit que le joueur marqué ne prend pas de lien en sadique ; CGW et G8 disent qu'il en garde un. La fiche suit ces deux-là.

Schémas `[?]` : places d'après Game8, à titre d'exemple.
