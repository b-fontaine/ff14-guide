# Sources — fiche d'instance : quatrième et dernier combat du Purgatoire du Pandæmonium

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Dernier des quatre combats du deuxième palier du Pandæmonium, le raid à 8 joueurs d'Endwalker (niveau 90, patch 6.2). Le normal se joue en un seul combat, le sadique en deux parties, dans la même arène.

**`SPOILER`** : ce fichier nomme le combat, le boss et des quêtes de la série. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Abyssos: The Eighth Circle | https://ffxiv.consolegameswiki.com/wiki/Abyssos:_The_Eighth_Circle (`action=raw`) | 2027-01-01 | combat de 6.2 | Déroulé complet du normal, butin |
| CGW — Abyssos: The Eighth Circle (Savage) | https://ffxiv.consolegameswiki.com/wiki/Abyssos:_The_Eighth_Circle_(Savage) (`action=raw`) | 2027-01-01 | 6.2, Écho de 20 % à jour | Déroulé complet du sadique, deux parties |
| Icy Veins — The Eighth Circle Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/the-eighth-circle-normal-raid-guide | 2027-01-01 | 2022-08-24 (6.2) | Attaques et stratégie du normal |
| Icy Veins — The Eighth Circle Phase 1 et Phase 2 (Savage) (Lyra) | https://www.icy-veins.com/ffxiv/the-eighth-circle-phase-1-savage-raid-guide , `…/the-eighth-circle-phase-2-savage-raid-guide` | 2027-01-01 | 2022-10-07 (6.21) | Stratégie complète du sadique |
| Kamigame — パンデモニウム煉獄編4層（ノーマル） | https://kamigame.jp/ff14/page/257610714984777403.html | 2027-01-01 | 6.2 | Normal, en japonais |
| browsegames — 煉獄編ノーマル攻略メモ | https://browsegames.net/ff14/ (article « FF14パンデモニウム煉獄編ノーマル攻略メモ ») | 2027-01-01 | 6.2 | Normal, en japonais, notes dans l'ordre du combat |
| ff14a.net — 煉獄編4 ノーマル | https://ff14a.net/raids-pandemonium-abyssos-4 | 2027-01-01 | 6.2 | Normal, en japonais, une ligne par attaque |
| Game8 — パンデモニウム零式煉獄編4層前半, 後半 | https://game8.jp/ff14/480095 , https://game8.jp/ff14/480771 | 2027-01-01 | 6.2 | Sadique, en japonais, étape par étape |
| Arutora — 零式煉獄編4層前半, 後半 | https://arutora.com/24829 , https://arutora.com/24956 | 2027-01-01 | 2022-10-17 (6.21) | Sadique, en japonais, explique le principe de chaque mécanique |
| Aether PF Strats — P8S | https://www.thepfstrat.com/p8s | 2027-01-01 | 6.2 | Sadique : placements courants en groupe public |
| ffxiv_bossmod, modules P8NHephaistos, P8S1Hephaistos, P8S2Hephaistos | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker | 2027-01-01 | 6.2 et suivants | Code d'un outil tiers, lu pour les formes, l'arène et l'ordre des attaques |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/4d2ad8ae660/ , `…/415152e3e5d/` | 2027-01-01 | 7.58 | Boss, conditions, butin en français |
| Lodestone — notes 6.2, 6.25, 6.3, 6.38, 6.4, 6.41, 6.45, 6.5 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/6eee1ca8a733856669d901d95d2fa9db46a466e6` (6.2), `…/0210a35806ead4c80482b12a3edd9eb5e4db5bb0` (6.25), `…/764840557caa22a8f77550b480aa3c79b2e733d2` (6.3), `…/99372e256a66b3103f633b1951efb38c9a050aab` (6.38), `…/7533e7a9b6b72d8e5aad3c1e7c4247967b3ee196` (6.4), `…/206252cf44521050b5af5ef91bc431c047971711` (6.41), `…/51b2d2411784c35314a5684b0467898c3feca108` (6.45), `…/e17ce5b98068f6972379cef5adbc6c4b664f9780` (6.5) | 2027-01-01 | 6.2 à 6.5 | Accès, butin, Écho |
| Forum officiel — Patch 6.21 Notes | https://forum.square-enix.com/ffxiv/threads/471729-Patch-6.21-Notes | 2027-01-01 | 6.21 | Copie des notes ; même texte sur le forum d'Icy Veins |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, TerritoryType, Map, Quest, Action, Status, BNpcName, Item (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/n5r8/00` | 2027-01-01 | version de données du jour | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Non lus : Ultimate Uncoiled (accès refusé), Gfinity (article disparu), les vidéos citées par ces pages. Game8 n'a pas de page sur le normal retrouvée. Les notes de 6.51 à 7.58 n'ont pas été relues pour cette fiche ; l'état actuel est lu dans les données et sur les fiches du Lodestone, à jour de 7.58.

