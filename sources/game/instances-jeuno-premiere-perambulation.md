# Sources — fiche d'instance : Jeuno - La première perambulation

SPOILER : ce fichier nomme le dernier boss. La note ne le nomme pas et la fiche le marque `revelateur`.

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le raid date du patch 7.1 (novembre 2024). Quatre guides principaux : le Console Games Wiki (CGW), Icy Veins, Gamer Escape (GE) et Game8 (en japonais). Trois guides de presse, plus courts, servent d'appui : The Nerd Stash, Sportskeeda, Backdash. Rien n'a été vérifié en jeu.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — base de données, page de la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/1318e475557/ | 2027-01-01 | 7.58 | Officiel : conditions, liste des boss et du butin |
| Lodestone FR — notes de la mise à jour 7.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/6d522ecb4153f567f7d5f7a80891d8be0e407b0c/ | 2027-01-01 | 7.1 | Officiel : ajout du raid, quête, composition, butin |
| Lodestone FR — notes 7.11 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/02ef5c613d24a0f5e64e9b7749033894879480c1/ | 2027-01-01 | 7.11 | Officiel : deux corrections d'affichage |
| Lodestone FR — notes 7.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/368fe4ca93995b762cc2d654536c86c20f5e3a36/ | 2027-01-01 | 7.2 | Officiel : limites hebdomadaires levées, mission aléatoire |
| Lodestone FR — notes 7.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/38e630fc438d4d506464fc8b043e22b06a7dc839/ | 2027-01-01 | 7.3 | Officiel : récompense retirée, condition du raid suivant |
| Lodestone FR — notes 7.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/08da97d52cca7f154f6fd1238a8744f9586bff0d/ | 2027-01-01 | 7.5 | Officiel : condition du troisième raid |
| Lodestone FR — notes 7.15 à 7.18, 7.21, 7.25, 7.31 à 7.58 | liste : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 7.15 à 7.58 | Officiel : cherchées sur « Jeuno » ; voir `jeuno-patchs` |
| CGW — Jeuno: The First Walk | https://ffxiv.consolegameswiki.com/wiki/Jeuno:_The_First_Walk (texte brut, `action=raw`) | 2027-01-01 | page actuelle | Tous les combats, objectifs, récompenses |
| Icy Veins — Jeuno: The First Walk Alliance Raid Guide | https://www.icy-veins.com/ffxiv/jeuno-the-first-walk-alliance-raid-guide | 2027-01-01 | 15 novembre 2024 (7.1) | Tous les boss |
| Gamer Escape — FFXIV Dawntrail Guide | https://gamerescape.com/2024/11/18/ffxiv-dawntrail-guide-jeuno-the-first-walk/ | 2027-01-01 | 18 novembre 2024 (7.1) | Tous les combats et les groupes d'ennemis, dans l'ordre |
| Game8 — ジュノの攻略・解放 | https://game8.jp/ff14/653251 | 2027-01-01 | en-tête 7.55 | En japonais : tous les boss |
| The Nerd Stash — Raid Guide for FFXIV 7.1 | https://thenerdstash.com/jeuno-the-first-walk-raid-guide-for-ffxiv-7-1/ | 2027-01-01 | 12 novembre 2024 (7.1) | Écrit le jour de la sortie, quelques erreurs |
| Sportskeeda — Alliance Raid guide | https://sportskeeda.com/mmo/final-fantasy-xiv-jeuno-the-first-walk-alliance-raid-guide | 2027-01-01 | 21 novembre 2024 (7.1) | Tableaux d'attaques |
| Backdash — Alliance Raid guide | https://thebackdash.com/?p=18613 | 2027-01-01 | 18 novembre 2024 (7.1) | Tableaux d'attaques, proche de Sportskeeda |
| LepreStore, EpicCarry | https://leprestore.com/guides/ffxiv/ffxiv-jeuno-the-first-walk-guide/ ; https://epiccarry.com/blogs/ffxiv-echoes-of-vanadiel-jeuno-the-first-walk-raid-guide/ | 2027-01-01 | 2026 | Résumés qui s'appuient sur le CGW : non comptés comme recoupement |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, Map, MapMarker, Quest, BNpcName, Action, Status (fr, en) | https://v2.xivapi.com/api/ | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français, objectifs, cartes, formes des attaques |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/z6r1/01 à `/06` | 2027-01-01 | même version | Six cartes, 2048 × 2048 |

