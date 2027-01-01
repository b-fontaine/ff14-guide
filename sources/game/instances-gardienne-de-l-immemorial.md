# Sources — fiche d'instance : La Gardienne de l'Immémorial

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 7.2 (mars 2025). Le 7.3 l'a gardé dans la mission aléatoire « expert » ; le 7.4 l'en a sorti, l'a mis dans « donjons supérieurs » et lui a donné un plafond d'équipement. Les autres notes officielles de 7.21 à 7.58 ne le citent pas `[O]` : aucune mention d'un changement des combats, ce qui n'est pas une confirmation.
**SPOILER** : la section « immemorial-noms » contient des noms qui dévoilent l'histoire de Dawntrail. Ce fichier ne raconte ni l'intrigue ni les scènes. La description de la mission, l'introduction des guides et les répliques du Console Games Wiki et d'InstanceContentTextData racontent l'histoire : lues, non reprises.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 7.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/368fe4ca93995b762cc2d654536c86c20f5e3a36/ | 2027-01-01 | 7.2 | Officiel : ajout, Renforts, Adjuration, mode exploration, niveau d'objet. Titre en clair, conditions d'accès masquées (« ??? ») |
| Lodestone FR — notes de la mise à jour 7.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/38e630fc438d4d506464fc8b043e22b06a7dc839/ | 2027-01-01 | 7.3 | Officiel : reste dans « expert » |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : synchronisation à 760, passage dans « donjons supérieurs », effet « Volonté inébranlable » |
| Lodestone FR — notes de la mise à jour 7.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/08da97d52cca7f154f6fd1238a8744f9586bff0d/ | 2027-01-01 | 7.5 | Officiel : « donjons supérieurs » demande 720 au lieu de 705 |
| Lodestone FR — notes 7.21, 7.25, 7.31, 7.35, 7.38, 7.41, 7.45, 7.51, 7.55 à 7.58 | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 7.21 à 7.58 | Cherchées pour le nom du donjon et des boss : aucune mention |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/25a4d40f3f1/ | 2027-01-01 | « Version : mise à jour 7.58 » | Boss, récompenses (niveau d'objet 725) |
| CGW — The Underkeep | https://ffxiv.consolegameswiki.com/wiki/The_Underkeep (texte brut, `action=raw`) | 2027-01-01 | 7.2 (infobox), plafond 760 à jour | Objectifs, attaques des trois boss, éventreur séculaire, coffres |
| Thonky — The Underkeep, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-underkeep | 2027-01-01 | non daté | Attaques des trois boss |
| Gamer Escape — FFXIV Dawntrail Guide: The Underkeep | https://gamerescape.com/2025/03/29/ffxiv-dawntrail-guide-the-underkeep/ | 2027-01-01 | 7.2, 29 mars 2025 | Le plus détaillé : ordre des attaques, ennemis du chemin |
| Game8 — 王城旧跡アンダーキープの攻略 | https://game8.jp/ff14/668342 | 2027-01-01 | 7.2, mis à jour le 12 mars 2026 | En japonais : trois boss, conseils de placement |
| Icy Veins — The Underkeep Dungeon Guide | https://www.icy-veins.com/ffxiv/the-underkeep-full-dungeon-guide | 2027-01-01 | 7.2, 28 mars 2025 | Liste courte des attaques, ennemis ordinaires |
| Jovixie — The Underkeep Dungeon Guide | https://jovixie.pages.dev/posts/the-underkeep-dungeon-guide-and-walkthrough-for-final-fantasy-xiv | 2027-01-01 | 7.2, 11 mai 2025 | Site de reprises, auteur d'origine inconnu : ne compte pas comme recoupement |
| BossMod Reborn — module D10Underkeep | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Dawntrail/Dungeon/D10Underkeep | 2027-01-01 | branche principale | Code d'un outil tiers, lu pour les seules mesures : tailles de salle, angles |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, ContentTodo, InstanceContentTextData, DawnContent, Map, MapMarker, Quest, Action, Omen, BNpcName, PlaceName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | version de données a6763f1ad063eb10 | Noms officiels, objectifs, tailles et durées des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/x6d7/01 à `/05` | 2027-01-01 | même version | Les cinq cartes, 2048 × 2048 |

Vidéo liée par CGW non regardée. Indépendance : CGW, Thonky, Gamer Escape, Game8 et Icy Veins ont des textes rédigés séparément ; leur accord vaut recoupement.

## immemorial-noms

**SPOILER.** Noms officiels lus dans XIVAPI v2 `[O]`. « Non repris » : absent de la fiche et de la note, parce que le nom est un indice sur l'histoire.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Underkeep | La Gardienne de l'Immémorial | ContentFinderCondition 1027 |
| Descent to the Foundation | Départ pour les fondations | Quest 70840 (PNJ : Shale, The Backroom, Solution Neuf) ; non repris |
| Clear the foundation sector | Franchir le périmètre structurel | InstanceContentTextData 42114 (objectif 1) |
| Defeat the gargant | Vaincre le gargant | 42115 (objectif 2) |
| Clear the royal radius | Franchir les alentours du château | 42116 (objectif 3) ; non repris |
| Defeat the soldier S0 | Vaincre la soldate S0 | 42117 (objectif 4) |
| Clear the retrolevel | Franchir le troisième étage | 42118 (objectif 5) |
| Defeat the Valia Pira | Vaincre Obélisk | 42119 (objectif 6) |
| gargant | gargant | BNpcName 13753 |
| soldier S0 | soldate S0 | BNpcName 13757 ; masqué |
| Valia Pira | Obélisk | BNpcName 13749 ; masqué |
| add block | émetteur additionnel | BNpcName 13758 ; « appareils » dans la fiche |
| sand sphere | orbe de terre (13652) ou sphère de sable, selon la ligne | BNpcName, ligne de ce combat non identifiée ; « boules de sable » dans la fiche |
| sandcake, Underkeep hornfly, sandworm, myrmecoleon | sablé, mouche cornue, ver des sables, myrméléon de l'Immémorial | BNpcName 13763 à 13766 |
| Underkeep cingulata, lizard | tatou, lézard de l'Immémorial | BNpcName 13767, 13768 |
| bygone subrunner, sentry, alpha sentry, electrohound | robot sphérique, sentinelle, sentinelle alpha, électro-limier séculaire | BNpcName 13769 à 13772 |
| bygone laser cannon, terror knight, roadripper | canon laser, chevalier mécanique, éventreur séculaire | BNpcName 13773 à 13775 |
| Elevator, Foundation Framework, Service Route, Sediment Trough, Sediment Funnel | Ascenseur intermédiaire, Alentours du périmètre structurel, Coursive de maintenance, Niveau des alluvions, Vanne d'expulsion | repères MapMarker 654 (carte 01) |
| Receiving Room | Salle de réception | repère MapMarker 656 (carte 03) ; non repris |
| Chamber of Patience | Antichambre du trône séculaire | repère MapMarker 658 (carte 05) ; non repris |
| Chilling Chirp | Chant tonitruant | Action 42547 (rayon 30, 5 s) |
| Almighty Racket | Son puissant | Action 42546 (rectangle 30 × 30, 4 s) |
| Aerial Ambush | Embûche profonde | Action 42542, 42543 (rectangle, longueur 30, largeur 15, 3,5 s) |
| Foundational Debris | Chute massive | Action 43161 (cercle au sol de rayon 10, 6 s) ; nom non repris |
| Sedimentary Debris | Chute | Action 43160 (cercle de rayon 5 sur un joueur, 5 s) |
| Earthsong | Chant de la terre | Action 42544 (rayon 30, 5 s) |
| Sphere Shatter | Rupture | Action 42545, 43135 (cercle de rayon 6, 2 s) ; nom non repris |
| Trap Jaws | Mandibules piégeantes | Action 42548 (une cible, 5 s) |
| Field of Scorn | Foudre du destin | Action 42579 (rayon 45, 5 s) |
| Thunderous Slash | Taillade foudroyante | Action 43136 (une cible, 5 s) |
| Sector Bisector | Section illusoire | Action 42562, 42563 (5 s), 42566, 42567 (cône de rayon 45) |
| Ordered Fire | Frappe de soutien | Action 42572, 42573 (rectangle, longueur 55, largeur 8, 5 s) |
| Static Force | Onde tranchante | Action 42574, 42575 (cône de rayon 60) |
| Electric Excess | Étincelle survoltée | Action 42570, 43139 (cercle de rayon 6 sur un joueur, 5 s) |
| Entropic Sphere | Sphère monolithique | Action 42525 (rayon 40, 5 s) |
| Coordinate March | Ordre de démarrage | Action 42513 (4 s) |
| Enforcement Ray | Rayon amélioré | Action 42737 (croix, longueur 36, largeur 9) ; nom non repris |
| Electray | Rayon électrique | Action 43130 (rectangle, longueur 40, largeur 9, 7 s) |
| Electric Field | Étincelle monolithique | Action 42519 (6,6 s) ; cônes : 43261 (Éclair monolithique), 42521 (Foudre monolithique), rayon 26 |
| Neutralize Front Lines | Neutralisation frontale | Action 42738 (cône de 180°, rayon 30, 5 s) |
| Hypercharged Light | Miracle monolithique | Action 42524 (cercle de rayon 5 sur un joueur, 5 s) |
| Bloodmarch | Transposition écarlate | Action 42739 (5 s) |
| Deterrent Pulse | Rayon monolithique | Action 42540 (rectangle, longueur 40, largeur 8, 5 s) |
| Run Amok | Course folle | Action 43640, 43789 (charge, largeur 8, 4 s) |
| Wheeling Shot | Rayon tournoyant | Action 42910, 43641 (cône de 180°, rayon 40) ; nom non repris |
| Electrostrike | Frappe électrique | Action 42926 (cercle de rayon 8) ; nom non repris |
| Stone-faced Slaughter | Anneau de pierre | Action 42916 (anneau, rayon extérieur 10) ; nom non repris |
| Earthquake | Tremblement de terre | Action 42911 (cercle de rayon 10) ; nom non repris |
| Low Blow, Leg Sweep | Coup bas, Fauchage de jambe | Action 7540, 7863 |

Écarts entre le français et l'anglais `[O]` : le troisième boss n'a pas le même nom (*Valia Pira* en anglais, Obélisk en français). La fiche suit le français. Aucun objectif n'est masqué par « ??? ».

Masquage. Le titre n'est pas masqué : les notes officielles 7.2 l'écrivent en clair à côté d'une quête et de missions masquées, la base l'affichait déjà, et il ne dit rien de l'histoire pour qui ne la connaît pas. Le gargant est un monstre ordinaire : en clair. Les deux autres noms sont masqués par prudence : ce sont des indices sur la nature du lieu.

Lecture des feuilles : `CastType` 2 = cercle, 8 = charge, 10 = anneau, 11 = croix, 12 = rectangle, 13 = cône ; `EffectRange` = rayon ou longueur ; `XAxisModifier` = largeur.

Cartes `[O]` (XIVAPI Map 995 à 999), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères à icône, en % : `x6d7/01` (61.9, 65.4) et (37.6, 35.4) ; `x6d7/02` (36.5, 58.0) et (48.0, 48.0) ; `x6d7/03` (50.0, 56.4) ; `x6d7/05` (50.0, 41.9).

## immemorial-normal

Mission 1027 : niveau 100, niveau d'objet moyen 705 ou plus, 1 à 4 joueurs, 90 minutes `[O]` (XIVAPI ; notes 7.2). Une seule mission porte ce nom `[O]`.

- Plafond : niveau d'objet synchronisé à 760 depuis le patch 7.4 `[O]` (notes 7.4 ; `ItemLevelSync`).
- Donjon demandé par l'épopée, ouvert pendant une quête du patch 7.2 `[V]` (CGW, Thonky, Icy Veins, Gamer Escape ; Game8 donne le nom japonais d'une quête d'épopée). Gamer Escape le classe en « Side Quest » dans son introduction mais l'étiquette « Main Scenario Quest » : lapsus.
- Renforts (*Duty Support*), Adjuration (*Trust*) et mode exploration `[O]` (notes 7.2 ; DawnContent 33 pointe sur la mission).
- Depuis 7.4, en Renforts ou en Adjuration, un joueur mis K.O. par un boss reçoit à l'essai suivant « Volonté inébranlable », un degré par K.O. (5 au plus), chaque degré évitant un K.O. `[O]`.
- Mission aléatoire « donjons supérieurs » depuis 7.4 `[O]` ; elle demande 720 depuis 7.5 `[O]`.
- Équipement de niveau d'objet 725 `[O]` (Base de données d'Éorzéa).
- Trois boss `[O]` (objectifs du jeu).

