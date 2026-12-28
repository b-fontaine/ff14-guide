# Sources — lot « systèmes C » (donjons, défis, roulettes, raids, donjons sans fond, carnets hebdomadaires, chasse, aléas, cartes aux trésors)

Compilé le 2026-12-06, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Les listes et tableaux des notes sont générés à partir de ces deux familles de sources : Console Games Wiki (`[R]`) pour le fonctionnement et les récompenses, XIVAPI v2 (données du jeu, noms français officiels, `[O]`) pour les noms, niveaux, niveaux d'objet.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Dossier interne §4 (systèmes), §8 (donjons EW), §9 (déblocages EW) | sources/ffxiv-base-de-connaissances.md | 2026-12-06 | 7.58 | Tableaux de départ, coordonnées Pandæmonium et Myths of the Realm |
| CGW — Duty Roulette | https://ffxiv.consolegameswiki.com/wiki/Duty_Roulette | 2026-12-06 | 7.5x | Récompenses, reset 15:00 UTC, listes par roulette ; mentionne le patch 7.5 |
| CGW — Dungeon | https://ffxiv.consolegameswiki.com/wiki/Dungeon | 2026-12-06 | 7.5x | Tableaux par extension (IL, quête de déblocage, Renforts) |
| CGW — Trial | https://ffxiv.consolegameswiki.com/wiki/Trial | 2026-12-06 | 7.5x | Normal/brutal, extrêmes, irréels, quêtes de déblocage des extrêmes |
| CGW — Raid (page unique : raids à 8, sadique, fatal, alliance, chaotique) | https://ffxiv.consolegameswiki.com/wiki/Raid | 2026-12-06 | 7.5x | Butin hebdomadaire, IL, quêtes de départ |
| CGW — Crystal Tower, Shadow of Mhach, Return to Ivalice, YoRHa: Dark Apocalypse, Myths of the Realm, Echoes of Vana'diel, The Coils of Bahamut, The Arcadion | https://ffxiv.consolegameswiki.com/wiki/<page> | 2026-12-06 | 7.5x | Quêtes de départ et PNJ |
| CGW — Variant and Criterion Dungeons | https://ffxiv.consolegameswiki.com/wiki/Variant_and_Criterion_Dungeons | 2026-12-06 | 7.45+ | Déblocage chez Osmon, Vieille Sharlayan X:11.9 Y:13.3 |
| CGW — Deep Dungeon, Palace of the Dead, Heaven-on-High, Eureka Orthos, Pilgrim's Traverse | https://ffxiv.consolegameswiki.com/wiki/<page> | 2026-12-06 | 7.5x | Prérequis, récompenses par étage, changements 7.31 et 7.5 |
| CGW — Wondrous Tails | https://ffxiv.consolegameswiki.com/wiki/Wondrous_Tails | 2026-12-06 | 7.5x (page modifiée le 2026-11-03) | Sceaux, lignes, secondes chances, bonus 7.5 |
| CGW — Challenge Log | https://ffxiv.consolegameswiki.com/wiki/Challenge_Log | 2026-12-06 | 7.5x | Catégories, plafond environ 93 000-95 000 gils par semaine |
| CGW — Jumbo Cactpot, Fashion Report | https://ffxiv.consolegameswiki.com/wiki/Jumbo_Cactpot | 2026-12-06 | 7.5x | Horaires |
| CGW — The Hunt | https://ffxiv.consolegameswiki.com/wiki/The_Hunt | 2026-12-06 | 7.5x | Quêtes par extension, monnaies, rangs |
| CGW — FATE, Shared FATE, Bicolor Gemstone, Gemstone Trader | https://ffxiv.consolegameswiki.com/wiki/FATE | 2026-12-06 | 7.5x | Rangs partagés, gemmes, Twist of Fate |
| CGW — Timeworn Map (page Treasure Hunt identique) | https://ffxiv.consolegameswiki.com/wiki/Timeworn_Map | 2026-12-06 | 7.5x | Grades 1 à 18, portails |
| CGW — Duty Support, Trust | https://ffxiv.consolegameswiki.com/wiki/Duty_Support | 2026-12-06 | 7.5x | Fonctionnement des PNJ |
| CGW — Wandering Minstrel | https://ffxiv.consolegameswiki.com/wiki/Wandering_Minstrel | 2026-12-06 | non daté | Page peu précise sur les lieux |
| XIVAPI v2, feuille ContentFinderCondition (en, fr) | https://v2.xivapi.com/api/sheet/ContentFinderCondition | 2026-12-06 | version de données non relevée (contient le contenu 7.5x) | Noms FR officiels, niveau, IL min et IL de synchro |
| XIVAPI v2, feuille Quest (fr) | https://v2.xivapi.com/api/sheet/Quest | 2026-12-06 | idem | Noms FR de quêtes, PNJ, zone, genre de journal |
| XIVAPI v2, feuilles ContentRoulette, Addon, Item, DeepDungeonItem (fr) | https://v2.xivapi.com/api/sheet/<feuille> | 2026-12-06 | idem | Noms FR des roulettes, vocabulaire de l'interface, objets, poteries |

