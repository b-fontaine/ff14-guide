# Sources — fiche d'instance : Le Cristal-mère et Le Cristal-mère (extrême)

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire d'un défi de l'épopée d'Endwalker (6.0). La fiche et la note carrefour n'en reprennent que ce que dit defi-niveau-89-spoiler.

Deux missions du patch 6.0 : « Le Cristal-mère » (défi d'épopée, niveau 89) et « Le Cristal-mère (extrême) » (niveau 90).

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — 6.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/ec1ebd5869e7f913e1e99a3e4f0db60e00c076c2/ | 2027-01-01 | 6.0 | Les noms des nouvelles missions y sont masqués (« ??? ») |
| Lodestone FR — 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2027-01-01 | 6.1 | Renforts, Écho, extrême déplacé vers l'outil de mission |
| Lodestone FR — 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2027-01-01 | 6.2 | Monture plus fréquente, échange contre 99 totems |
| Lodestone FR — 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Effet des Renforts renforcé |
| Lodestone FR — toutes les autres notes de l'index | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | jusqu'à 7.58 | Recherche du nom de la mission : aucun changement du combat |
| XIVAPI v2 (`language=fr` et `en`) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/k5fa/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Missions, quêtes, actions, effets, carte |
| CGW — The Mothercrystal | https://ffxiv.consolegameswiki.com/wiki/The_Mothercrystal (`action=raw`) | 2027-01-01 | 6.0, tenu à jour (Renforts) | Combat normal |
| CGW — The Minstrel's Ballad: Hydaelyn's Call | https://ffxiv.consolegameswiki.com/wiki/The_Minstrel%27s_Ballad:_Hydaelyn%27s_Call (`action=raw`) | 2027-01-01 | 6.0 | Extrême : attaques, chronologie, explications |
| Gamer Guides — Hydaelyn Trial | https://gamerguides.com/final-fantasy-xiv-endwalker/guide/trials/story/hydaelyn-trial-the-mothercrystal | 2027-01-01 | 6.0 | Combat normal, détaillé |
| Prima Games — The Mothercrystal guide | https://primagames.com/gaming/endwalker-the-mothercrystal-guide | 2027-01-01 | 6.0, publié le 2021-12-20 | Combat normal |
| Gamepur — How to beat Hydaelyn | https://www.gamepur.com/guides/how-to-beat-hydaelyn-in-the-mothercrystal-in-final-fantasy-xiv | 2027-01-01 | 6.0, publié le 2021-12-05 | Combat normal, court |
| GameInfinitus — A Quick Guide | https://gameinfinitus.com/?p=11987 | 2027-01-01 | 6.0 | Combat normal |
| Game8 (japonais) — défi normal | https://game8.jp/ff14/417046 | 2027-01-01 | 6.0, page mise à jour le 2026-09-07 | Combat normal |
| Game8 (japonais) — défi extrême | https://game8.jp/ff14/417249 | 2027-01-01 | 6.0, macros corrigées le 2021-12-08 | Extrême, schémas d'arène relevés |
| AkhMorning — The Minstrel's Ballad: Call | https://www.akhmorning.com/raids/call | 2027-01-01 | 6.0, publié le 2021-12-28 | Extrême : chronologie et explications |
| BossMod (code source) | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker (T02, Ex2) | 2027-01-01 | — | Formes, positions, ordre des attaques |

Non lues : Icy Veins (trois pages, accès refusé), Fanbyte et Dot Esports (accès refusé). Non regardées : les vidéos liées par CGW et AkhMorning.

## defi-niveau-89-spoiler

- La base marque le nom de la mission `SPOILER` ; la fiche porte `titre_revelateur: true` et un `slug` neutre. Le nom anglais de l'extrême contient celui de l'adversaire : même masquage.
- SPOILER : l'adversaire s'appelle Hydaelyn, BNpcName 10453 `[O]`. La fiche écrit « le boss ».
- SPOILER : une attaque et deux ennemis portent ce nom, Rayon d'Hydaelyn (*Hydaelyn's Ray*, 26060) et les deux Échos d'Hydaelyn de l'extrême (*Echo of Hydaelyn*) : la fiche écrit « une ligne orange » et « les doubles du boss ».
- SPOILER : la quête du normal est « À tous mes enfants » (*Her Children, One and All*, 69985), donnée par Fourchenault au Labyrinthos `[O]` : la fiche ne nomme ni la quête, ni le PNJ, ni le lieu.
- Les alliés des Renforts ne sont pas cités : leur présence à ce moment de l'histoire en dit déjà trop.
- Aucun objectif « Vaincre … » : `ContentTodo` vaut 0 pour les deux missions `[O]`.

