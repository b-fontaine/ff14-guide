# Sources — fiche d'instance : La Vallée des Pampas

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Ce fichier nomme le dernier boss (`SPOILER`) ; la fiche le masque et la note ne l'écrit pas.
Les carnets d'expédition, la description de la mission et le journal de la quête racontent l'histoire du lieu : lus, non repris.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/915e0e65c0c/ | 2027-01-01 | « Version : mise à jour 7.58 » | Noms et ordre des boss, récompenses |
| Lodestone FR — notes de la mise à jour 7.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/dfacdc73285bfbeca1d9abf632440e46d1c9a99d/ | 2027-01-01 | 7.0 | « De nouveaux donjons instanciés ont été ajoutés », sans les nommer |
| Lodestone FR — notes 7.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/6d522ecb4153f567f7d5f7a80891d8be0e407b0c/ | 2027-01-01 | 7.1 | Mission aléatoire « expert » |
| Lodestone FR — notes 7.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/368fe4ca93995b762cc2d654536c86c20f5e3a36/ | 2027-01-01 | 7.2 | Synchronisation à 730 ; création de « donjons supérieurs » |
| Lodestone FR — notes 7.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/08da97d52cca7f154f6fd1238a8744f9586bff0d/ | 2027-01-01 | 7.5 | Niveau d'objet de « donjons supérieurs » |
| Lodestone FR — toutes les autres notes, de 7.01 à 7.58 | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 7.01 à 7.58 | Cherchées pour le nom du donjon, de la quête et des deux premiers boss : aucun changement des combats |
| CGW — Tender Valley | https://ffxiv.consolegameswiki.com/wiki/Tender_Valley (texte brut, `action=raw`) | 2027-01-01 | 7.0 et suites | Objectifs, attaques des trois boss, avant-dernière salle, coffres |
| CGW — It Belongs in a Museum, Barreltender, Anthracite, page du dernier boss | même site | 2027-01-01 | 7.0 | Quête et condition |
| Gamer Escape — Dawntrail Guide: Tender Valley | https://gamerescape.com/2024/07/18/ffxiv-dawntrail-guide-tender-valley/ | 2027-01-01 | 7.0 (18 juillet 2024) | Le guide le plus détaillé : ennemis du chemin, ordre des attaques |
| Icy Veins — Tender Valley Dungeon Guide | https://www.icy-veins.com/ffxiv/tender-valley-full-dungeon-guide | 2027-01-01 | 7.0 ; dernière ligne du journal le 3 juillet 2024, page datée du 13 novembre 2024 | Attaques, ennemis du chemin |
| Game8 (japonais) — サボテンダーバレーの攻略 | https://game8.jp/ff14/622224 | 2027-01-01 | mis à jour le 12 mars 2026 | Principales attaques des trois boss |
| Game8 (anglais) — Tender Valley Dungeon Guide | https://game8.co/games/Final-Fantasy-XIV/archives/464080 | 2027-01-01 | 7.05 (8 août 2024) | Reprend CGW presque mot pour mot : ne compte pas comme recoupement |
| BossMod Reborn — `D07TenderValley` (4 fichiers) | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Dawntrail/Dungeon/D07TenderValley | 2027-01-01 | branche `main` | Code d'un outil tiers, lu pour ses seules mesures : centres et tailles des salles, distances de poussée, place des trous et des statues |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, ContentTodo, InstanceContentTextData, DawnContent, TerritoryType, Map, MapMarker, PlaceName, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | version de données a6763f1ad063eb10 | Noms officiels, objectifs, Renforts, formes des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/x6d4/01 , `/02` | 2027-01-01 | même version | Les deux cartes, 2048 × 2048 |