Pour les donjons sans fond, les notes de mise à jour du Lodestone FR ont été lues le 2026-12-28 (voir la section `donjons-sans-fond`). Illisible ou non lu pour le reste du lot : Guide de jeu FR du Lodestone et Base de données d'Éorzéa FR (non consultés, remplacés par XIVAPI) ; Icy Veins (non tenté). Les coordonnées de nombreux PNJ de départ de raids ne sont pas lues (XIVAPI ne les donne pas dans cette requête).

## donjons

- Un donjon : 4 joueurs (1 tank, 1 soigneur, 2 DPS), synchronisation de niveau vers le bas, synchronisation d'IL sur certains `[R]` (CGW Dungeon). Au plus 100 entrées par jour `[R]` (CGW).
- Depuis la 6.0, les monstres ordinaires ne donnent plus d'expérience : elle est versée à la mort des boss `[R]`. Dans un donjon de montée en niveau, le coffre de fin donne une pièce d'équipement utilisable que le joueur n'a pas encore `[R]`.
- Renforts (*Duty Support*) : tous les donjons d'épopée, les donjons optionnels de la roulette « gain de niveaux » (retravaillés de 7.1 à 7.5) et les défis d'épopée à 4 `[R]`. Adjuration (*Trust*) : donjons d'épopée de niveau 71 et plus, depuis Shadowbringers `[R]`. Le fonctionnement exige 1 tank, 1 soigneur, 2 DPS, pas de groupe avec d'autres joueurs, pas de désynchronisation ; l'IL moyen requis doit être atteint `[R]`. En Evercold, les groupes incomplets pourront compléter avec des PNJ `[R]` (annonce, non en jeu).
- Mode exploration (*Explorer Mode*) : revisiter un donjon terminé `[O]` (Addon FR).
- Variantes (« Donjons à embranchements ») et Criterion (« Donjons alternatifs ») : lancés au patch 6.25, interface « V&C Dungeon Finder » ; déblocage chez Osmon, Vieille Sharlayan X:11.9 Y:13.3, après Endwalker et la quête « Requêtes extraordinaires » `[R]` `[O]`.
- Vocabulaire FR de l'interface `[O]` (Addon) : Outil de mission (*Duty Finder*), Recherche d'équipe (*Party Finder*), Outil de raid (*Raid Finder*), Renforts (*Duty Support*), Adjuration (*Trust*), « Sans restriction » (*Unrestricted Party*), « Participer sans le pouvoir de l'Écho » (*Silence Echo*), Mode exploration, Synchro / Niveau synchronisé.
- Tableaux de donjons : généré depuis CGW Dungeon (quête de déblocage, Renforts) et XIVAPI ContentFinderCondition (noms, niveau, IL). Classement « épopée » ou « optionnel » déduit du genre de journal de la quête de déblocage (XIVAPI Quest, champ JournalGenre) `[R]` : un genre de la trame principale (« Chroniques de… », « Récits de… », etc.) donne « épopée ». Les quêtes de patch du genre « Conte des quatre animaux sacrés » (Hells' Lid, The Swallow's Compass) sont classées optionnelles `[?]`.
- Étiquette : tank = gros pulls si le soigneur suit ; soigneur = faire des dégâts ; DPS = zone dès 3 cibles ; saluer en entrant et remercier en sortant `[R]` (dossier interne §8.5).
- Expert (7.5x) : Le Sillage brumeux (Mistwake, IL min 735) et Le Clyteum (The Clyteum, IL min 750) ; roulette « donjons supérieurs » : Alexandria, Tender Valley, The Strayborough Deadwalk, Yuweyawata Field Station, The Underkeep, The Meso Terminal `[R]` (CGW Duty Roulette). Composition « actuelle » à vérifier au patch 7.58 `[?]`.

## defis

