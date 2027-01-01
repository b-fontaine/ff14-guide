# Sources — fiche d'instance : premier combat du Purgatoire du Pandæmonium

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Premier des quatre combats du deuxième palier du Pandæmonium, le raid à 8 joueurs d'Endwalker (niveau 90, patch 6.2). Un seul adversaire, dans une arène carrée.

**`SPOILER`** : ce fichier nomme le combat, le boss et des quêtes de la série. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Abyssos: The Fifth Circle | https://ffxiv.consolegameswiki.com/wiki/Abyssos:_The_Fifth_Circle (`action=raw`) | 2027-01-01 | combat de 6.2 | Attaques du normal, butin |
| CGW — Abyssos: The Fifth Circle (Savage) | https://ffxiv.consolegameswiki.com/wiki/Abyssos:_The_Fifth_Circle_(Savage) (`action=raw`) | 2027-01-01 | 6.2, Écho de 20 % à jour | Déroulé complet du sadique |
| CGW — Pandæmonium, Pandæmonium: Abyssos, Pandæmonium: Abyssos (Savage), An Unwelcome Visitor | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | à jour de 6.38 | Déblocage, limites de butin |
| Icy Veins — The Fifth Circle Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/the-fifth-circle-normal-raid-guide | 2027-01-01 | 2022-08-24 (6.2) | Attaques et stratégie du normal |
| Icy Veins — The Fifth Circle (Savage) (Lyra) | https://www.icy-veins.com/ffxiv/the-fifth-circle-savage-raid-guide | 2027-01-01 | 2022-09-07 (6.2) | Stratégie complète du sadique |
| Gamer Escape — FFXIV Endwalker Guide: Abyssos: The Fifth Circle | https://gamerescape.com/2022/08/25/ffxiv-endwalker-guide-abyssos-the-fifth-circle/ | 2027-01-01 | 2022-08-25 (6.2) | Normal, attaque par attaque, dans l'ordre |
| Game8 — パンデモニウム煉獄編1層(ノーマル) | https://game8.jp/ff14/477776 | 2027-01-01 | 6.2 | Normal, en japonais |
| Game8 — パンデモニウム零式煉獄編1層 | https://game8.jp/ff14/464675 | 2027-01-01 | 6.2 | Sadique, en japonais |
| にゃっちブログ — 煉獄編1～4 攻略のポイント | https://www.nyacchi.com/purgatory/ | 2027-01-01 | 6.3, page revue en 2026 | Normal, en japonais, quatre attaques |
| HackMD hikaru-xiv — パンデモ煉獄零式1層 | https://hackmd.io/@hikaru-xiv/By_9Anexo | 2027-01-01 | 6.2 | Sadique, en japonais ; reprend le plan de Game8 |
| Aether PF Strats — P5S | https://www.thepfstrat.com/p5s | 2027-01-01 | 6.2 | Sadique : places courantes ; le site annonce sa fermeture en janvier 2027 |
| ffxiv_bossmod, modules P5NProtoCarbuncle et P5SProtoCarbuncle | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker | 2027-01-01 | 6.2 et suivants | Code d'un outil tiers, lu pour les formes, la taille de l'arène et l'ordre des attaques |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/d214bf6237c/ , `…/2fde7757141/` | 2027-01-01 | 7.58 | Boss, conditions, butin en français |
| Lodestone — notes 6.2, 6.3, 6.38, 6.4, 6.41, 6.45, 6.5, 7.0 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/6eee1ca8a733856669d901d95d2fa9db46a466e6` (6.2), `…/764840557caa22a8f77550b480aa3c79b2e733d2` (6.3), `…/99372e256a66b3103f633b1951efb38c9a050aab` (6.38), `…/7533e7a9b6b72d8e5aad3c1e7c4247967b3ee196` (6.4), `…/206252cf44521050b5af5ef91bc431c047971711` (6.41), `…/51b2d2411784c35314a5684b0467898c3feca108` (6.45), `…/e17ce5b98068f6972379cef5adbc6c4b664f9780` (6.5), `…/d7db61f938f9cea65e4c5cd261918edb036b3004` (7.0) | 2027-01-01 | 6.2 à 7.0 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, DawnContent, TerritoryType, Map, Quest, Action, BNpcName, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/n5r5/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Notes officielles aussi parcourues, sans changement sur ce combat : 6.31, 6.35, 6.57. Les autres notes de 6.21 à 7.58 n'ont pas été relues ; l'état actuel est lu dans les données et sur la fiche du Lodestone, à jour de 7.58.

## purgatoire1-notes

Notes officielles `[O]` :

- 6.2 : ajout du palier, niveau 90, niveau d'objet 585 ou plus, 8 joueurs, 90 minutes, inscription seul possible par l'outil de mission. Les coffres donnent des jetons à échanger auprès de Mylenie, Labyrinthos (X:8.3 Y:27.6) ou de Djole, Radz-at-Han (X:10.3 Y:9.6) ; un jeton par combat et par semaine à la sortie.
- 6.2, sadique (ouvert le 2022-08-30) : niveau d'objet 600 ou plus ; outil de raid (*Raid Finder*) seulement ; pas deux fois le même job ; il faut parler à Nemjiji, Labyrinthos (X:8.4 Y:27.4), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet.
- 6.3 : la limite hebdomadaire sur les récompenses du palier normal est supprimée, sauf pour la récompense de fin du quatrième combat (levée en 6.38).
- 6.38, sadique : plus de limite par semaine, ni sur les coffres ni sur l'entrée ; deux coffres toujours présents ; accès direct à n'importe quel combat du palier.
- 6.4 : les quatre combats sadiques passent dans l'outil de mission.
- 6.41 : l'Écho apparaît en sadique, à 10 %. 6.45 : 15 %. 6.5 : 20 % (PV, dégâts, soins), dès le début du combat, sans augmenter après une défaite. Les données actuelles le confirment (InstanceContentBuff 6, 20 au départ, 0 par défaite), et la fiche du Lodestone indique l'Écho « utilisé par défaut ». Le normal n'a pas d'Écho (InstanceContentBuff 0).

État en 7.58 `[O]` : les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `HighEndDuty` est à faux, `WeekRestriction` à 0. Aucune des notes lues ne retouche les mécaniques de ce combat.

## purgatoire1-noms

Missions `[O]` (ContentFinderCondition) : 872 « Le Purgatoire du Pandæmonium - Cages » (*Abyssos: The Fifth Circle*), niveau 90, IL 585, dans la mission aléatoire des raids normaux ; 873, la même « (sadique) », IL 600. 8 joueurs, 90 minutes. Pas de Renforts : aucune ligne de DawnContent ne cite ces missions. Plafond d'équipement : `ItemLevelSync` à 0, mais le niveau 90 plafonne à 660 (ParamGrow, `ItemLevelSync`).

Adversaire : « Vaincre Proto-Carbuncle » (InstanceContentTextData 34900), le même dans les deux versions et dans les deux langues, et la fiche du Lodestone le nomme aussi `[O]`. Masqué par prudence, comme le titre : la note de la base sur les raids récents dit que les noms de ces combats révèlent des éléments d'intrigue. Les noms d'attaques (rubis, topazes) laissent deviner la créature, pas l'histoire : ils sont gardés, parce que ce sont eux qu'on lit à l'écran.

Déblocage du normal :

- La série commence par « “Tous les démons” » (*The Crystal from Beyond*, 70011), Nemjiji, Vieille Sharlayan, après « Arpenteur des finitudes » (70000, la dernière quête d'épopée de la 6.0) `[O]`, confirmé par CGW `[V]`.
- « L'ombre du grand geôlier » (*Who Wards the Warders?*, 70015, `SPOILER`), dernière quête du premier palier, précède la suivante `[O]`, confirmé par CGW et Gamer Escape `[V]`.
- « Retour à la case prison » (*An Unwelcome Visitor*, 70171), niveau 90, Claudien, Labyrinthos X:8.6 Y:27.5 : ouvre le palier, sans mission attachée `[O]`, confirmé par CGW et Icy Veins `[V]`. Ni son nom ni son PNJ ne racontent quelque chose, et la base les cite déjà.
- « Duplicité paternelle » (*Masks of the Father*, 70172, `SPOILER`), niveau 90, Érichthonios, parvis du Pandæmonium : c'est elle qui porte ce combat (INSTANCEDUNGEON0 = 30116) `[O]`, confirmé par CGW, Icy Veins et Gamer Escape `[V]`. La fiche la tait : son nom et son PNJ dévoilent l'histoire.

Déblocage du sadique : aucune des quêtes du palier (70171 à 70176) ne porte la mission 30117 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Nemjiji, Labyrinthos `[O]`, après « D'Héphaïstos à Lahabrea » (*Truth Imperfect*, 70176, `SPOILER`), la quête qui suit le quatrième combat normal (CGW) ; Icy Veins : après le palier normal `[V]`. La note officielle masque le nom de la quête. Aucune source lue ne dit s'il faut un sadique antérieur : la fiche n'en parle pas.

Carte `[O]` : n5r5/00, « Bloc des créatures extrêmement nocives » (*The Caustic Purgatory*), SizeFactor 400, un carré clair centré, de 34 unités de côté. ffxiv_bossmod donne une arène de 30 unités de côté `[R]`. CGW : la première arène du normal est un peu plus petite que la seconde `[R]` ; les schémas utilisent la même taille pour les deux.

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Lumière rubis | Ruby Glow | 30420, 30421, 30451, 30452 | toute l'arène |
| Rayon irradiant | Searing Ray | 30423, 30424, 30454, 30455 | demi-cercle devant le boss |
| Réflexion rubis | Ruby Reflection | 30425, 30426, 30433, 30434, 30456, 30457, 30464, 30465, 31217, 31218 | case de 15 × 15, ou moitié de l'arène |
| Topazes | Topaz Stones | 30430, 30461 | — |
| Rayon topaze | Topaz Ray | 30432, 30443, 30463, 30471, 31228 à 31231 | cercle, rayon 4 |
| Chaîne de topazes | Topaz Cluster | 30438, 30466 | — |
| Croqueur | Crunch | 30448 | un tank |
| Croqueur venimeux | Toxic Crunch | 30449, 30495, 30794 | un tank |
| Masse venimeuse | Venomous Mass | 30493, 30494 | cercle, rayon 6 (sadique) |
| Hurlement sonique | Sonic Howl | 30450, 30496 | toute l'arène |
| Salive acide | Acidic Slaver | 30475, 30499, 30955 | toute l'arène |
| Crachat de venin | Venom Squall | 30444, 30486 | — |
| Déferlante de venin | Venom Surge | 30487 | — (sadique) |
| Pluie de venin | Venom Rain | 30445, 30488 | cercle, rayon 5 |
| Crachin de venin | Venom Drops | 30446, 30489 | cercle, rayon 5 |
| Giclée de venin | Venom Pool | 30447, 30490, 31202, 31203 | cercle à partager, rayon 6 (normal) ou 5 (sadique) |
| Charge affamée | Starving Stampede | 30437, 30474, 31209, 31235 | cercle, rayon 12 |
| Dévoration | Devour | 30500 à 30502, 30504, 30793 | — |
| Crachat | Spit | 30503 | — |
| Impact | Impact | 31263 | cercle, rayon 6 |
| Venin | Venom | 30476 | cercle à partager, rayon 5 (sadique) |
| Éclate-appât | Scatterbait | 30477 | toute l'arène (sadique) |
| Double ruée | Double Rush | 30491, 30492 | charge, large de 100 |
| Griffes et queue / Queue et griffes | Claw to Tail / Tail to Claw | 30478, 30482 | demi-cercle devant, puis derrière, ou l'inverse |
| Griffes enragées | Raging Claw | 30427 à 30429, 30458 à 30460, 30479, 30480, 30483 à 30485 | demi-cercle devant |
| Queue enragée | Raging Tail | 30481, 31244 | demi-cercle derrière |
| Pulvérisation sonique | Sonic Shatter | 30497, 30498 | toute l'arène |

Compétences de joueur `[O]` : Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559), Provocation (*Provoke*, 7533).

Butin (Lodestone) `[O]` : normal, 10 mémoquartz poétiques, des jetons « … rouillé(e)s du Purgatoire » et le rouleau d'orchestrion « Silent Scream » ; sadique, 15 mémoquartz poétiques, un « Codex du Purgatoire - Tome 1 » et deux coffres d'accessoires Abyssos de niveau d'objet 630.

## purgatoire1-normal

CGW = Console Games Wiki, IV = Icy Veins, GE = Gamer Escape, G8 = Game8, NY = nyacchi, BM = ffxiv_bossmod.

- Bord mortel : pointes dans la première salle, poison dans la seconde (CGW) ; le poison tue aussi en sadique (CGW, IV sans le dire mortel) `[R]` pour le normal.
- Rayon irradiant : saut dans un coin, tout l'avant est touché, se placer derrière (les cinq guides) ; part du milieu du corps (CGW, GE) `[V]`.
- Lumière rubis : dégâts sur tous, murs en diagonale ou en croix ; les attaques magiques remplissent leur côté (CGW, IV, GE, G8) ; on traverse les murs (CGW ; les autres le supposent). Avec le mur, aller du côté sans le boss (les quatre) `[V]`.
- Topazes : quatre pierres d'abord, sans mur (GE, G8 ; CGW « plusieurs ») ; puis quatre cases et deux pierres (GE, et un lecteur de G8 ; CGW : une ou deux cases sûres) ; trois pierres au début de la seconde arène (GE, même lecteur ; l'image de G8 montre trois quarts touchés) `[V]`. Demi-cercle dessiné du côté de la case touchée (G8, BM) `[V]`.
- Croqueur et Croqueur venimeux : coups lourds (les quatre), le second avec un poison (les quatre) qu'Esuna ne retire pas (CGW, GE) `[V]`. Hurlement sonique : dégâts sur tous (les quatre) `[V]`. Salive acide : à terre, puis changement d'arène (les quatre) `[V]`.
- Crachat de venin : cercles sous des joueurs (quatre au hasard : GE, G8), cercle sur chacun, puis partage (CGW, IV, GE, G8) `[V]`.
- Trois pierres empoisonnées et une propre : attendre l'explosion et prendre sa place (IV, G8 ; GE et CGW : aller dans le quart de la pierre propre) `[V]` ; flaques jusqu'à 12 unités de rayon (BM) `[R]`, plus que leur quart (CGW).
- Sauts : cinq marques, le centre en dernier (CGW ; G8 pour la taille du dernier cercle) ; finir à la place du premier saut, près du bord (CGW, IV, GE, NY) `[V]` ; attendre à la quatrième marque et partir après le premier saut (CGW seul) `[R]` ; GE attend à un huitième de tour et part après le deuxième, NY part de la dernière marque. Le rayon du saut central dépasse de peu la distance des marques au centre (CGW) : se tenir un peu au-delà de la marque. Joueurs touchés paralysés, avalés, recrachés, tués (CGW, GE, G8, NY) `[V]` ; ceux qui sont à côté meurent aussi (CGW) `[R]`. L'anglais du jeu et BM l'appellent *Starving Stampede* ; rien ne s'affiche (GE). Aucune source ne dit si les quatre marques sont aux côtés ou aux coins : pas de schéma.
- Chaîne de topazes : explosions dans l'ordre de pose ; dernière case, puis première (IV, NY ; GE et CGW pour le principe) ; Rayon irradiant ensuite (GE, IV) `[V]`.
- Mur en diagonale, une pierre propre et une de poison (CGW, IV, GE), puis Rayon irradiant (CGW, GE) `[V]` ; attendre l'explosion avant de changer de côté (GE) `[R]`.
- Deux pierres propres, une de poison, une case vide (GE, CGW), puis Crachat de venin (CGW, IV) ; ensuite répétition (les trois), sans les sauts (CGW) `[V]`.

Schémas : la place du boss dans son coin et le choix des cases sont des exemples `[?]` ; les cases de 15 unités et le rayon de 12 des flaques viennent des données et de BM.

## purgatoire1-sadique

Mêmes abréviations ; PF = Aether PF Strats, HM = HackMD (dépend de Game8).

- Départ dans la seconde arène, erreur = dégâts affaiblis (CGW ; IV pour les murs) ; places, équipes et paires (IV, CGW, PF, G8) `[V]`. Jauge de satiété : sauts à la première fois, limite de temps ensuite (CGW ; IV, G8 pour les sauts) `[V]`. Soigneurs est et ouest, tanks nord et sud, DPS aux coins (IV, G8) `[V]`.
- Première Lumière rubis : quatre pierres, deux de poison (CGW, IV, G8, BM) ; case de la pierre de poison la plus proche du centre (CGW, G8), sauf si une pierre propre y tombe, auquel cas une case voisine peut être sûre (G8 ; selon CGW, il tombe une pierre par case et l'exception n'existe pas) ; coin extérieur (CGW) `[V]`.
- Masse venimeuse puis Croqueur venimeux : échange pendant l'incantation (IV, G8), ou juste après le premier coup (CGW) `[V]`. L'invulnérabilité pour les deux coups est possible selon CGW, impossible selon G8 : omise. Sept fois dans le combat (BM).
- Flaques : deux joueurs, au dernier moment (CGW, IV, HM) ; deux proches et deux lointaines (IV, G8, PF, BM) ; mêlée et tanks près, soigneurs et distance loin (IV, G8, PF) ; ordre tanks et soigneurs depuis le nord en sens horaire, DPS depuis le nord-ouest en sens inverse (IV, PF) `[V]`. G8 et HM forment d'autres paires : la fiche dit « méthode courante ». Places à 7 et 11 unités du centre (BM, qui marque la seconde « pas sûr ») `[R]`.
- Double ruée : derrière, puis seconde charge inévitable avec recul, sort contre le recul (CGW, IV, G8, HM) `[V]` ; à lancer à la moitié de l'incantation (G8, HM) `[R]` ; la pierre explose après la seconde charge (G8, BM) `[V]`.
- Chaîne de topazes : 2, 2, 3 et 3 pierres (IV, BM) ; deuxième série, les deux autres cases (CGW, G8 ; IV : une voisine) ; quatrième en diagonale de la troisième (les trois) `[V]`. Soigner les tanks avant (G8) `[R]`.
- Crachat ou Déferlante : ordre inversé (CGW, IV, G8, PF) ; équipes ouest et est (IV, G8, PF) `[V]`.
- Griffes et queue, Queue et griffes (CGW, IV, G8) `[V]` ; six griffes (IV) ou sept (CGW, BM) : la fiche dit « plusieurs ».
- Huit sauts : deux parcours seulement (IV, G8, PF) ; placements (IV, PF) `[V]`. Plan d'IV : chaque quart de l'arène porte deux marques, à environ 4 et 11 unités des axes : 1 et A au nord-ouest, B et 2 au nord-est, C et 3 au sud-est, D et 4 au sud-ouest ; ordres 1, 2, A, D, C, B, 3, 4, ou 1, 2, 3, 4, C, B, A, D. G8 compte les mêmes quarts. Le rayon étant de 12, il faut finir au fond du coin, et n'y entrer qu'après le troisième saut (premier parcours) ou le cinquième (second) : déduction faite sur ce plan `[?]`, compatible avec le moment de départ que donnent IV et PF. La traversée passe près du centre, à portée des huit sauts, avec peu de marge ; l'intervalle entre deux sauts en sadique n'est donné par aucune source. HM propose de suivre les sauts : omis.
- Flaques des sauts : aux quatre côtés ; en rater une avec les deux tanks à côté (CGW, IV) ou un tank invulnérable dedans (IV, G8, HM) ; un seul monstre avalé (IV) ; sans monstre, tout le groupe meurt (CGW, IV) `[V]`. G8 juge la seconde méthode plus sûre.
- Quatrième Lumière rubis : côté des deux pierres, une équipe par pierre, puis Rayon irradiant ou Griffes enragées (CGW, IV, G8) `[V]`.
- Cinquième : deux propres, deux de poison, toujours Crachat (CGW, PF, BM) ; équipes nord et sud (G8, PF), ouest et est (IV) `[V]` pour le principe. Flaques et griffes ensuite (IV, G8, BM ; CGW oublie les flaques) `[V]`.
- Sixième : 2, 2, 2 et 3 pierres (G8, BM ; IV : une case à deux pierres) ; case en diagonale des trois (G8, HM) `[R]` ; puis Double ruée (CGW, IV, G8) `[V]`.
- Fin : Masse, Hurlement, Crachat ou Déferlante, griffes, Masse, cinq Pulvérisations soniques, Salive acide mortelle (IV, BM ; CGW) `[V]`, vers 9 min 58 s (IV) `[R]`.

Schémas : les places des joueurs sont indicatives `[?]`.
