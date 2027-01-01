# Sources — fiche d'instance : San d'Oria - La deuxième perambulation

SPOILER : ce fichier nomme le dernier boss. La note ne le nomme pas et la fiche le marque `revelateur`.

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le raid date du patch 7.3 (août 2025). Quatre guides tiers décrivent les combats : le Console Games Wiki (CGW), Icy Veins, Gamer Escape (GE) et Game8 (en japonais). Un cinquième, Eorzean Tavern, paraphrase le CGW : il ne compte pas comme recoupement. Rien n'a été vérifié en jeu.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — base de données, page de la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/2659bec79dd/ | 2027-01-01 | 7.58 | Officiel : conditions, liste des boss et du butin |
| Lodestone FR — notes de la mise à jour 7.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/38e630fc438d4d506464fc8b043e22b06a7dc839/ | 2027-01-01 | 7.3 | Officiel : ajout du raid, accès, composition, butin |
| Lodestone FR — notes 7.31 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb102d022b73df242dc5f2b18aaa41d875f34302/ | 2027-01-01 | 7.31 | Officiel : correction de zones d'attaque mal dessinées |
| Lodestone FR — notes 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : limites hebdomadaires levées, mission aléatoire |
| Lodestone FR — notes 7.35, 7.38, 7.41, 7.45, 7.5, 7.51, 7.55 à 7.58 | liste : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 7.35 à 7.58 | Officiel : cherchées sur « San d'Oria » ; voir `sandoria-patchs` |
| CGW — San d'Oria: The Second Walk | https://ffxiv.consolegameswiki.com/wiki/San_d%27Oria:_The_Second_Walk (texte brut, `action=raw`) | 2027-01-01 | page actuelle | Tous les combats, objectifs, récompenses |
| Icy Veins — San d'Oria: The Second Walk Alliance Raid Guide | https://www.icy-veins.com/ffxiv/san-d-oria-the-second-walk-alliance-raid-guide | 2027-01-01 | 6 août 2025 (7.3) | Tous les boss ; un seul gardien décrit (Byakko) |
| Gamer Escape — FFXIV Dawntrail Guide | https://gamerescape.com/2025/08/26/ffxiv-dawntrail-guide-san-doria-the-second-walk/ | 2027-01-01 | 26 août 2025 (7.31) | Tous les combats et les groupes d'ennemis, dans l'ordre |
| Game8 — サンドリアの攻略と解放条件 | https://game8.jp/ff14/700025 | 2027-01-01 | en-tête 7.55 | En japonais : tous les boss |
| Eorzean Tavern — San d'Oria: The Second Walk Guide | https://eorzeantavern.com/dawntrail/raids/sandoria-the-second-walk/ | 2027-01-01 | 7.58 | Paraphrase du CGW ; non compté |
| Pocket Guide, version d'Akurosia | https://ffxivguide.akurosia.org/dt/san-doria-the-second-walk.html | 2027-01-01 | 7.3, en chantier | Identifiants des attaques relevés en combat ; aucune consigne |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, Map, MapMarker, Quest, BNpcName, Action, Status, Item (fr, en) | https://v2.xivapi.com/api/ | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français, objectifs, cartes, formes des attaques |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/z6r2/01 à `/13` | 2027-01-01 | même version | Treize cartes, 2048 × 2048 |

Aucun guide français trouvé. Les vidéos n'ont pas été regardées.

## sandoria-noms