Destructoid refuse la lecture automatique (403). Aucun guide français trouvé. Les vidéos n'ont pas été regardées.

## jeuno-noms

Noms officiels lus dans XIVAPI v2 `[O]`. Les ennemis de cette série gardent leur nom anglais en français.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Jeuno: The First Walk | Jeuno - La première perambulation | ContentFinderCondition 1015 |
| An Otherworldly Encounter / Dawntrail | À la croisée des mondes / Le sentier de l'aurore | Quest 70769, 70495 |
| It All Began with a Stone / That World Was Called Vana'diel / Jeuno | Tout commença avec une pierre / Vana'diel, l'autre monde / Jeuno | Quest 70770, 70771, 70772 |
| Prishe of the Distant Chains | identique | BNpcName 13351 |
| Fafnir the Forgotten | Fafnir | BNpcName 13662 |
| Ark Angel MR, EV, HM, GK, TT | identiques | BNpcName 13643, 13644, 13640 et 13645, 13641, 13642 |
| Shadow Lord (SPOILER) / Lordly Shadow | identiques | BNpcName 13653, 13654 |
| Ark Shield / Darter / Despot / Aquarius | identiques | BNpcName 13719, 13665, 13608, 13605 |
| Goblin Replica / Elder Goobbue / Sprinkler / Groundskeeper | identiques | BNpcName 13597, 13603, 13606, 13607 |
| Seismostomp / Scoop / Hundred Fists | Séismartèlement / Rouste verticale / Cent poings | Action 41652 (rayon 5), 41663 (120°), 40648 |
| Mysterious Light / Isle Drop / Scrapline Storm / Panzerfaust | Éclat mystérieux / Île plongeante / Typhon de lariats / Panzerfaust | Action 41667, 41670 (rayon 6), 40650 (attraction), 41698 |
| Knuckle Sandwich / Brittle Impact | Bourre-pif / Atterrissage rapide | Action 40939, 40940, 40941 (rayons 9, 18, 27), 40942 à 40944 (anneaux) |
| Nullifying Dropkick | Super coup de pied pulvérisant | Action 40945 (rayon 6) |
| Banish Storm / Banish / Holy | Tempête bannissante / Bannissement / Miracle | Action 40946, 40947 (rayon 6), 40963 (rayon 6) |
| Crystalline Thorns / Auroral Uppercut | Épines adamantines / Uppercut auroral | Action 40948, 40950 à 40952 |
| Banishga / Flames of Hatred | OmniBannissement / Haine de feu | Action 40935, 40809 |
| Banishga IV / Explosion / Asuran Fists | OmniBannissement IV / Explosion / Poings d'Asura | Action 40954, 40955 (rayon 8), 40956 |
| Dark Matter Blast / Offensive Posture | Souffle de matière noire / Posture offensive | Action 40854, 40811 |
| Spike Flail / Dragon Breath / Touchdown | Fléau pointu / Souffle de dragon / Atterrissage | Action 41114 (270°), 40815 (anneau), 41116 (rayon 24) |
| Baleful Breath / Sharp Spike | Souffle maléfique / Pointe acérée | Action 39922, 40855 (40856 : rayon 4) |
| Pestilent Sphere / Venom | Sphère putride / Venin | Action 40859, 40858 (éventail devant) |
| Hurricane Wing / Great Whirlwind | Aile d'hurricane / Grande tornade | Action 40817, 40824 à 40827 (anneaux 30, 23, 16, 9), 39873 et 39874 |
| Horrid Roar / Absolute Terror / Winged Terror | Rugissement ignoble / Terreur absolue / Aile de terreur | Action 40849 (40850 : rayon 4 ; 40851 : rayon 8), 40845 (40846 : bande large de 20), 40847 |
| The Decisive Battle | Combat décisif (états Combat décisif α, β, γ) | Action 41057, Status 4192 à 4197 |
| Cloudsplitter / Meikyo Shisui / Meteor | Brise-nuage / Meikyô Shisui / Météore | Action 41078 (41079 : rayon 6), 41080, 41098 |
| Havoc Spiral / Spiral Finish | Tourbillon de dégâts / Charge en spirale | Action 41067 (41070 : 30°), 41068 |
| Dragonfall / Guillotine | Chute du dragon / Guillotine | Action 41086 (41087 : rayon 6), 41063 |
| Dominion Slash / Utsusemi / Mighty Strikes | Entaille de domination / Utsusemi / Destro-frappes | Action 41093, 41088, 41089 |
| Cross Reaver / Mijin Gakure | Double tranchant / Mijin Gakure | Action 41091 (41092 : bandes larges de 12), 41100 (30 s) |
| Rampage / Arrogance Incarnate / Critical Reaver | Ravage / Arrogance incarnée / Scission critique | Action 41072 (41077 : rayon 20), 41095, 41275 et 41365 |
| Giga Slash / Giga Slash: Nightfall | Giga-entaille / Giga-entaille crépusculaire | Action 40768 (225°) et 40769 (270°), 42027, 42028 et 42024 (210°) |
| Umbra Smash / Umbra Wave | Fracas dans l'ombre / Vague dans l'ombre | Action 40787 (40797 : bande large de 10), 40801 |
| Implosion / Chthonic Fury | Implosion / Fureur sonique | Action 40772 (40774 : rayon 12), 40778 |
| Burning Court, Moat, Keep, Battlements | Manteau, Fossé, Donjon, Rempart ardent | Action 40780 (rayon 8), 40781 (anneau), 40782 (carré), 40783 (tout sauf le carré) |
| Dark Nebula / Echoes of Agony | Rafale nova / Écho d'agonie | Action 40784, 41899 |
| Nightfall / Tera Slash / Shadow Spawn | Crépuscule / Fracas de tera / Alter ego | Action 41144, 41145, 40786 |
| Unbridled Rage / Dark Nova | Rage débridée / Nova noire | Action 40807 (40808 : bande large de 8), 40802 (40803 : rayon 6) |
| Binding Sigil / Damning Strikes / Doom Arc | Cercle entravant / Frappe accablante / Arc fatal | Action 40789 (41514 : rayon 9), 40791, 40806 (15 s) |
| Interject, Head Graze, Arm's Length, Surecast, Esuna (actions de joueur) | Interjection, Écorche-tête, Portée de bras, Stoïcisme, Guérison | Action 7538, 7551, 7548, 7559, 7568 |
| Ordelle Coin | Ordelle de bronze | notes 7.1 et page de la mission |

