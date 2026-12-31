# Sources — fiche d'instance : La Tour de Cristal - Monde des Ténèbres

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le raid date du patch 2.5 (janvier 2015). Les notes officielles de patch, de 2.5 à 7.58, ne signalent aucune refonte des combats : seuls des indices visuels ont été modifiés aux patchs 6.1 et 6.2 (voir `mdt-patchs`). Quatre guides tiers ont été lus : un wiki tenu à jour (Console Games Wiki), un guide court et récent (Thonky) et deux guides de 2015 écrits à la sortie du raid (FFXIV Info en anglais, Millenium en français). Aucun n'a été revérifié en jeu au patch 7.58.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 2.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/5c1240aaca8ec27ef35e960bb81a76d24bf1634c/ | 2026-12-31 | 2.5 | Officiel : ajout du raid, niveau, IL, effectif, durée, quête d'accès, PNJ, quête préalable, composition |
| Lodestone FR — notes des mises à jour 2.1 à 7.58 (136 pages) | liste : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | 2.1 à 7.58 | Officiel : toutes les pages ont été téléchargées et cherchées sur « Monde des Ténèbres » ; quinze le citent, voir `mdt-patchs` |
| Lodestone FR — notes de la mise à jour 5.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/c7292355899ba4a73a772acc2d349cb618657cfa/ | 2026-12-31 | 5.3 | Officiel : la série de la Tour de Cristal devient un préalable de l'épopée |
| Lodestone FR — notes de la mise à jour 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2026-12-31 | 6.1 | Officiel : indices visuels de certains mécanismes modifiés dans ce raid |
| Lodestone FR — notes de la mise à jour 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2026-12-31 | 6.2 | Officiel : animation de défaite d'un ennemi et indices visuels modifiés dans ce raid |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/7f0a3551ab6/ | 2026-12-31 | « mise à jour 7.58 » | Officiel : composition, niveau, synchronisation de niveau, durée ; ne donne ni la quête ni les boss |
| CGW — The World of Darkness | https://ffxiv.consolegameswiki.com/wiki/The_World_of_Darkness (lu en texte brut, `action=raw`) | 2026-12-31 | page actuelle (dit que la méthode ancienne de Cerbère a cédé la place à une autre « nowadays ») | Infobox, objectifs, trois passages, quatre boss, butin |
| CGW — The World of Darkness (Quest), pages des boss | `…/The_World_of_Darkness_(Quest)`, `…/Angra_Mainyu`, `…/Five-headed_Dragon`, `…/Cerberus`, `…/Cloud_of_Darkness` (`action=raw`) | 2026-12-31 | 2.5 (infobox) | Quête : donneur, lieu, coordonnées, quête précédente et suivante ; règle des tanks en alliance. Les pages des boss ne donnent ni coordonnées ni mécaniques |
| Thonky — The World of Darkness - Alliance Raid Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-world-of-darkness-duty | 2026-12-31 | page non datée ; cite *Arm's Length* et *Surecast* comme parades | Guide court : consignes par passage et par boss, places des équipes |
| FFXIV Info — Crystal Tower: The World of Darkness Raid (Xenor) | https://www.ffxivinfo.com/crystal-tower-the-world-of-darkness | 2026-12-31 | texte du patch 2.5 (parle de la 3.0 au futur) | Description des quatre boss à la sortie du raid ; rien sur les passages |
| Millenium (MGG) — Final Fantasy XIV : Le Monde des Ténèbres | https://www.millenium.org/guide/185827.html et `?page=2` à `5` | 2026-12-31 | publié le 6 mars 2015 (patch 2.5) | En français : salles intermédiaires et quatre boss ; les images n'ont pas été lues |
| Siliconera — How to Unlock The World of Darkness in FFXIV | https://www.siliconera.com/how-to-unlock-the-world-of-darkness-in-ffxiv/ | 2026-12-31 | 28 novembre 2023 | Déblocage : avoir fini la Tour de Syrcus, quête, donneur, coordonnées |
| XIVAPI v2, feuilles ContentFinderCondition, ContentFinderConditionTransient, ContentMemberType, InstanceContent, InstanceContentTextData, TerritoryType, Map, MapMarker, PlaceName, Quest, BNpcName, Action, Status (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, objectifs, carte et repères, formes et durées des attaques |
| XIVAPI v2, image de la carte | https://v2.xivapi.com/api/asset/map/l1r3/00 | 2026-12-31 | même version | La carte du raid, 2048 × 2048 |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Mission 111 ; quête 66030 |

Illisibles ou introuvables : Gamer Escape (403, anti-robot), GameSkinny (aucun guide de ce raid trouvé), Icy Veins. Les vidéos citées par CGW n'ont pas été regardées. Les quatre guides tiers ont des textes distincts (ordre, mots et détails différents) : leur accord vaut recoupement.

## mdt-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the World of Darkness | la Tour de Cristal - Monde des Ténèbres | ContentFinderCondition 111 |
| The World of Darkness (quête) | Le Monde des Ténèbres | Quest 66030 |
| Syrcus Tower (quête) | La Tour de Syrcus | Quest 67010 |
| The Light of Hope | Un avenir plus radieux | Quest 66031 |
| The Eye / The Nape / The Jaws | Îlet de l'Œil / Îlet des Cous / Îlet des Gueules | MapMarker 130:5, 130:7, 130:9 |
| The Vista / The Vermiculary / Plutonium / Pitch Black | Le Belvédère / Terrain de chasse / Plutonium / Le Trou noir | MapMarker 130:6, 130:8, 130:10, 130:12 |
| Dark Water / The Verge | La Marée noire / Les Limbes | MapMarker 130:4, 130:11 |
| Angra Mainyu | Angra Mainyu | BNpcName 3231 |
| final hourglass | sablier de la mort | BNpcName 3233 |
| Angra Mainyu's daewa | daeva d'Angra Mainyu | BNpcName 3300 |
| five-headed dragon | dragon à cinq têtes | BNpcName 3227 |
| dragon's head | tête de dragon | BNpcName 3305 |
| prominence | proéminence | BNpcName 3228 |
| dragonfire fly | draguêpe de feu | BNpcName 3229 |
| poison slime / toxic slime | gluant de poison / gluant toxique | BNpcName 3230, 3301 |
| Cerberus | Cerbère | BNpcName 3234 |
| gastric juice | suc gastrique | BNpcName 3237 |
| wolfsbane | tue-loup | BNpcName 3236 |
| stomach wall | paroi de l'estomac | BNpcName 3238 |
| unknown | inconnu | BNpcName 3235 |
| Cloud of Darkness | Nuage de Ténèbres | BNpcName 3240 |
| dark cloud / dark storm | nuage sombre / nuage ténébreux | BNpcName 3302, 3303 |
| hypercharged cloud | nuage palpitant | BNpcName 3241 |
| shadowlurker | rôdeur des ombres | BNpcName 3242 |
| garm | garm | BNpcName 3243 |
| two-headed dragon, sacrificed ninja, sacrificed kunoichi | dragon à deux têtes, shinobi sacrifié, kunoichi sacrifiée | BNpcName 3244, 3245, 3246 |
| Queen Scylla, forbidden gate, Thor, Jormungand, Xande's clone | reine Scylla, porte interdite, Thor, Jörmungand, clone de Xande | BNpcName 3247, 3298, 3248, 3249, 3250 |
| howling Atomos / moaning Atomos / roaring Atomos | gueule hurlante / gueule tonitruante / gueule vociférante | BNpcName 3380, 3381, 3382 |
| Atomos Prime | primo-atomos | BNpcName 3251 |
| sacrificed soldier | soldat sacrifié | BNpcName 3252 |
| Marrow Drain | Absorption de l'âme | Action 3340 à 3342 (cône de rayon 6, 3 s) |
| the Ram's Voice | Voix du bélier | Action 3343 (autour du lanceur, rayon 6, 3 s) |
| the Dragon's Voice | Voix du dragon | Action 3344 (rayon 30, 4,5 s) |
| Ancient Flare | Brasier ancien | plusieurs lignes ; celle de la reine Scylla n'a pas été identifiée |
| Void Call | Appel du néant | Action 3439 (15 s), 3524 (18 s) |
| Ancient Quaga | Méga Séisme ancien | Action 3412 (rayon 60, 5 s) |
| Double Vision | Vision double | Action 3272 (rayon 60, 2,5 s) |
| Sullen Gaze / Ireful Gaze | Vision de désolation / Vision de fureur | Action 3273, 3274 |
| Brand of the Sullen / Brand of the Ireful | Marque de la désolation / Marque de la fureur | Status 636, 637 (« les dégâts infligés par Vision de désolation / de fureur sont augmentés ») |
| Stare | Regard blême | Action 3280 (ligne longue de 60, large de 8) |
| Mortal Gaze | Regard mortel | Action 3281 (3 s), 3499 (4,5 s) |
| Doom | Glas | Status (plusieurs lignes) |
| Level 100 Flare | Brasier niveau 100 | Action 3275 (4,5 s), 3276 (rayon 12) |
| Level 150 Death | Mort niveau 150 | Action 3277 (4,5 s), 3278 (rayon 12) |
| White Breath | Souffle blanc | Action 3295 (cône de rayon 22, 3,5 s) |
| Breath of Light / Fire / Ice / Thunder / Poison | Souffle de lumière / de feu / de glace / de foudre / empoisonné | Action 3284 à 3288 (cercles de rayon 6) |
| Radiance | Irradiation | Action 3289 (rayon 60, 10 s) |
| Discordance | Dissonance | Action 3282 (rayon 60, incantation 25 s) |
| Fermata | Point d'orgue | Action 3283 (rayon 20) |
| The Last Song | Dernière rengaine | Action 2374, 2376 (rayon 60) ; ligne du raid non identifiée |
| Heat Wave | Canicule | Action 3294 (rayon 60, 1,5 s) |
| Pyretic | Pyromanie | Status 639 (« des dégâts de feu sont subis après chaque action ») |
| Suppuration | Morsure du feu | Status 375 |
| Deep Freeze | Congélation | Status 487 |
| Poison Resistance Up | Résistance au poison accrue | Status 640 |
| Shockwave | Onde de choc | Action 3416 (rayon 19, 4 s) |
| Slabber | Glaire fétide | Action 3241 (cercle de rayon 8, 3 s) |
| Mini (action) / Minimum (état) | Mini / Mini | Action 3249 (autour du lanceur, rayon 8, 3 s) ; Status 438 |
| Devour | Dévoration | Action 3242 (rayon 8) |
| Tail Blow | Queue ravageuse | Action 3246 (cône de rayon 9, 2 s) |
| Hound out of Hell | Charge infernale | Action 3247 (ruée large de 14, 3,5 s) |
| Sulphurous Breath | Sulfuro-souffle | Action 3250, 3251 (lignes larges de 6) |
| Ululation | Ululement | Action 3254 (rayon 80, 5 s) |
| Abandonment / Hysteria | Isolement / Hystérie | Status 646 (« le fait d'être séparé de ses camarades provoque l'effet Hystérie »), 296 |
| Reawakening | Résurrection | Action 3507 (incantation 50 s) |
| Zero-form Particle Beam | Rayon zéro absolu | Action 3297 (ligne longue de 60, large de 24, 2,5 s) |
| Feint Particle Beam | Rayon pénétrant | Action 3298 (cercle de rayon 8, 3,5 s), 3299 (rayon 3) |
| Particle Beam (des nuages palpitants) | Aura rayonnante | Action 3302 (rayon 60, incantation 20 s) |
| Black Thunder | Orage noir | Action 3304 (rayon 20) |
| Bad Breath | Mauvaise haleine | Action 3303 |
| Bleeding, Vulnerability Up, Heavy, Burns | Saignement, Vulnérabilité augmentée, Pesanteur, Brûlure | Status 642, 638, 630, 250 |
| Arm's Length, Surecast (actions de joueur) | Portée de bras, Stoïcisme | Action 7548, 7559 |

Non trouvés dans les données : le nom français des entraves de Cerbère (*Magicked Fetters*, *Open Fetters*, citées par CGW et Thonky) et celui de l'attaque à la part tournante d'Angra Mainyu (*Roulette* chez CGW ; les lignes « Roulette de la mort » de la feuille Action, 49787 à 49790, appartiennent à un contenu récent). La fiche les décrit sans leur donner de nom français. Une réplique du boss dans les données parle de « roulette de la mort » (InstanceContentTextData 7410).

## mdt-mission

- ContentFinderCondition 111 : niveau requis 50, niveau d'objet requis 90, `ItemLevelSync` 0 (pas de synchronisation du niveau d'objet), InstanceContent 30020, territoire 151, carte 184 (`l1r3/00`, une seule carte, SizeFactor 200) `[O]`.
- ContentMemberType 4 : 3 équipes de 8, par équipe 1 tank, 2 soigneurs, 5 DPS `[O]`. La Base de données d'Éorzéa dit la même chose, avec « Niveau 50 (synchronisation si le niveau est supérieur) » et un temps limite de 120 minutes `[O]`.
- Objectifs (InstanceContentTextData 7400 à 7406) `[O]` : Franchir l'îlet de l'Œil ; Vaincre Angra Mainyu ; Franchir l'îlet des Cous ; Vaincre le dragon à cinq têtes ; Franchir l'îlet des Gueules ; Vaincre Cerbère ; Vaincre le Nuage de Ténèbres. Le jeu nomme donc les quatre boss dans ses objectifs : aucun nom n'est masqué. Les lignes 7407 et 7408 (« Primo-atomos », « Pouvoir auto-régénérant ») sont des libellés de jauge ; les lignes 7409 à 7418 sont des répliques des boss, non reprises.
- La description officielle de la mission (ContentFinderConditionTransient 111) raconte l'intrigue : non reprise (SPOILER).
- CGW, infobox : niveau 50, IL 90, alliance, 120 minutes, patch 2.5, entrée à Mor Dhona (35.7, 20.0), roulette des raids en alliance `[R]`.
- CGW : comme les deux raids précédents, celui-ci ne synchronise pas le niveau d'objet, mais son IL d'entrée est bien plus proche du plafond du niveau 50 (IL 130) : la plupart des mécaniques doivent donc encore être jouées correctement, contrairement aux deux premiers raids `[R]`.
- CGW (page de la quête) : en raid en alliance, les trois tanks gardent leur posture de tank et il n'y a pas de second tank par équipe ; les équipes sont parfois forcées de se séparer `[R]`.
- FFXIV Info : raid pensé pour un groupe formé par l'Outil de mission, mais dont certaines mécaniques tuent ou font échouer le groupe si on les ignore `[R]`.

