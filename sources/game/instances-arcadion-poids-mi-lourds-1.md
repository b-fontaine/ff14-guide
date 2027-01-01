# Sources — fiche d'instance : Poids mi-lourds CCA - match 1

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Tout premier combat de l'Arcadion, le raid à 8 joueurs de Dawntrail (niveau 100, patch 7.01 ; sadique au patch 7.05). Un seul adversaire, sur un ring de 4 × 4 cases qui se cassent, entouré de vide.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — AAC Light-heavyweight M1 | https://ffxiv.consolegameswiki.com/wiki/AAC_Light-heavyweight_M1 (`action=raw`) | 2027-01-01 | combat de 7.01 | Déroulé complet du normal |
| CGW — AAC Light-heavyweight M1 (Savage) | https://ffxiv.consolegameswiki.com/wiki/AAC_Light-heavyweight_M1_(Savage) (`action=raw`) | 2027-01-01 | 7.05, Écho de 20 % à jour | Stratégie complète du sadique |
| CGW — AAC Light-heavyweight Tier, AAC Light-heavyweight Tier (Savage), A New Challenger Appears | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | à jour de 7.18 | Déblocage, limites de butin. La page du sadique place encore l'inscription dans l'outil de raid : dépassé depuis la 7.2 |
| Icy Veins — AAC Light-heavyweight M1 Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-light-heavyweight-m1-normal-raid-guide | 2027-01-01 | 2024-07-16, retouché jusqu'au 2024-08-02 (7.01) | Attaques et stratégie du normal |
| Icy Veins — AAC Light-heavyweight M1 Savage Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-light-heavyweight-m1-savage-raid-guide | 2027-01-01 | 7.05 | Stratégie complète du sadique, schémas |
| Gamer Escape — FFXIV Dawntrail Guide: AAC Light-heavyweight M1 (Michelle Folts) | https://gamerescape.com/2024/07/18/ffxiv-dawntrail-guide-aac-light-heavyweight-m1/ | 2027-01-01 | 2024-07-18 (7.01) | Déroulé du normal, vécu et filmé |
| Game8 (anglais) — M1 Raid Guide (Normal) | https://game8.co/games/Final-Fantasy-XIV/archives/463087 | 2027-01-01 | 2024-08-09 (7.05) | Normal |
| Game8 (japonais) — ライトヘビー級1層ノーマルの攻略 | https://game8.jp/ff14/625675 | 2027-01-01 | mis à jour le 2026-03-12 | Normal ; même éditeur que la précédente, compté une seule fois |
| Game8 (japonais) — アルカディア零式1層の攻略 | https://game8.jp/ff14/630292 | 2027-01-01 | 7.05 | Sadique, d'après des vidéos |
| ClutchPoints — Arcadion M1 guide (Jesseyriche Cortez) | https://clutchpoints.com/gaming/arcadion-m1-guide-black-cat-raid-mechanics-in-ffxiv | 2027-01-01 | 7.01 | Normal |
| The Escapist — M1 (Savage) Guide & Timeline (Patrick Souza) | https://www.escapistmagazine.com/ffxiv-arcadion-aac-light-heavyweight-m1-savage-guide-timeline/ | 2027-01-01 | 2024-08-01 (7.05) | Sadique, ordre et durées |
| Prima Games — M1 (Savage) raid guide (Diego Perez) | https://primagames.com/gaming/ffxiv-aac-light-heavyweight-m1-savage-raid-guide-and-mechanics | 2027-01-01 | 2024-08-01 (7.05) | Sadique, moins précis |
| ffxiv_bossmod, modules RM01NBlackCat et RM01SBlackCat | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Dawntrail | 2027-01-01 | 7.01 et suivants | Code d'un outil tiers, lu pour les formes, la taille du ring et l'ordre des attaques |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/cc1de0a3c10/ , `…/07948fe0134/` | 2027-01-01 | 7.58 | Boss, conditions, butin en français |
| Lodestone — toutes les notes de patch de 7.0 à 7.58 (texte anglais) | liste : https://na.finalfantasyxiv.com/lodestone/special/patchnote_log/ ; `https://na.finalfantasyxiv.com/lodestone/topics/detail/0ad1ca4bbafeb2ee244994bee15b3a74c0278e1d` (7.01), `…/3a247a30e096e56b701157cd9fb903299a244c2f` (7.05), `…/9b42b2425f3a680caea3281ccd65c99677cb00e2` (7.1), `…/5bf940a5cc288227434e21754f89eceb44805977` (7.18), `…/3c4910f373e497acd3428c37f6358e341e4cc06d` (7.2), `…/6f824223a7e10da7b9b7dfc84f626d10d4df88b3` (7.21), `…/3c12f110983c5f4288d43aa5ac2ed3c022a75b48` (7.25), `…/c04405c6cbe8519a0b6c8aa5e4d88a5d447419c9` (7.3) | 2027-01-01 | 7.0 à 7.58 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, DawnContent, TerritoryType, Map, PlaceName, Quest, Level, ENpcResident, Action, Status, BNpcName, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/x6r1/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

