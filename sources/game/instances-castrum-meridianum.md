# Sources — fiche d'instance : Castrum Meridianum

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon a été refait au patch 6.1 (avril 2022) : il est passé de 8 à 4 joueurs, ses trois combats et sa progression ont été modifiés, et il s'est ouvert aux Renforts. Ce fichier ne décrit que cette version. Les guides d'avant 6.1 (8 joueurs, quatre boss, canons à charger) ne valent plus et ne sont pas repris. Aucun guide n'a été revérifié au patch 7.58.
Ce donjon est la fin de l'épopée de A Realm Reborn. Les pages lues portent des résumés de l'histoire et des dialogues : rien n'en est repris ici, ni dans la fiche. Seuls les noms des boss, des lieux et des attaques sont cités.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2026-12-31 | 6.1 (« Actualisé le 20 avril 2022 ») | Officiel : 8 → 4 joueurs, trois combats modifiés, progression « grandement ajustée », Renforts, mémoquartz, mission aléatoire |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/59c2b3b84fa/ | 2026-12-31 | « mise à jour 7.58 » | Composition, niveau, niveau d'objet, temps limite, boss final, récompenses ; ne donne pas la quête |
| CGW — Castrum Meridianum | https://ffxiv.consolegameswiki.com/wiki/Castrum_Meridianum (lu en texte brut, `action=raw`) | 2026-12-31 | 2.0 (infobox), texte des boss d'après 6.1 (la page renvoie à une vidéo « Updated for 6.1 » et décrit le donjon à 4) | Infobox, objectifs, ennemis, trois boss et leurs attaques, PNJ des Renforts |
| CGW — pages des boss et de la quête | `…/The_Black_Eft`, `…/Magitek_Vanguard_F-1`, `…/Livia_sas_Junius`, `…/Rock_the_Castrum` (`action=raw`) | 2026-12-31 | 2.0 (infobox) | Mêmes listes d'attaques que la page du donjon, sans coordonnées ; quête : donneur, lieu, étapes, « unlocks » |
| CGW — Patch 6.1 | https://ffxiv.consolegameswiki.com/wiki/Patch_6.1 (`action=raw`) | 2026-12-31 | 6.1 | « Castrum Meridianum converted to a 4-player dungeon » |
| Thonky — Castrum Meridianum, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/castrum-meridianum | 2026-12-31 | page non datée ; décrit la version à trois boss d'après 6.1 | Seul guide lu qui décrive le parcours en mots ; trois boss, indépendant de CGW (autre découpage, autres conseils) |
| Thonky — Rock the Castrum, Quest Guide | https://www.thonky.com/final-fantasy-xiv/quests/rock-the-castrum | 2026-12-31 | page non datée | Étapes de la quête de déblocage |
| IGGM — « How To Safely Complete Castrum Meridianum Dungeon With 3 Bosses » | https://www.iggm.com/news/ffxiv-how-to-safely-complete-castrum-meridianum-dungeon-with-3-bosses | 2026-12-31 | publié en janvier 2025 (après 6.1) | Site marchand, texte peu soigné : ne sert que d'appoint, jamais de seul appui d'un `[V]` |
| Gamer Escape — Castrum Meridianum | https://ffxiv.gamerescape.com/wiki/Castrum_Meridianum (`action=raw`) | 2026-12-31 | 2.0 (infobox à jour : 4 joueurs, Renforts) ; les sections des boss décrivent l'ancien donjon à 8 (quatre boss, canons) | Infobox seulement : composition, entrée, quête, scènes non passables |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, TerritoryType, Quest, Action, Status, BNpcName, EObjName, PlaceName, InstanceContentTextData, Map, MapMarker (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, formes et tailles des attaques, carte, repères, objectifs |
| XIVAPI v2, image de la carte | https://v2.xivapi.com/api/asset/map/w1d4/00 | 2026-12-31 | même version | La seule carte du donjon, 2048 × 2048 |
| Cache du jeu du dépôt : quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Quête 69409 et la quête de même nom 66672 |

