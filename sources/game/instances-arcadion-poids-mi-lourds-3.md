# Sources — fiche d'instance : Poids mi-lourds CCA - match 3

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Troisième des quatre combats du premier palier de l'Arcadion, le raid à 8 joueurs de Dawntrail (niveau 100). Un seul adversaire, sur un ring carré entouré de feu.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — AAC Light-heavyweight M3 | https://ffxiv.consolegameswiki.com/wiki/AAC_Light-heavyweight_M3 (`action=raw`) | 2027-01-01 | combat de 7.01 | Déroulé du normal, butin |
| CGW — AAC Light-heavyweight M3 (Savage) | https://ffxiv.consolegameswiki.com/wiki/AAC_Light-heavyweight_M3_(Savage) (`action=raw`) | 2027-01-01 | Écho de 20 %, donc à jour de 7.3 | Stratégie complète du sadique |
| CGW — AAC Light-heavyweight Tier, AAC Light-heavyweight Tier (Savage) | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | 7.18 | Déblocage, butin |
| Icy Veins — AAC Light-heavyweight M3 Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-light-heavyweight-m3-normal-raid-guide | 2027-01-01 | 2024-07-16 (7.01) | Normal |
| Icy Veins — AAC Light-heavyweight M3 Savage Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-light-heavyweight-m3-savage-raid-guide | 2027-01-01 | 2024-08-05 (7.05) | Sadique, avec schémas |
| Gamer Escape — FFXIV Dawntrail Guide: AAC Light-heavyweight M3 (Michelle Folts) | https://gamerescape.com/2024/07/21/ffxiv-dawntrail-guide-aac-light-heavyweight-m3/ | 2027-01-01 | 2024-07-21 (7.01) | Normal, dans l'ordre du combat |
| Game8 — ライトヘビー級3層ノーマルの攻略 | https://game8.jp/ff14/625674 | 2027-01-01 | combat de 7.01 | Normal, en japonais |
| Game8 — アルカディア零式3層の攻略 | https://game8.jp/ff14/630870 | 2027-01-01 | mis à jour le 2026-03-12 | Sadique, en japonais |
| Game8 (anglais) — M3 Raid Guide (Normal), (Savage) | https://game8.co/games/Final-Fantasy-XIV/archives/463139 , `…/463430` | 2027-01-01 | 7.05 | Même rédaction que Game8 japonais pour le sadique : ne compte pas comme source indépendante |
| The Escapist — M3 Savage guide, timeline (Patrick Souza) | https://www.escapistmagazine.com/ffxiv-arcadion-aac-light-heavyweight-m3-savage-guide-timeline/ | 2027-01-01 | 7.05 | Sadique, minutage |
| Prima Games — M3S raid guide | https://primagames.com/gaming/ffxiv-m3s-raid-guide-aac-light-heavyweight-m3-savage-mechanics-and-rewards | 2027-01-01 | 7.05 | Sadique |
| ClutchPoints — Arcadion M3 Guide | https://clutchpoints.com/arcadion-m3-guide-brute-bomber-raid-mechanics-in-ffxiv | 2027-01-01 | 7.01 | Normal, proche du texte de CGW : appui secondaire |
| bossmod (awgil), modules du normal et du sadique | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Dawntrail | 2027-01-01 | branche principale | Relevé du combat : ordre, tailles, positions des tours, dimensions du ring |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/107e7c1240f/ , `…/c0e63a9310f/` | 2027-01-01 | 7.58 | Boss, butin en français |
| Lodestone — notes 7.0 à 7.58 (texte anglais), toutes celles de la liste | https://na.finalfantasyxiv.com/lodestone/special/patchnote_log/ ; utiles : `https://na.finalfantasyxiv.com/lodestone/topics/detail/0ad1ca4bbafeb2ee244994bee15b3a74c0278e1d/` (7.01), `…/3a247a30e096e56b701157cd9fb903299a244c2f/` (7.05), `…/9b42b2425f3a680caea3281ccd65c99677cb00e2/` (7.1), `…/5bf940a5cc288227434e21754f89eceb44805977/` (7.18), `…/3c4910f373e497acd3428c37f6358e341e4cc06d/` (7.2), `…/6f824223a7e10da7b9b7dfc84f626d10d4df88b3/` (7.21), `…/3c12f110983c5f4288d43aa5ac2ed3c022a75b48/` (7.25), `…/c04405c6cbe8519a0b6c8aa5e4d88a5d447419c9/` (7.3) | 2027-01-01 | 7.0 à 7.58 | Accès, butin, Écho ; recherche du nom du palier et du boss dans chacune |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentBuff, InstanceContentTextData, TerritoryType, Map, Quest, Action, Status, BNpcName, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/x6r3/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Trouvé mais non lisible : VideoGamesChronicle (page protégée).

