# Sources — fiche d'instance : Le Phare de Sirius (normal et brutal)

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Le donjon normal date du patch 2.1 et le brutal du patch 3.1 `[O]`. Le normal a été ajusté une fois, au patch 2.2 : difficulté ramenée à celle des Mines de Clochecuivre (brutal) et du Manoir des Haukke (brutal), moins d'ennemis, moins de chiens de guerre contre Symond, coquelets, poulettes et marins envoûtés affaiblis, puissance et durée des effets de la sirène réduites `[O]` (notes de mise à jour 2.2). Ces notes changent des chiffres, pas la nature des mécaniques. Aucun patch ultérieur ne cite l'un des deux donjons dans les pages de patch du Console Games Wiki lues (2.3 à 2.5, 3.2, 4.0, 5.0, 6.1 à 6.5, 7.0 à 7.5) : absence de mention, pas une confirmation `[R]`. Ni l'un ni l'autre n'est jouable avec des Renforts `[O]` (feuille DawnContent : aucune ligne pour les missions 17 et 40, alors que la mission 7, Halatali, en a une). Les guides de décembre 2013 (GameSkinny, FFXIV Info, billet du Lodestone) décrivent la version 2.1, d'avant l'ajustement : ils ne servent ici que de recoupement pour la nature des mécaniques, jamais pour un chiffre ni pour un conseil de rythme (« ralentir les dégâts »).

## sources-lues