## purgatoire4-notes

Notes officielles `[O]` :

- 6.2 : ajout du palier, niveau 90, niveau d'objet 585 ou plus, 8 joueurs, 90 minutes, inscription seul possible par l'outil de mission. Les coffres donnent des jetons à échanger auprès de Mylenie, Labyrinthos (X:8.3 Y:27.6) ou de Djole, Radz-at-Han (X:10.3 Y:9.6). Ce combat donne en plus une « Épée rouillée du Purgatoire » (*Unsung Blade of Abyssos*), une par semaine à la sortie, à échanger contre un « Mémoquartz hyperfin » (*Ultralight Tomestone*), qui sert à obtenir une arme.
- 6.2, sadique (ouvert le 2022-08-30) : niveau d'objet 610 ou plus ; outil de raid (*Raid Finder*) seulement ; il faut parler à Nemjiji, Labyrinthos (X:8.4 Y:27.4), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet.
- 6.21 : les points de vie du boss sont réduits en sadique, dans les deux parties. La note explique que les valeurs d'origine étaient environ 1 % trop hautes ; CGW parle de 3 % en première partie et 1 % en seconde `[?]`.
- 6.3 : plus de limite par semaine sur les récompenses du normal, sauf l'Épée rouillée de ce combat ; il en faut désormais quatre au lieu de sept pour un Mémoquartz hyperfin.
- 6.38 : plus de limite par semaine sur l'Épée rouillée. Sadique : deux coffres toujours présents, plus de limite par semaine ni sur les coffres ni sur l'entrée, accès direct à n'importe quel combat du palier.
- 6.4 : les quatre combats sadiques passent dans l'outil de mission (*Duty Finder*).
- 6.41, 6.45, 6.5 : l'Écho du palier sadique passe à 10, 15 puis 20 % (PV, dégâts, soins), dès l'entrée, sans augmenter après une défaite. Les données actuelles le confirment (InstanceContentBuff 6).

État en 7.58 `[O]` : les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `HighEndDuty` est à faux, `WeekRestriction` à 0. Aucune des notes lues ne retouche les mécaniques de ce combat.

Écart à connaître : la feuille InstanceContent porte encore, pour ce sadique, `ReqInstance` = 30117, le premier combat sadique du palier. La note 6.38 dit pourtant que l'on peut aller directement à n'importe quel combat ; la fiche suit la note officielle, comme pour les autres combats du palier.

## purgatoire4-noms

Missions `[O]` (ContentFinderCondition) : 883 « Le Purgatoire du Pandæmonium - Hérédité » (*Abyssos: The Eighth Circle*), niveau 90, IL 585, 90 minutes ; 884, la même « (sadique) », IL 610, 120 minutes. 8 joueurs. Pas de Renforts : aucune ligne de DawnContent ne cite ces missions. Plafond d'équipement : `ItemLevelSync` à 0, mais le niveau 90 plafonne à 660 (ParamGrow, `ItemLevelSync`).