## mdt-deblocage

- Notes 2.5 `[O]` : raid ajouté ; disciples de la guerre ou de la magie de niveau 50 ; niveau d'objet requis 90 ou plus ; 24 joueurs (3 équipes complètes) ; 120 minutes ; quête d'accès « Le Monde des Ténèbres » (chroniques d'une nouvelle ère), donnée par Rammbroes à Mor Dhona (30, 12) ; condition : avoir terminé la quête « La Tour de Syrcus » ; composition exigée de 1 tank, 2 soigneurs et 5 DPS par équipe.
- XIVAPI, Quest 66030 « Le Monde des Ténèbres » : donnée par Rammbroes, Mor Dhona, niveau 50, genre de journal « Tour de Cristal », quête précédente 67010 « La Tour de Syrcus » ; quête suivante 66031 « Un avenir plus radieux » (qui cite 66030 en préalable) `[O]`.
- CGW (quête) : Rammbroes, Mor Dhona X:30.4 Y:12.1 ; précédente *Syrcus Tower*, suivante *The Light of Hope* ; étapes : parler à deux PNJ, entrer dans le raid, revenir parler à Rammbroes `[R]`. Siliconera : il faut avoir fini la Tour de Syrcus, puis prendre la quête auprès de Rammbroes à Mor Dhona (X:30.4, Y:12.1) ; le déblocage est bien plus court que celui des deux premiers raids `[R]`. Millenium : « quelques aller-retours et discussions » `[R]`. Recoupé `[V]`.
- CGW, infobox : la mission est dans l'Outil de mission, catégorie des raids en alliance de A Realm Reborn ; FFXIV Info parle d'une alliance formée par l'Outil de mission `[R]`.
- Notes 5.3 `[O]` : depuis la refonte des quêtes de A Realm Reborn, la suite de l'épopée demande d'avoir fini la chronique d'une nouvelle ère « Un avenir plus radieux » de la série « Tour de Cristal » ; cette quête suit « Le Monde des Ténèbres » : les trois raids sont donc un passage obligé.
- CGW (quête) : en raid en alliance, les trois tanks gardent leur posture de tank et il n'y a pas de second tank par équipe ; les équipes sont parfois forcées de se séparer `[R]`.

## mdt-patchs

Recherche de « Monde des Ténèbres » dans les 136 pages de notes officielles `[O]` :

- 2.5 : ajout du raid (voir `mdt-deblocage`) ; butin limité à une fois par semaine. 2.51 : quatre défauts du combat de Cerbère corrigés (écran noir, état Mini, état de transport, tue-loups sans fin). 2.55 : limite hebdomadaire du butin levée.
- 3.0, 3.01, 3.1, 3.2, 3.26, 3.45 : récompenses, recyclage, points d'expérience, rouleaux d'orchestrion ; un défaut d'affichage du dragon à cinq têtes (3.01) et un défaut de la gueule tonitruante (3.45) corrigés.
- 4.1 : le raid figure dans les missions concernées par un changement de l'Outil de mission (équipe réduite : trois équipes d'au moins un personnage).
- 5.3 : voir `mdt-deblocage`. 5.4 : apparence de Cerbère corrigée après qu'il a brisé ses chaînes.
- 6.1 : « les indices visuels associés à certains mécanismes ont été modifiés » dans quatre missions, dont celle-ci.
- 6.2 : dans ce raid, « l'animation lors de la défaite d'un ennemi a été modifiée » ; indices visuels modifiés dans six missions, dont celle-ci.
- 6.5 : les hausses de points d'expérience des raids en alliance ne concernent pas les trois raids de la Tour de Cristal. 7.0 : le raid est rangé dans « Raids en alliance (A Realm Reborn) ».
- Aucune note ne parle d'une refonte des combats, d'un boss retouché ni de Renforts. Les guides de 2015 valent donc encore pour les mécaniques, sous réserve des indices visuels changés en 6.1 et 6.2, que les notes ne détaillent pas.