## jeuno-mission

- ContentFinderCondition 1015 : niveau requis 100, synchronisé à 100, niveau d'objet requis 695, pas de plafond propre (`ItemLevelSync` à 0) ; InstanceContent 30144, territoire 1248 (`z6r1`) ; 120 minutes `[O]`. Aucun plafond d'équipement n'est annoncé dans la note : non établi `[?]`.
- Trois équipes de 8, chacune d'un tank, deux soigneurs et cinq DPS ; inscription de 1 à 8 joueurs ou en alliance de 24 (page de la mission, notes 7.1) `[O]`. Option « Sans restriction » non autorisée `[O]`.
- Objectifs (InstanceContentTextData 41448 à 41455) `[O]` : Franchir le Bas Jeuno ; l'Estrade des guerriers ; l'Arbre de Boyahda ; la Volière aux dragons ; les Jardins de Ru'Aun ; l'Amphithéâtre de La'Loff ; le Château Zvahl ; la salle du trône. Ils ne nomment aucun boss.
- Boss d'après la page officielle française, dans l'ordre `[O]` : Prishe of the Distant Chains ; Fafnir ; les Ark Angels ; Shadow Lord (SPOILER).
- La description officielle de la mission nomme Prishe `[O]` : son nom n'est pas masqué. Elle ne nomme pas le dernier boss : son nom est masqué sur le site par prudence, comme dans la fiche du raid suivant.
- Groupes d'ennemis avant les trois premiers boss, aucun avant le dernier (CGW, GE) `[V]`.
- Dégâts sur tout le raid : OmniBannissement ouvre le combat de Prishe (CGW, Icy Veins, GE, Nerd Stash) ; Haine de feu vient après les premières attaques du dernier boss (CGW, GE) `[V]`.
- Butin IL 720, mémoquartz mathématiques (15, 25, 35, 45) et mnémoniques (15 à la fin), ordelle de bronze `[O]`.
- Les répliques et la description racontent l'intrigue : non reprises (SPOILER).

