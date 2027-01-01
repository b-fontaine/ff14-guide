# Sources — fiche d'instance : L'île de Haam

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

L'île de Haam (*The Aetherfont*) est un donjon de l'épopée, ajouté par la mise à jour 6.4 (Endwalker) `[O]`, sortie le 23 mai 2023 `[R]`. Une seule version. Les notes officielles françaises de 6.41 à 7.58 listées sur la page du journal des mises à jour ont été fouillées (« Haam », « Lyngbakr », « Arkas », « octomammouth ») : seule la 6.5 cite le donjon, dans la liste de la mission aléatoire « expert » de l'époque. Aucun changement de combat signalé : absence de mention, pas une confirmation.

Indépendance des sources. Six guides décrivent les combats : Gamer Escape (ordre des attaques), Console Games Wiki (CGW), Thonky, Icy Veins, Game8 (japonais) et PCGamesN. Ils sont rédigés différemment et ne donnent pas les mêmes détails : comptés comme indépendants. Ceux qui sont datés sont de mai et juin 2023, sauf Game8 (mis à jour le 25 mai 2026).

Pas de spoiler : ce fichier est le seul à nommer la quête, son PNJ et son lieu, marqués `SPOILER`. CGW reproduit les répliques du donjon et nomme les personnages des Renforts : rien n'en est repris.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a25b89e87ce747f28fc45353fcb26b8e56333a86/ | 2027-01-01 | 6.4 | Officiel : ajout du donjon, conditions, Renforts, Adjuration, mode exploration ; la quête est masquée, pas le titre |
| Lodestone FR — notes de la mise à jour 6.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/90af3dab13baa2713fc9f0ae37e658422e0d2bf6/ | 2027-01-01 | 6.5 | Officiel : reste dans « expert » avec un autre donjon |
| Lodestone FR — notes de la mise à jour 7.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/dfacdc73285bfbeca1d9abf632440e46d1c9a99d/ | 2027-01-01 | 7.0 | Officiel : mission aléatoire « donjons avancés » |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : effet « Volonté inébranlable » avec les Renforts et l'Adjuration |
| Lodestone FR — autres notes de 6.41 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 6.41 à 7.58 | Officiel : aucune mention du donjon |
| Lodestone FR — page de la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/ee802d0c0ef/ | 2027-01-01 | actuel | Officiel : nomme les boss, équipement de niveau d'objet 625, mémoquartz poétiques |
| Gamer Escape — FFXIV Endwalker Guide: The Aetherfont | https://gamerescape.com/2023/05/25/ffxiv-endwalker-guide-the-aetherfont/ | 2027-01-01 | 25 mai 2023 (6.4) | Groupes d'ennemis, attaques dans l'ordre |
| CGW — The Aetherfont | https://ffxiv.consolegameswiki.com/wiki/The_Aetherfont (`action=raw`) | 2027-01-01 | 6.4 (infobox), non daté | Objectifs, attaques, coffres |
| Thonky — The Aetherfont | https://www.thonky.com/final-fantasy-xiv/duties/the-aetherfont | 2027-01-01 | non daté | Attaques des trois boss |
| Icy Veins — The Aetherfont | https://www.icy-veins.com/ffxiv/the-aetherfont-full-dungeon-guide | 2027-01-01 | 23 mai 2023 (6.4) | Attaques, ennemis ordinaires |
| Game8 — ハーム島の攻略 | https://game8.jp/ff14/520810 | 2027-01-01 | 25 mai 2026 | Attaques, conseils de placement |
| PCGamesN — The Aetherfont | https://www.pcgamesn.com/final-fantasy-xiv-a-realm-reborn/the-aetherfont | 2027-01-01 | 7 juin 2023 (6.4) | Glace, éclairs, tentacules |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, ContentTodo, InstanceContentTextData, DawnContent, Quest, BNpcName, PlaceName, Action, ParamGrow, Map, MapMarker, ContentRoulette (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | version de données a6763f1ad063eb10 | Mission, objectifs, noms français, forme et durée des attaques, repères des cartes |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/k5d2/01 (à `/03`) | 2027-01-01 | même version | Plan des trois parties |

