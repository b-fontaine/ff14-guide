# Sources — fiche d'instance : Windurst - La troisième perambulation

SPOILER : ce fichier nomme la seconde forme du dernier boss. La note et la fiche ne la nomment pas.

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le raid date du patch 7.5 (avril 2026). Quatre guides tiers décrivent tous les combats : le Console Games Wiki (CGW), Icy Veins, Gamer Escape (GE) et Game8 (en japonais). Un cinquième, EpicCarry (site commercial, mis à jour en décembre 2026), est probablement nourri des autres : il ne compte pas comme recoupement. Rien n'a été vérifié en jeu.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — base de données, page de la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/e40698b1f19/ | 2027-01-01 | 7.58 | Officiel : conditions, liste des boss et du butin |
| Lodestone FR — notes de la mise à jour 7.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/08da97d52cca7f154f6fd1238a8744f9586bff0d/ | 2027-01-01 | 7.5 | Officiel : ajout du raid, accès, composition, butin |
| Lodestone FR — notes 7.51, 7.55, 7.56, 7.57, 7.58 | liste : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 7.51 à 7.58 | Officiel : cherchées sur « Windurst » ; voir `windurst-patchs` |
| Lodestone EN — correctifs du 7 mai 2026 | https://na.finalfantasyxiv.com/lodestone/news/detail/49f28592f7ffd7f27d5b5371ed4c96207cd5efe6 | 2027-01-01 | 7.5 | Officiel : aspect de l'arène de Promathia modifié |
| CGW — Windurst: The Third Walk | https://ffxiv.consolegameswiki.com/wiki/Windurst:_The_Third_Walk (texte brut, `action=raw`) | 2027-01-01 | page actuelle | Tous les combats, objectifs, récompenses |
| CGW — The Hollow Promise | https://ffxiv.consolegameswiki.com/wiki/The_Hollow_Promise | 2027-01-01 | 7.5 | Quête : donneur, coordonnées, précédente |
| Icy Veins — Windurst: The Third Walk Alliance Raid Guide | https://www.icy-veins.com/ffxiv/windurst-the-third-walk-alliance-raid-guide | 2027-01-01 | 29 avril 2026 (7.5) | Tous les boss, attaque par attaque, avec conseils |
| Gamer Escape — FFXIV Dawntrail Guide | https://gamerescape.com/2026/05/06/windurst-the-third-walk/ | 2027-01-01 | 6 mai 2026 (7.5) | Tous les combats et les deux passages, dans l'ordre |
| Game8 — ウィンダスの攻略と解放条件 | https://game8.jp/ff14/782205 | 2027-01-01 | en-tête 7.55 | En japonais : tous les boss, répartition des équipes |
| EpicCarry — Windurst: The Third Walk Guide | https://epiccarry.com/blogs/ffxiv-windurst-the-third-walk-guide/ | 2027-01-01 | décembre 2026 (7.58) | Commercial, résumé ; appui seulement |
| Pocket Guide, version d'Akurosia | https://ffxivguide.akurosia.org/dt/windurst-the-third-walk.html | 2027-01-01 | 7.5, en chantier | Attaques et états relevés dans des journaux de combat ; aucune consigne |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, Map, MapMarker, ParamGrow, Quest, BNpcName, Action, Status (fr, en) | https://v2.xivapi.com/api/ | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français, objectifs, cartes, formes et durées des attaques |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/z6r3/01 à `/06` | 2027-01-01 | même version | Six cartes, 2048 × 2048 |

Illisibles ou absents : Boostmatch (erreur 530), FFXIV Pocket Guide d'origine et Raven's Reminders (pas de page). Aucun guide français trouvé. Les vidéos n'ont pas été regardées.

## windurst-noms