Illisibles ou non lus : Final Fantasy Wiki (Fandom), pages « Castrum Meridianum » et « Castrum Meridianum (original) » (refus du serveur, 402 et 403) ; Icy Veins et TheGamer (pas de page trouvée pour ce donjon, 404 aux adresses essayées) ; MMOExp (page sans texte utile). Tentonhammer (« 3.0+ ») date d'avant 6.1 : non lu. La vidéo liée par CGW n'a pas été regardée.

## castrum-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Castrum Meridianum | Castrum Meridianum | ContentFinderCondition 15 |
| the Black Eft | faucheuse magitek type II | BNpcName 557 |
| magitek vanguard F-1 | avant-garde magitek d'assaut | BNpcName 2116 |
| Livia sas Junius | Livia sas Junius | BNpcName 2118 |
| magitek colossus | colosse magitek | BNpcName 297 |
| High-powered Magitek Ray | Rayon magitek surpuissant | Action 28773 (ligne longue de 60, large de 4, 5 s, sans marque au sol) |
| Request Assistance | Demande de renforts | Action 28774 (4 s) |
| Magitek Cannon | Canon magitek | Action 28775 (cercle de rayon 6, 3 s) |
| Photon Stream | Courant photonique | Action 28776 (une cible, immédiat) |
| Incendiary Support | Demande de bombardement | Action 29268 (lancement, 3 s) et 29269 (cercle de rayon 60, immédiat) |
| Thermobaric Strike | Demande de largage thermobarique | Action 28778 et 29357 (lancement, 4 s) |
| Thermobaric Charge | Charge thermobarique | Action 28779 (cercle de rayon 60, 7 s) et 29356 (cercle de rayon 40, 7 s) |
| Hypercharge | Hypercharge | Action 28780 (lancement, 4,1 s), 28781 (cercle de rayon 10, 5 s) et 28782 (anneau de rayon extérieur 30, 5 s) |
| Targeted Support | Demande de tir | Action 28783 (lancement, 4 s) et 28784 (cercle de rayon 5, 3 s) |
| Cermet Drill | Forage de cermet | Action 28785 (une cible, 5 s) |
| Overcharge | Surcharge | Action, plusieurs lignes de ce nom ; aucune dans le bloc de 6.1, celle du donjon n'est pas identifiée |
| Roundhouse | Crochet | Action 28786 (lancement, 4,4 s) et 29163 (cercle de rayon 10, 5 s) |
| Discharge | Mitraillage | Action 28787, 28790 et 28794 (cercles de rayon 8 ; 7 s, 4 s et 7,2 s) |
| Stunning Sweep | Balayette étourdissante | Action 28789 (lancement, 3,3 s) et 29164 (cercle de rayon 8, 4 s) |
| Infinite Reach | Lame infinie | Action 28791 (lancement, 4,9 s) et 28793 (ligne longue de 40, 7,2 s) |
| Angry Salamander | Colère de la salamandre | Action 28795 (lancement, 1,5 s) et 28797 (croix de rayon 20, 2,5 s) |
| Aglaea Climb | Flambée d'Aglaia | Action 28798 (une cible, 5 s) |
| Artificial Plasma | Plasma magitek | Action 29352 (cercle de rayon 40, 5 s) et 29353 (même cercle, immédiat) |
| Artificial Boost | Amplificateur magitek | Action 29354 (4 s) ; Status 1792 |
| Paralysis | Paralysie | Status 17 (« Une paralysie empêche parfois d'effectuer des actions. ») |
| disposal chute | vide-ordures | EObjName 2000597 |
| Northern Thanalan | Thanalan septentrional | PlaceName 46 |
| Parade Ground | Champ de parade | PlaceName 428 |
| Via Praetoria | Via praetoria | PlaceName 429 |
| Waste Disposal | Dépôt d'ordures | PlaceName 431 |
| Via Principalis | Via principalis | PlaceName 432 |
| Area V | Zone V | PlaceName 433 |
| Central Crossing | Carrefour central | PlaceName 434 |
| Arrive at the central crossing | Atteindre le carrefour central | InstanceContentTextData 33500 |
| Clear the central crossing | Franchir le carrefour central | InstanceContentTextData 33501 |
| Arrive at Area V | Atteindre la zone V | InstanceContentTextData 33502 |
| Clear Area V | Franchir la zone V | InstanceContentTextData 33503 |
| Arrive at the parade ground | Atteindre le champ de parade | InstanceContentTextData 33504 |
| Defeat Livia sas Junius | Vaincre Livia sas Junius | InstanceContentTextData 33505 |

Les blocs d'actions `[O]` : les lignes 28773 à 28798 de la feuille Action se suivent et portent les noms des attaques que CGW et Thonky attribuent aux trois boss d'après 6.1 ; s'y ajoutent 29163 et 29164 (Crochet, Balayette étourdissante), 29268 et 29269 (Demande de bombardement), 29352 à 29357 (Plasma magitek, Amplificateur magitek, Charge thermobarique, Demande de largage thermobarique). Rien dans les données lues ne rattache une action à un boss : c'est la suite des lignes et la concordance des noms qui font penser que ces blocs sont ceux de la refonte de 6.1 (interprétation). Les formes et tailles ci-dessus en viennent (`CastType` : 1 = une cible, 2 = cercle, 10 = anneau, 11 = croix, 12 = ligne ; `EffectRange`, `XAxisModifier`, `Cast100ms`, `Omen`). Le bloc contient aussi Courant photonique (28776) et Fortis (28777, 6 s), qu'aucun guide d'après 6.1 ne cite : non repris. Le rayon intérieur de l'anneau d'Hypercharge n'est pas dans les données lues.

Une seule mission porte ce nom `[O]` : la recherche de « Meridianum » dans ContentFinderCondition ne rend que la ligne 15 ; il n'existe pas d'autre difficulté. Elle pointe sur le territoire 1043 (`w1d4_re`), le territoire refait.

Quêtes `[O]` (XIVAPI et cache du jeu) :

- 69409 « Assaut sur Castrum Meridianum » (*Rock the Castrum*), épopée (genre 1), niveau 50, Thanalan septentrional, prérequis 69408 « Le moral des troupes » (*Hearts on Fire*) ; la quête suivante de l'épopée, 70058, l'a pour prérequis. Son champ `missions` est vide et `ouvre_mission` est nul : le lien avec le donjon vient des guides (ci-dessous).
- 66672, de même nom, genre 0, prérequis 66582 : l'ancienne ligne, remplacée (CGW, page de la quête : `id-gt = 69409`, et un message pour qui l'avait acceptée avant le patch 5.3). Non reprise.

