# Sources — fiche d'instance : donjon de niveau 85 d'Endwalker

Compilé le 2027-01-01, état du jeu : patch 7.58. Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 6.0 (décembre 2021) `[R]` (Console Games Wiki ; guides datés de décembre 2021). Les notes officielles françaises de 6.0 à 7.58 ne citent son nom que deux fois : liste des Renforts (6.1) et expérience en Adjuration (6.58). Aucune ne cite ses boss. Aucun changement des attaques n'y est donc annoncé ; ce silence n'est pas une confirmation.
**SPOILER** : la section « donjon-85-noms-spoiler » contient des noms qui dévoilent l'histoire d'Endwalker. Ce fichier ne raconte ni l'intrigue ni les scènes. Les descriptions, objectifs et répliques racontent l'histoire : lus, non repris.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/dadcd891cc1/ | 2027-01-01 | « Version : mise à jour 7.58 » | Boss, récompenses, synchronisation |
| Lodestone FR — notes de la mise à jour 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2027-01-01 | 6.1 | Officiel : liste des donjons des Renforts |
| Lodestone FR — notes de la mise à jour 6.58 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/b672ee1f1af71023e9319e6c05b2e5bc925cef03/ | 2027-01-01 | 6.58 | Officiel : plus d'expérience pour les personnages de l'Adjuration dans ce donjon |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : effet « Volonté inébranlable » |
| Lodestone FR — les autres notes de 6.0 à 7.58 | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 6.0 à 7.58 | Cherchées pour le nom du donjon et des boss : rien d'autre |
| CGW — la mission | https://ffxiv.consolegameswiki.com/wiki/Vanaspati (texte brut, `action=raw`) | 2027-01-01 | 6.0 | Le plus détaillé : attaques, ordre des météores |
| Thonky — Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/vanaspati | 2027-01-01 | 6.0, non daté | Attaques des trois boss |
| Icy Veins — Full Dungeon Guide et Quick Tips | https://www.icy-veins.com/ffxiv/vanaspati-full-dungeon-guide , https://icy-veins.com/ffxiv/vanaspati-quick-dungeon-tips-and-guide | 2027-01-01 | 6.0, 10 décembre 2021 | Attaques, ennemis du chemin, conseils par rôle |
| Prima Games — guide du donjon | https://primagames.com/gaming/final-fantasy-xiv-endwalker-vanaspati-guide | 2027-01-01 | 6.0, non daté | Attaques, conseils de placement |
| Gamer Guides — accès et trois boss | https://www.gamerguides.com/final-fantasy-xiv-endwalker/guide/dungeons/vanaspati , `…/terminus-snatcher-boss-vanaspati`, `…/terminus-wrecker-boss-vanaspati`, `…/svarbhanu-boss-vanaspati` | 2027-01-01 | 6.0, non daté | Le seul à décrire le chemin ; ordre des attaques, conseils par rôle |
| BossMod Reborn — module D03Vanaspati | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Endwalker/Dungeon/D03Vanaspati | 2027-01-01 | branche principale | Code d'un outil tiers, lu pour les seules mesures : tailles de salle, emplacements, recul, ordre des météores |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, ParamGrow, DawnContent, TerritoryType, Map, MapMarker, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | 7.58 | Noms officiels, objectifs, tailles et durées des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/m5d3/01 et `/02` | 2027-01-01 | 7.58 | Les deux cartes, 2048 × 2048 |

