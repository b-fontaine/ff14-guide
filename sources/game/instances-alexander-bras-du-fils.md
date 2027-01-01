# Sources — fiche d'instance : Alexander - Le Bras du Fils

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Deux missions sur la même carte : la normale (mission 138) et la sadique (mission 149), toutes deux arrivées avec le patch 3.2. À ne pas confondre avec « Le Bras du Père » (*The Arm of the Father*), troisième combat de l'aile précédente.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — base de données, Alexander - Le Bras du Fils | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/b919a88ec20/ | 2026-12-31 | 7.58 | Boss nommé, effectif, niveau d'objet |
| Lodestone FR — base de données, Alexander - Le Bras du Fils (sadique) | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/e003bd330e2/ | 2026-12-31 | 7.58 | Boss nommé, Écho utilisé par défaut |
| Lodestone FR — notes de mise à jour de l'index officiel (136 pages) | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ ; 3.25 : `…/topics/detail/03ec17e0578470bc0a3db632015fb8097471d49a` ; 3.26 : `…/81c5c7d8616bc1659feabb6b8def3d030e6ededd` ; 3.3 : `…/3b69361ee7d71a0e4b4eedc153aee74ac5960ec4` ; 3.4 : `…/90aa009c60a4451b1f0d62b326a3494dfb69f68d` ; 3.41 : `…/7537c94d4586e6c270680f77b94eab68a71394e5` | 2026-12-31 | 2.1 à 7.58 | Recherche de « Bras du Fils », « le Fils », « Midas », « Quickthinx » : voir bras-fils-retouches |
| CGW — Alexander - The Arm of the Son | https://ffxiv.consolegameswiki.com/wiki/Alexander_-_The_Arm_of_the_Son (lu en texte brut, `action=raw`) | 2026-12-31 | non daté | Stratégie complète du normal |
| Gamer Escape — Alexander - The Arm of the Son | https://ffxiv.gamerescape.com/wiki/Alexander_-_The_Arm_of_the_Son (copie de la Wayback Machine, 2023-2024) | 2026-12-31 | 6.x | Normal en trois phases, place des cages |
| Raven's Reminders — Alexander – The Arm of the Son (A7) | https://ravensreminders.com/tldrguide/alexander-the-arm-of-the-son/ | 2026-12-31 | non daté | Aide-mémoire du normal, place des cages |
| Game8 — 律動編3層(ノーマル) | https://game8.jp/ff14/309112 | 2026-12-31 | site suivi (7.5) | Guide japonais du normal |
| kc-blog — 機工城アレキサンダー律動編ノーマル[第３層] | http://kc-blog.com/ff14/2016/05/the-arm-of-the-son/ | 2026-12-31 | 2016-05 (3.2) | Guide japonais du normal, ordre des cages |
| CGW — Alexander - The Arm of the Son (Savage) | https://ffxiv.consolegameswiki.com/wiki/Alexander_-_The_Arm_of_the_Son_(Savage) (`action=raw`) | 2026-12-31 | non daté ; tient compte de la 3.41 (Excitation : 30 secondes) | Déroulé complet du sadique |
| Journal d'un joueur japonais sur le Lodestone — アレキサンダー零式〔律動3層〕 攻略メモ | https://jp.finalfantasyxiv.com/lodestone/character/1528666/blog/2823945/ | 2026-12-31 | époque de la 3.2 (décrit le silence retiré en 3.4) | Notes de stratégie du sadique, indépendantes de CGW |
| Millenium — FF14, Guide A7S | https://www.millenium.org/news/231635.html | 2026-12-31 | 2016-04-27 | Texte court qui présente une vidéo (vidéo non vue) |
| Eorzean Tavern — A7N et A7S Quickthinx Allthoughts | https://eorzeantavern.com/a7n-quickthinx-allthoughts/ , https://eorzeantavern.com/a7s-quickthinx-allthoughts/ | 2026-12-31 | se dit à jour pour 7.58 | Réécrit CGW : ne compte jamais comme recoupement |
| CGW — Alexander: Midas (Savage) ; A Refrain for the Undaunted | https://ffxiv.consolegameswiki.com/wiki/Alexander:_Midas_(Savage) , https://ffxiv.consolegameswiki.com/wiki/A_Refrain_for_the_Undaunted (`action=raw`) | 2026-12-31 | non daté | Déblocage du sadique |
| XIVAPI v2 : ContentFinderCondition, InstanceContent, InstanceContentTextData, Quest, Action, Status, BNpcName, Map, MapMarker, ParamGrow (en, fr, ja) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/d2a7/00` | 2026-12-31 | 7.58 | Noms officiels, missions, quêtes, carte |

Illisibles : Gamer Escape en direct (protégé), wikiwiki.jp (page de protection), dopr.net (pas de réponse), gametrade.jp (accès refusé hors du Japon), MMOGAH (403). La page de Gamer Escape sur le sadique n'a pas de stratégie. Non vues : les vidéos liées par les guides.

## bras-fils-retouches

- Combats non refaits `[O]` : après le patch 3.41, aucune note officielle ne parle du Bras du Fils, hors listes de missions (missions aléatoires, récompenses : 3.5, 4.3, 4.36).
- Sadique, 3.25 : une attaque du gobavant-garde magitek G-III Lamineuse, « Lancer de bombe », ne peut plus être esquivée `[O]`.
- Sadique, 3.26 : corrections sur les poupées sturm et le nombre d'huiles de moteur `[O]`.
- Sadique, 3.4 : l'ordre d'accès des instances de Midas : le Fils (sadique) est aboli, on commence par celle de son choix ; limite hebdomadaire levée ; inscription possible à 8 par l'outil de mission `[O]`. Entrer dans la zone n'inflige plus Silence ; la Vulnérabilité physique diminuée de l'huile de moteur est réduite `[O]`. Le journal japonais, plus ancien, décrit encore le silence de la cage violette : non repris.
- Sadique, 3.41 : l'Écho est actif dès l'entrée ; l'explosion des bombes n'interrompt plus les sorts ; Excitation (*High Wire*), sur le boss, passe de 15 minutes à 30 secondes `[O]`. Ces changements ne concernent pas le normal `[O]`.
- Normal, 3.3 : restrictions de récompenses levées `[O]`.

## bras-fils-noms

Le français du jeu ne nomme pas le boss dans les objectifs : « Franchir le niveau brachial », « Atteindre la mathématopole », « Atteindre le square d'exécution publique » `[O]` (InstanceContentTextData 10300 à 10302). La page officielle des deux missions le nomme, « Quickthinx le Cerveau » `[O]`. La fiche écrit ce nom : il ne dévoile rien, et ni la description de la mission ni les répliques (10303 à 10306) ne sont reprises.

Noms lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Quickthinx Allthoughts | Quickthinx le Cerveau | BNpcName 3376 |
| panzer doll | poupée panzer | BNpcName 3774 |
| sturm doll | poupée sturm | BNpcName 3746 |
| padlock | cadenas | BNpcName 4695 |
| alarum | alarum (3749) ; message d'alerte (4763) | BNpcName 3749, 4763 |
| engine oil | huile de moteur | BNpcName 4693 |
| boomtype magitek gobwalker G-VII | gobblindé magitek G-VII Lamineur | BNpcName 4691 |
| lumbertype magitek vangob G-III | gobavant-garde magitek G-III Lamineuse | BNpcName 4692 |
| true heart | affection féline | BNpcName 4694 |
| Shanoa | Chat-noir | BNpcName 4775 |
| Weight of the World | boulet de canon | BNpcName 4698 |
| Zoomdoom | Gobroquette | Action 5566, 5876 |
| Undying Affection | Affection éternelle | Action 5612 |
| Corporal Punishment | Punition corporelle | Action 5613, 5878 |
| Sizzlebeam | Gobrayon | Action 5614, 5879 |
| Sizzlespark | Gobétincelle | Action 5615, 5880, 5931 |
| Uplander Doom | Fusillade | Action 5616, 5881, 5930 |
| Kugelblitz | Kugelblitz | Action 5815, 5886 |
| Thrown Flames | Napalm | Action 5873 |
| Throttle | Suffocation | Status 700, 938 (« Rend inconscient lorsque la durée de l'effet s'est écoulée. ») |
| Pyretic | Pyromanie (639, 1133) ; Chaleur (960) | Status |
| High Wire | Excitation | Status 1012 |
| Suppuration | Morsure du feu | Status 375 |
| Prey | Marquage | Status 958 |
| Searing Wind | Fournaise | Status 376 |
| Lightning Resistance Down | Résistance à la foudre réduite | Status 898 |
| Magic Vulnerability Up | Vulnérabilité magique augmentée | Status 658 |
| Vulnerability Up | Vulnérabilité augmentée | Status 202 |
| Bleeding | Saignement | Status 273 |
| Electrocution | Électrocution | Status 288 |
| Deep Freeze | Congélation | Status 487 |
| Paralysis | Paralysie | Status 17 |

- Les actions du normal se suivent de 5566 à 5568 et de 5612 à 5616, celles du sadique de 5873 à 5881, puis 5930 et 5931. Le nom japonais de chaque action permet de relier les guides japonais aux noms français `[O]`.
- *Pyretic* a deux noms français selon la ligne ; rien ne dit laquelle sert ici `[?]` : la fiche garde l'anglais seul. Même chose pour l'alarum `[?]` : la fiche écrit « alarum », le nom que donne la ligne la plus courante.
- L'ennemi de la cage blanche : *Gobwalker* pour CGW, *Lumbertype Magitek Vangob G-III* pour Gamer Escape et pour le journal japonais (dont le nom correspond à la ligne 4692) `[?]` : la fiche dit « un ennemi ».
- Tailles lues `[O]` : Gobroquette, rayon 6 ; Punition corporelle, rayon 8 ; Gobrayon, ligne de largeur 6 et de longueur 60 ; Gobétincelle, toute la salle.

Quêtes `[O]` (cache du jeu et feuille Quest) :

- 67787 « Intervention cérébrale » (*Toppling the Tyrant*), niveau 60, Arrière-pays dravanien, prérequis 67786. Ses paramètres citent l'instance 30032 (la mission 138) avec l'ajout d'un contenu à l'outil de mission : c'est elle qui ouvre le normal. CGW le confirme `[V]`.
- 67786 « Doutes et regrets » (*The Folly of Youth*) cite l'instance 30031, « Alexander - Le Poignet du Fils » : la finir demande donc le combat précédent. Avant elle, 67785 « Le petit monde de Roundrox » (*Rearmed*), dont le prérequis est 67630 « Le trésor de Roundrox » (*Enigma*), fin de la suite du Père.
- 67790 « Un chant mythologico-mécanique » (*A Refrain for the Undaunted*), niveau 60, Mor Dhona, prérequis 67789 « Une question de temps » (*A Gob in the Machine*), qui suit 67788, celle du quatrième combat. Les données la donnent comme ouvrant « Alexander - Le Poing du Fils (sadique) » ; CGW dit qu'elle ouvre toute l'aile en sadique `[R]`, et la note 3.4 que l'ordre d'accès est aboli `[O]`.

Missions `[O]` : 138, niveau 60, IL 200, 8 joueurs ; 149, niveau 60, IL 225, 8 joueurs. Pas de plafond propre (`ItemLevelSync` 0) : l'équipement reste plafonné par la synchronisation au niveau 60 (ParamGrow 60 : 270). Limite de 90 minutes `[O]`.

Carte `[O]` (XIVAPI Map, ligne 289) : `d2a7/00`, « Le Bras du Fils », SizeFactor 200, la même pour les deux missions. Le repère « Square d'exécution publique » (MapMarker 218:4) est au pixel 801, 683, soit 39,1 %, 33,3 % de l'image : il tombe dans la salle carrée du haut de la carte (x 36,4 à 42,2 %, y 30,5 à 36,3 %, mesuré sur l'image), l'arène du boss d'après l'objectif du jeu. CGW nomme la même salle (*Electrocution Gallery*). Le recadrage de la fiche est centré sur ce carré (x 39,3, y 33,4, côté 8).

## bras-fils-normal

Avant le boss, il faut traverser le niveau brachial puis la mathématopole `[O]` (objectifs). kc-blog seul en dit un mot : le groupe se sépare en deux pour détruire deux dispositifs, α et β, sans difficulté `[R]` (2016). La fiche n'en parle pas, faute de seconde source et de détail.

La salle : un grand cercle au centre et quatre carrés aux coins, sûrs ; entre eux, le sol est hérissé de piques `[V]` (CGW sadique, Game8, kc-blog).

- Piques : tant qu'on est dessus, Saignement et Vulnérabilité augmentée ; les deux disparaissent dès qu'on en sort `[V]` (CGW ; Gamer Escape : effets temporaires). Ne pas s'y trouver quand la Gobroquette ou une bombe explose : avec la vulnérabilité, l'explosion tue `[R]` (Gamer Escape).
- Gobrayon : un joueur au hasard porte une marque violette ; le boss se tourne vers lui et tire une longue ligne qui touche tout le monde sur son passage et pose des dégâts dans la durée (Électrocution) `[V]` (CGW, Gamer Escape, Game8, kc-blog). Le joueur marqué ne peut pas l'éviter : il s'écarte pour être seul dans la ligne `[V]` (kc-blog, CGW). L'effet ne s'enlève pas avec Guérison (*Esuna*) `[R]` (CGW).
- Punition corporelle : des cercles au sol, l'un après l'autre, sous des joueurs au hasard ; en sortir `[V]` (Game8 ; CGW, qui décrit l'attaque sans la nommer). Touché, on perd 1 500 PM et on prend un Saignement cumulable d'une minute `[R]` (CGW).
- Fusillade : plusieurs coups à la suite sur le tank, de plus en plus nombreux au fil du combat ; chaque coup augmente les dégâts physiques qu'il subit `[V]` (CGW, Gamer Escape, Game8, kc-blog). Échange de tank vers 4 cumuls (Gamer Escape), 4 ou 5 (kc-blog) `[V]` ; CGW : on peut aussi se contenter de soigner.
- Gobétincelle : dégâts sur tout le groupe `[V]` (Gamer Escape, Raven's Reminders, Game8, kc-blog).
- Moment : kc-blog situe la Punition corporelle et la Gobétincelle en fin de combat ; Gamer Escape donne la Gobétincelle dès la première phase `[?]`. La fiche les annonce pour tout le combat.

Cages :

- Gobroquette : le boss marque un joueur (cercle orange), s'envole, l'étourdit et l'emporte dans une cage, à un coin de la salle. Les joueurs trop près partent avec lui, et la cage devient plus dure `[V]` (CGW, Gamer Escape, Game8). Un prisonnier ne peut pas être ciblé de l'extérieur : aucun soin ne l'atteint `[R]` (CGW). Une fois l'épreuve finie, les murs disparaissent `[R]` (CGW).
- Qui part où : rouge et violette, un DPS ; blanche, le tank secondaire ; verte, un soigneur `[V]` (CGW, Gamer Escape, kc-blog). Ordre : rouge, violette, blanche, verte `[R]` (kc-blog). La violette est souvent sautée quand le groupe frappe fort `[R]` (CGW).
- Place : rouge au nord-ouest, violette au nord-est, blanche au sud-ouest, verte au sud-est `[V]` (Raven's Reminders, Gamer Escape).
- Rouge : le prisonnier porte *Pyretic* et prend des dégâts à chaque mouvement ou action ; il ne fait rien. Les autres détruisent le cadenas, à l'extérieur de la cage, pour le libérer `[V]` (CGW, Gamer Escape, Raven's Reminders, kc-blog).
- Violette : le prisonnier porte Suffocation et doit tuer l'alarum avant la fin de l'effet, sinon il meurt `[V]` (CGW, Raven's Reminders, kc-blog ; Gamer Escape : tuer l'alarum avant qu'il se déclenche).
- Blanche : un ennemi à tuer, qui repousse ; toucher les murs gèle (Congélation), on ne peut plus agir `[V]` (CGW, Gamer Escape, Raven's Reminders, kc-blog). CGW conseille de garder l'ennemi entre soi et un mur `[R]`. kc-blog est seul à dire qu'on meurt si l'ennemi n'est pas tué à temps `[R]` : la fiche dit seulement de le tuer vite. Dégâts de glace continus, impossibles à enlever `[R]` (CGW).
- Verte : une bouche crache un gaz ; le soigneur se tient dessus et prend seul le poison ; sinon tout le groupe est empoisonné. On attend la fin `[V]` (CGW, Gamer Escape, Raven's Reminders, kc-blog).
- Poupées : pendant les cages, une poupée panzer ou une poupée sturm apparaît au centre ; les tuer vite `[V]` (CGW, Gamer Escape). Laissées en vie, elles explosent sur tout le groupe `[R]` (CGW pour les deux ; Gamer Escape seulement pour la panzer). Kugelblitz, de la poupée sturm, frappe tout le groupe : un étourdissement l'interrompt `[V]` (CGW, Gamer Escape, kc-blog).

Le chat et les bombes :

- Vers 75 % puis vers 25 % de la vie du boss (Gamer Escape `[R]` ; kc-blog : au milieu pour le chat, au milieu et à la fin pour les boulets), les piques se rétractent et Chat-noir (*Shanoa*) se promène dans la salle `[V]` (CGW, Gamer Escape, kc-blog). On ne peut ni la cibler ni la frapper `[R]` (CGW).
- Affection féline (*True Heart*) : un cœur en part et avance vers le boss. S'il l'atteint, le boss inflige plus de dégâts `[V]` (CGW, Gamer Escape, Game8) et récupère beaucoup de vie `[R]` (CGW). Tous frappent le cœur, le tank principal éloigne le boss `[V]` (CGW, Gamer Escape, kc-blog). Le cœur accélère après une dizaine de secondes `[R]` (Gamer Escape). L'étourdissement marche sur lui `[V]` (Gamer Escape, kc-blog), le ralentissement aussi `[R]` (Gamer Escape). Une Fusillade arrive pendant ou après le premier cœur `[R]` (Gamer Escape).
- Boulet de canon (*Weight of the World*) : une ou deux grosses boules de métal roulent en ligne droite et rebondissent sur les murs ; elles blessent et repoussent `[V]` (CGW, Gamer Escape, Game8, kc-blog). CGW annonce 9 999 dégâts `[R]`.
- Bombes : cinq joueurs sont enchaînés chacun à une bombe ; quatre l'emmènent dans les quatre carrés des coins, un par carré, le cinquième reste au centre `[V]` (Gamer Escape, Game8). Ne pas être sur les piques à l'explosion `[R]` (Gamer Escape). CGW ne décrit qu'une bombe, à emmener dans un coin, vue seulement quand le groupe frappe peu : divergence, la fiche suit les deux autres.
- Après le retour des piques, toutes les attaques du début reviennent `[R]` (Gamer Escape).

## bras-fils-sadique

Combat décrit par CGW et par le journal japonais, indépendants. Il reprend le normal, avec plus de contraintes `[R]` (CGW). Il dure un peu plus de dix minutes et sa difficulté était jugée modérée en 2016 `[R]` (Millenium).

- Chaque joueur mis K.-O. donne Excitation au boss, qui frappe plus fort `[V]` (CGW, environ 12,5 % par cumul pendant 30 secondes ; Millenium : un mort, un cumul).
- Punition corporelle : deux cercles à la fois, plusieurs fois de suite, sous des joueurs `[V]` (CGW, journal). Touché : 5 000 PM perdus et un Saignement de 80 secondes `[R]` (CGW).
- Gobrayon : comme au normal, à prendre seul, à l'écart `[V]` (CGW, journal).
- Gobétincelle : dégâts sur tous, et Résistance à la foudre réduite `[V]` (CGW, journal), deux cumuls au plus, 15 secondes `[R]` (CGW). Un Gobrayon reçu avec cet effet fait très mal `[V]` (CGW, journal).
- Fusillade : 4 coups, puis 5, puis 6 ; chaque coup ajoute une vulnérabilité physique, sauf si un bouclier absorbe tout `[V]` (CGW, journal). Échange de tank à 3 cumuls (CGW) ou selon la série (journal) ; invulnérabilité conseillée sur les séries de 6 `[R]` (CGW).
- Bombes sur tous : chacun a la sienne ; quatre joueurs au bord du cercle central (nord, est, sud, ouest), quatre dans les carrés des coins `[V]` (CGW, journal). Chaque explosion augmente les dégâts magiques subis ; en prendre deux tue souvent `[R]` (CGW). Le journal place tanks et soigneurs aux points cardinaux, DPS aux coins `[R]`.

Cages (deux à la fois) :

- Gobroquette : un joueur est relié à une cage par un lien, un autre porte Marquage (*Prey*). Le lien l'attire dans sa cage ; le boss emporte le marqué dans l'autre, avec tous ceux qui sont près de lui `[V]` (CGW, journal). Le lien se prend en se plaçant sur son passage, Marquage en touchant le marqué ; on ne peut pas être marqué deux fois `[V]` pour les deux façons de prendre (CGW, journal), `[R]` pour la dernière (CGW). Le premier choix du jeu n'est jamais le bon, il faut toujours échanger `[R]` (CGW). Marquage se donne au centre, les autres vont au bord `[V]` (CGW, journal).
- Un seul joueur par cage : un ennemi de plus apparaît par joueur en trop `[R]` (CGW).
- Le joueur qui vient de prendre une bombe ne doit pas entrer en cage : l'explosion de l'arrivée le tuerait ; il reste aussi loin de la cage du lien `[V]` (CGW, journal).
- Rester près du boss quand il s'envole pose Morsure du feu : moins de vie maximale, plus de dégâts subis `[R]` (CGW).
- Quelle cage pour qui : blanche, tank ; verte, soigneur ; rouge, DPS magique ; violette, DPS de mêlée `[V]` (CGW, journal).
- Quelles cages arrivent : l'attaque juste avant l'annonce. Première série : bombe sur un DPS, rouge et violette ; sur un soigneur, blanche et verte. Deuxième série : bombe sur un soigneur, rouge et verte ; sur un DPS, blanche et violette. Dernière série : Gobrayon sur le tank secondaire, rouge et blanche ; deux bombes, violette et verte `[V]` (CGW, journal).
- Qui prend le lien, qui prend Marquage `[R]` (journal seul) : première série, violette et verte par le lien, rouge et blanche par Marquage ; deuxième série, blanche et rouge par le lien, violette et verte par Marquage ; dernière série, rouge et verte par le lien, blanche et violette par Marquage.
- Rouge : *Pyretic* jusqu'à ce que les autres cassent le cadenas, à l'extérieur, côté centre ; ensuite tuer l'huile de moteur, très résistante aux coups physiques `[V]` (CGW, journal). La 3.4 a réduit cette résistance `[O]`. Casser le cadenas passe avant tout `[R]` (CGW).
- Violette : Suffocation, 20 secondes pour tuer l'alarum `[V]` (CGW, journal). L'alarum résiste aux coups magiques `[R]` (CGW).
- Blanche : un ennemi à tuer, avec une grosse attaque puis une poussée vers les murs, qui gèlent 10 secondes `[R]` pour le détail (CGW) ; murs qui gèlent `[V]` (CGW, journal).
- Verte : gaz pendant 20 secondes ; se tenir sur la bouche qui crache, une seule sur les quatre d'après le journal `[R]` ; y rester `[V]` pour la bouche (CGW, journal). Sinon tout le groupe est empoisonné et reçoit moins de soins `[R]` (CGW).
- Place des cages en sadique : aucune source ne la donne. La fiche ne la donne pas.
- Poupées panzer (gros dégâts magiques, à prendre par un tank) et sturm (Kugelblitz : Paralysie pour tous d'après CGW, dégâts et Paralysie d'après le journal ; à étourdir) ; elles explosent au bout de 30 secondes `[R]` (CGW) ; Kugelblitz à étourdir `[V]` (CGW, journal).

Le chat, le napalm, la fin :

- Les piques se rétractent, deux boulets de canon roulent et rebondissent `[V]` (CGW, journal) ; trois la seconde fois (journal), deux (CGW) `[?]`. Collé dans un coin de la salle, on ne se fait pas toucher `[R]` (journal).
- Affection éternelle (*Undying Affection*) : Chat-noir envoie une affection féline vers le boss. À détruire avant ; le tank secondaire l'étourdit, le tank principal éloigne le boss `[V]` (CGW, journal). Si elle arrive : 1,5 % de vie et quatre cumuls d'Excitation `[R]` (CGW). Deux fois par passage `[V]`. Après la seconde, ramener le boss au centre avant le retour des piques `[V]` (CGW, journal).
- Napalm : une ligne de feu sur un soigneur marqué ; lui et ceux qui sont dans la ligne prennent Fournaise `[V]` (CGW, journal) : pendant 20 secondes, des explosions autour du porteur blessent et repoussent `[R]` (CGW). Le soigneur reste loin de tous. Avant le tir, le journal fait fuir le marqué vers le centre, CGW dit de s'éloigner du groupe `[?]` : la fiche suit CGW.
- Sol électrifié : le cercle central devient mortel, tout le groupe va dans un carré de coin choisi d'avance, le soigneur sous Fournaise dans un autre `[V]` (CGW, journal). Puis deux salves de quatre Punitions corporelles : le groupe, serré, tourne le long des bords du carré, toujours dans le même sens `[V]` (CGW, journal). Le soigneur peut revenir entre les deux `[V]` (CGW, journal). Suivent plusieurs Gobétincelles et un Gobrayon : gros soins, réductions de dégâts `[R]` (CGW).
- Limite de temps : après la dernière série de cages, une Gobétincelle préparée pendant 10 secondes met fin au combat `[V]` pour la limite (CGW, journal), `[O]` pour les 10 secondes (Action 5931).
- Frapper fort saute des passages : première série de cages sous 74 %, premier passage du chat sous 64 % `[R]` (CGW).