Noms officiels lus dans XIVAPI v2 `[O]`. D'après les notes 7.3, les ennemis de cette série gardent exprès leur nom anglais en français.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| San d'Oria: The Second Walk | San d'Oria - La deuxième perambulation | ContentFinderCondition 1058 |
| Dreams of Paradise / Jeuno | Dans la brume d'un rêve vieux de dix mille ans / Jeuno | Quest 70862, 70772 |
| An Otherworldly Encounter / Dawntrail | À la croisée des mondes / Le sentier de l'aurore | Quest 70769, 70495 |
| Faithbound Kirin | identique | BNpcName 14053 |
| Ultima, the Feared / Omega, the One | identiques | BNpcName 14231, 14230 |
| Kam'lanaut | identique | BNpcName 14043 |
| Eald'narche (SPOILER) | identique | BNpcName 14086 |
| Moonbound Genbu / Duskbound Byakko / Sunbound Suzaku / Dawnbound Seiryu | identiques | BNpcName 14055, 14057, 14056, 14054 |
| Sculpted Arm / Chiseled Arm | identiques | BNpcName 14058 et 14059, 14060 et 14061 |
| Jaggedy-Eared Jack / Detector / Alkyoneus / Alxaal | identiques | BNpcName 14080, 14072, 14065, 14085 |
| Stonega IV / Stonega III | OmniPierre IV / OmniPierre III | Action 44490, 45178 (rayon 6) |
| Wrought Arms / Synchronized Strike / Synchronized Smite | Création manuelle / Double frappe / Double frappe mortelle | Action 44433, 44438 (bande large de 10), 44443 (bande large de 32) |
| Crimson Riddle | Énigme écarlate | Action 45044, 45045 (demi-cercle) |
| Summon Shijin | Avènement cardinal | Action 44414 |
| Shattering Stomp / Moontide Font | Choc sismique / Fontaine jaillissante | Action 44420, 44421 (rayon 9) |
| Midwinter March / Northern Current | Charge de Genbu / Source cyclique | Action 44337 (rayon 12), 44424 (anneau, creux de 12) |
| Gloaming Gleam / Razor Fang / Quake | Cabriole de Byakko / Croc acéré / Séisme | Action 44431 (ligne large de 12), 44432 (rayon 20), 45180 (rayon 10) |
| Vermilion Flight | Envol de Suzaku | Action 44795 (ligne large de 20) |
| Eastwind Wheel / Double Cast | Volte de Seiryû / Double incantation | Action 44416 (ligne large de 18), 43286 |
| Wringer / Dead Wringer | Poing tournant / Tournoiement mortel | Action 44434 (rayon 14), 44439 (anneau) |
| Striking Right, Left / Smiting Right, Left | Frappe droite, gauche / Frappe droite, gauche mortelle | Action 44435 et 44436 (rayon 10), 44441 et 44442 (rayon 30) |
| Double Wringer / Synchronized Sequence / Smiting Right, Left Sequence | Combo de tournoiements / Combo de doubles frappes / Combo de frappes droites, gauches | Action 44445, 44448, 44446 et 44447 |
| Mighty Grip / Deadly Hold / Kirin Captivator | Grosse tempête de sable / Prise mortelle / Kirin transfiguré | Action 44465, 44466, 44467 (30 s) |
| Ion Efflux / Antimatter | Fuite d'ions / Antimatière | Action 44331, 44304 |
| Energy Orb / Energy Ray | Orbe d'énergie / Déluge d'énergie | Action 44296, 44338 (bande large de 16), 44300 (bande large de 20) |
| Fore-to-aft Fire / Aft-to-fore Fire | Salve avant arrière / Salve arrière avant | Action 44325, 44327 ; Ravage Oméga 44329 (demi-cercle) |
| Tractor Beam / Crash | Rayon tracteur / Collision | Action 44294, 44295 (bande large de 24) |
| Anti-personnel Missile / Surface Missile | Missile antipersonnel / Missiles sol-sol | Action 45192 (rayon 6), 45173 et 45174 (rectangles de 12 sur 20) |
| Mana Screen / Trajectory Projection / Guided Missile | Écran Mana / Tir préventif / Missile téléguidé | Action 44297, 44323, 44324 (rayon 6) |
| Tractor Field / Multi-missile / Citadel Siege | Champ tracteur / Missiles multiples / Siège de citadelle | Action 44306, 45036 (rayon 10) et 45037 (rayon 6), 44312 (bande large de 10) |
| Citadel Buster / Hyper Pulse / Chemical Bomb | Casse-citadelle / Hyperpalpitation / Bombe chimique | Action 44315, 44335, 44303 |
| Enspirited Swordplay / Proving Ground | Lame spirituelle / Champ de bataille | Action 44221, 45065 (rayon 5) |
| Elemental Blade / Sublime Elements | Magilame / Lame magique | Action 44177, 45066 |
| Princely Blow / Light Blade / Sublime Estoc | Coup puissant / Lame de lumière / Sublime Estoc | Action 44220 (ligne large de 10), 44203 (large de 13), 44204 (large de 5) |
| Great Wheel | Grande roue | Action 44205 (rayon 10), 44209 (demi-cercle) |
| Esoteric Scrivening / Transcendent Union | Invocation du cristal / Union transcendante | Action 44210, 44212 |
| Esoteric Palisade / Crystalline Resonance / Elemental Resonance | Lésion ésotérique / Cage cristalline / Résonance élémentaire | Action 44214, 44215, 44216 (rayon 18) |
| Illumed Facet / Illumed Estoc / Shield Bash | Facette nitescente / Estoc nitescent / Coup du bouclier | Action 44217, 44218 (large de 13), 44222 |
| Empyreal Banish III / Empyreal Banish IV | OmniBannissement III / Bannissement IV | Action 44223, 44224 (rayon 5) |
| Uranos Cascade / Cronos Sling | Cascade Uranos / Fronde de Cronos | Action 44370 (rayon 6), 44365 (rayon 9), 44366 (anneau, creux de 6), 44367 (moitié) |
| Empyreal Vortex / Warp / Sleepga | Vortex / Rapatriement / OmniSommeil | Action 44397, 44374, 44376 (moitié) |
| Gaea Stream / Omega Javelin / Duplicate | Courant Gaea / Javelot Oméga / Duplication | Action 44372 (4 sur 24), 44381 et 44382 (rayon 6), 44406 (carré de 16) |
| Excelsior / Visions of Paradise / Stellar Burst | Excession / Visions du Paradis / Explosion stellaire | Action 45120, 44405, 44402 |
| Ancient Triad | Triade ancienne | Action 44383 |
| Flare / Burst / Quake / Freeze / Flood / Tornado | Brasier / Éclair / Séisme / Gel / Déluge / Tornade | Action 44384 et 44385, 44386, 44388, 44389 (16 sur 48), 44390 à 44394, 44395 et 44396 |
| Standing Firm / Projection Locus / Six Fulms Under / Sleep / Bleeding | Tenir bon / Tir préventif / Enfoncement / Sommeil / Saignement | Status 4618, 4580, 567, 1510, 643 |
| Esuna, Arm's Length, Surecast, Interject, Head Graze (actions de joueur) | Guérison, Portée de bras, Stoïcisme, Interjection, Écorche-tête | Action 7568, 7548, 7559, 7538, 7551 |
| Montiont Coin | Montiont d'argent | Item 46978 |