Adversaire : « Vaincre Héphaïstos » (*Defeat Hephaistos*, InstanceContentTextData 35033), le même dans les deux versions et dans les deux langues `[O]`. `SPOILER` : la description officielle dit qui il est et ce qu'il veut. Le titre « Hérédité » annonce aussi l'intrigue.

Ce que la fiche tait ou masque :

- le titre de la mission et le nom du boss, masqués par les champs prévus ;
- les quêtes qui suivent la première du palier : leur nom, leur PNJ ou leur lieu dévoile l'histoire ;
- « Brasier d'hémithéos », « Brasier de tyran » et « Miracle ténébreux de tyran » : ces surnoms du boss disparaissent, la fiche écrit « Brasier » et « Miracle ténébreux » ;
- « Destruction de l'ego » (*Ego Death*) et « Poing du maître » (*Dominion*) : décrits sans être cités, parce qu'ils parlent du boss ;
- « Création d'ombres » et « Ordre de création » (*Illusory Creation*, *Creation on Command*) : décrits par ce qu'on voit, des copies du boss ;
- les dialogues, et ce que montre la scène entre les deux parties : la fiche dit seulement « seconde partie ».

Déblocage du normal :

- La série commence par « “Tous les démons” » (*The Crystal from Beyond*, 70011), Nemjiji, Vieille Sharlayan, après la dernière quête d'épopée de la 6.0 `[O]` ; détail et recoupement dans `sources/game/instances-pandaemonium-purgatoire-3.md#purgatoire3-noms` `[V]`.
- « Retour à la case prison » (*An Unwelcome Visitor*, 70171), Claudien, Labyrinthos : ouvre le palier `[O]`, confirmé par Icy Veins `[V]`. C'est la seule quête que la fiche affiche.
- 70172, 70173, 70174 (`SPOILER`) portent les trois premiers combats. 70175 « Un ennemi nommé désir » (*One Final Wish*, `SPOILER`) porte la mission 30122, celle de ce combat `[O]` ; CGW et Icy Veins la citent aussi `[V]`.

Déblocage du sadique : aucune des quêtes du palier (70171 à 70176) ne porte la mission 30123 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Nemjiji, Labyrinthos `[O]`, après « D'Héphaïstos à Lahabrea » (*Truth Imperfect*, 70176, `SPOILER`), la quête qui suit ce combat (CGW) ; Icy Veins : après le palier normal `[V]`.