## defi-niveau-89-acces

Missions `[O]` (ContentFinderCondition) :

- 790 « Le Cristal-mère » (*the Mothercrystal*) : niveau 89, synchronisé au niveau 90, aucun niveau d'objet minimum, équipement synchronisé à 550, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS), 60 minutes. Dans la mission aléatoire des défis et celle des mentors.
- 791 « Le Cristal-mère (extrême) » (*the Minstrel's Ballad: Hydaelyn's Call*) : niveau 90, niveau d'objet 560, 8 joueurs, 60 minutes. Dans la mission aléatoire des mentors, pas dans celle des défis. `ItemLevelSync` 0 : la feuille ParamGrow donne 660 au niveau 90, plafond appliqué par la synchronisation de niveau.
- Renforts : la feuille DawnContent contient 790, pas 791 `[O]`. La note 6.1 cite la mission parmi celles que le système de renforts accepte `[O]`.

Accès :

- Normal : pendant la quête d'épopée 69985, niveau 89 `[O]` ; son paramètre INSTANCEDUNGEON1 vaut 20077, le contenu de la mission 790 `[O]`. Confirmé par CGW et Game8 `[V]`.
- Extrême : avoir terminé l'épopée 6.0, puis parler au ménestrel errant à Vieille Sharlayan `[V]` (AkhMorning, CGW). CGW donne comme quête requise « Vers sharlayanais » (*I Wandered Sharlayan as a Minstrel*, 69707) `[R]`, donnée par ce ménestrel, prérequis 70000 « Arpenteur des finitudes » `[O]`, dernière quête de l'épopée 6.0. Elle sert à tous les extrêmes d'Endwalker : la mission n'a pas de quête à elle, donc aucune entrée au catalogue du site.
- À la sortie, l'extrême passait par l'outil de raid ; depuis la 6.1, par l'outil de mission `[O]`.
- Écho depuis la 6.1 : après un échec survenu au moins 3 minutes après le début, 10 % de plus par échec, jusqu'à 50 % en normal ; 5 %, jusqu'à 25 % en extrême `[O]`.
- Avec les Renforts, on commence avec deux degrés de « Volonté inébranlable », qui évitent chacun un K.-O. ; toucher le mur fait recommencer le combat malgré cet effet `[R]` (CGW ; Gamepur et GameInfinitus confirment les deux K.-O. évités). Depuis la 7.4, l'effet « Persévérance absolue » qui suit rend aussi des PV `[O]`.
- Récompense de l'extrême : un totem ombral par victoire, dix pour une arme `[V]` (CGW, AkhMorning). Le sifflet lynx de la Lumière divine tombe plus souvent depuis la 6.2 et s'échange aussi contre 99 totems, auprès de Nesvaaz à Radz-at-Han (10.6, 10.0) `[O]`.
- Aucune note de patch ne change le combat : les guides de décembre 2021 restent valables.

Carte `[O]` : `k5fa/00`, SizeFactor 400, OffsetX et OffsetY -100, la même pour les deux territoires (995 et 996). Le disque dessiné est centré (50 %, 50 %), son rayon mesuré est d'environ 83 pixels sur 2048, soit un peu plus de 20 unités : l'arène ronde de 20 unités de rayon de CGW et BossMod `[V]`. Sur un recadrage de côté 10, elle va de 11 à 89 et une unité vaut 1,953.

