# Sources — fiche d'instance : troisième combat des Accords d'Éden

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Troisième des quatre combats du deuxième palier d'Éden, le raid à 8 joueurs de Shadowbringers (niveau 80, patch 5.2). Un seul boss, sur une plateforme carrée sans mur.

**`SPOILER`** : ce fichier nomme le combat, le boss, ses ennemis et des quêtes de la série. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Eden's Verse: Iconoclasm | https://ffxiv.consolegameswiki.com/wiki/Eden's_Verse:_Iconoclasm (`action=raw`, schéma E7N) | 2027-01-01 | combat de 5.2 | Déroulé du normal, quête, butin |
| CGW — Eden's Verse: Iconoclasm (Savage) | https://ffxiv.consolegameswiki.com/wiki/Eden's_Verse:_Iconoclasm_(Savage) (`action=raw`, quatre schémas) | 2027-01-01 | 5.2, Écho de 20 % à jour | Déroulé complet du sadique |
| CGW — Eden's Verse, Eden's Verse (Savage), Patch 5.2, 5.3, 6.0 | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | à jour de 5.31 | Déblocage, limites de butin |
| Prima Games — Eden's Verse: Iconoclasm Guide (Tim McDonald) | https://primagames.com/gaming/final-fantasy-xiv-eden-iconoclasm-guide | 2027-01-01 | 5.2 | Normal |
| Twinfinite — Eden's Verse Iconoclasm E7 Raid Guide (Zhiqing Wan) | https://twinfinite.net/guides/ffxiv-edens-verse-iconoclasm-e7-raid-guide/ | 2027-01-01 | 2020-02-20 (5.2) | Normal |
| Game Ranbu — エデン共鳴編【3層】 | https://gameranbu.jp/ff14/b38c5c9a89854cf0639f | 2027-01-01 | 5.2 | Normal, en japonais, dans l'ordre |
| Game Ranbu — エデン零式 共鳴編【3層】 | https://gameranbu.jp/ff14/224eaabcafc1504b8b68 | 2027-01-01 | 2020-02-26 (5.2) | Sadique, en japonais : ordre, placements |
| Wipe Co. — The Idol of Darkness (E7S) | https://sites.google.com/view/wipe-co/edens-verse/e7s | 2027-01-01 | 5.2 | Sadique : page de groupe, reprend des conseils de The Balance |
| cactbot, e7n et e7s (chronologies et alertes) | https://github.com/quisquous/cactbot/tree/main/ui/raidboss/data/05-shb/raid | 2027-01-01 | 5.2 et suivants | Outil tiers, lu pour l'ordre des attaques |
| ffxiv_bossmod, module E07TheIdolOfDarkness | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Shadowbringers/Raid | 2027-01-01 | 5.2 et suivants | Outil tiers, normal seul : formes, taille de l'arène, place des tours, longueur du saut |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/96ff35ae58b/ , `…/cfa4ab23330/` | 2027-01-01 | 7.58 | Boss, butin en français |
| Lodestone — notes 5.2, 5.21, 5.25, 5.3, 5.31, 5.35, 5.4, 5.41, 6.0 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/b0151eaed1faecb46061b947cf9c08bed75d230d` (5.2), `…/c2f8c5ba14d9cfaa09d5aab63c5c2da260eae21a` (5.3), `…/193fc17936818e36fb58224398aaabda0a6f6adc` (5.31), `…/230f6e0af3536f9a40654d783c8c2f1094131070` (5.4), `…/bb3c277326e77817273a0029760223422d86935a` (5.41), `…/bdd208b52ddababad086dc9679e96a8412962edf` (6.0) | 2027-01-01 | 5.2 à 6.0 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, DawnContent, Map, Quest, Action, Status, BNpcName, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/n4g7/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Non lu : Gamer Escape et le wiki Fandom (erreur 403), Digital Trends, la page du sadique sur The Balance et les vidéos citées par les guides. Les notes 5.45, 5.5 et postérieures à 6.0 n'ont pas été relues pour ce combat ; l'état actuel est lu dans les données et sur la fiche du Lodestone, à jour de 7.58.

## accords3-notes

Notes officielles `[O]` :

- 5.2 : ajout du palier, niveau 80, niveau d'objet 455 ou plus, 8 joueurs, 90 minutes. Quête demandée : « Away with the Faerie ». Les coffres donnent des jetons à échanger auprès de Ghul Gul, Amh Araeng (X:26.6 Y:16.4), ou de Yhal Yal, Eulmore (X:10.0 Y:11.5) ; un jeton par combat et par semaine à la sortie.
- 5.2, sadique : niveau d'objet 480 ou plus pour ce combat ; outil de raid (*Raid Finder*) seulement ; il faut parler à Lewrey, Amh Araeng (X:26.8 Y:16.4), après une quête dont la note masque le nom.
- 5.3 : fin de la limite par semaine sur les récompenses du normal (sauf un objet du quatrième combat).
- 5.31, sadique : deux coffres toujours présents, plus de limite par semaine ni sur les coffres ni sur l'entrée, accès direct à n'importe quel combat du palier.
- 5.4, sadique : passage de l'outil de raid à l'outil de mission (*Duty Finder*).
- 5.41, sadique : Écho de 10 % (PV, dégâts, soins), sans hausse après une défaite. La hausse à 20 % n'a pas été retrouvée dans les notes lues ; les données donnent 20 (InstanceContentBuff 6, 0 par défaite), le Lodestone écrit « L'Écho : utilisé par défaut » et CGW donne 20.
- 6.0 : les missions de 5.x acceptent l'option « Sans restriction » (*Unrestricted Party* ; `AllowUndersized` à vrai pour ce combat).
- Aucune des notes lues ne retouche les mécaniques de ce combat.

État en 7.58 `[O]` : les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `HighEndDuty` à faux, `WeekRestriction` à 0. Le champ `ReqInstance` du sadique vaut encore 30089, le premier combat sadique du palier : la note 5.31 annonce pourtant l'accès direct ; la fiche suit la note, et le rôle actuel de ce champ n'est pas connu `[?]`.

## accords3-noms

Missions `[O]` (ContentFinderCondition) : 726 « Les Accords d'Éden - Iconoclasme » (*Eden's Verse: Iconoclasm*), niveau 80, IL 455, dans la mission aléatoire des raids normaux ; 727, la même « (sadique) », IL 480. 8 joueurs, 90 minutes. Pas de Renforts : aucune ligne de DawnContent ne cite ces missions. Plafond d'équipement : `ItemLevelSync` à 0, mais le niveau 80 plafonne à 530 (ParamGrow, `ItemLevelSync`).

Boss : « Vaincre l'idole des Ténèbres » (*Defeat the Idol of Darkness*, InstanceContentTextData 24600, BNpcName 9298), le même dans les deux versions, et la fiche du Lodestone le nomme aussi `[O]`. `SPOILER` : la description officielle dit d'où il vient et à quel personnage il est lié.

Ce que la fiche tait ou masque :

- le titre de la mission et le nom du boss, masqués par les champs prévus ;
- la quête « Perdue dans les Ténèbres » (*Heart of Darkness*, 69326), son PNJ (Thancred) et son lieu ; les PNJ des quêtes voisines (Gaïa, Urianger, Ryne) ;
- le nom de l'arène, « Pont supérieur d'Éden » (*The Halo*) ;
- les ennemis : « nuée d'idolâtries impardonnables » (*Unforgiven Idolatry*), « vol d'idolâtries impardonnables » (*Idolatry*) et le troisième du sadique (*Blasphemy*) : la fiche dit « une nuée » ;
- les états « Corruption de Lumière » (*Astral Effect*, 2238) et « Corruption de Ténèbres » (*Umbral Effect*, 2239), qui reprennent un mot du nom du boss : la fiche dit « clair » et « sombre » ;
- « Mécanisme de défense » (*Unearned Envy*) : décrit sans être nommé.

Déblocage du normal :

- La série commence par « Le vrai visage du premier reflet » (*In the Middle of Nowhere*, 68791), au Cristarium, après la dernière quête d'épopée de la 5.0 `[O]`, confirmé par la base (`game.extensions.shadowbringers.deblocages`) `[V]`.
- « Nouvelles inconnues » (*Away with the Faerie*, 69323), Yalfort, Amh Araeng, niveau 80, demande « À la recherche de sa propre voie » (*The Next Piece of the Puzzle*, 68796), fin du premier palier `[O]`, confirmé par CGW et la note 5.2 `[V]`.
- 69324 « Tonnerre sur la plaine » porte la mission 30088 (premier combat), 69325 « Tempête ardente » la 30090 (deuxième), 69326 la 30092 (celui-ci), 69327 « De glace et de Lumière » la 30094 (quatrième) ; chacune demande la précédente `[O]`. CGW nomme la même quête pour ce combat `[V]`.

Déblocage du sadique : aucune de ces quêtes ne porte la mission 30093 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Lewrey `[O]`, après « Jardin d'espoir » (*Life Finds a Way*, 69328), la quête qui suit le quatrième combat normal (CGW ; enchaînement dans les données) `[V]`.

Carte `[O]` : n4g7/00, SizeFactor 400, un carré clair centré, de 7,8 % de côté, soit 40 unités. CGW et ffxiv_bossmod donnent la même taille `[V]` ; damier de 4 × 4 cases, aucun mur, tomber tue mais le joueur peut être ressuscité ensuite (CGW) `[R]`.

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Onde de néant | Empty Wave | 19538, 19594, 19632 | toute l'arène |
| Poinçon clair-obscur | Unshadowed Stake | 19537, 19592 | annonce ; lignes « Poinçon ténébreux » (*Stygian Stake*) et, en sadique, « Poinçon immaculé » (*Silver Stake*), larges de 6 |
| Ordre de déferlement | Words of Motion | 19499 | annonce des couloirs |
| Déferlement immaculé / ténébreux | Light's Course / Dark's Course | 19516, 19517 et suivants | ligne de 50, large de 10 |
| Brèche dimensionnelle | Betwixt Worlds | 19704, 19705, 19563 | portails ; murs en sadique |
| Translation forcée | Away with Thee | 19513, 20094 | états « Translation avant / arrière / gauche / droite » (2240 à 2243) |
| Murmuration du crépuscule | False Twilight | 19545 | cercles « Épée ténébreuse » (*Stygian Sword*), rayon 6 |
| Pilon immaculé | Silver Sledge | 19540, 19495, 19597 | partage, rayon 6 |
| Transition élémentaire | Unjoined Aspect | 19515, 19578 | couleur des joueurs |
| Ordre d'attaque-surprise | Words of Night | 19500 | annonce des volées de couleur |
| Murmuration offensive | Strength in Numbers | 19532, 19568 / 19533, 19569 | anneau de 20 / cercle de 12 ; affiché au sol en normal seulement |
| Trait immaculé | Silver Shot | 20093, 19602 | cercle par joueur, rayon 6 |
| Explosion | Explosion | 19531, 19567 | toute l'arène |
| Déluge de néant | Empty Flood | 20052, 20053 | toute l'arène |
| Brûlure ténébreuse / Calcination ténébreuse | Black Smoke / Black Blaze | 19542 / 19543 | tour, rayon 5 / échec, toute l'arène |
| Ordre de visée | Words of Spite | 19503 | lignes « Flot d'énergie » (*Fate's Course*), larges de 10 |
| Murmuration du jour polaire | False Moonlight | 19608 | cercles de rayon 6, puis flaques de rayon 6 |
| Murmuration de la nuit polaire | False Midnight | 19609 | cercles de rayon 6 |
| Murmuration de l'aube | False Dawn | 19610 | cercles de rayon 6, puis « Lance immaculée / ténébreuse » (*Silver / Stygian Spear*), rayon 6 |
| Remous destructeurs | Overwhelming Force | 19571 | ligne large de 4, affichée |
| Lumière destructrice | Insatiable Light | 19565 | partage, rayon 6 |
| Plénitude lumineuse | Advent of Light | 19566 | toute l'arène, interruptible |
| Ordre d'assaut | Words of Unity | 19501 | « Flot immaculé / ténébreux » (*Boundless Light / Dark*), ligne large de 10 |
| Ordre d'encerclement | Words of Entrapment | 19502 | lignes, et tours de rayon 5 |
| Plongeon de la nuée | Crusade | 19544, 19574 | toute l'arène, rayon 6 au centre |
| Ordre de virevolte | Words of Fervor | 19579 | « Légère collision » (*Paper Cut*), cercles mobiles de rayon 4 |
| Couronne triple | Threefold Grace | 19582 | anneaux larges de 5 à 13, jusqu'à 11, 16 et 29 unités du centre |

Compétences de joueur `[O]` : Interjection (*Interject*, 7538), tanks ; Écorche-tête (*Head Graze*, 7551), DPS à distance physiques (ClassJobCategory).

Butin (Lodestone) `[O]` : normal, 10 mémoquartz poétiques et des jetons « … antique des Accords » ; sadique, 15 mémoquartz poétiques, un « Codex des Accords - Tome 3 » et deux coffres avec l'équipement « des chœurs édéniques », niveau d'objet 500 (jambes dans le premier ; tête, mains ou pieds dans le second).

## accords3-normal

CGW = Console Games Wiki, PG = Prima Games, TF = Twinfinite, GR = Game Ranbu, CB = cactbot, BM = ffxiv_bossmod. « Les quatre » : CGW, PG, TF et GR.

- Onde de néant : dégâts sur tous (les quatre) `[V]`. Poinçon clair-obscur : ligne sur le tank relié, l'éloigner du groupe (les quatre) `[V]`.
- Couloirs : deux nuées puis deux autres, chacune sa colonne, dans l'ordre d'apparition ; passer dans une colonne déjà tirée (les quatre) `[V]`.
- Portails : deux au milieu, d'autres sur un côté (CGW, GR : est ou ouest) ; l'attaque ressort par la même couleur, dans l'ordre d'entrée (CGW, PG, GR) `[V]`. TF écrit que le rouge tire toujours en premier : isolé, écarté. Deux entrées et quatre sorties (PG) ; les sorties n'ont pas d'affichage au sol (données). Deux fois de suite (CB) `[R]`. Place des deux portails d'entrée : au centre de l'arène (CGW), au milieu la première fois seulement (PG), au sud (GR) ; les données ont une ligne de 25 unités (20067) au lieu de 50 (19516), que CB place dans les deux premières séries. La fiche dit « dans les deux colonnes du milieu », vrai dans tous les cas. CGW ne cite que deux portails de sortie sur ces séries, PG quatre : le schéma en dessine quatre `[?]`.
- Translation forcée : départ forcé vers le second cercle, qui tourne avec le joueur (les quatre) `[V]` ; 15 unités (BM ; CGW pour le sadique) `[V]`.
- Murmuration du crépuscule : cercles, puis deux marqueurs de partage, 4 et 4 (les quatre) ; ne pas cumuler les deux (CGW, TF, GR) `[V]`.
- Couleurs : prendre la couleur opposée, l'état s'inverse, la mauvaise couleur est presque toujours mortelle (les quatre ; environ 250 000 dégâts selon PG) `[V]`. Trois volées (CGW, CB) `[V]`. PG et CB (CGW pour le sadique) : les quatre nuées partent ensemble ; GR les dit successives, écarté.
- Deux nuées : un tank chacune, réunies au centre ou aux coins (PG ; CGW pour l'empilement) ; Explosion mortelle au-delà d'un temps limite ; Déluge de néant ensuite (CGW, PG, GR) `[V]`.
- Saut et anneau, puis cercles sur chacun et cercle plein des nuées (CGW, GR, BM ; PG ne cite que l'anneau) `[V]`. Anneau libre jusqu'à 8 unités (BM) `[R]`.
- Couleurs et portails : schéma et astuce de CGW ; GR, PG et CB pour la double volée `[V]`. L'astuce a été vérifiée par raisonnement sur le schéma de CGW : après le premier coup la couleur s'inverse, et l'autre couleur est entrée dans l'autre portail. La volée simple qui suit vient de CB et de PG `[V]`.
- Tours : deux, au moins un joueur dans chacune (CGW, PG, GR) `[V]` ; au nord et au sud (CGW), à 7 unités du centre (BM) `[R]`.
- Suite en boucle : ordre de CB et de GR `[V]`.

Schémas : les places des joueurs sont indicatives `[?]`. Celui de « Couleurs et portails » reprend l'exemple de CGW.

## accords3-sadique

CGW, GR, CB comme ci-dessus ; WC = Wipe Co. « Les trois » : CGW, GR et WC.

- Poinçon clair-obscur : deux lignes, invincibilité ou échange de place des tanks (les trois) `[V]`.
- Portails : se tenir sur une colonne du bord, lire l'ordre d'entrée puis celui de l'ouest ; trois sorties (CGW, WC ; GR reste près du centre) `[V]`. À l'est, toujours rouge, bleu, rouge, bleu du nord au sud (CGW) `[R]` ; au sud, rouge à l'ouest et bleu à l'est (GR) `[R]`, non repris.
- Murs : deux murs mortels, se grouper au centre, recul de 10 unités (CGW, GR) ; DPS des nuées du bord au coin nord opposé, ceux du milieu au sud, paires tank et soigneur à l'ouest et à l'est (CGW, WC ; GR place aussi les paires à l'ouest et à l'est, les DPS autour) `[V]`. Cesser d'attaquer avant le saut (GR) `[R]`. Place des murs mesurée sur l'image de CGW `[R]`.
- Flaques : cercles au centre, puis huit flaques, tanks au nord et soigneurs au sud (WC, GR ; image de CGW) ; colonnes du bord puis du milieu (CGW, GR) `[V]`. La première volée et la pose des flaques tombent au même instant (CB) : la fiche les place juste à côté de la colonne du bord. Durée des flaques inconnue `[?]`.
- Retour au centre : colonnes du milieu puis du bord ; cercles sur tanks et soigneurs, partage sur un DPS ; tanks au nord, soigneurs au sud, DPS ensemble (WC, GR ; CGW sans les places) `[V]`.
- Trois nuées : séparées, tourner selon le sens de celle du nord, tuer d'abord les deux autres (les trois), presque en même temps (CGW, WC) `[V]`. Deux minutes, puis 25 secondes pour la dernière ; 8 secondes entre les deux premières (CGW) `[R]`.
- Lignes, partage, interruption par Interjection ou Écorche-tête (CGW, GR) `[V]`.
- Murmuration offensive : verticale = anneau, horizontale = cercle ; deux anneaux, puis un de chaque (CGW, WC ; GR et CB pour la forme) `[V]`. CGW donne un cercle de 10 et un anneau de 15, les données 12 et 20.
- Dernière nuée : six coups sur tous (CGW, CB) ; Déluge de néant (les trois) `[V]`.
- Ordre d'assaut : tanks au lien, devant, groupe derrière, côté opposé à sa couleur (les trois) `[V]`. CGW : la répartition sépare les deux tanks et les deux soigneurs `[R]`.
- Ordre d'encerclement : tanks et soigneurs aux nuées, DPS aux tours (GR, WC ; proposé aussi par CGW) ; tanks au nord-est, soigneurs au sud-ouest (GR, WC) ; se décaler vers sa gauche, face à la nuée (CGW ; WC : sens inverse des aiguilles d'une montre) `[V]`.
- Couleurs et portails : quatre coups ; portail le plus au nord à l'ouest, bleu : même rangée, rouge : changer (CGW, GR ; WC dit la même chose en comparant l'ouest à l'est) `[V]`. Cercles au centre, puis cercle par joueur de sa propre couleur (les trois) `[V]`.
- Plongeon de la nuée : cercle bleu de rayon 6 au centre (données, GR, CB), à éviter (CB), recul de 15 unités (CGW), non annulable (GR, WC, CB), vers un coin (CGW, WC, CB) `[V]`.
- Ordre de virevolte : trois secteurs, tanks au sud, clairs au nord-ouest, sombres au nord-est (les trois) ; couleur des orbes (CGW) ; une orbe oubliée tue le groupe (CGW, WC) `[V]`. Ordre des joueurs, soigneur d'abord (GR, WC) `[V]`. Une orbe blanche par tank : déduit de l'inversion des couleurs.
- Couronne triple : anneau de la couleur opposée, trois fois (CGW, WC, CB) `[V]`. GR cite aussi une couronne double dans la seconde série ; CGW et CB donnent trois couronnes les deux fois.
- Seconde série identique, puis Onde de néant à répétition et Déluge de néant mortel (CGW, WC ; CB pour la série) `[V]`. Combat de 11 min 30 s (CGW), 11 min 52 s (WC) `[R]`.

Schémas : les places des joueurs et des nuées sont indicatives `[?]` ; les couleurs des nuées, des tours et des portails sont des exemples. Les orbes suivent l'image de CGW.
