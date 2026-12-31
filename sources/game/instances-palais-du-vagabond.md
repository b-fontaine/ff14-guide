# Sources — fiche d'instance : Le Palais du Vagabond (normal et brutal)

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Aucune des deux versions n'a de Renforts : la feuille DawnContent de XIVAPI n'a de ligne ni pour la mission 10 ni pour la mission 30 `[O]` (elle en a une pour Halatali, mission 7, et pour La Forteresse de Dzemael, mission 13). Les résumés de patch du Console Games Wiki (6.2 à 7.5) ne citent Le Palais du Vagabond ni parmi les donjons ajoutés aux Renforts ni parmi les boss retouchés, et sa page « Duty Support » dit que la plupart des donjons facultatifs n'en ont pas `[R]`. Les notes de patch officielles du Lodestone n'ont pas été relues une à une : l'absence de refonte repose sur ces résumés et sur les données du jeu (les attaques des boss sont toujours les lignes d'origine de la feuille Action, 941 à 950 et 3211 à 3233) `[R]`. Les guides anciens (2013 à 2021) sont donc retenus, recoupés entre eux.

## sources-lues

Sources lues pour le normal (le 2026-12-31) :

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — The Wanderer's Palace | https://ffxiv.consolegameswiki.com/wiki/The_Wanderer's_Palace (lu en texte brut, `action=raw`) | 2026-12-31 | 2.0 (infobox), stratégie non datée | Objectifs, tomberry traqueur, chasseurs de trésors, trois boss, coordonnées des coffres, entrée |
| CGW — pages des ennemis, de la quête, des patchs et des Renforts | `…/Keeper_of_Halidom`, `…/Giant_Bavarois`, `…/Tonberry_King`, `…/Tonberry_Stalker`, `…/Tonberry_Slasher`, `…/Treasure_Hunter`, `…/Trauma_Queen`, `…/Patch_6.2` à `…/Patch_7.5`, `…/Duty_Support` (`action=raw`) | 2026-12-31 | 2.0 ; 6.2 à 7.5 | Fiches sans stratégie ; quête de déblocage ; liste des donjons ajoutés aux Renforts à chaque patch |
| Gamer Escape — The Wanderer's Palace et pages des ennemis et des lieux | https://ffxiv.gamerescape.com/wiki/The_Wanderer's_Palace , `…/Tonberry_Stalker`, `…/Keeper_of_Halidom`, `…/Giant_Bavarois`, `…/Tonberry_King`, `…/Still_Waters_(Landmark)`, `…/The_Final_Ease`, `…/The_Chantry` (`action=raw`) | 2026-12-31 | 2.0 (infobox) | Objectifs, tableaux des attaques des trois boss, salle de chaque boss, coordonnées des coffres, note sur le tomberry traqueur |
| TheGamer — The Wanderer's Palace Dungeon Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-wanderers-palace-dungeon-guide-walkthrough/ | 2026-12-31 | publié le 2021-11-25 (6.0) | Déblocage, tomberry traqueur, pots d'huile, Corridor sans fin, trois boss. Son image des quatre mécanismes n'a pas été ouverte |
| Just Push Start — Final Fantasy XIV Guide: The Wanderer's Palace | https://www.justpushstart.com/?p=119893 (deux pages) | 2026-12-31 | publié le 2013-09-13 (2.0) | Tomberry traqueur, mécanismes, trois boss |
| FFXIV Info — The Wanderer's Palace | https://www.ffxivinfo.com/dungeons/the-wanderers-palace | 2026-12-31 | non daté | Déblocage, résumé des trois boss |
| Stoneage XIV — Roulette Tanking Cheat Sheet | https://stoneagexiv.blogspot.com/2019/09/final-fantasy-xiv-roulette-tanking.html | 2026-12-31 | 5.0.5 (2019) | Une ligne par boss, pour les deux versions ; quatre pots d'huile pour la porte du deuxième boss |
| Eorzean Tavern — The Wanderer's Palace | https://eorzeantavern.com/the-wanderers-palace/ | 2026-12-31 | « Updated 23 October 2026 · Current for Patch 7.58 » | Réécriture de CGW (mêmes faits) : pas comptée comme source indépendante |
| Forum officiel — Wanderers Palace Lantern Oil | https://forum.square-enix.com/ffxiv/threads/123531-Wanderers-Palace-Lantern-Oil | 2026-12-31 | 2013 | Rapport de bogue d'un joueur : les tomberrys laissent tomber l'huile là où ils meurent |
| Lodestone FR — Base de données d'Éorzéa, Le Palais du Vagabond | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/3fd66be47b2/ | 2026-12-31 | « Version : mise à jour 7.58 » | Niveau 50, IL 45, synchronisé à l'IL 110 ; noms français des trois boss |
| XIVAPI v2, feuilles ContentFinderCondition, DawnContent, Quest, BNpcName, ENpcResident, EObjName, PlaceName, Action, Status, InstanceContentTextData, Map, MapMarker (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… , https://v2.xivapi.com/api/asset/map/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français ; forme, portée et durée d'incantation des attaques ; objectifs ; cartes et position des noms de salle |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Missions 10 et 30 ; quêtes 66406 et 65967 |

Sources lues pour le brutal (le 2026-12-31) :

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — The Wanderer's Palace (Hard) | https://ffxiv.consolegameswiki.com/wiki/The_Wanderer's_Palace_(Hard) (`action=raw`) | 2026-12-31 | 2.5 (infobox), stratégie non datée | Objectifs, ennemis, trois boss |
| CGW — pages des boss et de la quête | `…/Frumious_Koheel_Ja`, `…/Slithy_Zolool_Ja`, `…/Manxome_Molaa_Ja_Ja`, `…/Not_Easy_Being_Green` (`action=raw`) | 2026-12-31 | 2.5 | Coordonnée du dernier boss ; quête de déblocage et ses étapes |
| Gamer Escape — The Wanderer's Palace (Hard) et pages des trois boss | https://ffxiv.gamerescape.com/wiki/The_Wanderer's_Palace_(Hard) , `…/Frumious_Koheel_Ja`, `…/Slithy_Zolool_Ja`, `…/Manxome_Molaa_Ja_Ja` (`action=raw`) | 2026-12-31 | 2.5 (infobox) | Parcours salle par salle, tableaux des attaques, coordonnées des trois boss et des coffres |
| Millenium — Donjon : Palais du Vagabond (brutal) | https://www.millenium.org/guide/182675.html (quatre pages) | 2026-12-31 | publié le 2015-02-04 (2.5) | Guide en français : portes, étendards des couloirs, trois boss |
| GameSkinny — The Wanderer's Palace (Hard) Dungeon Guide | https://www.gameskinny.com/tips/ffxiv-the-wanderers-palace-hard-dungeon-guide/ | 2026-12-31 | publié le 2015-01-22 (2.5) | Attaques nommées des trois boss |
| FFXIV Info — The Wanderer's Palace (Hard) | https://www.ffxivinfo.com/dungeons/the-wanderers-palace-hard | 2026-12-31 | non daté (texte écrit pour 2.5) | Déblocage, trois boss, étendards des couloirs |
| FandomSpot — How To Unlock Wanderer's Palace (Hard) | https://www.fandomspot.com/ffxiv-unlock-wanderers-palace-hard/ | 2026-12-31 | non daté | Déblocage, étapes de la quête |
| Stoneage XIV — Roulette Tanking Cheat Sheet | (voir plus haut) | 2026-12-31 | 5.0.5 (2019) | Une ligne par boss |
| Eorzean Tavern — The Wanderer's Palace (Hard) | https://eorzeantavern.com/the-wanderers-palace-hard/ | 2026-12-31 | « Current for Patch 7.58 » | Réécriture de CGW : pas comptée comme source indépendante |
| Lodestone FR — Le Palais du Vagabond (brutal) | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/7c11b0ba080/ | 2026-12-31 | « Version : mise à jour 7.58 » | Niveau 50, IL 90 ; noms français des trois boss |

Illisibles ou sans page : Icy Veins, Fawnleaper, FFXIV Guild (404 pour les adresses essayées), GuideStrats (404 à la lecture automatique), Gamers Wiki (403), Guildwork (page vide sans JavaScript), Final Fantasy Wiki sur Fandom (non essayé : 403 lors des paquets précédents). Les vidéos liées par CGW n'ont pas été regardées.

## palais-du-vagabond-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Wanderer's Palace | le Palais du Vagabond | ContentFinderCondition 10 |
| the Wanderer's Palace (Hard) | le Palais du Vagabond (brutal) | ContentFinderCondition 30 |
| Upper La Noscea | Haute-Noscea | PlaceName 34 |
| Camp Bronze Lake | Camp du lac d'Airain | PlaceName 239 |
| Western Thanalan | Thanalan occidental | PlaceName 42 |
| Point of Peregrination | Point du pèlerinage | PlaceName 791 |
| The Silent Garden | Le Jardin silencieux | PlaceName 789 |
| Still Waters | Les Eaux dormantes | PlaceName 792 |
| The Endless Rise | Le Corridor sans fin | PlaceName 793 |
| The Final Ease | Le Dernier repos | PlaceName 794 |
| The Long Hall | Le Long hall | PlaceName 790 |
| The Chantry | L'Église | PlaceName 795 |
| Asylum | Havre du Vagabond | PlaceName lu par MapMarker 129:6 |
| The Bellows | Station d'épuration | PlaceName 1401 |
| Allene, Bloezoeng, Abazi Charazi | (mêmes noms) | ENpcResident 1006340, 1006975, 1006356 |
| blundering treasure hunter | chasseur de trésors | ENpcResident 1011262 |
| tonberry | tomberry | BNpcName 35 |
| tonberry stalker | tomberry traqueur | BNpcName 1556 |
| treasure hunter | chasseur de trésors | BNpcName 1566 |
| Keeper of Halidom | gardien du sanctuaire | BNpcName 1548 |
| giant bavarois | bavarois géant | BNpcName 1549 |
| white, green, yellow, purple, blue bavarois | bavarois blanc, vert, jaune, violet, bleu | BNpcName 1551 à 1555 |
| tonberry king | tomberry roi | BNpcName 1547 |
| tonberry slasher | tomberry poignardeur | BNpcName 2180 |
| tonberry (autre ligne) | tomberry trancheur | BNpcName 1550 |
| pug pugil | pugil pugnace | BNpcName 1562 |
| rusted Nymian device | mécanisme infini rouillé de Nym | EObjName 2001124 à 2001126, 2001128 à 2001131 |
| Nymian device | mécanisme infini de Nym | EObjName 2001123, 2001127 |
| lantern oil | pot d'huile d'éclairage | EObjName 2002789 |
| Beatdown | Écrasement | Action 575 (et d'autres lignes du même nom) |
| Moldy Sneeze | Éternuement moisi | Action 579 (et d'autres lignes du même nom) |
| Inhale | Inhalation | Action 950 (et d'autres lignes du même nom) |
| Moldy Phlegm | Glaire moisie | Action 941 |
| Goobbue's Grief | Chagrin de goobbue | Action 942 |
| Amorphic Flail | Agitation amorphe | Action 943 |
| Lateral Slash | Entaille latérale | Action 419 |
| Whetstone | Pierre à aiguiser | Action 420 |
| Sharpened Knife | Couteau aiguisé | Action 945 ; Status 211 (« L'attaque d'Entaille latérale est augmentée. ») |
| the Scourge of Nym | Fléau de Nym | Action 946 |
| Everyone's Grudge | Rancune collective | Action 947 |
| Throat Stab | Égorgement | Action 948 |
| Rancor Release | Rancœur relâchée | Action 949 |
| Rancor | Rancune | Status 351 (« La rancœur engendrée par la perte de ses semblables augmente la puissance de certaines attaques. ») |
| Reduced Immunity | Immunité réduite | Status 323 (« L'effet des sorts de restauration des PV est réduit. Peut être soigné avec Guérison. ») |
| Heavy | Pesanteur | Status 14 (« La vitesse de déplacement est réduite. ») |
| Paralysis | Paralysie | Status 17 (« Une paralysie empêche parfois d'effectuer des actions. ») |
| Windburn | Brûlure du vent | Status 269 (« Des dégâts périodiques de vent sont subis. ») |
| Poison | Poison | Status 18 (« Des dégâts périodiques de poison sont subis. ») |
| Esuna (action de rôle des soigneurs) | Guérison | Action 7568 |
| Frumious Koheel Ja | Koheel Ja | BNpcName 3091 |
| Slithy Zolool Ja | Zolool Ja | BNpcName 3093 |
| Manxome Molaa Ja Ja | Molaa Ja Ja | BNpcName 3095 |
| sacred spear | sagaie des Squames d'argent | BNpcName 3092 |
| sacred standard | étendard des Squames d'argent | BNpcName 3086, 3096 |
| sacred idol | totem des Squames d'argent | BNpcName 3097 |
| Silverscales warder, lurker, stabler, sophist, zenist | sentinelle, rôdeur, bourreau, sophiste, moine des Squames d'argent | BNpcName 3078, 3077, 3083, 3085, 3098 |
| purulent abscess | abcès purulent | BNpcName 3088 |
| purulent pustule | pustule purulente | BNpcName 3089 |
| Batterhorn | Corne taraudeuse | Action 3211 |
| Fire Angon | Angon enflammé | Action 3212 |
| Blazing Angon | Angon flamboyant | Action 3213, 3216 |
| Burning Memories | Souvenirs brûlants | Action 3214 |
| Clobber | Tabassage | Action 3215 |
| Firespit | Crachat embrasé | Action 3217 |
| Groundburst | Explosion du sol | Action 3218, 3233 |
| Toad | Crapaud | Action 3219 ; Status 439 (« La transformation en crapaud empêche toute action. ») |
| Sacred Standard | Étendard sacré | Action 3220 |
| Standard Retrieval | Retrait de l'étendard | Action 3221 |
| Rushing Slash | Lacération brusque | Action 3226 |
| Vorpal Wheel | Roue vorpale | Action 3227 |
| Rot Gas | Gaz putride | Action 3228, 3440 |
| Tyrannic Blare | Beuglement tyrannique | Action 3229 |
| Soul Douse | Immersion de l'âme | Action 3230 |
| Sacred Idol | Idole sacrée | Action 3231 |
| Fluid Spread | Dispersion de liquide | Action 3501 (et d'autres lignes du même nom) |
| Rotting Lungs | Gaz putride | Status 622 (« Un gaz toxique pénètre dans les poumons. Il se répand dans l'air s'il est exposé à davantage de Gaz putride. ») |
| Burns | Brûlure | Status 250 (« Des dégâts périodiques de feu sont subis. ») |
| Fire Resistance Down | Résistance au feu réduite | Status 621 (« La résistance à l'élément feu est réduite. ») |
| Damage Up | Bonus de dégâts | Status 61 (« Les dégâts infligés sont augmentés. ») |
| Vulnerability Down | Vulnérabilité diminuée | Status 63 (« Les dégâts reçus sont réduits. ») |
| Magic Vulnerability Up | Vulnérabilité magique augmentée | Status 60 (« Les dégâts magiques reçus sont augmentés. ») |
| Stun | Étourdissement | Status 2 (« Toute action est impossible. ») |
| Doom | Glas | Status 1769 (« Mort certaine lorsque le compteur atteint zéro. Cet effet disparaît si les PV sont entièrement récupérés. ») ; d'autres lignes du même nom n'ont que la première phrase |

Réserves sur ces noms :

- Les guides appellent *Everybody's Grudge* l'attaque que le jeu nomme *Everyone's Grudge* (Rancune collective) : même attaque, d'après sa place dans la feuille (947, entre Fléau de Nym et Égorgement).
- *Tonberry Slasher* : la ligne de ce nom exact est BNpcName 2180, « tomberry poignardeur ». Une autre ligne, 1550, voisine de celles du donjon, s'appelle *tonberry* en anglais et « tomberry trancheur » en français. Laquelle le donjon emploie pour les grands tomberrys de la fin du dernier combat n'a pas pu être tranché `[?]` : la fiche écrit « grands tomberrys (*Tonberry Slasher*) », sans nom français.
- Quand plusieurs lignes portent le même nom (Pesanteur, Paralysie, Poison, Brûlure, Bonus de dégâts, Glas, Inhalation, Écrasement…), la ligne que le donjon emploie n'est pas connue : seul le nom français est repris, et la description n'est citée que là où toutes les lignes lues s'accordent. Pour Glas, la ligne 1769 est la seule dont la description correspond à ce que disent les guides (soigné à fond, l'effet disparaît) : rattachement vraisemblable, non prouvé `[?]`.
- Le sort *Fire* du bavarois géant et de Zolool Ja n'a pas été rattaché à une ligne : la fiche ne le nomme pas en français. Les clés et les cellules du brutal n'ont pas été trouvées dans EObjName sous les noms essayés : la fiche dit « la clé » et « les cellules ».
- Le nom français de la salle *Asylum* du brutal (« Havre du Vagabond ») vient de la position 129:6 de MapMarker.

Ce que la feuille Action dit des attaques `[O]` (type de zone, portée, durée d'incantation, indicateur au sol) :

- Les lignes 941 à 950 se suivent et portent les noms que les guides donnent aux attaques du normal : Glaire moisie (cercle de rayon 6 posé au sol, incantation de 2,5 secondes, indicateur au sol), Chagrin de goobbue (zone de rayon 6 autour du lanceur, 0,5 seconde), Agitation amorphe (cône de portée 5, sans incantation), Couteau aiguisé, Fléau de Nym (cercle de rayon 5 posé au sol, 2,5 secondes, indicateur au sol), Rancune collective (3 secondes, sur une cible), Égorgement (sans incantation, portée 3), Rancœur relâchée (1 seconde), Inhalation (950 : cône de 90 degrés, portée 20, 2,5 secondes, indicateur au sol). Le rattachement de la ligne 950 au gardien du sanctuaire vient de sa place dans ce bloc : vraisemblable, non prouvé `[?]`. D'autres lignes « Inhalation » existent, dont 576 (cône de portée 12, sans incantation), voisine d'Écrasement 575 et d'Éternuement moisi 579 (cône de portée 6, 2,5 secondes), les attaques ordinaires des goobbues.
- Les lignes 3211 à 3233 se suivent et portent les noms que les guides donnent aux attaques du brutal : Corne taraudeuse (cône de portée 5, sans incantation), Angon enflammé (cercle de rayon 4, sans incantation), Angon flamboyant (3213 : 1 seconde ; 3216 : zone de rayon 50 autour du lanceur, la sagaie), Souvenirs brûlants (cercle de rayon 5 posé au sol, 2,5 secondes, indicateur au sol), Tabassage (sans incantation), Crachat embrasé (2 secondes, sur une cible), Explosion du sol (cercle de rayon 3, sans incantation), Crapaud (2,5 secondes), Étendard sacré et Retrait de l'étendard (3 secondes chacun), quatre « Fléau de… » (*Grip of Fury, Fire, Fens, Ferrum* : les effets des étendards, non décrits par les guides), Lacération brusque, Roue vorpale (sans incantation, sur une cible à distance), Gaz putride (cercle de rayon 6 autour du lanceur, 2,5 secondes, indicateur au sol), Beuglement tyrannique (cône de 120 degrés, portée 40, 3,5 secondes, indicateur au sol), Immersion de l'âme (3 secondes), Idole sacrée, *Grip of Fever* (zone de rayon 15 autour du lanceur).

Objectifs `[O]` (InstanceContentTextData 2800 à 2804, en français) : « Franchir Les Eaux dormantes », « Ouvrir la porte cachée », « Franchir Le Corridor sans fin », « Franchir Le Dernier repos », et le compteur « Pots d'huile d'éclairage ». Les compteurs (0/1, 0/4…) et les objectifs du brutal sont lus dans CGW et Gamer Escape, qui s'accordent `[V]`.

Quêtes `[O]` (cache du jeu, XIVAPI Quest) :

- 66406 « Le palais d'Allene » (*Trauma Queen*), niveau 47 d'après le jeu (les guides disent 50, le niveau du donjon), quête annexe du Thanalan, donnée par Allene en Thanalan occidental ; aucune quête préalable ; ouvre la mission 10.
- 65967 « Invasion au Palais du Vagabond » (*Not Easy Being Green*), niveau 50, quête annexe de Mor Dhona, donnée par Bloezoeng ; prérequis 70058 « L'ultime passe d'armes » (*The Ultimate Weapon*, épopée) ; demande d'avoir terminé la mission 10 (champ `missions`). Le cache ne lui attache pas de mission ouverte (`ouvre_mission` vide) : que la quête ouvre la mission 30 vient de CGW, FFXIV Info et FandomSpot `[V]`.

Missions `[O]` (cache du jeu) : mission 10, niveau 50, IL 45, 4 joueurs, carte `s1d3/00` ; mission 30, niveau 50, IL 90, 4 joueurs, carte `s1d8/00`.

Cartes `[O]` (XIVAPI Map et MapMarker) : `s1d3/00` (normal, Map 32) et `s1d8/00` (brutal, Map 188), une seule carte chacune, SizeFactor 200, sans décalage. Une coordonnée du jeu *c* tombe à (c − 1) × 200 / 100 / 41 × 100 % de l'image, la formule de `tools/cartes.py` (soit 4,88 % par unité). MapMarker donne la position du nom de chaque salle, en pixels d'une image de 2048, soit en pourcentage :

| Salle | Normal (MapMarker 82) | Brutal (MapMarker 129) |
|---|---|---|
| Point du pèlerinage (entrée) | 62,6 ; 95,0 | 62,6 ; 95,0 |
| Le Jardin silencieux | 62,6 ; 79,5 | 62,6 ; 79,5 |
| Les Eaux dormantes | 61,9 ; 60,3 | 61,9 ; 60,3 |
| Le Corridor sans fin | 53,9 ; 40,8 | 49,9 ; 40,8 |
| Le Dernier repos | 54,2 ; 27,5 | 54,2 ; 27,5 |
| Havre du Vagabond | (absent) | 57,6 ; 18,7 |
| Station d'épuration | (absent) | 61,9 ; 17,3 |
| Le Long hall | 51,2 ; 13,4 | 51,2 ; 13,4 |
| L'Église | 57,1 ; 7,6 | 57,1 ; 7,6 |

Ces positions sont celles des étiquettes, posées sur la salle ou juste à côté : le centre des salles a été relevé à l'œil sur l'image, autour de l'étiquette.

## palais-du-vagabond-normal

Le Palais du Vagabond, mission 10 : niveau 50, IL 45, synchronisé à l'IL 110, 4 joueurs (1 tank, 1 soigneur, 2 DPS) `[O]` (cache du jeu, Lodestone). Pas de Renforts `[O]` (DawnContent, voir plus haut).

Déblocage :

- Donjon facultatif, hors du chemin de l'épopée `[V]` (TheGamer, FFXIV Info ; la quête est une quête annexe d'après le jeu).
- Quête « Le palais d'Allene » (*Trauma Queen*), auprès d'Allene, Thanalan occidental `[V]` (jeu, CGW, TheGamer, FFXIV Info) ; sans quête préalable `[O]` (jeu ; CGW n'en cite pas non plus).
- L'entrée est en Haute-Noscea, à l'ouest du Camp du lac d'Airain `[V]` (CGW : 26, 22 ; Gamer Escape : 25,6, 23,0 ; FandomSpot : à l'ouest de l'éthérite du camp).

Parcours :

- Objectifs, dans l'ordre : franchir Les Eaux dormantes (0/1), ouvrir la porte cachée (0/1), franchir Le Corridor sans fin (0/4), franchir Le Dernier repos (0/1), vaincre le tomberry roi (0/1), avec un compteur de pots d'huile `[V]` (jeu, CGW, Gamer Escape).
- Le tomberry traqueur (*Tonberry Stalker*) : on ne peut ni le cibler ni le vaincre `[V]` (CGW, Gamer Escape, Just Push Start, TheGamer). Il avance lentement vers le groupe `[V]` (CGW, TheGamer), ne s'attache à personne en particulier `[R]` (CGW : il ignore l'inimitié) et frappe d'Égorgement (*Throat Stab*) quiconque est trop près `[V]` (CGW ; TheGamer : il poignarde le joueur le plus proche, pour de très gros dégâts ; Just Push Start : gros dégâts). Il suffit de s'éloigner `[V]` (CGW ; Gamer Escape : jusqu'à ce que les joueurs fuient ; TheGamer : assez loin, il cesse de suivre et reprend sa ronde). Il apparaît à plusieurs endroits du donjon `[V]` (CGW : à quelques endroits ; TheGamer : plusieurs grands tomberrys répartis dans le donjon, et plusieurs dans Le Corridor sans fin). TheGamer en fait une limite de temps : si le groupe tarde trop sur un groupe d'ennemis, le traqueur arrive `[R]`.
- Les chasseurs de trésors (*Treasure Hunter*) : CGW déconseille de les tuer, car ils occupent le tomberry traqueur ; une fois qu'ils sont vaincus, il vient vers le groupe `[R]` (CGW seul). Gamer Escape en liste quatre parmi les ennemis du donjon.
- L'huile : les petits tomberrys que l'on tue laissent tomber un pot d'huile d'éclairage, à ramasser `[V]` (TheGamer, Stoneage XIV, fil du forum officiel). Elle sert à faire tourner les mécanismes rouillés de Nym, qui ouvrent les portes `[V]` (TheGamer, Stoneage XIV ; Just Push Start : des mécanismes à tourner pour passer d'une zone à la suivante ; le jeu nomme l'objet « mécanisme infini rouillé de Nym » et compte les pots d'huile).
- Le Corridor sans fin, après le premier boss : une grande salle où quatre mécanismes rouillés doivent être actionnés pour continuer `[V]` (TheGamer ; Stoneage XIV : quatre pots d'huile pour la porte du deuxième boss ; objectif 0/4 du jeu). Plusieurs grands tomberrys y patrouillent et suivent ceux qui s'approchent ; assez loin, ils reprennent leur ronde `[R]` (TheGamer). L'emplacement des quatre mécanismes n'a pas été lu (l'image de TheGamer n'a pas été ouverte).
- Peu de portes séparent les groupes d'ennemis : un tank peut en attirer beaucoup plus que prévu, et doit fractionner `[R]` (CGW ; Stoneage XIV : on peut tout attirer d'un mur à l'autre).
- Coffres `[V]` (CGW et Gamer Escape, mêmes coordonnées) : (13,3 ; 16,5), (10,5 ; 8,1), (13,6 ; 8,1), (11,9 ; 4,8), soit 60,0 ; 75,6 (salle au pilier carré), 46,3 ; 34,6 et 61,5 ; 34,6 (coins nord du Corridor sans fin), 53,2 ; 18,5 (coude du Long hall) en pourcentage de l'image : tous sur le tracé ou tout près.
- Tracé sur la carte `s1d3/00` `[?]` : relevé à l'œil sur l'image. La carte ne montre qu'un chemin, de l'entrée (Point du pèlerinage, au sud) à L'Église (au nord), sauf dans Le Corridor sans fin, une salle en deux anneaux où le groupe circule librement : le trait la traverse du sud au nord sans prétendre décrire le chemin suivi. Aucune source ne décrit le parcours salle par salle.
- Salles des boss : le gardien du sanctuaire est dans Les Eaux dormantes, le bavarois géant dans Le Dernier repos, le tomberry roi dans L'Église `[R]` (Gamer Escape, pages des trois ennemis ; l'ordre des objectifs du jeu s'accorde). Les recadrages sont centrés à l'œil sur la salle que l'étiquette du jeu désigne `[?]`.

Le gardien du sanctuaire (*Keeper of Halidom*), un goobbue :

- Écrasement (*Beatdown*) et Éternuement moisi (*Moldy Sneeze*) frappent devant lui ; le tank le tient dos au groupe `[V]` (CGW, Gamer Escape, TheGamer). Éternuement moisi inflige Immunité réduite `[V]` (CGW, TheGamer, Just Push Start ; Gamer Escape parle d'un malus de soin) : les soins reçus sont réduits, et Guérison le retire `[O]` (description du statut) `[V]` (CGW, Just Push Start).
- Inhalation (*Inhale*) : un grand cône devant lui qui attire les joueurs contre lui `[V]` (CGW, Gamer Escape, TheGamer, FFXIV Info), suivi aussitôt `[V]` (CGW, TheGamer) de Chagrin de goobbue (*Goobbue's Grief*), une zone autour de lui qui blesse et empoisonne `[V]` (CGW, Gamer Escape, TheGamer). On l'évite en sortant du cône ; si l'on est attiré, on s'éloigne tout de suite `[V]` (CGW, TheGamer, FFXIV Info). CGW conseille de se répartir dans la salle `[R]`.
- Glaire moisie (*Moldy Phlegm*) : un grand cercle au sol sur un joueur au hasard, dont il faut sortir `[V]` (CGW, Gamer Escape, TheGamer ; données : cercle de rayon 6, 2,5 secondes).
- Just Push Start parle aussi de Pesanteur et de Paralysie sur ce boss : seul à le dire, non repris.

Le bavarois géant (*Giant Bavarois*) :

- Il fait apparaître, par groupes de trois ou quatre, de petits bavarois de couleur `[V]` (CGW, Gamer Escape ; TheGamer, Just Push Start, FFXIV Info sans le nombre). Le blanc inflige Pesanteur, le violet Paralysie, le vert Brûlure du vent (perte de vie continue) `[V]` (CGW, Gamer Escape, TheGamer). Il faut les tuer vite `[V]` (toutes les sources), de préférence regroupés par le tank et aux attaques de zone `[V]` (TheGamer, Just Push Start).
- Désaccord sur le bleu et sur l'ordre : TheGamer et Just Push Start disent que le bavarois bleu soigne le boss et doit mourir le premier ; CGW et Gamer Escape disent qu'il lance un sort d'eau peu dangereux, et CGW conseille de tuer d'abord le violet et le blanc. Non tranché `[?]` : la fiche donne les deux avis.
- Le soigneur retire Pesanteur et Paralysie si possible `[R]` (CGW ; Just Push Start).
- Par moments, il fixe un joueur au hasard et le poursuit ; s'il le rattrape, Agitation amorphe (*Amorphic Flail*) fait de gros dégâts : le joueur visé s'enfuit jusqu'à ce que le boss s'arrête `[V]` (CGW, Gamer Escape, TheGamer, Just Push Start, FFXIV Info, Stoneage XIV).
- Il lance un sort de feu sur sa cible, sans rien à esquiver `[V]` (CGW, Gamer Escape, TheGamer). CGW dit qu'on peut l'interrompre : non repris.

Le tomberry roi (*Tonberry King*) :

- Le tank tient le roi au centre de la salle `[V]` (CGW, Gamer Escape) et reste au contact : le roi ne lance Fléau de Nym (*the Scourge of Nym*) que si sa cible est hors de portée de mêlée `[R]` (CGW seul). Fléau de Nym est une attaque à distance lourde qui inflige Pesanteur `[V]` (CGW, Gamer Escape).
- Pierre à aiguiser (*Whetstone*) renforce son prochain coup, qui devient Couteau aiguisé (*Sharpened Knife*) `[V]` (CGW, Gamer Escape ; description du statut).
- De petits tomberrys apparaissent autour de la salle et avancent lentement vers le roi `[V]` (Gamer Escape, TheGamer, Just Push Start). Chaque petit tomberry tué donne au roi une charge de Rancune (*Rancor*) `[V]` (CGW, Gamer Escape, TheGamer, Just Push Start). Rancune collective consomme toutes les charges et fait des dégâts d'autant plus forts qu'il y en a `[V]` (CGW, Gamer Escape, TheGamer, Just Push Start). Qui est touché : tout le groupe d'après TheGamer, le tank d'après Just Push Start ; la ligne 947 de la feuille Action vise une seule cible, ce qui va dans le sens de Just Push Start, sans le prouver `[?]`.
- Il ne faut donc pas en tuer trop d'un coup `[V]` (Gamer Escape ; TheGamer : par trois ou quatre, puis attendre Rancune collective ; Just Push Start : pas plus de trois charges ; CGW : n'en tuer que s'ils gênent ; Stoneage XIV : ignorer les tomberrys et tuer le boss). TheGamer ajoute qu'un tomberry qui atteint le roi lui retire une charge, puis attaque les joueurs, et que le tank doit alors le reprendre `[R]` (TheGamer seul).
- Dans la seconde moitié du combat, de grands tomberrys (*Tonberry Slasher*) apparaissent tout autour de la salle et se rapprochent lentement du centre `[V]` (CGW : vers le quart de la vie ; Gamer Escape : après la moitié environ ; Just Push Start : sous la moitié ; FFXIV Info : vers 20 %). Ils frappent très fort ceux qui s'approchent ou les attaquent : on ne les attaque pas, on reste au centre et on tue le roi avant qu'ils arrivent `[V]` (CGW, Gamer Escape, Just Push Start, FFXIV Info).

## palais-du-vagabond-brutal

Le Palais du Vagabond (brutal), mission 30 : niveau 50, IL 90, 4 joueurs `[O]` (cache du jeu, Lodestone). Pas de Renforts `[O]` (DawnContent). CGW note que, malgré son nom, il n'est pas plus difficile qu'un donjon d'épopée `[R]`.

Déblocage :

- Quête « Invasion au Palais du Vagabond » (*Not Easy Being Green*), auprès de Bloezoeng, à Mor Dhona `[V]` (jeu, CGW, FFXIV Info, FandomSpot).
- Il faut avoir terminé Le Palais du Vagabond en version normale et la quête d'épopée « L'ultime passe d'armes » (*The Ultimate Weapon*) `[V]` (jeu, CGW, FFXIV Info, FandomSpot).
- La quête fait parler à un chasseur de trésors au Camp du lac d'Airain, puis à Abazi Charazi, devant l'entrée du palais ; le donjon est alors ouvert `[V]` (CGW, FandomSpot).

Parcours :

- Objectifs, dans l'ordre : sauver les tomberrys en fuite (0/3), vaincre Koheel Ja, percer la ligne de défense (0/1), vaincre Zolool Ja, libérer les tomberrys prisonniers (0/2), franchir la Station d'épuration (0/1), vaincre Molaa Ja Ja `[V]` (CGW, Gamer Escape, mot pour mot).
- Les portes ne s'ouvrent qu'une fois les ennemis de la salle vaincus `[V]` (Gamer Escape ; Millenium).
- Début : des tomberrys fuient devant des Squames d'argent (*Silverscales*) ; on tue leurs poursuivants, salle après salle, jusqu'aux Eaux dormantes et au premier boss `[R]` (Gamer Escape).
- Après le premier boss : une suite de couloirs où chaque groupe d'ennemis se tient près d'un étendard des Squames d'argent (*Sacred Standard*). Le cercle de l'étendard donne aux ennemis qui s'y tiennent plus de dégâts infligés et moins de dégâts reçus : le tank les attire hors du cercle, et il est inutile de détruire l'étendard `[V]` (Gamer Escape, Millenium, FFXIV Info, Stoneage XIV). Les sophistes attaquent à distance : le tank doit reculer davantage pour les faire sortir du cercle `[R]` (Gamer Escape). Cinq groupes d'après Gamer Escape ; un coffre dans le coin de la salle qui précède le boss `[R]`.
- Après le deuxième boss : dans le Havre du Vagabond (*Asylum*), tuer les deux sentinelles, ramasser la clé et ouvrir les cellules pour libérer les tomberrys `[R]` (Gamer Escape ; objectif 0/2 du jeu d'après CGW et Gamer Escape).
- Station d'épuration (*The Bellows*) : traverser le pollen, dont les dégâts sont négligeables, et tuer l'abcès purulent (*Purulent Abscess*), qu'on ne peut pas déplacer ; des pustules purulentes (*Purulent Pustule*) apparaissent tant qu'il vit et posent autour d'elles un poison qui se cumule ; l'abcès détruit, le pollen disparaît `[R]` (Gamer Escape seul).
- Puis deux derniers groupes, un coffre dans le renfoncement du bout du couloir, et le dernier boss `[R]` (Gamer Escape).
- Coffres `[R]` (Gamer Escape) : (14,7 ; 18,9), (11,7 ; 8,1), (13,1 ; 4,5), (15,0 ; 4,7), soit 66,8 ; 87,3, puis 52,2 ; 34,6, puis 59,0 ; 17,1 et 68,3 ; 18,0 en pourcentage de l'image : tous sur le tracé ou tout près.
- Tracé sur la carte `s1d8/00` `[?]` : relevé à l'œil sur l'image, qui ne montre qu'un chemin ; l'ordre des salles (Eaux dormantes, Corridor sans fin, Dernier repos, Havre du Vagabond, Station d'épuration, Église) est celui des étiquettes du jeu et du parcours de Gamer Escape.
- Salles des boss : Koheel Ja en (13, 13), Zolool Ja en (12, 6), Molaa Ja Ja en (12, 2) `[R]` (Gamer Escape ; CGW donne aussi (12, 2) pour le dernier), soit 58,5 ; 58,5, puis 53,7 ; 24,4, puis 53,7 ; 4,9 en pourcentage, à une demi-unité près (2,4 %) : Les Eaux dormantes (Gamer Escape le dit aussi en toutes lettres), Le Dernier repos et L'Église (Millenium : la même salle que le dernier boss du normal). Les recadrages sont centrés à l'œil sur ces salles `[?]`.

Koheel Ja (*Frumious Koheel Ja*) :

- Angon flamboyant (*Blazing Angon*) plante dans le sol une sagaie des Squames d'argent (*Sacred Spear*). Elle ne bouge pas et n'attaque personne, mais tant qu'elle est là elle blesse tout le groupe et pose Brûlure, une perte de vie continue qui se cumule : les DPS la détruisent tout de suite `[V]` (CGW, Gamer Escape, GameSkinny, Millenium, FFXIV Info). Le nom de l'attaque vient de Gamer Escape et de GameSkinny ; CGW attribue les sagaies à *Fire Angon*. La première vers 90 % de la vie du boss `[R]` (Millenium) ; vers 33 %, deux à la suite `[R]` (Gamer Escape).
- Souvenirs brûlants (*Burning Memories*) : un cercle au sol sous un joueur au hasard, qu'on évite en sortant `[V]` (Gamer Escape, GameSkinny ; données : cercle de rayon 5, 2,5 secondes).
- Angon enflammé (*Fire Angon*) : dégâts de feu sur un joueur au hasard, sans rien à esquiver `[V]` (Gamer Escape, GameSkinny, FFXIV Info).
- Corne taraudeuse (*Batterhorn*) : un coup qui blesse et repousse `[R]` (Gamer Escape ; GameSkinny y voit un coup de mêlée moyen). Tabassage (*Clobber*) : repousse sans avertissement `[R]` (GameSkinny seul).

Zolool Ja (*Slithy Zolool Ja*), un mage :

- Il attaque à distance et ne se laisse pas déplacer `[R]` (Millenium seul ; GameSkinny conseille au contraire de l'éloigner des étendards).
- Étendard sacré (*Sacred Standard*) : des étendards de couleur (bleu, vert, rouge, violet) apparaissent dans la salle ; entrer dans le cercle de l'un d'eux donne son effet `[V]` (CGW, Gamer Escape, Millenium, FFXIV Info, GameSkinny). Quatre effets : Bonus de dégâts (bon à prendre pour un DPS), Pesanteur, Résistance au feu réduite (dangereux), et Crapaud, qui transforme en crapaud ou, si on l'est déjà, rend sa forme `[V]` (CGW, Gamer Escape, Millenium ; FFXIV Info donne les mêmes sauf Pesanteur). La couleur de chaque effet change d'une visite à l'autre `[V]` (CGW, Gamer Escape, Millenium, FFXIV Info, Stoneage XIV), mais pas pendant le combat ni après une défaite `[R]` (FFXIV Info). La première fois, il n'y a que trois étendards, sans celui du crapaud : c'est l'occasion de repérer la couleur de chaque effet `[V]` (Gamer Escape, FFXIV Info). Plus tard, plusieurs étendards donnent le bonus de dégâts `[R]` (Gamer Escape seul).
- Retrait de l'étendard (*Standard Retrieval*) : il rappelle ses étendards, et chaque étendard du bonus de dégâts encore debout lui en donne une charge `[V]` (Gamer Escape ; CGW et FFXIV Info : il prend pour lui les étendards que personne n'a pris).
- Ne pas cumuler Résistance au feu réduite : ses sorts de feu deviennent alors mortels `[V]` (CGW, Gamer Escape, Millenium).
- Crapaud (*Toad*) : il transforme un joueur en crapaud, qui ne peut plus agir `[V]` (CGW, Gamer Escape, Millenium, GameSkinny ; description du statut). Environ douze secondes `[R]` (CGW). On attend la fin de l'effet ou on entre dans l'étendard du crapaud pour l'annuler `[V]` (Gamer Escape, Millenium ; CGW).
- Crachat embrasé (*Firespit*) : gros dégâts de feu sur une cible `[V]` (Gamer Escape : le tank ; Millenium : un joueur au hasard ; GameSkinny : une cible, vu sur un tank et sur un DPS, qui y a perdu les trois quarts de sa vie). Explosion du sol (*Groundburst*) : dégâts de zone sur un joueur au hasard, sans incantation `[R]` (Gamer Escape).
- Stoneage XIV dit qu'on peut ignorer les étendards `[R]`.

Molaa Ja Ja (*Manxome Molaa Ja Ja*) :

- Il plante régulièrement un étendard des Squames d'argent là où il se tient ; tant qu'il reste dans son cercle, il inflige plus de dégâts et en reçoit moins : le tank le sort du cercle, en longeant le bord de la salle `[V]` (CGW, Gamer Escape, Millenium, GameSkinny, FFXIV Info, Stoneage XIV). Le premier est posé au milieu `[R]` (Millenium). Les étendards sont très longs à détruire `[R]` (Gamer Escape) ; si la salle se remplit, les DPS en détruisent `[V]` (Millenium, GameSkinny).
- Un totem des Squames d'argent (*Sacred Idol*), relié au boss par un lien violet, le renforce où qu'il soit : à détruire tout de suite `[V]` (CGW, Gamer Escape, Millenium, GameSkinny, Stoneage XIV).
- Beuglement tyrannique (*Tyrannic Blare*) : un très grand cône vers un joueur au hasard, qui étourdit et augmente les dégâts reçus ; on reste près du boss pour en sortir facilement `[V]` (CGW, Gamer Escape, Millenium, GameSkinny, FFXIV Info ; données : cône de 120 degrés, portée 40, 3,5 secondes).
- Roue vorpale (*Vorpal Wheel*) frappe un joueur au hasard et lui laisse l'effet Gaz putride (*Rotting Lungs*) `[V]` (Gamer Escape, Millenium ; description du statut). Gaz putride (*Rot Gas*) est aussi une zone que le boss lance autour de lui, qui empoisonne `[V]` (Gamer Escape, Millenium, GameSkinny ; CGW dit seulement de s'en écarter ; données : cercle de rayon 6, 2,5 secondes) et ralentit `[R]` (Gamer Escape seul ; GameSkinny parle de Maladie). Le joueur qui porte l'effet doit se tenir à l'écart des autres : son gaz se répand autour de lui `[V]` (CGW, Millenium ; Gamer Escape : il explose s'il est touché par Gaz putride ; description du statut : le gaz se répand s'il est exposé à davantage de Gaz putride).
- Immersion de l'âme (*Soul Douse*) : pose Glas ; le joueur meurt à la fin du compte à rebours sauf s'il est soigné jusqu'au maximum de ses points de vie `[V]` (CGW, Gamer Escape, Millenium, Stoneage XIV ; GameSkinny constate que des soins le retirent). Il ne touche que les joueurs qui regardent le boss : se détourner pendant l'incantation l'évite `[V]` (CGW : il frappe des joueurs qui le regardent ; FFXIV Info : on l'évite en se retournant quand il commence à l'incanter).
- Vers la moitié de sa vie, deux moines des Squames d'argent (*Silverscales Zenist*) arrivent, à tuer aussitôt `[V]` (GameSkinny ; Millenium : deux ennemis faciles à tuer, sans les nommer).
- Lacération brusque (*Rushing Slash*) : coup sur le tank `[V]` (Gamer Escape, GameSkinny).