Carte `[O]` (XIVAPI Map 47) : `w1d4/00`, SizeFactor 200, sans décalage ; c'est la seule carte de ce territoire, et celle que le jeu rattache à la mission. Une coordonnée du jeu *c* tombe à (c − 1) × 200 / 100 / 41 × 100 % de l'image, la formule de `tools/cartes.py` ; 1 % de l'image vaut donc environ 10 unités de distance du jeu, celles des rayons d'attaque (interprétation de la même formule).

Repères `[O]` (XIVAPI MapMarker 516, sept repères), en pixels puis en % de l'image :

| Repère | Pixels | % |
|---|---|---|
| Champ de parade | 823 × 955 | 40.2, 46.6 |
| Via praetoria | 1245 × 888 | 60.8, 43.4 |
| Praetorium | 701 × 980 | 34.2, 47.9 |
| Dépôt d'ordures | 1000 × 1440 | 48.8, 70.3 |
| Via principalis | 905 × 1349 | 44.2, 65.9 |
| Zone V | 1009 × 1068 | 49.3, 52.1 |
| Carrefour central | 1053 × 933 | 51.4, 45.6 |

## castrum-normal

Castrum Meridianum, mission 15 : donjon, niveau 50 (synchronisé au 50), niveau d'objet 42 (synchronisé à 60), 4 joueurs (1 tank, 1 soigneur, 2 DPS), 90 minutes `[O]` (XIVAPI ; Lodestone : « 1 à 4 joueurs (1 tank, 1 soigneur, 2 DPS) », « Niveau 50 », « Niveau d'objet moyen 42 ou plus », « Temps limite : 90 minutes »).