- Défi normal et brutal : 4 joueurs jusqu'à Ifrit, Garuda, Titan et Ultima en ARR, ensuite 8 joueurs ; au-delà du niveau 50, plus de différence normal / brutal `[R]` (CGW Trial). Le défi normal se débloque par l'épopée de l'extension ; pas d'IL minimum hors niveau maximum `[R]`.
- Extrême : 8 joueurs (4 pour Chasse au Rathalos extrême), boss bien plus puissant, délai avant « enrage », récompenses : coffres d'arme, totems (1 à 2 par victoire, 10 totems = arme, 99 = monture), montures en butin rare (environ 5 % à la sortie, environ 20 % pour les 5 premiers extrêmes d'une extension après deux patchs majeurs) `[R]` (CGW Trial). Pas de limite hebdomadaire de butin sur les extrêmes récents `[R]`.
- Les « Ballades du ménestrel » (*Minstrel's Ballad*) sont les extrêmes de boss importants pour l'histoire ; leur nom FR dans l'outil de mission est « <nom du défi> (extrême) » `[O]` (XIVAPI : ex. « Le Cristal-mère (extrême) » pour The Minstrel's Ballad: Hydaelyn's Call).
- Irréel (*Unreal*) : défi ancien remis à l'échelle du niveau maximum, via le mini-jeu des « Faux Hollows » ; un seul irréel disponible à la fois (au 7.5x : Le domaine de Shinryu (irréel), IL 690) ; déblocage par la quête « Touchicoti, tournicoton » (Fantastic Mr. Faux) à Idyllée et par le défi normal `[R]` `[O]` ; pas de butin direct, un essai de Faux Hollows par semaine plus un « nouvel essai » `[R]`.
- Déblocage des extrêmes : par quêtes après le défi normal. SB : ménestrel errant, « Vers d'Orient » ; ShB : ménestrel itinérant, « Un ménestrel du premier monde » (+ « Un chef-d'œuvre de technologie » pour les armes) ; EW : ménestrel errant, « Vers sharlayanais » ; DT : ménestrel errant, « Un ménestrel au Tural » `[O]` (XIVAPI Quest) ; lieux : Kugane pour SB, Tuliyollal pour DT `[R]` (CGW Raid, colonne Unlock). Autres lieux non vérifiés `[?]`.
- Recherche d'équipe : sur les centres de données NA et EU, la plupart des joueurs montent les extrêmes en Recherche d'équipe plutôt qu'en Outil de mission `[R]`.
- Au niveau maximum, les défis sont groupés dans la roulette « défis ». Avec le niveau synchronisé, les anciens extrêmes se font souvent « sans restriction » (désynchronisés) `[R]`.
- Tableaux de défis : générés depuis XIVAPI ContentFinderCondition (noms FR, niveau, IL).

## roulettes

- Noms FR et niveau / IL minimum de registre `[O]` (XIVAPI ContentRoulette) : gain de niveaux (niv. 16), donjons avancés (niv. 50, IL 45), épopée (niv. 50, IL 42), opérations de guilde (niv. 10), expert (niv. 100, IL 750), défis (niv. 50, IL 90), donjons supérieurs (niv. 100, IL 720), mentor (niv. 100, IL 755), raids en alliance (niv. 50, IL 70), raids normaux (niv. 60, IL 170), Challenge quotidien : Front (niv. 30).
- Reset quotidien 15:00 UTC (soit 16 h ou 17 h à Paris selon l'heure d'été) `[V]` (CGW + dossier interne §4.1).
- Récompense quotidienne : XP (si sous le niveau maximum), gils, insignes de compagnie, mémoquartz au niveau maximum ; table du wiki (valeurs au niveau 90 pour gils et insignes) `[R]`. La première roulette de chaque type par jour donne le bonus quotidien ; un bonus « en demande » (rôle le plus nécessaire) se cumule et se reçoit à chaque roulette terminée `[R]`. Le rôle en demande est figé à l'inscription `[R]`.
- Agrégats éruptifs / versatiles inactifs (*Cracked Novacluster / Prismaticluster*) : seulement si le niveau est à moins de 10 niveaux du maximum `[R]` ; donnés par « gain de niveaux » et « raids en alliance » en bonus de rôle.
- Type de mémoquartz : change à chaque patch majeur pair (x.0, x.2, x.4) `[R]`.
- Gain de niveaux : donjon ou défi aléatoire, hors donjons à niveau maximum d'extension ; débloqué après Sastasha et L'Hypogée de Tam-Tara `[R]` (CGW).
- Raids en alliance : IL minimal = le plus élevé des IL requis des raids déverrouillés et accessibles au niveau du job (règle 7.0), pour éviter de forcer la Tour de Cristal `[R]`.
- Mentor : 1 joueur seul, exige le statut de mentor de combat, niveau 100 et IL 755 `[R]`.
- Frontline : roulette JcJ hors périmètre.

## raids

- Raids normaux à 8 : 3 paliers de 4 combats par extension, quêtes bleues débloquées après l'épopée de base ; les paliers se déverrouillent dans l'ordre ; inscription à l'Outil de mission selon l'IL `[R]` (CGW Raid).
- Butin de palier courant : un jeton d'équipement par combat et par semaine, plus une récompense de fin de palier par semaine ; levée des restrictions au patch majeur suivant ; arme : 7 récompenses de fin + 500 mémoquartz plafonnés (4 plus tard) `[R]`.
- Raids en alliance : 24 joueurs (3 groupes de 8), débloqués par des quêtes bleues après l'épopée, dans l'ordre ; un équipement et une pièce par semaine tant que le raid est courant ; la Tour de Cristal n'a pas de synchro d'IL `[R]`.
- Chaotique : 24 joueurs (3 groupes de 2 tanks, 2 soigneurs, 4 DPS), difficulté proche des premiers combats sadiques ; premier chaotique : La Tour de Ténèbres (chaotique), IL min 710, synchro 735, débloqué via le ménestrel errant à Tuliyollal ; sans désynchro avant 7.5 `[R]` ; peut se faire « sans restriction » depuis 7.5 `[R]`.
- Sadique (*Savage*) : même boss, mécaniques plus dures, limite de temps ; sort 1 à 2 semaines après le raid normal ; IL min supérieur de 15 à 25 ; hors périmètre occasionnel `[R]`. Fatal (*Ultimate*) : combat à 8 sans matchmaking, très difficile, 2 par extension sauf ShB ; débloqué après le 4e combat sadique du palier précédent chez le ménestrel errant `[R]`.
- Tableaux de raids : générés depuis XIVAPI ContentFinderCondition (noms FR, IL) et CGW (boss, quêtes). Quêtes de départ : noms et PNJ FR XIVAPI Quest `[O]`, coordonnées : Urianger X:6 Y:4 (Refuge des sables) `[R]` ; Outlandish Man (Mor Dhona X:21.8 Y:8.1) `[R]` ; Nemjiji (Vieille Sharlayan X:9.6 Y:11.9) `[R]` ; Fresh-faced Student (Vieille Sharlayan X:9.1 Y:11.5) `[V]` ; autres non lues `[?]`.

