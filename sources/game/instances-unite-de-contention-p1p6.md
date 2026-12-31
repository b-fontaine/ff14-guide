# Sources — fiche d'instance : Unité de contention P1P6 (Sophia)

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

L'Unité de contention P1P6 est le défi contre Sophia, dans Heavensward. Deux versions se jouent encore, normale et extrême, toutes deux sorties au patch 3.4 (2016). Aucune n'a été refaite. Une version irréelle a existé du patch 6.3 au patch 6.4 ; elle n'est plus jouable et la fiche n'en parle pas.

Le nom du boss n'est pas masqué par le jeu : la description officielle des deux missions nomme Sophia. La fiche le nomme donc, sans rien dire de l'histoire.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes des mises à jour 2.1 à 7.58 (les 136 pages liées par le journal) | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ ; la 3.4 : `…/topics/detail/90aa009c60a4451b1f0d62b326a3494dfb69f68d` ; la 3.5 : `…/90b258adbe7c1ef535530f57905a50ded89b58e5` ; la 6.1 : `…/eb8d77e9276687d34630094f0449af5d93b50015` | 2026-12-31 | 2.1 à 7.58 | Recherche automatique de « P1P6 » et « Sophia » dans chaque page, puis lecture des passages trouvés |
| Lodestone FR — Base de données d'Éorzéa, le défi normal | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/83e0064270d/ | 2026-12-31 | 7.58 | Nom français, description, effectif |
| XIVAPI v2 (Action, Status, BNpcName, Quest, InstanceContentTextData, ContentFinderCondition, ContentFinderConditionTransient, DawnContent, ParamGrow, Map ; en, fr, ja) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/a2fe/00` | 2026-12-31 | 7.58 | Noms officiels, forme des attaques, répliques, carte |
| CGW — Containment Bay P1T6, et (Extreme) | https://ffxiv.consolegameswiki.com/wiki/Containment_Bay_P1T6 , `…/Containment_Bay_P1T6_(Extreme)` (`action=raw`) | 2026-12-31 | non daté | Déroulé des deux versions |
| CGW — Balance unto All ; A Deific Simulacrum | https://ffxiv.consolegameswiki.com/wiki/Balance_unto_All , `…/A_Deific_Simulacrum` (`action=raw`) | 2026-12-31 | 3.4 (infobox) | Quêtes de déblocage |
| Guide Strats — Containment Bay P1T6 (Normal), et Sophia EX | https://guidestrats.com/ffxiv-containment-bay-p1t6/ , https://guidestrats.com/ffxiv-containment-bay-p1t6-extreme/ ; pages disparues, lues dans la Wayback Machine (`https://web.archive.org/web/2023id_/<url>`) | 2026-12-31 | 2023 (pied de page) | Les deux versions, rotations, déblocage |
| Game Ranbu (japonais) — 女神ソフィア討滅戦 (normal) et 極女神ソフィア討滅戦 (extrême) | https://gameranbu.jp/ff14/e0cfb9fa73ca0c785966 , https://gameranbu.jp/ff14/5bd0c92a73f70bfdd692 | 2026-12-31 | normal : 2020-09-16 ; extrême : 2020-09 | Les deux versions |
| Game8 (japonais) — 幻ソフィア（極ソフィア）討滅戦 | https://game8.jp/ff14/506738 | 2026-12-31 | mis à jour le 2026-05-25 | Décrit l'irréel, présenté comme le même combat que l'extrême ; sert d'appui pour l'extrême seulement |
| Tuufless — Sophia EX (macros du centre de données Elemental) | https://ffxiv.tuufless.com/3.0_heavensward/extreme_trials/sophia ; page disparue, lue dans la Wayback Machine (2023id_) | 2026-12-31 | menu à jour de la 7.0 | Extrême : places, coordonnées des repères, règle de la balance. Renvoie au même guide vidéo (Nukemaru) que Game8 : pas tout à fait indépendants |
| gamesnet — Containment Bay P1T6 Trial Guide | https://gamesnet.pages.dev/posts/final-fantasy-14-containment-bay-p1t6-trial-guide | 2026-12-31 | 2025-01-16 | Normal ; texte abîmé, sans doute la reprise d'un autre site : simple complément |
| Siliconera — déblocage du normal et de l'extrême | https://www.siliconera.com/how-to-unlock-containment-bay-p1t6-in-ffxiv/ , https://www.siliconera.com/how-to-unlock-containment-bay-p1t6-extreme-in-ffxiv/ | 2026-12-31 | 2023-09-05 et 2023-09-06 | Déblocage ; extrême possible sans synchronisation |

