# Sources — fiche d'instance : donjon de niveau 90 du patch 6.2

Compilé le 2027-01-01, état du jeu : patch 7.58. Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 6.2 (août 2022) `[O]`. Les notes officielles de 6.21 à 7.58 ne citent aucun changement de ses combats, ce qui n'est pas une confirmation ; la 6.4 l'ajoute à une mission aléatoire.
**SPOILER** : la section « donjon-90-62-noms-spoiler » contient des noms qui dévoilent l'histoire d'Endwalker. Ce fichier ne raconte ni l'intrigue ni les scènes. Les descriptions et les répliques du Console Games Wiki racontent l'histoire : lues, non reprises.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2027-01-01 | 6.2 | Officiel : ajout, quête d'accès, Renforts et Adjuration |
| Lodestone FR — notes de la mise à jour 6.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a25b89e87ce747f28fc45353fcb26b8e56333a86/ | 2027-01-01 | 6.4 | Officiel : ajouté à la mission aléatoire des donjons de niveau 90 |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : effet « Volonté inébranlable » en Renforts et Adjuration |
| Lodestone FR — les autres notes de 6.21 à 7.58 | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 6.21 à 7.58 | Cherchées pour le nom du donjon et des boss : rien sur les combats |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/d75f0e7733b/ | 2027-01-01 | « Version : mise à jour 7.58 » | Boss, niveaux d'objet, durée, récompenses |
| CGW — la mission et les trois boss | https://ffxiv.consolegameswiki.com/wiki/The_Fell_Court_of_Troia_(Duty) (texte brut, `action=raw`), `…/Evil_Dreamer`, `…/Beatrice`, `…/Scarmiglione` | 2027-01-01 | 6.2 | Le plus détaillé : attaques, objectifs, coffres |
| Thonky — Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-fell-court-of-troia | 2027-01-01 | 6.2, non daté | Attaques des trois boss |
| Icy Veins — Full Dungeon Guide | https://www.icy-veins.com/ffxiv/the-fell-court-of-troia-full-dungeon-guide | 2027-01-01 | 6.2, 24 août 2022 | Attaques, ennemis du chemin. Écrit 560 pour le niveau d'objet minimum : faux, le jeu dit 575 |
| Gfinity — boss guide | https://www.gfinityesports.com/article/ffxiv-fell-court-troia-boss-guide | 2027-01-01 | 6.2, 23 août 2022 | Ordre des attaques, conseils de placement |
| Game8 — トロイアコートの攻略方法 | https://game8.jp/ff14/477938 | 2027-01-01 | 6.2, mis à jour le 21 novembre 2025 | En japonais : trois boss, conseils de placement |
| BossMod Reborn — module D10FellCourtOfTroia | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Endwalker/Dungeon/D10FellCourtOfTroia | 2027-01-01 | branche principale | Code d'un outil tiers, lu pour les seules mesures : tailles de salle, emplacements |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, ParamGrow, TerritoryType, Map, MapMarker, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | 7.58 | Noms officiels, objectifs, tailles et durées des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/z5d1/01 , `/02` et `/03` | 2027-01-01 | 7.58 | Les trois cartes, 2048 × 2048 |

Non lus : Twinfinite, Pro Game Guides, Dot Esports et Fanbyte (refus 403). Deux copies de ces guides, sur des sites miroirs, ont été vues et écartées. Vidéo liée par CGW non regardée. Indépendance : CGW, Thonky, Icy Veins, Gfinity et Game8 ont des textes rédigés séparément ; leur accord vaut recoupement.

## donjon-90-62-noms-spoiler