Illisibles : Thonky (pas de page à l'adresse essayée, 404), Destructoid (403). Aucun guide français trouvé.

Indépendance : CGW, Gamer Escape, Icy Veins et Game8 japonais ont des textes rédigés séparément. Leur accord vaut recoupement.

## pampas-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Tender Valley | La Vallée des Pampas | ContentFinderCondition 834 |
| It Belongs in a Museum | Une exploration épineuse | Quest 70549 |
| Dawntrail | Le sentier de l'aurore | Quest 70495 (quête préalable) |
| Zeycihan | Zeycihan | ENpcResident 1051434 |
| Spineblossom | Jardin épineux | repère de la carte `x6d4/01` |
| Tremendous Tank | Citerne colossale | repère de la carte `x6d4/01` |
| Altar of the Urn Exulted | Autel de l'Urne serpentine `SPOILER` | repère de la carte `x6d4/02` |
| Arrive in Spineblossom | Atteindre le Jardin épineux | InstanceContentTextData 39400 (objectif 1) |
| Defeat the barreltender | Vaincre le maousse-pampa | InstanceContentTextData 39401 (objectif 2) |
| Arrive at the tremendous tank | Atteindre la Citerne colossale | InstanceContentTextData 39402 (objectif 3) |
| Defeat Anthracite | Vaincre Anthracite | InstanceContentTextData 39403 (objectif 4) |
| Arrive at the Altar of the Urn Exulted | Atteindre l'Autel de l'Urne serpentine | InstanceContentTextData 39404 (objectif 5) |
| Defeat the greatest serpent of Tural | Vaincre le grand serpent du Tural ? `SPOILER` | InstanceContentTextData 39405 (objectif 6) |
| barreltender | maousse-pampa | BNpcName 12889 |
| Anthracite | Anthracite | BNpcName 12853 |
| greatest serpent of Tural | grand serpent du Tural ? `SPOILER` | BNpcName 12709 |
| great serpent of Tural | grand flan serpentin du Tural ? `SPOILER` | BNpcName 12710 |
| Yok Huy attestant | observateur yok huy | BNpcName 12801 |
| Yok Huy vessel | réceptacle yok huy de la vallée | BNpcName 12799 |
| valley campeador | pampa champion de la vallée | BNpcName 12790 |
| 100,000 Needles | 100 000 aiguilles | Action 39224 (cercle de rayon 8, 3 s) |
| Barbed Bellow | Rugissement épineux | Action 37392 (rayon 50, 5 s) |
| Heavyweight Needles | Aiguilles trapues | Action 37384 (6 s) et 37386 (cône de rayon 36 ; dessin `m0901_omen_30_50_r1` : de 30° à 50°) |
| Tender Drop | Lancer de globulaires | Action 37387 (3 s) |
| Barrel Breaker | Maousse costaud | Action 37390 (6 s, dessin de projection `nockback`) |
| Needle Storm | Tempête d'épines | Action 37388 (cercle de rayon 6) |
| Needle Superstorm | Ouragan d'épines | Action 37389 (cercle de rayon 11) |
| Succulent Stomp | Maousse pilon | Action 37391 (cercle de rayon 6, 5 s) |
| Prickly Right, Prickly Left | Flanc épineux (les deux) | Action 39154, 39155 (cône de rayon 36, 7 s ; `m0901_omen_180_330_r1` : de 180° à 330°) |
| Tender Fury | Maousse fracas | Action 39242 (une cible, 5 s) |
| Anthrabomb | Anthrabombo | Action 36401, 36402 (cercle de rayon 10) et 36553 (cercle de rayon 6 sur un joueur, 6 s) |
| Hot Blast | Coup de chaleur | Action 36545, 36551 (rectangle, longueur 40, largeur 6) |
| Carbonaceous Combustion | Combustion carbonique | Action 36556, 36557 (rayon 80) |
| Carniflagration | Carnaval anthracite | Action 36547, 36548 |
| Burning Coals | Charbons actifs | Action 36554, 36555 (cercle de rayon 6, 6 s) |
| Chimney Smack | Charbons ardents | Action 38467, 38468 (une cible, 5 s) |
| Ancient Wrath | Onde de rage | Action 38538 (6 s) ; 39823, 39824, 39825 (rectangle de largeur 8, longueurs 12, 22 et 35) |
| Yok Huy altar | autel yok huy de la vallée | BNpcName 12800 |
| Tectonic Shift | Déplacement tectonique | Action 39221 (cercle de rayon 8, 3 s) |
| Boulder Toss | Jet de pierre | Action 38540 (une cible, 1 s) |
| Sun Toss | Émission lumineuse | Action 38539 (cercle de rayon 6, 3 s) |
| Dubious Tulidisaster | Catastrophe turalienne | Action 36748 (rayon 40, 5 s) |
| Bouncy Council | Invocation serpentine | Action 36746 (3 s) |
| Misplaced Mystery | Mystère turalien | Action 36750 (rectangle, longueur 52, largeur 5, 7 s) |
| Exalted Wobble | Fantasmagorie turalienne | Action 36749 (cercle de rayon 9, 7 s) |
| Screes of Fury | Taillade turalienne | Action 36744 (4,5 s) et 36757 (cercle de rayon 3) |
| Greatest Labyrinth | Labyrinthe turalien | Action 36745 (4 s) |
| Greatest Curse | Malédiction du grand serpent ? | Status 3825 : mort certaine quand le compteur atteint zéro |
| Moist Summoning | Invocation du grand serpent | Action 36743 (3 s) |
| Mighty Blorp | Impact turalien | Action 36751 à 36753 ; 39983, 39982, 39981 (cercles de rayon 6, 5 et 4) |
| Greatest Flood | Inondation turalienne | Action 36742 (5 s) et 36756 (6 s, dessin de projection `nockback`) |
| Great Torrent | Chute turalienne | Action 36741, 36754 (cercle de rayon 6, 6 s) et 36755 (cercle de rayon 6 sur un joueur) |
| Sludge | Emboué | Status 270 (et d'autres lignes de même nom) |
| Bleeding | Saignement | Status 273 (et d'autres lignes de même nom) |
| Arm's Length | Portée de bras | Action 7548 |
| Surecast | Stoïcisme | Action 7559 |

Écarts entre le français et l'anglais `[O]` :

- Le nom français du dernier boss se termine par un point d'interrogation, l'anglais non. La fiche suit le français.
- « Flanc épineux » traduit à la fois *Prickly Left* et *Prickly Right* : en français, le nom de l'attaque ne dit pas le côté.
- « Charbons ardents » (coup sur le tank) et « Charbons actifs » (à partager) se ressemblent.
- Deux attaques du dernier boss et le nom de sa salle contiennent un mot qui le trahit. La fiche écrit ces deux attaques en anglais seulement (*Bouncy Council*, *Moist Summoning*) et ne nomme pas la salle. À l'inverse, le nom anglais de Labyrinthe turalien et d'Inondation turalienne contient un mot du nom anglais du boss : la fiche ne donne que le français.

Choix de masquage : le jeu affiche le nom du dernier boss dans ses objectifs et la Base de données d'Éorzéa aussi, mais Gamer Escape avertit que c'est une surprise à garder pour la première visite. Il est masqué par prudence. Le titre, la quête et les deux premiers boss ne dévoilent rien.

Cartes `[O]` (XIVAPI Map 900 et 901), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères (MapMarker 600 et 601), en % de l'image :

- `x6d4/01` : Cortège des Arbres-rois (55.2, 79.1), Aqueduc de Zarjor (53.7, 26.3), et avec une icône (60442) Jardin épineux (56.3, 60.1) et Citerne colossale (50.0, 9.1).
- `x6d4/02` : Sentier des Pèlerins (55.2, 52.0), et avec une icône Autel de l'Urne serpentine (50.0, 30.4).

## pampas-normal

La Vallée des Pampas, mission 834 : niveau 100, niveau d'objet moyen 670 ou plus, 4 joueurs (1 tank, 1 soigneur, 2 DPS), limite de 90 minutes `[O]` (XIVAPI).

- Une seule mission porte ce nom `[O]`.
- Synchronisation du niveau d'objet à 730, ajoutée par la mise à jour 7.2 `[O]` (notes 7.2 ; `ItemLevelSync`).
- Donjon facultatif. Quête « Une exploration épineuse » (*It Belongs in a Museum*, Quest 70549), niveau 100, donnée par Zeycihan à Tuliyollal `[O]` ; elle ouvre le donjon `[V]` (CGW, Gamer Escape, Icy Veins, Game8).
- Condition : avoir fini « Le sentier de l'aurore » (*Dawntrail*), la dernière quête de l'épopée de la 7.0 `[V]` (XIVAPI, `PreviousQuest` ; CGW).
- Ni Renforts ni Adjuration `[O]` : la mission 834 n'est pas parmi les 77 lignes de la feuille DawnContent, qui liste les missions jouables avec des PNJ. Le mode exploration existe (`AllowExplorerMode`).
- Missions aléatoires `[O]` : dans « expert » jusqu'à la 7.1, retiré par la 7.2, qui crée « donjons supérieurs » avec ce donjon. Cette dernière ne s'ouvre qu'une fois toutes ses missions terminées (notes 7.2) et demande un niveau d'objet moyen de 720 depuis la 7.5.
- Récompenses : accessoires d'antan (*Epochal*) de niveau d'objet 690 `[O]` (Base de données d'Éorzéa).
- Trois boss, dans l'ordre : maousse-pampa, Anthracite, grand serpent du Tural ? `SPOILER` `[O]` (objectifs, Base de données d'Éorzéa).

Parcours :

- Un seul chemin, sans embranchement, du sud au nord, sur deux cartes `[O]` (cartes, repères, ordre des objectifs). Les coffres de CGW tombent sur ce chemin : (10.4, 8.7) et (10.8, 5.1) sur la première carte, (11.4, 12.2) et (10.9, 8.1) sur la seconde `[R]`. Point de départ au bout du sud : supposé `[?]`. Sur la première carte, le dessin du chemin s'interrompt à deux endroits entre les deux premiers boss ; aucune source ne dit comment on les franchit `[?]`.
- Des cases qui transportent quand on marche dessus existent déjà dans le donjon, avant celles du dernier boss `[R]` (Gamer Escape : « like you saw earlier in the dungeon »). Qu'elles correspondent aux coupures du dessin est probable, non prouvé `[?]`.
- Avant le premier boss : 100 000 aiguilles du pampa champion, cercle autour de lui `[V]` (Gamer Escape, Icy Veins ; données : rayon 8, 3 s). Icy Veins précise que l'attaque peut s'interrompre par un étourdissement `[R]`, avec une réserve : non repris.
- Entre le premier et le deuxième boss : rien à signaler `[R]` (Icy Veins).
- Après le deuxième boss : les réceptacles yok huy frappent sans arrêt un large cône devant eux, peu visible `[R]` (Gamer Escape).
- L'autel yok huy de la vallée : Déplacement tectonique (*Tectonic Shift*), cercle autour de lui `[R]` (Gamer Escape ; données : Action 39221, rayon 8).
- Salle des statues, juste avant le dernier boss : l'observateur yok huy. Onde de rage (*Ancient Wrath*) se relie aux statues des côtés, qui tirent en ligne ; les pierres arrêtent le tir `[V]` (CGW, Icy Veins, Gamer Escape ; données). Une statue par rangée, deux rangées avec une pierre, se tenir du côté opposé `[R]` (Gamer Escape). Nombre de rangées : six d'après la longueur de la salle et BossMod `[?]`. Gamer Escape dit ensuite que cette attaque blesse toute la salle : écart, non repris. Jet de pierre : coup sur le tank ; Émission lumineuse : cercle au sol sur un joueur au hasard `[V]` (Icy Veins, Gamer Escape).
- Icy Veins conseille d'enchaîner les groupes jusqu'au mur : non repris, le public du site joue tranquillement.

Salles : centres et tailles mesurés dans le code de BossMod, convertis sur la carte, et conformes au dessin et aux repères `[V]`.

- Maousse-pampa : carré, centre 56.35, 61.9, demi-côté 24,5 unités, 20 sans les épines.
- Anthracite : carré, centre 50.0, 11.0, demi-côté 18 unités ; quatre trous, deux carrés (nord-est, sud-ouest), deux ronds (nord-ouest, sud-est), visibles sur la carte `[O]`.
- Salle des statues : rectangle, centre 50.0, 38.2 (deuxième carte), 17,9 sur 22,5 unités.
- Dernier boss : carré, centre 50.0, 30.5 (deuxième carte), demi-côté 14,5 unités, 12 sans les pointes.

Commun aux trois combats : rater une mécanique laisse Vulnérabilité augmentée une minute, cumulable `[R]` (CGW).

Maousse-pampa :

- Rugissement épineux (*Barbed Bellow*) : dégâts sur tous `[V]` (CGW, Icy Veins, Gamer Escape).
- Aiguilles trapues (*Heavyweight Needles*) : cônes autour du boss, qui s'élargissent juste avant de frapper ; se tenir au milieu des plus larges espaces `[V]` (les quatre ; données : 30° puis 50°). Le bord se couvre d'épines qui font saigner `[V]` (CGW, Gamer Escape) ; dès la première fois `[R]` (CGW).
- Lancer de globulaires (*Tender Drop*) puis Maousse costaud (*Barrel Breaker*) : huit cactus, dont deux sans épines ni fleur, au cercle plus petit ; poussée depuis le centre de la salle ; se faire pousser vers un cactus nu, dans un coin `[V]` (CGW, Gamer Escape, Game8 ; nombre : Gamer Escape et BossMod). Se placer près du centre `[R]` (Game8). Annuler la poussée `[V]` (CGW, Gamer Escape). Distance : 20 unités `[R]` (BossMod).
- Maousse pilon (*Succulent Stomp*) : regroupement sur un joueur au hasard `[V]` (CGW, Gamer Escape, Icy Veins).
- Flanc épineux (*Prickly Left/Right*) : une moitié, puis presque tout ; coin sûr à l'opposé `[V]` (les quatre ; données : 180° puis 330°).
- Maousse fracas (*Tender Fury*) : gros coup sur le tank `[V]` (CGW, Gamer Escape ; Icy Veins le décrit sous un mauvais nom).
- Cactus avec les cônes : les cônes d'abord, les cactus environ deux secondes après `[V]` (CGW, Gamer Escape).

Anthracite :

- Anthrabombo (*Anthrabomb*), flèches noires : grands cercles au point d'arrivée `[V]` (les quatre) ; trois bombes, cercles dessinés tard `[V]` (CGW, Gamer Escape).
- Flèche jaune : bombe dans un trou, tirs en ligne depuis les ouvertures de même forme `[V]` (les quatre). Trois couloirs par forme, alternés `[R]` (Gamer Escape ; concorde avec six couloirs de 6 unités dans une salle de 36). Être touché repousse `[R]` (Gamer Escape). Désaccord `[?]` sur le mur : ronds à gauche et carrés à droite (Gamer Escape), l'inverse (Icy Veins) ; la fiche ne dit que « de même forme ».
- Ensuite, deux bombes noires et une jaune `[V]` (CGW, Gamer Escape, Game8).
- Carnaval anthracite (*Carniflagration*) : trois séries à la suite, puis un cercle sur chaque joueur `[V]` (les quatre) ; les flèches de la suivante apparaissent avant la fin de la précédente `[V]` (CGW, Game8).
- Combustion carbonique (*Carbonaceous Combustion*) : dégâts sur tous ; Charbons actifs (*Burning Coals*) : regroupement ; Charbons ardents (*Chimney Smack*) : gros coup sur le tank `[V]` (CGW, Gamer Escape, Icy Veins).

Dernier boss `SPOILER` :

- Catastrophe turalienne (*Dubious Tulidisaster*) : dégâts sur tous `[V]` (CGW, Gamer Escape, Icy Veins). Pointes au bord, saignement `[R]` (CGW ; BossMod : l'aire se réduit après la première).
- Taillade turalienne (*Screes of Fury*) : gros coup sur le tank `[V]`, en petit cercle `[R]` (CGW ; données : rayon 3).
- Bouncy Council, première fois : lignes selon les flèches bleues, dessinées tard `[V]` (CGW, Gamer Escape, Icy Veins, Game8). Devant et derrière `[R]` (Icy Veins). Nombre de copies : quatre (CGW), cinq (Gamer Escape) `[?]` ; la fiche ne le dit pas.
- Deuxième fois : flèches qui tournent, cercles ; aller dans le coin sans copie `[V]` (CGW, Gamer Escape). Une copie au centre et trois dans des coins `[R]` (Gamer Escape).
- Labyrinthe turalien (*Greatest Labyrinth*) : malédiction mortelle, atteindre le rond bleu en remontant les flèches depuis lui `[V]` (les quatre) ; on est ramené au centre, le rond est dans un coin `[V]` (CGW, Gamer Escape). Un seul chemin y mène `[R]` (Icy Veins). Case d'entrée, d'après les quatre tracés de BossMod (unités depuis le centre, est puis sud) `[R]` : rond (10, −10), entrée (−2, 6) ; rond (−10, −10), entrée (6, 2) ; rond (10, 10), entrée (2, −6) ; rond (−10, 10), entrée (−6, −2). Ce n'est donc jamais la case la plus proche du rond. Durée : 15 s (CGW), 18 s (Gamer Escape) `[?]` ; la fiche écrit « une quinzaine ». Croix violettes : poison `[R]` (CGW) ou dégâts `[R]` (Gamer Escape). Retour possible dès la malédiction levée `[V]` (CGW, Gamer Escape).
- Copies mélangées : deux cercles toujours voisins, les autres en ligne `[V]` (CGW, Gamer Escape). Une copie au centre : dès la première fois (Gamer Escape), plus tard (CGW) ; la fiche écrit « parfois ».
- Moist Summoning et Impact turalien (*Mighty Blorp*) : trois regroupements à la suite, chacun laisse une flaque `[V]` (les quatre), de plus en plus petite `[R]` (CGW ; données : 6, 5, 4). Les ranger le long d'un mur ou dans un coin `[R]` (Gamer Escape).
- Inondation turalienne (*Greatest Flood*) : poussée depuis un coin, éviter les flaques ; annulable `[V]` (les quatre). Distance : 15 unités `[R]` (BossMod).
- Chute turalienne (*Great Torrent*) : cercles l'un après l'autre jusqu'à couvrir la salle ; entrer dans le premier explosé ; cercle sur chaque joueur `[V]` (CGW, Gamer Escape, Icy Veins). Départ d'un coin, tour du bord puis centre ; attendre là où tombe le dernier `[R]` (Gamer Escape).

Consignes par rôle : les guides distinguent peu les rôles. « Soignez », « protégez-vous » et « attaquez de dos » ne font qu'expliquer ce qu'ils disent des dégâts et des zones.

Limites :

- Les schémas sont indicatifs `[?]` : la taille des zones et des salles suit les données et les mesures, mais la place des cônes, des cactus, des bombes, des copies, du rond bleu et des flaques, les couloirs touchés et le côté qui tire sont des exemples.
- Cactus avec les cônes : BossMod conseille de rester près du centre « to switch safespots » après seize cônes, ce qui suggère deux vagues de cônes ; aucun guide ne le dit `[?]`, non repris.
- L'ordre complet des attaques ne vient que de CGW et de Gamer Escape, à peu près d'accord ; la fiche n'en donne que les grandes lignes.