Actions `[O]` (rayon et largeur en unités du jeu ; numéros normal / extrême) :

| Anglais | Français | Numéros | Forme |
|---|---|---|---|
| Heros's Radiance | Radiance du héros | 26071 / 26049, 24571 (fin) | toute l'arène |
| Magos's Radiance | Radiance du mage | 26072 / 26050 | toute l'arène |
| Dawn Mantle | Changement de cape | 27660 / — | |
| Anthelion | Anthélie | 26056 / 26004 | anneau, rayon extérieur 40 (intérieur 5 : BossMod) |
| Highest Holy | Miracle suprême | 26055 / 26008 | cercle, rayon 10 |
| Equinox | Équinoxe | 26255 / 28338 | croix, largeur 10 |
| Mousa's Scorn | Mépris de la muse | 26070 / 26048 | cercle à partager, rayon 4 |
| Heros's Sundering | Fragmentation du héros | 26069 / 26047 | cône (90° : BossMod, CGW) |
| Crystallize | Cristallisation | 26012, 26014 / 26010 à 26014, 28373 | |
| Crystalline Stone III | Méga Terre cristallisée | 27855, 27737 / 26019 | cercle à partager, rayon 6 |
| Crystalline Blizzard III | Méga Glace cristallisée | 27854, 27738 / 26020 | cercle, rayon 5 |
| Crystalline Water III | Méga Eau cristallisée | — / 26018 | cercle à partager, rayon 6 |
| Exodus | Exode | 26066 / 26155 | toute l'arène |
| Parhelic Circle, Incandescence | Cercle parhélique, Incandescence | 26028, 26061 / 26028, 26031 | cercles, rayon 6 |
| Parhelion, Subparhelion, Beacon | Parhélie, Subparhélie, Rayon de Lumière | 26032, 27734, 26062, 26063 / 26034, 26035 | bandes, largeur 6 |
| Pure Crystal | Cristal pur | — / 26045 | toute l'arène |
| Radiant Halo, Halo | Halo radiant, Halo | 26064 / 26036, 26021 | toute l'arène |
| Lightwave, Ray of Light | Vague de Lumière, Onde de Lumière | 26260, 26058 / 26259 à 26261, 26023 | bande, largeur 16 |
| Light of the Crystal | Lumière du cristal | — / 26022 | toute l'arène |
| Echoes | Échos | 26037, 26065 / 26037 à 26039, 26042 | cercle à partager, rayon 6 |
| Shining Saber | Sabre de brillance | — / 26824, 26006 | cercle à partager, rayon 6 |
| Aureole, Lateral Aureole | Auréole, Auréole latérale | — / 27794, 28434 ; 26256, 28436 | deux cônes (150° : BossMod, CGW) |
| Infralateral Arc | Arc infralatéral | — / 26217, 26026 | cône (90° : BossMod, CGW) |
| Heros's Glory | Gloire du héros | — / 26024 | demi-cercle |
| Dichroic Spectrum, Bright Spectrum | Spectre dichroïque, Spectre lumineux | — / 26040, 26041 | cercles, rayon 5 |