## match1-notes

Notes officielles `[O]` :

- 7.01 : ajout du palier normal, niveau 100, niveau d'objet 685 ou plus, 8 joueurs ; il faut d'abord finir la quête « A New Challenger Appears ». Les coffres donnent des jetons à échanger auprès de Hhihwi, Solution Neuf (X:8.7 Y:13.4) ; un jeton par match et par semaine à la sortie. Le match entre dans la mission aléatoire des raids normaux.
- 7.05, sadique : niveau d'objet 700 ou plus pour ce match ; accès par l'outil de raid (*Raid Finder*) seulement ; pas deux fois le même job ; il faut finir « The Neoteric Witch », puis parler à Gabbro, Solution Neuf (X:22.3 Y:17.1), avec un combattant ou mage de niveau 100. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe complet.
- 7.05, problème connu : dans certains cas, un joueur ne tombait pas aussitôt quand sa case cassait. Correction annoncée ; aucune note lue ne dit quand elle a eu lieu.
- 7.1 : la limite hebdomadaire sur les récompenses du palier normal est supprimée, sauf pour la récompense de fin du match 4.
- 7.18 : celle du match 4 est supprimée aussi. Sadique : plus de limite par semaine sur les coffres ni sur l'entrée, coffres toujours présents et entiers, accès direct à n'importe quel match.
- 7.2 : les quatre matchs sadiques passent de l'outil de raid à l'outil de mission (*Duty Finder*). Les données actuelles le confirment (`IsInDutyFinder` vrai pour 986).
- 7.21, sadique : l'Écho apparaît, à 10 % (PV, dégâts, soins), dès le début du combat, sans augmenter après une défaite. 7.25 : 15 %. 7.3 : 20 %. Aucune note jusqu'à 7.58 ne le change ensuite ; les données actuelles le confirment (InstanceContentBuff 6, 20 au départ, 0 par défaite), et la fiche du Lodestone indique l'Écho « utilisé par défaut ».

Aucune note lue ne retouche les mécaniques de ce combat.

## match1-noms

Missions `[O]` (ContentFinderCondition) : 985 « Poids mi-lourds CCA - match 1 », niveau 100, IL 685, dans la mission aléatoire des raids normaux ; 986 « Poids mi-lourds CCA - match 1 (sadique) », niveau 100, IL 700. 8 joueurs, 90 minutes ; option « Sans restriction » refusée dans les deux (Lodestone). Pas de Renforts ni d'Adjuration : aucune ligne de DawnContent ne renvoie à ces missions. Plafond d'équipement : `ItemLevelSync` à 0, et ParamGrow donne 690 au niveau 100 ; rien ne dit s'il s'applique à un joueur déjà au niveau 100 `[?]`, la fiche n'en parle pas.

Adversaire : l'objectif français est « Vaincre Black Cat » (InstanceContentTextData 40622), le même dans les deux versions, et la fiche officielle du Lodestone le nomme aussi `[O]`. C'est un nom de scène ; la fiche le donne et ne dit rien du personnage.

Déblocage du normal :

- « Le sentier de l'aurore » (*Dawntrail*, 70495), niveau 100, dernière quête de l'épopée au patch 7.0, est la seule quête demandée avant `[O]` ; confirmé par CGW `[V]`.
- « Le nouveau challenger de l'Arcadion » (*A New Challenger Appears*, 70496), niveau 100, homme au chapeau de cow-boy (*Stylish Stranger*), Solution Neuf. Position lue dans la feuille Level (10438620 : X 340,1, Z 231,4 ; carte x6t1/00, SizeFactor 180, décalage Y 90), soit X:19.2 Y:18.8 `[O]` ; CGW, Icy Veins et Game8 écrivent X:19.1 Y:18.8 (valeur tronquée) `[V]`. Cette quête ne lance pas encore le combat : elle fait parler à l'employé de l'Arcadion (*Arcadion attendant*), puis entrer (CGW) ; l'employé ramène à l'intérieur si l'on sort `[R]`.
- « La combattante féline aux griffes acérées » (*The Claw in the Dark*, 70497), Metem, Locaux de la Société de l'Arcadion (*Greenroom*) : c'est elle qui porte la mission (INSTANCEDUNGEON0 = 30135) `[O]`, confirmé par CGW, Icy Veins, Gamer Escape et Game8 `[V]`.