Non lues : Twinfinite et Fanbyte (accès refusé), la vidéo liée par CGW, le wiki de Gamer Escape (accès refusé). Aucun guide écrit en français trouvé.

## haam-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| The Aetherfont | L'île de Haam | ContentFinderCondition 822 |
| Going Haam `SPOILER` | Éther insulaire `SPOILER` | Quest 70272 |
| Ice Field | Banquise de mer | repère de la carte k5d2/01 |
| Landfast Floe | Cirque glacé | repère de la carte k5d2/01 |
| Isle of Haam | Île de Haam | repère de la carte k5d2/02 |
| Cyancap Cavern | Caverne de Cap-cyan | repère de la carte k5d2/02 |
| The Aetherfont (troisième partie) | Geysers d'éther | repère de la carte k5d2/03 |
| The Deep Below | Bassin éthéré | repère de la carte k5d2/03 |
| Lyngbakr | Lyngbakr | BNpcName 12336 |
| Arkas | Arkas | BNpcName 12337 |
| Octomammoth | octomammouth | BNpcName 12334 |
| mammoth tentacle | bras d'octomammouth | BNpcName 12335 |
| Upsweep | Écho sinistre | Action 33338 |
| Tidal Breath (Lyngbakr) | Souffle supratidal | Action 33344 |
| Body Slam | Charge physique | Action 33335 |
| Resonant Frequency, Explosive Frequency | Explosion résonante, Grande explosion résonante | Action 33339, 33340 |
| Floodstide, Waterspout | Marée montante, Inondation | Action 33341, 33342 |
| Tidalspout | Déferlement soudain | Action 33343 |
| Sonic Bloop | Bloup sonique | Action 33345 |
| Battle Cry | Cri de guerre | Action 33364 |
| Lightning Leap | Bond électrique | Action 33358 à 33360 |
| Forked Fissures | Flux foudroyant | Action 33361 |
| Ripper Claw | Griffe éventreuse | Action 33368 |
| Spinning Claw, Spun Lightning | Griffe tournoyante, Rayon fulgurant | Action 33362, 33363 |
| Lightning Rampage | Ravage tonitruant | Action 34318 à 34321, 34714 |
| Lightning Claw, Electrify | Griffe survoltée, Électrisation | Action 33366, 33367 |
| Electric Eruption, Shock | Éruption d'éclairs, Décharge électrostatique | Action 33615, 33365 |
| Tidal Roar | Vague rugissante | Action 33356 |
| Octostroke, Clearout, Wallop | Octofauche, Fauchage, Rossée | Action 33347, 33348, 33346 |
| Vivid Eyes | Regard transperçant | Action 33355 |
| Saline Spit | Crachat aqueux | Action 33352, 33353 |
| Tidal Breath (octomammouth) | Souffle supratidal | Action 33354 |
| Telekinesis | Télékinésie | Action 33349, 33351 |
| Breathstroke | Souffle et fauche | Action 34551 |
| Water Drop | Boule d'eau | Action 34436 |
| Duty Support, Trust | Renforts, Adjuration | notes officielles 6.4 |

Les guides disent « tentacules » (*tentacles*) pour les bras du dernier boss ; la fiche garde ce mot, plus clair.

## haam-normal

Fiche technique :

- Niveau 90, niveau d'objet minimum 605, 1 à 4 joueurs, 90 minutes `[O]` (notes 6.4, ContentFinderCondition 822).
- Plafond d'équipement : la mission n'en a pas en propre (`ItemLevelSync` 0), mais elle synchronise au niveau 90, dont la feuille `ParamGrow` donne un plafond de 660 `[O]` (lecture des données, pas une phrase des notes).
- Renforts, Adjuration et mode exploration `[O]` (notes 6.4 ; DawnContent 22). Depuis 7.4, en Renforts ou en Adjuration, un joueur mis K.O. par un boss reçoit à l'essai suivant « Volonté inébranlable », un degré par K.O. (5 au plus), chaque degré évitant un K.O. `[O]`.
- Mission aléatoire : « expert » en 6.4 et 6.5 ; aujourd'hui « donjons avancés » (`HighLevelRoulette`, ContentRoulette 2), issue de la fusion faite en 7.0 `[O]`.
- Déblocage : quête d'épopée 70272, niveau 90 `SPOILER` `[O]` ; Gamer Escape, CGW, Thonky, Icy Veins, PCGamesN et Game8 (nom japonais) donnent la même `[V]`. PNJ : Urianger, dans la Chambre d'Estinien `SPOILER`. Les notes officielles 6.4 masquent la quête (« ??? »). La fiche ne la nomme pas.
- Butin : équipement de niveau d'objet 625 `[O]` (Lodestone). Mascotte « Puffin » dans le coffre du dernier boss `[V]` (CGW, Game8, PCGamesN).

