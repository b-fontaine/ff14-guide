# Sources — fiche d'instance : Chasse à l'Arkveld Gardien

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Deux missions du patch 7.35, nées d'une rencontre avec le jeu Monster Hunter Wilds : « Chasse à l'Arkveld Gardien » (*The Windward Wilds*, normal) et « Chasse à l'Arkveld Gardien (extrême) » (*The Windward Wilds (Extreme)*).

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 7.35, 7.38, 7.4, 7.41, 7.45, 7.5, 7.51, 7.55, 7.56, 7.57, 7.58 | index : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ ; 7.35 : `…/topics/detail/87ee58e4fc4ec6a594e2496f03cb84b64ef4883d/` ; 7.4 : `…/4432a2b957590a2292334c1e1e8f84954a90b25f/` ; 7.5 : `…/08da97d52cca7f154f6fd1238a8744f9586bff0d/` | 2027-01-01 | 7.35 à 7.58 | Recherche de « Arkveld » : cité dans la 7.35, la 7.4 et la 7.5 seulement |
| CGW — The Windward Wilds ; (Extreme) ; Guardian Arkveld ; Guardian Arkveld Descends! ; The White Wanderer | https://ffxiv.consolegameswiki.com/wiki/The_Windward_Wilds (`action=raw`) | 2027-01-01 | 7.35 | Normal : déroulé complet. Extrême : mécaniques non rédigées (ébauche) |
| Icy Veins — The Windward Wilds Trial Guide ; (Extreme) (Lyra) | https://www.icy-veins.com/ffxiv/the-windward-wilds-trial-guide , `…/the-windward-wilds-extreme-trial-guide` | 2027-01-01 | 7.35 (2025-10) | Lisible avec `curl` |
| Game8 (japonais) — アルシュベルド狩猟戦 ; 極アルシュベルド狩猟戦 | https://game8.jp/ff14/727152 , https://game8.jp/ff14/728013 | 2027-01-01 | revus le 2026-03-12 et le 2026-12-11 | Normal et extrême ; l'extrême suit la vidéo de Nukemaru |
| WTFDIG — The Windward Wilds (Extreme) | https://wtfdig.info/73/ex6 | 2027-01-01 | 7.3x | Extrême ; suit la vidéo de Hector Hectorson |
| MmoGah — The Windward Wilds (Extreme) Guide | https://www.mmogah.com/news/ffxiv/ffxiv-patch-735-the-windward-wilds-extreme-guide-how-to-defeat-arkveld | 2027-01-01 | 2025-10-14, revu le 2026-11-19 | Site marchand ; résume la même vidéo que WTFDIG : les deux comptent pour une seule source |
| Sportskeeda — How to beat Guardian Arkveld | https://www.sportskeeda.com/mmo/final-fantasy-xiv-how-beat-guardian-arkveld-windward-wilds | 2027-01-01 | 2025-10-07 | Normal, écrit le jour de la sortie ; appui secondaire |
| BossMod et BossMod Reborn (code source, modules T06 et Ex6) | https://github.com/awgil/ffxiv_bossmod , https://github.com/FFXIV-CombatReborn/BossmodReborn | 2027-01-01 | 7.35 | Lu comme relevé de positions et d'ordre des attaques ; outil tiers non officiel, jamais conseillé aux lecteurs |
| XIVAPI v2 : ContentFinderCondition, ContentFinderConditionTransient, DawnContent, Quest, Action, ActionTransient, Status, LogMessage, BNpcName, ENpcResident, Item, Map (fr, en) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/x6ff/01` | 2027-01-01 | 7.58 | Noms officiels, formes des attaques, carte |

Illisible : Gamer Escape (403). Non regardées : les vidéos de Hector Hectorson et de Nukemaru.

## arkveld-spoiler

- Ni le titre ni le boss ne sont révélateurs. La base ne marque pas la mission SPOILER ; le boss vient d'un autre jeu ; aucune quête d'épopée ne demande ce défi. Le jeu nomme lui-même « l'Arkveld Gardien » dans la description de la mission `[O]`. Pas de `titre_revelateur`, pas de `revelateur`.
- La description de la mission cite des lieux et, en anglais pour l'extrême, un autre adversaire de Dawntrail : la fiche ne les reprend pas.

## arkveld-deblocage

Missions `[O]` :

- 1043 « Chasse à l'Arkveld Gardien » : niveau 100, niveau d'objet 725, 8 joueurs, 60 minutes, dans la mission aléatoire des défis. Pas de plafond d'équipement propre (ItemLevelSync 0) : la fiche n'en parle pas.
- 1044 « Chasse à l'Arkveld Gardien (extrême) » : niveau 100, niveau d'objet 740, 8 joueurs, 60 minutes. CGW précise que, contrairement à l'ancien défi extrême de la série Monster Hunter, prévu pour 4, celui-ci est prévu pour 8 et ne limite pas le nombre de morts `[R]`.
- Ni l'une ni l'autre dans DawnContent : pas de Renforts.

Accès :

- Quête 70910 « Le Spectre Blanc » (*The White Wanderer*), niveau 100, représentant de la coopérative de chasse, Tuliyollal. Prérequis : 70495 « Le sentier de l'aurore » (*Dawntrail*), dernière quête d'épopée de la 7.0 `[O]` (données et notes 7.35). Les notes donnent (13.3, 13.1), le calcul du site 13.4, 13.1.
- Le combat est une étape de la quête `[R]` (CGW, étapes de la quête ; Icy Veins).
- Extrême : pas de quête. « Seuls les disciples de la guerre et de la magie de niveau 100 ayant terminé la quête "Le Spectre Blanc" » ; il se débloque en parlant au ménestrel errant, à Tuliyollal (11.1, 14.6) `[O]` (notes 7.35). Pas d'entrée au catalogue du site.
- L'extrême était réservé à l'outil de raid en 7.35 ; il est dans l'outil de mission depuis la 7.4 `[O]`.
- L'événement n'a pas de date de fin : il est permanent `[R]` (CGW).

Récompenses `[O]` (notes 7.35, Item) : à chaque victoire, un coffre d'arme Gardien (niveau d'objet 745) ; des écailles Gardien en dépeçant le monstre (2 en normal, 4 en extrême `[R]`) ; en extrême, 2 certificats Gardien. Écailles et certificats s'échangent auprès du forgeron itinérant, à Tuliyollal (13.2, 13.0) ; les certificats améliorent les armes (760). Les deux versions peuvent donner le cor charrette de l'équipe de soutien `[R]` (CGW, Icy Veins, Game8) ; la monture est décrite dans `.kb/game/systemes/montures/defis-extremes-endwalker-dawntrail.md`.

## arkveld-regles

- Aucune barre d'incantation : gestes et marques au sol `[V]` (CGW, Icy Veins, Sportskeeda).
- Arène ronde au bord mortel `[V]` (CGW, Icy Veins).
- Méga potion (*Mega Potion*, action 44247) : « Restaure une grande quantité de PV » `[O]`. 10 par joueur `[V]` (CGW, Icy Veins, Game8, Sportskeeda). CGW et Game8 : tous les PV d'un coup ; Sportskeeda : peu de PV. La fiche suit la description du jeu. Le geste immobilise un instant les autres actions `[V]` (CGW, Game8) ; Game8 précise qu'on peut se déplacer.
- Facultative dans ce défi : les soins ordinaires marchent, à la différence de l'ancien défi de la série `[R]` (CGW).
- Steak à point (*Well-done, Steak*, statut 4573) : PV maximums augmentés et récupération en continu `[O]` ; donné à tous, conservé après un K.O. `[R]` (CGW).
- Pression du Gardien (*Guardian Will*, statut 4574) : dégâts périodiques et dégâts reçus augmentés, jusqu'à la défaite du boss `[O]`.

## arkveld-noms

Actions `[O]`. Série du normal : 43828 à 43886 ; série de l'extrême : 43887 à 43960. Tailles en unités du jeu.

| Français | Anglais | Forme |
|---|---|---|
| Rugissement | *Roar* | tout le groupe |
| Chaîne écrasante | *Chainblade Blow* | bande 40 × 4, puis bande 80 × 28 (Radiance de la wyverne) |
| Charge aérienne de la wyverne | *Wyvern's Siegeflight* | charge 40 × 8, fissures rouges |
| Charge aérienne du Gardien | *Guardian Siegeflight* | charge 40 × 8, fissures blanches |
| Résonance du Gardien | *Guardian Resonance* | fissures blanches : bande 40 × 16 au milieu ; tours de rayon 2 et 4 ; cercles de rayon 6 |
| Radiance de la wyverne | *Wyvern's Radiance* | fissures rouges : deux bandes 40 × 18 ; anneaux 8, 14, 20, 26 ; cristaux 6 et 12 ; bandes 8 × 40 |
| Éclair blanc, Étincelle draconique | *White Flash*, *Dragonspark* | partage de rayon 6, extrême seulement |
| Ruée | *Rush* | charge de largeur 12 |
| Tourbillon de la wyverne | *Wyvern's Ouroblade* | demi-cercle |
| Queue d'acier | *Steeltail Thrust* | bande 60 × 6 |
| Chaîne oppressante | *Chainblade Charge* | partage de rayon 6 ; en extrême, un cercle de rayon 12 ensuite |
| Résonance éthérée | *Aetheric Resonance* | les tours |
| Vengeance de la wyverne | *Wyvern's Vengeance* | cercles de rayon 6 qui avancent |
| Énergie sauvage | *Wild Energy* | cercle de rayon 6 par joueur |
| Fureur du Gardien | *Forged Fury* | trois coups sur tout le groupe |
| Euphorie de la wyverne | *Wyvern's Weal* | rayon 60 × 6 qui tourne |
| Grondement de la wyverne | *Wrathful Rattle* | bandes 40 × 8 puis 40 × 4 |
| Chasse vociférante | *Clamorous Chase* | charge de rayon 6 puis demi-cercle, extrême seulement |

Messages à l'écran `[O]` (LogMessage) : 10948 « L'Arkveld Gardien concentre son énergie... » (*Guardian Arkveld gathers energy...*) ; 10949 « L'Arkveld Gardien libère sa colère ! » (*Guardian Arkveld brings its might to bear!*).

Carte `[O]` : x6ff/01, commune aux deux versions, SizeFactor 400 (1 % de l'image = 5,12 unités). Le disque dessiné a un rayon d'environ 30 unités, mais la zone de combat n'en a que 20 `[R]` (BossMod, les deux versions ; cohérent avec la longueur 40 des attaques qui traversent l'arène).

## arkveld-normal

Ordre de CGW. `[V]` = CGW et au moins une autre source indépendante, tailles confirmées par les données.

- **Chaîne écrasante** `[V]` : bras levé, tout ce côté est frappé et un peu au-delà du centre ; sûr de l'autre côté, hors du cercle du boss (CGW, Icy Veins, Game8, Sportskeeda).
- Nombre de coups, sources divergentes `[?]` : Game8 en compte deux dès le normal, Icy Veins trois après la colère, CGW un seul. Les données n'ont de second coup rapide que dans la série de l'extrême. La fiche décrit un coup et demande de regarder ses bras.
- **Charge** `[V]` : évitez la ligne ; rouge, sûr au milieu ; blanc, sûr sur les côtés (CGW, Icy Veins, Game8, Sportskeeda).
- **Bande qui balaie l'arène** `[V]` : par étapes, on entre là où elle vient d'exploser (Game8) ; CGW la donne à part, Icy Veins la rattache aux fissures blanches. Plus tard, elle peut toucher des nuages rouges au bord qui relancent une série `[R]` (CGW).
- **Trois charges** `[V]` : trois lignes, trois cercles, puis des anneaux (CGW, Icy Veins, Game8). Game8 fait entrer dans les trois cercles l'un après l'autre en normal, et attendre le troisième en extrême ; Icy Veins dit l'attaque identique dans les deux versions. La fiche retient le troisième cercle, plus simple `[R]`. Game8 signale un partage aussitôt après.
- **Moitié d'arène** `[V]` : du côté du bras levé et de la tête (CGW, Icy Veins, Game8). **Queue** `[V]` : bande étroite derrière lui (CGW, données).
- **Partage** `[V]` : joueur au hasard (CGW), soigneur au hasard (Icy Veins), un des soigneurs (Game8).
- **Tours** `[V]` : deux grandes pour les tanks, face à face, quatre petites ; des cercles d'abord, le temps est large (CGW, Icy Veins, Game8).
- **Cercles qui avancent** `[V]` : quatre séries, axes et diagonales en alternance ; la première fait exploser les cristaux, plus largement pour les grands ; puis des cercles sur des joueurs, qui donnent une vulnérabilité à la magie : se chevaucher tue (CGW ; Icy Veins, Game8 pour le reste).
- **Colère** `[V]` : trois coups sur tous, le troisième magique (CGW) ; puis Pression du Gardien (CGW, Icy Veins, Game8).
- **Rayon tournant** `[V]` : derrière les flèches, puis s'écarter, huit cercles (CGW, Icy Veins, Game8, Sportskeeda).
- **Bandes du centre** `[V]` : du centre aux bords, puis retour (Game8, Sportskeeda pour l'aller) ; Chaîne écrasante pendant ce temps `[R]` (Game8).
- **Tours puis bandes du bord** `[R]` : Game8 seul. CGW dit seulement que les attaques reviennent, mêlées plus vite.

## arkveld-extreme

- Préparation `[V]` : deux groupes de quatre, corps à corps près du boss, distants plus loin (Icy Veins, Game8, WTFDIG) ; une tour par joueur.
- Le boss n'a ni dos ni flanc `[R]` (Icy Veins).
- **Chaîne écrasante** `[V]` : deux coups, un côté puis l'autre (Icy Veins, Game8, WTFDIG, données 43893 à 43898). Icy Veins annonce trois coups après la colère, les autres deux `[?]`.
- **Fissures** `[V]` : rouge au milieu avec Étincelle draconique, blanc sur les côtés avec Éclair blanc ; après le blanc, deux cercles sous chaque joueur et une bande (Game8, WTFDIG, Icy Veins). Groupe près du boss et groupe loin ; du même côté, à gauche quand on regarde le boss avant la charge (macro de Game8).
- **Trois charges** `[V]` : près du troisième cercle, puis dedans, près du bord (Game8, WTFDIG). Attendre du côté du deuxième cercle : à ce moment, l'anneau du premier atteint l'autre côté `[R]` (BossMod, calcul d'après les délais).
- **Moitié et huit cercles** `[V]` : deux cercles superposés tuent, mieux vaut le coup de bras (WTFDIG, Icy Veins) ; côté de la queue sûr (Game8).
- **Partage** `[V]` : devant lui, au bord de son cercle ; Chaîne écrasante suit ; en seconde partie, un grand cercle s'ajoute au point d'impact (Game8, WTFDIG, Icy Veins).
- **Tours** `[V]` : premier tank au nord ou à l'ouest, second au sud ou à l'est ; DPS aux diagonales, distants au nord et corps à corps au sud ; soigneurs libres ; une petite tour peut recevoir deux joueurs (Game8, WTFDIG). Trois cercles à poser : centre, dehors, puis hors des tours. Pour les corps à corps et les tanks, Game8 remet le troisième au centre ; WTFDIG le laisse libre. Oublier une petite tour n'élimine pas le groupe `[R]` (Game8).
- **Cercles qui avancent** `[V]` : Énergie sauvage vise un rôle, puis l'autre (Icy Veins, MmoGah). Aucune source lue ne dit lesquels commencent ; « DPS, puis tanks et soigneurs » ou l'inverse est déduit du nombre de cibles, quatre à la fois `[?]`.
- **Chasse vociférante** `[V]` : 1 et 5 à l'est ou à l'ouest, du côté opposé au bras levé ; 2 et 6 au sud ; 3 et 7 en face du 1 ; 4 et 8 au nord ; les autres au centre ; revenir au centre aussitôt chargé (Game8, WTFDIG). Charges toutes les 3 secondes environ `[R]` (BossMod) ; une charge trop courte tue `[R]` (Icy Veins) ; le 4 attend le premier balayage `[R]` (WTFDIG). Icy Veins donne les mêmes places paires, mais un sens de rotation inverse selon le bras `[?]` : la fiche suit Game8 et WTFDIG, deux vidéos différentes et d'accord.
- **Rayon** `[V]` : trois fois ; le joueur marqué du côté du grand cristal le plus proche du boss ; deuxième avec partage par groupes de quatre, troisième avec un cercle par joueur (Game8, WTFDIG, Icy Veins). Le rayon tourne d'environ 90 degrés (Icy Veins, BossMod) : le joueur marqué se tient donc tout près du boss (Game8). Game8 : est, ouest, est.
- **Bandes en croix** `[V]` : aller et retour, avec les deux coups de bras ; le centre est frappé deux fois au retour (WTFDIG, Game8, Icy Veins).
- **Cercles d'un seul côté** `[V]` : après les tours suivantes, décalés ; éviter cercle et cristal ensemble (Game8, WTFDIG, Icy Veins). Game8 les fait venir de l'est.
- **Fin** `[V]` : les attaques du début reviennent ; la seconde Fureur du Gardien met le groupe K.O. Moment divergent, 11 min 10 (Icy Veins) ou 11 min 41 (WTFDIG) : non repris `[?]`.
- Omis : l'effet exact de Queue d'acier en extrême (repousse et étourdit selon Icy Veins seul), les minutages, et tout effet Écho, qu'aucune note lue n'annonce pour ce défi.