## mdt-salles

- Carte `l1r3/00` et ses repères nommés (MapMarker 130:4 à 130:12), positions en % de l'image (pixels ÷ 20,48) `[O]` : La Marée noire (49.9, 94.9), Îlet de l'Œil (42.3, 87.4), Le Belvédère (35.6, 78.9), Îlet des Cous (62.7, 75.9), Terrain de chasse (69.4, 67.3), Îlet des Gueules (50.0, 53.1), Plutonium (50.0, 30.2), Les Limbes (50.0, 19.0), Le Trou noir (20.5, 10.8). Les repères sont ceux des libellés, posés près des salles ; les centres des salles ont été relevés à l'œil sur l'image.
- La carte dessine un seul chemin : une petite plate-forme d'entrée au sud, puis quatre salles rondes reliées par des couloirs (Œil, Belvédère, Cous, Terrain de chasse), un couloir courbe vers le nord, trois plates-formes rondes disjointes (Îlet des Gueules), un couloir, une salle rectangulaire (Plutonium), un couloir (Les Limbes), et une salle ronde isolée au nord-ouest (Le Trou noir) `[O]`.
- Les trois passages portent le nom de leur salle dans les objectifs du jeu : leur place est sûre `[O]`.
- Aucune source ne situe les boss sur la carte. Leurs salles sont déduites de l'ordre des objectifs et du chemin unique `[?]` : Angra Mainyu au Belvédère (entre l'Œil et les Cous), le dragon à cinq têtes au Terrain de chasse (entre les Cous et les Gueules), Cerbère au Plutonium, le Nuage de Ténèbres au Trou noir. Deux indices vont dans ce sens : Thonky parle des « piliers dans les coins » de la salle de Cerbère (la seule salle à coins est le Plutonium) et tous les guides décrivent le Nuage de Ténèbres au bord d'une arène ronde dont il fait le tour.
- Aucune source ne décrit le trajet. Le tracé de la fiche suit les couloirs de la carte ; les sauts entre les plates-formes des Gueules et le passage vers le Trou noir, que la carte ne relie à rien, sont figurés par des segments droits `[?]`. Thonky dit seulement qu'après les Gueules, des cercles lumineux mènent à l'escalier de la zone suivante `[R]`.