- Donjon de l'épopée `[V]` (quête du genre « épopée » dans les données ; CGW, `type = main scenario` ; Thonky : « Main Scenario Quest »).
- Depuis le patch 6.1 `[O]` (notes officielles) : « Le nombre de participants requis a été modifié : 1 à 8 joueurs → 1 à 4 joueurs », le déroulement des combats contre la faucheuse magitek type II, l'avant-garde magitek d'assaut et Livia sas Junius « a été modifié », « La progression à l'intérieur du donjon a été grandement ajustée », et Castrum Meridianum figure dans la liste des missions compatibles avec le système de renforts. Les notes ne détaillent pas les combats.
- Renforts : les équipes des instances de A Realm Reborn sont prédéfinies `[O]` (notes de 6.1). CGW donne les quatre PNJ (maraudeur, élémentaliste, occultiste, maître d'hast) `[R]`.
- Entrée dans le Thanalan septentrional (*Northern Thanalan*), 15.5, 16.8 `[V]` (CGW, infobox `entrance-coordinates` ; Gamer Escape, `ZoneConnection` 15.5-16.8).
- Déblocage : quête d'épopée *Rock the Castrum* (« Assaut sur Castrum Meridianum ») `[V]` (CGW `req-quest` et page de la quête, `unlocks = dg Castrum Meridianum` ; Thonky ; Gamer Escape `Unlock Quest`). Donnée par Edelstein dans le Thanalan septentrional, 20.8, 22.1 `[R]` (CGW ; Thonky : au *Ceruleum Processing Plant*, nom français non lu) ; la page du site prend le PNJ et ses coordonnées dans les données du jeu. Étapes `[V]` (CGW, Thonky) : parler à Raubahn, entrer dans le donjon, lui faire son rapport. Le donjon s'ouvre dans l'outil de mission et dans les Renforts après la discussion avec Raubahn `[V]` (Thonky ; CGW, journal de la quête : outil de mission ou Renforts, depuis le menu ou depuis l'entrée).
- Des scènes qu'on ne peut pas passer `[V]` (CGW : depuis le patch 4.2, « all cutscenes in these dungeons can no longer be skipped » ; Thonky : « unskippable cutscenes », le donjon prend un peu plus de temps que les autres ; Gamer Escape : « Cutscenes cannot be skipped »). Aucune source lue ne donne leur durée.
- Mission aléatoire « épopée » `[V]` (CGW et Gamer Escape : *Main Scenario* ; notes de 6.1 : la liste de cette mission aléatoire compte Castrum Meridianum, Le Praetorium et Porta Decumana).
- Récompense : 100 mémoquartz allagois poétiques `[O]` (Lodestone ; notes de 6.1 : 200 → 100).
- Trois boss, dans cet ordre : *the Black Eft* (faucheuse magitek type II), *Magitek Vanguard F-1* (avant-garde magitek d'assaut), Livia sas Junius `[V]` (CGW, Thonky, IGGM ; les notes de 6.1 nomment les trois ; le Lodestone ne liste que Livia sas Junius).

Parcours :

- Objectifs du jeu `[O]` : atteindre puis franchir le carrefour central ; atteindre puis franchir la zone V ; atteindre le champ de parade ; vaincre Livia sas Junius. Les trois boss se suivent dans cet ordre, et Thonky range le premier sous « Arrive at the Central Crossing », le deuxième sous « Arrive at Area V », le troisième sous « Arrive at the Parade Ground » `[R]`. La fiche en déduit : faucheuse au Carrefour central, avant-garde en Zone V, Livia au Champ de parade (interprétation, concordante avec les objectifs).
- Jusqu'au premier boss : vaincre les ennemis du chemin fait tomber les barrières `[R]` (Thonky : « Defeat the enemies in the path to lower the barriers in the way »).
- Après le premier boss : un vide-ordures (*Disposal Chute*), au sud-est de la zone du boss, mène à la suite ; il faut l'actionner `[R]` (Thonky : « Go to the Disposal Chute in the southeast of the boss area. Interact with it to proceed »). IGGM le dit « à l'est » : désaccord mineur. Le jeu a bien un objet « vide-ordures » `[O]` (EObjName) et un message d'instance qui en parle `[O]` (InstanceContentTextData 33508, 33509 : non cité, c'est un dialogue). Où il débouche : aucune source lue ne le dit. La carte porte un repère « Dépôt d'ordures » tout au sud : la fiche y fait arriver le vide-ordures `[?]`.
- Ensuite : monter l'escalier, aller vers le nord-ouest, vaincre les ennemis en évitant de grands cercles qui tombent au hasard `[R]` (Thonky : « go up the stairs and go northwest. Defeat the enemies while dodging the large circle attacks that hit random locations »). Un message d'instance prévient de bombardements `[O]` (InstanceContentTextData 33510). Puis vaincre les ennemis suivants fait tomber d'autres barrières `[R]` (Thonky).
- Après le deuxième boss : avancer, vaincre les ennemis qui apparaissent devant la porte, passer par l'ouverture, vaincre encore des ennemis, puis une scène qu'on ne peut pas passer précède le dernier boss `[R]` (Thonky).
- Tracé (interprétation de la carte ; aucun guide ne le décrit assez pour le dessiner) `[?]` :
  - Aucune source ne situe le point de départ. Le tracé de la fiche commence au repère « Via praetoria » du jeu (60.8 %, 43.4 %), dans le couloir qui arrive de l'est : ce n'est pas le point d'entrée réel, seulement le premier repère du jeu sur ce couloir. De là, il suit le couloir vers l'ouest et entre dans le Carrefour central par l'ouverture de son mur est (vers 53.2 %, 45.5 %).
  - Vide-ordures placé au coin sud-est de la salle du Carrefour central (52.2 %, 48.8 %), d'après Thonky ; aucune coordonnée.
  - Le long trait droit du tracé, du vide-ordures au repère « Dépôt d'ordures » (48.8 %, 70.3 %), est ce saut : on ne le parcourt pas à pied.
  - Du Dépôt d'ordures, le tracé sort par le sud de l'enclos, remonte par l'ouest en passant au repère « Via principalis » (44.2 %, 65.9 %), puis traverse la grande cour vers le nord-est jusqu'à la porte sud de la Zone V (49.2 %, 55.0 %). « Nord-ouest » chez Thonky ne correspond pas au début de ce tracé, qui part vers le sud-ouest avant de remonter : désaccord non résolu, la consigne de la fiche reprend le mot de Thonky et renvoie à la carte du jeu.
  - De la Zone V au Champ de parade, la carte ne montre pas de porte entre la Zone V et le bloc situé au nord-ouest : le tracé y passe quand même en ligne droite (coin nord-ouest de la Zone V), d'après « go through the opening » de Thonky, puis rejoint par l'ouest le goulot qui mène à la salle ronde.