Noms officiels lus dans XIVAPI v2 `[O]`. Beaucoup d'ennemis gardent leur nom anglais en français.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Windurst: The Third Walk | Windurst - La troisième perambulation | ContentFinderCondition 1117 |
| The Hollow Promise / Apocalypse Nigh | L'Aurarque du Néant / Apocalypse imminente | Quest 71015, 70865 |
| Dawntrail / An Otherworldly Encounter / Dreams of Paradise | Le sentier de l'aurore / À la croisée des mondes / Dans la brume d'un rêve vieux de dix mille ans | Quest 70495, 70769, 70862 |
| Shantotto the Demon / Alexander Resurrected / Promathia | identiques | BNpcName 14778, 14529, 14779 |
| Shinryu Paradox | Shinryu | BNpcName 14729 |
| Hollow King (SPOILER) | Hollow King | BNpcName 14730 |
| Gordius System | Gordeus System | BNpcName 14530 |
| Memory Receptacle / Link of Promathia | identiques | BNpcName 14781, 14780 |
| Empty Thinker / Wanderer / Weeper | identiques | BNpcName 14784, 14782, 14783 |
| Aw'aern / Aw'zdei / Medusa Swarmsinger / Nemean Lion / Assault Bhoot | identiques | BNpcName 14838, 14839, 14828, 14829, 14836 |
| Flare Play / Vidohunir / Empirical Research | Brasier exaspéré / Vidohunir / Recherches empiriques | Action 50215, 50213, 50208 (ligne longue de 80, large de 12, 3,8 s) |
| Superior Stone II / Groundbreaking Quake | MultiPierre volante / Séisme ravageur | Action 50193 et 50194, 50196 (bande large de 12) |
| Diagrammatic Doorway / Circumscribed Fire | Pas arcanique / Feu rotatif | Action 50200, 50201 (anneau de rayon 70, dessin « 7006 » : creux de 6) |
| Localized Blizzard / Thunder and Error | Glace débordante / Foudre à tête chercheuse | Action 50203 (rayon 10, 2,2 s), 50204 (rayon 5) |
| Meteoric Rhyme / Shockwave | Météore exaspéré / Onde de choc | Action 50182, 50187 |
| Aero Dynamics / Final Exam | Vent ébourrifant / Examen final | Action 50198, 50210 |
| Leaping Cleave / Tourbillion / Pinning Shot | Taillade bondissante / Tourbillon / Épinglage | Action 50087, 50091, 50090 (rayon 13) |
| Fulmination Khalkeos / Dance to Dust | Fulmination / Danse de la poussière | Action 50092, 50095 |
| Right / Left Shadow Slash | Taillade ombrale droite / gauche | Action 50098, 50099 (demi-cercle) |
| Disregard / Petrifaction | Négligence / Fossilisation | Action 50100, 50102 |
| Divine Arrow | Flèche divine | Action 50130 (éventail de 90°), 50131 à 50133 (rayon 10, anneaux 10-23 et 23-36), 50137 (lignes larges de 10) |
| Impartial Ruling / Radiant Sacrament | Jugement impartial / Sacrement radiant | Action 50144, 50140 (cases de 10 sur 10) |
| Divine Spear / Divine Bolt | Flèche sacrée / Lance divine | Action 50142, 50160 (ligne large de 6) |
| Mega Holy / Perfect Defense / Karmic Shielding | Méga Miracle / Défense absolue / Barrière réflectrice | Action 50157, 50149, 50686 |
| Shock / Circuit Shock | Décharge électrostatique / Décharge annulaire | Action 50152 (rayon 7), 50169 (anneau 7-18) |
| Divine Judgment / Reinforcements / Electrify | Verdict divin / Ordonnance de renforts / Électrisation | Action 50153, 50154, 50156 (rayon 18) |
| Banishga IV | OmniBannissement IV (tout le raid), Bannissement IV (cercles) | Action 50161, 50163 |
| Glacier Splitter / Optic Induration | Briseur de glacier / Induration optique | Action 50105, 50106 (éventails de 30°) |
| Auroral Wind / Static Filament / Impact Stream | Vent d'aurore / Filament statique / Courant d'impact | Action 50502, 50487, 50486 |
| Empty Salvation / Fleeting Eternity | Néant salvateur / Fugacité | Action 50317, 50318 ; Explosion 50320 (rayon 16) |
| Wheel of Impregnability / Bastion of Twilight | Roue de l'illusion / Bastion de la pénombre | Action 50323 (rayon 13), 50324 (anneau) |
| Pestilent Penance / Malevolent Blessing | Pénitence pestilentielle / Grâce malveillante | Action 50331 (moitié), 50332 (doubles, large de 5), 50328 (éventails de 23°), 50329 (moitié) |
| Comet / Meteor | Comète / Météore | Action 50337, 50339 |
| False Genesis / Empty Seed / Deadly Rebirth | Monde de Néant / Graine du Néant / Aratama | Action 50343, 50349, 50694 |
| Earthbound Heaven / Infernal Deliverance | Goutte de pluie / Libération infernale | Action 50333, 50335 (tour de rayon 4), 50565 (explosion de rayon 8) |
| Cosmic Breath / Cosmic Tail / Atomic Tail | Souffle cosmique / Queue cosmique / Queue atomique | Action 49107, 49110, 49130 |
| Cloak of Twilight / Twilight Nebula | Cape du crépuscule / Nébuleuse du crépuscule | Action 49111, 49113 |
| Cloak of Waning Light / Waxing Dark | Cape du crépuscule de Lumière / de Ténèbres | Status 5352, 5353 |
| Cataclysmic Vortex / Starflare / Dark Nova | Vortex cataclysmique / Brasier stellaire / Nova noire | Action 49121, 49126, 49134 |
| Celestial Trail / Empty Proclamation | Trace céleste / Proclamation vide | Action 49140 (tour de rayon 2), 49179 ; Grand impact 49146 (tour vide) |
| Left / Right Swordscross | Croix d'acier gauche / droite | Action 49154, 49153 (large de 30), 49156, 49155 (large de 36) |
| Twin Blaze / Cataclysmic Blade | Embrasements jumeaux / Lame cataclysmique | Action 49160 (cercle, rayon 35), 49159 (anneau, creux de 20), 49162 (éventail de 45°) |
| Burst / Cosmic Flame / Atomic Ray / Super Nova | Éclair / Flamme cosmique / Rayon atomique / Supernova | Action 49171 à 49173 (10, puis 10-20, puis 20-30), 49166, 49165 (large de 15), 49182 |
| HP Recovery Down / Petrification / Down for the Count | Soins diminués / Pétrification (« peut être dissipée ») / Au tapis | Status 2852, 1511, 3908 |
| Esuna, Arm's Length, Surecast (actions de joueur) | Guérison, Portée de bras, Stoïcisme | noms repris des fiches déjà publiées |