Carte `[O]` : n5r8/00, « Laboratoire d'études des secrets du vivant » (*Stygian Insenescence Cells*), SizeFactor 400, un carré clair centré d'environ 46 unités de côté. C'est la seule carte du lieu dans la feuille Map, et les deux missions l'emploient. ffxiv_bossmod donne une arène de 40 unités de côté au même centre, pour le normal et pour les deux parties du sadique `[R]` ; la bande qui reste est le bord en feu `[?]`. L'arène compte seize cases, séparées par des lignes claires, et neuf zones séparées par des lignes sombres (Icy Veins, Game8, Arutora) `[V]`.

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Flammes de la création | Genesis of Flame | 30981, 31044, 31050 | toute l'arène |
| Bête enflammée (Crocs embrasants, Aile embrasante) | Sunforge (Scorching Fang, Sun's Pinion) | 30956 à 30959, 30992 à 30995 | serpent : bande de 14 au milieu ; oiseau : 14 de chaque côté |
| Serpent-canon | Flameviper | 30984, 31045, 31046 | ligne de 60, large de 5 |
| Mutation corporelle | Reforged Reflection | 31051, 31052 | — |
| Pas ardents | Blazing Footfalls | 30976, 31032 | — |
| Traînée ardente | Trailblaze | 30989, 31038 | toute l'arène, recul de 10 vers les côtés |
| Impact quadrupède | Quadrupedal Impact | 28931, 28932, 28934 | recul de 20 (normal), de 30 (sadique) d'après BM `[R]` |
| Écrasement quadrupède | Quadrupedal Crush | 28933, 28935 | cercle de 30 |
| Cabrage ravageur, Exhaussement | Rearing Rampage, Uplift | 31147, 31027 à 31029 | toute l'arène ; cercles de 6 |
| Piétinement mortel | Stomp Dead | 31030, 31031 | cercle de 6, à deux |
| Choc quadrupède | Footprint | 28937 | recul de 20 depuis le centre |
| Coup de pied du serpent | Snaking Kick | 31017 | cercle de 10 autour du boss |
| Dans l'ombre, Pétrification, Gorgonéion | Into the Shadows, Petrifaction, Gorgoneion | 30971 à 30973, 31018 à 31020 | regard ; toute l'arène |
| Crachat de gorgone | Gorgospit | 28631, 30975, 31026 | ligne de 60, large de 10 |
| Vague d'énergie explosive | Ektothermos | 30974 | toute l'arène |
| Malédiction de gorgone | Gorgomanteia | 31002 | — |
| Œil pétrifiant / venin reptilien / lueur pétrifiante / poison insidieux | Eye / Blood / Crown / Breath of the Gorgon | 31021 à 31024 | cône de 25 ; cercle de 5 ; toute l'arène ; cercle de 6 |
| Quadruple tempête enflammée | Fourfold Fires | 30962, 30961, 31060 | dégâts selon la distance aux coins |
| Serpents de flammes ascendants | Chthonic Vent | 30960, 30963 à 30966, 31011 à 31014 | cercles de 23, centrés à 15 unités du centre sur chaque axe |
| Boutefeux magiques (Explosion de braises) | Volcanic Torches (Torch Flame) | 30967, 30968, 31015 | cases de 10 |
| Brasier d'hémithéos | Hemitheos's Flare | 30982, 30983, 29390 | cercle de 6 |
| Octobrasier / Tetrabrasier / Dibrasier (conceptuel) | (Conceptual) Octaflare / Tetraflare / Diflare | 30996 à 30999, 31000, 31001, 31003, 31005, 31006 | cercle de 6 sur chacun / de 3 à deux / de 6 à quatre |
| Flammes orientées multiples, Vipère élancée | Manifold Flames, Nest of Flamevipers | 31007 à 31010 | cercle de 6 sur un camp, puis lignes de 60, larges de 5 |
| Aion pur | Aioniopyr | 31199 | toute l'arène |
| Miracle ténébreux de tyran | Tyrant's Unholy Darkness | 31197, 31198 | cercle de 6 sur deux joueurs |
| Description rituelle, Incantation forcée | Natural Alignment, Twist Nature | 31163, 31164 | — |
| Extra Feu, Méga Feu, Tri Feu, Di Gel forcés | Forcible Fire II, Fire III, Trifire, Difreeze | 31165 à 31168 | cercles de 6 (5 pour Di Gel) |
| Brasier de tyran | Tyrant's Flare | 31369, 31370, 31368 | cercle de 6, puis de 8 pendant Cendrage universel |
| Enfer cendreux | Ashing Blaze | 31191, 31192 | moitié de l'arène |
| Flamme de Megiddo | End of Days | 31371, 31161 | ligne de 60, large de 10 |
| Inversion magique | Inverse Magicks | 31170 | — |
| Manipulation conceptuelle, Bascule conceptuelle | High Concept, Conceptual Shift | 31148 à 31151 | toute l'arène ; explosion de 20 |
| Activation arcanique, Effacement conceptuel | Arcane Control, Deconceptualize | 31158, 31374 | tours de 3 |
| Cendrage universel | Limitless Desolation | 30189, 30192, 31189 | cercles de 6 ; tours de 4 |
| Destruction de l'ego | Ego Death | 31162, 31204 | toute l'arène |
| Aion agonia | Aionagonia | 31266 | toute l'arène |
| Poing du maître, Grande surrection, Surrection | Dominion, Orogenic Deformation, Orogenic Shift | 31193, 31195, 31196 | toute l'arène ; cercles de 6 ; tours de 3 |

Effets `[O]` (Status) : Première cible (*First in Line*, 3004), Deuxième cible (*Second in Line*, 3005) ; Malédiction de gorgone : œil pétrifiant, venin reptilien, lueur pétrifiante, poison insidieux (3351, 3326, 3352, 3327) ; Concept immature α, β, γ (*Imperfection*, 3330 à 3332) ; Concept mature (*Perfection*, 3333 à 3335) ; Concept adverse simple (*Solosplice*, 3345), Concepts adverses multiples (*Multisplice*, 3346), Concept adverse puissant (*Supersplice*, 3347) ; Conceptualisation : créature volante, créature marine, Raijû, esprit des flammes, oiseau immortel (3337 à 3340, 3344) ; Puissance de l'oiseau immortel (*Everburn*, 3406).

Compétences de joueur `[O]` : Provocation (*Provoke*, 7533), Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559), Rétorsion (*Reprisal*, 7535), Restreinte (*Feint*, 7549).