**SPOILER.** Noms officiels lus dans XIVAPI v2 `[O]`. « Non repris » : absent de la fiche et de la note, parce que le nom est un indice sur l'histoire ou répète un nom masqué.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Fell Court of Troia | Le Château de Troïa | ContentFinderCondition 869 ; masqué |
| In Search of Azdaja | Recherche Azdaja désespérément | Quest 70128 (PNJ : Varshahn, Radz-at-Han) ; non repris |
| Arrive in Penitence | Atteindre la salle des admonestations | InstanceContentTextData 33900 (objectif 1) ; non repris |
| Clear Penitence | Franchir la salle des admonestations | 33901 (objectif 2) ; non repris |
| Arrive at the Seat of the Foremost | Atteindre la salle des primiciers | 33902 (objectif 3) ; non repris |
| Clear the Seat of the Foremost | Franchir la salle des primiciers | 33903 (objectif 4) ; non repris |
| Arrive in the Garden of Epopts | Atteindre l'Enclos des sœurs | 33904 (objectif 5) ; non repris |
| Defeat Scarmiglione | Vaincre Scarmiglione | 33905 (objectif 6) ; non repris |
| evil dreamer | rêveur maudit | BNpcName 11382, 11383 ; masqué |
| Beatrice | Béatrice | BNpcName 11384 ; masqué |
| Scarmiglione | Scarmiglione | BNpcName 11372 ; masqué |
| Necroserf | serviteur de Scarmiglione | BNpcName 11373 ; la fiche dit « les serviteurs » |
| Troian equerry, Troian steward | écuyer, intendant « de Troïa » | BNpcName 11366, 11368 ; la fiche dit « des ennemis », « un ennemi » |
| Parties | Quatrième donjon, Château de Troïa, Promenade de l'Hydromancie | Map 768, 769, 770 ; non repris |
| Dark Vision | Vision cauchemardesque | Action 29624 (longueur 40, largeur 5, 8 s), 29627 (longueur 41, 15 s) |
| Void Gravity | Gravité du néant | Action 29626, 30242 (cercle de rayon 6) ; non repris |
| Unite Mare | Cauchemar traumatique | Action 29628 (rayon 12, 10 s), 29621 et 29622 (rayon 6, 11 s) |
| Endless Nightmare | Cauchemar sans fin | Action 29630 (60 s) |
| Eye of Troia | Œil de Troïa | Action 29818 (rayon 40, 4 s) ; non repris, il contient le nom de la mission |
| Death Foreseen | Œil de la faucheuse | Action 29821 (regard, 5 s) |
| Beatific Scorn | Lueur mystique | Action 29811 (4 s), 29817 (cercle de rayon 9, 10 s) |
| Hush | Mise sous silence | Action 29824 (une cible, 5 s) |
| Voidshaker | Secousse du néant | Action 29822 (cône de 120°, rayon 20, 5 s) ; non repris |
| Void Nail | Clou du néant | Action 29823 (cercle de rayon 6, 5 s) ; non repris |
| Toric Void | Tore du néant | Action 29829, 31207 (anneau, intérieur 10, extérieur 20) ; non repris |
| Antipressure | Pression du néant | Action 31208 (cercle de rayon 6, 7 s) ; donné en anglais seulement |
| Cursed Echo | Écho maudit | Action 30257 (rayon 40, 4 s) |
| Rotten Rampage | Ravage putride | Action 30231 (8 s), 30232 et 30233 (cercles de rayon 6) |
| Blighted Bedevilment, Vacuum Wave | Pirouette nécrophage, Vague de vide | Action 30235 (cercle de rayon 9, 4,9 s), 30236 (rayon 40) |
| Blighted Bladework | Lacération nécrophage | Action 30259 (10 s), 30260 (cercle de rayon 25) |
| Blighted Sweep | Balayage nécrophage | Action 30261 (demi-cercle de rayon 40, 7 s) |
| Firedamp | Vapeur de feu | Action 30262 (5 s), 30263 (cercle de rayon 5) |
| Creeping Decay | Déclin rampant | Action 30240 (4 s) |
| Nox | Nox | Action 30241 (cercle de rayon 10, 5 s) ; non nommé dans la fiche |
| Void Vortex | Vortex du néant | Action 30243, 30254 (cercle de rayon 6, 5 s) ; non repris |
| Corruptor's Pitch | Bourbier corrupteur | Action 30245, 30250 (rayon 60) |
| Swoop | Piqué vif | Action 30221 (cercle de rayon 6, 3 s) |
| Karma | Souffrance | Action 30219 (cône de 90°, rayon 30, 5 s) |
| Doom | Glas | Status 3364 (peut être retiré) |
| Brain Rot | Malédiction nécromantique | Status 3282 (trois degrés au plus, transforme en zombi au troisième) |
| Zombification | Zombification | Status 371 et 2305 (« obéissant à l'ennemi ») |
| Toxicosis, Bleeding | Poison violent, Saignement | Status, plusieurs lignes du même nom |
| Esuna, Arm's Length, Surecast | Guérison, Portée de bras, Stoïcisme | Action 7568, 7548, 7559 |

Écarts entre le français et l'anglais `[O]` : aucun sur les noms. Les deux premiers boss ne sont nommés dans aucun objectif ; leurs noms viennent de la Base de données d'Éorzéa et de BNpcName. Aucun n'est remplacé par « ??? ».

Masquage : la base marque le titre `SPOILER`. Les noms des deux derniers boss sont des indices sur l'histoire ; celui du premier est masqué par prudence.

Cartes `[O]` (XIVAPI Map 768, 769, 770), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères à icône (60442) : (59.1, 41.2) sur `z5d1/01`, (63.9, 29.1) sur `z5d1/02`, (49.3, 31.7) sur `z5d1/03`.

## donjon-90-62-normal

Mission 869 : niveau 90, niveau d'objet 575 au moins, 1 à 4 joueurs, 90 minutes `[O]` (XIVAPI ; Base de données d'Éorzéa).

