# Sources — fiche d'instance : Les Vestiges de la cité d'Amdapor (normal et brutal)

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Ne pas confondre avec Le Château d'Amdapor (*Amdapor Keep*, missions 14 et 29), autre donjon.

Aucune des deux versions n'a été refaite : ni l'une ni l'autre n'a de Renforts (aucune ligne `DawnContent` pour les missions 22 et 140 `[O]` ; CGW : `modes = explorer` pour les deux), la page du Console Games Wiki (CGW) n'a pas de section « History », et les pages de CGW des patchs 6.1 à 7.4 ne citent pas le donjon. C'est une absence de mention, pas une confirmation `[?]`. Les guides de 2014 (normal) et de 2022 décrivent donc, sauf surprise, les combats actuels ; les données du jeu (feuilles Action et Status de XIVAPI) servent de second appui.

## sources-lues

Sources lues pour le normal (le 2026-12-31) :

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — The Lost City of Amdapor | https://ffxiv.consolegameswiki.com/wiki/The_Lost_City_of_Amdapor (lu en texte brut, `action=raw`) | 2026-12-31 | 2.2 (infobox), stratégie non datée | Objectifs, ennemis, attaques des trois boss, coordonnées des coffres |
| CGW — pages des boss, de la quête et des patchs | `…/Decaying_Gourmand`, `…/Arioch`, `…/Diabolos`, `…/One_Night_in_Amdapor`, `…/Patch_6.1` à `…/Patch_7.4` (`action=raw`) | 2026-12-31 | 2.2 ; 6.1 à 7.4 | Coordonnée de Diabolos (11, 11) ; quête de déblocage ; aucune mention du donjon dans les patchs 6.1 à 7.4 |
| Gamer Escape — The Lost City of Amdapor | https://ffxiv.gamerescape.com/wiki/The_Lost_City_of_Amdapor (`action=raw`) | 2026-12-31 | 2.2 (infobox) | Objectifs, liste des ennemis (dont *Mimic*), tableaux des attaques des trois boss, conseils |
| TheGamer — The Lost City Of Amdapor Dungeon Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-the-lost-city-of-amdapor-normal-dungeon-guide-walkthrough/ | 2026-12-31 | modifié le 2022-06-17 (6.x) | Déblocage, ennemis du parcours, attaques nommées des trois boss |
| FFXIV Guild — FFXIV Lost City of Amdapor Guide | https://ffxivguild.com/?p=6616 | 2026-12-31 | 2014 (2.2), modifié le 2018-04-13 | Ennemis du parcours, trois boss ; se trompe sur le déblocage (« Mor Dhona ») : non repris |
| GameSkinny — The Lost City Of Amdapor Diabolos Guide | https://www.gameskinny.com/tips/ffxiv-the-lost-city-of-amdapor-diabolos-guide/ | 2026-12-31 | publié le 2014-03-27 (2.2) | Diabolos seul : portes, moment d'ouvrir la seconde porte |
| FFXIV Info — The Lost City of Amdapor | https://www.ffxivinfo.com/dungeons/the-lost-city-of-amdapor | 2026-12-31 | non daté (texte écrit pour 2.2) | Trois boss ; l'encadré de tête attribue à tort le déblocage à une autre quête, le texte donne la bonne |
| Just Push Start — Lost City of Amdapor (Diabolos) Overview | https://www.justpushstart.com/?p=137603 | 2026-12-31 | 2014-03-28 | Reprend FFXIV Guild presque mot pour mot (première page seule lue) : pas comptée comme source indépendante |
| Eorzean Tavern — The Lost City of Amdapor | https://eorzeantavern.com/the-lost-city-of-amdapor/ | 2026-12-31 | « Updated 23 October 2026 · Current for Patch 7.58 » | Réécriture de CGW (mêmes faits) : pas comptée comme source indépendante |
| Lodestone FR — Base de données d'Éorzéa, Les Vestiges de la cité d'Amdapor | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/87d3b951d3d/ | 2026-12-31 | « Version : mise à jour 7.58 » | Niveau, IL, noms français des trois boss |
| XIVAPI v2, feuilles ContentFinderCondition, DawnContent, Quest, BNpcName, ENpcResident, EObjName, PlaceName, Action, Status, Emote, Map (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… , https://v2.xivapi.com/api/asset/map/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français ; forme, portée et durée d'incantation des attaques ; cartes |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Missions 22 et 140 ; quêtes 66925 et 67818 |

Sources lues pour le brutal (le 2026-12-31) :

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — The Lost City of Amdapor (Hard) | https://ffxiv.consolegameswiki.com/wiki/The_Lost_City_of_Amdapor_(Hard) (`action=raw`) | 2026-12-31 | 3.2 (infobox), stratégie non datée | Objectifs, ennemis, attaques des trois boss, entrée, coffres |
| CGW — pages des boss et de la quête | `…/Achamoth`, `…/Winged_Lion`, `…/Kuribu`, `…/One_More_Night_in_Amdapor` (`action=raw`) | 2026-12-31 | 3.2 | Fiches sans stratégie ni coordonnées ; quête de déblocage |
| Gamer Escape — The Lost City of Amdapor (Hard), Achamoth | https://ffxiv.gamerescape.com/wiki/The_Lost_City_of_Amdapor_(Hard) et `…/Achamoth` (`action=raw`) | 2026-12-31 | 3.2 (infobox) | Objectifs, ennemis du parcours, tableaux des attaques des trois boss ; Achamoth situé dans « Tower of White (Hard) » |
| TheGamer — The Lost City Of Amdapor (Hard) Dungeon Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-heavensward-lost-city-of-amdapor-hard-dungeon-guide-walkthrough/ | 2026-12-31 | 2022-03-10 (6.x) | Déblocage, parcours, attaques des trois boss par phase |
| Raven's Reminders — Lost City of Amdapor (Hard) | https://ravensreminders.com/tldrguide/lost-city-of-amdapor-hard/ | 2026-12-31 | modifié le 2022-03-07 | Aide-mémoire très court ; renvoie à CGW et à Gamer Escape pour le détail : appui faible |
| FFXIV Info — The Lost City of Amdapor (Hard) | https://www.ffxivinfo.com/dungeons/the-lost-city-of-amdapor-hard | 2026-12-31 | non daté | Déblocage, noms des boss, « 3 maps » ; pas de stratégie |
| Eorzean Tavern — The Lost City of Amdapor (Hard) | https://eorzeantavern.com/the-lost-city-of-amdapor-hard/ | 2026-12-31 | « Current for Patch 7.58 » | Réécriture de CGW : pas comptée comme source indépendante |
| Lodestone FR — Les Vestiges de la cité d'Amdapor (brutal) | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/193a96b0fa4/ | 2026-12-31 | « Version : mise à jour 7.58 » | Niveau, noms français des trois boss |

Illisibles ou sans page : Icy Veins (404 pour le normal, pas de page trouvée pour le brutal), GuideStrats (404 à la lecture automatique), Fawnleaper (404), FFXIV Guild (pas de page trouvée pour le brutal). Les vidéos liées par CGW et Gamer Escape n'ont pas été regardées. Aucun guide en français trouvé. Aucune source lue n'a de carte annotée de l'un ou l'autre donjon.

## vestiges-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Lost City of Amdapor | les Vestiges de la cité d'Amdapor | ContentFinderCondition 22 |
| the Lost City of Amdapor (Hard) | les Vestiges de la cité d'Amdapor (brutal) | ContentFinderCondition 140 |
| South Shroud | Forêt du sud | PlaceName 56 |
| Old Gridania | Vieille Gridania | PlaceName 53 |
| Camp Tranquil | Camp des Sentes tranquilles | PlaceName 123 |
| Central Amdapor | Centre-ville d'Amdapor | PlaceName 1335 (normal), 1701 (brutal) |
| Sanctum of Dreams | Sanctuaire des Rêves | PlaceName 1336 (normal), 1702 (brutal) |
| The Crystallum | Crystallum | PlaceName 1703 |
| The Agora | L'Agora | PlaceName 1343 |
| Halcyon Court | Square du Calme | PlaceName 1344 |
| Tower of White | Tour des Guérisseurs | PlaceName 1345 |
| Dream Gate | Crypte des rêves | PlaceName 1346 |
| The Waking Nightmare | Le Cauchemar éveillé | PlaceName 1348 |
| E-Sumi-Yan, Raya-O-Senna, Alphene | (mêmes noms) | ENpcResident 1000692, 1004628, 1008543 (et d'autres lignes des deux premiers noms) |
| decaying gourmand | glouton putride | BNpcName 2556 |
| voracious maw | gueule vorace | BNpcName 2557 |
| Arioch | Arioch | BNpcName 2560 |
| ranch wamoura | wamoura de ranch | BNpcName 2561 |
| Diabolos | Diabolos | BNpcName 2564 |
| gravity orb | orbe de gravité | BNpcName 2567 |
| diabolic gate ; diabolical gate | porte d'outre-monde | BNpcName 2568 ; EObjName 2003262 à 2003265, 2004080 à 2004083 |
| mold colony | boule de pollen | BNpcName 2569 |
| tainted mold | spore impure | BNpcName 2570 |
| white magestone | tourelle de magie blanche | BNpcName 2571 |
| baalzephon | Baalzephon | BNpcName 2573 |
| hecteyes | hectoculus | BNpcName 2574 |
| dirty eye | œil souillé | BNpcName 2583 |
| mimic | mimic | BNpcName 2566 |
| Devour | Dévoration | Action 1846 |
| Dirty Sneeze | Éternuement sale | Action 1847 |
| Beatdown | Écrasement | Action 1848 |
| Spore Cloud | Nuage de spores | Action 1849 |
| Moldy Phlegm | Glaire moisie | Action 941 (et d'autres lignes du même nom) |
| Scale Flakes | Poussière érosive | Action 1896 ; Status 429 |
| Poison Dust | Poussière empoisonnée | Action 1898 |
| Stormwind | Vent orageux | Action 1900 |
| Eerie Soundwave | Onde lugubre | Action 1902 |
| Plague Swipe | Volée pestilentielle | Action 1903 |
| Corrosive Gale | Regard corrosif | Action 1904 |
| Diabolic Curse | Maléfice du néant | Action 1880, 1889 ; Status 424 |
| Camisado | Camisado | Action 1883 |
| Nightmare | Cauchemar | Action 1884 ; Status 423 |
| Graviball | Graviballe | Action 1890 |
| Critical Gravity | Gravitation critique | Action 1891 |
| Noctoshield | Nocto-bouclier | Action 1892 ; Status 426 |
| Ruinous Omen | Mauvais présage | Action 1893 |
| Ultimate Terror | Terreur ultime | Action 1894 |
| Night Terror | Terreur nocturne | Action 1895 |
| Prey | Marquage | Status 420 |
| Devoured | Dévorement | Status 421 |
| Voidbound | Transfert du néant | Status 468 |
| Pollen | Poison violent | Status 19 |
| Poison | Poison | Status 18 |
| Reduced Immunity | Immunité réduite | Status 323 |
| Heavy | Pesanteur | Status 14 |
| Sleep | Sommeil | Status 3 |
| Achamoth | Achamoth | BNpcName 4744 |
| winged lion | lion ailé | BNpcName 4745 |
| Kuribu | Kuribu | BNpcName 4747 |
| high putto | grand putto | BNpcName 4748 |
| low putto | petit putto | BNpcName 4749 |
| Ranting Ranks gremlin | gremlin chahuteur | BNpcName 4752 |
| void monk | moine du néant | BNpcName 4758 |
| mana pot | pot de mana | BNpcName 4761 |
| light sprite | élémentaire de lumière | BNpcName 4762 |
| unfortunate eggs | mur d'œufs lugubres | BNpcName 4791 |
| arcane sphere | sphère arcanique | BNpcName 4815 |
| Enthrallment | Fascination | Action 5571 |
| Neuro Squama | Photo-écailles | Action 5573 |
| Psycho Squama | Psycho-écailles | Action 5574 |
| Toxic Squama | Toxico-écailles | Action 5575 |
| Ancient Holy | Miracle ancien | Action 5577, 5578, 5581 |
| Ancient Aero | Vent ancien | Action 5582 à 5584 |
| Ancient Stone | Terre ancienne | Action 5586, 5587 |
| Ancient Libra | Acuité ancienne | Action 5590, 5591 |
| Reverse | Inversion | Action 5592 ; Status 1013 |
| Cure III | Méga Soin | Action 5593 à 5595 |
| Regen | Récup | Action 5596, 5597 |
| Cure IV | Giga Soin | Action 5599, 5600 |
| Decoy | Leurre | Action 5601, 5602 |
| Glory | Gloire | Action 5604 |
| Bad-mouth | Injure | Action 1909 (et d'autres lignes du même nom) |
| Mysterious Light | Éclat mystérieux | Action 5832 (et d'autres lignes du même nom) |
| Seed of Life | Vie | Status 1015 |
| Rehabilitation | Recouvrement | Status 1014 |
| Wind Resistance Down II | Résistance au vent réduite+ | Status 1052 |
| Earth Resistance Down II | Résistance à la terre réduite+ | Status 1053 |
| Healing Potency Down | Malus de magie curative | Status 1063 (et d'autres lignes du même nom) |
| Bleeding | Saignement | Status 273 (et d'autres lignes du même nom) |
| Confused | Confusion | Status 11 |
| Vulnerability Up | Vulnérabilité augmentée | Status 64 |
| Vulnerability Down | Vulnérabilité diminuée | Status 63 |
| Comfort ; Soothe (emotes) | Consoler ; Apaiser | Emote 9 ; 35 |
| Esuna (action de rôle des soigneurs) | Guérison | Action 7568 |
| Rampart (action de rôle des tanks) | Rempart | Action 7531 |

Remarques sur les noms :

- Le nom anglais des attaques d'Achamoth est *Squama* dans les données et chez Gamer Escape et TheGamer ; CGW écrit *Squamae* et *Neura*. Le français de *Neuro Squama* est bien « Photo-écailles » (Action 5573).
- Les portes de Diabolos s'appellent *diabolic gate* (BNpcName) ou *diabolical gate* (EObjName) : même nom français.
- La ligne BNpcName 4746, *Amdapori gargoyle*, a pour nom français « cadavre de mage blanc », qui ne lui ressemble pas : rattachement douteux `[?]`, la fiche ne nomme pas ces ennemis.
- Pour les noms portés par plusieurs lignes (Glaire moisie, Injure, Saignement…), le français est le même sur toutes les lignes lues.
- Les lignes Action 1846 à 1849 (glouton), 1880 à 1895 (Diabolos), 1896 à 1904 (Arioch et ses wamouras) et 5571 à 5604 (brutal) se suivent et portent les noms que les guides donnent aux attaques : c'est ce qui les rattache au donjon. Le rattachement d'une ligne à un boss reste une lecture.

Ce que les feuilles Action et Status disent `[O]` :

- Nuage de spores (1849) : cercle de rayon 40 autour du lanceur, sans incantation (toute la salle). Écrasement (1848) : ligne courte devant lui, incantation de 2 secondes. Glaire moisie : cercle de rayon 6 posé sur une cible, incantation de 2,5 à 3 secondes selon la ligne.
- Status 420 « Marquage » : « Fait l'objet du marquage d'un prédateur, qui sera transféré à un autre personnage s'il passe à proximité. » Status 421 « Dévorement » : « En train d'être dévoré par un monstre, toute action est impossible ».
- Status 429 « Poussière érosive » : « Une poussière recouvre le corps et émet une odeur aimée d'Arioch. Les dégâts subis sont augmentés. » Action Poussière érosive (1896) : cône de portée 10, sans incantation ni indicateur au sol. Poussière empoisonnée (1898) : cône de 120°, incantation de 2,5 secondes.
- Onde lugubre (1902) : cercle de rayon 50 autour du lanceur, incantation de 3,5 secondes. Volée pestilentielle (1903) : cône de 90°, portée 12, incantation de 3 secondes. Regard corrosif (1904) : ligne de 40 de long, incantation de 2,5 secondes. Vent orageux (1900) : cône de portée 12, sans incantation.
- Mauvais présage (1893) : rayon 50, incantation de 15 secondes. Terreur ultime (1894) : incantation de 4 secondes, portée 20. Terreur nocturne (1895) : cercle de rayon 8 posé au sol, incantation de 3 secondes. Graviballe (1890) : incantation de 2 secondes ; Gravitation critique (1891) : cercle de rayon 8. Cauchemar (1884) : rayon 50, incantation de 4 secondes. Une « Attaque » en cône de portée 9 (1882) est dans le bloc de Diabolos.
- Status 468 « Transfert du néant » : « Transposition temporaire dans le monde du néant. Les actions n'influencent pas la dimension humaine. » Status 424 « Maléfice du néant » : « Le maléfice du néant augmente les dégâts subis. » Status 426 « Nocto-bouclier » : « Une barrière magique protège de l'étourdissement. » Status 423 « Cauchemar » : « Un profond sommeil empêche toute action. » Status 323 « Immunité réduite » : « L'effet des sorts de restauration des PV est réduit. Peut être soigné avec Guérison. »
- Psycho-écailles (5574) : cône de 90°, portée 30, incantation de 4 secondes. Photo-écailles (5573) : incantation de 6 secondes. Fascination (5571) : cône de 90°, portée 30, incantation de 3 secondes.
- Vent ancien (5583) : cercle de rayon 10 posé au sol, incantation de 4 secondes. Terre ancienne (5587) : cercle de rayon 5, incantation de 3 secondes. Miracle ancien (5577) : incantation de 3 secondes, puis des lignes de rayon 40.
- Gloire (5604) : cône de 90°, portée 40, incantation de 3 secondes. Giga Soin : deux lignes, incantations de 8 et 6 secondes (5599, 5600). Récup : cercle de rayon 8, incantation de 3 secondes. Méga Soin : cercle de rayon 10, incantation de 4 secondes (5593). Leurre : incantation de 2 secondes.
- Status 1013 « Inversion » : « L'effet de la magie blanche est inversé, lui conférant un pouvoir destructeur. » Status 1015 « Vie » : « En état de survie temporaire. L'utilisation d'un degré permet d'annuler l'état inconscient une fois. » Status 1052 et 1053 : la résistance au vent, ou à la terre, « est considérablement réduite ».

Quêtes `[O]` (cache du jeu, XIVAPI Quest) :

- 66925 « La Cité des enfers perdus » (*One Night in Amdapor*), niveau 50, quête annexe de Gridania ; prérequis 70058 « L'ultime passe d'armes » (*The Ultimate Weapon*, épopée) ; ouvre la mission 22.
- 67818 « Les profondeurs d'Amdapor » (*One More Night in Amdapor*), niveau 60, quête annexe de Gridania (Heavensward) ; prérequis 66925 « La Cité des enfers perdus » et 67205 « Les yeux rivés au ciel » (*Heavensward*, épopée). Le champ `ouvre_mission` du cache est vide pour cette quête : c'est CGW, Gamer Escape, TheGamer et FFXIV Info qui la donnent comme la quête d'ouverture du brutal `[V]`.

Missions `[O]` (cache du jeu) : mission 22, niveau 50, IL 55, 4 joueurs, carte `f1d5/01` ; mission 140, niveau 60, IL 180, 4 joueurs, carte `f1d8/01`.

Cartes `[O]` (XIVAPI Map) :

- Normal : `f1d5/01` (Map 151, Centre-ville d'Amdapor) et `f1d5/02` (Map 152, Sanctuaire des Rêves), SizeFactor 200, sans décalage. Une coordonnée du jeu *c* tombe à (c − 1) × 200 / 100 / 41 × 100 % de l'image (4,88 % par unité), la formule de `tools/cartes.py`.
- Brutal : `f1d8/01` (Map 280, Centre-ville d'Amdapor), `f1d8/02` (Map 281, Sanctuaire des Rêves), `f1d8/03` (Map 282, Crystallum), SizeFactor 200, avec décalages (64, 315 ; 197, 325 ; −175, −297). L'image que rend XIVAPI pour ces trois cartes est le plan centré dans un cadre noir (le plan occupe de 25 à 75 % de l'image) ; les positions de la fiche sont des pourcentages de cette image entière.
- Les cartes portent des noms de salles en alphabet éorzéen. Sur `f1d5/01`, d'est en ouest : L'Agora (la longue salle), Square du Calme, Tour des Guérisseurs (la salle ronde du sud-ouest), Crypte des rêves (la petite salle de l'extrémité ouest). Sur `f1d5/02` : Le Cauchemar éveillé (la grande salle ronde). Sur `f1d8/01` : Tour des Guérisseurs (la salle ronde de l'ouest). La lecture de ces étiquettes est la mienne, appuyée sur les lignes voisines de PlaceName (1343 à 1348) `[?]`.

## vestiges-normal

Les Vestiges de la cité d'Amdapor (*The Lost City of Amdapor*), mission 22 : niveau 50, IL 55, synchronisé à l'IL 110, 4 joueurs (1 tank, 1 soigneur, 2 DPS) `[O]` (cache du jeu, Lodestone). Donjon sorti au patch 2.2 `[V]` (CGW, Gamer Escape, FFXIV Info).

- Entrée dans la Forêt du sud (*South Shroud*) `[V]` (CGW, FFXIV Info). La quête envoie parler à Raya-O-Senna au Camp des Sentes tranquilles, puis à Alphene devant le donjon `[R]` (CGW, page de la quête).
- Déblocage : quête annexe *One Night in Amdapor* (« La Cité des enfers perdus »), E-Sumi-Yan, Vieille Gridania (6.0, 10.7) `[V]` (CGW, Gamer Escape, TheGamer, FFXIV Info ; données du jeu). Elle n'apparaît qu'au niveau 50, après la quête d'épopée *The Ultimate Weapon* (« L'ultime passe d'armes ») `[V]` (CGW, TheGamer, FFXIV Info ; prérequis 70058 dans les données `[O]`). Donjon facultatif `[V]` (CGW : « optional level 50 dungeon » ; TheGamer).
- Pas de Renforts `[V]` (aucune ligne DawnContent pour la mission 22 `[O]` ; CGW : `modes = explorer`).
- Objectifs affichés par le jeu : *Clear the Halcyon Court*, *Clear the Tower of White*, *Defeat Diabolos* `[V]` (CGW, Gamer Escape).
- Trois boss, dans cet ordre : le glouton putride (*Decaying Gourmand*), Arioch, Diabolos `[V]` (CGW, Gamer Escape, TheGamer, FFXIV Guild, Lodestone).

Parcours :

- Aucune source lue ne décrit le chemin ni ne situe l'entrée ; aucune carte annotée trouvée. Le tracé de la fiche est déduit de la carte du jeu et des objectifs `[?]`. Les objectifs nomment les salles des deux premiers boss (Square du Calme, puis Tour des Guérisseurs) ; la carte `f1d5/01` les montre à l'est et au sud-ouest, et la Crypte des rêves, qui mène à la seconde carte, à l'extrémité ouest. L'entrée est donc supposée dans la salle sans autre issue de l'extrémité est (vers 76 %, 47.5 % de l'image) `[?]`.
- De cette salle au Square du Calme, la carte ne laisse qu'un chemin : la porte ouest, un couloir vers le nord, les salles du nord-est, un couloir qui redescend dans L'Agora, la longue salle ; au bout de L'Agora, un mur plein la sépare du Square du Calme, et le seul passage dessiné est un couloir qui part vers le sud, traverse les salles du sud-est et remonte dans le Square par le sud `[?]` (lecture de la carte).
- Du Square du Calme à la Tour des Guérisseurs : sortie par le nord, grande boucle par le nord-ouest, puis descente vers le sud-ouest ; plusieurs couloirs se rejoignent dans cette partie, le trait en suit un `[?]`.
- Après la Tour des Guérisseurs, un couloir part vers l'ouest jusqu'à la Crypte des rêves ; la suite est sur la seconde carte, le Sanctuaire des Rêves (`f1d5/02`) : une enfilade de trois salles rondes, puis la grande salle ronde de Diabolos `[?]` (lecture de la carte). CGW (page de Diabolos) le situe en « 11,11 », soit vers 48.8 %, 48.8 % de l'image : c'est la grande salle ronde de `f1d5/02`, centrée vers 48.5 %, 50 % `[R]`.
- Salles des boss dans la fiche : Square du Calme, centre vers 59.6 %, 47.4 % de `f1d5/01` ; Tour des Guérisseurs, salle ronde centrée vers 47.9 %, 56.8 % ; salle de Diabolos sur `f1d5/02`. Les deux premières viennent des objectifs du jeu et des étiquettes de la carte `[?]`, la troisième de la coordonnée de CGW `[R]`.
- Avant le premier boss : des boules de pollen (*Mold Colony*) font venir d'autres ennemis et des spores impures (*Tainted Mold*) ; une spore explose au contact d'un joueur et empoisonne ; on détruit les spores à distance et la boule de pollen en premier `[V]` (TheGamer ; FFXIV Guild : la boule de pollen d'abord pendant que le tank garde les hectoculus, les spores meurent d'un seul coup et empoisonnent en zone, à laisser aux joueurs à distance).
- Par endroits, deux coffres sont posés côte à côte : l'un est un mimic, qui attaque quand on l'ouvre `[V]` (TheGamer ; Gamer Escape liste *Mimic* parmi les ennemis ; BNpcName 2566 dans le bloc du donjon).
- Après le deuxième boss : des Baalzephon sont reliés à des tourelles de magie blanche (*White Magestone*) qui les soignent ; on détruit les tourelles avant le Baalzephon `[V]` (TheGamer ; FFXIV Guild : les œils souillés, *Dirty Eye*, d'abord, puis la tourelle, le Baalzephon en dernier ; FFXIV Guild situe ce groupe entre Arioch et le dernier boss).
- Coffres (CGW, Gamer Escape) : 15.3, 10.7 ; 13.7, 11.6 ; 10.5, 11.2 ; 12.6, 10.8 `[R]`. Le premier tombe dans L'Agora, le deuxième dans les salles du sud-est, le troisième à l'ouest : cohérent avec un parcours d'est en ouest.

Glouton putride (*Decaying Gourmand*) :

- Dévoration (*Devour*) : un joueur reçoit Marquage (*Prey*), un lien le relie au boss ; quelques secondes plus tard il est avalé et ne peut plus agir ; une gueule vorace (*Voracious Maw*) devient alors ciblable sur le boss et il faut la détruire vite pour le libérer, sinon il meurt `[V]` (CGW, Gamer Escape, TheGamer, FFXIV Guild, FFXIV Info ; Status 421). La cible n'est pas le tank d'après FFXIV Guild et FFXIV Info (2014) ; Gamer Escape dit « un joueur au hasard », et la marque se transmet au contact : « en principe pas le tank » dans la fiche `[R]`. Le joueur avalé subit des dégâts en continu `[V]` (TheGamer, FFXIV Guild). La marque passe à un autre joueur qui s'approche du joueur marqué `[V]` (Gamer Escape ; description du Status 420 `[O]`). Le jeu affiche « The decaying gourmand marks his prey! » `[R]` (Gamer Escape).
- Glaire moisie (*Moldy Phlegm*) : zone en cercle sur un joueur au hasard, qui laisse une flaque ; la flaque inflige Poison violent (*Pollen*), une perte de vie continue `[V]` (CGW, Gamer Escape, TheGamer, FFXIV Guild, FFXIV Info). Être touché par le premier impact inflige Immunité réduite `[R]` (CGW).
- Nuage de spores (*Spore Cloud*) : touche toute la salle sans incantation, dégâts légers et Poison qui se cumule et se retire `[V]` (CGW ; Action 1849 : rayon 40, sans incantation). Le soigneur retire le poison avec Guérison (*Esuna*) `[V]` (FFXIV Guild, FFXIV Info).
- Éternuement sale (*Dirty Sneeze*) : divergence. CGW : coup sans incantation sur la cible principale ; Gamer Escape : cône devant lui, ne pas le tourner vers le groupe `[?]`. Écrasement (*Beatdown*) : frappe devant lui et repousse `[R]` (TheGamer ; Action 1848 : ligne courte, incantation de 2 secondes). La fiche en tire une seule consigne prudente : le tank tient le boss dos au groupe.

Arioch :

- Au début, Arioch vole et ne peut pas être ciblé ; un wamoura de ranch (*Ranch Wamoura*) se promène dans l'arène, d'autres apparaissent pendant le combat `[V]` (CGW, Gamer Escape, TheGamer, FFXIV Guild, FFXIV Info).
- En mourant, le wamoura lâche devant lui Poussière érosive (*Scale Flakes*), un cône non dessiné au sol ; ceux qu'il touche reçoivent l'effet du même nom, qui se cumule, dure 45 secondes et augmente les dégâts subis `[V]` (CGW ; Gamer Escape : cône frontal non marqué, 45 secondes ; FFXIV Guild et FFXIV Info : 45 secondes ; description du Status 429 `[O]`).
- Arioch s'en prend au joueur qui a le plus de cumuls, et les provocations n'y changent rien ; sans aucun joueur marqué, il redevient impossible à cibler `[V]` (CGW, Gamer Escape, TheGamer, FFXIV Guild). Sans cible, il récupère vite sa vie `[V]` (FFXIV Guild, TheGamer).
- Le tank doit être le seul à porter l'effet : les autres s'écartent du wamoura avant qu'il meure `[V]` (FFXIV Guild, FFXIV Info, Gamer Escape, CGW). Faire venir un nouveau wamoura quand il reste 10 à 15 secondes à l'effet `[R]` (Gamer Escape). Ne pas en tuer trop d'un coup : chaque cumul fait subir plus de dégâts `[V]` (TheGamer, Gamer Escape).
- Si un autre joueur attire le boss, ce n'est pas grave : ses coups restent supportables, avec une action défensive `[R]` (FFXIV Guild, 2014).
- Wamoura de ranch, Poussière empoisonnée (*Poison Dust*) : cône devant lui, évitable, qui inflige un Poison cumulable qu'on peut retirer `[R]` (Gamer Escape ; Action 1898 : cône de 120°).
- Onde lugubre (*Eerie Soundwave*) : touche toute la salle `[V]` (CGW, Gamer Escape, TheGamer ; Action 1902).
- Une flaque verte qui grandit, et qui inflige Poison violent (*Pollen*) `[V]` (CGW, TheGamer, FFXIV Guild, FFXIV Info).
- Regard corrosif (*Corrosive Gale*) : longue ligne `[V]` ; sa cible diverge, la fiche ne la dit pas (Gamer Escape : sur un joueur au hasard ; TheGamer : devant lui, inflige Immunité réduite ; Action 1904 : ligne de 40).
- Volée pestilentielle (*Plague Swipe*) : grand cône `[V]` (CGW ; TheGamer ; Action 1903 : cône de 90°). TheGamer le dit lancé vers l'arrière quand des joueurs sont derrière lui, avec Poison : direction d'un seul guide `[R]`.
- Vent orageux (*Stormwind*) : cône devant lui, le tank le tourne dos au groupe `[R]` (TheGamer ; Action 1900 : cône, sans incantation).

Diabolos :

- Huit portes d'outre-monde (*Diabolic Gate*) autour de l'arène, qui vont par paires : chaque paire porte le même symbole, quatre symboles de couleurs différentes `[V]` (CGW, Gamer Escape, TheGamer, FFXIV Guild, FFXIV Info). Le détail des symboles diverge (CGW : goobbue bleu, démon rouge, dragon vert clair, papillon vert foncé ; FFXIV Guild : papillon vert, ahriman rouge, lion jaune, goobbue bleu) : non repris.
- Les symboles ne sont visibles que quelques secondes au début du combat, puis les portes se ferment `[V]` (CGW, Gamer Escape, TheGamer, FFXIV Info, GameSkinny). Ils reparaissent quand une paire est ouverte `[V]` (CGW : pendant le transport ; Gamer Escape : chaque fois qu'une paire assortie est ouverte ; FFXIV Info : à chaque Mauvais présage).
- On retient au moins une paire dès le début, en posant des marques de ciblage sur les portes `[V]` (CGW, Gamer Escape, FFXIV Info, GameSkinny ; TheGamer : retenir deux portes assorties).
- Mauvais présage (*Ruinous Omen*) : très longue incantation, 15 secondes d'après la feuille Action `[O]` ; frappe toute la salle très fort et inflige trois cumuls de Maléfice du néant (*Diabolic Curse*), qui augmente les dégâts subis `[V]` (CGW, GameSkinny, TheGamer, Gamer Escape : environ 80 % de la vie). Avec trois cumuls, le suivant tue `[R]` (GameSkinny).
- Parade : pendant l'incantation, ouvrir les deux portes d'une même paire ; le groupe est aspiré dans l'une et ressort par l'autre ; pendant le transport, Transfert du néant (*Voidbound*) rend invulnérable et empêche d'agir `[V]` (CGW, TheGamer, GameSkinny, Gamer Escape, FFXIV Guild, FFXIV Info ; description du Status 468 `[O]`). Il ne faut pas ouvrir la seconde porte trop tôt : attendre la moitié de la barre d'incantation, voire les trois quarts si les deux portes sont proches `[V]` (Gamer Escape : entre la moitié et les trois quarts ; GameSkinny : 50 %, 75 % si les portes sont voisines). Les deux guides diffèrent sur la première porte : GameSkinny la fait ouvrir dès le début de l'incantation, Gamer Escape fait attendre pour ouvrir les portes en général `[?]`. Comment on passe : CGW dit le groupe aspiré dans une porte (« pulled into one of the doors »), TheGamer dit d'ouvrir et d'entrer (« step inside »), FFXIV Info parle d'un portail qui met le groupe « hors » de l'arène : divergence `[?]`, la fiche demande de rejoindre une porte dès qu'elles s'ouvrent.
- Après le transport, chacun reçoit un cumul de Maléfice du néant ; la paire utilisée disparaît `[V]` (CGW ; TheGamer pour la disparition). Ouvrir deux portes de symboles différents inflige un cumul de Maléfice du néant `[R]` (TheGamer). Ne pas toucher aux portes avant Mauvais présage `[R]` (TheGamer) ; Gamer Escape dit au contraire d'ouvrir une porte d'abord et de marquer l'autre pour savoir laquelle ouvrir pendant Mauvais présage : divergence `[?]`, la fiche rapporte le conseil de TheGamer comme celui d'un seul guide.
- Pendant Mauvais présage, Diabolos a Nocto-bouclier (*Noctoshield*), qui le protège de l'étourdissement `[V]` (CGW ; description du Status 426 `[O]`).
- GameSkinny fait ouvrir les portes par le soigneur ; FFXIV Info fait poser les marques par les DPS : pas de consensus, la fiche ne désigne personne.
- Graviballe (*Graviball*) : un joueur est visé, un orbe lui est lancé ; l'orbe de gravité (*Gravity Orb*) reste au sol et frappe autour de lui par à-coups (Gravitation critique, *Critical Gravity*), en infligeant Pesanteur (*Heavy*) ; le joueur visé va le déposer loin du groupe et loin des portes `[V]` (CGW, TheGamer, Gamer Escape, GameSkinny, FFXIV Guild, FFXIV Info ; Action 1891 : rayon 8).
- Terreur ultime (*Ultimate Terror*) : anneau autour de Diabolos ; on est à l'abri contre lui ou très loin `[V]` (CGW, Gamer Escape, TheGamer, GameSkinny).
- Terreur nocturne (*Night Terror*) : cercle sous un joueur, dont on sort `[V]` (CGW, TheGamer, GameSkinny ; Action 1895 : rayon 8, 3 secondes).
- Cauchemar (*Nightmare*) : touche toute la salle et endort `[V]` (CGW, TheGamer, FFXIV Guild, GameSkinny ; Status 423). Divergence sur le réveil : CGW dit l'effet court, retirable, et levé par tout dégât ; GameSkinny dit que les dégâts ne réveillent pas `[?]`. Les guides de 2014 conseillent de l'interrompre par un étourdissement (FFXIV Guild, FFXIV Info, GameSkinny) : non repris, non revérifié pour le jeu actuel `[?]`.
- Camisado : gros coup magique sur le tank `[R]` (CGW) ; sans incantation d'après la feuille Action (1883) `[O]`. Diabolos frappe régulièrement en petit cône vers sa cible : le tank le tourne dos au groupe `[R]` (CGW ; une « Attaque » en cône de portée 9 est dans son bloc d'actions `[O]`).
- Combat exigeant pour le soigneur `[R]` (TheGamer). Il est possible de survivre au premier Mauvais présage sans les portes, ce qui raccourcit le combat `[R]` (Gamer Escape, GameSkinny) : non repris, peu prudent pour le public visé.
- Position des portes : « autour du bord de l'arène » `[R]` (FFXIV Info) ; le schéma de la fiche les répartit régulièrement, sans source pour leur place exacte `[?]`.

## vestiges-brutal

Les Vestiges de la cité d'Amdapor (brutal) (*The Lost City of Amdapor (Hard)*), mission 140 : niveau 60, IL 180, 4 joueurs (1 tank, 1 soigneur, 2 DPS) `[O]` (cache du jeu, Lodestone). Donjon de Heavensward, sorti au patch 3.2 `[V]` (CGW, Gamer Escape, TheGamer, FFXIV Info). Donjon différent du normal : autres boss, autres cartes (`f1d8/01` à `/03`) `[O]`. Même région d'entrée, Forêt du sud, 14.2, 30.6 `[R]` (CGW, infobox). Pas de Renforts `[V]` (aucune ligne DawnContent pour la mission 140 `[O]` ; CGW : `modes = explorer`).

- Déblocage : quête *One More Night in Amdapor* (« Les profondeurs d'Amdapor »), E-Sumi-Yan, Vieille Gridania (6.0, 10.6) `[V]` (CGW, Gamer Escape, TheGamer, FFXIV Info ; données du jeu). Elle demande la quête d'épopée *Heavensward* (« Les yeux rivés au ciel ») et la quête *One Night in Amdapor* (« La Cité des enfers perdus »), celle du donjon normal `[V]` (CGW : `req-quest = Heavensward`, `prev-quest = One Night in Amdapor` ; TheGamer ; prérequis 67205 et 66925 dans les données `[O]`).
- CGW (page de la quête) : malgré son nom, le donjon n'est pas plus difficile qu'un donjon d'épopée `[R]`.
- Objectifs affichés par le jeu, dans l'ordre : *Unfortunate eggs destroyed* (0/3), *Defeat Achamoth*, *Eliminate the threat in the Sanctum of Dreams*, *Defeat the winged lion*, *Eliminate the threat in the Crystallum*, *Defeat Kuribu* `[V]` (CGW, Gamer Escape).
- Trois boss, dans cet ordre : Achamoth, le lion ailé (*Winged Lion*), Kuribu `[V]` (CGW, Gamer Escape, TheGamer, Lodestone).

Parcours :

- Le chemin est barré par des murs destructibles ; on regroupe les ennemis voisins et on détruit le tout `[V]` (TheGamer ; premier objectif : trois murs d'œufs lugubres, *Unfortunate Eggs*, CGW et Gamer Escape).
- Avant le premier boss, les gremlins lancent Injure (*Bad-mouth*) sur un joueur au hasard, qui subit alors plus de dégâts ; un autre joueur l'en débarrasse en lui adressant une emote de réconfort, Consoler (*Comfort*) ou Apaiser (*Soothe*) `[R]` (Gamer Escape).
- Après le premier boss, des cercles de lumière sont dessinés au sol : les ennemis qu'on y amène sont affaiblis `[V]` (TheGamer ; Gamer Escape ; Raven's Reminders).
- Moine du néant (*Void Monk*) : sa succion attire le groupe, un étourdissement l'en empêche `[R]` (Gamer Escape). Avant le dernier boss : pot de mana (*Mana Pot* dans la liste d'ennemis de CGW ; Gamer Escape écrit *Magic Pot*), se détourner d'Éclat mystérieux (*Mysterious Light*) ; élémentaire de lumière (*Light Sprite*), étourdir son sort `[R]` (Gamer Escape). Non repris dans la fiche.
- Trois cartes : Centre-ville d'Amdapor, Sanctuaire des Rêves, Crystallum `[O]` ; les objectifs placent le lion ailé après « la menace du Sanctuaire des Rêves » et Kuribu après « la menace du Crystallum » `[V]` ; Gamer Escape (page Achamoth) situe Achamoth dans « Tower of White (Hard) » `[R]`.
- Aucune source lue ne décrit le chemin, ne situe l'entrée ni ne donne la coordonnée d'un boss. Tracé et salles de la fiche, déduits des cartes `[?]` : sur `f1d8/01`, un seul chemin relie la salle sans autre issue du nord-est (entrée supposée, vers 63 %, 44 % de l'image) à la salle ronde de l'ouest, la Tour des Guérisseurs (centre vers 35.2 %, 53.4 %), où Gamer Escape place Achamoth. Sur `f1d8/02` et `f1d8/03`, le boss est supposé dans la plus grande salle ronde, au bout de l'enfilade (centres vers 42.6 %, 59.8 % et 55.6 %, 61 %) : aucune source ne le dit `[?]`.
- Coffres (CGW) : 12.6, 10.3 ; 11.1, 11.8 ; 10.5, 11.6 ; 12.2, 9.4 `[R]`.

Achamoth :

- Psycho-écailles (*Psycho Squama*) : il vise un joueur au hasard, se tourne vers lui et frappe en grand cône `[V]` (CGW, TheGamer ; Gamer Escape : grand cône ; Action 5574 : cône de 90°, 4 secondes). Inflige Confusion, qui se retire `[R]` (Gamer Escape).
- Photo-écailles (*Neuro Squama*) : fait apparaître un double de chaque joueur, là où il se tient ; chaque double lance ensuite Fascination (*Enthrallment*), un grand cône dans la direction où le joueur regardait `[V]` (CGW, Gamer Escape, TheGamer ; Raven's Reminders ; Action 5571 : cône de 90°). Il faut se tourner vers le mur, dos au boss et aux autres, avant la fin de l'incantation `[V]` (CGW, Gamer Escape, TheGamer). Le double n'apparaît qu'un court instant après la fin de l'incantation : rester tourné jusqu'à le voir `[R]` (Gamer Escape). Le cône inflige Vulnérabilité augmentée `[R]` (Gamer Escape). L'incantation dure 6 secondes `[O]`.
- Toxico-écailles (*Toxic Squama*) : un nuage toxique est relié à un joueur au hasard et le suit ; s'il le rejoint, il explose, blesse, inflige Vulnérabilité augmentée et laisse une flaque de Poison violent (*Pollen*) ; le joueur visé court autour de l'arène jusqu'à ce que le nuage se dissipe `[V]` (CGW, Gamer Escape, TheGamer ; Raven's Reminders).

Lion ailé (*Winged Lion*) :

- Vent ancien (*Ancient Aero*) : grand cercle sur une zone au hasard, qui laisse un orbe de vent ; l'orbe grossit puis explose en blessant lourdement tout le groupe ; un joueur doit entrer dedans pour le faire éclater tôt, pour des dégâts modérés `[V]` (CGW, TheGamer, Gamer Escape ; Action 5583 : cercle de rayon 10).
- Terre ancienne (*Ancient Stone*) : cercles sous deux joueurs ; laisse un orbe de terre, à traiter de la même façon `[V]` (CGW, TheGamer, Gamer Escape).
- Acuité ancienne (*Ancient Libra*) : dégâts légers à tous, et chaque joueur reçoit soit Résistance au vent réduite+, soit Résistance à la terre réduite+ `[V]` (CGW : au hasard ; Gamer Escape : moitié-moitié ; TheGamer). Ensuite, l'orbe de vent revient à un joueur qui n'a pas la faiblesse au vent, l'orbe de terre à un joueur qui n'a pas la faiblesse à la terre `[V]` (CGW, Gamer Escape, TheGamer, Raven's Reminders). Avec la mauvaise faiblesse, les dégâts peuvent tuer `[R]` (Gamer Escape).
- L'orbe de vent est verdâtre, avec des tourbillons ; l'orbe de terre brunâtre, avec de la poussière `[R]` (Gamer Escape). C'est d'ordinaire le tank qui fait éclater les orbes `[R]` (TheGamer).
- Miracle ancien (*Ancient Holy*) : le lion s'envole et ne peut plus être ciblé ; une sphère arcanique (*Arcane Sphere*) apparaît au sol et grossit ; il faut la détruire avant la fin, sinon elle explose et blesse lourdement tout le groupe `[V]` (CGW, Gamer Escape, TheGamer, Raven's Reminders). À partir de la deuxième fois, des ennemis apparaissent en même temps : la sphère d'abord, eux ensuite `[V]` (CGW, Gamer Escape, TheGamer).
- Miracle ancien laisse lui aussi un orbe à faire éclater d'après TheGamer et Raven's Reminders (« Stone, Wind and Holy Bubbles must be destroyed ») ; CGW et Gamer Escape n'en parlent pas : divergence par omission, la fiche le dit « d'après deux guides » `[?]` ; plus tard dans le combat, plusieurs orbes à la fois `[R]` (TheGamer).

Kuribu :

- Kuribu commence avec deux degrés de Vie (*Seed of Life*) : vaincue, elle se relève, deux fois ; il faut donc la vaincre trois fois `[V]` (CGW, Gamer Escape, TheGamer, Raven's Reminders ; description du Status 1015 `[O]`). À chaque retour, elle subit moins de dégâts `[V]` (CGW : Vulnérabilité diminuée ; TheGamer).
- Inversion (*Reverse*) change l'effet de ses sorts de soin, qui blessent le groupe au lieu de la soigner `[V]` (CGW, Gamer Escape, TheGamer, Raven's Reminders ; description du Status 1013 `[O]`). Première vie : sorts normaux. Deuxième vie : Inversion tout le temps. Troisième vie : elle alterne, il faut regarder si elle porte l'effet Inversion `[V]` (CGW, Gamer Escape, TheGamer).
- Gloire (*Glory*), à toutes les phases : cône devant elle, vers le tank `[V]` (CGW, Gamer Escape, TheGamer ; Action 5604 : cône de 90°).
- Giga Soin (*Cure IV*), sans Inversion : Kuribu se déplace et incante un grand soin dans un cercle clair autour d'elle ; chaque joueur qui entre dans le cercle réduit le soin, et quatre joueurs l'annulent `[V]` (CGW, Gamer Escape, Raven's Reminders). TheGamer dit au contraire qu'on ne peut rien y faire : non repris. Avec Inversion : cercle sombre, des dégâts d'autant plus forts qu'on est près d'elle ; on s'éloigne, le bord de l'arène est le plus sûr `[V]` (CGW, Gamer Escape, TheGamer). Les dégâts baissent vite dès qu'on s'écarte un peu `[R]` (Gamer Escape). Incantations de 8 et 6 secondes `[O]`.
- Récup (*Regen*), sans Inversion : une zone au sol qui la soigne tant qu'elle s'y tient (effet Recouvrement) ; le tank la sort de la zone `[V]` (CGW, Gamer Escape ; TheGamer : une flaque qui lui rend de la vie). Elle soigne aussi les joueurs qui s'y tiennent `[R]` (Gamer Escape). Avec Inversion : une flaque qui dure et inflige Saignement ; on n'y entre pas, et le tank en sort le boss `[V]` (CGW, Gamer Escape, TheGamer). Guérison ne retire pas ce Saignement `[R]` (TheGamer).
- Méga Soin (*Cure III*), sans Inversion : elle se soigne `[V]` (Gamer Escape, TheGamer) ; Gamer Escape dit le sort interruptible par un étourdissement, non repris. Avec Inversion : deux joueurs sont marqués d'un grand cercle rouge qui les suit ; ils s'écartent des autres `[V]` (CGW, Gamer Escape, TheGamer).
- Leurre (*Decoy*), troisième vie : sans Inversion, un grand putto (*High Putto*) se relie à Kuribu et la soigne ; avec Inversion, un petit putto (*Low Putto*) se relie à un joueur (le soigneur d'après Gamer Escape, au hasard d'après TheGamer) et lui inflige Saignement et Malus de magie curative ; dans les deux cas, le putto passe avant Kuribu `[V]` (CGW, Gamer Escape, TheGamer ; Raven's Reminders). Le lien du petit putto peut être passé à un autre joueur `[R]` (Gamer Escape).
- Elle résiste à l'étourdissement pendant tout le combat `[R]` (CGW).
