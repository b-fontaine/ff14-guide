# Sources — fiche d'instance : Poids mi-lourds CCA - match 2

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Deuxième des quatre combats du premier palier de l'Arcadion, le raid à 8 joueurs de Dawntrail (niveau 100). Un seul adversaire, sur un ring rond.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — AAC Light-heavyweight M2 | https://ffxiv.consolegameswiki.com/wiki/AAC_Light-heavyweight_M2 (`action=raw`) | 2027-01-01 | combat de 7.01 | Déroulé du normal |
| CGW — AAC Light-heavyweight M2 (Savage) | https://ffxiv.consolegameswiki.com/wiki/AAC_Light-heavyweight_M2_(Savage) (`action=raw`) | 2027-01-01 | combat de 7.05 ; Écho de 20 %, donc à jour de 7.3 | Déroulé complet du sadique |
| CGW — AAC Light-heavyweight Tier, et sa version Savage | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | à jour de 7.18 ; la page Savage dit encore « Raid Finder », ce que la note 7.2 contredit | Déblocage, butin |
| Icy Veins — AAC Light-heavyweight M2 Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-light-heavyweight-m2-normal-raid-guide | 2027-01-01 | 2024-07-16 (7.01) | Normal |
| Icy Veins — AAC Light-heavyweight M2 Savage Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-light-heavyweight-m2-savage-raid-guide | 2027-01-01 | 2024-08-05 (7.05) | Stratégie du sadique |
| Gamer Escape — FFXIV Dawntrail Guide: AAC Light-heavyweight M2 | https://gamerescape.com/2024/07/18/ffxiv-dawntrail-guide-aac-light-heavyweight-m2/ | 2027-01-01 | 2024-07-18 (7.01) | Normal, très détaillé |
| Game8 (anglais) — M2 Raid Guide (Normal) | https://game8.co/games/Final-Fantasy-XIV/archives/463097 | 2027-01-01 | 2024-08-09 (7.05) | Normal |
| Game8 (japonais) — アルカディア零式2層の攻略 | https://game8.jp/ff14/630353 | 2027-01-01 | mis à jour le 2026-03-12 | Sadique, avec schémas et minutage |
| Prima Games — M2 raid guide, M2S raid guide | https://primagames.com/gaming/ffxiv-aac-light-heavyweight-m2-raid-guide-all-mechanics-and-rewards-explained , https://primagames.com/gaming/ffxiv-m2s-raid-guide-aac-light-heavyweight-m2-savage-mechanics-and-rewards | 2027-01-01 | 2024-07-17 et 2024-08-02 | Normal et sadique |
| The Escapist — M2 (Savage) Guide & Timeline | https://www.escapistmagazine.com/ffxiv-arcadion-aac-light-heavyweight-m2-savage-guide-timeline/ | 2027-01-01 | 2024-08-01 (7.05) | Sadique, minutage |
| awgil/ffxiv_bossmod — RM02NHoneyBLovely.cs, RM02SHoneyBLovely/ | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Dawntrail | 2027-01-01 | 7.0 | Taille du ring, angles, ordre des attaques ; en normal, rien après le second Honey B. Live |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/6eb0b53fed5/ , `…/9b007f16ff1/` | 2027-01-01 | 7.58 | Boss, conditions, butin en français |
| Lodestone — notes de patch (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/0ad1ca4bbafeb2ee244994bee15b3a74c0278e1d` (7.01), `…/3a247a30e096e56b701157cd9fb903299a244c2f` (7.05), `…/9b42b2425f3a680caea3281ccd65c99677cb00e2` (7.1), `…/5bf940a5cc288227434e21754f89eceb44805977` (7.18), `…/3c4910f373e497acd3428c37f6358e341e4cc06d` (7.2), `…/6f824223a7e10da7b9b7dfc84f626d10d4df88b3` (7.21), `…/3c12f110983c5f4288d43aa5ac2ed3c022a75b48` (7.25), `…/c04405c6cbe8519a0b6c8aa5e4d88a5d447419c9` (7.3) | 2027-01-01 | 7.01 à 7.58 | Accès, butin, Écho ; les 24 notes de 7.0 à 7.58 ont été parcourues par recherche du nom du palier et du boss |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, TerritoryType, Map, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/x6r2/00` | 2027-01-01 | 7.58 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Lu et écarté : Game8 en anglais pour le sadique (traduction partielle de la page japonaise). Non lu : Video Games Chronicle (refus 403).

## match2-notes

Notes officielles `[O]` :

- 7.01 : ajout du palier normal, niveau 100, niveau d'objet 685 ou plus ; il faut avoir fini la quête « A New Challenger Appears ». Les coffres donnent des jetons à échanger auprès de Hhihwi, Solution Neuf (X:8.7 Y:13.4), un par match et par semaine à la sortie. Ajout à la mission aléatoire des raids normaux.
- 7.05, sadique : niveau d'objet 705 ou plus pour ce match ; 90 minutes ; outil de raid seulement, pas deux fois le même job ; après la quête « The Neoteric Witch », parler à Gabbro, Solution Neuf (X:22.3 Y:17.1).
- 7.1 : la limite hebdomadaire sur les récompenses du palier normal est supprimée (sauf la récompense de fin du match 4, libérée en 7.18).
- 7.18 : plus de limite hebdomadaire de butin ni d'entrée en sadique ; on peut entrer directement dans n'importe quel match ; les coffres sont toujours complets.
- 7.2 : les quatre matchs sadiques passent à l'outil de mission (*Duty Finder*). Les données le confirment : `IsInDutyFinder` vrai pour 988.
- Écho du sadique (PV, dégâts, soins), sans augmenter après une défaite : 10 % en 7.21, 15 % en 7.25, 20 % en 7.3. Aucune note suivante n'en parle ; les données en vigueur donnent 20 % (InstanceContentBuff 6, `EchoStart` 20) : c'est l'état en 7.58. Le normal n'a pas d'Écho (InstanceContentBuff 0).

Aucune note de 7.0 à 7.58 ne nomme le boss pour en retoucher les mécaniques.

## match2-noms

Missions `[O]` (ContentFinderCondition) : 987 « Poids mi-lourds CCA - match 2 », niveau 100, IL 685, outil de mission et mission aléatoire des raids normaux ; 988 « Poids mi-lourds CCA - match 2 (sadique) », niveau 100, IL 705, outil de mission. 8 joueurs, 90 minutes. Plafond d'équipement : non établi `[?]`, comme pour les autres matchs de la série ; la fiche n'en parle pas.

Adversaire : l'objectif est « Vaincre Honey B. Lovely » (InstanceContentTextData 39129), le même dans les deux versions ; la fiche du Lodestone la nomme aussi `[O]`. C'est un nom de scène ; la fiche le donne et ne dit rien du personnage.

Déblocage du normal, lu dans la feuille Quest `[O]` :

- « Le nouveau challenger de l'Arcadion » (*A New Challenger Appears*, 70496), homme au chapeau de cow-boy (*Stylish Stranger*), Solution Neuf : ouvre la série. Elle demande « Le sentier de l'aurore » (*Dawntrail*, 70495), dernière quête d'épopée de la 7.0 ; CGW le confirme `[V]`.
- « La combattante féline aux griffes acérées » (*The Claw in the Dark*, 70497), Locaux de la Société de l'Arcadion : porte le match 1 (INSTANCEDUNGEON0 = 30135).
- « Un charme piquant et venimeux » (*Sweet Poison*, 70498), même endroit : porte ce match (INSTANCEDUNGEON0 = 30137), confirmé par CGW, Icy Veins, Gamer Escape et Game8 `[V]`.

Déblocage du sadique : aucune quête de la série ne porte la mission 30138 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Gabbro après avoir fini « L'Enchanteresse électrique » (*The Neoteric Witch*, 70501), la quête du match 4 `[O]` (note 7.05). Avoir fini les quatre matchs en normal s'en déduit, et Icy Veins et Prima Games le disent `[V]`. La donnée `ReqInstance` rattache toujours 30138 au match 1 sadique (30136), alors que la note 7.18 dit l'accès direct : la note officielle est suivie.

Carte `[O]` : x6r2/00, « Ring de l'Amour mielleux », SizeFactor 400, décalage -100, -100. Le disque clair mesure environ 9,6 % de l'image, soit 49 unités de diamètre ; le sol praticable a 20 unités de rayon (bossmod) `[R]` : la différence est le bord dangereux.

Ennemis et objets `[O]` (BNpcName) : Honey B. Lovely (12685), abeille adorable (*groupbee*, 13063), cœur chaleureux (*sweetheart*, 13064), nuage de poison (*poison cloud*, 13065).

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Appelez-moi Lovely | Call Me Honey | 37220, 37251 | tout le ring |
| Tourbillon tentateur | Tempting Twist | 39738, 39740, 39626, 39697 | anneau, rayon extérieur 30 (intérieur 7 en normal, 6 et à vérifier en sadique d'après bossmod `[R]`) |
| Rayon mielleux | Honey Beeline | 39737, 39739, 39625, 39696 | bande, longueur 60, largeur 14 |
| Brise mielleuse | Honeyed Breeze | 37223, 37224 | cône, portée 40 (30 degrés d'après bossmod `[R]`) |
| Honey B. Live | Honey B. Live | 37234, 39550 | tout le ring |
| Honey B. Live - Ouverture, Spectacle, Conclusion | Honey B. Live: 1st, 2nd, 3rd Beat | 39972 à 39976, 39551 | tout le ring |
| Honey B. Final | Honey B. Finale | 37243, 37263, 37304 | tout le ring |
| Effusion d'amour | Love Me Tender | 37236, 37279 | — |
| Peine de cœur | Heartsore | 37242, 37281 | cercle, rayon 6 |
| Mal de cœur | Heartsick | 39821, 37280 | cercle, rayon 6 |
| Choc de cœur | Heart-struck | 37237, 37238, 37239 ; 37287 | cercles, rayons 4, 6 et 10 (3, 4 et 5 secondes) ; rayon 6 en sadique |
| Fracture (tour) ; Grosse explosion | Fracture ; Big Burst | 37240, 37283 ; 37241, 37284 | cercle, rayon 4 ; tout le ring |
| Amour persistant | Loveseeker | 39617, 39806 | cercle, rayon 10 |
| Baiser renversant | Blow Kiss | 37235 | cône de 120 degrés, portée 40 |
| Pluie de venin | Splash of Venom | 37231, 37257 | cercle, rayon 6 |
| Chute de venin | Drop of Venom | 37232, 37258 | cercle, rayon 6 |
| Pluie d'amour ; Gouttes d'amour | Spread Love ; Drop of Love | 39694 ; 39695 | cercle, rayon 6 |
| Rupture (bulles) | Splinter | 37230, 37256, 39691 | cercle, rayon 8 |
| Phéromones d'alerte | Alarm Pheromones | 37245 | — |
| Amour aveuglant (abeilles) | Blinding Love | 39525, 39526, 39629 ; 39627, 39628 | bande, largeur 8 ; largeur 10 (damier) |
| Dard tueur ; Taillade tueuse | Killer Sting ; Stinging Slash | 37278 ; 37277 | cercle, rayon 6 ; cône, portée 50 (90 degrés d'après CGW et bossmod `[R]`) |
| Combo d'amour central ; Combo d'amour extérieur | Centerstage Combo ; Outerstage Combo | 37292 ; 37293 | — |
| Lacération | Laceration | 37297 à 37300 | cercle, rayon 7 ; croix, largeur 14 ; cônes (45 degrés d'après bossmod `[R]`) ; anneau |
| Dard empoisonné ; Dard d'abeille | Poison Sting ; Bee Sting | 37267 ; 37289 | cercle, rayon 6 |
| Explosion (Ballon de poison) | Big Burst | 37302 | cercle, rayon 14 |
| Cœur cruel | Rotten Heart | 37290, 37330 | tout le ring |
| Attaque au cœur pur | Sheer Heart Attack | 37303 | tout le ring, 10 secondes |

États `[O]` (Status) : Séduction : un peu, beaucoup, passionnément (*Infatuated*, *Head Over Heels*, *Hopeless Devotion*, 3917 à 3919 et 3923 à 3925), dégâts périodiques ; À la folie (*Fatal Attraction*, 3920) ; Séduction : soumission (*Honey Bee Mine*, 3926) ; Sacrifice d'amour (*Drone*, 3921) ; Gelée royale (*Queen Bee*, 3936) ; Affection empoisonnée (*Lovely Poison*, 3915) ; Affection envoûtante (*Honeyed Charms*, 3937) ; Résistance au poison réduite+ (*Poison Resistance Down II*, 3935) ; Poison de l'amour α et β (*Beeloved Venom*, 3932 et 3933) ; Ballon de poison (*Poison 'n' Pop*, 3934). Le β met à terre à la fin de l'effet, le α paralyse.

Butin (Lodestone) `[O]` : normal, jetons « Holo-… des poids mi-lourds » (casque, armure, gantelet, jambard, chausse, accessoire) et parfois un rouleau d'orchestrion ; sadique, 15 mémoquartz mnémoniques, un « Registre des poids mi-lourds - tome 2 », des coffres de tête, mains et pieds de niveau d'objet 730, un « Modèle générique de mémoquartz » et un « Agent solidifiant des orages ».

## match2-normal

CGW = Console Games Wiki, IV = Icy Veins, GE = Gamer Escape, G8 = Game8, PR = Prima Games, BM = bossmod.

- Bord du ring : électrocution, dégâts continus (CGW, IV) `[V]`.
- Ordre du début : dégâts de groupe, tourbillon, rayon, Brise mielleuse (GE, IV, BM) `[V]`. Tourbillon : rester sous le boss ; rayon : se mettre sur le côté (CGW, GE, G8, PR), il frappe aussi derrière (IV) `[V]`. Zone affichée tard (CGW) `[R]`.
- Brise mielleuse : cône étroit sur chacun des deux tanks (CGW, GE, IV, G8) `[V]`. Les deux cônes du schéma sont placés à titre d'exemple.
- Cœurs : trois ; au troisième, charmé, 5 secondes (CGW, GE), 4 (IV), 6 (G8) : la fiche dit « environ cinq » ; souvent mortel (CGW, PR) `[V]`. Chaque cœur rempli blesse en continu (données, CGW, GE) `[V]`.
- Cercle sur chacun, un cœur inévitable ; recouvrement, un cœur par cercle (CGW, PR, GE) `[V]`. Quatre tours, un joueur chacune ; tour ratée, un cœur à tous (CGW, G8, PR) `[V]`.
- Amour persistant puis cœurs volants en trois files depuis le centre, d'autres depuis le bord, cercles de trois tailles (CGW, GE, G8) ; les petits explosent d'abord (G8 et temps d'incantation des données) `[V]`.
- Baiser renversant : vers un joueur au hasard (GE, IV), passer derrière (IV) ; 120 degrés (données, BM) `[V]`.
- Neuf cercles : huit autour, le dernier au centre, entrer à la place du premier (CGW, GE, G8, PR). Attente au centre (IV), ou au huitième ou neuvième cercle (GE), à côté du premier ou à la place du dernier (G8) `[V]`. Un second baiser suit (GE, IV, G8, BM) `[V]`.
- Poison : bulles après l'attaque, puis cercles (Pluie) ou partage (Chute), quelques secondes après les bulles (CGW, GE, IV ; BM : environ 5 secondes) `[V]`. Recouvrement mortel (CGW) `[R]`. Pluie d'abord, Chute ensuite (CGW, GE) ; avec le rayon puis le tourbillon (CGW), ou l'inverse (GE) : la fiche dit « soit l'un, soit l'autre » `[?]`. Chute : un joueur au hasard (CGW, IV, GE) `[V]` ; G8 inverse le nom des deux poisons, non suivi.
- Seize abeilles, une à une, par le centre ; suivre la première en tournant (GE, IV, G8) `[V]`. Départ au sud et nombre de seize : GE ; seize aussi dans BM. Choc et projection (CGW, GE, PR) `[V]`.
- Groupe d'abeilles : un quart et son opposé (CGW, GE ; IV : deux espaces sûrs opposés) `[V]` ; cinq abeilles (GE) `[R]`, non repris. Ensuite, rayon (IV, G8) ou tourbillon (GE à la reprise, BM : l'un ou l'autre, environ 25 secondes après la première charge) `[V]`. Le quart nord-est du schéma est un exemple.
- Second Honey B. Live : deux partages à quatre, un cœur chacun (CGW, GE, PR, IV) ; les deux coups à la fois tuent (CGW) `[R]` ; tours en plus grand nombre (CGW, G8), six (GE) `[R]` ; une seule chacun (IV) `[V]`. Suite identique à la première fois (CGW, IV, GE) `[V]`.
- Dernières abeilles : sans ordre (CGW, GE), sur les joueurs (IV, G8) `[V]`.
- Reprise : tourbillon avec Pluie, abeilles en quartiers avec rayon et Chute, puis des cœurs (IV) ; les attaques se répètent (CGW, IV) `[V]`.

## match2-sadique

ES = The Escapist. CGW, IV, PR, BM comme ci-dessus ; G8 = Game8 en japonais.

- Bord mortel (CGW, IV) `[V]`. Préparation : places en cercle, paires, quarts (CGW, IV, G8, ES) ; tank avec distance et soigneur avec corps à corps (IV, macro de G8) `[V]`.
- Poison chargé : Pluie, chacun seul ; Chute, par paire, sur tous les DPS ou tous les tanks et soigneurs (CGW, IV, G8, ES, PR) `[V]`. Les bulles explosent en même temps que le poison (BM ; CGW : « as the stored attack will also resolve ») `[V]`. Deuxième fois : attaque et poison restants (CGW, G8, ES) `[V]`.
- Tourbillon : quatre espaces en diagonale ; rayon : le milieu (CGW, IV, G8, ES) `[V]`. Places des huit bulles et des joueurs : relevées sur les schémas de G8, à une unité près `[R]`.
- Tanks : Dard tueur à deux ; Taillade tueuse, deux cônes de 90 degrés sur les deux premiers en inimitié, recouvrement mortel (CGW, IV, G8, PR) ; nord-ouest et nord-est (G8) `[V]`.
- Cœurs : quatre ; au quatrième, immobilisé 5 secondes (CGW), 6 (IV), 1 % de PV rendus et renforcement définitif (CGW, IV, ES, G8) `[V]`. Départ de la première série de cœurs : 0, 1 ou 2, huit en tout (CGW, IV, G8, PR ; ES diffère) ; deuxième : deux DPS et deux tanks ou soigneurs à 1 (CGW, IV, G8, PR, ES) ; troisième : 0 (IV, G8, PR) `[V]`.
- Combos : ordre et espaces sûrs (CGW, IV, G8, PR, BM) ; l'autre combo ensuite (CGW, G8, ES) `[V]`. Géométrie : données et BM.
- Onze tours (CGW, IV, BM) ; proches au corps à corps et aux tanks, éloignées à distance et aux soigneurs, 2 et 3 cœurs (G8 ; CGW dit « melee » et « ranged ») `[V]`.
- Partage de quatre cœurs sur un joueur qui en a le moins, à quatre joueurs à deux cœurs (CGW, IV, G8) `[V]`. CGW compte cinq joueurs à deux cœurs et trois à trois : que le cinquième reste à l'écart est une déduction faite ici `[?]`.
- Seize abeilles sur des joueurs (CGW, BM ; IV, G8 sans nombre) ; départ au nord et rotation après quatre flèches (CGW ; IV aussi, sans le nombre) ; ES part au sud, IV et CGW citent d'autres méthodes ; pas de méthode sûre (CGW, G8) `[V]`. Deuxième choc mortel, protection contre la projection (CGW) `[R]` ; noms français lus dans Action (7548, 7559) `[O]`. Le boss frappe le premier tank pendant cette phase (G8), à amener au nord (CGW) `[R]`.
- Deuxième série de cœurs : deux groupes de quatre (CGW, IV, G8) ; côtés divergents (sans cœur au sud pour CGW et IV, près du boss puis au nord pour G8) `[?]` : la fiche dit « selon les côtés convenus ». Les joueurs à un cœur tournent aussi (CGW, IV) ou attendent au sud (G8) `[?]`. Cinq séries de cercles (CGW, G8). Deux partages à quatre (CGW, IV) ou à deux et deux (G8, ES, PR) : deux cœurs dans les deux cas `[V]`. Deux marqués et deux tours, nord-sud ou est-ouest, tank ou soigneur au nord ou à l'ouest (CGW, G8, ES) `[V]`. Places du schéma : d'après G8 `[R]`.
- Damier : carré central et quatre places au bord, quatre fois deux marqués, le damier tourne et le carré rétrécit (CGW, IV, G8, ES, PR) `[V]` ; tanks et soigneurs au nord (IV, G8), au nord et à l'ouest (CGW) `[V]`. Tracé du schéma : dernière position dessinée par G8, avec les largeurs des données `[R]`.
- Dard d'abeille : partage par rôle, dans deux coins opposés du carré (CGW, G8 ; nord et sud : IV) `[V]` ; ES parle d'un partage par équipe sur les soigneurs, non suivi.
- Troisième série de cœurs : Ballon de poison court ou long selon le rôle, environ 26 et 46 secondes (CGW), 25 et 45 (G8) ; explosion au bord, puis tours par l'autre groupe, puis inversion ; trois cœurs à la fin (CGW, IV, G8, PR) `[V]`. IV écrit « two hearts » avant la dernière attaque, ce qui revient au même. Places au bord : diagonales (IV, G8), places en cercle (CGW) ; tours : d'après G8 `[R]`.
- Cœur cruel : quatre paires α et β, réunies sous le boss (CGW, IV, G8, ES, PR) `[V]`. Durées : 12, 28, 44 et 60 (IV), 12, 28, 45 et 60 (G8), 11, 27, 43 et 60 (ES), 16, 25, 44 et 60 (CGW) : la fiche dit « environ ». Moment : 6 à 8 secondes restantes (CGW), 6 ou plus (IV), 6 à 7 (G8) `[V]`. Affaiblissement de 7 secondes (CGW, G8) `[V]`. Un α et un β qui se touchent réagissent ; aucune source ne pose de condition de durée : que des durées différentes réagissent aussi est une déduction `[?]`. Un Dard tueur ou une Taillade tueuse précède (CGW, IV, G8, ES) `[V]`.
- Limite : Attaque au cœur pur lancée vers 9 min 55 s (G8, ES), 10 secondes (données), fin vers 10 min 5 s (ES), 10 min 11 s (IV) `[V]`.
