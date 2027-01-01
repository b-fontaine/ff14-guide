# Sources — fiche d'instance : donjon de niveau 83 (Endwalker)

Compilé le 2027-01-01, état du jeu : patch 7.58. Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 6.0 (décembre 2021) `[R]` (Console Games Wiki ; guides de décembre 2021). Les notes officielles de 6.0 à 7.58 ne citent aucun changement des attaques ; elles citent les Renforts (6.1), l'expérience de l'Adjuration (6.58) et la correction d'un effet (7.45). Ce silence n'est pas une confirmation.
**SPOILER** : la section « donjon-83-noms-spoiler » contient des noms qui dévoilent l'histoire d'Endwalker. Ce fichier ne raconte ni l'intrigue ni les scènes. La description, les messages et les répliques racontent l'histoire : lus, non repris.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/3297718033f/ | 2027-01-01 | « Version : mise à jour 7.58 » | Récompenses ; premier boss |
| Lodestone FR — notes de la mise à jour 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2027-01-01 | 6.1 | Officiel : liste des donjons des Renforts |
| Lodestone FR — notes de la mise à jour 6.58 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/b672ee1f1af71023e9319e6c05b2e5bc925cef03/ | 2027-01-01 | 6.58 | Officiel : ce donjon est dans l'Adjuration, qui y donne plus d'expérience |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : effet « Volonté inébranlable » |
| Lodestone FR — notes de la mise à jour 7.45 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/7b8f9a263bb78cde1a1f3cd4ac388ad7d585ee8b/ | 2027-01-01 | 7.45 | Officiel : cet effet ne s'appliquait pas après certaines attaques dans ce donjon ; corrigé |
| Lodestone FR — les autres notes de 6.0 à 7.58 | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 6.0 à 7.58 | Cherchées pour le nom du donjon et des deux premiers boss : rien d'autre, sauf une carte à collectionner |
| CGW — la mission | https://ffxiv.consolegameswiki.com/wiki/The_Tower_of_Babil (texte brut, `action=raw`) | 2027-01-01 | 6.0 | Attaques, objectifs, coffres |
| Thonky — Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-tower-of-babil | 2027-01-01 | 6.0, non daté | Attaques des trois boss, le plus précis |
| Prima Games — Tower of Babil guide | https://primagames.com/gaming/endwalker-tower-of-babil-guide | 2027-01-01 | 6.0, non daté | Attaques, conseils de placement |
| Gamer Guides — accès et trois boss | https://www.gamerguides.com/final-fantasy-xiv-endwalker/guide/dungeons/the-tower-of-babil/how-to-unlock-tower-of-babil , `…/barnabas-boss-tower-of-babil`, `…/lugae-boss-tower-of-babil`, `…/anima-boss-tower-of-babil` | 2027-01-01 | 6.0, mis à jour le 12 janvier 2023 | Le seul à décrire le chemin ; conseils par rôle |
| Gamepur — dernier boss | https://gamepur.com/guides/how-to-beat-anima-in-the-tower-of-babil-in-final-fantasy-xiv | 2027-01-01 | 6.0, 4 décembre 2021 | Dernier boss seulement |
| Dexerto — guide du donjon | https://www.dexerto.com/final-fantasy/how-to-complete-the-tower-of-babil-dungeon-in-ffxiv-endwalker-all-encounters-bosses-how-to-start-1725505/ | 2027-01-01 | 6.0 | Très proche de CGW : non compté. Inverse la règle des signes pour la ligne |
| BossMod Reborn — module D02TowerOfBabil | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Endwalker/Dungeon/D02TowerOfBabil | 2027-01-01 | branche principale | Code d'un outil tiers, lu pour les seules mesures : tailles de salle, dalles, déplacements |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, ParamGrow, TerritoryType, Map, MapMarker, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | 7.58 | Noms officiels, objectifs, tailles et durées des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/m5d2/01 à `/06` | 2027-01-01 | 7.58 | Les six cartes, 2048 × 2048 |

