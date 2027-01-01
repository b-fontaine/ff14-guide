# Sources — fiche d'instance : donjon de niveau 89 d'Endwalker

Compilé le 2027-01-01, état du jeu : patch 7.58. Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 6.0 (décembre 2021) `[R]` (Console Games Wiki ; guides datés de décembre 2021). Les notes officielles de 6.0 à 7.58 ne citent aucun changement de ses combats. Elles citent l'expérience des donjons 81 à 89 (6.01), les Renforts (6.1), l'expérience de l'Adjuration (6.58) et la mascotte des coffres (7.1). Ce silence n'est pas une confirmation.
**SPOILER** : la section « donjon-89-noms-spoiler » contient des noms qui dévoilent l'histoire d'Endwalker. Ce fichier ne raconte ni l'intrigue ni les scènes. Les descriptions et répliques racontent l'histoire : lues, non reprises.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/fd65b266f55/ | 2027-01-01 | « Version : mise à jour 7.58 » | Boss, récompenses |
| Lodestone FR — notes de la mise à jour 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2027-01-01 | 6.1 | Officiel : liste des donjons des Renforts |
| Lodestone FR — notes de la mise à jour 6.58 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/b672ee1f1af71023e9319e6c05b2e5bc925cef03/ | 2027-01-01 | 6.58 | Officiel : expérience en Adjuration |
| Lodestone FR — notes de la mise à jour 7.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/6d522ecb4153f567f7d5f7a80891d8be0e407b0c/ | 2027-01-01 | 7.1 | Officiel : mascotte plus fréquente dans les coffres |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : effet « Volonté inébranlable » |
| Lodestone FR — les autres notes de 6.0 à 7.58 | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 6.0 à 7.58 | Cherchées pour le nom du donjon et des boss : rien d'autre sur les combats |
| CGW — la mission | https://ffxiv.consolegameswiki.com/wiki/The_Aitiascope (texte brut, `action=raw`) | 2027-01-01 | 6.0 | Attaques, objectifs, coffres |
| Thonky — Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-aitiascope | 2027-01-01 | mis à jour le 5 novembre 2022 | Attaques, placement |
| Icy Veins — guide complet et guide rapide | https://www.icy-veins.com/ffxiv/the-aitiascope-full-dungeon-guide , `…/the-aitiascope-quick-dungeon-tips-and-guide` | 2027-01-01 | 6.0, 10 décembre 2021 | Attaques, ennemis du chemin |
| Prima Games | https://primagames.com/gaming/endwalker-the-aitiascope-guide | 2027-01-01 | 6.0, 15 décembre 2021 | Attaques, conseils. Texte venu de PC Invasion : compté une fois |
| Gamer Guides — accès et trois boss | https://www.gamerguides.com/final-fantasy-xiv-endwalker/guide/dungeons/the-aitiascope/how-to-unlock-the-aitiascope , et une page par boss | 2027-01-01 | décembre 2021, modifié en septembre 2022 | Chemin, ordre des attaques, conseils par rôle |
| Game8 (japonais) | https://game8.jp/ff14/417054 | 2027-01-01 | mars 2022, mis à jour en novembre 2025 | Attaques, placement |
| BossMod Reborn — module D05Aitiascope | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Endwalker/Dungeon/D05Aitiascope | 2027-01-01 | branche principale | Code d'un outil tiers, lu pour les seules mesures : tailles de salle, emplacements |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, Map, MapMarker, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | version de données a6763f1ad063eb10 | Noms officiels, objectifs, tailles et durées des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/k5d1/01 , `/02` et `/03` | 2027-01-01 | même version | Les trois cartes, 2048 × 2048 |

Non lus : Dexerto (trouvé par la recherche, suit CGW), la vidéo liée par CGW. Illisible : guidestrats.com (404). Indépendance : CGW, Thonky, Icy Veins, Prima Games, Gamer Guides et Game8 (« les six ») ont des textes rédigés séparément ; leur accord vaut recoupement.

## donjon-89-noms-spoiler