Butin (Lodestone) `[O]` : normal, 10 mémoquartz poétiques, des jetons rouillés du Purgatoire et l'Épée rouillée ; sadique, 15 mémoquartz poétiques, un « Codex du Purgatoire - Tome 4 », un coffre pour le torse de niveau d'objet 630 et un coffre d'arme de niveau d'objet 635.

## purgatoire4-normal

CGW = Console Games Wiki, IV = Icy Veins, KG = Kamigame, BG = browsegames, FA = ff14a.net, BM = ffxiv_bossmod.

- Flammes de la création : toute l'arène ; bord en feu ensuite, avec brûlure, sans chute possible (CGW, IV, FA) `[V]`. La brûlure : environ 15 000 toutes les 3 secondes à la sortie (BG) `[R]`, omis.
- Bête enflammée : serpent, bande du milieu ; oiseau, les deux côtés (les cinq) `[V]`. Trois fois de suite au début (CGW) `[R]`.
- Serpent-canon : coup lourd sur le tank (les cinq), en ligne (CGW, KG, BM) `[V]` ; saignement (CGW) `[R]`.
- Ordre des deux formes : CGW décrit les serpents d'abord ; IV, KG, BG et FA les quatre pattes d'abord. Le sadique tire l'ordre au sort : la fiche ne donne donc pas d'ordre pour le normal `[?]`.
- Pas ardents : course au centre qui pousse vers les côtés, puis reculs depuis des marques au bord (les cinq) `[V]`. Deux marques, puis trois dans la suite (CGW) ; BG et KG comptent trois reculs en tout, course comprise, FA « plusieurs » `[V]`. Se placer près de la marque, dos à l'endroit visé, et reculs qu'on ne peut pas annuler (CGW seul) `[R]`. Commencer juste à côté de la ligne, du côté de la première marque (BM) ; se servir de la course pour se placer (IV) `[V]`. BM n'écarte pas que le recul puisse être annulé.
- Cabrage ravageur : tout le groupe (les cinq) `[V]`.
- Dans l'ombre : deux yeux tournent, puis deux gorgones ; ne pas regarder (les cinq) ; les vaincre avant la fin de Gorgonéion (CGW, IV, KG, BG) ; une par tank (CGW) `[V]`. Large ligne vers un joueur au hasard (les cinq) ; mortelle (CGW) `[V]`. Vague d'énergie explosive ensuite (les cinq) `[V]`.
- Quadruple tempête enflammée : tous au centre (les cinq) `[V]` ; flaques dans les coins (CGW, IV, BG, KG) `[V]`.
- Serpents de flammes ascendants : deux flaques explosent, puis les serpents sautent (les cinq) ; côte à côte, milieu du côté opposé ; en diagonale, les coins (FA) ; centres et taille : BM et données `[V]`. Le nombre de sauts varie selon les sources (un, puis trois pour CGW ; deux pour IV et BG) : la fiche dit « à son tour » sans compter.
- Boutefeux magiques : les trois quarts de l'arène, bande libre au bord, à l'opposé du virage (CGW, KG ; IV : une colonne libre) `[V]`. La seconde fois avec « Brasier » : cercle sur chacun (CGW), sur quatre joueurs (KG, BG) : la fiche dit « sur des joueurs » `[V]`.
- Suite : quatre copies qui brûlent les bords, deux flammes bleues, flaques et flammes ensemble, trois marques de saut (CGW ; KG pour les mélanges) `[V]` ; répétition (CGW, IV, BG) `[V]`.

