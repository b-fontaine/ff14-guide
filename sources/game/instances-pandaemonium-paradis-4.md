# Sources — fiche d'instance : quatrième et dernier combat du Paradis du Pandæmonium

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Dernier des quatre combats du troisième et dernier palier du Pandæmonium, le raid à 8 joueurs d'Endwalker (niveau 90, patch 6.4). Le normal se joue en un seul combat, le sadique en deux parties.

**`SPOILER`** : ce fichier nomme le combat, le boss, sa seconde forme et des quêtes de la série. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Anabaseios: The Twelfth Circle | https://ffxiv.consolegameswiki.com/wiki/Anabaseios:_The_Twelfth_Circle (`action=raw`) | 2027-01-01 | combat de 6.4 | Attaques du normal, butin |
| CGW — Anabaseios: The Twelfth Circle (Savage) | https://ffxiv.consolegameswiki.com/wiki/Anabaseios:_The_Twelfth_Circle_(Savage) (`action=raw`) | 2027-01-01 | 6.4, Écho de 20 % à jour | Déroulé complet du sadique, deux parties |
| CGW — Pandæmonium: Anabaseios (Savage), A Mother's Touch, Guided by the Past | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | à jour de 7.0 | Déblocage |
| Icy Veins — The Twelfth Circle Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/the-twelfth-circle-normal-raid-guide | 2027-01-01 | 2023-05-19 (6.4) | Attaques et stratégie du normal |
| Icy Veins — P12S Part One, Part Two (Lyra) | https://www.icy-veins.com/ffxiv/the-twelfth-circle-savage-part-one-raid-guide , `…-part-two-raid-guide` | 2027-01-01 | 6.4 | Stratégie complète du sadique |
| Gamer Escape — FFXIV Endwalker Guide: Anabaseios: The Twelfth Circle | https://gamerescape.com/2023/05/25/ffxiv-endwalker-guide-anabaseios-the-twelfth-circle/ | 2027-01-01 | 2023-05-25 (6.4) | Ordre des attaques du normal |
| Game8 — パンデモニウム天獄編4層（ノーマル） | https://game8.jp/ff14/529283 | 2027-01-01 | 6.4 | Normal, en japonais |
| Game8 — パンデモニウム零式天獄編4層前半, 4層後半 | https://game8.jp/ff14/534748 , https://game8.jp/ff14/535668 | 2027-01-01 | 6.4 | Sadique, en japonais, schémas, d'après des vidéos de « Nukemaru » |
| Aether PF Strats — P12S | https://www.thepfstrat.com/p12s | 2027-01-01 | 6.4 | Sadique : noms des méthodes courantes |
| ffxiv_bossmod, modules P12NAthena, P12S1Athena, P12S2PallasAthena | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker | 2027-01-01 | 6.4 et suivants | Code d'un outil tiers, lu pour les formes et la taille de l'arène |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/33b1d5ca8c6/ , `…/870a31c60c4/` | 2027-01-01 | 7.58 | Boss, conditions, butin en français |
| Lodestone — notes 6.4, 6.5, 6.57, 6.58, 7.0 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/7533e7a9b6b72d8e5aad3c1e7c4247967b3ee196` (6.4), `…/e17ce5b98068f6972379cef5adbc6c4b664f9780` (6.5), `…/5178db4decaeb4dc6cd7d6843b6ab0798abe2b00` (6.57), `…/f679ab8855882f6c1d2415fb79067160ef629d31` (6.58), `…/d7db61f938f9cea65e4c5cd261918edb036b3004` (7.0) | 2027-01-01 | 6.4 à 7.0 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, DawnContent, Map, Quest, Action, Status, Item, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , cartes : `/api/asset/map/n5rc/01`, `n5rc/02` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles, cartes |

Les notes postérieures à la 7.0 n'ont pas été relues pour cette fiche : la fiche du premier combat (`instances-pandaemonium-paradis-1.md`) donne la liste de celles qui ont été parcourues sans rien trouver sur ce palier. L'état actuel est lu dans les données et sur le Lodestone, à jour de 7.58.

## paradis4-notes

Notes officielles `[O]` :

- 6.4 : ajout du palier, niveau 90, niveau d'objet 615 ou plus, 8 joueurs, 90 minutes. Les coffres du normal donnent des jetons, à échanger auprès de Mylenie, Labyrinthos (X:8.3 Y:27.6) ou de Djole, Radz-at-Han (X:10.3 Y:9.6). Ce combat donne en plus, à la victoire, une « Épée rouillée du Paradis » (*Unsung Blade of Anabaseios*), que les mêmes PNJ échangent contre des « Mémoquartz ultradenses » (*Hermetic Tomestone*), qui servent à obtenir des armes.
- 6.4, sadique (ouvert le 2023-05-30) : niveau d'objet 640 ou plus, 120 minutes, outil de raid (*Raid Finder*) seulement ; il faut parler à Nemjiji, Labyrinthos (X:8.4 Y:27.4), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet.
- 6.5 : plus de limite par semaine sur les récompenses du normal, sauf l'Épée rouillée ; il en faut 4 au lieu de 7 pour un Mémoquartz ultradense. Correction d'un défaut du sadique : Onde élémentaire (*Aspect Effect*) partait au mauvais moment dans certains cas.
- 6.57, sadique : plus de limite par semaine, ni sur les coffres ni sur l'entrée ; coffre toujours entier ; accès direct à n'importe quel combat du palier ; Écho de 10 %.
- 6.58 : fin de la limite par semaine sur l'Épée rouillée ; Écho à 15 %. 7.0 : Écho à 20 % (PV, dégâts, soins), dès le début, sans augmenter après une défaite. Les données le confirment (InstanceContentBuff 6 : 20 au départ, 0 par défaite), et le Lodestone indique l'Écho « utilisé par défaut ».
- 7.0 : l'outil de raid ne liste plus que les contenus récents (voir la fiche du premier combat).

État en 7.58 `[O]` : les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `HighEndDuty` est à faux, `WeekRestriction` à 0. Le champ `ReqInstance` du sadique vaut 30127 (le premier combat sadique), comme pour les deux autres combats du palier, alors que la note 6.57 annonce l'accès direct : la fiche suit la note, et l'écart est signalé `[?]`. Aucune note lue ne retouche les mécaniques, hors la correction de la 6.5.

## paradis4-noms

Missions `[O]` (ContentFinderCondition) : 942 « Le Paradis du Pandæmonium - Apothéose » (*Anabaseios: The Twelfth Circle*), niveau 90, IL 615, 90 minutes, dans la mission aléatoire des raids normaux ; 943, la même « (sadique) », IL 640, 120 minutes. 8 joueurs. Pas de Renforts : aucune des 77 lignes de DawnContent ne cite ces missions. Plafond d'équipement : `ItemLevelSync` à 0, mais le niveau 90 plafonne à 660 (ParamGrow).

Adversaire, `SPOILER` : « Vaincre Athéna » (*Defeat Athena*, InstanceContentTextData 36900), dans les deux versions ; le Lodestone nomme Athéna en normal, Athéna puis « Pallas Athéna » en sadique `[O]`. Le jeu ne masque pas ces noms, mais ils dévoilent l'histoire de toute la série : la description officielle de la mission dit qui elle est.

Ce que la fiche tait ou masque :

- le titre de la mission et le nom du boss, masqués par les champs prévus ; le nom de la seconde forme, tu ;
- les attaques qui portent un surnom du boss ou le mot « théos » (dieu), décrites sans être citées : Glaukopis, Parthénon (*Parthenos*), Palladion, Main de Pallas (*Palladian Grasp*), Rayon de Pallas (*Palladian Ray*), Ultima de théos (*Theos's Ultima*), Miracle, Croix et Croix décussée de théos, Panthéos (*Pantheos*) ;
- par prudence aussi : Lames Ultima (*Ultima Blade*), Ultima, Rayon et Souffle Ultima, Gaiaochos, Châtiment céleste (*Divine Excoriation*), Ignorabimus ;
- les quêtes du palier après la première, et leur PNJ.

Déblocage du normal :

- La série commence par « “Tous les démons” » (*The Crystal from Beyond*, 70011), Nemjiji, Vieille Sharlayan, après la dernière quête d'épopée de la 6.0 `[V]` (fiche du premier combat).
- « Le dévoreur d'âmes » (*Eater of Souls*, 70292), Ruissenaud, Labyrinthos X:8.6 Y:27.5, ouvre le palier `[O]`. Son nom est masqué avec le titre.
- Puis, `SPOILER`, 70293, 70294 et 70295, toutes données par Lahabrea : chacune demande la précédente et ouvre un combat (INSTANCEDUNGEON0 = 30128, 30130, 30132) `[O]`. Celle qui ouvre ce combat est « Mère et fils » (*A Mother's Touch*, 70295), confirmé par CGW et Gamer Escape `[V]`. Icy Veins dit « The Emissary's Judgment » (70294) : erreur, cette quête ouvre le troisième combat d'après les données. « Rétrospections » (*Guided by the Past*, 70296) ferme le palier sans combat.

Déblocage du sadique : aucune des quêtes 70292 à 70296 ne porte la mission 30133 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Nemjiji, Labyrinthos `[O]`, après « Rétrospections » (CGW) ; Icy Veins : après le palier normal. CGW : aucun sadique antérieur n'est exigé `[R]`.

Cartes `[O]` : n5rc/01, « Trône divin » (*Ascension*), SizeFactor 400 : un carré clair centré, de 46,1 à 53,9 % de l'image, soit 40 unités de côté. ffxiv_bossmod donne le même carré, fait de 8 dalles de 20 × 10 unités, deux colonnes sur quatre rangées, confirmé par CGW et Game8 `[V]`. Seconde partie du sadique : n5rc/02, « Monde fantasmé » (*Apex of Creation*), un rectangle de 40 × 30 : la rangée sud a disparu (CGW, ffxiv_bossmod).

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Sur les âmes | On the Soul | 33497, 33540 | toute l'arène |
| Âmes trinité | Trinity of Souls | 33473 à 33478, 33505 à 33516 | demi-arène, trois fois |
| Paradeigma | Paradeigma | 33479, 33517 | invocation |
| Onde de lumière | Ray of Light | 33480, 33492, 33518 | ligne de 60, large de 10 |
| Feu blanc | White Flame | 33482, 33520 | ligne de 100, large de 4 |
| Glaukopis | Glaukopis | 33493, 33532, 33533 | ligne de 60, large de 5 |
| Théorie des superchaînes | Superchain Theory | 33468, 33498, 34554, 34555 | — |
| Salve / Cercle des superchaînes | Superchain Burst / Coil | 33469, 33470, 33499, 33500 | cercle de 7 ; anneau, disque sûr de 6 (ffxiv_bossmod) |
| Radiation / Émission des superchaînes | Superchain Radiation / Emission | 33501, 33502 | huit cônes ; quatre cônes à partager |
| Parthénon | Parthenos | 33496, 33539 | bande large de 16 |
| Enchaînement d'âmes | Unnatural Enchainment | 33471, 33503 | dalles de 20 × 10 |
| Lames Ultima | Ultima Blade | 33484, 33524 | toute l'arène |
| Palladion | Palladion | 33486, 33489, 33526, 33529 | cercle de 6 ; bande de 20 × 40 |
| Onde de choc | Shockwave | 33487, 33527 | ligne de charge, large de 4 |
| Tranchage balayant | Clear Cut | 33491, 33531 | cône de 270°, portée 4 |
| Ultima de théos | Theos's Ultima | 33490, 33530, 34134 | toute l'arène |
| Dialogos | Dialogos | 33494, 33495 | cercle de 6, à partager puis un par joueur |
| Apo dialogos / Péri dialogos | Apodialogos / Peridialogos | 33534 à 33538 | cercles de 6 |
| Marquage d'âme | Engravement of Souls | 33541 | marques |
| Radiance / Brûlure d'ombre | Searing Radiance / Shadowsear | 33521, 33522 | ligne large de 6 |
| Lueur ombrale / astrale | Umbral / Astral Glow | 33548, 33549 | cercle de 3 |
| Attaque ombrale / astrale | Umbral / Astral Impact | 33544, 33545 | ligne large de 6, à partager |
| Main de Pallas | Palladian Grasp | 33562 à 33565 | demi-arène, deux coups |
| Gaiaochos | Gaiaochos | 33574 | toute l'arène |
| Demi-parhélie | Demi Parhelion | 33575, 33576, 33580, 33581, 33620 | cercles de 2, lignes larges de 4, anneau de 3 à 7 |
| Géocentrisme | Geocentrism | 33577 à 33579 | annonce |
| Invocation des ténèbres | Summon Darkness | 33583 | — |
| Concepts élémentaires | The Classical Concepts | 33585 | toute l'arène |
| Panta rhei | Panta Rhei | 33590 | 10 s d'incantation |
| Auto-effondrement | Implode | 33587 | cercle de 4 |
| Rayon de Pallas | Palladian Ray | 33571 à 33573 | cônes de portée 100 |
| Bombardement céleste | Crush Helm | 33559 à 33561 | deux tanks |
| Théorie du calorique | Caloric Theory | 33592 | toute l'arène, 8 s d'incantation |
| Vague de chaleur intense / ardente | Pyre Pulse / Entropic Excess | 33594, 33596 | cercle de 4 ; cercle de 7 |
| Vent perçant | Dynamic Atmosphere | 33595 | cercle de 7 |
| Ekpyrosis | Ekpyrosis | 33566 à 33570, 34435 | cercles de 6 ; dégâts selon la distance |
| Pangenèse | Pangenesis | 33599 | toute l'arène |
| Restauration des facteurs | Factor In | 33607 | cercle de 20 |

États `[O]` (Status) : Polarisation ombrale / astrale (*Umbral / Astral Tilt*, 3576, 3577) ; Marque de manifestation ombrale / astrale (*Umbralbright / Astralbright Soul*, 3579, 3580) ; Marque d'attaque ombrale / astrale (*Umbralstrong / Astralstrong Soul*, 3581, 3582) ; Marque de feu du ciel (*Heavensflame Soul*, 3578) ; Marque de croix / de croix décussée (*Quartered / X-marked Soul*, 3583, 3584) ; Chaînes suppliciantes (*Missing Link*, 3587) ; Chaînes d'union (*Shackled Together*, 3588) ; Cible α / β (*Alpha / Beta Target*) ; Chaleur matérielle (*Close Caloric*, 3589) ; Présage de grand feu / de courant d'air / d'ignition (*Pyrefaction / Atmosfaction / Entropifaction*, 3590 à 3592) ; Facteur d'extinction (*Unstable Factor*, 3593). « Astral » est l'élément sombre, « ombral » l'élément clair (CGW, Icy Veins) `[V]`.

Compétences de joueur `[O]` : Provocation (*Provoke*, 7533), Guérison (*Esuna*, 7568), Sprint.

Butin (Lodestone) `[O]` : normal, 20 mémoquartz poétiques, des jetons « … rouillés du Paradis », et au hasard une mascotte, une carte et un rouleau d'orchestrion ; sadique, 30 mémoquartz poétiques, un « Codex du Paradis - Tome 4 », un coffre avec des armes de l'Élévation de niveau d'objet 665, une monture (« Cor mégalo-ambystoma »), la mascotte et un rouleau.

## paradis4-normal

CGW = Console Games Wiki, IV = Icy Veins, GE = Gamer Escape, G8 = Game8, BM = ffxiv_bossmod.

- Sur les âmes : dégâts sur tous (les quatre guides) `[V]`. L'arène est un plateau d'où l'on peut tomber (IV, GE) `[V]`.
- Âmes trinité : trois ailes s'allument l'une après l'autre ; les demi-arènes sont frappées dans cet ordre, du côté de l'aile (les quatre) `[V]`. Les zones partent du boss : s'il n'est pas centré, elles ne le sont pas non plus (GE) `[R]`.
- Paradeigma : deux apparitions rouges, une ligne chacune à travers l'arène ; deux jaunes, liées à un joueur au hasard, une ligne vers lui (les quatre) `[V]`. Les rouges tirent depuis le bord (G8), vers le sud (IV : « from the north ») ; les colonnes frappées dans le schéma sont un exemple, tiré du sadique `[?]`.
- Glaukopis : coup lourd en ligne sur le tank (les quatre) `[V]`.
- Théorie des superchaînes : les formes glissent vers l'orbe auquel elles sont liées ; boule, explosion ronde ; anneau, tout sauf un petit disque (les quatre) `[V]`. Premier passage : quatre orbes, trois boules et un anneau (IV, G8) ; second : deux anneaux, la chaîne courte d'abord (IV, GE, G8) `[V]`.
- Parthénon : bande devant et derrière le boss, qui repousse (CGW, GE, IV) ; zone dessinée tout à la fin (CGW) ; le boss se tourne vers un joueur au hasard avant (GE, G8) `[V]`.
- Enchaînement d'âmes : les dalles liées tombent (les quatre) ; plus de saut possible (CGW, IV, état 3585) `[V]`. Trois, puis trois autres (IV, GE), il en reste deux pour Âmes trinité : le tank met le boss face au nord (IV, G8), au milieu (GE) `[V]`. Sur les âmes rend les dalles (CGW, IV, GE) `[V]`.
- Lames Ultima : gros dégâts sur tous, puis octogone ; dehors, flaque mortelle (CGW), sol qui blesse (BM) : la fiche dit « n'en sortez pas ». Quatre ennemis, jauge à 100 = défaite (CGW ; GE « avant 100 % ») `[V]`. Le tank les regroupe (IV) `[R]`. Palladion : cercle sur chaque joueur l'un après l'autre (GE, G8), au hasard (CGW, IV), coup aussi sur la trajectoire (CGW, BM) `[V]`. Onde de lumière : vers un joueur au hasard (GE), vers le tank (IV) : la fiche dit « une ligne ». Tranchage balayant : trois quarts de tour, court (CGW, IV, GE) `[V]`.
- Quatre dalles du milieu détruites (CGW, IV, GE, G8), aller au nord ou au sud (GE), puis Ultima de théos sur tous (les quatre) `[V]`. Se grouper du même côté pour les soins (GE) `[R]`.
- Ensuite : chaînes avec Parthénon (IV, GE, G8) ; attendre de voir la bande avant d'entrer dans l'anneau (GE, G8) ; Âmes trinité ; Dialogos, à partager puis un cercle chacun (les quatre) ; coup lourd ; Paradeigma, trois boules, puis cinq dalles détruites (GE, G8 pour les trois boules ; GE pour le nombre de dalles) ; Parthénon ; Sur les âmes ; Paradeigma et Dialogos ; coup lourd ; Sur les âmes, puis répétition (GE, IV) `[V]`.

Schémas : les colonnes frappées par les apparitions et la place du tank sont indicatives `[?]`.

## paradis4-sadique-1

IV, G8, CGW, BM comme ci-dessus ; PF = Aether PF Strats.

- On peut tomber, et être relevé (CGW) ; équipes, paires, places d'horloge (CGW, IV) `[V]`. Âmes trinité : si l'aile du bas s'allume la première, le boss se retourne entre chaque coup ; le deuxième coup tombe du côté opposé à l'aile allumée (CGW, IV, G8) `[V]`. La première fois, toujours de bas en haut (les trois) ; après le premier passage de chaînes, l'un ou l'autre (les trois) `[V]`.
- Premier Paradeigma : quatre jaunes au nord ou au sud, deux salves de lignes sur les deux joueurs les plus proches ; les deux tanks invulnérables de ce côté, le reste de l'autre (les quatre) `[V]`. Le tank garde un malus pour l'attaque automatique qui suit (CGW, G8, IV) `[V]`. Méthode sans invulnérabilité : deux équipes qui échangent (IV) `[R]`.
- Deuxième Paradeigma : quatre liens, deux clairs et deux sombres, quatre marques ; étirer les liens à l'opposé ; déposer sa tour près d'un joueur lié de la couleur opposée, qui y entre ; puis deux colonnes frappées, 1 et 3 ou 2 et 4 (IV, CGW, G8) `[V]`. Une tour vide ou de la mauvaise couleur : défaite (CGW, BM) `[V]`.
- Glaukopis : deux coups, échange pendant l'incantation, puis reprise (IV, CGW) `[V]`.
- Théorie des superchaînes I : boule orange à pointes, un cône par joueur ; violette, quatre cônes à partager par deux ; anneau, près ; boule verte, loin (IV, CGW, G8) `[V]`. Premier orbe : un anneau ou une boule verte, avec une orange ou une violette ; deuxième : l'anneau ; troisième : anneau et boule verte, chaîne courte d'abord (les trois) `[V]`. Lignes : ligne sombre à gauche, claire à droite en regardant le boss ; les autres du côté opposé à leur couleur ; puis tour claire à gauche, sombre à droite (les trois) `[V]`. Les quatre Marques de feu du ciel s'écartent (les trois) `[V]`.
- Apo dialogos : le plus loin reçoit le coup des tanks, le plus près le coup à partager ; Péri dialogos : l'inverse (les trois) `[V]`.
- Troisième Paradeigma : quatre dalles en quinconce restent ; une tour sur chacune, prise par un tank ou un soigneur (CGW, G8, IV) ; croix au nord, dans le coin, croix en X contre le bord sud (CGW, IV ; BM pour les points exacts) ; les quatre DPS sur les deux dalles du milieu, un lien droit et un en biais par dalle, tour du centre pour le lien en biais (CGW, IV), par priorité (G8) ou pour le lien droit (BM) : simple convention ; tours de couleur, DPS de la couleur opposée, les autres DPS attirent Feu blanc (les trois) `[V]`. Une tour vide : défaite (CGW).
- Dés : boss au bord = nouveau nord ; charges 1 à 8 ; coup à partager à deux ; paires 1-3, 2-4, 5-7, 6-8 ; flaques ; Feu blanc attiré par 5-7, 6-8, 1-3, 2-4 (IV, CGW, G8) `[V]`. Positions de départ : 1-3 en face du boss, 2-4 au nord-est, 5-7 à l'ouest, 6-8 au sud-est (CGW ; IV et G8 proches) `[V]`. Flaque : tue (CGW) ou fait saigner (IV) : la fiche dit « n'y touchez pas ». Départ de 2-4 : au point de départ du boss (CGW, IV) ou au milieu du bord (G8) ; échanges 1-3 avec 5-7, puis 2-4 avec 6-8 (les trois). Puis les quatre dalles du milieu tombent, tout le monde au vrai nord de l'arène, gros dégâts répartis entre les vivants (CGW, IV, G8) `[V]`.
- Théorie des superchaînes IIA : trois orbes ; commencer à celui, nord ou sud, qui a la boule violette à chaîne courte ; puis l'anneau au milieu ; puis l'orbe nord ou sud qui garde une boule violette ou orange ; Âmes trinité en même temps, toujours de bas en haut (IV, CGW, G8) `[V]`.
- IIB : l'anneau, au nord ou au sud ; puis l'est ou l'ouest, du côté de la boule orange ou violette, hors de la bande ; puis esquiver deux colonnes ; puis l'orbe à boule orange et verte : loin et écartés ; sept dalles sur huit tombent, la bonne est une des quatre autour de ce dernier orbe (IV, CGW, G8) `[V]`.
- Fin : deux Sur les âmes, deux attaques automatiques, puis défaite (CGW, IV ; G8 compte un seul Sur les âmes avant les deux attaques) ; vers 7 min 38 s (IV) `[R]`.

Schémas : places et colonnes d'après Game8 et CGW, à titre d'exemple `[?]`.

## paradis4-sadique-2

- Une défaite fait reprendre à la seconde partie une fois qu'elle a commencé (CGW seul) `[R]`. Arène de trois rangées (CGW, BM) `[V]`.
- Main de Pallas : deux coups lourds qui couvrent la moitié de l'arène où se trouve le tank ; échange ou invulnérabilité (CGW, IV, G8) `[V]`.
- Gaiaochos : arène réduite à un petit disque (rayon 7, centré un peu au nord, BM), où il faut se trouver avant la fin de l'incantation (IV, BM), joueurs rapetissés et lents (CGW, IV, G8). Rester groupés au milieu jusqu'à l'apparition des chaînes, puis les rompre vers les deux bords sûrs, à l'opposé l'un de l'autre (les trois). Géocentrisme : neuf cercles qui s'étirent en colonnes, en rangées ou en anneau, selon la position des tentacules ; s'écarter dans l'espace sûr (les trois) `[V]`. Tentacules au nord et au sud : colonnes ; à l'est et à l'ouest : rangées ; autour : anneau (CGW ; IV dit la même chose autrement) `[V]`.
- Concepts élémentaires : symboles de manette, paires liées qui ne doivent pas trop s'éloigner ; quatre colonnes de trois formes ; se placer entre la forme bleue de sa colonne et une forme rouge (α) ou jaune (β) voisine ; si deux conviennent, celle qui ne touche pas une autre bleue (les trois) ; puis les formes explosent, puis cônes sur les quatre joueurs les plus proches de chaque tentacule (les trois) `[V]`.
- Bombardement céleste : quatre petits coups qui affaiblissent, à retirer par Guérison, puis un gros (les trois) `[V]`.
- Théorie du calorique, première : Chaleur matérielle, cinq degrés = défaite ; monte avec le déplacement et avec chaque feu partagé ; coup à partager sur l'un des deux joueurs marqués pendant l'incantation, qui auront un vent (CGW, IV, BM) ; quatre feux partagés à deux, puis deux, les vents à l'écart (les trois) ; attendre la fin de l'état avant de bouger (les trois) `[V]`. Trois méthodes au moins (IV, G8, PF) : la fiche renvoie au groupe.
- Ekpyrosis : deux explosions dont les dégâts baissent avec la distance, cercles qui avancent, puis un cercle par joueur (les trois) `[V]`.
- Pangenèse : tours à deux, dont un joueur de la couleur opposée ; une, puis deux, puis deux de chaque côté ; après la deuxième tour, sans nouvelle couleur, même couleur de tour, sinon l'opposée (IV, CGW, G8). Entre la première et la deuxième, les méthodes divergent : la paire de la première tour va entière à la tour nord, de couleur opposée (IV, CGW), ou chacun suit déjà la règle des couleurs (G8) ; la fiche renvoie au groupe ; les facteurs baissent quand deux joueurs se collent (les trois) ; les deux joueurs sans facteur prennent trois liens chacun, loin du groupe (les trois) ; Main de Pallas aussitôt (les trois) `[V]`. Les premières tours : joueur sans facteur et couleur courte (IV, CGW), joueur à un facteur et couleur courte (G8).
- Concepts élémentaires, deuxième : les formes se déplacent à l'endroit opposé (demi-tour) pendant Panta rhei ; cônes avant l'explosion des formes (les trois) `[V]`.
- Théorie du calorique, deuxième : un joueur au centre, celui de la marque rouge ; un feu à se passer de l'un à l'autre (les trois), sens horaire (IV, CGW, PF) ou antihoraire (G8) `[V]`.
- Gaiaochos, deuxième : une seule apparition ; colonnes ou rangées ; puis quatre liens, deux fois, le partenaire se met devant le joueur lié (les trois) `[V]`.
- Fin : Ignorabimus, vers 8 min 28 s (IV) `[R]`.

La seconde partie n'a pas de schéma : elle se joue sur une autre carte que la première, et un boss n'a qu'une `salle`.