Non lu : Icy Veins (la page refuse la lecture automatique). Vidéo liée par CGW non regardée. Indépendance : CGW, Thonky, Prima Games, Gamer Guides et Gamepur ont des textes rédigés séparément ; leur accord vaut recoupement. « Les quatre » : CGW, Thonky, Prima Games, Gamer Guides. « Les cinq » : les mêmes et Gamepur.

## donjon-83-noms-spoiler

**SPOILER.** Noms officiels lus dans XIVAPI v2 `[O]`. « Non repris » : absent de la fiche et de la note, parce que le nom est un indice sur l'histoire ou répète un nom masqué.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Tower of Babil | La tour de Babil | ContentFinderCondition 785 ; masqué |
| Gateway of the Gods | La porte des Dieux | Quest 69931 (Garlemald) ; non repris |
| Arrive at, clear Magitek Servicing | Atteindre, franchir l'atelier de maintenance magitek | InstanceContentTextData 30500, 30501 ; non repris |
| Arrive at, clear Martial Conditioning | Atteindre, franchir le hall d'entraînement | 30502, 30503 ; non repris |
| Arrive at the Iron Womb | Atteindre le Cœur de Fer | 30504 ; non repris |
| Defeat Anima | Vaincre Anima | 30505 ; non repris |
| Barnabas | Barnabas | BNpcName 10279 |
| Lugae | Lugae | BNpcName 10281 |
| Anima | Anima | BNpcName 10285 et 10288 (en bas) ; non repris |
| Magitek Freight Depot E, Subterranean Sector, Conveyance Sector, Palatial Sector, Auxiliary Sector, Anima's Dimension | Ligne E de fret magitek, Secteur souterrain, Secteur du monte-charge, Secteur du palais, Secteur auxiliaire, Dimension d'Anima | Map 723 à 728 ; non repris |
| Ground and Pound | Frappe terrestre | Action 25159, 25322 (longueur 40, largeur 6, 3,5 s) |
| Dynamic Pound | Frappe terrestre électromagnétique | Action 25157, 25326 (longueur 40, largeur 6, 7 s) |
| Dynamic Scrapline | Lariat tournoyant électromagnétique | Action 25158, 25328 (cercle de rayon 8, 7 s) |
| Electromagnetic Release | Décharge électromagnétique | Action 25327, 25329 (ligne et cercle qui suivent, 9,5 s) ; non nommée |
| Shocking Force | Décharge à haute tension | Action 25324 (cercle de rayon 6, 5 s) |
| Thundercall, Shock | Drain fulminant, Décharge électrostatique | Action 25325, 25330 (cercle de rayon 8, 3 s) |
| Rolling Scrapline | Lariat tournoyant | Action 25323 (cercle de rayon 8, 3 s) ; non nommé |
| Thermal Suppression | Surcharge incendiaire | Action 25338 (rayon 60, 5 s) |
| Magitek Missile, Surface Missile | Missiles magitek, Missiles sol-sol | Action 25334, 25335 (cercle de rayon 6, 3,5 s) |
| Magitek Ray | Rayon magitek | Action 25340 (longueur 50, largeur 6, 3 s) |
| Magitek Chakram, Mighty Blow | Chakram magitek, Empalement | Action 25331, 25332 (longueur 40, largeur 8, 7 s) |
| Downpour | Déluge | Action 25333 (5 s) |
| Magitek Explosive, Explosion | Bombe magitek, Explosion | Action 25336, 25337 (croix de longueur 40, largeur 8, 7 s) |
| Lunar Nail, Phantom Pain | Pals grotesques, Supplice fantôme | Action 25342, 25343 (carré de 20, 7 s) |
| Mega Graviton, Aetherial Pull | Méga graviton, Aspiration | Action 25344 (rayon 60, 5 s), 25345 (8 s) |
| Pater Patriae | Pater Patriae | Action 24168 (longueur 60, largeur 8, 3,5 s) ; non repris, la fiche dit « une ligne » |
| Boundless Pain | Lamento | Action 25347 (8 s), 25348, 25349 |
| Imperatum | Imperator | Action 25353 (5 s) ; non repris |
| Obliviating Claw, Charnel Claw | Griffes du néant, Griffes nécrosantes | Action 25354 à 25356 (cercle de rayon 3, 6 s), 25357 (longueur 40, largeur 5, 6 s) |
| Coffin Scratch | Griffes sépulcrales | Action 25358 (cercle de rayon 3, 3,5 s), 21239 ; non nommées |
| Erupting Pain | Éruption torturante | Action 25352 (cercle de rayon 6, 5 s) |
| Oblivion | Ruée chaotique | Action 25359 (6 s), 23697, 23872 (rayon 60) |
| Minimum | Mini | Status 2504 (moins de dégâts infligés, plus de dégâts subis) |
| Breathless | Suffocation | Status 2672 (K.O. à huit) |
| Toad | Crapaud | Status 2671 (aucune action possible) |
| Heavy | Pesanteur | Status 14 ; la fiche dit « ralenti » |
| Arm's Length, Surecast, Sprint | Portée de bras, Stoïcisme, Sprint | Action 7548, 7559, 3 |