## donjons-sans-fond

Section revérifiée le 2026-12-28 contre les données du jeu (XIVAPI v2, `language=fr`) et les notes de mise à jour du Lodestone français. Tout ce qui porte `[O]` ci-dessous a été lu dans l'une de ces deux sources ; `[R]` = Console Games Wiki seul (lecture du 2026-12-06).

Sources officielles lues le 2026-12-28 :

| Source | URL |
|---|---|
| Note de mise à jour 3.35 (Palais des morts, sous-sols 1 à 50) | https://fr.finalfantasyxiv.com/lodestone/topics/detail/1c6dedd9894a880f5725df2ff866f5601b79482e/ |
| Note 3.45 (sous-sols 51 à 200) | https://fr.finalfantasyxiv.com/lodestone/topics/detail/0fd681037e905aeee8424c4e1a1d67dd82a11d5e/ |
| Note 4.35 (Pilier des Cieux) | https://fr.finalfantasyxiv.com/lodestone/topics/detail/7db35a4e48b2e79fcade72144a2009a5b4af698c/ |
| Note 6.35 (Eurêka Orthos) | https://fr.finalfantasyxiv.com/lodestone/topics/detail/054c322cc69a49ec9dda04478c1d4dd590a1fefb/ |
| Note 7.31 (substrats du Palais des morts) | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb102d022b73df242dc5f2b18aaa41d875f34302/ |
| Note 7.35 (Sanctuaire des pèlerins, Verset final) | https://fr.finalfantasyxiv.com/lodestone/topics/detail/87ee58e4fc4ec6a594e2496f03cb84b64ef4883d/ |
| Note 7.4 (types de mémoquartz, reconnexion) | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ |
| Note 7.5 (défaites non comptées) | https://fr.finalfantasyxiv.com/lodestone/topics/detail/08da97d52cca7f154f6fd1238a8744f9586bff0d/ |
| XIVAPI v2, feuille Quest, lignes 67092, 67923, 67093, 67924, 68667, 68668, 70199, 70200, 70201, 70941, 70942, 70943 | https://v2.xivapi.com/api/sheet/Quest/67092?language=fr |
| XIVAPI v2, feuilles ENpcResident, Level, Map, PlaceName, Item, DeepDungeon, ContentFinderCondition | https://v2.xivapi.com/api/sheet/DeepDungeon?language=fr |

Coordonnées : calculées depuis la feuille `Level` et arrondies au dixième le plus proche (convention de la base). Le Lodestone écrit souvent un dixième de moins (valeur tronquée) : chef enquêteur 25.2, 20.6 ; Kyusei 21.4, 9.2 ; Khatun 34.8, 19.2 ; Vanthau 29.9, 6.0 ; Nojiro Marujiro 12.0, 13.1 ; jeune fille 10.3, 10.7.

### Quêtes de déblocage `[O]`

| Donjon | Quête (FR / EN) | Niv. | PNJ, lieu, coordonnées | Quête préalable (feuille Quest) | Autre condition (Lodestone) | PNJ d'entrée |
|---|---|---|---|---|---|---|
| Palais des morts | Mystères souterrains dans la forêt / The House That Death Built | 17 | Nojiro Marujiro, Nouvelle Gridania X:12.1 Y:13.2 | Les révoltés de Clochecuivre (épopée, niv. 17) | aucune | chef enquêteur des vigiles sombres, Forêt du sud X:25.3 Y:20.7 |
| Pilier des Cieux | Le Pilier des Cieux / Knocking on Heaven's Door | 61 | Hamakaze, Mer de Rubis X:6.2 Y:11.8 | Isari, village libéré (épopée, niv. 63) | 50e sous-sol du Palais des morts | Kyusei, Onokoro, Mer de Rubis X:21.5 Y:9.3 |
| Eurêka Orthos | Le laboratoire secret / Delve into Myth | 81 | Koh Rabntah, Mor Dhona X:21.8 Y:8.2 | Arpenteur des finitudes (épopée, niv. 90) | 50e sous-sol du Palais des morts | Khatun, les Huit Sentinelles, Mor Dhona X:34.9 Y:19.3 |
| Sanctuaire des pèlerins | Pèlerinage de Lumière / Pilgrimage of Light | 91 | jeune fille aux yeux étincelants (bright-eyed child), Cristarium X:10.4 Y:10.8 | Arpenteur des finitudes (épopée, niv. 90) | 50e sous-sol du Palais des morts | Vanthau, Il Mheg X:30.0 Y:6.0 |