Objectifs français du jeu `[O]` (InstanceContentTextData 36600 à 36605) : « Atteindre le cirque glacé », « Franchir le cirque glacé », « Atteindre la caverne de Cap-cyan », « Franchir la caverne de Cap-cyan », « Atteindre le bassin éthéré », « Vaincre l'octomammouth ». Ils correspondent aux objectifs anglais. Les deux premiers boss n'y sont pas nommés ; la page officielle du Lodestone nomme les trois (Lyngbakr, Arkas, Octomammouth).

Trajet :

- Trois cartes `[O]` : k5d2/01 (banquise), k5d2/02 (île, en trois morceaux séparés), k5d2/03 (geysers). Aucune ne montre d'embranchement. Le tracé de la fiche est posé à l'œil sur la troisième ; le dernier segment franchit un vide entre le bout du chemin et l'arène.
- Salles `[O]` : nommées par les objectifs et placées d'après les repères des cartes ; boss dans chacune d'après CGW `[R]`. Rayons mesurés sur les cartes : environ 20, 15 et cinq fois 8 yalms, les plateformes étant à 25 yalms du boss.
- Ennemis ordinaires : peu dangereux `[R]` (Icy Veins). Avant Lyngbakr : Tempête de glace (*Icestorm*, cône) et Lance aquatique (*Aquatic Lance*, cercle) `[R]` (Gamer Escape ; Icy Veins n'y voit aucune attaque de zone), formes confirmées par la feuille Action (33991, 33992). Avant Arkas : Uppercut (cône), Cœur de pierre (*Earthen Heart*, cercle) et Tête dure (*Hard Head*, cône d'après Icy Veins et Action 33995, cercle d'après Gamer Escape). Avant le dernier boss : Étincelle éthérée (*Aetherial Spark*, ligne) `[V]` (Gamer Escape, Icy Veins). Visent un joueur au hasard `[R]` (Gamer Escape).

Lyngbakr :

- Écho sinistre : dégâts de groupe `[V]` (tous sauf PCGamesN).
- Souffle supratidal : 180° devant le boss `[V]` (les six) ; il se tourne vers un joueur au hasard `[R]` (Icy Veins).
- Charge physique puis Écho sinistre : dégâts de groupe, blocs de glace, qui explosent `[V]` (les six). D'abord petits (rayon 8, Action 33339), puis grands (rayon 15, Action 33340), puis les deux à la fois, les petits explosant d'abord (incantations de 5 et 10 s) `[V]` (Gamer Escape, Thonky, Game8).
- Marée montante : un cercle par joueur (rayon 5), puis Déferlement soudain, à partager (rayon 6) `[V]` (Gamer Escape, Thonky, Icy Veins, Game8). Joueur visé : au hasard (Thonky), le soigneur (Icy Veins) `[?]`. Première fois pendant les explosions des grands blocs `[V]` (Gamer Escape, Game8).
- Souffle supratidal juste après le coup à partager `[R]` (Gamer Escape par l'ordre des attaques ; un lecteur de Game8), et après le mélange de blocs (mêmes sources).
- Attendre hors des petits cercles, puis aller à leur place `[V]` (Gamer Escape, Thonky, Game8, PCGamesN).
- Bloup sonique : gros coup sur le tank `[V]` (Gamer Escape, CGW, Thonky), après le premier mélange `[R]` (Gamer Escape).
- Un lecteur de Game8 donne des emplacements fixes pour la glace : commentaire isolé, omis.

Arkas :

- Cri de guerre : dégâts de groupe `[V]` ; la seconde fois, anneau de foudre au bord `[V]` (Gamer Escape, Thonky, Icy Veins, Game8), qui inflige des dégâts dans la durée `[R]` (Gamer Escape).
- Bond électrique : cercle (rayon 10), saut, éclairs au sol qui frappent ensuite `[V]` (les six). Deux fois de suite `[R]` (Gamer Escape ; Thonky décrit un second cercle pendant les éclairs). À l'opposé du tank d'après CGW seul : omis. Plus larges qu'ils n'en ont l'air `[R]` (Gamer Escape).
- Griffe éventreuse : gros coup sur le tank `[V]` (Gamer Escape, CGW, Thonky, Icy Veins).
- Griffe tournoyante : cercle autour du boss (rayon 10), puis éclairs droits plus larges que leur dessin (largeur 8, Action 33363) `[V]` (Gamer Escape, Thonky, CGW) ; quatre, à peu près en croix `[R]` (Gamer Escape).
- Ravage tonitruant : quatre bonds `[V]` (CGW, Game8, Gamer Escape), plus rapides `[R]` (Gamer Escape). Éviter d'abord les cercles `[R]` (Game8). L'anneau disparaît ensuite `[R]` (CGW). PCGamesN dit que ce sont les éclairs qui explosent à ce moment : version isolée, écartée.
- Griffe survoltée : à partager (rayon 6), puis foudre au sol qui explose (rayon 10, Action 33367) `[V]` (Gamer Escape, CGW, Thonky, Game8).
- Éruption d'éclairs : dégâts de groupe et trois cercles `[V]` (Gamer Escape, CGW, Thonky). Rayon 6 (Action 33365) : rattachement déduit `[?]`.

Octomammouth :

- Arène : cinq plateformes rondes reliées par de courts passages `[V]` (CGW, Icy Veins, PCGamesN, Game8 ; carte).
- Vague rugissante : dégâts de groupe `[V]` (Gamer Escape, CGW, Thonky, Icy Veins).
- Octofauche : deux tentacules par plateforme, sauf une, libre ; Fauchage couvre les quatre autres `[V]` (Gamer Escape, CGW, Icy Veins ; Game8 et PCGamesN : une plateforme sans tentacule). Rossée ensuite, en ligne, plusieurs fois `[V]` (Gamer Escape, CGW, Thonky, Icy Veins).
- Regard transperçant : anneau (de 20 à 26 yalms du boss d'après le nom du dessin au sol de l'Action 33355) qui passe au milieu des plateformes et des passages `[V]` (Gamer Escape, CGW, Icy Veins) ; se tenir tout devant ou tout au fond `[V]` (les mêmes). Plus de place au fond : calcul d'après la carte et l'anneau `[?]`.
- Crachat aqueux : un cercle par plateforme (rayon 8) ; se mettre sur les passages `[V]` (les cinq guides qui le décrivent).
- Souffle supratidal : 180° ; aller derrière les flancs du boss `[V]` (tous) ; une plateforme et demie sûre environ `[R]` (CGW). Sprint conseillé `[R]` (Game8).
- Télékinésie : trois cristaux, trois plateformes visées, cercles (rayon 12) qui débordent sur les passages `[V]` (Gamer Escape, Thonky) ; aller là où il n'y a pas de lien `[V]` (Gamer Escape, Icy Veins, Game8).
- Souffle et fauche : les deux attaques à la fois `[V]` (tous). La plateforme sûre a un seul tentacule d'après Gamer Escape, CGW et Icy Veins `[V]`, aucun d'après Game8 `[?]` ; la fiche suit les trois premiers. Se placer à l'opposé du tentacule, place sûre très étroite `[R]` (Icy Veins) ; Fauchage porte à 16 yalms sur 120° (Action 33348), ce qui concorde.
- Boule d'eau : un cercle par joueur (rayon 6) `[V]` (Gamer Escape, CGW, Thonky), en même temps que le deuxième Regard transperçant `[V]` (Gamer Escape, Icy Veins, Game8). Un joueur par plateforme : conseil déduit de la taille des cercles et des plateformes, pas écrit dans un guide `[?]` ; la fiche dit « au mieux ».

Placements `[?]` : la place des blocs, des cercles et des éclairs, le choix des plateformes visées ou libres et l'orientation du souffle sont indicatifs ; la largeur de l'anneau de foudre d'Arkas est inconnue.
