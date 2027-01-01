# Sources — fiche d'instance : Rêve électrique de Stigma-4

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Rêve électrique de Stigma-4 (*the Stigma Dreamscape*) est un donjon facultatif sorti avec Endwalker (6.0). Une seule version. Les notes officielles françaises de 6.0 à 7.58 listées sur la page du journal des mises à jour ont été fouillées (« Stigma-4 », nom de la quête). Ce qui a changé `[O]` : ciblage de deux attaques du premier boss corrigé (6.08) ; cibles au sol mal placées corrigées dans « certains combats de boss » (6.1) ; plafond d'équipement de 600 et passage de « expert » à « donjons nv 90 » (6.2). Aucun autre changement de combat signalé : absence de mention, pas une confirmation.

**SPOILER.** Ce fichier nomme le premier boss, la quête, son PNJ et les parties du donjon. La fiche masque le nom du premier boss et ne nomme ni la quête, ni le PNJ, ni les lieux. Les répliques et l'intrigue données par CGW ne sont pas reprises.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — page de la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/25f8ec27427/ | 2027-01-01 | « Version : mise à jour 7.58 » | Officiel : nomme les trois boss, récompenses |
| Lodestone FR — notes de la mise à jour 6.08, 6.1, 6.2, 7.0 et 7.2 (et toutes les autres de 6.0 à 7.58) | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 6.0 à 7.58 | Officiel : corrections, plafond, missions aléatoires |
| Console Games Wiki (CGW) — The Stigma Dreamscape | https://ffxiv.consolegameswiki.com/wiki/The_Stigma_Dreamscape (`action=raw`) | 2027-01-01 | 6.0 (infobox), non daté | Objectifs, attaques, coffres |
| CGW — Where No Loporrit Has Gone Before | même site | 2027-01-01 | 6.0 | Quête, condition |
| Gamer Escape — The Stigma Dreamscape | https://gamerescape.com/2021/12/22/ffxiv-endwalker-guide-level-90-dungeon-6th-zone/ | 2027-01-01 | 22 décembre 2021 (6.0) | Groupes d'ennemis, attaques dans l'ordre |
| Gamer Guides — trois pages, une par boss | https://www.gamerguides.com/final-fantasy-xiv-endwalker/guide/dungeons/the-stigma-dreamscape/proto-omega-boss-the-stigma-dreamscape (et les deux suivantes) | 2027-01-01 | publié en janvier 2022, modifié en septembre 2022 | Le plus détaillé : placement, rôle par rôle |
| TheGamer — The Stigma Dreamscape Dungeon Guide | https://www.thegamer.com/final-fantasy-14-endwalker-stigma-dreamscape-dungeon-guide-walkthrough/ | 2027-01-01 | 21 décembre 2021 (6.0) | Quête, attaques des trois boss |
| Game8 (japonais) — スティグマ・フォーの攻略方法 | https://game8.jp/ff14/417348 | 2027-01-01 | mis à jour en novembre 2025 | Attaques, placement |
| FF14予習室 (japonais) | https://ru-eka.com/archives/10253 | 2027-01-01 | 6 janvier 2022 (6.0) | Explication pour débutants |
| GAMEONLIFE (japonais) | https://gemajolife.net/ff14/ff14kouryaku/10002 | 2027-01-01 | décembre 2021, modifié en janvier 2023 | Attaques, ordre ; « pas de personnages du jeu » |
| ゆいのゲーム日記 (japonais) | https://yuigame.com/2022/01/12/ff14-capture-stigma-for-gimmick-commentary/ | 2027-01-01 | 12 janvier 2022 (6.0) | Attaques, ordre |
| 攻略の虎 (japonais) | https://final-fantasy.cc/14/id/dungeon/stiguma.php | 2027-01-01 | non daté | Tableau des attaques |
| 神ゲー攻略 (japonais) | https://kamigame.jp/ff14/page/267915515094117485.html | 2027-01-01 | page figée, non datée | Attaques |
| Dexerto | https://www.dexerto.com/final-fantasy/how-to-complete-the-stigma-dreamscape-dungeon-in-ffxiv-endwalker-all-encounters-bosses-how-to-start-1725780/ | 2027-01-01 | 22 décembre 2021 | Suit CGW de près : ne compte pas comme recoupement |
| Eorzean Tavern | https://eorzeantavern.com/the-stigma-dreamscape/ | 2027-01-01 | 23 octobre 2026 | Suit CGW de près : ne compte pas comme recoupement |
| BossMod Reborn — module D08Stigma | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Endwalker/Dungeon/D08Stigma | 2027-01-01 | branche `main` | Code d'un outil tiers, lu pour ses seules mesures : centres et tailles des salles, distance de poussée |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, TerritoryType, Map, MapMarker, PlaceName, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | version de données a6763f1ad063eb10 | Noms officiels, objectifs, Renforts, formes des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/u5d3/01 , `/02` , `/03` | 2027-01-01 | même version | Les trois cartes, 2048 × 2048 |