## match3-notes

Notes officielles `[O]` :

- 7.01 : ajout du palier, niveau 100, niveau d'objet 685 ou plus, 8 joueurs, 90 minutes ; il faut d'abord la quête « A New Challenger Appears ». Les coffres donnent des jetons à échanger auprès de Hhihwi, Solution Neuf (X:8.7 Y:13.4), un par match et par semaine à l'époque.
- 7.05, sadique : niveau d'objet 710 ou plus pour ce match, 90 minutes. À l'origine, inscription par l'outil de raid seulement, et une récompense par semaine. On y accède en parlant à Gabbro, Solution Neuf (X:22.3 Y:17.1), après la quête « The Neoteric Witch » (70501, match 4).
- 7.1 : la limite hebdomadaire sur les récompenses du palier normal est supprimée, sauf pour la récompense de fin du match 4 (libérée en 7.18).
- 7.18 : en sadique, plus de limite hebdomadaire d'entrée ni de butin, coffres toujours complets, et les joueurs peuvent aller directement à n'importe quel match.
- 7.2 : les quatre matchs sadiques passent dans l'outil de mission (*Duty Finder*).
- 7.21, 7.25, 7.3 : l'Écho s'applique au sadique, 10 % puis 15 % puis 20 % (PV, dégâts, soins), dès le début du combat, sans augmenter après une défaite. Les données le confirment en 7.58 (InstanceContentBuff 6 : 20 ; 0 pour le normal).
- 7.31 à 7.58 : rien sur ce palier, hormis un kit de portrait au nom du boss (7.5). Aucune note lue ne retouche les mécaniques de ce combat.

Le CGW date de la 7.18 la fin de toute limite du palier normal : c'est la date de la dernière, celle du match 4 ; les jetons du match 3 sont libres depuis la 7.1 `[O]`.

Les données (InstanceContent, champ `ReqInstance`) rattachent les sadiques 2, 3 et 4 au sadique 1 (30136). La note 7.18 dit que l'accès est direct : la fiche la suit.

## match3-noms

Missions `[O]` (ContentFinderCondition) : 989 « Poids mi-lourds CCA - match 3 », niveau 100, IL 685, outil de mission et mission aléatoire des raids normaux ; 990 « Poids mi-lourds CCA - match 3 (sadique) », niveau 100, IL 710, outil de mission (`IsInDutyFinder` vrai). 8 joueurs, 90 minutes. Plafond d'équipement : `ItemLevelSync` à 0, et la valeur de ParamGrow au niveau 100 (690) est inférieure au minimum du sadique ; le plafond réel n'est donc pas établi `[?]`, la fiche n'en parle pas.

Adversaire : « Vaincre Brute Bomber » (InstanceContentTextData 40200, les deux versions), BNpcName 13356, même nom en anglais ; la fiche du Lodestone le nomme aussi `[O]`. C'est un nom de scène, annoncé par la description officielle de la mission : il n'est pas masqué.

Déblocage du normal `[O]` (feuille Quest) :

- 70496 « Le nouveau challenger de l'Arcadion » (*A New Challenger Appears*), niveau 100, homme au chapeau de cow-boy, Solution Neuf, X:19.2 Y:18.8 (calculé des données ; CGW et Icy Veins écrivent X:19.1) ; demande 70495, la dernière quête de l'épopée à la sortie de Dawntrail.
- 70497 ouvre le match 1 (30135), 70498 le match 2 (30137), 70499 n'a pas de combat ; chacune demande la précédente, dans les Locaux de la Société de l'Arcadion (*Greenroom*).
- 70500 « Une brute explosive et sans scrupules » (*Vile Heat*), Yaana, même lieu, demande 70499 ; c'est elle qui porte la mission (INSTANCEDUNGEON0 = 30139). Icy Veins l'appelle par erreur la deuxième quête de la série.