Sources lues pour le normal (le 2026-12-31) :

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone — Patch 2.2 Notes | https://na.finalfantasyxiv.com/lodestone/topics/detail/69e2c959d2e9285fd541e7f5f70fb8139b3464da | 2026-12-31 | 2.2 | Ajustement du donjon (voir ci-dessus) |
| CGW — Pharos Sirius | https://ffxiv.consolegameswiki.com/wiki/Pharos_Sirius (lu en texte brut, `action=raw`) | 2026-12-31 | 2.1 (infobox), stratégie non datée, page actuelle | Objectifs, ennemis, quatre boss, coordonnées des coffres par étage |
| CGW — pages des boss, de la quête et des patchs | `…/Symond_the_Unsinkable`, `…/Zu_(Boss)`, `…/Tyrant`, `…/Siren_(boss)`, `…/Sirius_Business`, `…/Patch_2.2` à `…/Patch_7.5` (`action=raw`) | 2026-12-31 | 2.1 | Fiches sans stratégie ni coordonnées ; quête de déblocage et son journal |
| Gamer Escape — Pharos Sirius | https://ffxiv.gamerescape.com/wiki/Pharos_Sirius (`action=raw`) | 2026-12-31 | 2.1 (infobox) | Objectifs, tableaux des attaques des quatre boss, entrée en Noscea occidentale (16.1, 30.7) |
| TheGamer — Pharos Sirius Dungeon Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-pharos-sirius-normal-dungeon-guide-walkthrough/ | 2026-12-31 | publié le 2022-06-15 (6.x) | Déblocage, parcours (cristaux qui tombent, valves), attaques nommées des quatre boss |
| GuideStrats — FFXIV Pharos Sirius (Normal) | https://guidestrats.com/ffxiv-pharos-sirius/ (page en 404 le 2026-12-31 ; lue dans l'archive https://web.archive.org/web/20250915224648/https://guidestrats.com/ffxiv-pharos-sirius/) | 2026-12-31 | archive du 2025-09-15, non datée | Étapes de la quête, attaques nommées des quatre boss, valves avant le Tyran |
| FFXIV Info — Pharos Sirius Dungeon | https://www.ffxivinfo.com/dungeons/pharos-sirius | 2026-12-31 | texte écrit pour 2.1 (cite les mémoquartz d'alors) | Quatre boss, version d'avant l'ajustement ; liste des six cartes |
| GameSkinny — quatre billets, un par boss | https://www.gameskinny.com/tips/ffxiv-pharos-sirius-guide-first-boss/ , `…/ffxiv-pharos-sirius-guide-second-boss/` , `…/ffxiv-pharos-sirius-third-boss-tyrant/` , `…/ffxiv-pharos-sirius-siren-final-boss-fight-guide/` | 2026-12-31 | publiés les 17 et 18 décembre 2013 (2.1) | Version d'avant l'ajustement |
| Lodestone — billet de joueur « Pharos Sirius: rough guide pt1 » | https://na.finalfantasyxiv.com/lodestone/character/3896909/blog/655571 | 2026-12-31 | décembre 2013 (2.1) | Début du parcours et premier boss ; la suite n'a pas été retrouvée |
| Eorzean Tavern — Pharos Sirius | https://eorzeantavern.com/pharos-sirius/ | 2026-12-31 | « Updated 23 October 2026 · Current for Patch 7.58 » | Réécriture de CGW (mêmes faits) : pas comptée comme source indépendante |
| Lodestone FR — Base de données d'Éorzéa, Le Phare de Sirius | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/a8dd3748467/ | 2026-12-31 | « Version : mise à jour 7.58 » | Nom français du premier boss |
| XIVAPI v2, feuilles ContentFinderCondition, DawnContent, Quest, BNpcName, ENpcResident, EObjName, PlaceName, Action, Status, Omen, Map (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… , https://v2.xivapi.com/api/asset/map/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français ; forme, portée et durée d'incantation des attaques ; cartes des étages |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Missions 17 et 40 ; quêtes 66744, 66745, 67737 |
| Garland Tools — fiches d'instance 17 et 40 | https://garlandtools.org/db/doc/instance/en/2/17.json , `…/40.json` | 2026-12-31 | non daté | Coffres et leurs coordonnées (les mêmes que CGW) ; aucune position de boss |

Sources lues pour le brutal (le 2026-12-31) :

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Pharos Sirius (Hard) | https://ffxiv.consolegameswiki.com/wiki/Pharos_Sirius_(Hard) (`action=raw`) | 2026-12-31 | 3.1 (infobox), stratégie non datée | Objectifs, ennemis, trois boss |
| CGW — pages des boss et de la quête | `…/Ghrah_Luminary`, `…/8th_Order_Patriarch_Be_Gu`, `…/Progenitrix`, `…/Progenitor`, `…/Things_Are_Getting_Sirius` (`action=raw`) | 2026-12-31 | 3.1 | Fiches sans stratégie ; étapes de la quête (son journal raconte la suite de l'histoire : non repris) |
| Gamer Escape — Pharos Sirius (Hard) | https://ffxiv.gamerescape.com/wiki/Pharos_Sirius_(Hard) (`action=raw`) | 2026-12-31 | 3.1 (infobox) | Objectifs, parcours entre les boss, tableaux des attaques |
| TheGamer — Pharos Sirius (Hard) Dungeon Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-heavensward-pharos-sirius-hard-dungeon-guide-walkthrough/ | 2026-12-31 | publié le 2022-03-05 (6.x) | Déblocage, parcours, attaques nommées des trois combats |
| GuideStrats — FFXIV Pharos Sirius (Hard) | https://guidestrats.com/ffxiv-pharos-sirius-hard/ (404 le 2026-12-31 ; archive https://web.archive.org/web/20250804094205/https://guidestrats.com/ffxiv-pharos-sirius-hard/) | 2026-12-31 | archive du 2025-08-04, non datée | Étapes de déblocage, mécaniques des trois combats |
| FFXIV Info — Pharos Sirius (Hard) Dungeon | https://www.ffxivinfo.com/dungeons/pharos-sirius-hard | 2026-12-31 | non daté | Déblocage ; cinq cartes ; pas de stratégie |
| Eorzean Tavern — Pharos Sirius (Hard) | https://eorzeantavern.com/pharos-sirius-hard/ | 2026-12-31 | « Current for Patch 7.58 » | Réécriture de CGW : pas comptée comme source indépendante |
| Lodestone FR — Le Phare de Sirius (brutal) | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/cd500c08682/ | 2026-12-31 | « Version : mise à jour 7.58 » | Noms français des deux premiers boss |

Illisibles ou sans page : Gamer Escape pour les pages des boss et des zones (blocage anti-robot après les deux pages de donjon), Icy Veins, FFXIV Guild et Fawnleaper (pas de page pour ce donjon), Final Fantasy Wiki sur Fandom (non lu). Le forum CareersNG recopie FFXIV Info mot pour mot : pas compté. Les vidéos liées par CGW n'ont pas été regardées. Les données de position de Teamcraft (`monsters.json`) n'ont aucune ligne pour les ennemis des deux donjons. Aucun guide en français trouvé.

## phare-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Pharos Sirius | le Phare de Sirius | ContentFinderCondition 17 |
| Pharos Sirius (Hard) | le Phare de Sirius (brutal) | ContentFinderCondition 40 |
| Western La Noscea | Noscea occidentale | PlaceName 33 |
| Limsa Lominsa Upper Decks | Limsa Lominsa - Le Tillac | PlaceName 28 |
| Aleport | Port-aux-Ales | PlaceName 223 |
| Flood Cellar, Ground Floor, Second Floor, Third Floor, Fourth Floor, Fifth Floor | Sous-sol inondé, Rez-de-sol, 1er étage, 2e étage, 3e étage, 4e étage | PlaceName 940, 939, 938, 937, 936, 935 (cartes `s1d4/01` à `/06`) |
| Aether Pump | Pompe à éther | PlaceName 934 |
| Second Spire, Third Spire, Fourth Spire | Deuxième tour, Troisième tour, Quatrième tour | PlaceName 928, 932, 933 |
| Fuel Chamber | Réservoir d'éther | PlaceName 929 |
| Aether Compressor | Compresseur d'éther | PlaceName 930 |
| Beacon Chamber | Salle du fanal | PlaceName 931 |
| Incubator 66 | Salle d'incubation SI-66 | PlaceName 1579 |
| Fifth & Fourth Levels, Third Level, Second Level, First Level, Weight Chamber | 3e-4e étages, 2e étage, 1er étage, Rez-de-chaussée, Sous-sol | PlaceName 1668 à 1671, 1430 (cartes `s1d9/01` à `/05`) |
| Diamanda, Mimidoa, Davyd, Trachraet | (mêmes noms) | ENpcResident 1005525, 1002236 (et d'autres lignes), 1006503, 1003550 |
| storm flyer | officier du Maelstrom | ENpcResident 1016103, 1016105 |
| Symond the Unsinkable | Symond l'insubmersible | BNpcName 2259 |
| zombie war hound | chien de guerre envoûté | BNpcName 2260 |
| zu | zu | BNpcName 2261 |
| zu cockerel | coquelet zu | BNpcName 2262 |
| zu pullet | poulette zu | BNpcName 2263 |
| zu egg | œuf de zu | BNpcName 2267 |
| Tyrant | Tyran | BNpcName 2264 |
| zombie sailor | timonier zombi | BNpcName 2256 |
| zombie barber | barbier zombi | BNpcName 2257 |
| corrupted aether cloud | nuage d'éther corrompu | BNpcName 2258 |
| siren | sirène | BNpcName 2265 |
| zombie storm private | marin envoûté | BNpcName 2266 |
| zombie storm sergeant | soldat envoûté | BNpcName 2513 |
| aether valve | valve d'éthéroduc | EObjName 2002730 à 2002734 |
| Deathly Verse | Vers mortel | Action 1483 |
| Feral Lunge | Ruée féroce | Action 1484 |
| Lunatic Voice | Voix ensorcelante | Action 1485 |
| Song of Torment | Chant de l'agonie | Action 1486 |
| Deathly Cadenza | Cadence mortelle | Action 1487 |
| Flying Frenzy | Démence | Action 1489 |
| Caustic Vomit | Vomi caustique | Action 1490 |
| Breath Wing | Aile déferlante | Action 1491 |
| Sonic Storm | Tempête sonique | Action 1494 |
| Sonic Boom | Bang supersonique | Action 1497 |
| Corrupting Shot | Tir corrupteur | Action 1498 |
| Corrupting Spit | Crachat corrupteur | Action 1499 |
| Crystalline Shot | Tir cristallin | Action 1501 |
| Giga Slash | Taillade tournoyante | Action 1502 |
| Aero Blast | Souffle éthéréen | Action 1672 |
| Bombination | Vrombissement | Action 1674 |
| Wallop | Rossée | Action 1658, 1670 |
| Corrupted Crystal | Cristaux corrompus | Status 374 (« Des cristaux corrompus recouvrent le corps. Ils explosent si l'effet est accumulé 3 fois. ») |
| Brood Rage | Colère maternelle | Status 372 (« La colère due à la destruction des œufs augmente les dégâts infligés. ») |
| Siren Song | Chant de la sirène | Status 370 (« Transforme graduellement en zombi. Les PV maximums doivent être restaurés avant la fin de l'effet pour empêcher la zombification. ») |
| Death Throes | Affres de la mort | Status 378 (« Une force inconnue immobilise les jambes, empêchant tout mouvement. ») |
| Reduced Immunity | Immunité réduite | Status 323 (« L'effet des sorts de restauration des PV est réduit. Peut être soigné avec Guérison. ») |
| Confused | Confusion | Status 11 (« La folie fait attaquer les alliés à la place des ennemis. ») |
| Bleeding | Saignement | Status 273 (« Des dégâts périodiques neutres sont subis. ») |
| Windburn | Brûlure du vent | Status 235 (« Des dégâts périodiques de vent sont subis. ») |
| Slow | Lenteur | Status 9 |
| Vulnerability Up | Vulnérabilité augmentée | Status 64 (« Les dégâts reçus sont augmentés. ») |
| ghrah luminary | ghrah virtuose | BNpcName 4567 |
| corruption | corruption | BNpcName 4568 |
| spider | araignée | BNpcName 4569 |
| Sirius screamer | piailleur de Sirius | BNpcName 4570 |
| 8th Order Patriarch Be Gu | Be Gu patriarche du 8e ordre | BNpcName 4571 |
| alchemy engine | moteur alchimique | BNpcName 4572 |
| 8th Order furnaceman | chaudiériste du 8e ordre | BNpcName 4573 |
| corrupted gel | gelée corrompue | BNpcName 4574 |
| Progenitrix | Maman bombo | BNpcName 4575 |
| Progenitor | Papa bombo | BNpcName 4576 |
| grey bomb | bombo irascible | BNpcName 4578 |
| remedy bomb | bombo remède | BNpcName 4579 |
| lava bomb | bombo magma | BNpcName 4580 |
| time bomb | bombo à retardement | BNpcName 4562 |
| simple bomb incubator | bombocubateur simplifié | BNpcName 4563 |
| living rock | rocher vivant | BNpcName 4564 |
| pharos wall | paroi | BNpcName 4566 |
| Construct 8 | constructeur C8 | BNpcName 4561 |
| Targeting | Ciblage | Action 5305 |
| Aetheric Mimicry | Imitation éthéréenne | Action 5306 |
| Vorpal Blade | Lame vorpale | Action 5307, 5312 |
| Luminous Lancet | Lancette lumineuse | Action 5308, 5309 |
| Damnation Dive | Plongeon de damnation | Action 5310 |
| Acid Spray | Jet d'acide | Action 5304 |
| Titan's Anger | Courroux de Titan | Action 5314 |
| Loose Screw | Boulon desserré | Action 5315 |
| Strip Mine | Excavation | Action 5317 |
| Corrupture | Corrupture | Action 5318 |
| Frack | Fracturation | Action 5319 |
| Batter | Battage | Action 5320 |
| Scalding Scolding | Admonition ardente | Action 5322 |
| Sap | Sapement | Action 5323 |
| Bombshell Drop | Bombordement | Action 5324 |
| Fire | Feu | Action 5325 |
| Big Burst | Grosse explosion | Action 5326 à 5328, 5331 |
| Blue Flame | Flamme bleue | Action 5329 |
| Self-destruct | Auto-destruction | Action 5330, 5337 |
| Scorched Earth | Terre brûlée | Action 5399 |
| Prey | Marquage | Status 420 (« Fait l'objet du marquage d'un prédateur, qui sera transféré à un autre personnage s'il passe à proximité. ») |
| Legs of the Spider, Wings of the Raptor, Strings of the Marionette | Forme d'araignée, Forme d'oiseau, Forme d'humain | Status 946, 947, 959 (« Le ghrah a pris la forme d'une araignée. », etc.) |
| Shocking Counter | Riposte de foudre | Status 948 (« Des dégâts de foudre sont infligés chaque fois qu'un coup est reçu. ») |
| Damage Up | Bonus de dégâts | Status 61 (« Les dégâts infligés sont augmentés. ») |
| Esuna (action de rôle des soigneurs) | Guérison | Action 7568 |
| Interject (action de rôle des tanks) | Interjection | Action 7538 |
| Head Graze (action de rôle des DPS à distance physiques) | Écorche-tête | Action 7551 |
| Rampart (action de rôle des tanks) | Rempart | Action 7531 |

Les actions 1483 à 1502 se suivent dans la feuille Action et portent les noms que les guides donnent aux attaques de la sirène (1483 à 1487), du zu (1489 à 1497) et de Symond (1498 à 1502) ; 1672 à 1674 portent ceux du Tyran ; 5304 à 5337 ceux du brutal : c'est ce qui rattache ces lignes au donjon (interprétation). D'autres lignes portent les mêmes noms ailleurs dans la feuille (Démence, Aile déferlante, Tempête sonique, Vrombissement, Ruée féroce…) : le français est le même sur toutes les lignes lues, sauf *Giga Slash* (« Giga taillade » sur les lignes 22249 et suivantes, d'un autre contenu) et *Batter* (« Raclée » sur les lignes 3172 et 10383).

Ce que la feuille Action dit des attaques `[O]` (type de zone, portée, durée d'incantation) :

- Tir corrupteur : ligne de 30 de long et 3 de large, incantation de 2,2 secondes. Crachat corrupteur : cercle de rayon 6 posé sur une cible, incantation de 1 seconde. Taillade tournoyante : cercle de rayon 20 autour du lanceur, incantation de 4 secondes.
- Tempête sonique : cercle de rayon 6 posé sur une cible, incantation de 1,2 seconde. Aile déferlante : portée 50, incantation de 2,5 secondes (toute la salle). L'attaque de base du zu (1488) est un cône.
- Vrombissement : cercle de rayon 6 autour du lanceur, incantation de 3 secondes. Souffle éthéréen : rayon 40 autour du lanceur, incantation de 3 secondes (toute la salle).
- Ruée féroce : ligne de 50 de long et 12 de large, incantation de 3 secondes. Cadence mortelle : rayon 50 autour de la lanceuse, incantation de 3 secondes (la feuille ne décrit pas le trou central). Voix ensorcelante : rayon 50, incantation de 4 secondes. Vers mortel : une cible, 1 seconde. Chant de l'agonie : une cible, 1,5 seconde.
- Ciblage : incantation de 10 secondes. Lame vorpale : cône de portée 6 (sans incantation sur la ligne 5307, 3 secondes sur la 5312). Lancette lumineuse : cercle de rayon 6, 3 secondes. Plongeon de damnation : ligne de 6 de long et 4 de large, 3 secondes.
- Excavation : portée 50, incantation de 5 secondes. Fracturation : ligne de 5 de long et 4 de large, sans incantation. Battage : cercle de rayon 6 autour du lanceur, 3 secondes. Courroux de Titan : cercle de rayon 3, 3 secondes. Corrupture : portée 50, 3 secondes.
- Admonition ardente : cône de portée 8, sans incantation. Sapement : cercle de rayon 8, incantation de 5 secondes. Grosse explosion : portée 50 avec 10 secondes d'incantation (5326) ou 5 secondes (5331) ; cercle de rayon 6 autour du lanceur en 4 secondes (5327). Flamme bleue : portée 50, 3 secondes.

Non trouvés ou non tranchés : le texte français du message « The egg is threatening to hatch » (non cherché dans les feuilles de messages : la fiche le décrit sans le citer) ; *Piercing Thrust* (« Coup transperçant », Action 1527), que seul GuideStrats prête à Symond : non nommé dans la fiche ; *Whipcrack*, que seul GuideStrats prête au Tyran : non nommé ; l'effet que Flamme bleue pose sur les joueurs (*Fire Vulnerability Up* pour Gamer Escape : aucun Status de ce nom ; « Résistance au feu réduite », Status 621, non rattaché au donjon) : décrit sans être nommé `[?]` ; *Sapper Tunnels*, étiquette de la carte `s1d9/05` : aucun PlaceName de ce nom exact, non nommé.

Quêtes `[O]` (cache du jeu, XIVAPI Quest) :

- 66744 « Le chant des naufrages » (*Sirius Business*), niveau 50, quête annexe de la Noscea, donnée par Diamanda en Noscea occidentale ; prérequis 70058 « L'ultime passe d'armes » (*The Ultimate Weapon*, épopée) ; ouvre la mission 17.
- 66745 « Une lumière pour le phare » (*Why So Sirius*), niveau 50, Noscea occidentale ; prérequis 66744 ; demande d'avoir terminé la mission 17.
- 67737 « L'appel du phare » (*Things Are Getting Sirius*), niveau 60, quête annexe, Limsa Lominsa ; prérequis 67205 « Les yeux rivés au ciel » (*Heavensward*, épopée) et 66745. Le cache ne rattache pas de mission à cette quête (`ouvre_mission` vide) : que la mission 40 s'ouvre par elle vient des guides `[V]`.

Missions `[O]` (cache du jeu) : mission 17, niveau 50, IL 48, 4 joueurs, carte `s1d4/01` ; mission 40, niveau 60, IL 170, 4 joueurs, carte `s1d9/01`. XIVAPI ajoute la synchronisation d'objet : IL 110 pour le normal, 240 pour le brutal.

Cartes `[O]` (XIVAPI Map) : six pour le normal, `s1d4/01` (Sous-sol inondé) à `s1d4/06` (4e étage), une par étage ; cinq pour le brutal, `s1d9/01` (3e-4e étages) à `s1d9/05` (Sous-sol). Toutes au SizeFactor 200, en images de 2048 × 2048 dont le plan n'occupe que la moitié centrale (marges noires autour du parchemin) : les positions de la fiche sont des pourcentages de l'image entière ; `s1d9/05` a un décalage (15, 122) : les coordonnées du jeu ne s'y convertissent pas avec la formule simple de `tools/cartes.py`, et aucune n'est utilisée ici. Les cartes portent les noms des salles en alphabet éorzéen ; ils ont été lus en les rapprochant des PlaceName 925 à 941 :

- `s1d4/01` : un couloir en L, puis une salle ronde étiquetée Pompe à éther, puis une sortie étiquetée Rez-de-sol.
- `s1d4/02` : Deuxième tour (salle ronde du nord-est), Troisième tour (nord-ouest), Quatrième tour (sud-ouest), passages étiquetés Sous-sol inondé et 1er étage.
- `s1d4/03` : des couloirs en arc, sans salle nommée.
- `s1d4/04` : Réservoir d'éther, salle ronde au centre.
- `s1d4/05` : Compresseur d'éther, salle ronde entourée d'un couloir en anneau.
- `s1d4/06` : Salle du fanal, seule salle de l'étage, ronde.
- `s1d9/01` : Compresseur d'éther ; `s1d9/02` : Réservoir d'éther ; `s1d9/04` : Deuxième tour (salle ronde du nord-est) ; `s1d9/05` : Salle d'incubation SI-66, salle ronde au bout des tunnels.

## phare-normal

Le Phare de Sirius, mission 17 : niveau 50, IL 48, 4 joueurs (1 tank, 1 soigneur, 2 DPS) `[O]` (cache du jeu) ; ajouté au patch 2.1 `[V]` (CGW, Gamer Escape, TheGamer) ; pas de Renforts `[O]`.

Déblocage :

- Donjon facultatif, hors épopée `[V]` (CGW : « optional level 50 dungeon » ; TheGamer). La quête « Le chant des naufrages » n'apparaît qu'après la quête d'épopée « L'ultime passe d'armes » `[V]` (cache du jeu, CGW, TheGamer, GuideStrats).
- Donnée par Diamanda, Noscea occidentale, vers 26.5, 26.7 `[V]` (CGW, TheGamer, GuideStrats ; la fiche prend PNJ et coordonnées dans les données du jeu).
- Étapes : parler à Mimidoa à Port-aux-Ales, puis à Davyd devant le phare ; le donjon s'ouvre après cette conversation `[V]` (CGW : étapes et journal de la quête ; GuideStrats : Mimidoa vers 27.4, 29.0, Davyd vers 16.1, 30.7). Entrée du donjon en Noscea occidentale, vers 16, 30 `[V]` (CGW, Gamer Escape).
- On entre par le sous-sol inondé `[R]` (CGW, journal de la quête) ; la sirène est tout en haut du phare `[V]` (CGW, dialogue de Davyd : « atop the structure » ; TheGamer : « at the peak »).

Parcours :

- Objectifs du jeu, dans l'ordre : nettoyer la Pompe à éther, la Deuxième tour, le Réservoir d'éther, le Compresseur d'éther, puis vaincre la sirène `[V]` (CGW, Gamer Escape). Quatre boss : Symond l'insubmersible, le zu, le Tyran, la sirène `[V]`.
- Les objectifs nomment quatre salles pour trois boss intermédiaires, et aucune source lue ne dit quel boss occupe quelle salle : Symond, le zu et le Tyran ne sont pas situés sur la carte `[?]`. Deux lectures tiennent : Symond à la Pompe à éther, le zu à la Deuxième tour, le Tyran au Réservoir d'éther ; ou la Pompe à éther sans boss, Symond à la Deuxième tour, le zu au Réservoir d'éther, le Tyran au Compresseur d'éther. Le billet de 2013 (couloir du sous-sol, puis un niveau au-dessus, puis Symond) penche pour la seconde ; le coffre du sous-sol, placé juste après la Pompe à éther, pour la première. Non tranché.
- La sirène est située dans la Salle du fanal, seule salle du dernier étage (carte `s1d4/06`), d'après le dialogue de la quête, TheGamer (« au sommet ») et la carte : placement à confirmer en jeu `[?]`. Centre lu à l'œil vers 50, 50 de l'image, rayon d'environ 2,4.
- Trajet tracé : seulement le Sous-sol inondé (carte `s1d4/01`), du bout est du couloir à la sortie vers le Rez-de-sol, en passant par la Pompe à éther. Repères posés à l'œil sur la carte ; que l'entrée soit au bout est est déduit de la carte (l'autre bout porte l'étiquette de l'étage suivant) `[?]`. Les cinq autres étages ne sont pas tracés : le format n'a qu'un trajet, sur une seule carte.
- Dans les salles qui suivent le premier boss, des cristaux corrompus tombent du plafond et explosent régulièrement autour d'eux (*Aether Detonation*, non cherché en français) : traverser vite, attirer les ennemis à l'écart `[R]` (TheGamer).
- Après le deuxième boss, un grand escalier avec une valve d'éthéroduc en bas et une en haut. Elles lâchent des nuages d'éther corrompu qui explosent au contact d'un joueur ; on ferme une valve en interagissant avec elle `[R]` (TheGamer). Il faut fermer les deux pour que le troisième boss apparaisse `[V]` (TheGamer, GuideStrats).
- Le barbier zombi soigne les autres zombis : à tuer d'abord `[R]` (billet de 2013, version 2.1 : non repris dans la fiche).
- Coffres : Sous-sol inondé (11.1, 10.6), Rez-de-sol (11.1, 10.9) et (10.4, 12.3), 1er étage (12.0, 11.0) `[V]` (CGW, Garland Tools) : non placés sur la carte.

Symond l'insubmersible :

- Cristaux corrompus (*Corrupted Crystal*) : un effet qui s'accumule ; à trois, les cristaux explosent, blessent le joueur et ceux qui l'entourent `[V]` (CGW, Gamer Escape, TheGamer, GuideStrats ; description du Status 374 `[O]`). L'explosion pose aussi Vulnérabilité augmentée : à tous les joueurs proches pour CGW, au joueur qui explose pour GuideStrats `[?]` ; la fiche suit CGW. CGW appelle l'effet *Corrupting Crystal* ; le nom du jeu est *Corrupted Crystal*. Gamer Escape : l'effet dure 30 secondes `[R]`.
- Conseil : rester écartés les uns des autres ; à trois charges, s'éloigner de tout le monde, quitte à marcher dans une flaque `[R]` (CGW).
- Tir corrupteur (*Corrupting Shot*) : une ligne longue et étroite, qui pose une charge `[V]` (CGW, Gamer Escape, TheGamer, GuideStrats ; ligne de 30 sur 3 dans la feuille Action `[O]`). Vers un joueur au hasard pour Gamer Escape, vers sa cible pour TheGamer : non tranché.
- Chiens de guerre envoûtés : invoqués par vagues, à tuer au plus vite `[V]` (les quatre guides). Leur Crachat corrupteur (*Corrupting Spit*) pose une charge `[V]` ; c'est un petit cercle qui part presque sans prévenir `[V]` (GuideStrats, TheGamer ; cercle de rayon 6, 1 seconde `[O]`). Deux à quatre à la fois pour Gamer Escape, jusqu'à trois pour GuideStrats `[?]`. Le rythme des vagues suit la vie du boss : plus elle baisse vite, plus les chiens arrivent tôt `[R]` (GuideStrats ; aussi FFXIV Info et GameSkinny, version 2.1). Vers 15 % de la vie du boss, trois ou quatre chiens d'un coup ; la transcendance peut finir le boss ou les chiens `[R]` (CGW).
- Tir cristallin (*Crystalline Shot*) : une très grande flaque au centre, ou deux grandes de part et d'autre de la salle ; elles s'agrandissent deux fois ; y rester pose une charge toutes les quelques secondes `[V]` (CGW, Gamer Escape, GuideStrats ; TheGamer l'appelle *Crystalline Shower*). Une flaque : rester au bord de la salle ; deux : se répartir entre les deux zones sûres pour limiter les explosions en chaîne `[R]` (CGW). FFXIV Info (2.1) conseillait au contraire de ne pas se séparer : divergence, la fiche suit CGW et le dit.
- Taillade tournoyante (*Giga Slash*) : une grande zone autour du boss, qui repousse, sans poser de charge `[V]` (CGW, Gamer Escape, GuideStrats, TheGamer ; cercle de rayon 20, 4 secondes `[O]`). Veiller à ne pas être repoussé dans une flaque `[V]` (TheGamer, GuideStrats). Un tank adossé au mur n'est pas repoussé `[R]` (FFXIV Info et GameSkinny, version 2.1 : repris comme conseil daté). Moment où elle commence : sous 30 % (GameSkinny) ou après 50 % (billet), version 2.1 : non repris.

Le zu :

- Des œufs de zu sont posés au bord de la salle `[V]` (CGW, Gamer Escape, TheGamer, FFXIV Info). Un message annonce qu'un œuf va éclore et deux ou trois œufs se mettent à luire (violet pour CGW et FFXIV Info, rouge pour Gamer Escape) `[V]`.
- Œuf tacheté : coquelet zu ; œuf uni : poulette zu `[V]` (CGW, Gamer Escape, GameSkinny).
- Détruire un œuf donne au zu huit charges de Colère maternelle (*Brood Rage*), tuer un petit quatre ; maximum seize ; les charges s'effacent avec le temps `[R]` (Gamer Escape, qui nomme l'effet *Enrage* ; huit charges et maximum de seize aussi chez GuideStrats ; « s'efface avec le temps » aussi chez TheGamer) ; la colère augmente les dégâts du zu `[O]` (Status 372).
- Ne détruire qu'un œuf par éclosion, le tacheté s'il y en a un ; avec davantage, le zu lance Démence (*Flying Frenzy*) et s'abat sur un joueur `[V]` (CGW, Gamer Escape, GameSkinny, FFXIV Info). Démence étourdit et pose Vulnérabilité augmentée `[V]` (GuideStrats, TheGamer). GuideStrats dit « jusqu'à deux œufs » : divergence, la fiche suit les quatre autres. Autre méthode : ne casser aucun œuf et tuer les petits `[R]` (CGW).
- Les attaques de zone détruisent plusieurs œufs d'un coup `[R]` (CGW, à propos du danseur ; GameSkinny met en garde aussi).
- Coquelet zu : se lie à un joueur et l'attaque de loin, à tuer en premier `[V]` (CGW, Gamer Escape, TheGamer) ; Vomi caustique (*Caustic Vomit*), neuf coups de suite d'après GuideStrats `[R]`. Poulette zu : Aile déferlante, une petite attaque de zone `[V]` (CGW, TheGamer, GuideStrats).
- Envol : le zu s'élève, ne peut plus être ciblé et pose trois Tempête sonique (*Sonic Storm*) de suite sous le joueur qui a son attention `[V]` (CGW, Gamer Escape, GameSkinny, GuideStrats). Vers la moitié de sa vie `[R]` (GuideStrats ; FFXIV Info, version 2.1, dit « vers le milieu du combat » ; TheGamer dit seulement « au fil du combat »). Les cercles partent vite : il faut déjà être en mouvement `[V]` (GameSkinny, GuideStrats ; 1,2 seconde `[O]`). Pendant ce temps, tuer les petits `[V]` (CGW, FFXIV Info).
- Le zu frappe en cône devant lui : le tourner dos au groupe `[V]` (CGW, GameSkinny ; cône dans la feuille Action `[O]`). Aile déferlante (*Breath Wing*) du zu : toute la salle `[V]` (GuideStrats, TheGamer). Bang supersonique (*Sonic Boom*) : un joueur, puis Brûlure du vent `[V]` (GuideStrats, TheGamer). GuideStrats dit de dissiper Brûlure du vent ; la description du Status ne dit pas que Guérison la retire : non repris.

Le Tyran :

- Le tank le tourne dos au groupe et ramasse les timoniers zombis `[V]` (CGW, FFXIV Info). Les timoniers arrivent par groupes (de trois, GameSkinny 2.1) `[R]`.
- Vrombissement (*Bombination*) : une zone en cercle autour du Tyran ; en sortir `[V]` (CGW, TheGamer, GuideStrats ; rayon 6, 3 secondes `[O]`) ; pose Lenteur `[V]` (Gamer Escape, TheGamer).
- Souffle éthéréen (*Aero Blast*) : toute la salle, puis Brûlure du vent `[V]` (Gamer Escape, TheGamer, GuideStrats).
- Le boss a peu de vie : on peut le tuer sans s'occuper des zombis, ou frapper le tout en zone `[V]` (CGW, Gamer Escape, TheGamer, FFXIV Info).

La sirène :

- Vers mortel (*Deathly Verse*) : pose Chant de la sirène (*Siren Song*) sur un joueur au hasard ; s'il n'est pas ramené à toute sa vie avant la fin de l'effet, il attaque ses alliés (Confusion) pendant 8 secondes `[V]` (CGW, Gamer Escape, TheGamer, GuideStrats ; description du Status 370 `[O]`). Délai : 12 secondes (CGW ; FFXIV Info, version 2.1) ou 18 (GuideStrats) `[?]` ; le patch 2.2 a réduit la durée des effets de la sirène. D'anciens guides conseillent au tank de garder ses défenses pour le cas où le soigneur est touché `[R]` (FFXIV Info et GameSkinny, version 2.1 : repris comme conseil daté).
- Chant de l'agonie (*Song of Torment*) : Saignement sur le tank, que Guérison retire `[V]` (CGW, TheGamer, GuideStrats).
- Marins envoûtés (*Zombie Storm Private*) : ils courent et frappent ; Rossée, une courte ligne devant eux `[V]` (TheGamer, GuideStrats). Soldats envoûtés (*Zombie Storm Sergeant*) : ils rampent vers un joueur ; s'ils le touchent, Affres de la mort : il ne peut plus ni bouger ni agir tant que le soldat vit `[V]` (CGW, Gamer Escape, GuideStrats, TheGamer). Tuer les soldats d'abord, en gardant ses distances `[V]` (Gamer Escape, GuideStrats, FFXIV Info). Le tank ramasse les marins et fait courir les soldats derrière lui `[R]` (CGW). Trois à la fois d'après GuideStrats `[R]`.
- La sirène disparaît, puis reparaît soit au centre, soit au bord `[V]` (CGW, Gamer Escape, TheGamer, GuideStrats). Au centre : Cadence mortelle (*Deathly Cadenza*), un anneau qui couvre toute la salle sauf le centre et pose Chant de la sirène ; l'abri est le centre, contre elle (le cercle de grilles de métal, CGW) `[V]`. Au bord : Ruée féroce (*Feral Lunge*), une charge en ligne droite qui traverse le centre ; s'écarter de sa trajectoire `[V]`. Conseil : aller au centre dès qu'elle disparaît, puis regarder où elle reparaît `[V]` (Gamer Escape, TheGamer). CGW ajoute qu'on peut interrompre Cadence mortelle `[R]`.
- Voix ensorcelante (*Lunatic Voice*) : à partir de la moitié de sa vie environ ; pose Immunité réduite à tout le groupe (soins reçus réduits) ; l'incantation peut être interrompue et Guérison retire l'effet `[V]` (CGW, GuideStrats, FFXIV Info ; description du Status 323 `[O]`). GuideStrats cite Interjection (tanks) et Écorche-tête (DPS à distance physiques) `[R]`.
- La tenir près du centre de la salle `[V]` (CGW, GameSkinny).

## phare-brutal

Le Phare de Sirius (brutal), mission 40 : niveau 60, IL 170, 4 joueurs `[O]` (cache du jeu) ; ajouté au patch 3.1 (Heavensward) `[V]` (CGW, Gamer Escape, TheGamer) ; pas de Renforts `[O]`. Autre donjon que le normal : autres cartes, autres boss `[O]`.

Déblocage :

- Quête « L'appel du phare », donnée par Trachraet à Limsa Lominsa - Le Tillac, vers 12.7, 12.8 `[V]` (CGW, TheGamer, GuideStrats ; la fiche prend PNJ et coordonnées dans les données du jeu).
- La quête 66745 est donnée par Diamanda d'après GuideStrats `[R]` (non vérifié dans les données : la fiche ne nomme pas son PNJ).
- Prérequis : la quête d'épopée « Les yeux rivés au ciel » (fin de l'épopée de Heavensward 3.0) et les quêtes « Le chant des naufrages » puis « Une lumière pour le phare », cette dernière demandant d'avoir terminé le donjon normal `[V]` (cache du jeu, TheGamer, GuideStrats).
- Étape suivante : parler à une officier du Maelstrom (*storm flyer*). À l'embarcadère des aéronefs de Limsa Lominsa (*airship landing*) pour CGW (étapes de la quête) ; en Noscea occidentale, vers 16.1, 30.3, pour GuideStrats, ce que CGW donne comme l'étape d'après le donjon : divergence `[?]`. La fiche dit seulement de parler à l'officier que la quête désigne.

Parcours (aucun trajet tracé : aucune source lue ne décrit le chemin sur les cinq cartes) :

- Objectifs du jeu, dans l'ordre : arriver au Réservoir d'éther, tuer le ghrah virtuose, arriver à la Deuxième tour, tuer Be Gu patriarche du 8e ordre, arriver à la Salle d'incubation SI-66, la sécuriser `[V]` (CGW, Gamer Escape). Le groupe descend le phare, du sommet vers les fondations `[R]` (CGW, texte de l'encyclopédie cité sur la page du donjon normal).
- Salles : le ghrah virtuose est placé au Réservoir d'éther (carte `s1d9/02`), Be Gu à la Deuxième tour (carte `s1d9/04`), Maman bombo à la Salle d'incubation SI-66 (carte `s1d9/05`), d'après les objectifs du jeu, Gamer Escape (« enter the Fuel Chamber to battle the Ghrah Luminary », « just before the Second Spire and 8th Order Patriarch Be Gu ») et les étiquettes des cartes. Centres et tailles lus à l'œil : placement à confirmer en jeu `[?]`.
- Des nuages jaunes de corruption flottent dans le donjon : s'en approcher blesse `[R]` (TheGamer). Dans le Compresseur d'éther, des rochers corrompus tombent du plafond et explosent ; on saute ensuite en contrebas pour entrer dans le Réservoir d'éther `[R]` (Gamer Escape).
- Deuxième partie : des bombos à retardement, qui s'autodétruisent en grande zone dès qu'on les cible `[R]` (TheGamer), et des bombocubateurs simplifiés qui en produisent sans fin : détruire les bombocubateurs d'abord `[V]` (Gamer Escape, TheGamer).
- Dernière salle avant le boss : bombocubateurs et ennemis s'en prennent aux parois du phare (*Pharos Wall*) ; si une paroi cède, d'autres ennemis arrivent (des rochers vivants, Gamer Escape) ; détruire les bombocubateurs, puis les ennemis qui frappent les parois `[V]` (Gamer Escape, TheGamer).

Le ghrah virtuose :

- Des oiseaux (piailleurs de Sirius) et des araignées, impossibles à cibler, se promènent au bord de la salle `[V]` (CGW, Gamer Escape, TheGamer, GuideStrats).
- Des corruptions (des orbes jaunes) apparaissent au bord et se lient à un joueur, marqué par Marquage (*Prey*) `[V]` (les quatre guides). Le lien passe à un oiseau ou à une araignée si le joueur s'en approche `[V]` (les quatre guides ; description du Status 420 `[O]`). L'incantation de l'orbe, Ciblage, dure 10 secondes `[O]`.
- Lien passé à un animal : la corruption prend sa forme, devient ciblable et a peu de vie ; la tuer `[V]` (CGW, Gamer Escape, TheGamer).
- Lien resté sur le joueur : Imitation éthéréenne le blesse lourdement, la corruption prend forme humaine et le boss gagne Bonus de dégâts `[V]` (Gamer Escape, TheGamer, GuideStrats).
- L'araignée corrompue laisse une flaque de poison en mourant `[V]` (CGW, Gamer Escape, TheGamer) : la tuer à l'écart `[R]` (CGW). TheGamer conseille donc de choisir un oiseau `[R]`. GuideStrats attribue la flaque à l'oiseau : divergence, la fiche suit les trois autres.
- Corruption en forme d'oiseau : Plongeon de damnation, une courte ligne devant elle `[R]` (Gamer Escape ; ligne de 6 sur 4 `[O]`). Forme humaine : un cône devant elle `[R]` (GuideStrats ; Gamer Escape : Lame vorpale).
- Lame vorpale (*Vorpal Blade*) : un cône devant le boss, sans marque au sol ; le tourner dos au groupe `[V]` (TheGamer, GuideStrats ; cône de portée 6 `[O]`).
- Lancette lumineuse (*Luminous Lancet*) : des cercles sous des joueurs (trois d'après Gamer Escape et GuideStrats, tous d'après TheGamer) ; en sortir `[V]`.

Be Gu patriarche du 8e ordre :

- Excavation (*Strip Mine*) : frappe toute la salle, d'autant plus fort qu'on est près du point d'impact ; s'en éloigner `[V]` (Gamer Escape, TheGamer, GuideStrats ; portée 50, 5 secondes `[O]`). Le point d'impact est au centre de la salle d'après TheGamer `[R]`.
- Le coup ouvre une brèche dans le sol (une valve d'éther pour TheGamer et GuideStrats, une fissure pour CGW et Gamer Escape) : il en sort des gelées corrompues tant qu'elle n'est pas scellée ; on la scelle en tuant une gelée posée dessus `[V]` (les quatre guides).
- Une gelée laissée en vie trop longtemps lance Corrupture, qui blesse lourdement tout le groupe `[V]` (TheGamer, GuideStrats).
- De temps en temps : deux chaudiéristes du 8e ordre et des moteurs alchimiques (violets, CGW) `[V]`. Les moteurs se lient au boss et lui donnent Bonus de dégâts et Riposte de foudre `[R]` (Gamer Escape) ; un joueur qui frappe alors le boss est étourdi `[V]` (TheGamer, GuideStrats). Tant qu'ils sont là, le boss enchaîne Boulon desserré (*Loose Screw*), une charge à travers la salle `[V]` (Gamer Escape, TheGamer, GuideStrats) ; vers des joueurs au hasard pour TheGamer, vers ceux qui le frappent pour GuideStrats : non tranché, la fiche dit seulement de sortir de sa trajectoire.
- Ordre : les moteurs d'abord `[V]` (CGW, TheGamer, GuideStrats) ; Gamer Escape dit les chaudiéristes d'abord : divergence, la fiche suit les trois autres. Ne pas frapper le boss pendant ce temps `[R]` (GuideStrats).
- Chaudiéristes : Courroux de Titan, un petit cercle sous un joueur au hasard `[V]` (Gamer Escape, TheGamer ; rayon 3, 3 secondes `[O]`).
- Fracturation (*Frack*) : une courte ligne devant lui, pour le tank `[V]` (Gamer Escape, TheGamer ; ligne de 5 sur 4 `[O]`). Battage (*Batter*) : une zone autour de lui, plus forte de près `[R]` (Gamer Escape seul ; cercle de rayon 6, 3 secondes `[O]`).

Maman bombo, puis Papa bombo :

- Maman bombo. Admonition ardente (*Scalding Scolding*) : un large cône devant elle, sans marque au sol ; la tourner dos au groupe `[V]` (TheGamer, GuideStrats ; Gamer Escape : un coup sur le tank ; cône de portée 8, sans incantation `[O]`). Sapement (*Sap*) : un grand cercle sous un joueur, lent à partir `[V]` (Gamer Escape, TheGamer, GuideStrats ; rayon 8, 5 secondes `[O]`).
- Bombordement (*Bombshell Drop*) : des bombos irascibles et des bombos magma apparaissent au bord de la salle `[V]` (CGW, Gamer Escape, TheGamer, GuideStrats). Le bombo irascible grossit, puis explose sur tout le groupe (Grosse explosion) : le tuer en premier `[V]` (les quatre guides). Le bombo magma passe après `[V]` (Gamer Escape, TheGamer, GuideStrats) : il frappe puis explose en petit cercle `[R]` (Gamer Escape) et lance Feu (*Fire*) sur un joueur `[R]` (TheGamer). Un irascible et deux magma à la fois d'après GuideStrats `[R]`.
- À la fin de sa vie, Maman bombo incante Grosse explosion (*Big Burst*), très forte sur toute la salle `[V]` (Gamer Escape, GuideStrats ; 10 secondes d'incantation `[O]`) ; la tuer pendant l'incantation n'empêche pas l'explosion, qui est seulement moins forte `[R]` (Gamer Escape seul). Puis plusieurs bombos irascibles et magma à tuer (trois de chaque pour Gamer Escape et GuideStrats, quatre irascibles pour TheGamer) `[V]`, puis Papa bombo arrive.
- Papa bombo ouvre par Terre brûlée (*Scorched Earth*) : toute la salle, dégâts faibles `[R]` (Gamer Escape) ; elle repousse les joueurs vers le bas de la salle `[R]` (TheGamer). Il garde Admonition ardente et Sapement `[R]` (TheGamer).
- Flamme bleue (*Blue Flame*) : toute la salle, et un effet qui s'accumule et rend le feu de plus en plus douloureux : le combat ne doit pas traîner `[V]` (Gamer Escape, TheGamer, GuideStrats).
- Grosse explosion de Papa bombo : toute la salle, puis un bombo irascible et un bombo remède (bleu), relié à lui, qui flotte vers lui `[V]` (les quatre guides). Si le remède atteint l'irascible : explosion sur tout le groupe, sans doute fatale `[V]` (TheGamer, GuideStrats). Frapper le remède le repousse `[V]` (CGW, Gamer Escape, GuideStrats). Tuer l'irascible : le remède meurt avec lui `[R]` (Gamer Escape). Un guide confie au soigneur le soin de repousser le remède pendant que les DPS tuent l'irascible `[R]` (Gamer Escape). TheGamer dit de détruire les remèdes : divergence, la fiche suit les trois autres. Plus tard, plusieurs paires à la fois `[V]` (Gamer Escape, TheGamer).