Plusieurs états partagent un même nom (Tenir bon, Sommeil, Saignement) : le numéro donné est un exemple, le nom français est le même pour tous.

## sandoria-mission

- ContentFinderCondition 1058 : niveau requis 100, synchronisé à 100, niveau d'objet requis 725, pas de plafond propre ; InstanceContent 30153, territoire 1304 (`z6r2`) ; 120 minutes `[O]`. Aucun plafond d'équipement n'est annoncé dans la note : non établi `[?]`.
- Trois équipes de 8, chacune d'un tank, deux soigneurs et cinq DPS (page de la mission, notes 7.3) `[O]`. Option « Sans restriction » non autorisée (`AllowUndersized` à faux) `[O]`.
- Objectifs (InstanceContentTextData 42500 à 42505) `[O]` : Franchir le Ronfaure ; le Pic de Horlais ; l'armada de Jeuno ; Qufim ; l'Axe stellaire ; le Nœud céleste. Ils ne nomment aucun boss.
- Boss d'après la page officielle française, dans l'ordre `[O]` : Faithbound Kirin ; Omega, the One et Ultima, the Feared ; Kam'lanaut ; Eald'narche (SPOILER).
- La description officielle de la mission nomme Kam'lanaut comme adversaire `[O]` : son nom n'est pas masqué. Elle ne nomme pas le dernier boss, et laisse entendre que d'autres ennemis restent à découvrir : son nom est masqué sur le site.
- Groupes d'ennemis avant les trois premiers boss, aucun avant le dernier (CGW, GE) `[V]`.
- Butin IL 750, mémoquartz mathématiques (15, 25, 35, 45) et mnémoniques (15 à la fin), un montiont d'argent `[O]`.
- Les répliques et la description racontent l'intrigue : non reprises (SPOILER).

## sandoria-deblocage