**SPOILER.** Noms officiels lus dans XIVAPI v2 `[O]`. « Non repris » : absent de la fiche et de la note.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Aitiascope | Le Prisme de l'Aitia | ContentFinderCondition 786 ; masqué |
| Her Children, One and All | À tous mes enfants | Quest 69985 (PNJ : Fourchenault, Le Labyrinthos) ; non repris |
| Arrive at, then clear the central observatory | Atteindre, puis franchir l'observatoire central | InstanceContentTextData 30100, 30101 |
| Arrive at, then clear the Saltcrystal Strings | … les enchevêtrements cristallins | 30102, 30103 |
| Arrive at the Midnight Downwell | Atteindre les turbulences éthérées | 30104 |
| Defeat Amon the Undying | Vaincre Amon | 30105 ; non repris |
| Livia the Undeterred | Livia | BNpcName 10290 ; non repris |
| Rhitahtyn the Unshakable | Rhitahtyn | BNpcName 10292 ; non repris |
| Amon the Undying | Amon | BNpcName 10293 ; non repris |
| Parties | Lentille éthéroscopique, Abysses stellaires, Pic éthérostatique | Map 719, 720, 721 ; non repris |
| Ilberd the Unrelenting | non relevé | CGW ; la fiche dit « un gros ennemi » |
| Frustration | Frustration | Action 25672 (rayon 40, 5 s) |
| Aglaea Bite | Morsure d'Aglaia | Action 25673 (cône de 9, 5 s) |
| Aglaea Climb | Flambée d'Aglaia | Action 25666 à 25668 (cône de 20, 7 s) |
| Aglaea Shot | Tir d'Aglaia | Action 25669, 25670 (longueur 20, largeur 4, 3 s), 25671 (longueur 40, largeur 4, 1 s) |
| Odi et Amo, Ignis Amoris, Ignis Odi | mêmes noms | Action 25675, 25676 (cercle de rayon 6, 4 s), 25677 (cercle de rayon 6, 5 s) |
| Disparagement | Dénigrement | Action 25674 (cône de 40, 5 s) |
| Tartarean Impact | Impact de Tartarus | Action 25685 (rayon 60, 5 s) |
| Tartarean Spark | Étincelle de Tartarus | Action 25687 (longueur 40, largeur 6, 3 s) |
| Vexillatio, Impact | Vexillatio, Ensevelissement | Action 25678 (4 s), 25679 (longueur 14, largeur 40, 4 s) |
| Shield Skewer | Perce-bouclier | Action 25680 (longueur 40, largeur 14, 11 s) |
| Anvil of Tartarus | Tartarus enclume | Action 25686 (une cible, 5 s) |
| Shrapnel Shell | Obus shrapnel | Action 25682 (3 s), 25684 (cercle de rayon 5, 3,5 s) |
| Dark Forte | Ténèbres forte | Action 25700 (une cible, 5 s) |
| Thundaga Forte | Méga Foudre forte | Action 25690 (rayon 40, 5 s), 25691 (cône de 20, 5 s), 25692 (cône de 20, 11 s) |
| Strophe, Antistrophe, Epode | Strophe, Antistrophe, Épode | Action 25693, 25694 (3 s), 25695 (longueur 70, largeur 12, 8 s) |
| Left Firaga Forte | Méga Feu forte gauche | Action 25697 (longueur 40, largeur 20, 7 s) ; la fiche dit « gauche » (Left) |
| Right Firaga Forte | Méga Feu forte droit | Action 25696 (mêmes mesures) ; la fiche dit « droit » (Right) |
| Entr'acte | Entracte | Action 25701 (rayon 40, 5 s) |
| Eruption Forte | Éruption forte | Action 24709 (3 s), 25704 (cercle de rayon 8, 4 s) |
| Curtain Call | Rappel | Action 25702 (rayon 40, 32 s) |
| Dreams of Ice | Illusions glacées | Action 27756 (cercle de rayon 6, 14,7 s) |
| Vulnerability Up | Vulnérabilité augmentée | Status 1789 |

Écarts entre le français et l'anglais `[O]` : l'anglais ajoute un surnom à chaque boss (« the Undeterred », « the Unshakable », « the Undying »), le français non. Le dernier est nommé dans l'objectif, aucun n'est remplacé par « ??? ».

Masquage. La base ne marquait pas le titre, et les notes 6.1 le donnent en clair. Il désigne pourtant un lieu tardif de l'histoire : masqué par prudence. Les trois boss sont des indices sur ce que le donjon raconte. Ils ne portent pas la marque `revelateur` : leur nom français est un seul mot à majuscule, que le site masquerait partout, y compris dans les fiches de Castrum Meridianum et de la tour de Syrcus. La fiche ne les nomme donc pas. Elle ne nomme pas non plus leurs attaques, dont plusieurs servent aussi dans ces deux fiches.

Cartes `[O]` (XIVAPI Map 719, 720, 721), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères à icône (60442) : (50.2, 47.6) sur `k5d1/01`, (52.2, 36.3) sur `k5d1/02`, (52.9, 33.2) sur `k5d1/03`.

## donjon-89-normal