Parcours :

- Trois parties `[O]` (objectifs), cinq cartes : 01 (première partie et premier boss), 02 (deuxième partie), 03 (deuxième boss, puis début de la troisième partie), 04 et 05 (étages suivants, dernier boss). Départ à l'ascenseur du sud : supposé, c'est le bout du chemin opposé au boss `[?]`.
- La salle du premier boss est dessinée à part, sans passage visible `[O]` (carte 01) ; le dernier segment du tracé, vers elle, est une supposition `[?]`. Le tracé est posé à l'œil.
- Première partie `[R]` (Gamer Escape) : le sablé lance un large cône vers un joueur au hasard et un cercle autour de lui ; la mouche cornue, un cercle sur un joueur au hasard ; le ver des sables, un grand cercle autour de lui (rayon 10 dans les données). Icy Veins ne juge menaçant aucun groupe.
- Deuxième partie : robot sphérique, anneau autour de lui `[V]` (Icy Veins, Gamer Escape ; données). « Collez-vous à lui » est la conséquence de l'anneau. Tatou : cercle sur un joueur au hasard `[R]` (Gamer Escape).
- Troisième partie : l'éventreur séculaire charge en ligne, puis frappe une large zone devant lui `[V]` (CGW, Icy Veins, Gamer Escape ; Game8 : il se déplace jusqu'à la porte, puis frappe devant lui), un demi-cercle `[V]` (CGW ; données). Il se retourne avant `[V]` (Icy Veins, Gamer Escape). On peut l'étourdir `[V]` (les quatre). Désaccord sur le moment `[?]` : pendant la seconde Course folle seulement, pas pendant le balayage (CGW) ; le balayage lui-même (Gamer Escape, Icy Veins ; Game8 va dans ce sens). La fiche conseille d'agir dès la charge et signale le désaccord. Grand cercle sur un joueur `[R]` (Gamer Escape ; Icy Veins : « grand cercle »).
- Icy Veins conseille d'enchaîner tous les groupes : non repris, le public du site joue tranquillement.