- Salles des boss (aucune source lue ne donne de coordonnées pour un boss) `[?]`, placées d'après les repères du jeu et la forme des salles :
  - Faucheuse magitek type II : la salle rectangulaire qui porte le repère « Carrefour central » (x 49.1 à 53.3 %, bord ouest en biais, y 42.9 à 49.7 %). Recadrage centré en 51.6, 46.3, côté 9. Le libellé « Central Crossing » de la carte s'étend aussi sur la grande salle voisine, à l'ouest : le repère du jeu est l'ancre du libellé, pas forcément le centre de la salle du boss.
  - Avant-garde magitek d'assaut : l'enclos presque carré qui porte le repère « Zone V » (x 46.6 à 51.0 %, y 51.3 à 55.0 %). Une arène à coins concorde avec « a random corner of the arena » (CGW). Recadrage centré en 48.8, 53.1, côté 8.
  - Livia sas Junius : la salle ronde qui porte le repère « Champ de parade » (centre 40.3 %, 46.6 %, rayon 2.1 % environ). Une arène ronde concorde avec « the border of the arena » et « the edge » (CGW, Thonky). Recadrage centré en 40.3, 46.6, côté 8.
  - La place du boss dans sa salle (au centre, dans les schémas) ne vient d'aucune source, sauf quand un guide dit que le boss se replace au centre (Hypercharge, Crochet).

Faucheuse magitek type II (*the Black Eft*) :