- Plafond d'équipement : 630 `[O]` (`ItemLevelSync` 630 ; Base de données d'Éorzéa).
- Donjon demandé par l'épopée, pendant les quêtes du 6.2 `[V]` (notes 6.2, qui nomment la quête ; CGW, Thonky, Icy Veins, Gfinity, Game8).
- Renforts (*Duty Support*), Adjuration (*Trust*) `[O]` (notes 6.2 ; DawnContent 20 pointe sur la mission 869). Mode exploration `[O]` (`AllowExplorerMode`).
- En Renforts ou en Adjuration, un K.O. contre un boss donne à l'essai suivant « Volonté inébranlable », qui évite un K.O. par degré, jusqu'à cinq `[O]` (notes 7.4).
- Mission aléatoire « donjons avancés » `[O]` (XIVAPI, `HighLevelRoulette` ; ajout dans les notes 6.4).
- Récompenses : équipement de niveau d'objet 595 `[O]` (Base de données d'Éorzéa) ; aussi CGW, Icy Veins, Game8.
- Trois boss `[O]` (Base de données d'Éorzéa).

Parcours :

- Trois parties, trois cartes, un seul chemin, un boss par carte `[O]` (cartes, objectifs). Supposé `[?]` : le point de départ de la première, au bout de l'ouest ; l'autre bout mène à la deuxième partie.
- Troisième partie : Piqué vif (*Swoop*), un écuyer saute à certains points du couloir `[R]` (Icy Veins ; données). Souffrance (*Karma*), intendant : long cône, à ne pas combattre contre un mur `[R]` (Icy Veins ; données).
- Une zone touchée fait peu de dégâts, plusieurs peuvent tuer `[R]` (Icy Veins, pour la troisième partie). Deuxième partie : ennemis larges, à bien placer pour les attaques de zone `[R]` (Icy Veins).
- Cônes et cercles des autres ennemis (Action 30212 à 30223, 29712, 29713) : non détaillés dans la fiche.

Salles : repères à icône de chaque carte, dans l'ordre des objectifs `[O]` ; centres et tailles confirmés par BossMod `[R]` : rayon 19,5, 19,5 et 20 unités.

Premier boss :

- Des vagues de têtes faibles, à regrouper et à frapper en zone `[V]` (CGW, Thonky, Icy Veins, Gfinity, Game8).
- Vision cauchemardesque (*Dark Vision*) : lignes tirées depuis le bord, puis les têtes rejoignent le combat `[V]` (les cinq ; Gfinity donne par erreur à ces lignes le nom des cercles).
- Cercles sur chaque joueur, à écarter `[V]` (les cinq), pendant que des têtes tirent depuis tout le tour `[R]` (Gfinity ; Thonky décrit les deux sans les relier). Places sûres vers le bord `[R]` (Gfinity).
- Cauchemar traumatique (*Unite Mare*) : toute la salle est couverte, tuer une tête crée l'abri `[V]` (les cinq). En même temps, des têtes alignées sur un bord : choisir une tête hors de leurs lignes `[V]` (Thonky, Icy Veins, Gfinity, Game8). Sept têtes `[R]` (Game8).
- Cauchemar sans fin (*Endless Nightmare*) : tête géante à tuer avant la fin, sinon tout le groupe meurt `[V]` (CGW, Gfinity ; Thonky et Game8 : à tuer avant la fin). Une minute `[O]` (Action 29630).
- Petites têtes impossibles à viser `[V]` (CGW, Thonky, Icy Veins) ; celle qui est reliée grossit, son cercle aussi `[V]` (les cinq). Une seule reliée pour Icy Veins, une ou plusieurs pour CGW et Thonky. Trois têtes `[V]` (Thonky, Icy Veins). Se placer près d'une tête sans lien `[R]` (Game8). Rayon agrandi de 18 unités `[R]` (BossMod ; la feuille Action donne 6, avant agrandissement).

Deuxième boss :

- Coup de groupe `[V]` (CGW, Gfinity, Game8), puis anneau d'yeux qui se referme sur le boss : se détourner `[V]` (les cinq), sinon Glas `[V]` (CGW, Icy Veins, Gfinity, Game8). Guérison retire Glas `[V]` (CGW, Gfinity, Game8 ; Status 3364). L'anneau lui-même ne fait rien `[R]` (Gfinity).
- Lueur mystique (*Beatific Scorn*) : quatre traits `[V]` (Thonky, Gfinity), cercles qui explosent dans l'ordre du tracé, aller du dernier au premier `[V]` (Thonky, Icy Veins, Game8 ; Gfinity : se tenir près du premier puis y entrer). Marques qui passent du violet à l'orange avant d'exploser `[R]` (CGW) : non repris. Marge à garder `[V]` (Thonky, Game8).
- Cône et cercle sur chacun `[V]` (les cinq). Écart : devant le boss pour CGW, Icy Veins et Game8, vers un joueur au hasard pour Thonky ; Gfinity parle d'un quart de la salle, les données donnent 120°. La fiche dit « devant lui ».
- Mise sous silence (*Hush*) : gros coup sur le tank `[V]` (les cinq). Sa place par rapport au cône varie d'un guide à l'autre : la fiche écrit « vers le même moment ».
- Second passage des anneaux : deux, puis deux autres aux places restées vides `[V]` (CGW, Gfinity, Game8). Pourtour frappé `[V]` (les cinq), deux fois `[V]` (Thonky, Game8). Quart de tour entre les deux : déduit des places données par CGW (nord et sud, puis est et ouest, ou l'inverse) ; Gfinity écrit 45 degrés. Cercle sur chacun juste après `[V]` (Thonky, Gfinity, Game8).
- Coup à partager `[V]` (CGW, Thonky, Gfinity, Game8) sur un joueur au hasard `[V]` (CGW, Thonky), au centre, pendant le second tracé des traits `[R]` (Gfinity). Thonky l'appelle par erreur du nom des traits. Puis les attaques se répètent `[R]` (Gfinity).

Dernier boss :

- Écho maudit (*Cursed Echo*) : dégâts sur tous et Saignement `[V]` (les cinq), 11 secondes `[R]` (CGW), que Guérison ne retire pas `[R]` (Thonky). Poison autour de la salle `[V]` (CGW, Icy Veins, Gfinity, Game8) ; d'après BossMod, il n'apparaît qu'au premier Ravage putride `[R]`.
- Ravage putride (*Rotten Rampage*) : groupes de cercles l'un après l'autre, et un cercle sur chacun `[V]` (les cinq). Ordre : deux groupes, les joueurs, un groupe `[R]` (CGW). Trois degrés de Malédiction nécromantique : zombi `[V]` (CGW ; Status 3282 ; Icy Veins et Thonky : éviter le troisième). Les cercles détruisent les murets `[V]` (CGW, Icy Veins, Gfinity, Game8), y compris ceux des joueurs `[R]` (Game8).
- Pirouette nécrophage (*Blighted Bedevilment*) : recul, muret dans le dos `[V]` (les cinq). Viser le milieu du muret `[R]` (BossMod). Mort près du centre `[V]` (CGW, Thonky). Portée de bras et Stoïcisme sans effet `[R]` (Game8).
- Lacération nécrophage (*Blighted Bladework*) : très grand cercle au point visé, trait rouge `[V]` (les cinq ; rouge : Thonky, Game8). Vers le bord `[R]` (Gfinity). Balayage nécrophage (*Blighted Sweep*) : passer derrière `[V]` (CGW, Thonky, Gfinity ; Icy Veins et Game8 : devant le boss).
- Vapeur de feu (*Firedamp*) : gros coup sur le tank `[V]` (CGW, Thonky, Game8), avec un cercle `[V]` (Thonky ; Action 30263).
- Déclin rampant (*Creeping Decay*) : boss impossible à viser, jauge, serviteurs à tuer `[V]` (CGW, Thonky, Icy Veins, Gfinity, Game8). À la moitié des points de vie `[R]` (Gfinity). Huit serviteurs `[R]` (CGW). Grands cercles au centre ou autour, cercles sur chacun, coup à partager `[V]` (CGW, Thonky). Après l'anneau, les cercles sur chacun ; après le centre, le partage `[R]` (CGW) : la fiche ne précise pas.
- Bourbier corrupteur (*Corruptor's Pitch*) : suite de coups `[V]` (CGW, Gfinity, Game8) ; sept faibles et un dernier bien plus fort `[R]` (CGW) ; plus fort si la jauge est haute `[V]` (Thonky, Gfinity), mortel si elle est pleine `[V]` (CGW, Icy Veins). Puis le combat reprend `[V]` (Thonky, Gfinity).

Consignes par rôle : les guides distinguent peu les rôles. « Soignez » et « protégez-vous » ne font qu'expliquer ce qu'ils disent des dégâts.

Limites :

- Pas de schéma pour les quatre traits : aucune source n'en donne le tracé. Ni pour la première vague de lignes, ni pour les grands cercles du dernier boss.
- Schémas indicatifs `[?]` : disposition des têtes, bord d'où partent les lignes, direction du cône, côtés visés par les anneaux, murets encore debout, point visé par l'épée, place du boss. Les places des murets viennent de BossMod.