Déblocage du sadique : aucune quête de la suite (70496 à 70501) ne porte la mission 30140 `[O]`, donc pas d'entrée au catalogue du site. Parler à Gabbro, Solution Neuf (X:22.3 Y:17.1), après avoir fini le palier en normal (quête 70501, match 4) : note 7.05 `[O]`, CGW et Icy Veins.

Carte `[O]` : x6r3/00 (« Ring du Bombardement brutal »), SizeFactor 400. Le carré clair va de 43,2 % à 56,8 %, soit 70 unités de côté. Le ring praticable n'en fait que 30 d'après bossmod `[R]`, confirmé par les schémas d'Icy Veins (bombes à 7,3 et 8,9 unités du centre pour un rayon d'explosion de 8) ; le reste est le bord en feu.

Attaques `[O]` (Action ; taille en unités du jeu, N = normal, S = sadique) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Impact brutal | Brutal Impact | N 37846, 37847 ; S 37925, 37926 | tout le terrain |
| Sandwich de poings | Knuckle Sandwich | N 37845 ; S 37923, 37924 | cercle de 6, à partager |
| Lariat brutal | Brutal Lariat | N 39636 à 39639 | bande, largeur 34 |
| Combo de lariats | Lariat Combo | N 39644 à 39655 ; S 39656 à 39667, 39724 à 39735, 39896 à 39920 | bande, largeur 34, deux fois |
| Vapeur venimeuse | Murderous Mist | N 37813 ; S 37886, 39895 | cône de 40 (270° d'après bossmod) |
| Bombardement brutal | Barbarous Barrage | N 37810 ; S 37883 | tours de rayon 4 |
| Toupie enflammée | Fire Spin | N 37840 à 37842, 39768, 39769 | cône de 40 (60° d'après bossmod), huit fois |
| Toupie infernale | Infernal Spin | N 39746 à 39748, 39770, 39771 ; S 37916 à 37918 | même cône |
| Pluie explosive | Explosive Rain | N 37837 à 37839, 38541 ; S 37910 à 37915 | cercle de 8, anneaux jusqu'à 16 puis 24 ; cercles de 6 sur les joueurs |
| Bombos à mèche | Fuses of Fury | N 37814 ; S 37887 | bombes |
| Auto-destruction | Self-destruct | N 37816, 37817 ; S 37889, 37890 | cercle de 8 |
| Dopage | Doping Draught | N 37822 ; S 37895, 37927, 39320 | renforce le boss |
| Brûlure brutale | Brutal Burn | N 37928, 37929 | cercle de 6, à partager |
| Quadruple lariat, Octuple lariat | Quadruple Lariat, Octuple Lariat | S 37848 à 37851, 37864 à 37867 | cercle de 10, ou tout sauf 10 |
| Lariat embrasé | Blazing Lariat | S 37852, 37853 | cônes (45° seul, 20° par paires, d'après bossmod) |
| Quadruple explongeon, Octuple explongeon | Quadroboom Dive, Octoboom Dive | S 37854 à 37857, 37868, 37869, 37877, 37878 | dégâts selon la distance, ou projection |
| Explongeon | Diveboom | S 37858, 37859 | cercle de 5 |
| Combat d'équipe | Tag Team | S 37863 | deux doubles |
| Chaîne de la mort | Chain Deathmatch | S 37861, 37862 | chaînes |
| Bombos à mèche sadiques | Final Fusedown | S 37894 | bombes et mèches sur les joueurs |
| Explosion (joueurs) | Explosion | S 37892, 37893 | cercle de 6 |
| Champs de mèches | Fusefield | S 37870 | huit mèches |
| Feu brutal | Bombarian Flame | S 37871 | allume les mèches |
| Explosion de mana | Mana Explosion | S 37875, 39527 | tout le terrain |
| Nova de mèches | Fuseflare | S 37874 | tout le terrain, fin du combat |
| Quadruple spéciale brutale, Octuple spéciale brutale | Quadroboom Bombarian Special, Octoboom Bombarian Special | S 37898, 38738, 37899 à 37908 | tout le terrain, cercle de 10, puis tout sauf 6 ; à la fin, cercle de 8 au centre et projection de 10 (BM) |
| Fixation de bombo à mèche | Fuse or Foe | S 37891 | mèches sur les joueurs |
| Spéciale brutale ultime | Special Bombarian Special | S 37931 à 37941 | fin du combat |

États `[O]` (Status) : Chaîne de la mort (*Chain Deathmatch*, 4019 : la première attaque de l'adversaire désigné fait moins mal, et on tombe si on n'en subit aucune), Bombarium (4020 : on tombe à la fin du compte à rebours ; toucher une flamme le retire), Surdopage (*Dangerously Doped*, 4022), Mégadopage (*Doped and Detonative*, 4023).

Butin (Lodestone) `[O]` : normal, 10 mémoquartz mathématiques et 5 mnémoniques, jetons « Holo-… des poids mi-lourds » (casque, armure, gantelet, jambard, accessoire), rouleau d'orchestrion « Burning Souls » ; sadique, 15 mémoquartz mnémoniques, un « Registre des poids mi-lourds - tome 3 », coffres d'équipement de torse et de jambes de niveau d'objet 730, deux matériaux de renforcement.

## match3-normal

CGW = Console Games Wiki, IV = Icy Veins, GE = Gamer Escape, G8 = Game8, BM = bossmod.

- Ring carré entouré de feu, qui brûle (CGW, IV, GE) `[V]`.
- Impact brutal : quatre coups (CGW, IV, GE, BM), six après le dopage (les mêmes) `[V]`.
- Sandwich de poings : coup partagé entre les deux tanks (tous) `[V]`. Cible : le second tank pour CGW et Game8 anglais ; les autres ne le disent pas. La fiche dit « un des deux tanks ».
- Lariat brutal : un bras brille, la charge couvre ce côté et toute la largeur du boss (CGW, IV, GE, G8) `[V]`. Il reste 10 unités sur 30 d'après les tailles de BM, et deux tiers du ring frappés d'après CGW (sadique) `[V]`. Deux fois de suite au début, puis une fois entre les deux séries de bombes : BM `[R]`.
- Vapeur venimeuse : seul le dos du boss est sûr (tous) `[V]` ; poison retiré par Guérison (*Esuna*) (IV, GE) `[V]`.
- Bombardement brutal : quatre tours, un joueur au moins par tour (CGW, GE, G8), projection depuis le centre de la tour, vers le côté opposé du ring (CGW, IV, GE, G8) ; on peut l'annuler (les quatre) `[V]`. Positions à 6 unités du centre sur chaque axe et projection de 22 : BM `[R]`.
- Toupie enflammée : un tour complet, sens indiqué par des flèches (CGW, GE, G8, IV), le suivre par derrière (GE, G8, CGW) `[V]`. Couleur des flèches selon le sens : GE seul, omise.
- Bombos à mèche : courtes puis longues, se tenir près des longues puis entrer (tous) `[V]` ; huit bombes, moitié-moitié (GE, BM) `[V]`. Leur disposition en normal n'est pas documentée : pas de schéma.
- Combo de lariats : la seconde charge peut viser le même côté du ring ou l'autre (CGW, GE, G8) `[V]`.
- Brûlure brutale puis Impact brutal à six coups (GE, IV, G8, BM) `[V]`.
- Toupie infernale : cône, cercle puis deux anneaux (CGW, GE, G8, BM) ; va-et-vient (GE, G8, IV) `[V]` ; deux séries (BM ; G8 parle de répétition) `[V]`. Trois vagues de cercles (CGW, GE) `[V]` ; quatre cercles par vague : GE seul, omis. Combo de lariats aussitôt (IV, GE, G8, BM) `[V]`.
- Bombes et Combo de lariats : les longues explosent avec la première charge (CGW, G8, Game8 anglais) `[V]`. IV conseille le trou le plus près du boss : non repris, faute de recoupement.
- Tours et bombes, puis Vapeur venimeuse (CGW, IV, GE, G8) `[V]`.
- Ensuite Brûlure brutale et Impact brutal (IV, GE) `[V]`, Sandwich de poings (GE) `[R]`. Reprise à Toupie infernale (IV, GE) `[V]`.

## match3-sadique

CGW, IV, G8 et BM comme ci-dessus ; ES = The Escapist, PG = Prima Games.

- Feu du bord mortel (CGW, IV) `[V]`. Places : tanks et soigneurs aux points cardinaux, DPS en diagonale (CGW, IV, G8) `[V]`.
- Impact brutal et Sandwich de poings : quatre, six, huit coups (CGW, IV, G8, ES, BM) ; cinq Sandwich de poings (IV, ES, BM) ; invulnérabilité possible, conseillée à huit coups (CGW, G8, IV) `[V]`. Lancée tard (CGW) `[R]`.
- Quadruple ou octuple lariat : cercle autour du boss, cônes par paires ou par joueur (tous) `[V]` ; cône des paires très fin (CGW, G8) `[V]` ; le cercle tue (CGW) `[R]`.
- Quadruple ou octuple explongeon : dégâts selon la distance au bord visé, puis paires ou seul (tous) ; paires tank et corps à corps, soigneur et distance (CGW, IV, G8) `[V]`.
- Bombardement brutal : deux tours à quatre, quatre à deux, une à huit (tous) ; répartition nord ou ouest, sud ou est (CGW, G8, ES ; IV propose aussi nord ou est) ; dos du boss à la fin (tous) `[V]`. Qui part à gauche et qui part à droite varie (par équipe chez CGW, G8 et ES, par rôle chez IV) : la fiche dit seulement deux par coin. Positions à 11 unités : BM `[R]`.
- Dopage : bras en feu, anneau au lieu du cercle, projection au lieu de la distance (tous) ; toujours en feu la première fois, puis au hasard (CGW, G8, BM ; ES dit le hasard après la cinquième utilisation) `[V]`. IV écrit que le premier lariat après le dopage est encore un cercle : erreur, contredite par CGW, G8, ES et BM.
- Combat d'équipe et Chaîne de la mort : deux doubles sur deux bords voisins, chaîne visible du seul joueur, subir la première charge du sien et éviter l'autre (tous) ; coin sûr ensuite : celui que les deux ont frappé (CGW, IV, G8, ES) `[V]`. Le schéma suit l'exemple d'IV : doubles au nord et à l'ouest, coin sud-est.
- Bombos à mèche sadiques : mèche des joueurs par groupe de rôles (tous) ; courtes près des bombes longues, longues près du centre, puis échange (tous) `[V]`. Place d'attente côté des trois longues, puis de l'autre côté (CGW, IV) `[V]`. Disposition du schéma : image d'IV, conforme à la description de CGW `[V]`.
- Champs de mèches : quatre courtes, quatre longues, comptes à rebours de 26 et 44 secondes (CGW, IV ; 25 et 44 pour G8, 25 et 43 pour ES, 23 et 45 pour PG) ; une à la fois, courtes d'abord, dégâts et fragilité à chaque fois, groupe perdu si une étincelle atteint le centre (CGW, IV, G8, PG) `[V]`. Deux secondes de fragilité : CGW `[R]`. Toucher une seconde étincelle tue (CGW, BM) `[V]`. La flaque tue (IV, G8) ou brûle (CGW, ES) : la fiche dit de ne pas y entrer. L'ordre des joueurs varie : non donné. La fin du compte à rebours tue (IV, statut 4020) `[V]`.
- Spéciale brutale : cinq coups avant le cercle (CGW, G8, BM ; quatre pour IV, ES et PG), cercle, petit disque sûr, projection depuis le centre vers un coin, paires ou seul (CGW, G8, IV, PG) `[V]`. La chute frappe aussi le centre : IV dit de ne pas y rester, la feuille Action 37907 et BM donnent un cercle de 8 `[V]`.
- Bombos à mèche et Combat d'équipe : bombes d'abord, puis être touché par le boss et par son double (CGW, IV, G8, ES) `[V]` ; même disposition des bombes (IV, CGW) `[V]`.
- Fixation de bombo à mèche : la longueur des mèches ne compte pas (CGW, G8), esquive puis places (CGW, IV, G8, ES), tanks et corps à corps aux points cardinaux, soigneurs et distance dans les coins (CGW, IV), traverser par le milieu (CGW, IV) `[V]`. G8 répartit les coins autrement (DPS à distance au nord, soigneurs au sud) : le schéma suit cette disposition. Les derniers anneaux tombent pendant les explosions : petits pas autour de sa place (IV, G8) `[V]`.
- Seconde série de tours : boss au milieu d'un bord, Combo de lariats, projection vers un coin à l'opposé du bras (CGW, IV) `[V]`.
- Fin : Sandwich de poings, Dopage, Spéciale brutale ultime (CGW, IV, ES, BM) `[V]` ; entre 11 min 10 s et 11 min 20 s (IV, ES) `[V]`.