Salles `[V]` : repères de la carte, titres des répliques chez CGW dans le même ordre, centres donnés par BossMod (−248, 122 ; 0, −182 ; 0, −331), qui tombent sur les mêmes points.

- Premier boss : ronde, centre 37.7, 35.3, rayon 14,5 unités.
- Deuxième : carrée, centre 50, 56.4, côté 31 unités.
- Troisième : carrée, centre 50, 41.9, côté 35 unités, soit quatre rangées de dalles de 9 unités (largeur des tirs et des croix dans les données) `[?]` pour le nombre exact de dalles, déduit.

Commun : rater une mécanique laisse Vulnérabilité augmentée une minute, cumulable `[R]` (CGW).

Premier boss :

- Chant tonitruant : dégâts de groupe `[V]` (CGW, Thonky, Icy Veins, Gamer Escape).
- Son puissant : se tourne vers un joueur au hasard `[V]` (CGW, Gamer Escape), frappe devant lui `[V]` (les cinq), sur la moitié de la salle `[V]` (CGW, Gamer Escape, Game8), zone dessinée tard `[R]` (CGW).
- Embûche profonde : sort de la salle, en fait le tour, puis charge en ligne depuis l'endroit où il s'arrête `[V]` (les cinq) ; chute de sable qui le cache `[V]` (CGW, Thonky, Icy Veins, Gamer Escape) ; tuyaux `[V]` (Thonky, Gamer Escape ; Icy Veins : un poteau).
- Série : Chant avec deux grands cercles à l'opposé l'un de l'autre, Son puissant, puis trois cercles au sol et un cercle sur chaque joueur `[V]` (CGW, Gamer Escape, Game8 ; Thonky sans les nombres).
- Chant de la terre : dégâts de groupe `[R]` (Gamer Escape), deux vagues de boules `[V]` (CGW, Icy Veins, Gamer Escape, Game8), sept puis six `[R]` (CGW). Thonky ne décrit deux vagues que plus tard dans le combat. La seconde vague apparaît avant l'éclatement de la première `[R]` (Gamer Escape). Le boss charge pendant ce temps `[V]` (CGW, Thonky, Game8), puis Son puissant `[V]` (CGW, Gamer Escape, Game8), depuis le bord `[R]` (Gamer Escape), puis de nouveau un cercle sur chaque joueur `[V]` (CGW, Gamer Escape ; Game8 en général).
- Mandibules piégeantes : gros coup sur le tank `[V]`, en fin de série `[V]` (CGW, Gamer Escape).