## mdt-oeil

Premier passage, l'îlet de l'Œil (*The Eye*).

- CGW : trois garms ; les tanks les regroupent. Absorption de l'âme (*Marrow Drain*) : petit cône annoncé. Deux attaques qu'on peut interrompre : Voix du bélier (*the Ram's Voice*), zone autour du garm non annoncée, et Voix du dragon (*the Dragon's Voice*), anneau non annoncé. Trois grandes zones persistantes couvrent presque toute la salle et infligent Brûlure à qui y entre `[R]`.
- Thonky : Voix du bélier : s'éloigner ; Voix du dragon : se mettre sous le monstre ; tanks et DPS à distance essaient d'interrompre les deux `[R]`.
- Millenium : trois chimères nommées Garm, Voix du Dragon et Voix du Bélier, trois grandes zones qui occupent une grande partie de la pièce ; un endroit sûr subsiste au milieu selon l'endroit où les chimères sont tenues `[R]`.
- Données du jeu : Voix du bélier est une zone autour du lanceur (rayon 6, 3 s), Voix du dragon une zone de rayon 30 (4,5 s) `[O]`.
- Seconde vague. CGW : quatre shinobis sacrifiés, deux kunoichis sacrifiées et un dragon à deux têtes, sans mécanique notable, à regrouper et à tuer. Millenium : un dragon à deux têtes et des shinobis, à regrouper au centre et à tuer en zone `[V]`.
- Recoupé `[V]` : trois garms, les deux Voix et leur parade, les grandes zones au sol, la seconde vague.

## mdt-angra

Premier boss, Angra Mainyu. Quatre guides.