Pièges : *Divine Arrow* est « Flèche divine » et *Divine Spear* « Flèche sacrée » ; *Divine Bolt* est « Lance divine ».

## windurst-mission

- ContentFinderCondition 1117 : niveau requis 100, synchronisé à 100, niveau d'objet requis 755, pas de plafond propre ; InstanceContent 30163, territoire 1368 (`z6r3`), carte 1192 ; 120 minutes `[O]`. ParamGrow 100 donne 690, moins que l'IL requis : ce champ ne décrit donc pas un plafond ici, et la note n'en annonce aucun `[?]`.
- Trois équipes de 8, chacune d'un tank, deux soigneurs et cinq DPS (ContentMemberType 4, page de la mission, notes 7.5) `[O]`. Option « Sans restriction » non autorisée `[O]`.
- Objectifs (InstanceContentTextData 44600 à 44605) `[O]` : Franchir Windurst ; Al Zahbi ; les Ruines immergées d'Alzadaal ; le Jardin de Ru'Hmet ; le Paradoxe empyréen ; Abyssée - Paradoxe empyréen. Ils ne nomment aucun boss.
- Boss d'après la page officielle française, dans l'ordre `[O]` : Shantotto the Demon, Alexander Resurrected, Promathia, Shinryu.
- SPOILER : le CGW et GE décrivent une seconde forme du dernier boss, *Hollow King* ; GE en tait le nom exprès. La fiche fait de même.
- La description de la mission et les répliques racontent l'intrigue : non reprises (SPOILER).