- La condition « 50e sous-sol du Palais des morts » n'est pas une quête préalable dans la feuille `Quest` (champ `PreviousQuest`) ; elle est écrite dans les notes 4.35, 6.35 et 7.35 `[O]`, et le script des trois quêtes porte un paramètre `REWARD_DD1_50F_COMP`.
- Toutes ces quêtes : catégorie « Combattants et mages (sauf jobs restreints) », genre de journal du nom du donjon, section « Missions spéciales » `[O]`.

### Quêtes de suite `[O]`

- Palais des morts : « Les profondeurs du labyrinthe souterrain » (What Lies Beneath, niv. 17, chef enquêteur des vigiles sombres ; après la quête de déblocage et le 50e sous-sol ; condition d'accès aux sous-sols 51 à 200, note 3.45). « La réunion de deux bagues » (The Nightmare's End, niv. 50, Balan, titre « Vigile sombre », Forêt du sud X:25.0 Y:20.6 ; après « Les noces funèbres de Tam-Tara » et le 50e sous-sol). « Repos éternel » (Dead but Not Gone, niv. 60, enquêteur des vigiles sombres, Forêt du sud X:25.0 Y:20.5 ; après « La réunion de deux bagues » et le 100e sous-sol). « Les noces funèbres de Tam-Tara » (Corpse Groom, niv. 50) a pour préalable « L'ultime passe d'armes ».
- Pilier des Cieux : « Aller plus haut » (On the Shoulders of Giants, niv. 61, Kyusei, Mer de Rubis X:21.5 Y:9.3 ; après « Le Pilier des Cieux » et le 30e étage) : départ au 21e étage au niveau 70, accès au-delà du 30e.
- Eurêka Orthos : « Une rage millénaire éteinte » (Rage Extinguished, niv. 81, Koh Rabntah, Mor Dhona X:34.8 Y:19.4 ; après « Le laboratoire secret » et le 30e sous-sol) : départ au 21e sous-sol au niveau 90, accès au-delà du 30e. « Le véritable sens d'Eurêka » (Orthos Unveiled, niv. 81 ; après la précédente et le 100e sous-sol).
- Sanctuaire des pèlerins : « Conte de fées » (Faerie Tale, niv. 91, Aenc Daen, Il Mheg X:29.9 Y:5.9 ; après « Pèlerinage de Lumière » et la zone 30) : départs aux zones 1, 21, 31, 51, 71, poignées de l'Aurore. « Un arbrisseau et sa branchette » (A Branch and Their Sapling, niv. 91, Aenc Daen ; après « Conte de fées » et la dernière zone) : Le Verset final (quantique).

### Règles `[O]`

- 1 à 4 joueurs, combattants et mages, aucun rôle imposé ; 60 minutes ; inscription auprès du PNJ d'entrée, en « équipe fixe » ou en « équipe formée par groupage » (toujours 4 membres).
- Niveau propre au donjon (1 à 60, 61 à 70, 81 à 90, 91 à 100) ; l'équipement extérieur ne compte pas ; il est remplacé par le « substrat d'arme magique » et le « substrat d'armure magique » (EN : aetherpool arm / armor ; variantes empyréenne, Orthos, de l'Aurore), améliorés par les coffres en argent, maximum +99 depuis la 3.45, sans usure ni symbiose, propres à chaque donjon, conservés si on efface la sauvegarde.
- Sauvegarde en sortant après le boss d'une série de 10 étages ; 2 emplacements (écrit dans la note 7.35) ; reprise avec le même job.
- Poteries magiques : partagées, 3 exemplaires de chaque sorte, perdues en passant à la série suivante en groupage. Coffres : or = poteries, argent = substrats, bronze = objets. Pierre de téléportation (étage suivant) et pierre de résurrection, activées en tuant les monstres. Eurêka Orthos : « magismobjets » et semi-clones (Unéi, Doga, chevalier Oignon). Pilier des Cieux : magilithes (Ifrit, Titan, Garuda, Odin). Sanctuaire : encens de genévrier, candélabres de l'Aurore, autels de résurrection, « zones » au lieu d'étages.
- Étages réservés aux équipes fixes avec sauvegarde sans défaite : à partir du 101e sous-sol (Palais des morts, 3.45), du 31e étage (Pilier des Cieux, 4.35), du 31e sous-sol (Eurêka Orthos, 6.35). Sanctuaire des pèlerins : groupage possible à partir de la zone 31, avec un degré de substrats minimal (zone 11 : 1 ; 21 : 3 ; 31 : 26 ; 41 : 43 ; 51 : 60 ; 61 : 81 ; 71 : 94).
- 7.31, Palais des morts : coffre en argent +1 → +5 au minimum, probabilité de réussite augmentée jusqu'au sous-sol 100, boss +1 → +10, degré plafonné jusqu'au sous-sol 50, « essence de survivant » au lieu de potions.
- 7.4 : types de mémoquartz des donjons sans fond modifiés ; 10 minutes pour se reconnecter si toute l'équipe est déconnectée.
- 7.5 : défaites non comptées jusqu'à l'étage 30 (Pilier des Cieux, Eurêka Orthos, Sanctuaire des pèlerins) et jusqu'à l'étage 100 (Palais des morts) ; le nombre de défaites n'est plus affiché.
- Le Verset final (the Final Verse, niv. 91, 1 à 4 joueurs, 90 minutes, après avoir atteint la zone 99) et Le Verset final (quantique) (niv. 100, 4 joueurs, 15 à 40 offrandes sacramentelles) : noms FR XIVAPI `ContentFinderCondition` et note 7.35.

