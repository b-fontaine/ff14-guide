# Sources — fiche d'instance : Manteneige

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon a été retouché au patch 6.2 (23 août 2022) : Renforts ajoutés, combats du yéti et de Fenrir refaits, « mécanismes le long du chemin » ajustés. Les trois guides tiers lus décrivent la version d'après 6.2. Aucun n'a été revérifié au patch 7.58.
Ce fichier ne raconte ni l'intrigue ni les scènes du donjon, et la fiche non plus. La description officielle de la mission, les pages « Lore » et « Dialogue » du Console Games Wiki et le journal de la quête nomment des personnages et racontent l'histoire : lus, non repris.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2026-12-31 | 6.2 | Officiel : Renforts ajoutés, combats du yéti et de Fenrir ajustés, mécanismes du chemin ajustés, mode exploration |
| Lodestone FR — index des notes de mise à jour | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | toutes | Chaque page de notes liée depuis cet index a été cherchée pour « Manteneige » : seule celle de 6.2 le cite |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/6f1778eb631/ | 2026-12-31 | « Version : mise à jour 7.58 » | Composition, niveau, niveau d'objet, durée, noms des trois boss |
| CGW — Snowcloak | https://ffxiv.consolegameswiki.com/wiki/Snowcloak (lu en texte brut, `action=raw`) | 2026-12-31 | page actuelle ; dit que l'ajout des Renforts en 6.2 a changé la progression et les boss | Infobox (quête, entrée, Renforts), objectifs, attaques des trois boss |
| CGW — pages liées | `…/The_Path_of_the_Righteous`, `…/Wandil`, `…/Yeti_(Boss)`, `…/Fenrir`, `…/Frost_Bomb`, `…/Icicle` (un monstre d'une autre zone, sans rapport), `…/Snowcloak_(Landmark)`, `…/Patch_6.2` (`action=raw`) | 2026-12-31 | 2.4 (infobox) ou 6.2 | Quête (donneur, lieu, « unlocks = dg Snowcloak ») ; les pages des boss ne donnent ni coordonnées ni attaques |
| Thonky — Snowcloak, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/snowcloak | 2026-12-31 | « Page last updated October 1, 2023 » (après 6.2) | Déroulé par objectif (clefs, portes, vagues d'ennemis), attaques des trois boss |
| TheGamer — Snowcloak Dungeon Guide | https://www.thegamer.com/final-fantasy-14-snowcloak-dungeon-guide-walkthrough/ | 2026-12-31 | « Updated September 4, 2022 » : mis à jour pour 6.2, dit que les combats du yéti et de Fenrir ont été refaits | Déblocage, dangers du chemin, attaques des trois boss |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, TerritoryType, Map, MapMarker, PlaceName, Quest, Action, Status, BNpcName, EObjName, EventItem (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, objectifs, Renforts, formes et durées des attaques, carte, repères |
| XIVAPI v2, image de la carte | https://v2.xivapi.com/api/asset/map/r1d3/00 | 2026-12-31 | même version | La seule carte du donjon, 2048 × 2048 |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Mission 27 ; quête 65611 |

Illisibles ou absents : Icy Veins (`/ffxiv/snowcloak-dungeon-guide` : 404, aucune page trouvée), Gamer Escape (403), FFXIV Guild (404 à l'adresse essayée). La vidéo liée par le Console Games Wiki n'a pas été regardée.

## manteneige-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Snowcloak | Manteneige | ContentFinderCondition 27 ; PlaceName 404 |
| The Path of the Righteous | Incursion dans Manteneige | Quest 65611 |
| Coerthas Central Highlands | Hautes terres du Coerthas central | PlaceName 63 |
| Wandil | Wandill | BNpcName 3038 (la Lodestone écrit aussi « Wandill ») |
| yeti | yéti | BNpcName 3040 |
| Fenrir | Fenrir | BNpcName 3044 |
| frost bomb | bombo du gel | BNpcName 3039 |
| snowball | boule de neige | BNpcName 3042 |
| icicle | stalactite | BNpcName 3045 |
| white bear | ours blanc | BNpcName 3028 |
| ice bomb | bombo de glace | BNpcName 3029 |
| Snowcloak wolf | loup de Manteneige | BNpcName 3219 |
| snowclops | chionope | BNpcName 3032 |
| dove aevis | clareibis | BNpcName 3035 |
| tiny key | petite clef | EObjName (plusieurs lignes) ; EventItem 2001447 |
| Finger of the Apostate | Clef d'hérétique | EObjName 2004226 ; EventItem 2001448 |
| door to Silence | porte du tunnel de l'hérésie | EObjName 2004203 (relu : le nom français ne suit pas l'anglais ; la fiche dit seulement « la porte ») |
| door to Oblivion | porte du cirque aux stalactites | EObjName 2004224 |
| Corruption | Tunnel de l'hérésie | PlaceName 1394 |
| Silence | Baume de la Sérénité | PlaceName 1395 |
| Conviction | Précipice des Blizzards | PlaceName 1396 |
| Contempt | Cache des hérétiques | PlaceName 1397 |
| Oblivion | Cirque aux stalactites | PlaceName 1398 |
| Tiny Key | Petite clef | InstanceContentTextData 6800 (objectif 1) |
| Clear Silence | Franchir la baume de la Sérénité | InstanceContentTextData 6801 (objectif 2) |
| Clear Conviction | Franchir le précipice des Blizzards | InstanceContentTextData 6802 (objectif 3) |
| Finger of the Apostate | Clef d'hérétique | InstanceContentTextData 6803 (objectif 4) |
| Defeat Fenrir | Vaincre Fenrir | InstanceContentTextData 6804 (objectif 5) |
| Snow Drift | Congère | Action 3080 (lancement, 5 s) et 3079 (cercle de rayon 80, immédiat) |
| Tundra | Tundra | Action 3082 (3 s) |
| Cold Wave | Vague de froid | Action 3083 (lancement, 3 s) et 3111 (cercle de rayon 8, 4 s) |
| Ice Guillotine | Guillotine de glace | Action 3084 (cône de rayon 8, immédiat) |
| Hypothermal Combustion | Combustion hypothermique | Action 3085 (cercle de rayon 80, 3 s) |
| Northerlies | Aquilons | Action 29582 (cercle de rayon 80, 5 s) |
| Frozen Mist | Brise glaçante | Action 29583 (une cible, immédiat) |
| Updrift | Soulèvement | Action 29584 (cercle de rayon 80, 4 s) |
| Buffet | Frappe | Action 29585 (cône de rayon 12, 3 s ; dessin au sol `gl_fan120` : 120°) |
| Spin | Gyrocoup | Action 29586 (cercle de rayon 11, 5 s) |
| Heavy Snow | Neige épaisse | Action 29589 (cercle de rayon 15, 6,5 s) |
| Light Snow | Neige légère | Action 29590 (cercle de rayon 2, 7 s) |
| Frozen Circle | Cercle givrant | Action 29591 (anneau de rayon extérieur 40, 5 s) |
| Frozen Spike | Pointe givrante | Action 29592 (cercle de rayon 6, 5 s) |
| Heavensward Roar | Cri au ciel | Action 29593 (cône de rayon 50, 5 s ; dessin au sol `gl_fan060` : 60°) |
| Thousand-year Storm | Tempête de mille ans | Action 29594 (lancement, 5 s) et 29595 (cercle de rayon 100, 5 s) |
| Ecliptic Bite | Morsure écliptique | Action 29596 (une cible, 5 s) |
| Howling Moon | Lune hurlante | Action 29598 (immédiat) |
| Lunar Cry | Cri lunaire | Action 29599 (cercle de rayon 80, 8 s) |
| Pillar Impact | Chute | Action 29600 (cercle de rayon 4, 2,5 s) |
| Pillar Shatter | Éclatement | Action 29601 (cercle de rayon 8, 2 s) |
| Frozen | Glaciation | Status 606 et 3286 : « Le corps commence à geler. L'effet devient Congélation s'il est accumulé 4 fois. » |
| Deep Freeze | Congélation | Status 487 (et d'autres lignes de même nom) : « Le corps est entièrement gelé. Des dégâts périodiques de glace sont subis. » ; d'autres lignes disent « rendant toute action impossible » |
| Frostbite | Gelure | Status 268 (et d'autres lignes de même nom) : « Des dégâts périodiques de glace sont subis. » |

Le bloc d'actions 29582 à 29601 `[O]` : ces lignes se suivent dans la feuille Action et portent les noms des attaques que les guides attribuent au yéti et à Fenrir d'après 6.2 ; les lignes voisines portent les attaques d'autres instances refaites au même patch. Les attaques de Wandill gardent leurs lignes d'origine (3079 à 3085, 3111), ce qui concorde avec les notes de 6.2, qui ne citent pas ce combat : il est sans doute inchangé (interprétation) `[?]`. Rien dans les données lues ne rattache une action à un boss : c'est la suite continue et la concordance des noms qui le font penser (interprétation). Les formes et durées ci-dessus en viennent (`CastType` : 1 = une cible, 2 et 5 = cercle, 3 et 13 = cône, 10 = anneau ; `EffectRange` ; `Cast100ms` ; `Omen.Path`). Le nom *Heavensward Howl* (« Hurlée au ciel », Action 3100) que cite TheGamer est celui de l'ancienne ligne ; la ligne du bloc refait s'appelle *Heavensward Roar*.

Une seule mission porte ce nom : la recherche de « Snowcloak » dans ContentFinderCondition ne rend que la ligne 27 `[O]`. Il n'existe pas d'autre difficulté. La mission pointe sur le territoire 1062 (`r1d3_re`), le territoire refait `[O]`.

Carte `[O]` (XIVAPI Map 174) : une seule carte, `r1d3/00`, SizeFactor 200, sans étage. Cinq repères nommés (MapMarker 128), en % de l'image : Tunnel de l'hérésie (58.5, 47.1), Baume de la Sérénité (55.5, 41.4), Précipice des Blizzards (40.4, 38.7), Cache des hérétiques (42.7, 54.7), Cirque aux stalactites (50.0, 56.3). Ces positions sont celles des étiquettes, pas le centre des salles. À ce SizeFactor, 1 % de l'image vaut 10,24 unités de distance du jeu (2 pixels par unité).

## manteneige-normal

Manteneige, mission 27 : niveau 50 (synchronisé au-delà), niveau d'objet moyen 80, 4 joueurs (1 tank, 1 soigneur, 2 DPS), limite de 90 minutes `[O]` (XIVAPI ; Lodestone : « 1 à 4 joueurs (1 tank, 1 soigneur, 2 DPS) », « Niveau 50 », « Niv. objet moyen : 80 ou plus », « Temps limite : 90 minutes »). Pas de niveau d'objet synchronisé dans les données (`ItemLevelSync` = 0) `[O]`.

- Donjon de l'épopée, dans la suite de A Realm Reborn (patch 2.4) `[V]` (genre de la quête dans les données : « Chroniques de la 7e ère astrale » ; CGW : « level 50 Main Scenario dungeon », « patch = 2.4 » ; Thonky : « level 50 Main Scenario Quest »).
- Déblocage : quête « Incursion dans Manteneige » (*The Path of the Righteous*, Quest 65611), niveau 50 `[V]` (CGW, infobox du donjon « req-quest » et page de la quête « unlocks = dg Snowcloak » ; Thonky : « unlocked by the level 50 Main Scenario Quest The Path of the Righteous » ; TheGamer, qui l'appelle à tort « side quest »). Donnée par Drillemont, Hautes terres du Coerthas central, 12.8, 17.4 `[V]` (CGW, TheGamer ; données du jeu : PNJ Drillemont, position qui se convertit en 12.8, 17.5). La page du site prend le PNJ et les coordonnées dans les données du jeu. Le cache du jeu ne porte pas `ouvre_mission` pour cette quête : que la quête ouvre le donjon vient des guides, pas des données.
- Entrée : Hautes terres du Coerthas central (*Coerthas Central Highlands*), 3.1, 21.2 `[R]` (CGW, infobox ; la page du lieu-dit donne 3.2, 21.3).
- Renforts (*Duty Support*) possibles depuis le patch 6.2 `[O]` (notes officielles : « Le système de renforts a été ajouté aux donjons ci-dessous. A Realm Reborn : Manteneige, Le Gardien du lac » ; XIVAPI, DawnContent 213 pointe sur la mission 27). CGW donne les quatre PNJ (maraudeur, élémentaliste, occultiste, maître d'hast) `[R]`.
- Trois boss, dans l'ordre : Wandill, le yéti, Fenrir `[V]` (Lodestone, CGW, Thonky, TheGamer).

Ce que le patch 6.2 a changé `[O]` (notes officielles, section des donjons ajustés, « Manteneige ») :

- « Le déroulement du combat contre le yéti a été ajusté. »
- « Le déroulement du combat contre Fenrir a été ajusté. »
- « Une partie des mécanismes situés le long du chemin a été ajustée. »
- Le combat contre Wandill n'est pas cité : il est sans doute inchangé (interprétation) `[?]`. TheGamer ne parle que de « the Yeti and Fenrir boss fights […] completely reworked » ; CGW dit plus largement « changes to progression and bosses were implemented ».
- Aucune autre page de notes liée depuis l'index de la Lodestone ne cite Manteneige `[O]`.

Parcours (Thonky pour le déroulé, TheGamer pour les dangers ; noms et objectifs du jeu `[O]`) :

- Objectifs du jeu, dans l'ordre `[O]` : Petite clef ; franchir la baume de la Sérénité ; franchir le précipice des Blizzards ; Clef d'hérétique ; vaincre Fenrir.
- Première partie : suivre le chemin et vaincre les ennemis. De gros blocs de glace tombent du plafond et frappent en cercle autour de leur point de chute `[V]` (Thonky : « large shards of ice that fall from above and cast a circle attack centered on itself » ; TheGamer : « falling ice crystals », un cercle à la chute puis une explosion en cercle). Au bout, un ours blanc (*White Bear*) laisse une petite clef (*Tiny Key*) ; la ramasser, puis ouvrir la porte (*Door to Silence*) `[R]` (Thonky). Derrière : un bombo de glace (*Ice Bomb*) et deux loups de Manteneige (*Snowcloak Wolf*) à vaincre pour ouvrir le passage vers le premier boss `[R]` (Thonky).
- Deuxième partie, après Wandill : des courants de vent glacé barrent le chemin ; y rester donne Gelure (*Frostbite*), des dégâts qui durent tant qu'on n'en sort pas `[V]` (Thonky : « avoid standing in the windy areas » ; TheGamer : « icy wind blowing across the path », « mind the position of these wind gusts »).
- Troisième partie, après le yéti : une zone qui ressemble à une arène, ou un cul-de-sac ; plusieurs vagues d'ennemis attaquent `[V]` (Thonky : « dead end », « several waves of enemies » ; TheGamer : « open area that resembles an arena », les ennemis brisent des murs de glace). Le dernier est un chionope (*Snowclops*) ; le vaincre ouvre la suite `[R]` (Thonky). Dans la zone suivante, vaincre tous les clareibis (*Dove Aevis*) : l'un d'eux laisse la Clef d'hérétique (*Finger of the Apostate*) ; la ramasser, puis ouvrir la porte du cirque aux stalactites (*Door to Oblivion*) qui mène à Fenrir `[R]` (Thonky).
- Tracé sur la carte : aucune source lue ne décrit le chemin ni ne situe l'entrée. Le tracé de la fiche est lu sur la carte, d'après la forme des galeries et l'ordre des repères nommés : départ supposé au bout de la galerie du sud-est, montée vers le Tunnel de l'hérésie, puis la Baume de la Sérénité, la boucle du nord, le Précipice des Blizzards, la descente par l'ouest vers la grande salle du centre, la Cache des hérétiques et le Cirque aux stalactites `[?]`. Là où la carte montre deux passages (autour du Tunnel de l'hérésie, entre la Baume et le Précipice), le choix est arbitraire.

Salles des boss : aucune source lue ne donne de coordonnées (les infobox du CGW sont vides). Placement d'après les objectifs du jeu, les repères nommés et la forme des salles `[?]`, à confirmer en jeu :

- Wandill : salle ronde de la Baume de la Sérénité, centre vers 55.4, 41.4, rayon ≈ 1,75 % de l'image (≈ 18 unités). L'objectif « Franchir la baume de la Sérénité » précède le deuxième tronçon ; Thonky place Wandill juste après l'objectif « Clear Silence ».
- Yéti : salle ronde du Précipice des Blizzards, centre vers 40.1, 38.5, rayon ≈ 1,8 % (≈ 18 unités). Thonky place le yéti juste après l'objectif « Clear Conviction ».
- Fenrir : salle ronde du Cirque aux stalactites, centre vers 50.0, 56.3, rayon ≈ 2,5 % (≈ 25 unités). Thonky : la porte « to Oblivion » mène au dernier combat.

Wandill (combat que les notes de 6.2 ne citent pas) :

- Glaciation (*Frozen*) : plusieurs attaques du combat en donnent une charge ; à quatre charges, elle devient Congélation (*Deep Freeze*) `[V]` (données du jeu, description du statut ; CGW ; Thonky ; TheGamer). Congélation immobilise un court moment `[V]` (CGW : « for a short duration », « stunned » ; Thonky : « unable to move » ; TheGamer : « rooting you in place and making you unable to attack »). TheGamer : le soigneur surveille les charges du groupe ; CGW : les soigneurs surveillent leurs propres charges et remontent la vie du groupe avant d'être eux-mêmes figés `[R]`.
- Guillotine de glace (*Ice Guillotine*) : court cône devant lui ; le tank le tourne dos au groupe `[V]` (Thonky, TheGamer ; données : cône de rayon 8). CGW ne la cite pas.
- Congère (*Snow Drift*) : dégâts sur tout le groupe, après un délai `[V]` (CGW : « unavoidable raid-wide damage » ; TheGamer ; Thonky : « delayed effect »). Charge de Glaciation : désaccord. CGW (« Keep moving to negate the debuff ») et Thonky (« You need to keep moving to avoid getting a stacking Frozen status ») disent qu'on l'évite en restant en mouvement au moment où l'attaque tombe ; TheGamer dit qu'elle est inévitable. La fiche suit les deux premiers et le dit (« d'après deux guides sur trois ») `[?]`. Aucune source ne dit si les dégâts tombent à la fin de la barre d'incantation ou après : la fiche dit de bouger jusqu'à ce qu'ils tombent.
- Vague de froid (*Cold Wave*) : cercles au sol qui donnent une charge de Glaciation à qui y reste `[V]` (CGW : un cercle sous chaque joueur ; Thonky : plusieurs cercles dans la salle ; TheGamer : un cercle visé ; données : cercle de rayon 8, 4 s).
- Bombos du gel (*Frost Bomb*) : apparaissent au fil du combat ; s'ils ne sont pas tués à temps, ils lancent Combustion hypothermique (*Hypothermal Combustion*), qui touche toute la salle et donne une charge de Glaciation `[V]` (CGW, Thonky, TheGamer). CGW : ils explosent au bout d'un moment « or when they get low health » `[R]`. Thonky : Wandill peut lancer lui-même Combustion hypothermique sur toute la salle `[R]`.
- Tundra : couvre de glace le bord de l'arène ; y rester donne des charges de Glaciation `[V]` (Thonky : à partir de 33 % de vie environ, « ring of ice around the edge » ; TheGamer : « outer edge of the arena in blue ice », jusqu'à la fin du combat). CGW ne la cite pas.

Yéti (combat refait en 6.2) :

- Frappe (*Buffet*) : large cône devant lui ; le tank le tourne dos au groupe `[V]` (CGW, Thonky, TheGamer ; données : cône de 120°, rayon 12, 3 s).
- Aquilons (*Northerlies*) : dégâts sur tout le groupe `[V]` (Thonky, TheGamer ; données : cercle de rayon 80), puis des boules de neige (*Snowball*) apparaissent, six d'après CGW, qu'on ne peut pas cibler `[R]`. Le yéti en fait grossir certaines `[V]` (CGW : il souffle sur une ou deux, « will breathe on one to two » ; Thonky : « one or more » ; TheGamer : « a snowball »). Le souffle est sans doute Brise glaçante (*Frozen Mist*), qui figure dans le bloc d'actions et qu'aucun guide ne nomme (interprétation).
- Soulèvement (*Updrift*) : lancé peu après Aquilons, projette joueurs et boules de neige en l'air, inflige des dégâts `[V]` (CGW, TheGamer) ; CGW seul : « preventing movement » `[R]`. En retombant, chaque boule explose en cercle autour d'elle : petit cercle pour les petites, grand cercle pour les grosses `[V]` (CGW, Thonky, TheGamer ; données : Neige légère, rayon 2, et Neige épaisse, rayon 15). Parade : s'éloigner des grosses boules avant Soulèvement `[R]` (TheGamer : « move away from the large snowballs before the Yeti casts Updrift » ; Thonky : garder ses distances). Au fil du combat, davantage de boules et davantage de grosses `[R]` (TheGamer).
- Gyrocoup (*Spin*) : un cercle autour du yéti, aussitôt suivi d'un anneau qui couvre le reste de la salle ; rester juste hors du cercle, puis y entrer dès qu'il a frappé `[V]` (CGW, Thonky, TheGamer ; données : cercle de rayon 11, puis Cercle givrant, anneau). Thonky : les deux zones se recouvrent un peu `[R]`.
- Pointe givrante (*Frozen Spike*) : un cercle sur chaque joueur ; s'écarter les uns des autres `[V]` (Thonky : « on all players », après Gyrocoup ; TheGamer ; CGW : « Player targeted AoE » ; données : cercle de rayon 6).

Fenrir (combat refait en 6.2) :

- Tempête de mille ans (*Thousand-year Storm*) : dégâts sur tout le groupe, inévitables `[V]` (CGW, Thonky, TheGamer).
- Morsure écliptique (*Ecliptic Bite*) : gros coup sur le tank `[V]` (CGW : « very high damage tank buster » ; Thonky ; données : une cible, 5 s). CGW : après Cri lunaire, Fenrir bondit sur le tank, sans avertissement, dégâts modérés ; TheGamer attribue ce bond à Morsure écliptique `[R]`.
- Cri au ciel (*Heavensward Roar*) : long cône `[V]` (CGW : devant Fenrir, « move to Fenrir's sides or rear » ; Thonky : vise un joueur au hasard, « be sure not to be in front of Fenrir » ; données : cône de 60°, rayon 50, 5 s). Désaccords : la cible (devant lui d'après CGW, un joueur au hasard d'après Thonky ; TheGamer décrit sous l'ancien nom *Heavensward Howl* une attaque rapide devant lui, peu fiable sur ce point) ; CGW dit qu'aucune zone ne se dessine au sol, alors que la ligne d'action porte un dessin au sol : la fiche ne dit rien du dessin.
- Lune hurlante (*Howling Moon*) puis Cri lunaire (*Lunar Cry*) `[V]` (CGW, Thonky, TheGamer) : quatre cercles se dessinent, quatre stalactites (*Icicle* ; « Pillars » chez TheGamer) y tombent, en losange d'après CGW ; données : Chute (*Pillar Impact*), cercle de rayon 4. Fenrir lance alors Cri lunaire, une longue incantation (8 s d'après les données) : il faut se cacher derrière une stalactite, hors de sa vue. Qui n'est pas caché est mis hors de combat d'après CGW (« instantly knock out »), prend de gros dégâts et Congélation d'après TheGamer : désaccord sur l'effet, pas sur la parade.
- Dès la fin de Cri lunaire, les stalactites explosent en cercle autour d'elles (Thonky et TheGamer au pluriel) : s'en éloigner aussitôt `[V]` (CGW : fige 10 secondes et inflige des dégâts qui durent ; Thonky : Congélation ; TheGamer ; données : Éclatement, *Pillar Shatter*, cercle de rayon 8, 2 s). CGW : on peut aussi se tenir caché mais assez loin de la stalactite `[R]`.
- À partir de la deuxième fois, trois stalactites sur quatre changent d'aspect, à un moment que les guides ne situent pas de la même façon (roses d'après CGW, violettes d'après TheGamer, fissurées de rouge d'après Thonky) et éclatent en cercle avant la fin de Cri lunaire ; une seule reste bleue et intacte : c'est derrière elle qu'il faut se cacher `[V]` (CGW, Thonky, TheGamer). La première fois, les quatre conviennent `[V]` (CGW, TheGamer).
- CGW : le combat alterne les dégâts de groupe, Cri au ciel et le couple Lune hurlante / Cri lunaire `[R]`.

Limites :

- Aucune source lue ne donne le nombre de bombos du gel, le moment de leur apparition, ni l'ordre exact des attaques des trois boss.
- Les schémas de la fiche sont indicatifs : la taille des cercles suit les rayons des données du jeu ramenés à l'échelle de la carte, mais leur place, leur nombre et l'orientation des cônes ne viennent d'aucune source, sauf mention.