Mission 786 : niveau 89 (synchronisé à 90), niveau d'objet 520 au moins, 1 à 4 joueurs, 90 minutes `[O]` (XIVAPI).

- Plafond d'équipement : 550 `[O]` (`ItemLevelSync` 550) ; aussi CGW, Game8.
- Donjon demandé par l'épopée, au niveau 89 `[V]` (CGW, Thonky, Icy Veins, Game8 ; Quest 69985, niveau 89, INSTANCEDUNGEON0 = 81).
- Renforts (*Duty Support*) `[O]` (notes 6.1 ; DawnContent 16 pointe sur la mission 786). Adjuration (*Trust*) `[O]` (notes 6.58) ; aussi CGW. Mode exploration `[O]` (`AllowExplorerMode`).
- En Renforts ou en Adjuration, un K.O. contre un boss donne à l'essai suivant « Volonté inébranlable », qui évite un K.O. par degré, jusqu'à cinq `[O]` (notes 7.4, pour les donjons de ces deux systèmes).
- Mission aléatoire « gain de niveaux » `[O]` (XIVAPI, `LevelingRoulette`) ; aussi CGW.
- Récompenses : accessoires de niveau d'objet 548, à porter au niveau 89 `[O]` (Base de données d'Éorzéa) ; aussi CGW, Icy Veins, Game8.
- Trois boss `[O]` (Base de données d'Éorzéa, objectifs).

Parcours :

- Trois parties, trois cartes, un seul chemin, un boss par carte `[O]` (cartes, objectifs). Murs à ouvrir en vainquant les groupes `[R]` (Gamer Guides). Supposé `[?]` : le point de départ, au bout du sud de la première carte.
- Première partie : avant le boss, un ennemi en appelle quatre autres `[V]` (Icy Veins, Thonky), qu'une aide achève `[V]` (Icy Veins, Gamer Guides). Les frapper, et laisser le gros `[R]` (Thonky).
- Deuxième partie : des flammes dorées aident ; rester dans leurs zones `[V]` (Thonky, Icy Veins, Gamer Guides). L'une blesse les ennemis, une autre réduit les dégâts reçus et augmente les dégâts infligés `[V]` (Icy Veins, Gamer Guides). Un ennemi frappe autour de lui : près du bord `[R]` (Icy Veins).
- Troisième partie : un ennemi frappe en grand cône `[R]` (Icy Veins), dans le dernier groupe `[R]` (Gamer Guides).
- Les ennemis frappent plus fort que dans les donjons d'avant `[R]` (Icy Veins).

Salles : repères à icône de chaque carte, dans l'ordre des objectifs `[O]` ; centres et tailles confirmés par BossMod `[R]` : rayon de 19,5 unités pour la première et la dernière, carré de 39 unités pour la deuxième.

Premier boss :

- Coup sur tous (Action 25672) et gros coup sur le tank (25673) `[V]` (les six). En ouverture, dans cet ordre `[R]` (Gamer Guides). Le coup sur le tank frappe aussi en cône devant le boss `[V]` (Prima Games ; forme : Action 25673). Ouverture de 120° `[R]` (calcul de BossMod ; son commentaire dit 90°).
- Bras (25666 à 25668) : deux brillent, un devant et un derrière, en diagonale ; chacun frappe un quart `[V]` (CGW, Gamer Guides ; les six pour le principe). Se mettre sous un bras éteint `[V]` (CGW, Thonky, Gamer Guides). Recommence avec les deux autres `[V]` (Thonky : parfois ; Gamer Guides). Reliefs du sol `[V]` (Thonky, Prima Games).
- Lignes (25669 à 25671) : huit directions `[V]` (CGW, Gamer Guides, Game8 ; Prima Games en compte quatre, qui traversent la salle), retour une dizaine de secondes plus tard `[V]` (CGW, Gamer Guides), presque sans marque `[V]` (CGW, Thonky). Rester où l'on était `[R]` (Thonky) ; ne pas se tenir sur le trajet des tirs jusqu'au retour `[R]` (Prima Games), repris. Changer d'écart si une autre attaque y oblige : déduit de la forme des lignes et de l'ordre de Gamer Guides, aucun guide ne le dit.
- Deux cercles, puis partage `[V]` (les six ; Game8 sans l'ordre), puis cône juste après `[V]` (CGW, Icy Veins, Gamer Guides ; Thonky, Prima Games et Game8 le décrivent à part). Après les lignes `[R]` (Gamer Guides). Cône vers le joueur marqué `[V]` (CGW, Gamer Guides) ; Thonky dit un joueur au hasard : la fiche écrit « en général ».
- Bras et lignes ensemble `[V]` (CGW, Icy Veins, Gamer Guides, Game8) ; le retour des lignes tombe sur les bras `[V]` (Gamer Guides, Game8), souvent sur la deuxième paire `[R]` (Gamer Guides).

Deuxième boss :

- Coup sur tous (25685), gros coup sur le tank (25686) `[V]` (les six). Ligne sur un joueur au hasard (25687) `[V]` (CGW, Thonky, Icy Veins, Gamer Guides).
- Murs (25678, 25679) : boss au bord `[V]` (Icy Veins, Gamer Guides : au nord), les deux côtés se soulèvent, rester au milieu `[V]` (les six).
- Charge (25680) : niche du cristal qui se vide le plus vite `[V]` (les six). Quatre cristaux `[V]` (CGW, Thonky, Gamer Guides). Deux rapides, un de chaque côté `[V]` (Prima Games : deux ; Game8 : un à gauche, un à droite), en diagonale `[R]` (BossMod). Cristaux noircis `[R]` (Prima Games). Tout le groupe dans la même niche `[R]` (Gamer Guides). « Bien au fond » : déduit des mesures (charge de 14 unités, couloir de 13), aucun guide ne le dit. Les murs tombent ensuite `[R]` (Thonky). Recul `[R]` (CGW), non repris.
- Obus (25682, 25684) : deux cibles vers deux coins opposés, aller dans les deux autres `[V]` (Thonky ; CGW, Icy Veins, Gamer Guides, Prima Games pour le principe ; places : BossMod).
- Charge et obus : un côté bombardé, niche de l'autre côté `[V]` (Thonky, Icy Veins, Prima Games, Gamer Guides, Game8). Nord ou sud `[R]` (Game8). Le guide rapide d'Icy Veins nomme ici la ligne au lieu des obus : écart avec son guide complet et les autres, non repris.

Dernier boss :

- Reste au bord `[V]` (CGW : au nord ; Thonky, Prima Games). Inutile de chercher son dos ou son flanc `[V]` (Thonky, Prima Games, Icy Veins) ; pas de bonus de dégâts selon la position `[R]` (Thonky seul), non repris.
- Gros coup sur le tank (25700) `[V]` (les six), en ouverture `[R]` (Gamer Guides). Coup sur tous (25701) `[V]` (les six).
- Foudre (25690 à 25692) : moins forte loin du centre, puis huit parts, lentes et rapides en alternance ; attendre dans une lente, passer dans une rapide `[V]` (CGW, Thonky, Prima Games, Gamer Guides, Game8 ; Icy Veins pour le principe).
- Disque (25693 à 25695) : une ligne par face `[V]` (les six). Seul et au centre la première fois `[V]` (CGW, Gamer Guides). Presque sans marque `[R]` (Thonky).
- Moitié de la salle (25696, 25697) : gauche et droite du boss `[V]` (les six) ; face à lui, aller du côté que dit le nom `[V]` (CGW, Thonky, Icy Veins).
- Grands cercles (25704) sur deux joueurs `[V]` (CGW, Prima Games, Game8).
- Longue incantation (25702) : cercles, puis glace au centre, se cacher derrière `[V]` (les six). Mortelle `[V]` (CGW, Thonky, Gamer Guides, Game8), même pour un tank qui se protège `[R]` (CGW). Ne pas rester où la glace tombe `[V]` (CGW, Gamer Guides). On ne traverse pas la glace `[R]` (Icy Veins). Après un premier tour des attaques `[R]` (Gamer Guides).
- Ensuite, deux disques `[V]` (CGW, Thonky, Gamer Guides ; Icy Veins, Prima Games, Game8 : plus tard). Bord gauche ou droit sûr, que les lignes soient côte à côte ou se croisent `[R]` (CGW).

Consignes par rôle : les guides distinguent peu les rôles. « Soignez » et « protégez-vous » ne font qu'expliquer ce qu'ils disent des dégâts.

Limites :

- Pas de schéma pour les deux disques, la suite de trois attaques du premier boss, la ligne du deuxième et les cercles du dernier : aucune source n'en donne le tracé.
- Ordre des attaques : donné par le seul Gamer Guides `[R]`. Deuxième boss : coup sur tous, ligne, murs et charge, gros coup sur le tank, obus, puis charge et obus ensemble. La fiche écrit « pendant le combat » quand la place d'une attaque n'est pas dite, ou qu'elle revient souvent.
- Schémas indicatifs `[?]` : bras qui brillent, orientation des lignes et des parts de foudre, coins et côté des obus, cristaux rapides, direction du disque, moitié enflammée.
