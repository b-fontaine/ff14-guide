# Sources — fiche d'instance : Poids lourds CCA - match 2

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Deuxième des quatre combats du troisième et dernier palier de l'Arcadion, le raid à 8 joueurs de Dawntrail (niveau 100). Un duo, feu et eau, sur un ring carré au bord mortel.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — AAC Heavyweight M2 | https://ffxiv.consolegameswiki.com/wiki/AAC_Heavyweight_M2 (`action=raw`) | 2027-01-01 | combat de 7.4 | Déroulé complet du normal |
| CGW — AAC Heavyweight M2 (Savage) | https://ffxiv.consolegameswiki.com/wiki/AAC_Heavyweight_M2_(Savage) (`action=raw`) | 2027-01-01 | combat de 7.4 ; Écho de 17 %, donc à jour de 7.58 | Chronologie commentée jusqu'au ring coupé ; la fin n'y est pas |
| CGW — Daring Devils, AAC Heavyweight Tier, AAC Heavyweight Tier (Savage) | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | 7.4 à 7.58 | Déblocage, butin |
| Icy Veins — AAC Heavyweight M2 Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-heavyweight-m2-normal-raid-guide | 2027-01-01 | mis à jour le 2025-12-19 (7.4) | Attaques et stratégie du normal |
| Icy Veins — AAC Heavyweight M2 Savage Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-heavyweight-m2-savage-raid-guide | 2027-01-01 | mis à jour le 2026-01-15 (7.4) | Stratégie complète du sadique |
| Gamer Escape — FFXIV Dawntrail Guide: AAC Heavyweight M2 (Michelle Folts) | https://gamerescape.com/2025/12/28/ffxiv-dawntrail-guide-aac-heavyweight-m2/ | 2027-01-01 | 2025-12-28 (7.4) | Déroulé du normal, vécu et filmé par l'autrice |
| Game8 — ヘビー級2層(ノーマル)の攻略 | https://game8.jp/ff14/750312 | 2027-01-01 | mis à jour le 2026-03-12 | Normal, en japonais |
| Game8 — ヘビー級零式2層の攻略 | https://game8.jp/ff14/755672 | 2027-01-01 | mis à jour le 2026-12-11 | Sadique, en japonais |
| BEAR GAME — ヘビー級 ノーマル２層 簡易解説 | https://www.blogbear.xyz/article/post-51624.html | 2027-01-01 | 7.4 | Normal, court ; l'auteur prévient qu'il n'a fait le combat qu'une fois |
| Hardcore Gamer — The Arcadion M10S (Savage) Guide (Adam Beck) | https://hardcoregamer.com/ffxiv-dawntrail-aac-heavyweight-m2-savage-guide/ | 2027-01-01 | 2026-01-14 (7.4) | Sadique |
| ffxiv_bossmod, modules RM10TheXtremes et RM10STheXtremes | https://github.com/awgil/ffxiv_bossmod (dossier `BossMod.Modules/Dawntrail`) | 2027-01-01 | 7.4 et suivants | Code d'un outil tiers, lu seulement pour la taille du ring, les angles et l'ordre des attaques |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/34c67ccecb0/ , `…/dfd2edd76f7/` | 2027-01-01 | 7.58 | Noms des boss en français |
| Lodestone — notes 7.4, 7.41, 7.45, 7.5, 7.51, 7.55, 7.58 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/06944d892fd98cc00b2a28ff77edbafa4f7eef54`, `…/fa89e48b03a6bf6deac50a23fdfc39f7df64fb2a`, `…/2e8a10c44121af50ce86e1b605e10608e15f24d6`, `…/07320affa7e0fcd9685afcbe54fbf55405b6d822`, `…/c46881a31a2c90d0965493c921b434eca09113f8`, `…/99b6bfb8ecac428c7d3bb37dcb84b52f1064320b`, `…/27a249e737d7b041332c7018949035b03d62c081` | 2027-01-01 | 7.4 à 7.58 | Accès, butin, retouches |
| XIVAPI v2, feuilles ContentFinderCondition, ContentFinderConditionTransient, InstanceContent, InstanceContentTextData, TerritoryType, Map, Quest, Action, Omen, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/x6ra/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

## match2-notes

Notes officielles `[O]` :

- 7.4 : ajout du palier, niveau 100, niveau d'objet 745 ou plus, 8 joueurs, 90 minutes. Les coffres donnent des jetons à échanger auprès de Hhihwi, Solution Neuf (X:8.7 Y:13.4).
- 7.4, sadique (ouvert le 2026-01-06) : niveau d'objet 765 ou plus pour ce match ; 90 minutes ; accès par l'outil de raid (*Raid Finder*) seulement ; il faut parler à Gabbro, Solution Neuf (X:22.3 Y:17.1), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet.
- 7.41 : correction d'un défaut de Surfeur enflammé (*Flame Floater*) en sadique : les liens et les états « premier » à « quatrième » restaient sur les joueurs à terre.
- 7.5 : la limite hebdomadaire sur les récompenses du palier normal est supprimée (sauf la récompense de fin du match 4, libérée en 7.58).
- 7.58 : l'Écho du sadique passe à 17 % (PV, dégâts, soins), dès le début du combat. Les données le confirment (InstanceContentBuff 14).

Note officielle 7.56 (lue le 2027-01-01, https://na.finalfantasyxiv.com/lodestone/topics/detail/a8a526ad64db45c8ca8d1c7fdcce8a5eedaa18bc/) : pour le palier sadique des poids lourds, plus de limite hebdomadaire d'entrée ni de butin, coffres toujours complets, accès direct à n'importe quel match, Écho activé `[O]`.

Aucune note lue ne change les mécaniques.

## match2-noms

Missions `[O]` (ContentFinderCondition) : 1070 « Poids lourds CCA - match 2 », niveau 100, IL 745, outil de mission et mission aléatoire des raids normaux ; 1071 « Poids lourds CCA - match 2 (sadique) », niveau 100, IL 765, outil de raid. 8 joueurs, 90 minutes. `ItemLevelSync` à 0 dans les deux : le plafond d'équipement réel n'est pas établi `[?]` (même constat que pour le match 1), la fiche n'en parle pas. Icy Veins écrit IL 770 pour le sadique ; les données et la note 7.4 disent 765 `[O]`.

Adversaires : l'objectif français est « Vaincre les Xtrêmes » (*Defeat the Xtremes*, InstanceContentTextData 44200), le même dans les deux versions ; la fiche officielle du Lodestone nomme Red Hot et Deep Blue, comme les données (BNpcName 14370 et 14369, mêmes noms en français) `[O]`. Ce sont des noms de scène, que le jeu affiche sans les masquer ; la fiche les donne et ne dit rien des personnages. SPOILER : les descriptions officielles des deux missions racontent l'intrigue, elles ne sont pas reprises.

Déblocage du normal :

- « L'écho des fans » (*Feral Fandom*, 70971), Yaana, Solution Neuf : ouvre le palier, après la dernière quête du palier précédent (70830) `[O]`.
- « Bâillon, domination, sans modération » (*The Breathtaker*, 70972) : porte le match 1 (INSTANCEDUNGEON0 = 30154) `[O]`.
- « Ni chaud ni froid » (*Daring Devils*, 70973), niveau 100, Yaana, Locaux de la Société de l'Arcadion, quête précédente 70972 : porte ce match-ci (INSTANCEDUNGEON0 = 30156) `[O]`, confirmé par CGW, Icy Veins et Gamer Escape `[V]`. Il faut donc avoir gagné le match 1 en normal.

Déblocage du sadique : comme pour le match 1, pas de quête propre, donc pas d'entrée au catalogue du site ; parler à Gabbro `[O]` après avoir fini le palier en normal `[V]` (note 7.4, CGW, Icy Veins). SPOILER : la quête finale demandée est « Le serpent séculaire » (*Glory Incarnate*, 70976) `[R]`, que la note officielle masque. CGW : aucun raid sadique d'un palier antérieur n'est exigé `[R]`. Aucune source lue ne dit clairement s'il faut avoir battu le match 1 sadique pour s'inscrire seul à celui-ci `[?]` : omis de la fiche.

Carte `[O]` : x6ra/00, « Ring extrême », SizeFactor 400. Le carré clair va de 45,1 % à 54,9 % de l'image, soit 50 unités de côté. Les deux versions du code de ffxiv_bossmod lues donnent un ring praticable de 40 unités (centre 100, 100) `[R]` ; CGW, Icy Veins et BEAR GAME décrivent un bord mortel `[V]`. Lecture retenue : les 5 unités extérieures du carré clair sont ce bord mortel `[R]`.

Ennemi `[O]` : prison aquatique (*watery grave*, 14373), la bulle du sadique.

Attaques `[O]` (Action ; taille en unités du jeu ; numéros du normal, puis du sadique) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Impact brûlant | Hot Impact | 46464 ; 46518 | cercle, rayon 6 |
| Alley-oop enflammé | Alley-oop Inferno | 46471 ; 46529 | cercle, rayon 5 |
| Riposte enflammée | Cutback Blaze | 46479 ; 46538 | cône (60° ; 330° d'après Game8 et ffxiv_bossmod, 315° d'après Hardcore Gamer) |
| Esprit combatif | Divers' Dare | 46466, 46467 ; 46520, 46521 | tout le ring |
| Vague déchaînée | Sick Swell | 46481 ; 46540 | tout le ring, pousse |
| Ascension déchaînée | Sickest Take-off | 46483 ; 46542 | bande, largeur 15 |
| Barrière hydrique | Deep Varial | 46488 ; 46547 | cône de 120° |
| Impact puissant | Deep Impact | 46465 ; 44486, 46519 | cercle, rayon 6 |
| Spectacle Xtrême | Xtreme Spectacular | 46499, 46500 ; 46553 à 46556 | ligne est-ouest, puis tout le ring |
| Flamme aérienne | Hot Aerial | 46476 ; 47390 à 47393 | cercle, rayon 6 |
| Rotation enflammée / Rotation incandescente (sadique) | Pyrotation | 46473 ; 46531 | cercle, rayon 6 |
| Rotation incandescente chaotique | Freaky Pyrotation | 46487 | cercle, rayon 6 |
| Alley-oop hydrique | Alley-oop Maelstrom | 46495 puis 46496 | cônes de 30°, puis de 15° |
| Double alley-oop | Alley-oop Double-dip | 46557 à 46559 | cônes |
| Alley-oop inversé | Reverse Alley-oop | 46560 à 46562 | cônes |
| Déflagration combinée | Steam Burst | 46507 ; 46587 | cercle, rayon 9 |
| Ondulation enflammée / hydrique | Firesnaking / Watersnaking | 46462, 46463 ; 45953, 45954 | tout le ring |
| Figure démentielle | Insane Air | 47251 à 47254 ; 46566 à 46569 | — |
| Claquement enflammé / hydrique | Blasting Snap / Plunging Snap | 46505, 46506 ; 46577, 46578 | cône |
| Surfeur enflammé | Flame Floater | 46522 à 46527, 46548 | bande, largeur 8 |
| Flot aérien | Deep Aerial | 46564 | tour, rayon 6 |
| Vague Xtrême | Xtreme Wave | 46545, 46546 | bande, largeur 8 |
| Ondulation enflammée / hydrique Xtrême | Xtreme Firesnaking / Xtreme Watersnaking | 46510, 46511 | tout le ring |
| Retrait stratégique | Bailout | 46512, 46513 | cercle, rayon 15 |
| Traversée cataclysmique | Over the Falls | 46588, 46589 | tout le ring |

États `[O]` (Status) : Ondulation enflammée (4974) et Ondulation hydrique (4975), qui désignent la cible de l'un ou de l'autre ; leurs versions Xtrêmes (4827, 4828 : dégâts à la fin de l'effet) ; Geôle aqueuse (*Watery Grave*, 4829 : perte de PV continue, mise à terre à la fin) ; Amour fraternel (*Brotherly Love*, 4972) ; Brûlure (*Burns*).

## match2-normal

CGW = Console Games Wiki, IV = Icy Veins, GE = Gamer Escape, G8 = Game8, BG = BEAR GAME.

- Bord mortel (CGW, IV, BG) `[V]`.
- Red Hot seul d'abord, puis Deep Blue seul, puis les deux (CGW, IV, GE, G8) `[V]`.
- Impact brûlant : cercle partagé par les deux tanks (CGW, IV, GE, BG) `[V]`.
- Alley-oop enflammé : un cercle sur chacun, flaque de feu qui reste (les cinq) ; la poser vers le bord, loin du centre (IV, BG) `[V]`. Le feu donne Brûlure (CGW, IV) `[V]`.
- Riposte enflammée : deux joueurs marqués, cône depuis Red Hot, sol en feu (les cinq) ; à superposer (GE, BG, G8) `[V]`.
- Esprit combatif : dégâts sur tous, et toutes les flaques disparaissent (CGW, IV, GE, BG) `[V]`. L'ordre Alley-oop / Riposte s'inverse la deuxième fois (IV, BG) `[V]`.
- Vague déchaînée puis Ascension déchaînée : la vague part d'un bord et pousse vers l'autre ; Deep Blue, sur la vague, frappe une bande droite devant lui (les cinq) ; au milieu la première fois, puis au milieu ou sur un côté (CGW) ; milieu, est ou ouest (G8) `[V]`. Se tenir du côté de la vague (BG) `[R]`, cohérent avec une poussée qui s'en éloigne. Touché par la bande, on est projeté au bord, presque toujours mortel (G8) `[R]`. Les actions contre la poussée fonctionnent (CGW pour le normal ; IV, G8 pour le sadique) `[V]`.
- Barrière hydrique : flèche au sol, Deep Blue saute vers ce bord et frappe un très grand cône vers l'intérieur ; se mettre contre ce bord, à côté de lui (les cinq) `[V]`. Deux fois de suite (BG, IV) `[V]`.
- Impact puissant : gros coup en cercle sur un tank (CGW, GE, BG) `[V]`.
- Spectacle Xtrême : ligne d'est en ouest, moins forte de loin ; aller tout au nord ou tout au sud (les cinq ; GE précise les points cardinaux) `[V]`. Puis sept coups sur tout le groupe (CGW, GE) `[V]`.
- Les deux boss équilibrent leurs PV (CGW, IV, GE) et on les garde côte à côte pour les frapper ensemble (CGW, G8) ; ils n'en deviennent pas plus forts (CGW) `[V]`.
- Une attaque d'eau qui touche une flaque crée une boule qui explose en cercle plus large (les cinq) `[V]`.
- Flamme aérienne : quatre tours l'une après l'autre, un joueur au moins dans chacune, flaque ensuite (les cinq) ; vers les diagonales (CGW) ; un même joueur peut en prendre plusieurs (GE) `[R]`.
- Ensuite Vague déchaînée et Ascension déchaînée, avec Impact brûlant (IV, GE, G8) ; être poussé hors des flaques (CGW, GE, BG), puis s'écarter des boules (les cinq) `[V]`.
- Rotation enflammée : dégâts partagés sur un joueur, flaque ensuite (CGW, IV, GE, BG, G8) `[V]` ; sur un soigneur d'après IV et BG, un joueur d'après CGW `[?]`. Un seul coup (GE), plusieurs (BG) `[?]`. Où la poser : au centre ou dans un coin (IV), près des traces des tours (BG) ; la fiche retient « sur un côté ».
- Alley-oop hydrique : huit cônes autour de Deep Blue, puis huit plus fins entre les premiers ; passer là où les premiers viennent de frapper ; les flaques explosent (CGW, GE, G8, BG) `[V]`.
- Ondulation enflammée et hydrique : chaque boss relie quatre joueurs (CGW, GE, IV) ; on suit le boss de sa couleur `[V]`. CGW : un tank, un soigneur, deux DPS par couleur `[R]`.
- Figure démentielle : les deux boss sautent vers des coins opposés (CGW) puis vers des planches de surf au sol ; à chaque planche, un cône sur deux joueurs de leur couleur, à pointer vers le bord (IV, GE, G8, BG) ; chacun est visé deux fois (GE) `[V]`.
- Après : Barrière hydrique (GE), puis Riposte enflammée, Alley-oop hydrique, Riposte, Alley-oop enflammé (IV, GE) ; la place manque si les cônes sont dispersés (GE, G8, IV) `[V]`. Conseil d'IV seul, omis de la fiche : tank ou soigneur peut se mettre dans le feu pour laisser la place `[R]`.
- Ensuite les mêmes attaques reviennent jusqu'à la fin (CGW, IV, GE) `[V]`.

## match2-sadique

CGW, IV, G8 comme ci-dessus ; HG = Hardcore Gamer.

- Deux équipes de quatre et huit places fixes autour du boss (IV, G8) `[V]`.
- Impact brûlant : partagé par les deux tanks (les quatre) `[V]`.
- Surfeur enflammé : quatre joueurs numérotés, liés, sur qui Red Hot fonce à tour de rôle en laissant une ligne de feu (les quatre) ; rester loin de l'origine du lien (CGW, IV) `[V]`. Tracé : en L (IV, CGW), en Z inversé (G8), deux variantes (HG) ; toutes gardent le feu dans un coin : la fiche dit « places convenues ».
- Puis un cercle sur chacun (Alley-oop enflammé), à poser près de ce feu ou au bord (IV, HG, G8) `[V]`.
- Riposte enflammée : vise le joueur le plus éloigné (CGW, IV, G8 ; HG dit « un joueur ») ; tout brûle sauf un cône étroit, à l'opposé de ce joueur (IV, CGW, G8) `[V]`. Le groupe se met du côté déjà en feu.
- Rotation incandescente : trois coups à partager, une flaque à chaque coup, en reculant dans le cône sûr (les quatre) `[V]`.
- Ascension déchaînée : huit boules d'eau, s'écarter ; deux, deux groupes de quatre (les quatre) `[V]`. La première, le ring garde deux couloirs sûrs, un par équipe (IV), ou une bande large selon la place de Deep Blue (G8).
- Alley-oop inversé : un cône par joueur, puis entre les premiers : ne pas bouger ; Double alley-oop : deux fois au même endroit : se décaler (les quatre) `[V]`.
- Impact puissant : sur le joueur le plus éloigné, le repousse (les quatre) ; Portée de bras (*Arm's Length*, 7548) empêche la poussée (CGW, IV, G8) `[V]`. IV place le tank à portée de mêlée maximale ; la poussée est de 10 unités (ffxiv_bossmod) `[R]`, soit la moitié de la distance du centre au bord : sans immunité, ne pas aller loin.
- Spectacle Xtrême : comme en normal (IV, HG, G8) `[V]`.
- Figure démentielle : une équipe par boss, quatre planches ; planche vers le haut, gros coup sur un tank ; planche vers le centre ou de côté, cône partagé ; planche vers le bas, un cône par joueur (IV, HG, G8) ; pointer vers l'extérieur (les trois) `[V]`. Cela vise les joueurs les plus proches (IV, G8) `[V]`.
- Ondulations : les quatre plus proches de chaque boss, ou les quatre plus loin : on se groupe par équipe sous « son » boss pour recevoir la même couleur (IV, HG, G8) `[V]`.
- Équipe d'eau : contre un mur, du côté de Deep Blue, pour les premiers cônes, puis au milieu (IV, HG, G8) ; Barrière hydrique, compter les boules sur la vague : quatre, s'écarter ; une, se grouper (les quatre) ; même lecture pour Ascension déchaînée (IV, HG, G8) ; le tank d'eau part loin pour Impact puissant (les quatre) `[V]`. IV écrit une fois « une boule indique de s'écarter » : coquille, contredite par sa propre liste d'attaques.
- Équipe de feu : flaques groupées contre le mur opposé (les quatre), une deuxième série après Barrière hydrique (IV, G8, HG), quatre sauts sur le joueur de feu le plus éloigné (les quatre), puis se grouper du côté du feu pour Riposte enflammée (les quatre) `[V]`. Ordre des sauts : tank, soigneur, corps à corps, distance (IV, CGW) ; tank, soigneur, distance, corps à corps (G8) ; tank d'abord, le reste libre (HG). La fiche dit « tank d'abord, ordre convenu ». Impact brûlant se partage entre les deux tanks, au milieu (CGW, IV, G8) `[V]`.
- Flot aérien : tour à deux joueurs au centre, enfermés dans une bulle, souvent les soigneurs (IV, HG, G8) ; le ring devient rond (CGW, IV) `[V]`.
- Vague Xtrême : deux liens, feu et eau, six fois ; les étirer au maximum, trop près tue (CGW, IV) ; le feu doit toucher la bulle, l'eau non (CGW, IV, G8 ; HG) ; chaque coup de feu lui retire environ 15 %, le groupe fait le reste (IV, G8) ; il blesse aussi tout le groupe (CGW, IV) `[V]`. Points de départ : toujours les diagonales nord (IV), feu à l'est et eau à l'ouest (G8) : non précisé dans la fiche.
- Ring coupé : ligne de feu du nord au sud, une équipe de chaque côté (les quatre pour la coupure ; IV et G8 pour l'orientation et l'équipe 1 à l'ouest) ; flaques au mur, par paires (IV, CGW, HG) ; Deep Blue saute d'un côté et lance un des deux alley-oop ; l'équipe éloignée doit se placer avec précision (les quatre) ; en inversé, tank et corps à corps de l'équipe éloignée se serrent vers le milieu (IV, CGW, G8) `[V]`.
- Rotation incandescente chaotique : quatre joueurs d'un même groupe de rôles marqués, à partager par deux (IV, G8 ; HG) `[V]`. Puis Ascension déchaînée, toujours à quatre par équipe (IV, G8, HG), en annulant la poussée ; les flaques explosent (CGW, IV, G8) `[V]`.
- Ondulations Xtrêmes avec Figure démentielle : commencer du côté de sa couleur, puis passer une fois chez l'autre boss pour être touché par l'élément opposé, ce qui fait exploser la marque (IV, HG, G8) `[V]` ; un seul échange par équipe à chaque planche (IV, G8), sinon les explosions se chevauchent (HG) ; marque gardée, groupe à terre (HG ; un commentaire de la page CGW parle de dégâts sur tout le groupe) `[R]`. Les tanks échangent sur le gros coup (IV, G8) `[V]` ; pour les autres, l'ordre diffère : soigneurs, corps à corps, distance (IV, HG) ; soigneurs sur le cône partagé, corps à corps puis distance sur les cônes séparés (G8).
- Derniers enchaînements : places fixes, cercles de feu avec un alley-oop (double : sens horaire ; inversé : sur place) (IV, G8 ; HG sans le sens) ; puis Rotation incandescente à trois coups, pendant que le tank de Deep Blue s'éloigne pour Impact puissant (IV, HG, G8) `[V]`.
- Fin : Esprit combatif répété, puis Traversée cataclysmique, mortelle (HG, G8), vers 10 minutes (CGW, IV) `[V]`. Écho de 17 % depuis la 7.58 `[O]` (voir match2-notes).
