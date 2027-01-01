# Sources — fiche d'instance : premier combat de la Promesse d'Éden

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Premier des quatre combats du troisième et dernier palier d'Éden, le raid à 8 joueurs de Shadowbringers (niveau 80, patch 5.4), en normal et en sadique.

**`SPOILER`** : ce fichier nomme le combat, le boss, des personnages et des quêtes de la série. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Eden's Promise: Umbra | https://ffxiv.consolegameswiki.com/wiki/Eden%27s_Promise:_Umbra (`action=raw`) | 2027-01-01 | combat de 5.4 | Normal, attaques par sol |
| CGW — Eden's Promise: Umbra (Savage) | https://ffxiv.consolegameswiki.com/wiki/Eden%27s_Promise:_Umbra_(Savage) (`action=raw`) | 2027-01-01 | 5.4, Écho de 20 % à jour | Sadique, déroulé complet |
| Gamer Escape — Eden's Promise: Umbra | https://ffxiv.gamerescape.com/wiki/Eden%27s_Promise:_Umbra (`action=raw`) | 2027-01-01 | 5.4 | Normal |
| Game8 — エデン再生編1層(ノーマル) | https://game8.jp/ff14/363678 | 2027-01-01 | 5.4 | Normal, en japonais, ordre des attaques |
| Game8 — エデン零式再生編1層 | https://game8.jp/ff14/355032 | 2027-01-01 | 5.4 | Sadique, en japonais, étapes et minutage |
| ゲーム乱舞 — エデン再生編【1層】, エデン零式 再生編【1層】 | https://gameranbu.jp/ff14/795df05be7436f47fe8a , https://gameranbu.jp/ff14/b5195955fbc19fe4afce | 2027-01-01 | 2020-12-23 (5.4) | Normal et sadique, en japonais ; écrit 60 minutes pour le normal, le Lodestone dit 90 |
| TheGamer — Umbra Guide (Normal) (Andrea Shearon) | https://www.thegamer.com/final-fantasy-14-edens-promise-umbra-normal/ | 2027-01-01 | 2020-12-12 (5.4) | Normal |
| Digital Trends — E9 raid guide (Josh Brown) | https://www.digitaltrends.com/?p=2599091 | 2027-01-01 | 5.4 | Normal |
| cactbot, `e9n.txt`, `e9n.ts`, `e9s.txt`, `e9s.ts` | https://github.com/OverlayPlugin/cactbot/tree/main/ui/raidboss/data/05-shb/raid | 2027-01-01 | 5.4 et suivants | Outil tiers, lu pour l'ordre et les durées |
| BossmodReborn, `E09CloudOfDarkness.cs` | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Shadowbringers/Raid/E09CloudOfDarkness | 2027-01-01 | branche principale | Outil tiers, normal seulement : formes, dalles, liens |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/83f9103a01c/ , `…/a1d3734280f/` | 2027-01-01 | 7.58 | Conditions, boss, butin |
| Lodestone — notes 5.4, 5.41, 5.5, 5.57, 5.58, 6.0 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/230f6e0af3536f9a40654d783c8c2f1094131070` (5.4), `…/bb3c277326e77817273a0029760223422d86935a` (5.41), `…/6526ce95a595e8a557b55736f85f19687dc11883` (5.5), `…/4f379e06b6471c55ea02f138b6ada581b088ab2e` (5.57), `…/20c842781ec0a2ebd7a2ad2510e8849372cb139e` (5.58), `…/bdd208b52ddababad086dc9679e96a8412962edf` (6.0) | 2027-01-01 | 5.4 à 6.0 | Passages sur ce palier : accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, DawnContent, Map, Quest, Action, Status, BNpcName, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/n4g9/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles, carte |

Prima Games, Gamepur et Icy Veins refusent la lecture automatique : non lus. Aucune note postérieure à 6.0 n'a été relue : l'état actuel vient des données et du Lodestone, à jour de 7.58.

## promesse1-notes

Notes officielles `[O]` :

- 5.4 (2020-12-08) : ajout du palier, niveau 80, niveau d'objet 485 ou plus en normal, jetons à échanger auprès de Ghul Gul, Amh Araeng (X:26.6 Y:16.4) ou de Yhal Yal, Eulmore (X:10.0 Y:11.5). Sadique : niveau d'objet 500 ou plus pour ce combat, 90 minutes ; parler à Lewrey, Amh Araeng (X:26.8 Y:16.4), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe complet.
- 5.5 : plus de limite par semaine sur les récompenses du normal.
- 5.57, sadique : deux coffres toujours présents, plus de limite par semaine sur les coffres ni sur l'entrée, accès direct à n'importe quel combat, Écho de 10 %. 5.58 : Écho à 15 %. 6.0 : Écho à 20 % (PV, dégâts, soins), sans hausse après une défaite ; confirmé par les données (InstanceContentBuff 6 : 20 au départ, 0 par défaite).
- Aucun des passages lus ne retouche une mécanique de ce combat.

État en 7.58 `[O]` : les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `HighEndDuty` à faux. Le Lodestone indique que le niveau d'objet ne concerne pas les équipes déjà formées, et l'Écho « utilisé par défaut » en sadique.

## promesse1-noms

Missions `[O]` (ContentFinderCondition), `SPOILER` : 749 « La Promesse d'Éden - Nuée » (*Eden's Promise: Umbra*), niveau 80, IL 485, 90 minutes, dans la mission aléatoire des raids normaux ; 750, la même « (sadique) », IL 500, 90 minutes. 8 joueurs. Pas de Renforts : aucune ligne de DawnContent ne cite la mission. `ItemLevelSync` à 0, mais le niveau 80 plafonne à 530 (ParamGrow).

**Numéros** : 747 et 748 (« Litanie », *Litany*, contenus 30099 et 30100) sont le deuxième combat, ouvert par la quête 69513. Le premier combat est bien 749 et 750 (contenus 30097 et 30098), ouvert par 69512 : l'ordre des numéros n'est pas celui des combats.

Boss `[O]`, `SPOILER` : « Vaincre le Nuage de Ténèbres » (*Defeat the Cloud of Darkness*, InstanceContentTextData 26100), BNpcName 9764. Même nom français et anglais que le boss de `monde-des-tenebres` (3240).

Ce que la fiche tait ou masque :

- le titre, masqué par `titre_revelateur`, comme ceux des combats 3 et 4 ;
- le nom du boss : « Le boss », sans la marque `revelateur`, qui masquerait aussi le nom du boss de `monde-des-tenebres` ;
- la quête qui ouvre le combat, son PNJ et son lieu ; celle qui ferme le palier ;
- le nom de l'arène, « Sphère de l'absence » (*Sphere of Naught*) ;
- les attaques dont le nom contient celui du boss ou le mot « Ténèbres » : Déluge de Ténèbres : Cieux obscurs, Déluge de Ténèbres : Forêt obscure, Grand déluge de Ténèbres, Marais de Ténèbres, Érosion de Ténèbres, décrites sans être citées ;
- le nom anglais des Arts ténébreux (*the Art of Darkness*) et des « Faisceaux de particules » (*Particle Beam*), donnés en français seul ;
- « nuage de particules » (*Hypercharged Cloud*) et « nuée de Ténèbres » (*Clone of Darkness*) : « un ennemi », « une copie du boss ».

Déblocage du normal `[O]` (Quest) :

- La série commence par « Le vrai visage du premier reflet » (*In the Middle of Nowhere*, 68791), soldat zélé, Cristarium, après « Porteurs d'ombre » (*Shadowbringers*, 69190), d'après `sources/game/instances-eden-promesse-4.md`.
- « Quand nous en aurons fini » (*Empty Promise*, 69511), Yalfort, Amh Araeng X:26.8 Y:16.7, ouvre le palier, après « Le temps de l'émancipation » (*Worlds Apart*, 69329), fin du palier précédent, et « Rémanences de cristal » (*Reflections in Crystal*, 69318), fin de l'épopée 5.3. La fiche la cite en texte : en étape `quete`, le titre masqué aurait masqué son nom sur tout le site.
- `SPOILER` : « Nuage à l'horizon » (*Fear of the Dark*, 69512), Gaïa, porte ce combat (INSTANCEDUNGEON0 = 30097) ; CGW et Gamer Escape le confirment `[V]`.

Déblocage du sadique : parler à Lewrey `[O]`, après « Le jardin de l'espoir » (*Where I Belong*, 69515) d'après CGW et ゲーム乱舞 `[V]`. Aucune quête propre, donc pas d'entrée au catalogue du site.

Carte `[O]` : n4g9/00, la même pour les deux missions, SizeFactor 400, un carré clair centré d'environ 8 % de l'image, soit 40 unités de côté ; CGW donne 40 × 40, sans barrière `[V]`. Grille de 5 × 5 dalles de 8 unités (CGW, BossmodReborn) `[V]`.

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Faisceau de particules radiant | Ground-razing Particle Beam | 21997, 22053 | toute l'arène |
| Arts ténébreux | the Art of Darkness | 21027, 21028 ; 22046, 22047, 23189, 23190 (sadique) | moitié de l'arène (180°) |
| Arts ténébreux (sadique, deux signes) | the Art of Darkness | 23365, 22011 ; 23366, 22014 | écartés ; à deux (rôle des numéros : cactbot) |
| Arts ténébreux double, triple | the Second, Third Art of Darkness | 22017 à 22020 | 180°, puis suite |
| Faisceau de particules élargi | Wide-angle Particle Beam | 23295 | cône de 130°, portée 45 |
| Faisceau de particules zéro absolu | Zero-form Particle Beam | 21995, 22052 ; 21979 (copies) | ligne large de 8 |
| Rayon sphérique / Rayon explosif / Rayon déflagrateur | Particle Concentration / Particle Beam / Particle Blast | 21992, 22048 / 21993, 22049 / 21994 | cercles de 4 ; toute l'arène si vide |
| Cieux obscurs | Empty Plane | 20422, 21999 | toute l'arène |
| Marais de Ténèbres / Faisceau de particules fracassant | Mire of Despair / Earth-shattering Particle Beam | 23303 / 21029, 22026 | une dalle (8 × 8) |
| Aspiration particulaire | Hypercharged Condensation | 21294, 22028 | — |
| Invocation | Summon | 21296, 20505 | — |
| Faisceau de particules antiaérien | Anti-air Particle Beam | 21980, 23297 | cercle de 13 |
| Forêt obscure | Obscure Woods | 20386, 21998 | toute l'arène |
| Dépérissement | Waste Away | 21982, 22039 | poussée depuis le centre |
| Tir semant | Evil Seed | 21991, 22045 | cercle de 4 |
| Faisceau de particules bondissant élargi | Wide-angle Phaser | 21983 à 21985 | cône de portée 45 |
| Tir vivifiant / Vibration intense | Rejuvenating Balm / Bad Vibrations | 21986, 22040 / 21990, 22044 | deux demi-cercles de 22 |
| Faisceau de particules bondissant élargi : zéro absolu | Wide-angle Phaser Unlimited | 22029 à 22031 | cône, puis cercle de 13 |
| Faisceau de particules bondissant antiaérien : zéro absolu | Anti-air Phaser Unlimited | 22034 à 22036 | cercle de 13, puis cône |
| Faisceau de particules surpuissant antiaérien / haute tension antiaérien | Condensed / Heavy Anti-air Particle Beam | 22037 / 22038 | tanks, cercle de 13 ; à partager, cercle de 6 |
| Faisceau de particules chirurgical / massacreur | Hyper-focused / Multi-pronged Particle Beam | 22013 / 22016 | ligne large de 6 ; cercle de 6, à partager |
| Érosion de Ténèbres | Devouring Dark | 22051 | tank visé |
| Faisceau de particules balayant | Full-perimeter Particle Beam | 22057 | anneau, centre sûr |
| Faisceau de particules maudit | Dark-energy Particle Beam | 22025 | cône de portée 45 |
| Grand déluge de Ténèbres | Deluge of Darkness | 20821, 22001, 22058 | toute l'arène |

États `[O]` (Status) : Souffle ténébreux (*Cloying Condensation*, 2532, saut impossible), Malédiction particulaire (*Curse of Darkness*, 2387), Sarment de ronces (*Thorny Vine*, 445), Ronces sauvages (*Briar*, 436).

Compétences de joueur : Provocation (*Provoke*), Portée de bras (*Arm's Length*), Stoïcisme (*Surecast*), Sprint (*Sprint*).

Butin (Lodestone) `[O]` : normal, 20 mémoquartz poétiques et des jetons « … antique de la Promesse » ; sadique, 30 mémoquartz poétiques, un « Codex de la Promesse - Tome 1 » et des coffres d'accessoires des lendemains édéniques d'IL 530.

## promesse1-normal

CGW = Console Games Wiki, GE = Gamer Escape, G8 = Game8, GR = ゲーム乱舞, TG = TheGamer, DT = Digital Trends, CB = cactbot, BMR = BossmodReborn.

- Trois sols en boucle : normal, dalles, forêt (tous) `[V]`. Ordre : début, dalles, forêt, retour au normal avec les quatre cercles, dalles avec ennemis et copies, forêt, retour, puis boucle depuis les dalles ; les quatre cercles ne reviennent pas ensuite (G8, CB) `[V]`.
- Moitié de l'arène : côté de la boule ou du tentacule qui brille (CGW, GE, GR, G8, TG, DT) ; zone dessinée trop tard (CGW, GE) ; projette aussi (GE, TG) `[V]`.
- Cône : flancs ou dos (GE, GR, CB) ; sur un joueur au hasard (TG, G8). 130° (données) ; GE écrit 150° `[V]`. Une seule fois, au début (G8, CB).
- Ligne sur le tank (CGW, GE, GR, TG, DT ; G8 parle seulement d'un gros coup) `[V]`.
- Quatre cercles, un joueur au moins dans chacun (CGW, GE, GR, DT, TG) ; un cercle vide blesse tout le groupe (GE, BMR) `[V]`.
- Dalles : coins détruits, centre mortel, jaune puis bord violet, rose ou rouge selon les guides, puis chute (CGW, GE, G8, GR, TG) ; plus vite à plusieurs (GE, DT) ; remise à zéro une fois vide (CGW, GE, DT) ; saut impossible (GE, DT) `[V]`. Chacun sa dalle : conseil de GE et DT.
- Deux ennemis : gauche et droite (G8), bords opposés (DT), ralentis si l'on se met devant (CGW, GE, TG), renforcent le boss (CGW, GE, TG, DT) `[V]`.
- Copies : coins opposés (CGW), ligne le long des dalles qu'elles regardent, avec le grand cercle du boss ; bords non visés (CGW, GE, GR, DT) `[V]`.
- Poussée et huit cercles au bord, éviter de glisser dedans (CGW, GE, GR, TG), dans les huit directions (GE, TG) ; annulable (GE, GR, TG) `[V]`. DT conseille au contraire de se laisser pousser vers une ronce : écarté, seul contre quatre.
- Lien : près de la ronce, puis loin quand il devient une chaîne (CGW, GR, CB, BMR) ; sinon attiré et le plus souvent tué (CGW, GE) `[V]`. G8 et TG disent seulement de s'éloigner. Moitié de l'arène dans la foulée au premier passage (G8, DT, CB) `[V]`.
- Saut au bord : se placer contre ce bord, de part et d'autre (CGW, GE, G8, GR, TG, DT) `[V]`.
- Deux côtés reliés en violet : abri vers les côtés non reliés, entre boss et ronce (CGW, GE, G8) `[V]`. Avec la moitié de l'arène à partir du deuxième passage (G8, DT, CB) `[V]`.

Schémas : tailles d'après Action ; centre des ronces, des copies et des abris placé à titre d'exemple `[?]`.

## promesse1-sadique

- Deux signes : les deux tentacules, quatre coups à partager sur les DPS ; le corps, une ligne sur chacun ; un tentacule, la moitié (CGW, G8, GR) ; ordre au hasard au début (CGW, G8) `[V]`.
- Coups sur le tank : échange pendant l'incantation, ou invulnérabilité (CGW, G8, GR) ; ligne (CGW, G8), large (G8) `[V]`.
- Ronces : poussée depuis le centre, cercle sur chacun qui laisse une ronce, deux liens (la ronce vers le plus proche, et un tank ou soigneur avec un DPS) ; les groupes se croisent (CGW, G8, GR) `[V]`. Pas quatre ronces du même côté (CGW) `[R]` ; CGW conseille quatre paires, tank avec tank et soigneur avec soigneur. Diagonales ou est et ouest : deux méthodes (G8) ; la fiche dit la première, commune à CGW, G8 et GR. Sprint : GR `[R]`.
- Sauts au bord : cône, attaques sur tanks et soigneurs, cercle ; ou l'inverse (CGW, G8, GR, CB) `[V]`. L'attaque qui n'est pas venue d'abord vient ensuite (CGW, G8, GR). Cercle de 13 (données) ; CGW écrit 10. Cône dessiné à 130° comme en normal ; CGW écrit 120° en sadique `[?]`.
- Double : une moitié, puis partager ou s'écarter (CGW, G8, GR) `[V]`. Triple : puis la moitié opposée (CGW, G8, GR) `[V]`.
- Dalles : douze restantes (CGW ; macro de G8 et GR cohérente), deux joueurs la détruisent, 20 secondes au plus (CGW, G8) `[V]`. Chute retardée : bord violet 5 s avant (CGW) `[R]`.
- Quatre ennemis, recul des joueurs du nord, du sud, de l'est et de l'ouest (CGW, G8) ; cône devant chacun à la fin de l'effet de 15 secondes (CGW ; G8 et GR sans la durée) `[V]`.
- Anneau : près du boss ; puis moitié est ou ouest avec huit places ; puis à deux ou écartés ; puis très gros coup (CGW, G8, GR) `[V]`.
- Copies : trois moitiés, un huitième libre (CGW, G8, GR, CB) `[V]`. Une dizaine de secondes (données, CGW).
- Deuxième forêt : huit cercles après les liens, quatre proches et quatre loin (CGW, macros de G8 et GR) `[V]` ; puis un saut au hasard (CGW).
- Explosions et double en même temps : deux groupes de quatre, puis le second signe (CGW, G8) `[V]`.
- Fin : dalles, moitié puis partage ou écart, deux fois, limite vers 10 minutes (CGW, CB) `[V]`.

Schémas : places indicatives `[?]`. Celui des trois moitiés est un exemple construit d'après la règle (chacun frappe la même main), pas une capture.