Deuxième boss :

- Foudre du destin : dégâts de groupe `[V]`. Taillade foudroyante : gros coup sur le tank `[V]` (CGW, Thonky, Icy Veins, Gamer Escape).
- Section illusoire : seule la dernière image frappe `[V]` (les cinq), sur une moitié de salle depuis sa place `[V]` (CGW, Icy Veins, Game8), du côté qui brille `[V]` (CGW, Icy Veins, Game8) ; images reliées `[V]` (CGW, Thonky). Six images en hexagone, puis huit en désordre plus tard `[R]` (CGW ; Gamer Escape : « un dessin un peu plus compliqué »). Deux fois de suite au début `[V]` (Thonky, Gamer Escape).
- Frappe de soutien : quatre appareils par paires, un quart de salle sûr `[V]` (CGW, Gamer Escape ; Game8 : quatre appareils). Onde tranchante : un cône par joueur `[V]` (les cinq), depuis le boss et en même temps `[V]` (Gamer Escape, Game8 ; en même temps : CGW, Thonky) ; les cônes partent un peu après les lignes `[R]` (CGW).
- Étincelle survoltée pendant la série de huit images : un cercle par joueur `[V]` (CGW, Thonky, Gamer Escape).
- Les notes 7.2 signalent un défaut connu : indications de certaines actions du deuxième boss affichées de façon incomplète `[O]`. Aucune note lue n'annonce la correction `[?]` : la fiche n'en dit rien.