Écarts entre le français et l'anglais `[O]` : aucun sur les boss. Le dernier est nommé dans l'objectif 6 des deux langues ; aucun n'est remplacé par « ??? ».

Masquage : la base ne marquait pas le titre `SPOILER`. Il l'est désormais dans la liste des donjons d'Endwalker : il désigne un lieu central de l'histoire (« si tu as un doute, on masque »). Le nom du dernier boss dit ce que le groupe y trouve. Il n'est pas masqué mais absent de la fiche : c'est aussi le nom d'une série d'armes de Heavensward, et le masquage porte sur tout le site. Les deux premiers sont des adversaires sans passé connu du joueur : ils ne dévoilent rien.

Cartes `[O]` (XIVAPI Map 723 à 728), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères à icône (60442) : (50.0, 44.2) sur `m5d2/02`, (49.1, 55.5) sur `m5d2/04`, (50.0, 42.2) sur `m5d2/05`. Sorties (60446) : (50.0, 36.6) sur `/02`, (42.2, 42.5) sur `/04`.

## donjon-83-normal

Mission 785 : niveau 83, niveau d'objet 505 au moins, 1 à 4 joueurs, 90 minutes `[O]` (XIVAPI).

- Synchronisation au niveau 84 `[O]` (`ClassJobLevelSync` 84). Pas de plafond propre (`ItemLevelSync` 0) ; la feuille ParamGrow donne 533 au niveau 84 `[O]`.
- Donjon demandé par l'épopée, au niveau 83 `[V]` (CGW, Thonky, Gamer Guides ; XIVAPI, genre de la quête 69931).
- Renforts (*Duty Support*) `[O]` (notes 6.1 ; DawnContent 13 pointe sur la mission 785). Adjuration (*Trust*) `[O]` (notes 6.58). Mode exploration `[O]` (`AllowExplorerMode`).
- En Renforts ou en Adjuration, un K.O. contre un boss donne à l'essai suivant « Volonté inébranlable », qui évite un K.O. par degré, jusqu'à cinq `[O]` (notes 7.4). Dans ce donjon, avec les Renforts, elle ne venait pas après certaines attaques : corrigé `[O]` (notes 7.45).
- Mission aléatoire « gain de niveaux » `[O]` (XIVAPI, `LevelingRoulette`).
- Récompenses : équipement de niveau d'objet 530 `[O]` (Base de données d'Éorzéa).
- Trois boss `[O]` (objectifs, BNpcName) ; aussi les quatre.

Parcours :

- Six cartes ; la première (`/01`) n'a pas de boss, le premier boss est sur la deuxième, le deuxième sur la quatrième, le dernier sur la cinquième `[O]` (MapMarker). La sixième est celle de la deuxième partie du dernier combat `[O]`.
- Chemin `[R]` (Gamer Guides) : deux groupes de cinq au début, puis deux groupes ; premier boss ; ascenseur avec un pupitre et trois vagues ; à l'ouest au croisement ; deuxième boss ; à l'ouest à la première intersection ; un autre ascenseur ; puis un couloir. Conforme aux cartes `[O]`.
- Supposé `[?]` : le point d'arrivée au bout du sud de la deuxième carte. Le bout du sud est le seul bout libre en dehors de la sortie, du côté opposé.
- Au début, un ennemi prépare une zone qui couvre presque tout le sol : l'étourdir ou l'interrompre ; un autre, du deuxième groupe, frappe en anneau : se coller à lui `[R]` (Gamer Guides).
- La dernière partie est la plus dure, avec des zones au sol `[V]` (Prima Games, Gamer Guides). Combattre sur le couloir, pas sur les plateformes rondes `[R]` (Gamer Guides).