- Rayon magitek surpuissant (*High-powered Magitek Ray*) : une ligne droite devant elle, gros dégâts, sans marque au sol `[V]` (CGW : « An untelegraphed line attack that deals heavy damage to all players directly in front of the boss » ; Thonky : ne pas être devant elle ; XIVAPI : ligne, 5 s, pas de marque). Elle brille pendant qu'elle le prépare `[R]` (Thonky : « begins to glow brightly while casting » ; IGGM : elle charge son canon avant). « Tenir le boss dos au groupe », « attirer sur soi les ennemis qui s'ajoutent », « surveiller le tank » et « ne pas entrer dans le cercle d'un autre », dans les consignes, sont des conseils généraux de la fiche, annoncés par « comme toujours ».
- Demande de bombardement (*Incendiary Support*) : plusieurs coups de suite sur tout le groupe, inévitables `[V]` (CGW : « 3 hits of moderate raidwide damage » ; Thonky : « damages all players » ; XIVAPI : cercle de rayon 60). Trois coups pour CGW, quatre pour IGGM : désaccord, la fiche écrit « plusieurs ».
- Demande de renforts (*Request Assistance*) : fait venir d'autres soldats impériaux `[V]` (CGW ; Thonky, qui conseille les attaques de zone pour s'en défaire vite). Des colosses magitek aussi, d'après IGGM seul `[?]` ; CGW liste le colosse magitek parmi les ennemis du donjon, sans dire où.
- Canon magitek (*Magitek Cannon*) : un grand cercle sur un joueur au hasard, gros dégâts pour tous ceux qu'il touche `[V]` (CGW ; Thonky ; XIVAPI : cercle de rayon 6, 3 s, avec marque au sol). En sortir : IGGM, et déduction de la marque au sol.

Avant-garde magitek d'assaut (*Magitek Vanguard F-1*) :

- Forage de cermet (*Cermet Drill*) : un gros coup sur le tank `[V]` (CGW : « Tankbuster » ; Thonky : « a high-damage attack on the player highest on the enmity list » ; XIVAPI : une cible, 5 s).
- Surcharge (*Overcharge*) : un cône devant elle `[V]` (CGW, Thonky), gros dégâts et Paralysie (*Paralysis*) `[R]` (CGW ; IGGM).
- Demande de largage thermobarique (*Thermobaric Strike*) : une marque apparaît dans un coin de l'arène ; plus on en est loin, moins on prend de dégâts : aller dans le coin opposé `[V]` (CGW : « Places a flare in a random corner of the arena. Players should move to the other corner » ; Thonky : « a proximity indicator in a corner », « Move to the opposite corner »). L'explosion s'appelle Charge thermobarique (*Thermobaric Charge*) dans les données `[O]` (cercle de rayon 60, 7 s) : rapprochement fait d'après la suite des lignes, les guides ne citent que le premier nom.
- Hypercharge : le boss se replace au centre, puis un cercle autour de lui et un anneau plus loin éclatent ensemble ; seul un mince anneau entre les deux est sûr `[V]` (CGW : « reposition at the center of the arena and fire a donut AoE and circle AoE, leaving only a small donut as a safe spot » ; Thonky : « the only safe area is a small ring around the boss » ; XIVAPI : cercle de rayon 10 et anneau, 5 s).
- Demande de tir (*Targeted Support*) : un cercle sous chaque joueur, dont il faut sortir `[V]` (CGW : « Drops an AoE on all players that must be avoided by moving out of it » ; Thonky ; XIVAPI : cercle de rayon 5, 3 s).
- IGGM : ce boss n'a pas d'ennemis secondaires `[?]`. Non repris.

Livia sas Junius :