Schémas : la taille des cercles des coins est indicative, l'attaque n'ayant pas de bord net `[?]`. Le côté libre et les flammes sont des exemples.

## purgatoire4-sadique-1

G8 = Game8, AR = Arutora, PF = Aether PF Strats ; CGW, IV, BM comme ci-dessus.

- Places, paires, deux équipes (IV, CGW, G8, PF) ; bord mortel (CGW) `[V]`.
- Tetrabrasier ou Octobrasier conceptuel, flammes, puis animal et attaque retenue ensemble (les quatre) ; trois cases sur quatre explosent dans chaque quart, jamais de coin sûr (IV, G8 ; AR donne les trois dessins possibles) `[V]`.
- Serpent-canon : deux coups, échange puis reprise (les quatre) ; invulnérabilité insuffisante (CGW seul) `[R]`.
- L'ordre des deux formes est tiré au sort, puis il alterne (IV, G8, AR, BM) `[V]`. La fiche les range dans un ordre fixe.
- Quatre pattes, première fois : recul du centre annulable (les quatre) ; quatre coups, deux cercles à chaque fois, puis quatre sauts sur le plus éloigné, à deux, dans l'ordre (les quatre) `[V]`. Placement en triangle, un angle du carré central et le centre (IV, G8, AR, PF) `[V]` ; l'angle change selon les groupes (nord-est pour PF et AR, nord-ouest pour G8) : celui du schéma est un exemple. Dégâts physiques (IV, G8) `[V]`.
- Serpents, première fois : cercle du boss mortel, effets, deux fois deux gorgones, œil puis venin (les quatre) `[V]`. Les priorités diffèrent : la fiche renvoie au groupe. Le rapport entre le sens de rotation des yeux et l'endroit de sortie est contredit d'une source à l'autre (et dans CGW même) : omis.
- Copies : oiseau et serpent à angle droit, zone sûre aux deux bouts du côté de l'oiseau ; cercle sur un camp, ligne sur les quatre plus proches ; puis deux animaux pareils, avec paires ou lignes sur chacun (IV, CGW, G8, AR) ; les lignes en X, sur les diagonales (CGW, G8, AR) `[V]`.
- Coin libre d'après le virage au sud-ouest (IV, CGW, G8, AR) `[V]`.
- Flaques : attaque retenue, centre, trois explosions, équipes et partage à la deuxième, animal et attaque retenue à la fin (les quatre) `[V]`. Une équipe à l'ouest, l'autre à l'est (IV, G8, PF) ; AR : nord et sud, selon les groupes.
- Serpents, deuxième fois : quatre gorgones, bords brûlés, œil et venin en deux temps, venin hors des gorgones, copie qui en détruit deux, lueur derrière, poison partagé à quatre devant (les quatre) `[V]`.
- Quatre pattes, deuxième fois : saut au nord ou au sud, partage retenu, quatre marques, flammes à la fin (les quatre) `[V]`. IV : se tenir juste hors de la ligne sombre.
- Limite : environ 7 min 45 (IV) ; moitié de la vie (CGW, G8 : 49 %) `[V]`. Reprise à la seconde partie après une défaite (CGW) `[R]`.

Schémas : le choix des cases, des côtés et des coins est un exemple à chaque fois. Les largeurs viennent des données.

