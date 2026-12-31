# Sources — fiche d'instance : Nalloncques

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon (Heavensward, patch 3.0) n'a pas été refait : les notes officielles ne signalent que des retouches (4.5, 6.1, 6.2, voir plus bas), et les combats gardent leurs lignes d'action d'origine. Les guides plus anciens restent donc valables, sauf sur la chute dans le vide (6.1). Aucun n'a été revérifié en jeu au patch 7.58.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — index des notes de mise à jour | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | toutes | 137 adresses listées, 136 pages téléchargées, recherche du nom « Nalloncques » : huit pages (3.1, 3.2, 3.3, 3.4, 3.5, 4.5, 6.1, 6.2) |
| Lodestone FR — notes 4.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/97099ccfaf4a9977e2b8897d9534e0bfeb87361c/ | 2026-12-31 | 4.5 | Correction de Résurrectotem |
| Lodestone FR — notes 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2026-12-31 | 6.1 | Résurrection possible après une chute ; mode exploration |
| Lodestone FR — notes 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2026-12-31 | 6.2 | Indices visuels de certains mécanismes modifiés, sans détail |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/618168354ea/ | 2026-12-31 | 7.58 | Les trois boss, quatre coffres avec coordonnées, composition, 90 minutes |
| CGW — Neverreap | https://ffxiv.consolegameswiki.com/wiki/Neverreap (texte brut, `action=raw`) | 2026-12-31 | page actuelle | Infobox, objectifs, boss, coffres ; ne parle pas des Renforts |
| CGW — pages des boss, des ennemis et de la quête | `…/Nunyenunc`, `…/Canu_Vanu`, `…/Waukkeon`, `…/Reap_What_You_Sow` (`action=raw`) | 2026-12-31 | 3.0 (infobox) | Aucune coordonnée de boss ; quête : donneur, lieu, prérequis, « unlocks » |
| TheGamer — FFXIV: Neverreap Dungeon Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-heavensward-neverreap-dungeon-guide-walkthrough/ | 2026-12-31 | publié le 25 février 2022 (6.0x, avant 6.1) | Le guide le plus complet : parcours, œufs du tonnerre, attaques des trois boss |
| Game8 (japonais) — ネバーリープの攻略と解放 | https://game8.jp/ff14/314734 | 2026-12-31 | mis à jour le 20 novembre 2025 (7.3x) | Attaques des trois boss, conseils sur Turbine |
| Game乱舞 (japonais) — ネバーリープの攻略情報まとめ | https://gameranbu.jp/ff14/2b5763eb1b766d4ffa0e | 2026-12-31 | mis à jour le 24 août 2020 (5.3) | Parcours, attaques, cumul de Vent arrière |
| Lodestone — blog de joueur « Neverreap mini-guide » | https://na.finalfantasyxiv.com/lodestone/character/9622634/blog/2657424 | 2026-12-31 | 30 novembre 2015 (3.1) | Conseils d'un joueur DPS, et commentaires |
| Akurosia — FFXIV Pocket Guide, Neverreap | https://ffxivguide.akurosia.org/hw/neverreap.html | 2026-12-31 | page « en travaux » | Relevé de combat : rattache les numéros d'action et d'altération à chaque boss ; pas de conseil |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, DawnContent, TerritoryType, Quest, Action, Status, BNpcName, ENpcResident, EObjName, EventItem, PlaceName, InstanceContentTextData, Map, MapMarker (fr, en, ja) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, formes et tailles, carte, repères |
| XIVAPI v2, image de la carte | https://v2.xivapi.com/api/asset/map/a2d2/00 | 2026-12-31 | même version | La carte du donjon, 2048 × 2048 |

Indépendance : le blog de 2015 et le CGW partagent des tournures (« Use Limit Break 2 as soon as possible ») et comptent pour une seule source là où ils disent la même chose. Les deux guides japonais se ressemblent aussi par endroits et comptent pour une seule. Un `[V]` de ce fichier demande donc au moins deux des trois familles : CGW et blog ; TheGamer ; guides japonais.