### Récompenses

- `[O]` Noms français des objets (feuille `Item`) : Tesson de poterie gelmorraine (Gelmorran Potsherd), Tesson de poterie empyréenne (Empyrean Potsherd), Fragment de substrat magique Orthos (Orthos Aetherpool Fragment), Fragment de substrat magique de l'Aurore (Illumed Aetherpool Glass), Bréviaire de l'Aurore (Illumed Invocations), Poignée padjale (Aetherpool Grip), Poignée empyréenne, Poignée Orthos, Poignée de l'Aurore, Cimier de feu (Firecrest), Citrouille de verre (Glass Pumpkin).
- `[O]` Tesson gelmorrain au 50e et au 100e sous-sol, échange auprès de E-Una-Kotor, Forêt du sud X:25.1 Y:20.7 (3.45). Tessons empyréens à partir du 30e étage, « fournisseuse de la Confédération », Mer de Rubis (21.2, 9.3 selon le Lodestone ; non recalculé). Fragments Orthos à partir du 30e sous-sol, système de synthèse, Mor Dhona (34.9, 19.0 selon le Lodestone ; non recalculé). Fragments de l'Aurore aux zones 30, 50, 70, Ose Wyd, Il Mheg X:30.0 Y:6.0.
- `[O]` Poignées : substrats à +10 contre une poignée (−10 degrés) après la quête de suite (4.35, 6.35, 7.35) ; 3 poignées de l'Aurore contre une arme (7.35). Arme kinna : 100e sous-sol (3.45). Armes padjales : niveau d'équipement 60, niveau d'objet 235 (3.35).
- `[O]` Sanctuaire des pèlerins au niveau 100 (7.35) : zone 10 = 10 poétiques, 20 et 5 des deux mémoquartz du moment, 1 000 gils ; zone 20 = 20, 40, 10, 1 500 ; zone 30 et au-delà = 30, 60, 15, 2 000. Niveaux 91 à 99 : expérience, poétiques, gils. Le bonus d'arsenal est appliqué.
- `[R]` Noms actuels des mémoquartz versés (mathématiques, mnémoniques) ; montants actuels du Palais des morts (1 000 à 3 000 gils, 10 à 50 poétiques ; au niveau 100, 20 à 60 mathématiques et 5 à 30 mnémoniques) ; 200e sous-sol : Cimier de feu ou Citrouille de verre ; zone 100 : Bréviaire de l'Aurore ; mécanisme actuel de la poignée padjale (3 poignées contre une arme padjale).

### Non vérifié de source officielle (reste `[R]`)