Suite du palier `[O]` : 70498 (match 2), 70499 (sans combat), 70500 (match 3), 70501 « L'Enchanteresse électrique » (*The Neoteric Witch*, match 4).

Déblocage du sadique : voir les notes officielles ; confirmé par CGW, Icy Veins et Prima Games `[V]`. Aucun sadique antérieur n'est exigé (CGW) `[R]`, et `ReqInstance` vaut 0 pour 986 `[O]`. Aucune des quêtes de la série ne porte la mission 30136 `[O]`, donc pas d'entrée au catalogue du site.

Carte `[O]` : x6r1/00, « Ring des Griffes félines » (*Scratching Ring*), SizeFactor 400. Le carré clair va de 46,1 % à 53,9 % de l'image (mesuré), soit 40 unités de côté, ce que donne aussi ffxiv_bossmod ; seize cases de 10 unités (CGW, Icy Veins) `[V]`.

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Griffure sanglante | Bloody Scratch | 37696, 38036 | tout le ring |
| Griffade un-deux | One-two Paw | 37641 à 37646, 37942 à 37947, 37988 à 37993 | demi-cercle |
| Griffade croisée | Black Cat Crossing | 37647 à 37650 | cônes de 45° |
| Coup de tatane | Biscuit Maker | 37706, 38037, 38038 | une cible |
| Lacération lourde | Clawful | 37692, 37693 | cercle à partager, rayon 5 |
| Carnage dératiseur | Mouser | 37651, 37953, 39822 | cases de 10 × 10 |
| Élévation éviscérante | Elevate and Eviscerate | 37655, 37958 à 37961 | une cible ; en sadique, croix de largeur 10 (37962) |
| Double félin | Copycat | 37656, 37957 | — |
| Ombragement | Overshadow | 37657, 37658, 38039, 38040 | ligne de largeur 5 |
| Onde de choc | Shockwave | 37661, 37662, 37963, 37964 | poussée depuis le centre (18 en normal, 21 en sadique d'après ffxiv_bossmod `[R]`) |
| Prédation preste | Predaceous Pounce | 39634, 39702, 39703, 39268, 37681 et suivants | lignes de largeur 6, cercles de rayon 11 |
| Rafale féline | Grimalkin Gale | 37694, 37695, 39811, 39812 | cercle, rayon 5 |
| Griffade un-deux bondissante | Leaping One-two Paw | 37663 à 37672, 37965 à 37974, 37999 à 38008 | demi-cercle |
| Griffade croisée bondissante | Leaping Black Cat Crossing | 37673 à 37677 | cônes de 45° |
| Quadruple griffade | Quadruple Crossing | 37948 à 37952 | cônes de 45° |
| Quadruple griffade bondissante | Leaping Quadruple Crossing | 37975 à 37980, 38959, 38009 à 38014, 38995 | cônes de 45° |
| Neuf-Vies | Nine Lives | 37985 | — |
| Ombre d'âme | Soulshade | 37986 | — |
| Double fauchage | Double Swipe | 37983, 37984, 38017, 38018 | cercle à partager, rayon 5 |
| Quadruple fauchage | Quadruple Swipe | 37981, 37982, 38015, 38016 | cercle à partager, rayon 4 |
| Déchiquetage diluvien | Tempestuous Tear | 38019, 38020 | ligne de largeur 6 |
| Charcutage félin | Nailchipper | 38021, 38022 | cercle, rayon 5 |
| Griffade brisante | Splintering Nails | 38041, 38042 | cône |
| Chataclysme | Raining Cats | 38045, 38047, 39611 à 39613 | cône, et cercle à partager de rayon 4 |

L'action 38928, que l'anglais nomme aussi *Leaping Black Cat Crossing*, s'appelle « Double griffade bondissante » en français : la fiche garde le nom le plus fréquent.

Actions des joueurs `[O]` : Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559), Provocation (*Provoke*, 7533).