- Flambée d'Aglaia (*Aglaea Climb*) : un gros coup sur le tank `[V]` (CGW : « Tankbuster » ; Thonky ; XIVAPI : une cible, 5 s).
- Plasma magitek (*Artificial Plasma*) : dégâts inévitables sur tout le groupe `[V]` (CGW : « Unavoidable raidwide damage that must be healed through » ; Thonky ; XIVAPI : cercle de rayon 40).
- Crochet (*Roundhouse*) : elle se replace au centre, lance un grand cercle autour d'elle, puis des cercles tout autour du bord de l'arène éclatent un moment après : s'écarter du centre, puis y revenir dès que le premier cercle a éclaté `[V]` (CGW : « a circle AoE followed by 8 AoEs on the border of the arena. Avoid by moving out then moving in » ; Thonky, même consigne ; XIVAPI : cercle de rayon 10, 5 s, puis Mitraillage, cercles de rayon 8, 7 s). Huit cercles au bord : CGW seul `[R]`. Les cercles du bord s'appellent Mitraillage (*Discharge*) `[R]` (IGGM ; nom présent dans le bloc d'actions `[O]`).
- Lame infinie (*Infinite Reach*) : une grande ligne qui traverse le centre de l'arène, puis six cercles sur ses côtés ; le tout quatre fois de suite, depuis des côtés différents, avant de finir par Colère de la salamandre. Il faut retenir l'ordre d'apparition pour les éviter dans l'ordre `[R]` (CGW seul pour le détail). Thonky, indépendant : beaucoup de marques en ligne et en cercle, qui peuvent se chevaucher ; se tenir sur les marques apparues en second, puis courir là où les premières viennent de disparaître `[R]`. L'essentiel (des lignes et des cercles qui se suivent, à éviter dans l'ordre où ils sont apparus) est recoupé `[V]` ; XIVAPI : ligne longue de 40, 7,2 s, et Mitraillage, cercle de rayon 8, 7,2 s.
- Colère de la salamandre (*Angry Salamander*) : depuis le centre, plusieurs lignes qui partent d'elle vers le bord `[V]` (CGW : « 8 line AoEs will go off in the middle of the arena » ; Thonky : « several line attack markers going outward from her » ; XIVAPI : croix de rayon 20, 2,5 s). Se placer entre deux lignes `[R]` (CGW).
- Demande de largage thermobarique (*Thermobaric Strike*) annonce l'un de ces deux enchaînements `[V]` (CGW, Thonky) :
  - Avec Balayette étourdissante (*Stunning Sweep*) : un cercle autour d'elle et, en même temps, six cercles au bord, qui laissent deux zones sûres sur deux bords opposés ; puis deux marques d'explosion apparaissent dans ces zones sûres : s'y abriter d'abord, puis en partir dès que les cercles ont éclaté `[R]` (CGW). Thonky, indépendant : deux marques ; trouver une place sûre entre les cercles, puis gagner le bord ouest ou le bord est pour être le plus loin possible des marques `[R]`. IGGM va dans le même sens (se tenir près d'une des deux marques, puis filer vers un coin sans marque). L'essentiel (s'abriter des cercles, puis s'éloigner des deux marques) est recoupé `[V]`. Que les marques soient au nord et au sud se déduit de « west or east edge » (Thonky) `[?]`. Balayette étourdissante inflige Paralysie : IGGM seul `[?]`, non repris. XIVAPI : cercle de rayon 8, 4 s ; Mitraillage, 4 s ; Charge thermobarique, cercle de rayon 40, 7 s.
  - Avec Colère de la salamandre : les lignes au centre, puis quatre marques d'explosion au bord : se placer entre deux lignes, puis revenir au centre, le plus loin possible des quatre marques `[V]` (CGW : « followed by four flare markers on the edge. Players must move in between two of the line AoEs and move back into the center » ; Thonky : « move to the center of the area so you are as far away from the four proximity indicators as possible »).
- La fin : quand il lui reste peu de vie (18 % d'après CGW seul `[R]`), elle se replace au centre et lance Amplificateur magitek (*Artificial Boost*), qui augmente sa défense, puis répète Plasma magitek jusqu'à la fin ; il faut la finir vite `[V]` (CGW : « increasing her defenses », « She will continue to spam Artificial Plasma until her defeat » ; Thonky : « increases her defense », « repeatedly attack with Artificial Plasma », « Do as much damage as you can, as quickly as you can »). Ce Plasma frappe quatre fois de suite : CGW seul `[R]`. Le texte du jeu pour l'effet Amplificateur magitek parle d'une puissance augmentée, pas de défense `[O]` (Status 1792) : la fiche s'en tient à ce que disent les deux guides.
- Les schémas sont indicatifs : la place des cercles au bord, l'orientation des lignes, le nombre et la place des marques d'explosion ne viennent d'aucune source au-delà de ce qui est cité ci-dessus.