- Notes 7.3 `[O]` : combattants et mages de niveau 100 ; IL 725 ; quête d'accès « Dans la brume d'un rêve vieux de dix mille ans », messager de la Légion de l'Aurore, Tuliyollal (16.2, 3.9) ; condition : avoir fini « Jeuno ». Game8 donne les mêmes coordonnées `[V]`.
- XIVAPI, Quest, champ PreviousQuest, en remontant `[O]` : 70862 ← 70772 « Jeuno » ← 70771 ← 70770 ← 70769 « À la croisée des mondes » (début de la série, avec le premier raid) ← 70495 « Le sentier de l'aurore » (fin de l'épopée de base de Dawntrail).

## sandoria-patchs

- 7.3 : ajout du raid ; une pièce d'équipement par semaine `[O]`.
- 7.31 : correction, la zone réelle des attaques de certains boss ne correspondait pas au dessin au sol `[O]`. Icy Veins (6 août 2025) est antérieur.
- 7.4 : limites hebdomadaires supprimées, pour les coffres comme pour les montionts d'argent ; raid ajouté à la mission aléatoire « raids en alliance » `[O]`.
- 7.5 : plus d'agrégats éruptifs inactifs en récompense `[O]`.
- 7.35, 7.38, 7.41, 7.45, 7.51, 7.55 à 7.58 : le raid n'y est pas cité. Aucune retouche des mécaniques annoncée.

## sandoria-salles

- Treize cartes `[O]` : `z6r2/01` San d'Oria, `/02` Ronfaure, `/03` Pic de Horlais, `/04` à `/07` Pont d'aéronef I à IV, `/08` Qufim, `/09`, `/12` et `/13` Axe stellaire, `/10` Tombeau de Ru'Avitau, `/11` Nœud céleste. Facteur 200 : 1 % de l'image = 10,24 m.
- Repère (MapMarker) « Arène des divinités » à (49.9, 41.7) sur `/03` `[O]`. Les autres cartes n'ont que le nom du lieu.
- Salles mesurées sur l'image : disque de 30 m de rayon à (50.0, 41.9) ; pont de 40 m sur 48 à (50, 50) sur `/05` et `/06`, à (48.5, 50) sur `/07` ; disque de 30 m à (50, 50) sur `/09` ; disque de 20 m et trois avancées (nord, sud-est, sud-ouest) jusqu'à 40 m environ, à (50, 50) sur `/13` ; carré de 48 m à (50, 50) sur `/11`.
- Les lieux viennent des objectifs `[O]` ; la salle dans le lieu est déduite `[?]`. Appuis : chaque carte n'a qu'une pièce (deux pour le Pic de Horlais) et la taille des arènes correspond aux attaques (anneau de 30, Rayon tracteur 40 sur 48, carrés de 16 pour une grille de trois sur trois).
- Pont de la rencontre avec Ultima et Omega : le troisième, puis un autre plus bas après le saut (CGW : rencontre des Detector sur le J-II, boss sur le J-III) `[R]` ; carte `/06` retenue `[?]`.
- Troisième boss : le combat commence sur le disque de `/09` et finit sur l'arène à trois avancées de `/13`. La fiche montre `/13`, où le placement compte le plus ; les phases de la première partie n'ont donc pas de schéma.
- `/12` (grand triangle) n'est décrite par aucun guide : non montrée.
- Pas de trajet : chaque carte ne montre qu'un lieu et aucun guide ne décrit le chemin.

## sandoria-passages

GE décrit seul les groupes d'ennemis `[R]` ; les formes viennent de la feuille Action `[O]`, la liste des ennemis du CGW.

- San d'Oria et Ronfaure : Battle Dance (dégâts à tout le raid) ; Jaggedy-Eared Jack, éventail Dust Cloud, « Nuage de poussière » (Action 43554, 120°).
- Pont d'aéronef II : petits Detector, longue ligne Electray, « Rayon électrique » (43576) ; grands Detector, large éventail Electroswipe, « Électroswing » (43559, 120°), que GE dit interruptible.
- Qufim : Sucker, « Succion » (43791, attraction), puis Flood, « Déluge » (43792, rayon 8) ; cercles sur des joueurs ; puis Alkyoneus, Impact Roar, « Rugissement de choc » (43566), Mighty Strikes, « Destro-frappes » (43575), que GE dit interruptible, éventail du Giant Ranger (43569, 120°).

## sandoria-kirin

Recoupé par CGW, Icy Veins, GE et Game8 `[V]`, sauf mention contraire.