Effets `[O]` : Cape de héros, Cape de mage, Cape de muse (*Heros's*, *Magos's*, *Mousa's Mantle*, Status 2876 à 2878) : épée, bâton, chakram.

## defi-niveau-89-normal

Le Cristal-mère, mission 790. CGW, Gamer Guides, Prima Games, GameInfinitus et Game8 écrivent séparément et concordent sur les attaques.

- Le bord de l'arène met K.-O. au contact `[V]` (CGW, Gamer Guides, Game8).
- Radiance du héros : tout le groupe, à l'ouverture `[V]`.
- Changement de cape : rouge (chakrams), anneau, sûr sous le boss ; vert (bâton), cercle sous lui ; bleu (épée), croix, sûr en diagonale et hors de la portée de mêlée. Aucune zone orange `[V]`.
- Gamer Guides appelle « lance de dragon » l'arme verte : erreur, l'effet Cape de mage dit un bâton `[O]`.
- Suites : rouge, Mépris de la muse, à partager entre les deux tanks ; vert, Radiance du mage ; bleu, coup sur le premier en inimitié `[R]` (Game8) : la fiche écrit « en général ». Fragmentation du héros est un cône `[V]` (CGW, Prima Games, Gamer Guides, BossMod).
- Cristaux : vers 70 % (Gamer Guides) ou 80 % (GameInfinitus) de vie, six cristaux à détruire avant que la jauge atteigne 100 `[V]`. Tous sur le même `[V]` (Gamer Guides, Game8) ; commencer à l'est ou à l'ouest, parce que la première ligne rend ces côtés sûrs `[R]` (Game8). Place des cristaux sur le schéma : reprise de l'extrême, approximative `[?]`.
- Ligne orange au milieu, dégâts qui baissent avec la distance : aller au bord `[V]`. Elle va dans un sens ou dans l'autre `[R]` (Game8). Largeur de la zone dangereuse du schéma (30 unités) : valeur de BossMod `[R]`.
- Méga Terre cristallisée : partage sur un joueur. Méga Glace cristallisée : un cercle sur chacun `[V]`.
- Exode : tout le groupe, plus fort selon la jauge `[V]` (Gamer Guides, GameInfinitus, Prima Games).
- Cristallisation : pierres (partage) ou glace (cercles), qui frappe après l'esquive de l'arme `[V]` (CGW, Gamer Guides, Game8).
- Cercle parhélique : neuf lignes, une boule au bout de chacune et une au centre ; rester entre les lignes `[V]`. Positions : BossMod (centre, trois à 8 unités, six à 17), orientation prise en exemple. La place retenue, entre deux lignes longues sans ligne courte, est l'une des deux que donne CGW pour l'extrême ; Game8 accepte aussi le bout d'une ligne courte `[V]`. La Cristallisation qui l'accompagne est la glace, celle des chakrams la pierre `[R]` (BossMod, normal) ; la fiche ne signale que la glace.
- Parhélie, Subparhélie : trois directions, puis le retour dans le même ordre ; attendre à côté des premiers, entrer dans leur chemin dès qu'ils sont passés `[V]` (CGW, Gamer Guides, Game8 ; GameInfinitus et Prima Games pour le second temps). Gamer Guides et Game8 disent d'attendre sur la troisième ligne, CGW à côté de la première : la place du schéma est les deux à la fois. Éventails de 60° : schémas de Game8 (extrême) `[R]`.
- Halo radiant : tout le groupe, puis les vagues en boucle `[V]` (Prima Games, Game8).
- Vague de Lumière : quatre vagues lentes, deux partent avant les autres `[V]` (CGW, Gamer Guides) ; un coin reste libre `[R]` (Gamepur ; Prima Games dit qu'elles sont décalées du centre) ; y mener le boss `[R]` (CGW). Le schéma vient de l'extrême (Game8), en exemple `[?]` pour le normal.
- Échos : cinq coups à partager, pendant les vagues `[V]`.

## defi-niveau-89-extreme

Le Cristal-mère (extrême), mission 791. CGW, AkhMorning et Game8 écrivent séparément et concordent ; BossMod confirme l'ordre et les formes.

- Places : tanks au nord et au sud, soigneurs à l'ouest et à l'est, DPS en diagonale ; deux groupes de quatre à l'ouest et à l'est `[R]` (Game8) ; deux groupes et un cristal par rôle à fixer avant le combat `[V]` (AkhMorning, CGW).
- Radiance du héros, puis Sabre de brillance, partage sur un joueur au hasard, sans marque `[V]`.
- Cristallisation : eau, partage sur chaque soigneur ; glace, cercle sur chacun ; terre, partage à huit `[V]`. L'arme frappe d'abord, l'élément ensuite `[V]` (AkhMorning, Game8).
- Ordre de la première partie : eau puis glace `[V]` (CGW, BossMod) ; AkhMorning dit l'une puis l'autre. Troisième fois : terre pour AkhMorning et BossMod, eau ou terre pour CGW `[?]` : la fiche dit de regarder. Armes : chakrams et bâton dans un ordre variable, puis épée `[V]`.
- Auréole : devant et derrière ; Auréole latérale : les deux côtés ; au hasard `[V]`.
- Mépris de la muse : à deux, après les chakrams ; Radiance du mage après le bâton `[V]`. Aucun échange de tanks dans ce combat `[R]` (Game8).
- Apparition : Cristal pur, coup sur tout le groupe `[V]` (AkhMorning, Game8, BossMod). Cristaux : trois des six, au nord ou au sud, brillent et chargent la jauge plus vite ; les détruire d'abord. Deux doubles, à l'est et à l'ouest : près d'un cristal ils le protègent, l'un près de l'autre ils frappent plus fort. Chaque cristal détruit les blesse beaucoup `[V]`. Ordre du schéma (départ au sud-ouest quand le sud brille, sens inverse des aiguilles d'une montre) : Game8 `[R]` ; CGW accepte aussi le sens inverse, ou les deux doubles réunis à l'opposé. Places relevées sur les schémas de Game8 `[R]`.
- Exode, puis Halo `[V]`.
- Premières vagues : trois cristaux au nord, un au sud ; deux vagues du nord, l'une au centre, l'autre à l'ouest ou à l'est. Se cacher derrière le cristal du nord épargné, en se décalant entre les deux explosions `[V]`. L'ombre d'un cristal est étroite : rayon de 1 unité d'après BossMod `[R]`, dont les abris des schémas sont calculés. Positions : BossMod (x ±10 et 0 ; y -8, -14 et +16) `[R]`. Le cristal du centre explose en premier `[R]` (BossMod, schémas de Game8).
- Arc infralatéral : un cône par rôle, chaque rôle derrière un cristal du nord, pendant que celui du sud explose `[V]`. Quel rôle prend quel cristal varie selon les guides ; le schéma suit Game8. Les cônes de 90° s'y recouvrent un peu.
- Deuxièmes vagues : cinq cristaux, dont un au centre. Gloire du héros (demi-arène devant lui), puis quatre explosions évitées en tournant autour du centre, puis une vague au centre et une seconde Gloire du héros : derrière le boss et le cristal qui est dans son dos `[V]`. Ordre des explosions : les deux du nord, puis les deux du sud, en commençant par le côté de la première vague `[V]` (AkhMorning, BossMod, Game8). AkhMorning situe les deux Gloires comme CGW.
- Halo, Fragmentation du héros, Sabre de brillance `[V]`.
- Chakrams avec eau, bâton avec glace, dans un ordre variable `[V]` (CGW, AkhMorning). Deux façons de se placer pour l'eau : un groupe près du boss et un près du bord, les deux à l'opposé de la troisième volée, ou un groupe de chaque côté du boss `[R]` (Game8). Étoile : six abris `[V]` (CGW ; positions calculées d'après BossMod).
- Dernière partie, deux fois : Halo radiant (la première fois seulement), quatre vagues, un coin libre, cinq coups d'Échos, puis un partage pour les tanks et un cercle sur chaque autre joueur, puis de nouvelles vagues qui laissent le centre libre `[V]`. AkhMorning compte trois coups d'Échos, CGW et Game8 cinq (BossMod aussi pour le normal) : cinq retenus.
- Le partage des tanks s'appelle Mépris de la muse chez AkhMorning ; la feuille Action et BossMod disent Spectre dichroïque : la fiche ne le nomme pas.
- Entre les vagues : eau avec Sabre de brillance ; puis glace, puis terre, chacune avec une Auréole `[V]` (CGW, BossMod). Dernière épée, puis Radiance du héros mortelle, vers 11 minutes `[R]` (CGW).
- Trajets des vagues dans les schémas : relevés à l'œil sur ceux de Game8 et ramenés à l'échelle `[R]`.