- Placement. Thonky : les tanks tournent le boss dos aux autres joueurs, personne devant lui. Millenium : personne devant le boss sauf le tank qui le tient, à cause d'un rayon vert en ligne droite devant lui ; le tenir au milieu de la salle, parce que la séparation de Vision double passe toujours par le boss `[V]`. Données : Regard blême (*Stare*), ligne longue de 60 et large de 8 `[O]`.
- Vision double (*Double Vision*). CGW : le sol se partage en rouge et blanc ; le blanc donne un effet « Sullen », le rouge un effet « Ireful », cumulables ; changer de couleur d'une fois sur l'autre remet le compte à 1 ; à 2 cumuls on prend environ 2 500 points de dégâts, à 3 on meurt. FFXIV Info : la ligne de partage est dans l'axe avant-arrière du boss ; la première fois on se place où l'on veut ; il suffit d'alterner ; une troisième fois sur la même couleur tue sauf un tank. Thonky : se placer sur la couleur qui ne correspond pas à son effet en cours. Millenium : ne jamais prendre deux fois de suite le même effet ; rester près de la ligne de partage `[V]`. Noms français des effets : Marque de la désolation, Marque de la fureur `[O]`.
- Regard mortel (*Mortal Gaze*). CGW : quiconque regarde le boss reçoit Glas (*Doom*), qui tue en 10 secondes ; on l'enlève en se plaçant sur celle des quatre plates-formes rondes qui est allumée ; se détourner pendant l'incantation évite l'effet. FFXIV Info : même chose, le cercle blanc tourne entre quatre emplacements. Thonky : se détourner avant la fin de l'incantation, sinon cercle lumineux. Millenium : se retourner avant la fin de l'incantation, pas trop tôt ; les plates-formes lumineuses tournent `[V]`.
- Brasier niveau 100 (*Level 100 Flare*) et Mort niveau 150 (*Level 150 Death*). CGW : une boule rouge (ou violette) apparaît sur un joueur avec un cercle au sol de la même couleur, et plusieurs joueurs lui sont liés ; il faut sortir du cercle ; rouge : gros dégâts à tous ceux du cercle si leur nombre est pair ; violet : mort de tous ceux du cercle si leur nombre est un multiple de 3. Thonky : cercle orange ou violet ; le joueur marqué ne bouge pas, les joueurs liés sortent du cercle ; orange : effet Suppuration si le nombre est pair ; violet : mort si le nombre est divisible par 3. FFXIV Info dit l'inverse des deux premiers : il faudrait un nombre pair de joueurs dans le cercle pour le Brasier et un multiple de 3 pour la Mort, tout autre nombre tuant ceux du cercle ; il conclut que le plus simple est que tout le monde sorte du cercle, sauf le joueur immobilisé. Millenium : un joueur est entravé, d'autres lui sont liés, il faut impérativement sortir de la large zone `[V]` pour la consigne (sortir du cercle) ; la règle de calcul est contradictoire d'un guide à l'autre (CGW et Thonky contre FFXIV Info) et les effets diffèrent `[?]`. Données : cercles de rayon 12, incantation 4,5 s `[O]`.
- Sabliers. CGW (*Roulette*) : un doigt et un cône tournent dans la salle quand quatre sabliers de la mort (*Final Hourglass*) apparaissent au bord ; les tuer un par un ; ne pas rester dans le quart allumé quand le dernier meurt ; si les quatre sont tués, on peut encore sortir de ce quart. FFXIV Info : c'est une course : si les quatre sabliers ne sont pas tués avant l'arrêt du motif, tous ceux du cône meurent ; s'ils le sont, le motif s'arrête aussi mais on peut en sortir. Thonky : détruire vite les sabliers ; le boss attaque ensuite le quart marqué, en sortir. Millenium : quatre sabliers de la mort autour de la salle ; la zone ne s'arrête que quand le dernier sablier est mort ou qu'on a trop tardé ; ne pas y rester, sinon on est entravé puis tué ; la séquence revient une seconde fois `[V]`.
- Renforts. CGW : les renforts doivent être tués, sinon gros dégâts sur tout le raid. Thonky : quand les daevas d'Angra Mainyu apparaissent, les viser jusqu'à leur mort. Millenium : deux daevas apparaissent juste après les sabliers ; les étourdir quand ils incantent Paralysie. FFXIV Info : deux renforts faibles, sans danger, à tuer vite `[V]` pour « les tuer » ; leur danger diffère (CGW contre FFXIV Info) `[?]` ; aucun guide ne dit quel tank les tient.

## mdt-cous

Deuxième passage, l'îlet des Cous (*The Nape*).

- CGW : la reine Scylla lance Brasier ancien (*Ancient Flare*), dégâts sur tout le raid s'il n'est pas interrompu. Six portes interdites (*Forbidden Gate*) apparaissent, trois à l'ouest et trois à l'est, et incantent lentement Appel du néant (*Void Call*) ; une porte qui finit son incantation devient un Thor, sans mécanique notable. Ensuite un faux coffre apparaît : ouvert, il devient un clone de Xande, qui lance Méga Séisme ancien (*Ancient Quaga*), à interrompre aussi ; six nouvelles portes, dont deux plus grandes, qui deviennent un Jörmungand si on ne les tue pas à temps ; le Jörmungand non plus n'a pas de mécanique notable `[R]`.
- Thonky : tanks ou joueurs à distance interrompent Brasier ancien ; viser les portes interdites dès qu'elles apparaissent ; toucher le coffre au milieu fait apparaître le clone de Xande, à battre de la même façon `[R]`.
- Millenium : la reine Scylla attend au centre, sans ses orbes ; Sombre Miracle et Brasier, ce dernier à réduire au silence car ses dégâts sont importants ; trois portails apparaissent à droite et à gauche et incantent pour faire venir des monstres : en détruire le plus possible ; à la seconde série, détruire au moins le portail du centre, qui fait venir un ennemi plus gênant `[R]`.
- Recoupé `[V]` : Brasier ancien à interrompre, portes à tuer avant la fin de leur incantation, coffre puis clone de Xande. Les points cardinaux de CGW n'ont pas été reportés sur la carte.

## mdt-dragon

Deuxième boss, le dragon à cinq têtes. Quatre guides.