- Double frappe : deux lignes côte à côte au centre, puis les bras frappent les côtés ouest et est. À la seconde, les lignes de Kirin vont d'est en ouest, mais celles des bras restent nord-sud (CGW, GE, Game8). Milieu libre ensuite (Game8).
- Énigme écarlate : queue rouge = moitié arrière ; feu dans la gueule = moitié avant. Ordre : queue d'abord (CGW), gueule d'abord (Game8), l'un ou l'autre (GE) : la fiche dit de lire le signe.
- Deux gardiens différents au plus par combat (CGW) `[R]`.
- Byakko : huit panneaux, bord dangereux ; ligne jusqu'au panneau d'en face, puis grand cercle à l'arrivée (quatre guides) ; quatre fois en tout, avec trois séries de cercles sous des joueurs (CGW, GE).
- Genbu : deux fissures, geysers de l'une puis de l'autre ; cercle puis anneau (CGW, GE, Game8).
- Suzaku : arène carrée ; deux boules de feu, puis cinq ; ligne au milieu ; cercles sur des joueurs à la fin (CGW, GE, Game8).
- Seiryu : ligne tournante, aller du côté opposé au sens de rotation ; cercles au sol et cercles sur des joueurs (CGW, GE, Game8). Énigme écarlate s'y ajoute (GE, Game8).
- Poing tournant : cercle, puis anneau des bras. Frappe droite ou gauche : cercle de côté, puis très grand cercle autour du bras relié.
- Combos : 1re frappe de Kirin ; 2e frappe et copie de la 1re ; copie de la 2e (CGW, Icy Veins, GE).
- Prise mortelle : quatre tours, Alxaal en prend une, les trois tanks les autres (CGW, Icy Veins, GE) ; une tour vide tue le raid (GE) `[R]`. Détruire les deux bras avant la fin de Kirin transfiguré (quatre guides). Dégâts réguliers pendant ce temps (CGW) `[R]`.

## sandoria-ultima-omega

Recoupé par CGW, Icy Veins, GE et Game8 `[V]`, sauf mention contraire.

- Deux boss qui égalisent leurs points de vie (CGW, GE). Ultima reste hors du pont, à l'est (CGW ; Icy Veins : contre un bord) ; les deux doivent être tenus par un tank (Icy Veins ; un commentaire de lecteur sur Game8 dit la même chose). Chute mortelle à l'est et à l'ouest (CGW) `[R]`.
- Antimatière : les trois tanks (CGW, GE) ; Icy Veins n'en cite que deux.
- Orbe d'énergie : trois cercles au bord, une bande du pont (nord, milieu ou sud d'après GE et la largeur de 16).
- Salves : deux moitiés dessinées en bleu, dans l'ordre du nom.
- Rayon tracteur : attiré vers Ultima ; partir du bord opposé, dans la moitié sans aéronef (CGW, GE, Game8) ; annulé par les actions contre les projections (CGW). Cercles sur des joueurs juste après.
- Missiles sol-sol : trois dessins rouges, puis les trois frappes (CGW, Icy Veins, GE, Game8).
- Écran Mana : le rayon rebondit à angle droit ; avec trois écrans, deux rebonds, un écran non touché (CGW, Icy Veins).
- Tir préventif : cercle décalé, compte à rebours de 5 secondes ; courir à l'opposé du décalage quand il finit (CGW, GE). Se placer vers un bord : GE `[R]`.
- Champ tracteur : tous attirés et étourdis ; cercles, lignes depuis l'arrière qui laissent un feu mortel ; ligne verte à l'autre bout (quatre guides). Attendre l'explosion de la dernière rangée : GE ; attendre les premiers cercles : Game8.
- Second pont : Casse-citadelle, puis dégâts d'autant plus forts qu'on est près du centre ; quatre bombes dans l'ordre ; orbes au nord et au sud avec les salves (CGW, GE).

## sandoria-kamlanaut

Recoupé par CGW, Icy Veins, GE et Game8 `[V]`, sauf mention contraire.