Troisième boss :

- Reste au centre et pivote `[R]` (CGW). Sphère monolithique : dégâts de groupe `[V]`.
- Ordre de démarrage : des sphères roses, des cubes qui suivent un chemin, explosion en croix au contact `[V]` (les cinq) ; deux sphères la première fois `[V]` (CGW, Gamer Escape). Zone non annoncée `[R]` (CGW). Explosions l'une après l'autre `[V]` (CGW, Gamer Escape). Couleur des sphères : magenta, rose ou rouge selon le guide ; la fiche dit « rose ».
- Tourelles : lignes `[V]` (les cinq) ; deux s'allument `[V]` (CGW, Thonky, Gamer Escape, Game8) ; quatre en tout, à l'est `[R]` (CGW). Message à l'écran `[R]` (CGW).
- Étincelle monolithique : cônes au sol et un par joueur, qui s'élargissent `[V]` (les cinq) ; cinq au sol `[R]` (Gamer Escape). Un grand espace et deux petits `[R]` (Game8). Angle de départ 20° d'après le nom de la zone affichée (`x6d7_fan02de`) `[?]`, angle final 50° d'après BossMod `[R]`, incompatible avec neuf cônes sans recouvrement : la fiche ne donne aucun angle.
- Neutralisation frontale : frappe devant lui et un cercle par joueur `[V]` (les cinq), sur la moitié de la salle `[V]` (CGW, Gamer Escape, Game8 ; données).
- Transposition écarlate : une sphère change de place, une flèche ou un lien montre où `[V]` (CGW, Thonky, Gamer Escape, Game8). Elle explose toujours la première à la deuxième série `[R]` (CGW).
- Rayon monolithique : ligne à partager `[V]` (CGW, Thonky, Icy Veins, Gamer Escape). Joueur visé : au hasard (Thonky, Gamer Escape), le soigneur (Icy Veins) `[?]`. Tank en tête `[R]` (Gamer Escape).
- Troisième série : trois sphères, dont une déplacée, et les tourelles `[V]` (CGW, Gamer Escape ; Thonky, Game8). Ordre : première sphère, tourelles, sphère déplacée, troisième sphère `[R]` (CGW).

Limites :

- Les schémas sont indicatifs `[?]` : tailles issues des données, places et orientations données en exemple. La place des cônes de l'Étincelle monolithique est déduite de la description de Game8.
- Les conseils « soignez », « protégez-vous » ne font qu'expliquer ce que les guides disent des dégâts.