Illisible : Icy Veins (404 à l'adresse essayée). Aucun guide écrit en français trouvé.

Indépendance : CGW, Gamer Escape, Gamer Guides, TheGamer, Game8 et les cinq autres sites japonais sont rédigés séparément. Leur accord vaut recoupement.

## stigma-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Stigma Dreamscape | Rêve électrique de Stigma-4 | ContentFinderCondition 784 |
| Where No Loporrit Has Gone Before | Les Omicrons rêvent-ils de moutons électriques ? `SPOILER` | Quest 69704 |
| Endwalker | Arpenteur des finitudes | Quest 70000 (quête préalable, dernière de l'épopée 6.0) |
| Jammingway | Jammingway `SPOILER` | ENpcResident 1041891 |
| Arrive at A-4 Command | Atteindre le poste de commandement A-4 | InstanceContentTextData 27000 |
| Clear A-4 Command | Franchir le poste de commandement A-4 | 27001 |
| Arrive at A-4 Conquest | Atteindre la conquête A-4 | 27002 |
| Clear A-4 Conquest | Franchir la conquête A-4 | 27003 |
| Arrive at A-4 Headquarters | Atteindre le quartier général A-4 | 27004 |
| Defeat Stigma-4 | Vaincre Stigma-4 | 27005 |
| Proto-Omega | Proto-Oméga `SPOILER` | BNpcName 10401 |
| Arch-Lambda | Arch-Lambda | BNpcName 10403 |
| Stigma-4 | Stigma-4 | BNpcName 10404 |
| Omega frame | châssis expérimental Oméga `SPOILER` | BNpcName 10406 |
| hybrid dragon | dragon hybride | BNpcName 10407 |
| proto-rocket punch | proto-astéropoing | BNpcName 10405 |
| Side Cannons | Salve d'obus latérale | Action 25376, 25377 (demi-cercle de rayon 60, 7 s) |
| Forward Interceptors | Contre-salve avant | Action 25378, 25379 (demi-cercle de rayon 60, 7,5 s) |
| Rear Interceptors | Contre-salve arrière | Action 25380, 25381 (demi-cercle de rayon 60, 7,5 s) |
| Chemical Missile | Missile au napalm | Action 25384 (3 s), puis 25385 (cercle de rayon 6) |
| Electric Slide | Glissement Oméga `SPOILER` | Action 25386 (cercle de rayon 6, 5 s) |
| Guided Missile | Missile à tête chercheuse | Action 25382 (3 s) |
| Iron Kiss | Impact de missile | Action 25383 (cercle de rayon 3) |
| Mustard Bomb | Obus d'ypérite | Action 25387 (cercle de rayon 5, 5 s) |
| Wheel | Roue | Action 25525 (une cible, 5 s) |
| Atomic Flame | Flammes atomiques | Action 25524 (rayon 40, 5 s) |
| Auto-mobile Assault Cannon | Assaut plasmique | Action 25515 (5,9 s) |
| Entrench | Manœuvre d'assaut violent | Action 25521, ligne rouge du milieu (rectangle 41 × 8, 7,5 s) |
| (sans nom) | (sans nom) | Action 25518, annonce des charges (largeur 8, 1,5 s) |
| Wave Cannon | Canon plasma | Action 25519 (demi-cercle de rayon 40, 2,5 s) |
| Auto-mobile Sniper Cannon | Canon plasma longue portée | Action 25520 (7 s), 25522 (rectangle, longueur 40, largeur 6) |
| AI Takeover | Appel de renforts | Action 25641 (5 s) |
| Proto-wave Cannon | Canon plasma expérimental | Action 25642, 25643 (demi-cercle de rayon 60, 7 s) |
| Self-destruct | Auto-destruction | Action 25644, 25647 (rayon 60, 15 s) |
| Touchdown | Atterrissage | Action 26873 (cercle de rayon 7, 2 s) |
| Fire Breath | Souffle enflammé | Action 25646 (cône de rayon 40, dessin `gl_fan120_1bf` : 120°, 7 s) |
| Rush | Ruée | Action 25645 (ligne de largeur 5, 5 s) |
| Mindhack | Piratage mental | Action 25648 (rayon 50, 5 s) |
| Electromagnetic Release | Décharge électromagnétique | Action 25652 (cercle de rayon 16) et 25650 (anneau) |
| Atomic Ray | Rayon atomique | Action 25654 (rayon 50, 5 s) |
| Multi-AI Takeover | Appel de renforts polyvalents | Action 27723 (5 s) |
| Forward March, About Face, Left Face, Right Face | Contrainte mentale : avancer, reculer, virage à gauche, virage à droite | Status 1958 à 1961 |
| Vulnerability Up | Vulnérabilité augmentée | Status 1789 |
| Bleeding | Saignement | Status 273 (et d'autres lignes de même nom) |
| Omicron invader | envahisseur omicron `SPOILER` | BNpcName 10409 |
| level tricker | piégeur de niveau | BNpcName 10410 |
| Eta, Lambda, Delta, Beta invader | envahisseur Êta, Lambda, Delta, Bêta | BNpcName 10411, 10413, 10414, 10415 |
| Electric Stream | Flux électrique | Action 27875, 28088 (rectangle, longueur 25, largeur 4) |
| Shocking Discharge | Coup de jus | Action 27545 (cercle de rayon 5) |
| Reset | Réinitialisation | Action 27546 (cercle de rayon 5) |
| Maser Cannon | Canon maser | Action 27547 (cercle de rayon 5) |
| Rail Cannon | Canon électrique | Action 27550 (rectangle, longueur 15, largeur 4) |
| Engulfing Flames | Pyrosouffle | Action 27552 (rectangle, longueur 40, largeur 6) |
| Thermite Bomb | Bombe thermite | Action 27553 (cercle de rayon 5) |

Choix de masquage :

- Les objectifs, dans les deux langues, ne nomment que le dernier boss ; la page officielle nomme les trois `[O]`. Le premier est masqué par prudence : son nom relie ce donjon à un adversaire connu d'une autre extension. Le deuxième ne dévoile rien.
- Le nom français d'Electric Slide contient un mot du nom masqué : la fiche ne donne que l'anglais. Le nom anglais de Canon plasma expérimental (*Proto-wave Cannon*) en contient un autre : la fiche ne donne que le français. Le premier renfort du dernier boss porte le même mot : la fiche écrit « une grande machine ».
- Le titre et le nom du dernier boss, qui y figure, ne disent rien de l'histoire : en clair. La quête, son PNJ et la zone de l'entrée en disent quelque chose : remplacés par une phrase neutre.

Cartes `[O]` (XIVAPI Map 716, 717, 718), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères (MapMarker 460 à 462), en % de l'image :

- `u5d3/01` : Alphatron `SPOILER` (72.3, 66.4), Usine d'armement (64.1, 53.6), Poste de commandement A-4 (50.0, 35.4).
- `u5d3/02` : Gordhona (60.1, 59.6), Conquête A-4 (50.0, 35.4).
- `u5d3/03` : Planète des dragons (40.0, 81.5), Avant-poste A-4 (50.0, 52.7), Quartier général A-4 (50.0, 35.4).

## stigma-normal

Mission 784 : niveau 90 (synchronisé à 90), niveau d'objet moyen 540 ou plus, 4 joueurs, limite de 90 minutes `[O]` (XIVAPI).

- Synchronisation du niveau d'objet à 600, ajoutée par la mise à jour 6.2 `[O]` (notes 6.2 ; `ItemLevelSync`).
- Donjon facultatif. Quête annexe 69704, niveau 90, à Vieille Sharlayan, X:11.0 Y:13.8 (calculé depuis la position du PNJ), à une trentaine d'unités de la petite éthérite du Port de l'Érudit (X:11.6 Y:13.8) `[O]` ; icône bleue des quêtes de déblocage (`EventIconType` 8) `[O]`. Elle ouvre le donjon `[V]` (CGW, TheGamer, Gamer Escape, Game8). Elle fait d'abord voyager, puis entrer dans le donjon `[V]` (CGW, TheGamer).
- Condition : avoir fini la dernière quête de l'épopée de la 6.0 `[V]` (XIVAPI, `PreviousQuest` ; CGW, Game8, FF14予習室).
- Ni Renforts ni Adjuration `[O]` : la mission n'est pas parmi les 77 lignes de la feuille DawnContent. GAMEONLIFE le dit aussi pour l'Adjuration `[R]`. Le mode exploration existe (`AllowExplorerMode`), l'option « Sans restriction » aussi (`AllowUndersized`) `[O]` ; les notes 7.0 l'ouvrent aux missions des mises à jour 6.x `[O]`. Qu'on puisse finir le donjon seul ainsi n'a pas été lu.
- Missions aléatoires `[O]` : « expert » jusqu'à la 6.1, puis « donjons nv 90 » (6.2), fondue dans « donjons avancés » par la 7.0. Depuis la 7.2, « donjons avancés » demande d'avoir fini la dernière quête de l'épopée de Dawntrail de la 7.0.
- Récompenses : accessoires de niveau d'objet 560, mémoquartz allagois poétiques `[O]` (page de la mission).
- Trois boss, dans l'ordre : Proto-Oméga `SPOILER`, Arch-Lambda, Stigma-4 `[O]` (page de la mission).

Parcours :

- Un seul chemin par carte, du sud au nord, sur trois cartes `[O]` (cartes, repères, ordre des objectifs) ; « presque une ligne droite, rien de particulier » `[R]` (GAMEONLIFE). Les coffres de CGW tombent sur ce chemin : (14.1, 9.3) et (11.0, 10.2) sur la deuxième carte, (11.4, 12.3) et (11.3, 9.9) sur la troisième `[R]`.
- Point de départ : supposé `[?]`. La première carte montre une petite plateforme isolée plus au sud, (59.8, 83.1) : probablement l'arrivée, avec un transport ensuite. Aucune source ne le dit ; le tracé de la fiche commence donc au bout sud du chemin principal. La deuxième carte en montre une aussi, (42.9, 66.2).
- Passage d'une carte à l'autre après chacun des deux premiers boss `[O]` (ordre des objectifs) ; la façon dont il se fait n'est pas documentée `[?]`.
- Ennemis ordinaires, d'après Gamer Escape seul `[R]`, formes confirmées par les données : lignes vers un joueur (Flux électrique, Canon électrique, Pyrosouffle), cercles autour de l'ennemi (Coup de jus, Réinitialisation), cercles sous un joueur (Canon maser, Bombe thermite). Roue (*Wheel*), un coup sur le tank que rien n'annonce au sol, vient des envahisseurs Lambda de la deuxième partie ; Gamer Guides le confirme `[V]`.

Salles : centres et tailles tirés du dessin des cartes, conformes aux repères et aux mesures de BossMod `[V]` :

- Premier boss : carré, centre 50.0, 35.35, demi-côté 24,5 unités sur la carte, 20 sans le bord qui fait saigner.
- Deuxième : cercle, centre 50.0, 35.35, rayon 20 unités.
- Dernier : carré, centre 50.0, 35.35 d'après la carte, demi-côté 24,5 unités, 20 sans le bord. BossMod place le centre 2,5 unités plus au sud : écart, la carte a été suivie.

Commun aux trois combats : rater une mécanique laisse Vulnérabilité augmentée deux minutes, cumulable `[R]` (CGW). Deux ou trois erreurs suffisent à mettre K.O. `[R]` (Gamer Guides, à l'équipement de l'époque).

Premier boss `SPOILER` :

- Après sa première attaque, le bord de la salle fait saigner `[V]` (CGW, TheGamer, Gamer Guides, ゆい).
- Salve d'obus latérale (*Side Cannons*), première attaque `[V]` (Gamer Escape, Gamer Guides) : une moitié, à gauche ou à droite du boss, annoncée par des flèches au sol `[V]` (toutes).
- Contre-salve avant, arrière (*Forward*, *Rear Interceptors*) : toute la moitié devant ou derrière `[V]` (Gamer Escape, Gamer Guides, CGW, ゆい, GAMEONLIFE ; TheGamer et Game8 ne décrivent que l'arrière). Pas de flèches `[V]` (TheGamer, Game8 : lire l'incantation ; FF14予習室 : trop tard si on attend la zone). Eorzean Tavern parle de flèches ici : contredit, non repris.
- Missile au napalm (*Chemical Missile*) : cercles sur trois joueurs, puis flaque brûlante `[V]` (Gamer Escape, Gamer Guides, Game8, FF14予習室, GAMEONLIFE). Qui : tous sauf le tank `[R]` (CGW), trois au hasard (Game8, Gamer Guides), tous (TheGamer) `[?]`. La 6.08 a corrigé ce ciblage sans dire la règle `[O]`. À poser au bord ou dans les coins `[V]` (Gamer Guides, FF14予習室).
- Electric Slide : marque de regroupement sur un joueur, puis tout le monde est repoussé depuis lui `[V]` (toutes) ; le boss lui saute dessus `[R]` (CGW) ; lui ne bouge pas `[V]` (Gamer Escape, 神ゲー攻略). À prendre près du centre `[V]` (Gamer Guides, GAMEONLIFE), sans flaque ni bord dans son dos `[V]`. Portée de bras ou Stoïcisme annulent la poussée `[V]` (Gamer Guides, CGW, Gamer Escape). Distance : 15 unités `[R]` (BossMod), « un peu moins de la moitié du côté » (Gamer Escape).
- Missile à tête chercheuse (*Guided Missile*) : deux joueurs reliés, missiles lents, explosion au contact ou après un moment, petite flaque `[V]` (toutes). À éloigner vers le bord `[V]` (Gamer Guides, FF14予習室, ゆい, 攻略の虎). 攻略の虎 dit qu'ils visent les DPS, les autres deux joueurs au hasard `[?]` ; ciblage corrigé par la 6.08.
- Electric Slide suit aussi les premiers missiles `[V]` (Gamer Escape ; Gamer Guides : « peut »). Plus tard, missiles et napalm en même temps, suivis d'Electric Slide `[V]` (Gamer Escape, Gamer Guides, Game8).
- Obus d'ypérite (*Mustard Bomb*) : gros coup sur le tank `[V]` (toutes), en cercle de rayon 5 `[O]` (données).
- Garder le boss immobile aide tout le monde `[R]` (Gamer Guides).

Arch-Lambda :

- Roue (*Wheel*), première attaque, gros coup sur le tank ; Flammes atomiques (*Atomic Flame*), dégâts sur tous `[V]` (toutes).
- Assaut plasmique (*Auto-mobile Assault Cannon*) : retour au centre, quatre lignes rouges montrées l'une après l'autre puis effacées, puis quatre charges sur ce trajet `[V]` (toutes). Attendre à côté du dernier arrêt, hors du trajet `[V]` (Gamer Guides, Game8, Gamer Escape, ゆい). Le canon fait plus mal que la charge : en cas de doute, l'éviter d'abord `[R]` (攻略の虎). Largeur des charges : 8 unités `[O]` (Action 25518). Pendant l'annonce, aucune charge ne passe au bord de la salle derrière le boss `[R]` (FF14予習室) : non repris, l'orientation du boss n'est pas documentée.
- Canon plasma (*Wave Cannon*), aussitôt après : il se retourne vers le centre et frappe toute la moitié devant lui ; se mettre derrière `[V]` (TheGamer, Gamer Guides, CGW, 攻略の虎).
- Canon plasma longue portée (*Auto-mobile Sniper Cannon*) : boss au bord, au nord `[V]` (CGW, TheGamer, Gamer Guides) ; ligne au milieu de la salle avec quatre marques de un à quatre points, une marque sur chaque joueur ; se placer à côté de la sienne, hors de la ligne `[V]` (toutes), que le boss parcourt ensuite `[V]` (Gamer Escape, Gamer Guides, TheGamer). Un tir part de chaque marque vers son joueur `[V]`. De 1 à 4 en partant du boss `[R]` (ゆい). Être seul de son côté suffit aussi `[R]` (Game8) : non repris.
- Ensuite il recommence `[V]` (Gamer Escape, Gamer Guides, TheGamer).

Stigma-4 :

- Bord de la salle qui fait saigner `[V]` (CGW, Gamer Guides, ゆい, Game8).
- Le boss ne se déplace pas, ses renforts non plus, et il n'a pas de gros coup sur le tank `[R]` (Gamer Guides).
- Appel de renforts (*AI Takeover*), trois fois, toujours dans cet ordre : machine, dragon, poings `[V]` (Gamer Escape, Gamer Guides, ゆい, 攻略の虎).
- Machine (châssis expérimental Oméga) : au sud de la salle `[R]` (Gamer Guides) ; Canon plasma expérimental (*Proto-wave Cannon*) sur la moitié que montrent les flèches `[V]` (toutes) ; puis Auto-destruction (*Self-destruct*), dégâts sur tous si elle n'est pas détruite avant `[V]` (toutes). CGW juge ces dégâts supportables et propose d'ignorer les renforts `[R]` : non repris, les autres conseillent de les détruire.
- Dragon hybride : à l'est ou à l'ouest `[V]` (Gamer Guides, Gamer Escape, FF14予習室) ; il blesse là où il atterrit `[V]` (Gamer Escape, Gamer Guides) ; Souffle enflammé (*Fire Breath*), très large cône, se tenir à côté ou derrière lui `[V]` (toutes) ; puis Auto-destruction `[V]`.
- Poings (proto-astéropoings) : six sur un côté, à l'est ou à l'ouest, traversent la salle `[V]` (Gamer Escape, Gamer Guides, CGW, GAMEONLIFE) ; six des huit rangées marquées au sol `[R]` (Gamer Escape ; cohérent avec des rangées de 5 unités dans une salle de 40). Se mettre dans une rangée libre `[V]`.
- Spirale ou anneau : le boss l'annonce par une réplique `[V]` (Gamer Guides, Game8), change de forme, puis frappe sans incantation ni zone dessinée `[V]` (FF14予習室, GAMEONLIFE, Game8). Spirale : cercle autour de lui, s'éloigner. Anneau : tout sauf près de lui, se coller à lui `[V]` (toutes). Rayon 16 pour la spirale `[O]` ; zone sûre de l'anneau : 7 unités `[R]` (BossMod).
- Piratage mental (*Mindhack*) : dégâts sur tous `[V]` (GAMEONLIFE ; données) et marche forcée au bout d'une dizaine de secondes, dans le sens de la flèche affichée, par rapport au personnage `[V]` (Gamer Escape, 攻略の虎, CGW). C'est le personnage qui compte, pas la caméra, et attaquer le fait tourner : cesser d'attaquer `[R]` (FF14予習室). Attention au bord qui saigne avec la spirale `[R]` (Game8). Durée de la marche : 2 s `[R]` (BossMod), soit environ 12 unités `[?]` (calcul). Combiné avec la spirale ou l'anneau, qui frappe juste après `[V]` (toutes).
- Rayon atomique (*Atomic Ray*) : dégâts sur tous et saignement `[V]` (CGW, Gamer Guides, GAMEONLIFE). Guérison (*Esuna*) retire le saignement `[R]` (Gamer Guides).
- Appel de renforts polyvalents (*Multi-AI Takeover*) : les poings, avec la machine ou le dragon `[V]` (Gamer Escape, Gamer Guides, GAMEONLIFE, 攻略の虎) ; CGW dit « deux des trois ». Les poings passent d'abord `[V]` (GAMEONLIFE, ゆい ; données : 5 s contre 7 s). La marche forcée peut arriver avant que la machine soit détruite `[R]` (ゆい). Puis alternance avec Piratage mental `[V]` (Gamer Escape, Gamer Guides).

Consignes par rôle : les guides distinguent peu les rôles. « Soignez » et « protégez-vous » ne font qu'expliquer ce qu'ils disent des dégâts.

Limites :

- Les schémas sont indicatifs `[?]` : tailles des zones et des salles d'après les données et les mesures ; côtés frappés, flaques, trajet des charges, rangées libres et place des joueurs sont des exemples. Taille des flaques : non documentée, dessinée comme le cercle qui les pose.
- Presque tous les guides datent d'avant la 6.08, qui a corrigé le ciblage des deux missiles du premier boss : la fiche ne dit pas qui est visé.
- L'ordre complet des attaques ne vient que de Gamer Escape et de Gamer Guides, à peu près d'accord.