Lu et écarté : Dexerto (texte très proche de CGW : non compté), Game & Guide (compilation d'autres guides), Gamepur (accès seulement). Illisibles : Fanbyte (403), PC Invasion et guidestrats (404). Vidéo liée par CGW non regardée. Indépendance : CGW, Thonky, Icy Veins, Prima Games et Gamer Guides (« les cinq ») ont des textes rédigés séparément ; leur accord vaut recoupement.

## donjon-85-noms-spoiler

**SPOILER.** Noms officiels lus dans XIVAPI v2 `[O]`. « Non repris » : absent de la fiche et de la note, parce que le nom est un indice sur l'histoire ou répète un nom masqué.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Vanaspati | Vanaspati | ContentFinderCondition 789 ; masqué |
| Skies Aflame | Un ciel en proie aux flammes | Quest 69945 (PNJ : Tataru, Vieille Sharlayan) ; non repris |
| Arrive in, clear Trnakiya | Atteindre, franchir la clairière de Vanaspati | InstanceContentTextData 30200, 30201 (objectifs 1 et 2) ; non repris |
| Arrive in, clear Insight | Atteindre, franchir la résidence du doyen | 30202, 30203 (objectifs 3 et 4) ; non repris |
| Arrive in Devatagara | Atteindre le temple de Devata | 30204 (objectif 5) ; non repris |
| Clear Devatagara | Vaincre Svarbhanu | 30205 (objectif 6) ; non repris |
| Terminus snatcher | pillard de l'apocalypse | BNpcName 10717 ; masqué |
| Terminus wrecker | destructeur de l'apocalypse | BNpcName 10718 ; masqué |
| Svarbhanu | Svarbhanu | BNpcName 10719 ; masqué |
| Mouth Off | Parole d'argent | Action 25137 (3 s) |
| Vitriol | Silence d'or | Action 25138 (cercle de rayon 13, 9 s) ; l'explosion des bouches |
| What Is Right | Main droite purulente | Action 25139 (rayon 20, 8 s) |
| What Is Left | Main gauche purulente | Action 25140 (rayon 20, 8 s) |
| Last Gasp | Supplication | Action 25141 (une cible, 5 s) ; non repris |
| Wallow | Sanglot | Action 25142 (cercle de rayon 6, 5 s) ; non repris |
| Lost Hope | Cri hébété | Action 25143 (rayon 20, 4 s) ; non repris |
| Note of Despair | Cri de désespoir | Action 25144 (rayon 40, 5 s) ; non repris |
| Unholy Water | Torture aqueuse | Action 27852 (3 s) |
| Aether Siphon | Absorption élémentaire | Action 25145, 25146 (3 s) |
| Aether Spray | Déjection élémentaire | Action 25147, 25148 (rayon 30, 7 s) |
| Meaningless Destruction | Chagrin enragé | Action 25153 (rayon 100, 5 s) ; non repris |
| Poison Heart | Décharge toxique | Action 25151, 27851 (cercle de rayon 6, 5 s) |
| Total Wreck | Destruction aveugle | Action 25154 (une cible, 5 s) ; non repris |
| Flames of Decay | Désespoir brûlant | Action 25170 (rayon 40, 5 s) ; non repris |
| Aetherial Disruption | Désolation terrestre | Action 25160 (7 s) |
| Chaotic Pulse | Revivification terrestre | Action 27489 ; les bandes de couleur, non nommé |
| Chaotic Undercurrent | Turbulence terrestre | Action 25162, 25163 (longueur 40, largeur 10) ; non nommé |
| Crumbling Sky | Appel des météores | Action 25166 (3 s) ; donné en français seulement |
| Cosmic Kiss | Impact | Action 25167 (cercle de rayon 6, 3 s), 25168 (sur les joueurs, rayon 6, 8 s), 25169 (recul, 6 s), 25374 (sans nom, longueur 50, largeur 10) ; non nommé |
| Gnashing of Teeth | Grignotement | Action 25171 (une cible, 5 s) |
| Esuna, Arm's Length, Surecast | Guérison, Portée de bras, Stoïcisme | Action 7568, 7548, 7559 |

Écart entre le français et l'anglais `[O]` : le dernier objectif français nomme le boss, l'anglais nomme le lieu. Les deux premiers boss ne sont nommés dans aucun objectif ; leurs noms viennent de la Base de données d'Éorzéa et de BNpcName. Aucun n'est remplacé par « ??? ».

Masquage : les noms des deux premiers boss et de la quête sont des indices directs sur l'histoire. Le titre et le dernier boss sont des noms propres qui disent peu par eux-mêmes ; masqués par prudence (« au moindre doute, on masque »).

Cartes `[O]` (XIVAPI Map 739, 740), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères à icône (60442) des salles de boss : (40.7, 59.0) et (48.6, 16.2) sur `m5d3/01`, (49.3, 27.1) sur `m5d3/02`.

## donjon-85-normal

Mission 789 : niveau 85, niveau d'objet 510 au moins, 1 à 4 joueurs, 90 minutes `[O]` (XIVAPI ; durée : CGW aussi).

- Synchronisation au niveau 86 `[O]` (`ClassJobLevelSync` 86 ; Base de données d'Éorzéa). Pas de plafond propre (`ItemLevelSync` 0) : le plafond est celui du niveau 86, soit 539 `[O]` (`ParamGrow` 86).
- Donjon demandé par l'épopée, au niveau 85 `[V]` (CGW, Icy Veins, Gamepur ; genre de journal de la quête).
- Renforts (*Duty Support*) `[O]` (notes 6.1 ; DawnContent 14 pointe sur la mission 789). Adjuration (*Trust*) `[O]` (notes 6.58) ; aussi CGW. Mode exploration `[O]` (`AllowExplorerMode`).
- En Renforts ou en Adjuration, un K.O. contre un boss donne à l'essai suivant « Volonté inébranlable », qui évite un K.O. par degré, jusqu'à cinq `[O]` (notes 7.4).
- Mission aléatoire « gain de niveaux » `[O]` (XIVAPI, `LevelingRoulette`).
- Récompenses : équipement de niveau d'objet 536 `[O]` (Base de données d'Éorzéa) ; aussi CGW, Icy Veins.
- Trois boss `[O]` (Base de données d'Éorzéa).

Parcours :

- Trois parties, un seul chemin, un boss au bout de chacune `[O]` (cartes, objectifs). Deux cartes : les deux premiers boss sur la première, le dernier sur la seconde `[O]`. Passage barré jusqu'à la défaite des groupes `[R]` (Gamer Guides). Supposé `[?]` : le point de départ, au bout du sud de la première carte.
- D'autres ennemis arrivent pendant un combat : dans la première partie, et juste avant le dernier boss `[R]` (Gamer Guides).
- Deux ennemis de la deuxième partie ont une attaque en éventail et une en ligne `[R]` (Icy Veins).
- Les ennemis frappent plus fort que dans les donjons d'avant `[R]` (Icy Veins, qui les juge sinon sans danger). Deux groupes à la fois éprouvent le soigneur `[R]` (Gamer Guides). Avancer au rythme du groupe, attaques de zone pour les DPS `[R]` (Icy Veins).

Salles : repères à icône de chaque carte, dans l'ordre des objectifs `[O]` ; centres et tailles confirmés par BossMod `[R]` : rayon de 19,5 unités pour la première ; 24,5 puis 20 pour la deuxième ; carré de 49 unités de côté puis 40 pour la dernière.

Premier boss :

- Dégâts sur tous `[V]` (les cinq), en ouverture `[R]` (Gamer Guides).
- Bouches (Actions 25137, 25138) : cinq, dont deux fermées et sûres `[V]` (CGW, Gamer Guides ; Prima Games : cinq ; Thonky et Icy Veins sans le nombre). Écart : Game & Guide, d'après Fanbyte, dit six ; non repris. Au bord de la salle, sûr aussi derrière une bouche fermée `[R]` (CGW).
- Une mécanique ratée fait subir plus de dégâts pendant deux minutes `[V]` (CGW ; Gamer Guides sans la durée).
- Bras levé (Actions 25139, 25140) : la moitié de la salle de ce côté, gauche ou droite du boss `[V]` (les cinq ; Icy Veins ne parle pas du bras). Au centre `[R]` (Prima Games). Avec les bouches ou avec un cercle sur chacun `[V]` (CGW, Thonky, Gamer Guides, Icy Veins). Les deux à la fois peuvent tuer `[R]` (Prima Games).
- Curseur (Action 25143), juste avant des bouches `[V]` (les cinq ; Icy Veins ne dit pas avant quoi). Toujours, une fois passée la première attaque aux cercles sur chacun `[R]` (Gamer Guides).
- Coup sur le tank `[V]` (les cinq).

Deuxième boss :

- Dégâts sur tous en ouverture, et anneau de feu au même moment `[V]` (Gamer Guides, BossMod ; CGW : une dizaine de secondes après le début ; Icy Veins : l'anneau). Brûlure de 30 secondes `[R]` (CGW) ; le feu tue `[R]` (Gamer Guides). La fiche dit : brûle longtemps et peut tuer.
- Six bulles `[V]` (CGW, Prima Games, Gamer Guides), à distance égale `[R]` (Gamer Guides). Elles immobilisent `[V]` (les cinq), huit secondes `[R]` (Prima Games), protègent du feu et fragilisent à l'eau `[V]` (CGW, Thonky, Prima Games, Gamer Guides).
- Le boss avale du feu ou de l'eau `[V]` (CGW, Prima Games, Gamer Guides), pris hors de la salle `[V]` (CGW, Gamer Guides). Première fois au hasard `[R]` (CGW), puis en alternance `[V]` (CGW, Gamer Guides).
- Feu : entrer dans une bulle `[V]` (les cinq), une par joueur `[V]` (CGW, Thonky, Gamer Guides). Sinon lourds dégâts et brûlure que Guérison ne retire pas `[V]` (Icy Veins, Prima Games).
- Eau : recul depuis le centre, à finir entre les bulles et dans la salle `[V]` (les cinq ; CGW ne parle que du bord). Actions contre le recul `[V]` (CGW, Thonky, Icy Veins). Recul de 13 unités `[R]` (BossMod) : parti à plus de 7 unités du centre, on finit dans le feu.
- Marque à partager `[V]` (les cinq). Coup sur le tank `[V]` (les cinq).

Dernier boss :

- Dégâts sur tous `[V]` (les cinq), en ouverture `[R]` (Gamer Guides). Bord dangereux, saignement `[V]` (CGW : une dizaine de secondes après le début ; Prima Games, Gamer Guides). Boss au centre `[R]` (Gamer Guides).
- Quatre bandes, deux couleurs ; l'écran montre celle qui explose `[V]` (les cinq). Écart : Thonky dit « triangles blancs », les autres bleus. Largeur 10 `[O]` (Actions 25162, 25163). Bandes d'ouest en est `[V]` (Prima Games, BossMod). Quatre dessins possibles `[R]` (BossMod).
- Un cercle sur chacun la deuxième fois, un recul depuis le centre la suivante `[V]` (Gamer Guides pour l'ordre ; CGW, Icy Veins, Prima Games et Thonky pour les deux formes). Les bandes explosent un peu avant les cercles `[R]` (Prima Games ; durées des Actions : 7 s et 8 s). Recul de 13 unités `[R]` (BossMod) : si les deux bandes du milieu sont sûres, un départ vers le nord ou le sud finit sur une bande qui explose, d'où le conseil de se décaler vers l'est ou l'ouest `[?]` (calcul d'après ces mesures, aucun guide ne l'écrit ; la fiche le dit et étiquette `?` les deux phases concernées).
- Météores : le boss quitte la salle, trois météores par vague, trois vagues, une bande sûre à chaque fois `[V]` (les cinq, sauf Thonky et Icy Veins pour le nombre de vagues). Cercles au sol en même temps `[V]` (les cinq). Être touché repousse et augmente les dégâts subis `[V]` (CGW, Gamer Guides).
- Côté est `[V]` (CGW ; BossMod). Écart : Icy Veins dit le nord, Thonky aussi ; non repris, les bandes vont d'ouest en est et les météores les suivent.
- Ordre des bandes sûres : une du milieu, l'autre du milieu, puis celle du bord voisine de la première `[V]` (CGW ; BossMod donne les deux mêmes suites).
- Après les météores, recul et cercles toujours ensemble `[V]` (CGW, Gamer Guides ; Prima Games). Une erreur coûte souvent plus de la moitié des points de vie `[R]` (Prima Games).
- Coup sur le tank `[V]` (les cinq).

Consignes par rôle : les guides distinguent peu les rôles. « Soignez » et « protégez-vous » ne font qu'expliquer ce qu'ils disent des dégâts.

Limites :

- Un seul trajet par fiche : la seconde carte (dernière partie) n'est pas tracée.
- Schémas indicatifs `[?]` : places des bouches et des bulles, côté du bras levé, couleurs des bandes, places des joueurs.
- Le nom français de l'effet du curseur n'est pas donné : deux effets du jeu portent le même nom anglais et la même description (Status 1422, 2936).