## jeuno-deblocage

- Notes 7.1 `[O]` : combattants et mages de niveau 100 ; IL 695 ; quête « À la croisée des mondes », messager hoobigo, Tuliyollal (13.0, 11.6) ; condition : avoir fini « Le sentier de l'aurore ». Icy Veins, Game8 et Backdash donnent les mêmes coordonnées `[V]`. Le « Pocket Guide » d'Akurosia en donne d'autres (12.0, 13.0) : écarté.
- XIVAPI, Quest 70769 `[O]` : seule quête préalable, 70495 « Le sentier de l'aurore » (fin de l'épopée de base de Dawntrail). Ses paramètres citent l'instance 30144 (`INSTANCEDUNGEON0`) : le raid est une étape de la quête. GE et Backdash le disent aussi `[V]`.
- EpicCarry place le messager dans le Yak T'el : contredit par les notes officielles, écarté. L'entrée physique du raid (Yak T'el 10.9, 34.8) vient du CGW `[R]` ; la fiche ne la donne pas, l'inscription passant par l'Outil de mission.
- Suite de la série `[O]` : 70769 → 70770 → 70771 → 70772 « Jeuno », que demande le deuxième raid (notes 7.3). Le troisième demande « Apocalypse imminente », plus loin dans la série (notes 7.5).

## jeuno-patchs

- 7.1 : ajout du raid ; une pièce d'équipement par semaine `[O]`.
- 7.11 : nom de zone mal affiché sur la carte et décompte des récompenses corrigés `[O]`.
- 7.2 : limites hebdomadaires supprimées, pour les coffres comme pour les ordelles de bronze ; partitions fripées dans les coffres de chaque équipe ; raid ajouté à la mission aléatoire « raids en alliance » `[O]`.
- 7.3 : plus d'agrégats éruptifs inactifs en récompense `[O]`.
- Autres notes, de 7.15 à 7.58 : le raid n'y est pas retouché. Aucun changement de mécanique annoncé.

## jeuno-salles

- Six cartes `[O]` : `z6r1/01` Bas Jeuno, `/02` Arbre de Boyahda, `/03` Jardins de Ru'Aun, `/04` Amphithéâtre de La'Loff, `/05` Château Zvahl, `/06` Salle du trône. Facteur 200 : 1 % de l'image = 10,24 m.
- Repères (MapMarker) `[O]` : « Estrade des guerriers » (49.9, 31.3) sur `/01` ; « Volière aux dragons » (46.4, 39.3) sur `/02` ; « Amphithéâtre de La'Loff » (50, 50) sur `/04`. Ce sont les lieux que nomment les objectifs ; les boss y sont placés d'après l'ordre des objectifs et le CGW, qui dit « Grand Dais (boss 1) », « Dragon's Aery (boss 2) », « La'Loff Amphitheater (boss 3) », « Throne Room (boss 4) » `[V]`.
- Salles mesurées sur l'image : carré d'environ 66 à 70 m à (50.0, 31.0) sur `/01` ; disque d'environ 32 m de rayon à (46.5, 39.2) sur `/02` ; disque d'environ 31 m, avec un couloir au sud, à (50, 50) sur `/04` ; disque d'environ 38 m à (50, 50) sur `/06`, seule pièce de la carte.
- Le bord de l'arène devient dangereux au début des combats 2, 3 et 4 (CGW, Icy Veins) `[V]` : la surface utile est donc plus petite que le disque de la carte. Sa taille n'est donnée par aucun guide `[?]`.
- Pas de trajet : chaque carte ne montre qu'un lieu et aucun guide ne décrit le chemin. `/05` n'a aucun ennemi : non montrée.

## jeuno-passages

GE décrit seul la plupart de ces groupes `[R]` ; les formes viennent de la feuille Action `[O]`, la liste des ennemis du CGW.

- Bas Jeuno : Goblin Replica, Vanguard's Slime, Vanguard Pathfinder. Séismartèlement : cercle, puis le Replica saute dedans. Un portail mène au boss (Icy Veins) `[R]`.
- Arbre de Boyahda : Rouste verticale, large éventail ; Cent poings d'Aquarius, grosse attaque sur un tank, interruptible.
- Jardins de Ru'Aun, premier groupe : Éclat mystérieux, regard qui aveugle, retiré par Guérison ; Île plongeante, cercle.
- Jardins de Ru'Aun, second groupe : Despot, Typhon de lariats : attraction, cercle autour de lui, puis anneau (CGW, GE) `[V]`. Annulable par les actions contre les projections, Panzerfaust interruptible (GE) `[R]`.

## jeuno-prishe

Recoupé par au moins deux guides parmi CGW, Icy Veins, GE et Game8 `[V]`, sauf mention contraire.

- Chute mortelle (CGW, Icy Veins, GE).
- Bourre-pif : trois anneaux, jaune, orange, violet (CGW, GE) ; une à trois charges, chacune avec une réplique ; cercle, puis anneau qui couvre le reste. Centre : un point du sol (CGW, GE), le milieu de l'arène (Icy Veins).
- Super coup de pied pulvérisant : partagé par les trois tanks (CGW, Icy Veins, Sportskeeda, Backdash) ; Nerd Stash dit deux.
- Tempête bannissante : deux bâtons puis trois, trois flèches chacun (CGW, GE). Miracle : cercles sur des joueurs, douze d'après GE ; chevauchement mortel (CGW) `[R]`.
- Épines adamantines : restent libres deux coins opposés et le milieu (CGW, GE). Uppercut auroral : trois trajectoires, jaune courte, orange moyenne, violette longue (Icy Veins, GE), comptées comme le poing ; une charge : rester au milieu ; deux ou trois : viser les coins (CGW) ; deux : vers un bord, en penchant vers un coin libre, trois : vers un coin (GE). Départ depuis le centre (GE). Épines : étourdissement et dégâts continus (CGW, GE). « Mieux vaut les épines que le vide » (Icy Veins).
- OmniBannissement IV : quatre vagues, du bord au milieu ou l'inverse.
- Poings d'Asura : tour, huit coups ; le dernier plus fort (Icy Veins) `[R]`. CGW et GE : tous les joueurs.
- Mélanges : poing avec bâtons ou orbes ; épines avec bâtons ou orbes (CGW, GE, Icy Veins, Nerd Stash).

## jeuno-fafnir

Recoupé par au moins deux guides parmi CGW, Icy Veins, GE et Game8 `[V]`, sauf mention contraire.

- Feu de la gueule : niveau mortel sauf pour un tank (Game8), sans doute mortel (Nerd Stash). L'atterrissage n'est pas toujours centré (GE) `[R]`. Message à l'écran la première fois seulement (CGW) `[R]`.
- Trois postures : queue (270°, libre devant), gueule (anneau de feu autour de lui), pattes (grand cercle). Le feu s'éteint d'abord là où il a commencé (CGW, Icy Veins, Game8 ; GE). Dessin au sol absent pour le feu (CGW) `[R]`.
- Souffle maléfique : ligne, quatre coups. Pointe acérée : un cercle par tank.
- Darter : quatre, puis sept (GE). Sphère putride sur des joueurs au hasard ; Venin s'ils vivent trop longtemps (CGW), éventail devant eux, interruptible (Game8) `[R]`. Deuxième vague des deux côtés : équipe A à l'ouest, équipe C à l'est (Game8) `[R]` ; rien n'est dit de l'équipe B, la fiche ne se sert donc pas du champ `equipes`.
- Aile d'hurricane : neuf coups (CGW), huit (GE). Puis trois grandes tornades mortelles (Icy Veins, GE, Game8) et trois petites (GE) ; anneaux du bord au milieu ou l'inverse ; cercles sous des joueurs ; trois grands cercles portés par des joueurs (CGW, GE). Tourner avec les grandes tornades (Icy Veins) `[R]`. Rester vers le milieu et n'en sortir qu'au rythme des anneaux (GE) `[R]`.
- Entrer dans la zone qui vient de frapper : déduit des quatre anneaux successifs (feuille Action : 30, 23, 16, 9, même lancement décalé) et de la description du CGW.
- Terreur absolue (bande du milieu) ou Aile de terreur (les deux côtés). Ce qui brille : la tête (CGW), la gueule (Icy Veins), le corps (Sportskeeda, Backdash).
- Rugissement ignoble : hystérie trois secondes (CGW) `[R]` ; huit joueurs par vague lors du retour des postures (GE) `[R]`.

## jeuno-ark-angels

Recoupé par au moins deux guides parmi CGW, Icy Veins, GE et Game8 `[V]`, sauf mention contraire.

- Combat décisif : MR, GK et TT reliés chacun à une équipe ; seul l'ennemi relié est blessé. Répartition A → MR, B → GK, C → TT : GE seul, qui écrit « il semble » `[R]`. Points de vie équilibrés (CGW) `[R]`.
- Brise-nuage : un cercle par tank.
- Meikyô Shisui : deux grilles de glace (CGW, GE), regard, fleur qui grandit puis devient le seul endroit sûr, six éventails depuis l'orbe (quatre guides ; six : GE, Sportskeeda).
- Météore : à interrompre (quatre guides) ; mort de tous (GE), gros dégâts (CGW). Tout le monde peut l'interrompre, quel que soit son ennemi (GE) `[R]`.
- Tourbillon de dégâts : trois éventails tournants, puis projection depuis le centre (quatre guides). Suivre l'éventail (Nerd Stash) ; rester près du centre (Nerd Stash, GE).
- Chute du dragon : un soigneur par équipe (CGW, GE, Game8) ; chevauchement mortel (CGW) `[R]`.
- Guillotine : dans son dos, quatre coups (CGW, GE). Sportskeeda et Backdash disent « sur le côté » : écarté, l'éventail couvre les deux tiers (GE).
- EV et HM remplacent les trois premiers, sans restriction de cible (CGW, Icy Veins, Game8).
- Entaille de domination : dégâts puis flaques. Utsusemi : quatre doubles qui poursuivent. Nerd Stash conseille de mener le double dans les flaques : contredit par GE, écarté.
- Double tranchant : croix. Mijin Gakure : détruire Ark Shield, puis interrompre HM (quatre guides).
- Ravage : trois lignes (Backdash) ou quatre (GE), puis un grand cercle : la fiche ne donne pas le nombre.
- Arrogance incarnée : cinq coups, tout le raid ; suivie de Brise-nuage (CGW, GE, Game8).
- Scission critique : plusieurs coups après Destro-frappes (CGW, Game8) `[V]` ; seconde incantation mortelle à interrompre (CGW) `[R]`. Moment : points de vie critiques de HM (CGW) ; dans la seconde série d'attaques (Game8).

## jeuno-dernier-boss

Recoupé par au moins deux guides parmi CGW, Icy Veins, GE et Game8 `[V]`, sauf mention contraire.

- Giga-entaille : un côté (225°), puis l'autre (270°) ; rester à gauche ou à droite, près de lui (GE, Icy Veins). Saignement si touché (Icy Veins, GE).
- Fracas dans l'ombre : quatre lignes, chacune se dédouble ; rester vers le milieu et entrer dans la première zone frappée (Game8, GE, Nerd Stash).
- Implosion : côté du petit orbe, hors du cercle. Le dessin au sol arrive trop tard (GE) `[R]`.
- Fureur sonique : quatre ronds reliés par des passages. Dessins à pointes : les pointes regardent la zone frappée ; ronds, carré, puis les deux ensemble (CGW, Icy Veins, GE, Game8).
- Rafale nova : poussée des deux côtés d'une ligne ; se coller à l'origine (Game8, Nerd Stash) ; annulable (CGW, Game8).
- Écho d'agonie : cinq coups, puis sept (CGW, GE).
- Crépuscule puis Fracas de tera : compte à rebours, gros dégâts. Mortel pour un joueur peu équipé sans protection (CGW) `[R]` ; Game8 le juge modéré.
- Giga-entaille crépusculaire : troisième coup devant ou derrière (GE), au nord ou au sud (CGW), un peu plus d'une moitié (210° ; GE).
- Alter ego : trois coups du boss, deux du double, Implosion du boss, Implosion du double (CGW, GE, Game8). Les doubles ne sont pas ciblables (CGW) `[R]`.
- Rage débridée : une ligne par tank, puis cercles (CGW, Icy Veins, GE).
- Cercle entravant : attendre dans la troisième série, entrer dans la première (Icy Veins ; un commentaire de lecteur sur Game8, dont l'article dit « la deuxième ou les suivantes ») ; viser le centre, jamais recouvert par un autre cercle (CGW) `[R]` ; GE conseille plutôt de retenir les zones libres.
- Frappe accablante : trois tours, une équipe par tour (CGW, GE, Game8) ; un joueur par équipe est poussé vers une tour (CGW) `[R]` ; un tank bien préparé suffit pour une tour (GE) `[R]`. Aucune source ne dit quelle équipe prend quelle tour.
- Quatre Rafales nova à la suite, dans un sens ou l'autre, avec les trois coups d'épée au dernier rond (CGW, GE, Game8) ; petit pas par-dessus la ligne (GE) `[R]`. Puis pointes et cercles sur des joueurs (CGW, GE).
- Croix : Fracas dans l'ombre, puis deux doubles font une croix en biais ; entrer au centre (CGW, GE, Game8).
- Arc fatal : gros dégâts et saignement (CGW, Icy Veins, GE) ; dégâts du boss augmentés ensuite (CGW) `[R]`.

## jeuno-limites

- Schémas indicatifs, en % du recadrage. Tailles tirées de la feuille Action ; côtés, sens et places exactes sont des exemples `[?]`.
- Place des quatre ronds : déduite, aucun guide ne la donne. GE situe le bord du carré (23 m de côté, feuille Action) au milieu des passages, donc les ronds aux quatre coins de ce carré `[?]`.
- Sans schéma, faute de position sûre : les bâtons, les épines, les orbes, les tornades, la grille de glace et la fleur, les cercles roses, les tours.
- Consigne par équipe : une seule phase, d'après un seul guide.
- Trois des quatre passages ne s'appuient que sur GE.