- Flaque sous le boss : saignement.
- Magilame : deux couleurs, puis trois en seconde partie ; les attaques de ces éléments s'élargissent. Six éventails ou six lignes croisées (CGW, GE). Couleurs : Icy Veins et GE.
- Coup puissant : ligne sur chaque tank, avec projection.
- Lame de lumière : ligne, puis épées qui tirent là où elles pointent ; se mettre derrière une épée (CGW). Grande roue : cercle, puis moitié devant lui ; il tourne entre les deux (CGW, GE).
- Union transcendante : cinq coups puis un fort (CGW), six puis un (Icy Veins, GE, Game8) : la fiche ne donne pas le nombre.
- Cristaux : l'anneau d'un élément fait éclater le cristal du même élément ; avancées interdites pendant ce temps ; cercles sur des joueurs au troisième. Seconde fois : six cristaux, deux anneaux à la fois ; quatre vagues (GE) `[R]`. Lame de lumière et cercles sur des joueurs avant la quatrième (GE) `[R]`.
- Doubles : trois (CGW, Icy Veins, Game8), deux d'après GE la première fois ; lignes dans l'axe des avancées ; six endroits libres au bord, entre les axes (CGW ; GE : se décaler sur le côté). Seconde fois : deux doubles, une seule avancée libre (CGW, GE).
- Coup du bouclier : projection depuis le centre ; viser une avancée, ou l'annuler (quatre guides). Le bout des avancées reste dangereux (CGW) `[R]`. Chute mortelle (CGW, GE, Game8).
- Bannissement IV : regroupement sur un joueur ; un soigneur d'après GE `[R]`.
- Coup puissant en seconde partie : un tank par avancée (CGW, GE, Game8).
- Les couples d'attaques de la fin : Lame de lumière avec cercles à écarter, Grande roue avec regroupement (CGW, GE) ; Icy Veins confirme le second.

## sandoria-dernier-boss

Recoupé par CGW, Icy Veins, GE et Game8 `[V]`, sauf mention contraire.

- Chute mortelle dans les deux parties (CGW, Icy Veins).
- Fronde de Cronos : cartes en forme d'œuf ou de boule = cercle ; en cylindre = anneau ; puis les cartes se rangent du côté qui va être frappé.
- Cascade Uranos : un cercle sur chaque tank.
- Vortex : cinq coups à tout le raid, cercles au sol et cercles sur des joueurs (CGW, GE, Game8).
- Rapatriement : il se téléporte dans un coin et frappe devant lui ; sommeil que Guérison enlève (CGW, GE).
- Courant Gaea : quatre lignes en moulin ; entrer là où la première vient de frapper (CGW, GE, Game8). Sens contraire des aiguilles d'une montre : GE `[R]`.
- Javelot Oméga : cercles sur des joueurs, puis le même cercle éclate une seconde fois là où il est tombé.
- Duplication : la dalle et ses quatre voisines ; avec deux dalles, deux cases sûres en première partie, une seule ensuite (Icy Veins, GE).
- Visions du Paradis : la dalle reliée échange sa place avec le trou ; le trou passe à son ancienne place.
- Explosion stellaire : un joueur attiré et enfermé, à rejoindre pour partager.
- Triade ancienne : eau (dégâts depuis le centre, cercle, puis anneaux de plus en plus loin) ou vent (attraction, cercle au centre, tornades) ; feu (boules qui tirent une ligne là où elles pointent) ou foudre (boules qui poursuivent un joueur) ; terre ou glace sur trois cases d'un bord. Sables : Enfoncement, mortel s'il va au bout (CGW) `[R]`. Glace : on glisse (CGW) `[R]`. GE suppose qu'elle gèle. Elle dure pendant le Courant Gaea qui suit (Icy Veins) `[R]`.
- Deux Courants Gaea de suite en seconde partie (quatre guides), puis Fronde de Cronos ou Cascade Uranos (Game8, GE).
- Les attaques de la première partie reviennent (CGW, GE), plus vite (CGW) `[R]`.

## sandoria-limites

- Schémas indicatifs, en % du recadrage. Tailles tirées de la feuille Action ; côtés, sens, cases et places exactes sont des exemples `[?]`.
- Sans schéma, faute de position sûre : les geysers, les boules de feu de Suzaku, les écrans, les missiles, les cristaux, la triade, et toute la première partie du troisième boss (voir `sandoria-salles`).
- Aucune source ne répartit les équipes A, B et C : la fiche n'a pas de consigne par équipe.
- Les trois passages n'ont qu'une description, celle de GE.