- Placement. Thonky : les tanks emmènent le dragon au bord de la salle et le tiennent dos aux autres joueurs. Millenium : le tenir le plus au nord de la salle, dos au groupe ; au milieu, son Souffle blanc couvrirait une grande partie de la salle `[V]`. Données : Souffle blanc (*White Breath*), cône de rayon 22 `[O]`.
- Glace. CGW : un tourbillon blanc rond au sol : s'en éloigner ; qui y entre subit Congélation plusieurs secondes, sans pouvoir bouger ni agir ; la zone s'agrandit si elle touche un joueur. FFXIV Info : un repère sur un joueur, puis un cercle au sol qui gèle et s'agrandit plusieurs fois ; il peut y en avoir plusieurs. Thonky : s'éloigner le plus possible des cercles gelés, sans passer devant le boss. Millenium : la zone de glace grandit à deux reprises `[V]`.
- Poison. CGW : un cercle orange laisse une flaque de poison d'où sortent des gluants de poison ; les tuer, sinon ils fusionnent et réduisent tout le raid au silence (*The Last Song*) ; leur mort donne une résistance au poison ; un joueur au moins se tient dans la flaque pour empêcher d'autres gluants de sortir et de devenir un gluant toxique, qui explose (*Fermata*). Thonky : tuer le gluant de poison en restant près de lui ; son explosion donne Résistance au poison accrue aux joueurs proches, qui vont alors dans la flaque pour la faire disparaître ; sinon un gluant toxique apparaît et réduit tout le monde au silence. FFXIV Info : tuer un gluant laisse une flaque où un joueur se tient pour empêcher d'autres gluants ; sinon ils fusionnent en gluant toxique (silence et gros dégâts). Millenium : tuer vite le gluant de poison, qui donne en mourant un bonus de résistance au poison aux joueurs proches, utile pour se tenir dans la zone de poison et empêcher d'autres gluants `[V]` pour l'essentiel (tuer le gluant près de soi, puis un joueur dans la flaque) ; l'ordre exact et ce que fait chaque gluant diffèrent `[?]`.
- Proéminences. CGW : des cercles rouges au sol puis des boules : les tuer au plus vite avant qu'elles n'explosent (*Radiance*) ; dégâts et Vulnérabilité augmentée. FFXIV Info : sinon environ 2 000 points de dégâts à tout le raid ; une explosion se supporte, plusieurs peuvent faire échouer. Thonky, Millenium : les viser dès qu'elles apparaissent `[V]`.
- Draguêpe de feu. CGW : une draguêpe impossible à cibler se lie à un joueur et lui inflige un effet cumulable (*Suppuration*) qui réduit sa vie maximale ; il doit toucher un autre joueur pour lui passer le lien avant d'en mourir. Thonky : elle sort d'un cercle de feu, se lie au joueur le plus proche ; on passe le lien en traversant un autre joueur, puis on en est protégé 30 secondes ; continuer à se le passer. Millenium : à trois cumuls le joueur meurt ; se faire des passes jusqu'à ce que la draguêpe disparaisse. FFXIV Info : même principe `[V]`.
- Marque de regroupement. CGW : le boss marque un joueur ; trois à cinq joueurs se regroupent sur lui pour partager les dégâts, sinon il prend 9 999 points de dégâts. FFXIV Info (*Breath of Thunder*) : repère violet, environ 10 000 points de dégâts partagés ; se tenir près d'un ou deux joueurs. Millenium : symbole bleu, un éclair tombe sur le joueur marqué ; se regrouper autour de lui `[V]`.
- Marque d'écart. Thonky : un repère qui tourne au-dessus de la tête : aller au bord, loin des autres. Millenium : une marque en forme de soleil : s'éloigner le plus possible de son porteur pour ne pas être projeté en l'air `[V]`.
- Dissonance (*Discordance*). CGW : pendant l'incantation, tuer les 5 têtes supplémentaires qui apparaissent, avec des attaques de zone, sinon tout le raid meurt ; peut revenir. FFXIV Info : quatre têtes supplémentaires ; échec si on ne les tue pas avant la fin, mais on survit avec une seule tête restante ; arrive en général deux fois. Thonky : un cercle lumineux autour du boss ; attaques de zone sur la tête du milieu pour toucher toutes les têtes. Millenium : toutes les têtes deviennent ciblables ; les tuer vite, sous peine d'échec `[V]` ; le nombre de têtes (4 ou 5) diffère `[?]`. Données : incantation de 25 secondes `[O]`.
- Canicule (*Heat Wave*). CGW : quand la vie du boss est basse ; pendant 5 secondes, chaque action inflige 500 points de dégâts : ne plus bouger ni attaquer. FFXIV Info : 500 points par action ou déplacement ; lancé sur tout le monde. Millenium : effet Pyromanie pendant cinq secondes ; la moindre action, déplacement compris, blesse ; cesser toute action `[V]`. Données : Pyromanie, « des dégâts de feu sont subis après chaque action » `[O]`.

## mdt-gueules

Troisième passage, l'îlet des Gueules (*The Jaws*).