## windurst-deblocage

- Notes 7.5 `[O]` : combattants et mages de niveau 100 ; IL 755 ; quête d'accès « L'Aurarque du Néant », messager de la Légion de l'Aurore, Tuliyollal (16.2, 3.9) ; condition : avoir fini « Apocalypse imminente ». Le CGW donne les mêmes coordonnées `[V]`.
- XIVAPI, Quest, champ PreviousQuest, en remontant `[O]` : 71015 ← 70865 « Apocalypse imminente » ← 70864 ← 70863 ← 70862 « Dans la brume d'un rêve vieux de dix mille ans » (deuxième raid) ← 70772 ← 70771 ← 70770 ← 70769 « À la croisée des mondes » (série, premier raid) ← 70495 « Le sentier de l'aurore » (fin de l'épopée de base de Dawntrail).
- Aucune quête de l'épopée ne demande la série dans les données lues ; journal « Échos de Vana'diel » `[O]`.

## windurst-patchs

- 7.5 : ajout du raid ; une pièce d'équipement par semaine `[O]`.
- 7 mai 2026 : l'aspect du terrain du combat contre Promathia est modifié `[O]` ; de transparent, il devient opaque d'après le CGW `[R]`.
- 7.56 : ajouté à la mission aléatoire « raids en alliance » `[O]`.
- 7.58 : limites hebdomadaires supprimées, pour l'équipement des coffres comme pour les récompenses de fin `[O]`.
- 7.51, 7.55, 7.57 : le raid n'y est pas cité. Aucune retouche des mécaniques annoncée.

## windurst-salles

- Six cartes `[O]` : `z6r3/01` Windurst, `/02` Al Zahbi, `/03` Île de Nyzul, `/04` Jardin de Ru'Hmet, `/05` Paradoxe empyréen, `/06` Abyssée - Paradoxe empyréen. Facteur 200 : 1 % de l'image = 10,24 m.
- Repères (MapMarker) en % `[O]` : Estrade des guerriers (49.9, 39.6) sur la première ; Avenue d'Ulthalam (52.3, 50.0) sur la deuxième ; Antichambre du dieu de lumière (50.0, 46.1) sur la troisième ; Antichambre des anges (50.0, 48.0) sur la quatrième. Les deux dernières n'ont que le nom du lieu.
- Salles mesurées sur l'image, centre et taille : rectangle de 48 m sur 60 à (49.9, 39.7) ; place (52.4, 50.0) ; carré de 60 m à (50.0, 46.1) ; salle à (50.0, 48.2) ; disque de rayon 25 m à (50, 50) ; rectangle de 70 m sur 50 à (50.0, 43.1).
- Le lieu vient des objectifs `[O]` ; la salle dans le lieu est déduite `[?]`. Appuis : la taille des arènes correspond aux attaques qui les couvrent (Onde de choc 48 × 60, Souffle cosmique 50 × 70, Néant salvateur rayon 25).
- La petite salle ronde de la carte `/06`, à (50.0, 57.8), n'est décrite par aucun guide : non montrée.
- Pas de trajet : chaque carte ne montre qu'une ou deux salles et aucun guide ne décrit le chemin.

## windurst-shantotto

Recoupé par CGW, Icy Veins, GE et Game8 `[V]`, sauf mention contraire.

- Recherches empiriques : elle se tourne vers un joueur et tire une ligne ; zone affichée très tard (CGW, GE).
- MultiPierre volante puis Séisme ravageur : murs au nord et au sud, quatre colonnes (CGW, Icy Veins) ; se placer dans celle où l'écart est le plus grand.
- Pas arcanique : grille de douze cercles ; trois reliés, puis cinq, sans compter celui de départ (CGW, GE). Le trait disparaît (CGW). Anneau à chaque saut, puis cercle autour d'elle et cercles sur des joueurs.
- Météore exaspéré : cercles, deux météores à dégâts selon la distance, regroupement sur un soigneur, puis dégâts à tout le raid et débris.
- Vent ébourrifant : 10 secondes (CGW, Akurosia) ; projection plus longue que l'arène (CGW) ; arrêtée par un mur, ou annulée par les actions contre les projections (CGW, GE, Game8). Le séisme suit (CGW, Game8).
- Chute mortelle hors de l'arène : CGW `[R]`.
- Vidohunir : coup partagé par les trois tanks. Examen final : trois coups partagés, sur un soigneur (CGW, GE).

## windurst-alzahbi

Quatre vagues, décrites par le CGW et GE `[V]`. Icy Veins n'en dit qu'un mot, Game8 rien. Bord de l'arène dangereux une fois le combat lancé (CGW) `[R]`.

- Vague 1 : trois Acrolith et six Lamia Rover ; cercle d'Acrolith.
- Vague 2 : lignes en deux fois, projection depuis le centre entre les deux, puis deux cercles. Rester près du centre : EpicCarry `[R]`, cohérent avec une projection rayonnante.
- Vague 3 : lion, demi-arène devant lui ; huit cercles qui laissent huit Assault Bhoot ; grand cercle sur un tank ; dégâts à tout le raid.
- Vague 4, Medusa Swarmsinger : explosions en croix puis en diagonale (CGW ; GE : l'un ou l'autre ordre) ; demi-arène du côté nommé (celui de l'ennemi ou du joueur : aucun guide ne le précise `[?]`) ; lignes croisées en deux fois avec un regard qui pétrifie. Pétrification de 8 secondes, qu'un soigneur enlève (CGW ; Status 1511).

## windurst-alexander

Recoupé par CGW, Icy Veins, GE et Game8 `[V]`, sauf mention contraire.

- Bord de l'arène dangereux après la première attaque : CGW seul `[R]` ; il le dit aussi du dernier boss.
- Flèche divine : éventail d'un quart qui tourne dans le sens annoncé par la cible ; disque et deux anneaux, du centre au bord ou l'inverse (GE, Game8, Action) ; puis cercles sur des joueurs.
- Jugement impartial : deux jauges, la première pleine frappe d'abord.
- Sacrement radiant : grille de cinq sur cinq (CGW, GE) ; se tenir sur une des dernières cases (GE, Game8) puis entrer dans une case déjà explosée.
- Flèche sacrée : quatre triangles (CGW) ; rester près du milieu et sortir (Icy Veins).
- Machines : quatre, près des coins ; ne pas frapper celles qui ont une barrière (CGW, GE, Game8) ; jauge à 100 = échec du raid (CGW ; Game8 : à détruire avant 100). Verdict divin ensuite.
- Après les machines : lignes croisées avec l'éventail (CGW, GE, Game8) ; machines reliées deux par deux, grands cercles dans l'ordre des liens ; Lance divine : cercles posés, cercles sur des joueurs, ligne sur le tank principal. Ordre des cercles : GE seul `[R]`.

## windurst-ruhmet

CGW et GE `[V]` ; Icy Veins : attaques simples `[R]`.

- Aw'aern : cinq éventails, dos libre ; chaque Aw'zdei un éventail ; quatre fois.
- Cercles ensuite. Le CGW donne à Aw'aern les cercles sur les joueurs et aux Aw'zdei ceux du sol ; GE dit l'inverse. La fiche ne tranche pas.
- Courant d'impact : tout le raid.

## windurst-promathia

Recoupé par CGW, Icy Veins, GE et Game8 `[V]`, sauf mention contraire.

- Flaques : six en hexagone (CGW), « trois » au premier passage chez GE ; elles ralentissent. Les orbes explosent au bout du chemin. Deuxième série : chemins courts d'abord (CGW, GE).
- Suivre Alxaal, le personnage allié : Game8 seul `[R]` ; il part tard, donc rester tout près.
- Anneau orange : sortir. Anneau vert : entrer. Demi-arène devant le boss, qui a sauté au bord.
- Plates-formes : trois carrés, un Memory Receptacle chacun, jauge à 100 = échec (CGW, GE). A à gauche, B au milieu, C à droite, face au boss : Game8 seul `[R]`. GE dit seulement de se répartir également. Chute possible, murs aux coins (CGW, Icy Veins, GE, Game8). Téléporteurs ensuite (CGW, Icy Veins, GE).
- Aratama : dégâts à tout le raid, projection et 8 secondes au sol (CGW, GE).
- Goutte de pluie : se tenir là où deux orbes tombent côte à côte (Icy Veins, GE, Game8).
- Grâce malveillante : huit éventails (GE, Game8), demi-arène du côté qui brille.
- Dans la dernière partie, l'anneau qui accompagne les doubles peut être orange ou vert : GE seul `[R]` ; le CGW ne cite que le vert.
- Doubles : une rangée, en ligne droite, juste après le coup du boss (CGW, Game8) ; dix d'après GE.
- Libération infernale : trois tours à partager, puis explosion des flaques élargies ; rester au bord de la tour (Icy Veins, GE).
- Comète : trois tanks. Météore : trois tanks et d'autres joueurs (quinze d'après GE).

## windurst-shinryu

Recoupé par CGW, Icy Veins, GE et Game8 `[V]`, sauf mention contraire.

- Deux étages ; Souffle : en bas ; Queue : en haut. Cibler à nouveau le boss à chaque étage : Game8 seul `[R]`. Chute possible : Icy Veins `[R]`.
- Capes : même couleur pour toute l'équipe (CGW, GE, Game8) ; jaune en haut, violet en bas (CGW, GE ; Game8 : lumière en haut, ténèbres en bas). 25 secondes (CGW, Akurosia).
- Ordres : bouger, arrêter, ne pas regarder, regarder si point d'interrogation ; erreur = 1 point de vie. Danger de mort pour un tank : Icy Veins et Game8.
- Points de vie conservés à la transition : CGW ; EpicCarry parle aussi d'une barre commune `[R]`.
- Tours : deux fois huit, un joueur chacune, soins réduits 20 secondes. Tour vide : gros dégâts et saignement (GE) `[R]`.
- Croix d'acier : coin avant du côté nommé, face au boss.
- Embrasements jumeaux : côté de l'anneau, à l'avant.
- Éclair : cercle puis deux anneaux. GE seul détaille le déplacement ; la consigne « au bord, puis dedans » vient d'EpicCarry et des rayons de la feuille Action : phase étiquetée `[R]`.
- Flamme cosmique : partir d'un bord, entrer dans un cercle éclaté (Icy Veins, GE).
- Rayon atomique : deux lignes mobiles, trois secondes de décompte (GE).
- Supernova : trois coups partagés ; Nova noire peut suivre : Game8 seul `[R]`.

## windurst-limites

- Schémas indicatifs, en % du recadrage (1 m ≈ 1,2 %). Tailles tirées de la feuille Action ; colonnes, côtés, sens, paires et places exactes sont des exemples `[?]`.
- Sans schéma, faute de position sûre : les tours, le damier, les triangles de feu, les plates-formes, les deux étages, les flammes, les lignes mobiles.
- Les vagues d'Al Zahbi et le Jardin de Ru'Hmet n'ont que deux descriptions complètes.