- Lieux-dits des PNJ d'entrée : Moulin de la Carrière (Quarrymill) et Wolekdorf (noms FR `[O]` dans `PlaceName`, rattachement du PNJ au lieu-dit `[R]`). Onokoro et les Huit Sentinelles sont écrits dans le Lodestone.
- Burnel (Mor Dhona X:21.8 Y:8.2, PNJ et position `[O]`) comme raccourci vers les Huit Sentinelles.
- « Sous-sols 1 à 50 du Palais des morts faisables seul » depuis la 7.31 (déduction du wiki).
- Expérience par série (30 % d'un niveau, +10 % par série).
- Méthodes de montée de job (sous-sols 51 à 60, étages 21 à 30), impopularité d'Eurêka Orthos.
- Nature exacte du paramètre `REWARD_DD1_50F_COMP` (valeur 320) dans les scripts de quête.

## carnets-hebdomadaires

- Aventures imaginaires de Khloe (*Wondrous Tails*) : niv. 60, quête « Aventures imaginaires » (Keeping Up with the Aliapohs, 67928), Idyllée (Idyllshire) ; Khloe Aliapoh X:5.7 Y:6.1, PNJ de la quête : aventurier jovial (*Unctuous Adventurer*) X:7.0 Y:5.9 `[O]` `[R]`.
- Carnet de 16 objectifs, 9 sceaux obtenus au hasard, 1 sceau par objectif ; remise à jour chaque mardi (01:00 PDT = 08:00 UTC) ; le carnet se garde au plus 2 semaines `[R]`. Deux états : bas (niv. 1 à 60) et haut (niv. 1 à 100), débloqué après la dernière quête d'épopée de l'extension (au 7.2 : « Le sentier de l'aurore » (Dawntrail)) `[R]`.
- Récompenses (cumulatives) : 9 sceaux = demi-niveau d'XP garanti + 1 choix (pièce de platine allagoise, 500 mémoquartz poétiques, carte aux trésors en peau de gargantua) ; 1 ligne = carte MGP or, certificat de bronze de Khloe, 50 mnémoniques ; 2 lignes = carte MGP platine x2, certificat d'argent, 500 mathématiques ; 3 lignes = carte MGP platine x20, certificat d'or, 3 certificats d'argent `[R]` (les options marquées « haut niveau » seulement après déblocage de l'état haut).
- Secondes chances (« Coup de pouce », *Second Chance* `[O]`) : 1 point si un coéquipier découvre le contenu (jusqu'à 9) ; 2 points bonus pour un extrême de l'extension en cours depuis 7.5 ; Retry (1 point) et Shuffle (2 points, entre 3 et 7 sceaux) `[R]`.
- Carnet d'objectifs (*Challenge Log*, FR `[O]` Addon) : quête « Un carnet oublié » (Rising to the Challenge, niv. 15, I'tolwann, Limsa Lominsa X:11.4 Y:11) après « L'appel de la mer » (Call of the Sea) ; remise à zéro mardi 08:00 UTC ; gain total d'environ 93 000 à 95 000 gils par semaine `[R]`.
- Jumbo Cactpot : tirage le samedi, 19:00 GMT en Europe ; Rapport de mode (*Fashion Report*) : thème le mardi, notation à partir du vendredi ; Gold Saucer niv. 15 `[R]` (détails dans le lot Gold Saucer).

## chasse

- ARR : quêtes « Faire bonne chasse » (Maelstrom : Trachraet, Limsa Lominsa ; Deux Vipères : Scarlet, Gridania ; Immortels : Mimio Mio, Ul'dah), niv. 50, rang de sous-lieutenant à la grande compagnie ; récompense : insignes alliés `[O]` `[R]`.
- HW : « Faire bonne chasse à Ishgard » (Let the Clan Hunt Begin), niv. 53, Aytienne, Foundation ; puis « Cibles d'élite du Grand Nord » (Elite and Dangerous), niv. 60, Ardolain ; SB : « De la chasse… » (One-star Veteran Clan Hunt), niv. 61, Estrild, Kugane ; ShB : « Ouverture de la chasse chez les Kupo » (Nuts to You), niv. 70, Hume Lout, Cristarium ; EW : « Chasse académique » (The Hunt for Specimens), niv. 80, puis « La saison de l'élite » (Perfect Specimens), niv. 90, Northota, Vieille Sharlayan X:11.7 Y:13.2 ; DT : « La coopérative turalienne » (A New Dawn, a New Hunt), niv. 90, Tuliyollal ; « Chasser pour vivre, vivre pour la chasse » (The Hunt Goes On), niv. 100, Bol Ogaw `[O]` `[R]`.
- Contrats : trois niveaux quotidiens + un contrat d'élite (rang B) hebdomadaire ; tableaux dans chaque grande compagnie (ARR), Foundation (HW), Kugane / Rhalgr's Reach (SB), Cristarium / Eulmore (ShB), Vieille Sharlayan / Radz-at-Han (EW X:11.8 Y:13.2 et X:10.5 Y:7.3), Tuliyollal X:13.8 Y:13.6 (DT) `[R]`.
- Rangs : B (contrat hebdomadaire, 100 insignes de l'extension + 5 000 gils), A (apparaissent seuls toutes les 3,5 à 6 heures, 2 par zone), S (conditions spéciales), SS (après un S d'ShB et suivants, apparition aléatoire de sbires, à tuer en 5 minutes) `[R]`.
- Récompenses par kill (CGW, The Hunt) : A = 40 insignes (de l'extension) ; S = 100 insignes ; SS = 400 insignes `[R]`. Mémoquartz : en ARR à ShB, A = 30 poétiques et 10 mathématiques, S = 100 et 30 ; en DT, A = 30 poétiques, 20 mathématiques, 10 mnémoniques ; S = 100, 80, 30 ; SS = 200, 100, 50 `[R]`. Contrat d'élite (B) : 100 insignes + 5 000 gils par semaine `[R]`. Contrats quotidiens : 5 contrats par niveau ; total par jour : 15, 20 et 75 insignes pour les niveaux 1, 2, 3 (HW à DT, `[R]` CGW Centurio Seal / Sack of Nuts) ; ARR : 64 insignes pour 5 contrats `[R]`. Récompenses suivent l'inimitié du groupe `[R]`. Les insignes achètent de l'ancien équipement (armes, armures, accessoires autrefois vendus contre des mémoquartz d'anciens paliers) `[R]` ; catalogues précis non lus `[?]`.
- Trains de chasse : groupes organisés par serveurs Discord de centre de données ; un train de DT complet rapporterait 480 insignes, 360 poétiques et 120/240 mémoquartz `[R]`.
- Monnaies : insigne allié (ARR), insigne Centurio (HW, SB), insigne de chasse (« sac de noix », ShB et après) `[O]` ; vendeurs : Ardolain / Yolaine (Foundation), Billebaut (Rhalgr) et Satsuya (Kugane), Xylle (Cristarium) / Ilfroy (Eulmore), J'lakshai (Vieille Sharlayan) / Wilmetta (Radz-at-Han), Ryubool Ja (Tuliyollal X:13.9 Y:13.4) `[R]`.
- Montures de série d'achèvement : Centurio Tiger Horn (4.0), Triceratops Horn (5.0), Victor Whistle (6.0), Ullr Horn (7.0) `[R]`.

## aleas

- ALÉA (*FATE*) : événement dynamique ouvert à tous, récompenses XP, gils, insignes de compagnie (ARR à SB) ou gemmes bicolores (ShB et après) `[R]` `[O]` (nom FR « ALÉA »).
- Synchronisation : au-delà de 5 niveaux au-dessus du niveau conseillé, synchro obligatoire ; trop bas, pénalité de contribution `[R]`. Rang de l'aléa (bronze, argent, or) selon la contribution ; la gemme exige l'or `[R]`.
- Rangs partagés (*Shared FATE*) : par zone, compte les aléas terminés en or ; ShB et EW : rang 2 à 6, rang 3 à 60 ; DT : rang 2 à 6, rang 3 à 20, rang 4 à 40 `[R]`. Les marchands de gemmes vendent plus d'objets avec le rang ; les marchands de ville (Cristarium, Eulmore, Vieille Sharlayan, Radz-at-Han, Tuliyollal, Solution Neuf) s'ouvrent après le rang maximal dans les 6 zones `[R]`.
- Gemmes : 12 (ShB), 14 (EW), 16 (DT) par aléa en or ; gros aléas : jusqu'à 100 ; plafond 1 500 depuis 7.0 `[R]`. Marchands DT : Tepli (Urqopacha), Kunuhali (Kozama'uka), Rral Wuruq (Yak T'el), Mitepe (Shaaloani), Toashana (Heritage Found), Clerk PX-0029 (Mémoire vivante) `[R]`.
- Bonus : certains aléas (SB et après) +50 % d'XP, et depuis 7.0 +50 % de gemmes, pas d'insignes ; « Twist of Fate » : la Vierge solitaire (*Forlorn Maiden*) tuée donne +15 % XP / +25 % gemmes, puis +50 % au prochain ; *The Forlorn* : +250 % / +300 % `[R]`.
- Boss à grande échelle : conditions (météo ou chaînes d'aléas) ; exemples DT : « The Serpentlord Seethes » (Shaaloani, 100 gemmes), « Mascot Murder » (Mémoire vivante) `[R]`.
- Astuces : se mettre en groupe, rester dans la zone jusqu'à la fin, un tank active la posture et utilise ses attaques de zone, un soigneur arrose en soins de zone `[R]`.

## cartes-aux-tresors

- Chasse aux trésors (*Treasure Hunt*, FR `[O]` Addon) : quête « La joie de la chasse aux trésors » (Treasures and Tribulations), niv. 36, H'loonh, Noscea orientale X:21.1 Y:21.1 `[O]` `[R]`.
- Vieilles cartes (*Timeworn Maps*) trouvées en récoltant sur des points de niveau 40 ou plus ; une carte par récolte toutes les 18 heures ; pêcheur : « Casaquage » (*Snagging*) actif et touche faible, harponnage : « Ramassage sous-marin » (*Salvage*) `[R]` `[O]` (XIVAPI Action). Impossible aux points « vierges » et aux points de levée `[R]`.
- Déchiffrer (*Decipher*, FR « Déchiffrer » `[O]`) : transforme la carte en objet clé (une seule à la fois) ; on peut porter jusqu'à 3 exemplaires par type (1 clé + 1 inventaire + 1 sac de chocobo) `[R]`. Creuser (action « Excavation », *Dig*, `[O]`) dans la zone indiquée fait apparaître un coffre piégé ; les monstres gardiens sont à vaincre dans le temps imparti ; XP, gils, mémoquartz partagés entre les membres `[R]`.
- 18 grades : cuir (1, niv. 40), bouquetin (2, niv. 45), crapaud (3, niv. 50), sanglier (4), peiste (5), archéornis (6, niv. 55), wyverne (7, niv. 60), dragon (8), gagana (9, niv. 70), gazelle (10), smilodon (11, niv. 80), glaucus (12), gaja (13, niv. 90), kumbhira (14), ophiotauros (15, Elpis), loup argenté (16, niv. 100), br'aax (17), gargantua (18, Mémoire vivante) `[R]` ; noms FR des objets `[O]`.
- Portails : à partir de HW, la carte la plus haute de chaque extension peut ouvrir un portail vers un donjon au trésor (1 à 8 joueurs) : L'Aquapole (HW, dragon), Canaux perdus / Temple sacré d'Uznair et Canaux cachés (SB, gazelle ; carte spéciale garantie), Donjon hypogéen / Jardin secret du Lyhe Ghiah (ShB, zonure), Ludodrome (EW, kumbhira), Elpis Gymnasion (EW, ophiotauros), Cénote Ja Ja Gural (DT, br'aax), Coffre d'Oneiron (DT, gargantua) `[R]` `[O]` (noms FR XIVAPI).
- Cartes secrètes en cuir (*Unhidden Leather Map*, `[O]`) dans les coffres de grades 1 à 8 `[R]`.
- Prix et gains en gils sur le tableau des ventes : non relevés `[?]`.