Sans apport : Millenium, « Guide Sophia Extrême » (https://www.millenium.org/news/247587.html, 2016-10-09), dont tout le contenu est une vidéo non regardée. Illisibles : Gamer Escape (403), Thonky (pas de page), VHPG (404). Non regardées : les vidéos liées par les guides.

## sophia-noms

Noms officiels lus dans XIVAPI v2 `[O]`.

Missions `[O]` (ContentFinderCondition) :

- 183 « Unité de contention P1P6 » (*Containment Bay P1T6*) : niveau 60, niveau d'objet moyen 220, 8 joueurs ; territoire 576, `a2fe` ; dans la mission aléatoire des défis.
- 184 « Unité de contention P1P6 (extrême) » (*Containment Bay P1T6 (Extreme)*) : niveau 60, niveau d'objet moyen 235, 8 joueurs ; territoire 577, `a2fe_2`.
- Pas de plafond propre à la mission (`ItemLevelSync` à 0), mais la synchronisation au niveau 60 plafonne l'équipement à 270 (`ParamGrow` 60).
- Renforts : aucune des 77 lignes de `DawnContent` ne porte sur une unité de contention. Pas de Renforts.
- Queue de phénix interdite dans les deux versions.
- Carte : `a2fe/00` pour les deux missions, SizeFactor 400. La plate-forme y est un rectangle clair centré sur l'image, d'environ 7,75 % de large et 5,8 % de haut (mesuré sur l'image), soit environ 40 unités d'est en ouest et 30 du nord au sud. Les repères publiés par Tuufless (coordonnées de jeu) tombent bien dedans.

Quêtes `[O]` (Quest), toutes au niveau 60 et du genre « Primordiaux (Heavensward) », sauf la première :

- 67205 « Les yeux rivés au ciel » (*Heavensward*), dernière quête de l'épopée de Heavensward 3.0.
- 67650 « Les Dieux d'autrefois » (*Gods of Eld*), prérequis 67205.
- 67766 « Pour qui sonne le glas » (*When the Bough Wakes*), prérequis 67650 et 67699 « Entre Lumière et Ténèbres » (*As Goes Light, So Goes Darkness*, épopée, « Guerre du chant des dragons - Épilogue »). C'est la quête de l'Unité de contention S1P7 `[V]` (Guide Strats, Siliconera).
- 67824 « Un coup de poker dangereux » (*The Fate of Stars*), prérequis 67766.
- 67868 « L'équilibre de la terreur » (*Balance unto All*), Unukalhai, Refuge des roches, prérequis 67824 ; les notes 3.4 disent la même chose.
- 67869 « Épreuve de l'extrême » (*A Deific Simulacrum*), Unukalhai, Refuge des roches, prérequis 67868.

Ennemis et objets `[O]` (BNpcName) : Sophia (5199), Aion teleos (5200), Barbelo (5201), second démiurge (5202), troisième démiurge (5203), premier démiurge (5204).

Actions `[O]`. Rayons en unités du jeu ; la forme se déduit de `CastType`, dont le sens n'est documenté par aucune source lue `[?]`. Les lignes 6510-6536 et 6880 vont avec le normal, 6567-6597 avec l'extrême : déduit du fait que les actions propres à l'extrême (Gnose, Exécution, Bras de la sagesse, Diatribe gnostique) sont toutes dans le second groupe `[?]`. Exception : Infusion n'existe qu'en 6536, dans le premier groupe, alors que les guides ne la décrivent qu'en extrême.

| Anglais | Français | Ligne | Lu dans les données |
|---|---|---|---|
| Aero III | Méga Vent | 6515, 6574 | 3 s, autour du lanceur, 5 |
| Thunder III | Méga Foudre | 6514, 6572 | 3 s, 15 ; marque au sol en normal, aucune en extrême |
| Thunder II | Extra Foudre | 6516, 6576 | 3 s, cône de portée 15 ; marque au sol de 90° en normal, aucune en extrême |
| Light Dew | Rosée de lumière | 6530, 6591, 6592 | ligne de 50 sur 18 |
| Onrush | Charge | 6533, 6593 | ligne de 50 sur 16 |
| Quasar | Quasar | 6510, 6511, 6567-6569, 6790-6792 | un seul effet de météore en normal, deux en extrême |
| Cintamani | Chintamani | 6535, 6597, 6880 | sans incantation, tout le terrain |
| Cloudy Heavens | Ciel nébuleux | 6528, 6590 | 3 s, tout le terrain |
| the Scales of Wisdom | Balance de la sagesse | 6529 | tout le terrain |
| Dischordant Cleansing | Purification discordante | 6518, 6520, 6579, 6581 | — |
| Vertical Kenoma / Horizontal Kenoma | Kenoma vertical / Kenoma horizontal | 6525, 6526, 6587, 6588 | 2 s |
| Infusion | Infusion | 6536 | 6 s, ligne de 10 de large |
| Divine Spark | Étincelle divine | 6521, 6582 | 4 s |
| Cure II | Extra Soin | 6522, 6583 | 2 s |
| Gnostic Spear | Épieu gnostique | 6523, 6585 | 3 s, ligne de 20 sur 4, marquée |
| Ring of Pain | Anneau de douleur | 6524, 6586 | 3 s, rayon 5, marqué |
| Gnostic Rant | Diatribe gnostique | 6584 | 4 s, cône de portée 40, extrême seulement |
| Gnosis | Gnose | 6594 | 3 s, extrême seulement |
| Arms of Wisdom | Bras de la sagesse | 6596 | 4 s, extrême seulement |
| Execute | Exécution | 6570, 6573, 6575, 6577 | 5 s, extrême seulement |
| Duplicate | Duplication | 6571 | extrême seulement |

CGW et Guide Strats nomment « Aero II » le Méga Vent du normal ; les données, Game Ranbu et gamesnet disent *Aero III*. *Sin and Punishment* (« 罪と罰 ») est le nom donné par les joueurs à la Purification discordante.

Effets `[O]` (Status) : Peine de mort-vivant (*Eternal Doom*, 1115 : zombi à la fin de l'effet ou en cas de K.O.) ; Zombification ; Parade directionnelle (*Directional Parry*, 680) ; Confusion (*Confused*) ; Saignement (*Bleeding*) ; Infirmité (*Infirmity*, soins reçus réduits) ; Résistance à la foudre réduite+ (*Lightning Resistance Down II*).

Répliques `[O]` (InstanceContentTextData 13100-13113) : « Ô ma fille, que ma lumière t'anime ! » (*Daughter, be the bearer of my wisdom.*), 13101 ; « Voilà qui va faire pencher la balance ! » (*I shall tip back the balance...*), 13108. Game Ranbu relie la première à la Rosée de lumière `[R]`. Aucune source ne relie la seconde à une attaque précise.

Notes officielles `[O]` :

- 3.4 : ajout des deux versions, conditions, niveaux d'objet 220 et 235.
- 3.41 : voix classées dans les effets sonores (corrigé).
- 3.5 : l'Écho s'ajoute après chaque défaite survenue plus de trois minutes après le début (10 % par défaite, 50 % au plus en normal ; 5 % par défaite en extrême). Correction d'affichage quand un personnage tombe de la plate-forme.
- 3.57 : l'extrême passe de l'outil de raid à l'outil de mission.
- 4.36, 5.55, 6.0, 6.2 : simulation d'entraînement, butin, listes, coffre d'arme. 6.3 et 6.4 : arrivée puis retrait de l'irréel.
- 6.1 : la liste des combats où l'on peut désormais être ranimé après une chute cite l'Unité de contention S1P7, pas la P1P6. Aucune note lue ne dit donc officiellement qu'on peut être ranimé ici ; CGW le dit pour les deux versions `[R]`.
- Aucune note n'annonce de refonte.

## sophia-normal

Mission 183, niveau 60, niveau d'objet 220, 8 joueurs `[O]`.

- Déblocage : il faut avoir fait le défi précédent de la série, l'Unité de contention S1P7, puis « Un coup de poker dangereux » `[V]` (chaîne des quêtes dans XIVAPI, Guide Strats, Siliconera). Cette dernière contient un combat en solo `[R]` (Guide Strats).
- La plate-forme : barrières au début, puis elles disparaissent et une chute tue `[V]` (CGW ; Game Ranbu : au moment de la Balance de la sagesse ; Guide Strats : troisième partie). Un joueur tombé peut être ranimé après un court délai `[R]` (CGW).
- Méga Vent, puis Méga Foudre aussitôt `[V]` (Game Ranbu : vers 10 s ; Guide Strats). CGW met Extra Foudre et Méga Foudre en ouverture `[?]`. Méga Vent : cercle autour de Sophia, qui repousse `[V]` (CGW, Guide Strats, Game Ranbu pour le cercle). Méga Foudre : anneau, à l'abri au pied de Sophia ou très loin `[V]` (CGW, Guide Strats, Game Ranbu).
- Extra Foudre : cône devant elle `[V]` (CGW, Game Ranbu : vers le premier en inimitié).
- Tenir Sophia vers le bord sud réduit la zone couverte par Méga Foudre `[R]` (Guide Strats).
- Rosée de lumière : la tête du bas, Barbelo, disparaît et reparaît au bord, puis tire une large ligne sans marque `[V]` (CGW, Guide Strats, Game Ranbu, qui la place au nord ou au sud, tir dans la longueur nord-sud). Game Ranbu la dit difficile à éviter et conseille de tourner la caméra `[R]`.
- Charge : Sophia disparaît, reparaît à l'est ou à l'ouest et traverse une moitié de la plate-forme `[V]` (CGW, Game Ranbu, gamesnet ; Guide Strats : d'un côté au hasard).
- Quasar, forme à cercles : des cercles sous des joueurs, dégâts d'autant plus faibles qu'on est loin `[V]` (CGW, Guide Strats, Game Ranbu : deux joueurs).
- Chintamani : dégâts à tout le groupe `[V]` (Guide Strats, gamesnet).
- Ciel nébuleux puis les démiurges : Peine de mort-vivant sur tous ; battre les trois l'enlève `[V]` (CGW, Guide Strats). Ordre : second, troisième, premier `[V]` (CGW, Guide Strats ; gamesnet pour le second d'abord). Le second soigne et a une attaque du regard qui rend confus ; le troisième laisse une flaque de glace, à garder au bord d'après CGW seul (Guide Strats : au sud de Sophia) ; le premier pare devant et derrière, ou sur les côtés, et repousse qui le frappe là `[V]` (CGW, Guide Strats). Épieu gnostique : ligne vers un joueur au hasard `[R]` (Guide Strats).
- Balance de la sagesse : la plate-forme penche deux fois, à gauche puis à droite, avant un coup sur tout le groupe, plus fort s'il reste des démiurges `[R]` (Guide Strats). Le sens est le même que dans l'extrême, où trois autres sources le confirment.
- Quasar, forme à liens : des liens vont vers les plateaux de la balance, à l'est et à l'ouest ; un météore tombe par lien ; la plate-forme penche du côté le plus lourd et on glisse vers lui `[V]` (CGW, Guide Strats, Game Ranbu, gamesnet). Aller du côté qui a le moins de liens `[V]` (Guide Strats, Game Ranbu, gamesnet), au bord même `[R]` (CGW). Plus l'écart est grand, plus on glisse loin `[R]` (CGW).
- Météores bleus en normal : CGW dit qu'un bleu vaut trois orange dès le normal et qu'il faut le fuir `[?]`. Les trois autres guides n'en parlent pas pour le normal et donnent la règle des liens, et les données n'ont qu'un effet de météore en normal contre deux en extrême. La fiche donne la règle des liens et cite l'avis de CGW comme tel.
- Les deux formes de Quasar se suivent souvent `[V]` (Guide Strats, Game Ranbu, gamesnet) : cercles posés près du centre, puis fuite du bon côté `[R]` (Game Ranbu).
- Portée de bras (*Arm's Length*) et Stoïcisme (*Surecast*) contre la glissade : oui pour Guide Strats, non pour CGW (page de l'extrême) `[?]`.
- Purification discordante : deux joueurs marqués en blanc, deux en noir ; un blanc avec un noir `[V]` (CGW, Guide Strats, Game Ranbu) ; chaque paire à l'écart de l'autre `[R]` (Game Ranbu). Sinon Saignement (blanc) ou soins reçus réduits (noir) `[R]` (CGW, page de l'extrême ; Guide Strats nomme le second « Reduced Immunity »).
- Vers la fin, un des trois démiurges revient `[V]` (Guide Strats, Game Ranbu, gamesnet) ; pour CGW toujours le second, à 15 % `[?]`. On peut l'ignorer si Sophia est presque battue `[V]` (CGW, gamesnet).

## sophia-extreme

Mission 184, niveau 60, niveau d'objet 235, 8 joueurs `[O]`.

- Quête : Unukalhai remet un objet à présenter à une borne d'Azys Lla ; réussir l'extrême n'est pas demandé pour finir la quête `[R]` (CGW). Groupe formé d'avance par la Recherche d'équipe `[R]` (CGW) ; possible sans synchronisation `[V]` (CGW, Guide Strats, Siliconera).
- Aucune barrière du début à la fin `[V]` (CGW, Guide Strats, Game Ranbu pour les bords). Un joueur tombé peut être ranimé `[R]` (CGW).
- Extra Foudre (cône), Méga Foudre (anneau), Méga Vent (cercle qui repousse) : les mêmes qu'en normal ; les deux Foudres n'ont plus de marque au sol `[V]` (CGW, Game8 ; données). CGW dit Méga Vent sans marque aussi, les données lui en donnent une `[?]`. Tank principal : Sophia dos au groupe `[V]` (CGW, Guide Strats). Le tank évite aussi le cône `[V]` (CGW, Game8).
- Gnose : Barbelo disparaît, reparaît à un coin, et repousse tout le monde depuis là ; courir vers elle, ou Portée de bras / Stoïcisme `[V]` (CGW, Guide Strats, Game8, Game Ranbu).
- Bras de la sagesse : coup très fort sur le tank principal, sans barre d'incantation, annoncé par une lueur verte ; petite poussée ; zone autour du tank d'après Guide Strats seul, cible unique d'après les données `[?]` ; Résistance à la foudre réduite+ ; les tanks échangent `[V]` (CGW, Guide Strats, Game8). Lueur verte : CGW, Game8 `[V]`.
- Chintamani : deux ou trois coups de suite sur tout le groupe `[V]` (CGW : toujours trois ; Guide Strats : deux ou trois ; Game8 : deux ou trois). Lueur jaune `[R]` (Game8).
- Aion teleos : quatre doubles invincibles `[V]` ; aux coins pour le cas Méga Foudre (CGW, Game8), « autour de la salle » (Guide Strats), et un coin peut rester vide dans le cas Extra Foudre, où CGW s'abrite aussi `[R]`. Quand Sophia lance une attaque, les doubles reliés la retiennent ; à Exécution, tous la lancent ensemble `[V]` (CGW, Guide Strats, Game Ranbu, Game8). Deux cas : deux Méga Foudre et deux Méga Vent, abri au pied d'un double Méga Foudre ; une Extra Foudre et trois Méga Vent, abri derrière le double Extra Foudre `[V]` (CGW, Game Ranbu, Game8).
- Les démiurges : même ordre, second, troisième, premier `[V]` (CGW, Guide Strats, Game Ranbu, Game8, Tuufless). Temps limité : 80 s (CGW) ou deux minutes (Guide Strats) `[?]`. Qui prend quoi : le troisième au tank principal, le premier à l'autre (Game8, Tuufless) ; l'inverse chez Guide Strats `[?]` : à convenir. Sophia se retire au nord `[V]` (CGW, Guide Strats).
- À la moitié de leur vie `[V]` (Game8, Guide Strats, Game Ranbu) : second, Étincelle divine, se tourner ; troisième, Diatribe gnostique, large attaque de 270° devant lui, se mettre dans son dos ; premier, Infusion, charge en ligne sur un joueur. Infusion : le joueur visé la prend seul, `[V]` (Game8, Tuufless, CGW) ; il devient zombi quelque temps mais ne meurt pas `[V]` (Game8, CGW) ; Guide Strats dit de la partager.
- Après eux, la plate-forme penche vers l'ouest puis aussitôt vers l'est : attendre au bord est `[V]` (CGW, Game Ranbu, Game8 au coin nord-est) ; Guide Strats dit d'aller au bord est, puis au bord ouest, sans dire que la glissade s'en charge. Puis Balance de la sagesse ; mortelle s'il reste un démiurge `[R]` (CGW ; Guide Strats : « peut »).
- Météores : orange 1, bleu 3 `[V]` (CGW, Guide Strats, Game Ranbu, Game8). La plate-forme penche toujours vers le bleu `[V]` (CGW, Guide Strats). Donc aller du côté qui a le plus de liens ; à égalité, à l'opposé du bleu `[V]` (Tuufless, Game Ranbu, Game8). C'est l'inverse de la règle du normal.
- Nombre total de liens impair : glissade courte, environ trois quarts de la longueur ; pair : presque toute la longueur `[V]` (CGW, Guide Strats, Game8, Tuufless). Places : au bord si c'est pair ; vers le quart de la plate-forme si c'est impair, repères à 9,3 unités du centre chez Tuufless, présentés comme la limite à ne pas dépasser vers le centre `[V]` (Tuufless, Game8). Le texte de Tuufless dit « un quart du chemin vers le bord », ce que ses propres repères contredisent (près de la moitié) ; les repères, cohérents avec une glissade des trois quarts, sont retenus. Dans le doute, le bord : on ne risque que le tir de Barbelo `[R]` (Game8).
- Un Quasar ne penche pas (un bleu contre trois orange) et pose des cercles sous les joueurs : groupés à un coin, puis fuite à l'opposé `[V]` (CGW, Guide Strats, Game8, Tuufless).
- Quasar avec Charge : Sophia couvre la moitié nord ou sud `[V]` (CGW, Game8, Guide Strats). Quasar avec Rosée de lumière : Barbelo vise le côté où l'on arrive ; glissade longue, on la dépasse ; glissade courte, partir du quart et non du bord `[V]` (CGW, Game8).
- Purification discordante : tous les joueurs marqués ; tanks et soigneurs d'une couleur, DPS de l'autre, donc un tank ou un soigneur avec un DPS `[V]` (CGW, Game8). Deux joueurs de même couleur ensemble blessent tout le groupe `[R]` (CGW). Places en croix autour de Sophia : tank principal devant, second tank derrière, un soigneur de chaque côté, un DPS chacun `[R]` (Tuufless, Game8 : même origine).
- Exécution, plus tard : avec Rosée de lumière, un des deux abris est balayé, prendre l'autre `[V]` (CGW, Game8) ; après la Purification, derrière le double Extra Foudre `[V]` (CGW, Game8, Guide Strats).
- À la fin du temps, marques d'une seule couleur, impossibles à résoudre : défaite `[R]` (CGW).
- L'ordre complet des attaques est chez CGW, Guide Strats et Game8. La fiche ne le recopie pas.

## sophia-schemas

- Fond : la carte du jeu, recadrée sur la plate-forme (centre 50 %, 50 %, côté 9 %). La plate-forme y va de 7 à 93 en largeur et de 18 à 82 en hauteur `[O]` pour la carte, mesure faite sur l'image.
- Situés par une source : plateaux de la balance à l'est et à l'ouest, Charge depuis l'est ou l'ouest, Rosée de lumière depuis le nord ou le sud, coins des doubles, bord est avant les deux bascules, repères du quart (extrême), croix des paires (extrême).
- Largeurs de la Rosée de lumière (18) et de la Charge (16), portée 15 des Foudres : données du jeu.
- Exemples, sans source `[?]` : la place exacte de Sophia au centre, le côté montré pour chaque attaque, les joueurs, le rayon de Méga Vent (le jeu ajoute la taille de Sophia, non lue), l'abri au pied de Sophia, la bande exacte balayée par Barbelo pendant la glissade courte.
