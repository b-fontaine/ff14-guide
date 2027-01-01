# Sources — fiche d'instance : troisième combat du Purgatoire du Pandæmonium

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Troisième des quatre combats du deuxième palier du Pandæmonium, le raid à 8 joueurs d'Endwalker (niveau 90, patch 6.2). Un seul adversaire, sur une arène ronde qui se change en trois petites plateformes reliées par des ponts.

**`SPOILER`** : ce fichier nomme le combat, le boss et des quêtes de la série. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Abyssos: The Seventh Circle | https://ffxiv.consolegameswiki.com/wiki/Abyssos:_The_Seventh_Circle (`action=raw`) | 2027-01-01 | combat de 6.2 | Déroulé complet du normal, butin |
| CGW — Abyssos: The Seventh Circle (Savage) | https://ffxiv.consolegameswiki.com/wiki/Abyssos:_The_Seventh_Circle_(Savage) (`action=raw`) | 2027-01-01 | 6.2, Écho de 20 % à jour | Déroulé complet du sadique |
| CGW — Pandæmonium, Pandæmonium: Abyssos, Pandæmonium: Abyssos (Savage) | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | à jour de 6.38 au moins | Déblocage, limites de butin |
| Icy Veins — The Seventh Circle Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/the-seventh-circle-normal-raid-guide | 2027-01-01 | 2022-08-24 (6.2) | Attaques et stratégie du normal |
| Icy Veins — The Seventh Circle (Savage) Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/the-seventh-circle-savage-raid-guide | 2027-01-01 | 2022-09-07 (6.2) | Stratégie complète du sadique |
| Gfinity — FFXIV P7 boss guide (Josh Brown) | https://www.gfinityesports.com/article/ffxiv-p7-boss-guide | 2027-01-01 | 2022-08-27 (6.2) | Normal |
| Game8 — パンデモニウム煉獄編3層（ノーマル） | https://game8.jp/ff14/477778 | 2027-01-01 | 6.2 | Normal, en japonais |
| Game8 — パンデモニウム零式煉獄編3層 | https://game8.jp/ff14/479465 | 2027-01-01 | 6.2 | Sadique, en japonais |
| Aether PF Strats — P7S | https://www.thepfstrat.com/p7s | 2027-01-01 | 6.2 | Sadique : placements courants |
| ffxiv_bossmod, modules P7NAgdistis et P7SAgdistis | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker | 2027-01-01 | 6.2 et suivants | Code d'un outil tiers, lu pour les formes, les plateformes et l'ordre des attaques |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/0929b0c05bc/ , `…/8d0f4a3b03c/` | 2027-01-01 | 7.58 | Boss, conditions, butin en français |
| Lodestone — notes 6.2, 6.25, 6.3, 6.38, 6.4, 6.5 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/6eee1ca8a733856669d901d95d2fa9db46a466e6` (6.2), `…/0210a35806ead4c80482b12a3edd9eb5e4db5bb0` (6.25), `…/764840557caa22a8f77550b480aa3c79b2e733d2` (6.3), `…/99372e256a66b3103f633b1951efb38c9a050aab` (6.38), `…/7533e7a9b6b72d8e5aad3c1e7c4247967b3ee196` (6.4), `…/e17ce5b98068f6972379cef5adbc6c4b664f9780` (6.5) | 2027-01-01 | 6.2 à 6.5 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, DawnContent, Map, PlaceName, Quest, Action, Status, BNpcName, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/n5r7/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Notes officielles aussi parcourues, sans rien sur ce combat : 6.21 (ne retouche que le quatrième combat sadique), 6.28, 6.31, 6.35, 6.51, 6.55, 6.57, 6.58, 7.0. Les notes 6.45, 6.48 et 7.01 à 7.58 n'ont pas été relues pour cette fiche ; l'état actuel est lu dans les données et sur la fiche du Lodestone, à jour de 7.58.

Non lus : le guide de Fanbyte (page vide à la lecture), celui de Pro Game Guides (bloqué), les vidéos citées par ces pages.

## purgatoire3-notes

Notes officielles `[O]` :

- 6.2 : ajout du palier, niveau 90, niveau d'objet 585 ou plus, 8 joueurs, 90 minutes, inscription seul possible par l'outil de mission. Quête « An Unwelcome Visitor », Claudien, Labyrinthos (X:8.6 Y:27.5), après « Who Wards the Warders? ». Les coffres donnent des jetons à échanger auprès de Mylenie, Labyrinthos (X:8.3 Y:27.6) ou de Djole, Radz-at-Han (X:10.3 Y:9.6) ; un jeton par combat et par semaine à la sortie.
- 6.2, sadique (ouvert le 2022-08-30) : niveau d'objet 610 ou plus pour ce combat ; outil de raid (*Raid Finder*) seulement ; pas deux fois le même job ; il faut parler à Nemjiji, Labyrinthos (X:8.4 Y:27.4), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet.
- 6.25 : « l'apparence de la zone change » une fois le combat terminé, dans les deux versions. CGW explique que l'arène s'agrandit pour permettre de poser des repères hors du disque `[R]` : sans effet sur le combat, omis de la fiche.
- 6.3 : la limite hebdomadaire sur les récompenses du palier normal est supprimée (sauf pour le quatrième combat, levée en 6.38).
- 6.38, sadique : deux coffres toujours présents, plus de limite par semaine ni sur les coffres ni sur l'entrée, accès direct à n'importe quel combat du palier.
- 6.4 : les quatre combats sadiques passent dans l'outil de mission (*Duty Finder*).
- 6.5 : l'Écho du palier sadique monte à 20 % (PV, dégâts, soins), dès le début, sans augmenter après une défaite. La date et la valeur de l'Écho précédent n'ont pas été retrouvées. Les données actuelles confirment les 20 % (InstanceContentBuff 6 : 20 au départ, 0 par défaite), et la fiche du Lodestone indique l'Écho « utilisé par défaut ».

État en 7.58 `[O]` : les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `HighEndDuty` est à faux, `WeekRestriction` à 0. Aucune des notes lues ne retouche les mécaniques de ce combat.

Écart à connaître : la feuille InstanceContent porte encore, pour ce combat sadique, `ReqInstance` = 30117, le premier combat sadique du palier. La note 6.38 dit pourtant que l'on peut aller directement à n'importe quel combat ; la fiche suit la note officielle. Le troisième palier a la même valeur dans les données (30127) malgré la même phrase dans la note 6.57.

## purgatoire3-noms

Missions `[O]` (ContentFinderCondition) : 876 « Le Purgatoire du Pandæmonium - Racines » (*Abyssos: The Seventh Circle*), niveau 90, IL 585, dans la mission aléatoire des raids normaux ; 877, la même « (sadique) », IL 610. 8 joueurs, 90 minutes. Pas de Renforts : aucune ligne de DawnContent ne cite ces missions. Plafond d'équipement : `ItemLevelSync` à 0, mais le niveau 90 plafonne à 660 (ParamGrow, `ItemLevelSync`).

Adversaire : « Vaincre Agdistis » (*Defeat Agdistis*, InstanceContentTextData 34612), le même dans les deux versions et dans les deux langues, et la fiche du Lodestone le nomme aussi `[O]`. `SPOILER` par prudence : la description officielle et les dialogues disent qui est cet adversaire et ce qui lui est arrivé, et la note de la base sur les raids récents dit que les noms de ces combats révèlent l'intrigue. Le titre « Racines » annonce aussi la nature du boss.

Ce que la fiche tait ou masque :

- le titre de la mission et le nom du boss, masqués par les champs prévus ;
- les quêtes qui suivent la première du palier : leur nom, leur PNJ (un personnage de la série) ou leur lieu dévoile l'histoire ;
- les alliés qui reconstruisent le sol, dont les dialogues donnent les noms : la fiche dit seulement que la plateforme revient ;
- l'aspect du boss. « Attis » est gardé dans les noms d'attaques : il ne désigne ni le boss ni un personnage de l'histoire. « Hémithéos » est gardé aussi, comme nom officiel de plusieurs attaques. « Racines d'Attis » n'est donnée qu'en anglais, parce que son nom français reprend le mot du titre masqué.

Déblocage du normal :

- La série commence par « “Tous les démons” » (*The Crystal from Beyond*, 70011), Nemjiji, Vieille Sharlayan, après « Arpenteur des finitudes » (70000, la dernière quête d'épopée de la 6.0) `[O]`, confirmé par CGW `[V]`.
- « L'ombre du grand geôlier » (*Who Wards the Warders?*, 70015, `SPOILER`), dernière quête du premier palier, précède la suivante `[O]` ; note 6.2, CGW et Icy Veins `[V]`.
- « Retour à la case prison » (*An Unwelcome Visitor*, 70171), niveau 90, Claudien, Labyrinthos : ouvre le palier, sans mission attachée `[O]`, confirmé par la note 6.2, CGW et Icy Veins `[V]`. C'est la seule quête que la fiche affiche : ni son nom, ni Claudien, professeur au Labyrinthos, ni le lieu ne racontent la suite.
- 70172 porte la mission 30116 (premier combat), 70173 la 30120 (deuxième), 70174 « Descente à l'Enfer » (*Servant of Violence*, `SPOILER`) la 30118, celle de ce combat (INSTANCEDUNGEON0) `[O]` ; CGW et Icy Veins la citent aussi `[V]`. Son PNJ est un personnage de l'histoire, son lieu est l'intérieur du Pandæmonium : la fiche ne les donne pas.

Déblocage du sadique : aucune des quêtes du palier (70171 à 70176) ne porte la mission 30119 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Nemjiji, Labyrinthos `[O]`, après « D'Héphaïstos à Lahabrea » (*Truth Imperfect*, 70176, `SPOILER`), la quête qui suit le quatrième combat normal (CGW) ; Icy Veins : après le palier normal `[V]`. La note officielle masque le nom de la quête.

Carte `[O]` : n5r7/00, « Bloc des créations arborescentes » (*The Hollow Purgatory*), SizeFactor 400, un disque clair centré, de rayon 3,9 % de l'image, soit 20 unités : c'est l'arène ronde. Les trois plateformes n'y sont pas dessinées. D'après ffxiv_bossmod `[R]` : rayon 10, centres à 16,5 unités du centre, au sud, au nord-est et au nord-ouest, ponts larges de 8 ; Icy Veins, CGW et Game8 les situent aux mêmes endroits `[V]`.

Animaux `[O]` (BNpcName) : io immature (*Immature Io*, 11378), stymphalide immature (*Immature Stymphalide*, 11379), minotaure immature (*Immature Minotaur*, 11380). L'io est décrit comme un bélier (Icy Veins, Gfinity), un béhémoth (Icy Veins), un bovin (Game8) ou un taureau (PF Strats, ffxiv_bossmod) : la fiche dit « taureau ».

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Grandes branches d'Attis | Bough of Attis | 30713 à 30719, 30753 à 30759 | avant : cercles de 19 ; arrière : cercle de 25 ; côté : rectangle de 50 sur 25 |
| Miracle d'hémithéos | Hemitheos's Holy | 30727, 30728, 30770 | cercle de 6 sur chacun |
| Méga Chatoiement d'hémithéos | Hemitheos's Glare III | 30711, 30712, 31226, 30752 | anneau de 30 ; disque sûr de 5 (ffxiv_bossmod) |
| Branche de vie et de mort | Immortal's Obol | 30709, 30732 | dégâts selon la distance au centre, puis chute |
| Extra Vent d'hémithéos | Hemitheos's Aero II | 30729, 30730 | cercle de 8 sur chaque tank |
| Étincelle de vie | Spark of Life | 30731, 30777 | toute l'arène |
| Fruits de la vie | Forbidden Fruit | 30720, 30721, 30736 | — |
| Lune statique | Static Moon | 30722, 30738 | cercle de 10 (une plateforme entière) |
| Assaut stymphalide | Stymphalian Strike | 30723, 30741 | ligne de 60, large de 8 (un pont) |
| Lames d'Attis | Blades of Attis | 30724 à 30726, 30766 | cercles de 7, qui avancent |
| Explosion, Grosse explosion | Burst, Big Burst | 30781, 30782, 30764, 30765 | tour de 5 ; toute l'arène si elle est vide |
| Giga Vent d'hémithéos | Hemitheos's Aero IV | 30784, 30785, 31243, 30772 | recul |
| Extra Vent étendu / concentré | Dispersed / Condensed Aero II | 30773 à 30776 | cercle de 8 sur deux joueurs / de 6 à partager |
| Méga Miracle d'hémithéos | Hemitheos's Holy III | 30778, 30779, 30748 | cercle à partager, 6 |
| Tracé de sigil | Inviolate Bonds | 30746 | — |
| Méga Vent d'hémithéos | Hemitheos's Aero III | 30747 | cercle de 7 |
| Racines d'Attis | Roots of Attis | 30734 | détruit des ponts |
| Multisort | Multicast | 31221 | — |
| Chemin statique | Static Path | 30739, 30740 | ligne de 60, large de 8 |
| Frappe rafale | Bronze Bellows | 30742 | ligne de 60, large de 8 |
| Taillade catabatique | Bullish Slash | 30743 | cône |
| Balayage catabatique | Bullish Swipe | 30744, 30745 | cône |
| Tracé de sigils multiples | Inviolate Purgation | 30750 | — |
| Tornade d'hémithéos | Hemitheos's Tornado | 30751 | cercle de 25, retardé |
| Éclair de vie | Light of Life | 30946, 30783 | toute l'arène |
| Chatoiement d'hémithéos | Hemitheos's Glare | 30760, 30761 | cercles de 6 qui suivent |
| Bourgeonnement de vie féroce / morbide / chaotique | Famine's / Death's / War's Harvest | 31311 à 31313 | — |

Effets `[O]` (Status) : Sigil du vent (*Inviolate Winds*, 3308, 3397), Sigil sacré (*Holy Bonds*, 3309, 3398), Double sigil du vent (*Purgatory Winds*, 3310, 3391 à 3393), Double sigil sacré (*Holy Purgation*, 3311, 3394 à 3396). Le texte du double sigil dit bien qu'une sphère à retardement reste au sol.

Compétences de joueur `[O]` : Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559).

Butin (Lodestone) `[O]` : normal, 10 mémoquartz poétiques, des jetons « … rouillés du Purgatoire » et le rouleau « Scream » ; sadique, 15 mémoquartz poétiques, un « Codex du Purgatoire - Tome 3 » et des coffres d'équipement (jambes ; tête, mains, pieds) de niveau d'objet 630.

## purgatoire3-normal

CGW = Console Games Wiki, IV = Icy Veins, GF = Gfinity, G8 = Game8, BM = ffxiv_bossmod.

- Grandes branches d'Attis : mains ramenées, coup à l'avant ; mains tendues au-dessus de l'arène, coup à l'arrière (les quatre guides) `[V]`. Après l'avant, une main avance du côté des flèches et jette dans le vide (les quatre) `[V]`. CGW dit que le balai est « en diagonale » ; BM donne un rectangle de 25 de large, soit la moitié de l'arène `[R]`. Pas de bord (CGW) `[R]`.
- Miracle puis Méga Chatoiement : s'écarter, puis centre (les quatre) `[V]` ; puis coup à l'arrière et coup à l'avant (CGW, IV ; GF pour l'arrière) `[V]`.
- Branche de vie et de mort : trois cercles sûrs, au nord-ouest, au nord-est et au sud (CGW, G8, GF pour le nombre) ; mortel ailleurs (CGW) ; dégâts plus faibles loin du centre (IV, G8) `[V]`.
- Ponts, puis coup à l'avant avec balai (CGW, GF) `[V]`.
- Extra Vent : deux tanks en cercle (les quatre) ; une plateforme chacun (CGW) ; G8 : n'importe où si l'on ne touche personne `[V]`. Étincelle de vie : dégâts et saignement (les quatre) `[V]`.
- Io : toute la plateforme, attendre sur les ponts (CGW, IV, GF, G8) `[V]`. On ne peut pas les cibler (CGW, IV) `[V]`.
- Lames : entrer là d'où elles partent (CGW, IV, GF, G8) `[V]` ; deux séries la première fois (CGW) `[R]`, trois sur l'arène ronde (CGW, GF, G8) ; après la deuxième explosion (CGW) `[R]`.
- Oiseaux : ligne par le pont et le milieu de la plateforme d'en face ; places étroites sur les côtés (CGW, G8) ; éviter les ponts (IV) `[V]`. Le sens dans lequel ils tournent dans le schéma est un exemple `[?]`.
- Méga Chatoiement alors que le centre est vide : attendre le retour du sol (les quatre) ; message à l'écran (CGW) `[V]`.
- Io et Miracle ensemble sur l'arène ronde (CGW, IV, G8, GF) ; se répartir des deux côtés (IV, GF) `[V]`.
- Coup à l'arrière avec deux oiseaux face à face : la disposition et la consigne « tout au nord » viennent de CGW seul `[R]` ; IV et GF disent seulement que les mains et les animaux se combinent.
- Io et tours : une au nord-ouest, une au nord-est, deux au sud (CGW) ; attendre les io, puis entrer (CGW, IV, GF, G8) ; un joueur au moins (CGW, IV, GF) `[V]`. Coup à l'avant puis trois Étincelles (CGW ; IV pour les trois) `[V]`.
- Giga Vent depuis une plateforme, avec deux oiseaux et un io (CGW, G8 ; IV : ne pas atterrir chez l'io) ; annulable (CGW, G8) ; sinon viser un pont (CGW) ou la plateforme d'un oiseau (G8) `[V]`. BM hésite sur la distance du recul (20 à 26) : omise.
- Lames et Miracle, Étincelle, Extra Vent, Méga Chatoiement, puis répétition (CGW ; IV pour Miracle et la répétition) `[V]`. CGW précise qu'à la reprise le recul est remplacé par un io, un oiseau et un coup à l'arrière `[R]` : la fiche dit « les mêmes attaques ».

Schémas : le centre des coups de mains n'est donné par aucune source. Les cercles du coup à l'avant (rayon 19) sont posés sur les plateformes du nord, le cercle de l'arrière (rayon 25) sur celle du sud, d'après les commentaires de BM ; cela retombe sur « les deux tiers avant » et « le tiers arrière » de CGW, et sur le débordement que CGW décrit `[?]`. La place exacte des tours sur la plateforme sud est indicative `[?]`. Le balai n'est pas dessiné. Le cercle de danger de la chute (15 unités) est celui de BM `[R]`.

## purgatoire3-sadique

IV, G8, CGW, BM comme ci-dessus ; PF = Aether PF Strats.

- Deux équipes de quatre et places d'écart (IV, CGW, PF, G8) `[V]`. Cibles par camp, DPS ou tanks et soigneurs (G8, IV, CGW) `[V]`. Un joueur tombé revient mort et peut être ranimé (CGW) `[R]`.
- Attaques de base sur les deux premiers de l'inimitié (les quatre) ; Extra Vent étendu ou concentré, au hasard (CGW, G8), avec brûlure de vent (CGW, IV, G8) `[V]`.
- Lames et Branche de vie et de mort : plateforme du côté du plus grand écart (IV, G8) `[V]` ; au bord, puis avancer (IV) `[R]`.
- Premiers fruits : deux oiseaux, un io, coup à l'arrière, deux coups à partager ; plateforme du nord sans io (IV, CGW ; G8 dit d'aller où naît un seul oiseau), une équipe près du boss et l'autre loin (IV, G8) `[V]`.
- Tracé de sigil : effets par camp, numérotés ; sud d'abord, puis plateforme du nord non balayée, avec échange (IV, CGW, G8) `[V]`. Racines d'Attis, pont nord (IV, CGW, BM) `[V]`.
- Multisort : trois oiseaux, recul annulable, cercle sur chacun (IV, CGW, G8) ; annuler le recul (IV, CGW), ou se laisser pousser du sud vers les plateformes du nord sauf les soigneurs (G8) `[V]`. Répartition trois, trois, deux : G8 `[R]`, donnée comme exemple.
- Racines sur tous les ponts, puis trois io et un pont central, par équipe (IV, CGW, G8) ; quelques pas seulement (G8) `[V]`. Coup à l'avant et coup sur les tanks (IV, CGW, BM) `[V]`.
- Io et trois minotaures : quatre liens, deux liens, deux joueurs sans lien au minotaure du centre (IV, G8, CGW) `[V]` ; lien étiré qui devient violet (CGW) `[R]`.
- Retour à l'arène ronde : recul central, coups à partager, lames ; une équipe de chaque côté (IV, CGW, G8) ; pas plein côté (G8), deux façons de faire selon IV `[V]`.
- Quatre oiseaux liés et quatre tours (IV, CGW, G8) ; charge hors des tours, recul annulé (les trois) ; tours prises du côté intérieur (G8) `[V]`. BM et CGW : le groupe subit de très gros dégâts si une tour est vide.
- Sigils multiples : quatre numéros, un camp s'écarte et l'autre partage ; deuxième explosion, cercle de 25 ou anneau ; à huit d'une plateforme du nord à l'autre, en commençant par celle sans io (IV, PF, CGW, G8), groupes et écarts au milieu et au fond de la plateforme (PF), parce que le cercle retardé de 25 unités déborde sur la voisine, dont le centre est à 28,6 unités (données, BM) ; Éclair de vie après le II et le IV (IV, CGW, G8) `[V]`. Le même camp peut s'écarter deux fois de suite (G8) `[R]`.
- Deux oiseaux et cercles qui suivent : plateforme vide, puis pont qui revient vers la plateforme que les oiseaux ne traversent pas (IV, CGW, G8) `[V]`.
- Féroce : six minotaures, deux oiseaux ; sans lien sur la plateforme sans oiseau, liés en face (IV, CGW, G8) `[V]`. Sprint (G8) `[R]`.
- Morbide : deux méthodes, dont une à places fixes avec l'invulnérabilité des deux tanks sur le pont libre (IV, PF, G8) `[V]`. IV et PF prennent la plateforme de l'io comme sud, G8 comme nord : la fiche dit « décidée d'avance d'après la plateforme du taureau ».
- Chaotique : un camp lié à l'io, deux joueurs aux oiseaux, deux aux minotaures (IV, CGW, G8) ; lien des minotaures toujours un peu court, à encaisser (CGW, G8) `[V]`. Les places diffèrent entre IV, PF, CGW et G8 : la fiche renvoie au groupe.
- Fin : Étincelle, coup à l'avant avec deux coups à partager au sud, deux Étincelles, puis Éclair de vie qui élimine le groupe (IV, CGW, G8, BM) `[V]`, vers 11 min 13 s (IV) `[R]`.

Schéma des sigils multiples : le taureau au nord-est est un exemple.

Schémas : la distance des quatre tours au centre (12 unités) et le sens des oiseaux sont indicatifs `[?]`. L'endroit où naissent les animaux change d'un passage à l'autre : les phases qui en dépendent n'ont pas de schéma.