Salles : repères à icône de chaque carte, dans l'ordre des objectifs `[O]` ; centres et tailles confirmés par BossMod `[R]` : ronde, rayon de 19,5 unités puis 15 une fois le bord électrifié, pour la première ; carrées de 39 unités pour les deux autres et pour la salle du bas.

Premier boss :

- Frappe terrestre (*Ground and Pound*) : vers un joueur au hasard, ligne dessinée au dernier moment `[V]` (CGW, Thonky, Gamer Guides ; Prima Games : ne pas rester devant lui). Plusieurs fois de suite `[V]` (Thonky ; Gamer Guides : jusqu'à trois). En ouverture `[V]` (CGW, Gamer Guides).
- Bord électrifié `[V]` (les quatre) ; il apparaît après la première frappe `[R]` (CGW : au début du combat ; BossMod : après la première frappe). Dégâts sur la durée `[R]` (CGW).
- Ligne aimantée : le boss va au bord nord `[V]` (CGW, Thonky), ligne au milieu, même signe = repoussé, signe contraire = attiré `[V]` (les quatre). Placement : près de la ligne ou au bord `[V]` (les quatre). Elle frappe après le déplacement `[V]` (Gamer Guides ; Action 25327, 9,5 s contre 7 s). Déplacement de 9 unités `[R]` (BossMod). Une phrase de Gamer Guides inverse la règle ; le reste de sa page la confirme.
- Décharge à haute tension (*Shocking Force*) : se regrouper `[V]` (les quatre), entre les attaques aimantées `[R]` (Gamer Guides).
- Cercle aimanté : même règle autour du boss `[V]` (les quatre). Au bord du cercle `[V]` (Thonky, Prima Games) ; Gamer Guides dit dans le cercle. Déplacement de 5 unités `[R]` (BossMod) : du bord du cercle, à 8 unités, on finit à 13, avant le bord électrifié à 15.
- Sphères : se mettre entre deux, loin du boss `[V]` (les quatre). Nombre : quatre `[V]` (Thonky, Prima Games, Gamer Guides), trois (CGW) : la fiche dit « des sphères ». Dans les coins `[R]` (Gamer Guides). Cercles dessinés brièvement `[R]` (Thonky).

Deuxième boss :

- Surcharge incendiaire (*Thermal Suppression*) : dégâts sur tous `[V]` (les quatre), en ouverture `[R]` (Gamer Guides). Missiles : cercles sur deux joueurs `[V]` (CGW, Prima Games) ; Thonky : des joueurs au hasard ; Gamer Guides : des endroits au hasard. Rayon magitek (*Magitek Ray*) : ligne vers un joueur au hasard `[V]` (les quatre).
- Boss au centre, deux dalles, violette et verte `[V]` (CGW, Gamer Guides ; couleurs : les quatre). Verte à l'ouest, violette à l'est, 8 unités de côté `[R]` (BossMod ; Gamer Guides : de chaque côté de lui).
- Chakrams : toute la salle, aller sur la dalle violette `[V]` (les quatre ; sans zone sûre : Thonky). Deuxième rangée `[V]` (Thonky, Gamer Guides). Repasser sur la même dalle annule l'effet `[V]` (CGW ; Thonky, pour la verte).
- Déluge (*Downpour*) : huit cumuls = K.O. `[O]` (Status 2672), aussi CGW, Gamer Guides ; dalle verte `[V]` (les quatre). Ralenti `[V]` (CGW, Thonky, Prima Games). En crapaud, aucune action `[O]` (Status 2671). Missiles répétés pendant l'eau `[V]` (Thonky, Prima Games, Gamer Guides).
- Bombes : trois, en croix `[V]` (les quatre ; Action 25337 ; Thonky : « des bombes »). Croix dessinées peu de temps `[R]` (Gamer Guides ; CGW : jamais). Un côté est toujours sans bombe `[R]` (Thonky).

Dernier boss :

- Pals : carrés entre quatre pals, aller dans le quart dont le coin n'a pas de pal `[V]` (les cinq ; coin sans pal : Thonky, Prima Games). En ouverture `[V]` (Gamer Guides, Gamepur). Sept pals au premier usage `[R]` (Gamepur) ; plus tard, un seul quart est sûr `[R]` (Prima Games).
- Méga graviton (*Mega Graviton*) : dégâts sur tous, une sphère par coin `[V]` (CGW, Thonky, Prima Games, Gamepur ; Gamer Guides : trois). Lien par joueur, courir à l'opposé `[V]` (les cinq) ; le lien change d'aspect `[V]` (CGW, Prima Games, Gamer Guides, Gamepur : plus fin pour CGW et Gamer Guides, orange pour Gamepur). Attendre la ligne, puis courir `[V]` (Thonky ; Prima Games : on a le temps après). Attraction annulée par Portée de bras et Stoïcisme `[V]` (CGW ; BossMod).
- Lamento (*Boundless Pain*) : attraction au centre, zone continue qui grandit, courir dans un coin `[V]` (les cinq), du côté du boss `[V]` (Prima Games, Gamepur). Sprint `[R]` (Prima Games). Dangereux surtout pour le soigneur `[R]` (Gamer Guides). Rayon final de 18 unités et boss au nord `[R]` (BossMod).
- Passage en bas (Action 25353) et jauge à ne pas laisser se remplir, sinon K.O. général `[V]` (CGW, Gamer Guides ; Prima Games, Gamepur : à vaincre avant).
- Griffes du néant (*Obliviating Claw*) : une rangée à l'ouest et une à l'est, l'une après l'autre, se mettre entre les griffes, puis chercher le nouvel espace `[V]` (les cinq). Ouest d'abord `[V]` (Gamer Guides, Gamepur) ; CGW et Prima Games disent de regarder : la fiche fait de même. Espace voisin `[R]` (Thonky).
- Poursuite : deux joueurs `[V]` (CGW, Thonky, Prima Games, Gamer Guides ; Gamepur : un seul). Partir d'un bord est ou ouest et traverser `[V]` (CGW, Thonky ; Prima Games). Ne pas se croiser `[V]` (CGW, Gamer Guides) ; rester loin des autres `[V]` (Gamer Guides, Prima Games ; Thonky : aux autres de s'écarter). Tank souvent visé `[R]` (Gamer Guides). CGW nomme cette attaque *Erupting Pain* : faux d'après l'Action 25358 et les autres guides.
- Ruée chaotique (*Oblivion*) : plusieurs coups, selon la jauge, puis retour en haut `[V]` (Thonky, Gamer Guides ; Prima Games, Gamepur : plusieurs coups).
- Retour : mêmes attaques, sans nouveau passage en bas `[V]` (CGW pour le tout ; Thonky, Gamer Guides : mêmes attaques). Éruption torturante (*Erupting Pain*) : un cercle sur chacun, s'écarter `[V]` (Thonky, Prima Games, Gamer Guides, Gamepur). Moment : au retour pour Thonky, avant la descente pour Prima Games et Gamepur, en bas pour Gamer Guides ; BossMod l'attribue à la forme du haut. La fiche la place au retour et dit qu'elle peut venir plus tôt. Ligne vers un joueur `[V]` (Thonky, Prima Games).

Aucun gros coup sur le tank chez les deux premiers boss `[R]` (Gamer Guides) ; aucun guide n'en cite chez le dernier.

Consignes par rôle : les guides distinguent peu les rôles. « Soignez » et « protégez-vous » ne font qu'expliquer ce qu'ils disent des dégâts.

Limites :

- La deuxième partie du dernier combat se joue sur la carte `m5d2/06`, mais le format ne donne qu'une salle par boss : les schémas du bas s'affichent sur la salle du haut, de même forme et de même taille.
- Schémas indicatifs `[?]` : direction des lignes, distance des sphères de foudre, places des bombes, nombre de pals et coin libre, nombre et places des griffes, chemins des joueurs poursuivis.