## purgatoire4-sadique-2

- Attaques normales partagées par les deux tanks ; Aion pur et saignement ; cercle sur chaque tank, se séparer puis se recoller ; invulnérabilité possible (IV, CGW, G8, AR) `[V]`.
- Description rituelle : deux joueurs du même camp, dégâts continus, toute autre attaque qui les touche tue le groupe ; partage ou écart, puis moitié d'arène (les quatre) `[V]`.
- Flamme : les trois plus éloignés, à deux. Flocon : les deux plus proches, à trois. Une rangée libre, première ou deuxième depuis le nord, puis l'autre (les quatre) ; un tank et un DPS de mêlée désignés pour traverser (IV, G8, AR) `[V]`.
- Manipulation conceptuelle, première fois : lettres courtes à part, partage à deux avec α long, à trois avec β et γ longs (IV, G8, AR ; CGW donne le β au partage à deux) `[V]`. Endroits : trois côtés et le quatrième pour les partages (G8, AR), quatre coins (IV, CGW) : la fiche dit « l'endroit prévu » et « le dernier côté ».
- Couleurs : vert α β, violet β γ, bleu α γ (les quatre) `[V]`. Deux tours puis quatre, du nord au sud (les quatre ; positions : BM) `[V]`. Lettres longues au nord (G8, AR) ou au sud (IV, CGW) : la fiche dit d'en convenir.
- Cendrage universel : quatre fois deux joueurs, ne pas bouger avant d'être touché, cercle au croisement des lignes, tours dans le même ordre (IV, G8, AR, CGW) `[V]`. Rangées exactes : IV dit les trois premières ; G8 et AR les répartissent autrement ; BM suit IV.
- Deuxième Description rituelle : Inversion magique sur un marqué ou sur les deux (les quatre) ; une seule rangée libre dès le début (IV, G8, AR, BM) ; pour AR l'ordre entre partage ou écart et flamme ou flocon est tiré au sort, pour IV et BM le premier couple vient toujours d'abord `[?]` : la fiche ne tranche pas ; moitié d'arène à la fin (IV, CGW, AR, BM) `[V]`. Marqués au bord haut de la rangée pour partage et écart (G8) ; se décaler pour prévenir (AR) `[R]`.
- Deuxième Manipulation conceptuelle : un partage simple, un double, deux joueurs sans effet qui prennent α et créent la créature rouge ; premières tours bleues ou violettes, puis quatre tours dont deux vertes ; copies tirées hors des tours (les quatre) `[V]`. Sens de la course : aiguilles d'une montre (CGW, G8, AR), l'inverse (IV) : la fiche dit « tous dans le même sens » et le schéma montre le plus courant. Ne pas s'arrêter dans le coin, où deux lignes se croisent (G8), avancer d'une case (CGW) `[V]` ; IV ne parle pas du coin. La lettre restée seule reprend la même lettre (G8, AR, CGW) ; IV l'envoie au côté sûr `[V]`.
- Oiseau de feu : rouge avec vert, toute sa vie avant, 1 point de vie après, dégâts doublés, perdus si l'on meurt (les quatre) `[V]`. Les boucliers n'y changent rien (AR ; CGW pour les réductions) `[V]`.
- Fin : trois Aion agonia, deux grands coups avec quatre cercles et deux fois quatre lumières (les quatre) ; tanks et soigneurs à gauche (IV, G8) ; grand coup physique (IV, G8) `[V]`. Dernière incantation : 15 à 16 secondes (IV, BM) `[V]` ; limite vers 8 min 28 (IV) `[R]`, omise. Reprise au début de la seconde partie (CGW) `[R]`.

Schémas : les deux parties se jouent dans la même arène (une seule carte dans les données, même centre et même taille dans ffxiv_bossmod), donc sur le même fond. L'aspect du sol dans la seconde partie n'a pas été vérifié en jeu `[?]`. Le schéma de la rangée libre et celui des quatre tours sont des exemples.