Butin (Lodestone) `[O]` : normal, 10 mémoquartz mathématiques et 5 mnémoniques, deux coffres de jetons « Holo-… des poids mi-lourds », un troisième avec le rouleau d'orchestrion « It's Showtime! », parfois la carte Black Cat de Triple Triade ; sadique, 15 mémoquartz mnémoniques, un « Registre des poids mi-lourds - tome 1 » et des coffres d'accessoires de niveau d'objet 730.

## match1-normal

CGW = Console Games Wiki, IV = Icy Veins, GE = Gamer Escape, G8 = Game8, CP = ClutchPoints, BM = ffxiv_bossmod.

Ordre du combat : GE, CGW et BM concordent jusqu'aux bonds `[V]` ; la suite vient de GE et CGW.

- Bord : pas de barrière, on tombe (CGW, IV) `[V]`.
- Griffure sanglante : dégâts sur tout le groupe (les cinq) `[V]` ; physiques (CGW, G8, CP), magiques (IV) : la fiche n'en parle pas.
- Griffade un-deux : deux moitiés, dans l'ordre où les griffes s'allument (les cinq) `[V]` ; trois secondes entre les deux (BM) `[R]`.
- Griffade croisée : quatre cônes puis quatre autres, annoncés par des lignes (les cinq) `[V]`. Se mettre sur une ligne de la seconde série, puis passer à la première (GE, G8) `[V]`.
- Coup de tatane : gros coup sur le tank (les cinq), une seule cible (donnée Action) `[V]`.
- Lacération lourde : à partager, sur un joueur au hasard (CGW, CP, G8 ; IV et GE sans la cible) `[V]`.
- Carnage dératiseur : neuf fois deux cases (CGW, GE, CP) ; fissurée au premier coup, cassée au second (les cinq) `[V]` ; toucher n'est pas mortel, tomber si (IV) ; regarder les quatre cases du milieu (G8) `[R]` ; chaque quart du ring garde au moins une case (CGW) `[R]` ; deux cases reviennent (CGW, CP) `[V]`. Aucun motif précis n'est documenté en normal : le schéma ne montre que les quatre cases à surveiller.
- Élévation éviscérante : lien, projection d'une case, quatre fois, toujours sur le même groupe de rôles (CGW, GE, IV) ; case d'arrivée verte ou rouge (GE, G8 ; CGW pour le rouge) ; l'arrivée fissure la case (les cinq) `[V]`. Direction « à l'opposé du boss » : IV, CP, BM `[V]`. « Laissez libre la case d'arrivée » : BM montre qu'un coup (Impact, 39250) la touche `[R]`.
- Onde de choc : poussée depuis le centre, actions anti-poussée efficaces (les cinq) `[V]` ; un peu moins de la moitié du ring (CGW), deux cases (GE), 18 unités (BM) ; se placer près du boss (CGW), en diagonale (G8) `[R]`. Le ring est réparé ensuite (CGW, GE, IV, CP) `[V]`.
- Prédation preste : six bonds (GE, G8, BM), lignes et cercles dans l'ordre affiché (les cinq) ; suivre le premier cercle (GE, G8), d'où part la ligne suivante (BM) ; endroits jamais touchés (GE, IV, G8) `[V]` ; blessure qui dure (G8 ; CGW sans dire l'attaque) `[V]`.
- Rafale féline : s'écarter (les cinq) `[V]`.
- Bonds : le boss glisse au point relié sans se tourner (CGW, IV), puis frappe comme avant (les cinq) `[V]`. La longueur du bond n'est pas documentée en normal : le schéma reprend les 10 unités que BM donne pour le sadique `[?]`.
- Double félin, premier passage : double au nord (IV, G8 ; GE « à l'avant »), Élévation par le double et Ombragement par le boss, quatre fois, à partager en ligne (les cinq) `[V]`. Les rôles visés sont ceux qui ne l'ont pas été la première fois (CGW ; IV écrit « les DPS ») `[R]`. Le double change de place après chaque coup (GE) `[R]`. Le joueur projeté échappe au rayon (CGW, G8) `[V]`.
- Double félin, second passage : Prédation par le double, puis Griffade un-deux par le boss au centre (GE, G8, IV) `[V]`.
- Bonds avec Rafale féline : après le premier coup de chacun (GE ; CGW ; IV la place entre les deux bonds) `[V]`.
- Ensuite, répétition (CGW, GE, IV, CP) `[V]`. Le point de reprise diffère : depuis Lacération lourde (GE), avec un nouveau Carnage (IV).

## match1-sadique

IV, G8, CGW, BM comme ci-dessus ; ES = The Escapist, PG = Prima Games.

- Préparation : deux équipes, des paires, des places (IV, CGW, ES, G8) `[V]`. Erreur : dégâts réduits de 25 % ou blessure qui dure (CGW), dégâts réduits (ES) `[V]`. Écho : notes officielles, ci-dessus.
- Quadruple griffade : les quatre plus proches, deux fois, puis les mêmes cônes au même endroit (IV, CGW, G8, ES, BM) `[V]`. Qui commence varie : DPS (CGW, ES), tanks et soigneurs (G8) ; les cônes se prennent en diagonale (CGW) ou en croix droite (G8). La fiche suit CGW et dit de convenir de l'ordre.
- Coup de tatane : deux coups, échange ou invulnérabilité (IV, CGW, G8, ES) `[V]`.
- Ombres : deux ombres qui répètent la Griffade (IV, CGW, G8, ES, PG) ; part sûre puis part opposée (IV, CGW, G8) `[V]`. Schéma : première image d'Icy Veins.
- Fauchages : double sur les soigneurs, par quatre ; quadruple sur un rôle, par paire (IV, CGW, G8, ES, BM) ; sans marqueur (IV) `[V]` ; refait par une ombre avec les derniers cônes du bond (CGW, ES, BM, 0,8 s après ; IV et G8 écrivent « après ») `[V]`.
- Carnage dératiseur : dix séries (CGW, G8) ; deux motifs seulement (IV, CGW) ; commencer au sud-ouest puis sud-est (IV, CGW) `[V]`. Troisième déplacement : nord-est (IV), retour au sud-ouest (CGW). Les deux se concilient, puisque deux cases opposées en diagonale tiennent toujours au milieu (IV) ; c'est une déduction, la fiche donne les deux `[R]`. Huit cases restent, quatre intactes et quatre fissurées (IV, CGW, G8) `[V]`.
- Élévation éviscérante : sur place ou projection d'une case dans la direction du regard ; double dans le dos ; croix depuis la case du joueur ; angle vers angle (IV, CGW, G8) `[V]`. Deux de chaque sorte (CGW) `[R]`. Gestes du double : penché, bras droit, projection ; debout, bras gauche, sur place (CGW, G8, ES ; IV écrit « bras droit » dans les deux cas) : omis, la méthode de l'angle s'en passe.
- Onde de choc : aucune action ne l'annule (CGW, G8, ES) ; deux coins opposés reconstruits d'abord (IV, CGW, G8) ; Rafale féline ensuite (les six) `[V]`. Les coins changent : exemple de G8 dans le schéma.
- Mémoire : deux bonds, deux ombres, au nord et au sud, réveil dans un ordre au hasard (IV, CGW, G8, ES) `[V]`. Quelle ombre reçoit quoi : CGW dit toujours nord puis sud, IV et G8 l'un ou l'autre ; la fiche dit de retenir la place.
- Déchiquetage diluvien : un rayon par soigneur, une équipe de chaque côté du boss, pendant la première moitié (IV, CGW, G8, ES, BM) `[V]`. PG écrit « sur les tanks » : contre toutes les autres, écarté.
- Charcutage félin : quatre marqués d'un rôle, puis l'autre ; les non-marqués prennent les premiers cônes (IV, CGW, G8, BM) ; la seconde série explose avec le dernier cône (G8, BM ; CGW « après ») `[V]`. Places : CGW ; G8 les tourne d'un huitième de tour.
- Deuxième Carnage : rôles restants (IV, CGW), Ombragement et Griffade brisante deux fois chacun, ordre au hasard (IV, CGW) ; partage à sept, cônes par rôle (IV, CGW, G8, ES) `[V]`. Ordre tanks, soigneurs, DPS (IV, CGW, ES) ; G8 met les DPS au milieu.
- Chataclysme : quatre fois ; deux liens et deux partages à trois sur le plus proche et le plus éloigné (IV, CGW, G8, ES, BM) `[V]`. Méthodes : chacun son tour (IV, ES), tanks invulnérables (IV, CGW, G8). Porteurs au nord-est et au nord-ouest (IV, G8), à l'est et à l'ouest (CGW). Ouverture du cône non établie : absente du schéma.
- Prédation preste finale avec Griffade un-deux : dernier cercle avec la première moitié (IV, BM) ; combinaison confirmée par CGW, ES et PG `[V]`.
- Fin : Carnage dératiseur qui casse tout (IV, CGW, ES, BM), vers 10 min 05 s (IV), 10 min 02 s (ES) `[V]`.