- CGW : trois ennemis, *Howling Atomos* à gauche, *Moaning Atomos* au centre, *Roaring Atomos* à droite. Chaque équipe va sur une plate-forme isolée : A à gauche, B au milieu, C à droite. Les trois ennemis égalisent leur vie par moments : ils meurent ensemble `[R]`.
- Thonky : équipe A sur le point lumineux de gauche, B sur celui du milieu, C sur celui de droite `[R]`. Millenium : trois gueules géantes sur trois arènes, chaque équipe gagnant la sienne par les tremplins au sol `[R]`. Répartition A gauche, B milieu, C droite : recoupée `[V]`. Noms français : gueule hurlante, gueule tonitruante, gueule vociférante `[O]`.
- Millenium : la vie de la gueule remonte d'un coup chaque fois qu'elle tombe à zéro : un atomos sacrifie sa propre vie, montrée par la barre rouge de la liste d'objectifs, pour soigner les gueules ; il faut donc les « tuer » plusieurs fois `[R]`. Les données du jeu ont en effet deux libellés de jauge, « Primo-atomos » et « Pouvoir auto-régénérant » `[O]`.
- Aspiration. CGW : un joueur au hasard reçoit un viseur ; la gueule lance sur lui un cône non annoncé qui aspire ceux qu'il touche, puis les recrache sur l'anneau du bas, ce qui renforce la gueule ; l'idéal est que le joueur marqué saute sur l'anneau du bas et que les autres s'écartent de lui. Thonky : marqué, s'écarter des autres et sauter du bord ; les autres vont au bord opposé en restant sur la plate-forme. Millenium : descendre au niveau inférieur dès qu'on est marqué `[V]`.
- Remonter. CGW : un joueur du haut se place sur le cercle blanc lumineux pour activer le tremplin qui fait remonter ceux du bas ; si tous les joueurs de l'alliance sont coincés en bas, c'est l'échec. Thonky : si un cercle s'allume sur la plate-forme, s'y tenir, ce qui permet à un joueur du bas de remonter ; il faut toujours au moins un joueur sur une plate-forme, sinon le combat recommence. Millenium : dans chaque zone des dalles s'allument et quelqu'un doit toujours marcher dessus : elles activent les tremplins des autres équipes `[V]` ; savoir si la dalle sert sa propre équipe ou les autres diffère `[?]`.
- Onde de choc (*Shockwave*). CGW : repoussement non annoncé ; se tenir juste sous la gueule, dans la flaque violette, sinon on est projeté en bas ; Portée de bras (*Arm's Length*) ou Stoïcisme (*Surecast*) l'empêchent. Thonky : se tenir sous la gueule ou utiliser une action qui empêche le repoussement. Millenium : être au centre de l'arène `[V]`. Données : rayon 19, incantation 4 s `[O]`.
- Soldat sacrifié. CGW : un soldat sacrifié apparaît sur chaque plate-forme, à tuer ; un disque jaune tournant traverse la plate-forme, à éviter. Thonky : tuer le soldat sacrifié arrête le cercle tournant. Millenium : s'occuper du soldat sacrifié qui revient régulièrement `[V]`.
- Position des trois plates-formes sur la carte : trois cercles, deux côte à côte au sud et un au nord. « Gauche, milieu, droite » est reporté ainsi : A au sud-ouest, B au nord, C au sud-est, vu du couloir d'arrivée au sud `[?]`.

## mdt-cerbere

Troisième boss, Cerbère. Quatre guides.

- Attaques. Thonky : boss dos au groupe, personne devant ; personne derrière non plus, à cause d'un cône arrière. CGW (*Tail Swipe*), FFXIV Info (*Tail Blow*) : cône derrière lui. Charge infernale (*Hound out of Hell*) : FFXIV Info, Thonky, Millenium : ruée dans la direction où il regarde, gros dégâts ; regarder de quel côté il se tourne. Sulfuro-souffle (*Sulphurous Breath*) : ligne devant lui, dans trois directions (FFXIV Info seul) `[V]` sauf le Sulfuro-souffle `[R]`. Données : Queue ravageuse, cône de rayon 9 ; Charge infernale, large de 14 `[O]`.
- Libération. FFXIV Info : Cerbère brise ses chaînes à 90 % de sa vie, frappe alors plus vite et plus fort ; le but est de le renchaîner au plus vite. CGW : une fois déchaîné, il faut qu'un groupe entre dans son ventre `[V]`.
- Entrer dans le ventre. Thonky : un joueur marqué d'un viseur laisse un suc gastrique là où il se tient ; s'en écarter et ne pas l'attaquer ; un autre joueur est marqué d'un grand cercle, qu'il ne faut pas superposer au suc gastrique ; l'attaque laisse une flaque violette ; se tenir près du suc gastrique pour être rapetissé, puis dans la flaque violette pour être mangé ; sans l'effet Mini, la flaque tue. Millenium : Cerbère cible un joueur au hasard, un suc gastrique apparaît là où il a été touché ; se placer dans sa zone pour être rétréci ; puis aller dans la zone mauve laissée par Glaire fétide (*Slabber*) ; sans Mini, on est tué. CGW, FFXIV Info : même enchaînement, même avertissement `[V]`.
- Dans le ventre. CGW : tuer les ennemis sur la paroi. Thonky : ignorer les inconnus (*Unknown*) et viser la paroi de l'estomac. FFXIV Info : les parois de l'estomac sont faibles et n'attaquent pas ; deux ennemis sont là aussi. Millenium : le tank tient les ennemis pendant que les DPS frappent les parois ; tout le monde est recraché ensuite `[V]`.
- Chaînes. CGW : les ennemis du ventre morts, Cerbère s'affaisse ; ceux du dehors rattachent les deux chaînes aux entraves ouvertes (*Open Fetters*) de ses flancs en interagissant avec elles ; ne pas garder une chaîne trop longtemps. Thonky : interagir avec les entraves (*Magicked Fetters*) des piliers dans les coins ; chaîne en main, revenir à Cerbère et interagir avec l'une des deux entraves ouvertes, de part et d'autre de lui ; les deux doivent être fermées. FFXIV Info : le renchaîner avant la fin de son incantation de *Reawakening*, sinon ses cumuls de vitesse font échouer le raid. Millenium : courir au fond de la pièce activer le mécanisme des chaînes, puis jusqu'au boss avant la fin de Résurrection ; tenir Cerbère près de cet endroit `[V]`. Données : Résurrection, incantation de 50 secondes `[O]`.
- CGW : s'il reste moins de 5 joueurs vivants dehors, Cerbère recrache aussitôt ceux du ventre sans s'affaisser (d'après une vidéo citée) `[R]`.
- Tue-loups. CGW : dangereux s'ils ne sont pas tenus par un tank, leur attaque est un grand cône de poison. Thonky : un tue-loup apparaît pour ceux du dehors ; les tanks l'attirent. FFXIV Info : plusieurs tue-loups au fil du combat, qui débordent le groupe si on les laisse `[V]`.
- Qui fait quoi. FFXIV Info, Millenium : la répartition annoncée en début de combat est « A = adds, B = belly, C = chains » : l'équipe A tue les tue-loups, l'équipe B entre dans le ventre, l'équipe C tient Cerbère et remet les chaînes. CGW : la décrit aussi, mais dit que la méthode aujourd'hui courante est autre : tous les DPS se font avaler, avec un seul soigneur, ce qui est plus rapide et plus sûr ; la méthode « A, B, C » n'est à suivre que si le groupe y tient. Thonky : ce sont les DPS qui se font rapetisser et manger. Un commentaire de lecteur sous le guide de Millenium (2015) décrit déjà la méthode « tous les DPS dedans », mais sans aucun soigneur ni tank dans le ventre, alors que CGW y envoie un soigneur `[R]` : deux méthodes, selon l'époque et le groupe.
- Ululement (*Ululation*). CGW : un rugissement ; les joueurs qui ne sont pas près d'autres joueurs sont apeurés 15 secondes. FFXIV Info : peur pour qui n'est pas près d'un autre joueur. Thonky : marqué d'un grand orbe au-dessus de la tête, on reçoit Isolement (*Abandonment*) : se tenir près d'un joueur de son équipe avant la fin du compte, sinon Hystérie, le personnage court au hasard sans pouvoir agir. Millenium : Ululement donne Isolement, qui devient Hystérie si l'on est seul `[V]`. Données : Isolement, « le fait d'être séparé de ses camarades provoque l'effet Hystérie » `[O]`.
- Place des piliers à entraves : « dans les coins » (Thonky), « au fond de la pièce » (Millenium) : non reportée sur la carte `[?]`.

## mdt-nuage

Dernier boss, le Nuage de Ténèbres. Quatre guides.

- Placement. FFXIV Info : le boss est au bord de l'arène et on ne peut pas le déplacer ; il change de place tout seul autour de l'arène. Millenium : c'est lui qui se déplace autour de la zone ; tout le monde reste sur les bords, assez près de lui. CGW : son attaque de base sur le tank est puissante et laisse des dégâts sur la durée. Thonky : le joueur en tête de l'inimitié demande plus de soins, à cause de Saignement et de l'attaque de base `[V]`.
- Rayon zéro absolu (*Zero-form Particle Beam*). CGW : chaque fois que le boss change de place autour de l'anneau, il tire un énorme rayon par le centre de l'arène, sans annonce au sol ; quand il disparaît, aller aussitôt sur les côtés ; donne Vulnérabilité augmentée. FFXIV Info : il tire vers le côté opposé ; ne pas rester au milieu. Thonky : quand le boss disparaît, regarder où il reparaît et ne pas rester devant lui. Millenium : rayons tirés en ligne droite `[V]`. Données : ligne longue de 60 et large de 24 `[O]`.
- Rayon pénétrant (*Feint Particle Beam*). CGW : un joueur au hasard reçoit un viseur rouge ; des explosions le poursuivent à la vitesse de course et blessent ses voisins ; chacune ajoute Vulnérabilité augmentée, s'arrêter tue vite ; courir vers le bord, loin des autres. Thonky : aller au bord le plus proche et courir le long du bord. FFXIV Info : s'éloigner, au besoin avec Sprint. Millenium : courir vers l'arrière ; se tenir au bord laisse le champ libre `[V]`.
- Comètes. CGW : des comètes tombent sur des cercles jaunes ; au moins un joueur dans chacun avant l'impact, sinon dégâts moyens sur tout le raid (plusieurs cercles vides font échouer) ; le joueur du cercle prend un petit coup. Thonky : cinq cercles, au moins un joueur dans chacun, plusieurs fois dans le combat. FFXIV Info : météores, tous les cercles couverts par au moins un joueur. Millenium : une seule personne par cercle suffit et vaut mieux `[V]`.
- Nuages. CGW : à mi-combat le sol s'allume ; des nuages sombres (petits) et des nuages ténébreux (grands) apparaissent : les tuer avant que le boss ne les mange, chaque petit lui donne un cumul de dégâts, chaque grand trois ; trop de cumuls font échouer ; les nuages peuvent être ralentis par Pesanteur, et un joueur placé entre eux et le boss leur donne cet effet ; ensuite une attaque sur tout le raid. Thonky : les nuages naissent de l'autre côté de l'arène et flottent vers le boss ; se mettre sur leur chemin les ralentit. FFXIV Info : le boss devient insensible ; les grands ont environ trois fois la vie des petits ; les cumuls décident des dégâts de l'attaque finale. Millenium : le boss ne subit plus de dégâts ; se tenir devant les nuages les ralentit beaucoup ; à trois cumuls c'est déjà critique ; se regrouper près des soigneurs pour l'attaque finale `[V]`.
- Rôdeurs des ombres. CGW : si le raid frappe très peu fort, ils apparaissent avant la phase des nuages ; un ou deux coups les font disparaître ; ils donnent de nombreux effets néfastes à qui s'approche (comme la Mauvaise haleine d'un morbol) ; laisser faire les DPS à distance ; laissés en vie, ils lancent Orage noir (*Black Thunder*). FFXIV Info : un coup les fait disparaître ; DPS à distance. Millenium : ils apparaissent peu après la phase des nuages ; il ne faut pas les tuer mais seulement les frapper `[V]` pour la consigne ; le moment où ils apparaissent diffère `[?]`.
- Nuages palpitants. CGW : trois nuages palpitants (*Hypercharged Cloud*) en triangle, chacun dans un contour carré ; au bout de quelques secondes on ne peut plus les blesser de l'extérieur : entrer dans un des contours et tuer le nuage ; A, B et C ont chacun le leur, parfois marqué d'avance au sol, mais une répartition égale n'est pas indispensable ; s'ils ne sont pas tués avant la fin de *Particle Beam*, ils explosent. Thonky : trois hexagones ; l'équipe A va dans celui du sud-ouest, B dans celui du nord, C dans celui du sud-est. FFXIV Info : le boss disparaît ; chaque équipe va vers un nuage avant que la barrière ne se ferme. Millenium : trois nuages en triangle ; se dépêcher avant la barrière ; les marques au sol varient selon les groupes, l'important est de ne pas être tous sur le même `[V]` ; la répartition sud-ouest, nord, sud-est ne vient que de Thonky `[R]`. Données : Aura rayonnante, incantation de 20 secondes `[O]`.
- Thonky : après les nuages palpitants, le boss reparaît et tire de nouveau ; ne pas rester devant lui. Millenium : toutes ces phases reviennent une seconde fois `[R]`.

## mdt-limites

- Rien n'a été vérifié en jeu au patch 7.58. Les indices visuels modifiés aux patchs 6.1 et 6.2 ne sont décrits par aucune note : les couleurs et formes des repères viennent des guides, dont deux datent de 2015.
- Les salles des quatre boss et le tracé du trajet sont des déductions (voir `mdt-salles`) `[?]`.
- Les schémas sont indicatifs : places des équipes aux Gueules et aux nuages palpitants, orientation de la salle de Cerbère, côté des couleurs de Vision double `[?]`.
- Noms français non trouvés : entraves de Cerbère, attaque à la part tournante d'Angra Mainyu (voir `mdt-noms`).