Illisibles ou non lus : GameSkinny (403), Gamer Escape (403), Icy Veins (403), Fandom (403) ; Eorzean Tavern, GuideStrats et Thonky (404) ; finalfantasyxivguides.com (sans réponse). Des extraits de GameSkinny et de GuideStrats n'ont été vus qu'à travers des résumés de moteur de recherche : non utilisés. Les vidéos liées n'ont pas été regardées.

## nalloncques-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Neverreap | Nalloncques | ContentFinderCondition 33 |
| Reap What You Sow | Oncques à Nalloncques | Quest 67648 |
| Heavensward | Les yeux rivés au ciel | Quest 67205 |
| the Sea of Clouds | L'Écume des cieux d'Abalathia | PlaceName (lieu de la quête 67648) |
| Sanu Vanu | Sanu Vanu | ENpcResident 1012066 |
| Tonu Vanu | Tonu Vanu | ENpcResident 1013331, 1013745 |
| Nunyenunc | Nunyenunc | BNpcName 3726 |
| Nunyenunc's shadow | ombre de Nunyenunc | BNpcName 3727 |
| Nunyenunc's feather | plume de Nunyenunc | BNpcName 3728 |
| Canu Vanu | Canu Vanu | BNpcName 3734 |
| Canu Vanu's totem | totem de Canu Vanu | BNpcName 3735 |
| waukkeon | waukkeon | BNpcName 3740 |
| divine wind | tornade du divin | BNpcName 3741 |
| divine mist | larme du divin | BNpcName 3742 |
| divine gale | souffle du divin | BNpcName 3743 |
| thunder egg | œuf du tonnerre | EventItem 2001568 |
| cloud altar | autel des nuages | EObjName 2005130 à 2005134 (cinq lignes) |
| Countershade | Contre-illumination | Action 3882 (autour du lanceur, portée 40, immédiat) |
| Filoplumes | Filoplumes | Action 3883 (ligne longue de 6, large de 3, immédiat) |
| Feather Squall | Bourrasque de plumes | Action 3884 (lancement, 2 s) et 3885 (cercle de rayon 6, 3 s) |
| Sideslip | Glissade | Action 3886 (autour du lanceur, portée 40, immédiat) |
| Sacred Totem | Totem sacré | Action 4108 (lancement, 5 s) et 4109 (cercle de rayon 1) |
| Totem Chant | Résurrectotem | Action 4110 (cercle de rayon 12, 12 s) |
| Vanu Stripe | Frappe vanu vanu | Action 4111 (cône de 90°, portée 9, 2 s) |
| Morrowcloud | Nuage matinal | Action 4112 (une cible, 2 s) |
| Strong Wind | Tornade | Action 4113 (rayon 4) et 4558 |
| Deep Depression | Dépression dynamique | Action 4114 |
| Vacuum Wave | Vague de vide | Action 4115 (cercle de rayon 5, immédiat) |
| Turbine | Turbine | Action 4116 (autour du lanceur, portée 40, 5 s, dessin de recul au sol) |
| Fin Rays | Lépidotriche | Action 4117 (cône, portée 9, immédiat) |
| 74 Degrees | Aqua-tir | Action 4118 (une cible, immédiat ; en japonais ウォーターショット) |
| Overflow | Inondation | Action 4119 (autour du lanceur, portée 40, immédiat) |
| Esuna | Guérison | Action 7568 |
| Arm's Length | Portée de bras | Action 7548 |
| Surecast | Stoïcisme | Action 7559 |
| Dropsy | Œdème | Status 531 (« Des dégâts périodiques d'eau sont subis. ») |
| Bleeding | Saignement | Status 273 |
| Vulnerability Up | Vulnérabilité augmentée | Status 202, 714 |
| Tailwind | Vent arrière | Status 678 (« La force du vent augmente l'esquive. ») |
| Windwall | Mur de vent | Status 679 (« Un mur de vent entoure le corps, permettant d'esquiver toutes les attaques. ») |
| Invincibility | Invulnérable | Status 325 |
| Damage Up | Bonus de dégâts | Status 443 |
| Transporting | Charge | Status 404 (« Transporte une charge jusqu'à ce que la fatigue oblige à la poser. ») |
| the Pebble That Skips | Îles de Sautepierre | PlaceName 1539 |
| the Trees That Sway | Promenade de Berçarbre | PlaceName 1540 |
| the Water That Sings | Parc de Bondisseau | PlaceName 1541 |
| the God Who Whispers | Île des Bourrasques divines | PlaceName 1542 |
| the Wind That Summons | Autel de Flânevent | PlaceName 1543 |
| the Cloud That Laughs | Berceau des nuages | PlaceName 1544 |
| Arrive at the God Who Whispers | Atteindre l'île des Bourrasques divines | InstanceContentTextData 9101 |
| Arrive at the Wind That Summons | Atteindre l'autel de Flânevent | InstanceContentTextData 9102 |
| Arrive at the Cloud That Laughs | Atteindre le Berceau des nuages | InstanceContentTextData 9103 |

Les objectifs du jeu `[O]` nomment les salles, pas les boss. Aucun nom n'est masqué : le Lodestone donne « Nunyenunc », « Canu Vanu » et « Waukkeon » en tête de leurs récompenses, et la description officielle de la mission nomme le waukkeon. Le français et l'anglais donnent les mêmes noms de boss. Les lignes 9104 à 9107 sont des répliques : non reprises.

Rattachement des actions : le relevé d'Akurosia attribue 3882 à 3886 à Nunyenunc, 4108 à 4112 à Canu Vanu, 4114 à 4119 au waukkeon, 4113 à la tornade du divin (*Divine Wind*) `[R]`. Formes et tailles : `CastType` (1 = une cible, 2 = cercle, 3 = cône, 4 = ligne, 6 = autour du lanceur), `EffectRange`, `XAxisModifier`, `Cast100ms`, `Omen` `[O]`.

Une seule mission porte ce nom, et une seule utilise le territoire 420 (`a2d2`) : pas d'autre difficulté `[O]`. Le territoire n'a pas le suffixe `_re` des donjons refaits `[O]`.

Quêtes `[O]` (XIVAPI) :

- 67648 « Oncques à Nalloncques » (*Reap What You Sow*), genre « Abalathia » (*Abalathian Sidequests*, quête annexe), niveau 60, donnée par Sanu Vanu dans L'Écume des cieux d'Abalathia. Quête préalable : 67205 « Les yeux rivés au ciel » (*Heavensward*), niveau 60, genre « Chroniques ishgardaises » (épopée).
- `InstanceContentUnlock` vaut 0 pour 67648 : les données lues ne rattachent pas la quête à la mission. Le lien vient de la description officielle de la mission (la demande des Zundu) `[O]` et des guides `[R]` (CGW : `req-quest`, « unlocks » ; TheGamer ; Game8 ; Game乱舞).

Carte `[O]` (XIVAPI Map 230) : `a2d2/00`, la seule du territoire, SizeFactor 200, sans décalage. Une coordonnée du jeu *c* tombe à (c − 1) × 200 / 100 / 41 × 100 % de l'image (formule de `tools/cartes.py`).

Repères `[O]` (MapMarker 174 ; pixels sur 2048, puis % de l'image) :

| Lieu | Pixels | % | Icône |
|---|---|---|---|
| Îles de Sautepierre | 740, 1520 | 36.1, 74.2 | non |
| Île des Bourrasques divines | 1132, 1468 | 55.3, 71.7 | oui (60442) |
| Promenade de Berçarbre | 1320, 1226 | 64.5, 59.9 | non |
| Autel de Flânevent | 1366, 1004 | 66.7, 49.0 | oui (60442) |
| Parc de Bondisseau | 1344, 632 | 65.6, 30.9 | non |
| Berceau des nuages | 1370, 340 | 66.9, 16.6 | oui (60442) |

## nalloncques-normal

Nalloncques, mission 33 : niveau 60, synchronisé au 60, niveau d'objet moyen 145, synchronisé au 210, 4 joueurs `[O]` (XIVAPI ; Lodestone : « 1 à 4 joueurs (1 tank, 1 soigneur, 2 DPS) », « Temps limite : 90 minutes »).

- Donjon optionnel de Heavensward `[V]` (quête annexe `[O]` ; TheGamer : « optional dungeons »).
- Déblocage : quête « Oncques à Nalloncques » (*Reap What You Sow*), Sanu Vanu `[V]`. Coordonnées : 11.8, 14.8 (CGW) ; 11.7, 14.9 (Akurosia, Game8) `[R]` ; la page du site prend celles des données du jeu.
- Entrée dans L'Écume des cieux d'Abalathia, 40, 7 `[R]` (CGW, infobox).
- Pas de Renforts `[O]` : aucune des 77 lignes de DawnContent ne porte la mission 33, et aucune note officielle ne cite Nalloncques parmi les donjons ajoutés aux Renforts. Mode exploration depuis 6.1 `[O]`.
- Mission aléatoire « donjons avancés » (`HighLevelRoulette`) `[O]`.
- Trois boss, dans l'ordre : Nunyenunc, Canu Vanu, waukkeon `[V]` (Lodestone, CGW, TheGamer, Game8).

Ce que les mises à jour ont changé `[O]` :

- 4.5 : correction d'un défaut de Résurrectotem (des totems dans la zone ne se transformaient pas, d'autres hors de la zone se transformaient). La règle voulue est donc bien : dedans, il se transforme ; dehors, non.
- 6.1 : « il est désormais possible d'être ressuscité après une chute entraînant un KO » dans Nalloncques. Les guides qui disent la chute sans retour décrivent l'état d'avant.
- 6.2 : « les indices visuels associés à certains mécanismes ont été modifiés » dans Nalloncques, sans dire lesquels.

Parcours :

- Au début, parler à Tonu Vanu, qui remet cinq œufs du tonnerre (*Thunder Eggs*), à poser sur les autels des nuages (*Cloud Altars*) pour ouvrir le chemin ; il en redonne autant qu'il en faut `[R]` (TheGamer). CGW (réplique de Tonu Vanu) : le vent emporte plus loin celui qui pose un œuf `[R]`. XIVAPI : l'objet et cinq lignes « autel des nuages » `[O]`.
- Tornades mobiles sur les premières parties du chemin : dégâts et projection en l'air `[R]` (TheGamer).
- Chemin presque sans embranchement `[R]` (Game乱舞 : « en gros une seule route »). Des geysers donnent Œdème (*Dropsy*) : à éviter `[R]` (Game乱舞 : « sur le chemin jusqu'au boss 3 », ce qui peut aussi désigner tout le parcours ; la fiche retient le chemin du dernier boss, où la carte montre de l'eau).
- Quatre coffres situés par le Lodestone `[O]`, qui ajoute que leur nombre « varie en fonction de certaines conditions de la mission » ; Game8 en liste cinq en chemin (le premier avec des potions), sans les situer `[?]`. Coordonnées (Lodestone, mêmes valeurs dans le CGW) : 14.3, 14.3 ; 12.9, 12.9 ; 14.3, 9.2 ; 14.0, 6.4, soit sur l'image 64.9, 64.9 ; 58.0, 58.0 ; 64.9, 40.0 ; 63.4, 26.3 (en %). Tous tombent au bord du chemin après le premier boss.
- Tracé (lecture de la carte) `[?]` : trois îles à l'ouest, une salle ronde (Nunyenunc), un chemin en zigzag, une salle ronde (Canu Vanu), un chemin vers le nord, deux petites îles entourées d'eau, une salle ronde (waukkeon). Le départ n'est situé par aucune source ; la fiche le place au bout ouest de la première île, le plus loin du premier boss. De petites marques rectangulaires au bord des îles (34.3, 78.5 ; 41.5, 78.4 ; 49.7, 71.1 ; 57.5, 70.7) sont sans doute les autels : interprétation. Comment on passe d'une petite île à l'autre sur l'eau n'est dit par aucun guide lu.
- Salles des boss `[?]` : aucune source ne donne de coordonnée. Les trois objectifs du jeu nomment trois lieux dans l'ordre des trois boss, et les repères à icône de ces lieux tombent au centre des trois disques de la carte : Nunyenunc sur l'île des Bourrasques divines (55.2, 71.7), Canu Vanu à l'autel de Flânevent (66.7, 49.0), le waukkeon au Berceau des nuages (66.8, 16.6) ; rayon mesuré sur l'image : 1.9 % environ, soit près de 19 m du jeu.

Nunyenunc :

- Filoplumes : coup court devant lui ; le tank le tourne dos au groupe `[R]` (TheGamer : « short cone » ; XIVAPI : ligne de 6 sur 3, sans temps de préparation).
- Bourrasque de plumes (*Feather Squall*) : cercles au sol à éviter `[V]` (CGW, TheGamer, Game8). TheGamer : sur des joueurs et à des endroits au hasard ; Game8 et Game乱舞 : trois cercles au hasard. La fiche ne donne pas le nombre.
- Glissade (*Sideslip*) : dégâts sur tout le groupe `[R]` (TheGamer ; XIVAPI : portée 40).
- Il se cache `[V]` (CGW, blog, TheGamer, Game8, Game乱舞) : le boss disparaît, la salle se couvre de nuages ; chercher l'ombre de Nunyenunc et la vaincre pour les dissiper. Au bord de la salle `[V]` (CGW : « run around the edge » ; Game8, Game乱舞 : « quelque part sur le pourtour »). Tous reçoivent Œdème (*Dropsy*) `[V]` (TheGamer, Game8). Se séparer pour chercher `[R]` (TheGamer). TheGamer appelle la phase *Cloud Shadows* ; les données et Akurosia donnent Contre-illumination (*Countershade*) : la fiche ne nomme pas l'attaque.
- Déclencheur : baisse de la vie du boss `[R]` (Game乱舞), sans seuil. TheGamer : l'enchaînement se répète.
- Plumes de Nunyenunc : elles explosent si on les laisse, blessent et donnent Vulnérabilité augmentée `[V]` (CGW, TheGamer, Game8). Elles apparaissent quand on attaque l'ombre `[V]` (TheGamer, Game8). Ordre : l'ombre, puis les plumes `[V]` (TheGamer, blog).

Canu Vanu :

- Frappe vanu vanu (*Vanu Stripe*) : cône devant lui `[V]` (TheGamer, Game8 ; XIVAPI : 90°, portée 9, 2 s). Tank : le tourner dos au groupe `[R]` (TheGamer).
- Nuage matinal (*Morrowcloud*) : un joueur au hasard, dégâts et Saignement, à retirer avec Guérison (*Esuna*) `[V]` (CGW, TheGamer, Game8).
- Totem sacré (*Sacred Totem*) : marque des joueurs, un totem tombe à leur place `[V]` (CGW, TheGamer, Game8). Deux à quatre joueurs `[R]` (Game乱舞). S'écarter en tenant compte des totems déjà posés `[R]` (CGW, blog : une seule famille).
- Résurrectotem (*Totem Chant*) : grand cercle violet ; les totems dedans à la fin du lancement se réveillent ; les soulever et les porter dehors `[V]` (CGW, blog, TheGamer, Game8 ; notes 4.5 `[O]`). Cible : un endroit au hasard (CGW) ou près d'un totem (TheGamer) `[?]`, non repris. Le cercle ne blesse pas les joueurs `[R]` (CGW). Lancement de 12 s `[O]`. Porter un totem donne Charge (*Transporting*), qui oblige à le poser au bout d'un moment `[O]` (description), 30 s d'après Akurosia `[R]` : plus long que le lancement, non repris.
- Totem réveillé : il devient le totem de Canu Vanu, et le boss est invulnérable tant qu'il est là `[V]` (CGW, TheGamer, Game8). Bonus de dégâts qui se cumule `[R]` (TheGamer ; Akurosia relève l'altération sans la rattacher). Game乱舞 dit le boss invulnérable et inactif pendant tout le lancement : non repris, aucun autre guide ne le dit `[?]`.

Waukkeon :

- Salle ronde sans barrière : on peut tomber `[V]` (TheGamer, Game8, Game乱舞, CGW).
- Larme du divin (*Divine Mist*) : le boss vise un joueur au hasard et une larme apparaît sur lui `[V]` (CGW, TheGamer, Game8). Game8 nomme l'attaque ウォーターショット, c'est-à-dire Aqua-tir (*74 Degrees*, Action 4118) ; TheGamer fait d'Aqua-tir une attaque à part, après Inondation : `[?]`, la fiche ne nomme pas l'attaque. La larme attaque des joueurs au hasard `[R]` (TheGamer).
- Quand la tuer : tout de suite (TheGamer, blog et un commentaire) ; CGW dit de l'ignorer d'abord, puis de la tuer avant les souffles. Divergence : la fiche suit la majorité, et reprend l'ordre larme puis souffles pour la suite.
- Inondation (*Overflow*) : dégâts sur tout le groupe `[R]` (TheGamer ; XIVAPI : portée 40).
- Vent arrière (*Tailwind*) : altération du boss qui se cumule avec le temps `[V]` (TheGamer, Game乱舞) ; à 8, il devient intouchable et charge `[R]` (Game乱舞). La fiche ne donne pas le chiffre.
- Souffles du divin (*Divine Gales*) : le boss se rend intouchable (Mur de vent, *Windwall*), traverse la salle en blessant ceux qui sont sur sa route, et les souffles apparaissent ; les tuer tous met fin à la phase `[V]` (CGW, TheGamer, Game8, Game乱舞). Trois souffles `[R]` (blog).
- Turbine, dès les souffles vaincus : dégâts sur tous et recul `[V]` (CGW, TheGamer, Game8, Game乱舞). Le boss se met près d'un bord `[R]` (TheGamer ; CGW le sous-entend). Se coller à lui avec le plus de place possible derrière soi `[V]` (CGW, blog, TheGamer, Game乱舞). Portée de bras ou Stoïcisme annulent le recul `[R]` (Game8). Ne pas courir au-delà du boss `[R]` (blog).
- Tornades : elles se promènent, blessent et projettent en l'air `[V]` (CGW, TheGamer ; Game8, Game乱舞 : elles naissent avec Turbine). Quand elles apparaissent varie selon les guides : la fiche écrit « autour de Turbine ».
- Chute : K.O., mais résurrection possible depuis 6.1 `[O]` ; Game8 (2025) dit seulement que la chute est mortelle.
- Lépidotriche (*Fin Rays*), Dépression dynamique et Vague de vide : relevées par Akurosia, décrites par aucun guide lu `[?]`. D'après sa forme, Lépidotriche serait un cône devant le boss, sans préparation : la fiche dit seulement au tank de le tourner dos au groupe, au conditionnel. Les deux autres ne sont pas reprises.
- CGW et blog : utiliser la transcendance dès que possible contre les tornades `[R]`. Conseil discuté dans les commentaires du blog : non repris.

Conseils de la fiche qui ne sont tirés d'aucun guide : sortir du cône de Frappe vanu vanu par le côté (tank ; déduit des 2 s de préparation et du dessin au sol) ; lancer Portée de bras ou Stoïcisme pendant la préparation de Turbine (5 s) ; remonter la vie de tous avant la fin des souffles (déduit de Turbine) ; ne pas se coller au bord pendant la charge ni en fuyant une tornade ; attirer le totem réveillé sur le tank ; ne pas regrouper les ennemis sur le passage d'une tornade ; chaque rôle peut porter un totem (aucun guide ne réserve cette tâche ; Game乱舞 : « tous ensemble »).
