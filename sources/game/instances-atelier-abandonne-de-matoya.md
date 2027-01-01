# Sources — fiche d'instance : L'Atelier abandonné de Matoya

Compilé le 2027-01-01, état du jeu : patch 7.58. Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 5.4 (décembre 2020) `[O]`. Les 136 notes liées depuis le journal officiel ont été cherchées (nom du donjon, noms français des boss) : seules la 5.4 (ajout), la 5.5 (sortie de la mission aléatoire « expert » de l'époque) et la 6.1 (Renforts) le citent `[O]`. Aucune ne cite de changement de combat, ce qui n'est pas une confirmation.
**SPOILER** : la section « matoya-noms-spoiler » contient des noms qui dévoilent l'histoire de Shadowbringers. Ce fichier ne raconte ni l'intrigue ni les scènes.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 5.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/bc8f4a5330e6081e382f2d9a8d6bbee238ce4769 | 2027-01-01 | 5.4 | Officiel : ajout, niveau d'objet, durée, Adjuration. Titre donné en clair, condition d'accès masquée (« ??? ») |
| Lodestone FR — notes de la mise à jour 5.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/c2f38826a8787c3690c5246530e5fcfd1ad28136 | 2027-01-01 | 5.5 | Officiel : missions aléatoires |
| Lodestone FR — notes de la mise à jour 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2027-01-01 | 6.1 | Officiel : liste des donjons des Renforts |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : effet « Volonté inébranlable » en Renforts et Adjuration |
| Lodestone FR — les autres notes | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | jusqu'à 7.58 | Recherche par mots, pas une lecture entière |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/5a30eb6b20d/ | 2027-01-01 | « Version : mise à jour 7.58 » | Boss, récompenses |
| CGW — Matoya's Relict | https://ffxiv.consolegameswiki.com/wiki/Matoya%27s_Relict (texte brut, `action=raw`) | 2027-01-01 | 5.4, tenu à jour | Attaques, Renforts, coffres, quête |
| Thonky — Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/matoyas-relict | 2027-01-01 | 5.4, non daté | Attaques des trois boss, portails |
| PC Invasion, repris par Prima Games | https://primagames.com/gaming/final-fantasy-xiv-matoyas-relict-guide | 2027-01-01 | 5.4, 9 décembre 2020 | Attaques et conseils de placement |
| Digital Trends — boss guide | https://www.digitaltrends.com/gaming/final-fantasy-14-matoyas-relict-dungeon-boss-guide/ | 2027-01-01 | 5.4, 17 décembre 2020 | Attaques des trois boss |
| MmoGah — Dungeon Guide | https://www.mmogah.com/news/ffxiv/ffxiv-5-4-matoya-s-relict-guide | 2027-01-01 | 5.4, 15 décembre 2020 | Site de vente ; attaques dans l'ordre |
| Game8 — マトーヤのアトリエ攻略 | https://game8.jp/ff14/355034 | 2027-01-01 | mis à jour le 20 novembre 2025 | En japonais ; un commentaire y corrige une erreur sur Attendrisseur |
| Game Ranbu — マトーヤのアトリエの攻略情報まとめ | https://gameranbu.jp/ff14/28e0e3b862ab45ea05d6 | 2027-01-01 | 5.4, 10 décembre 2020 | En japonais |
| BossMod Reborn — module D12MatoyasRelict | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Shadowbringers/Dungeon/D12MatoyasRelict | 2027-01-01 | branche principale | Code d'un outil tiers, lu pour les seules mesures et emplacements |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, ParamGrow, Map, MapMarker, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | 7.58 | Noms officiels, objectifs, tailles et durées des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/d4d1/01 à `/05` | 2027-01-01 | 7.58 | Les cinq cartes, 2048 × 2048 |

Non lus : Guide Strats et Icy Veins (page introuvable) ; les vidéos citées par CGW. Indépendance : les sept guides ont des textes rédigés séparément ; leur accord vaut recoupement.

## matoya-noms-spoiler

**SPOILER.** Noms officiels lus dans XIVAPI v2 `[O]`. « Non repris » : absent de la fiche, parce que le nom est un indice sur l'histoire ou sur le dernier boss.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Matoya's Relict | L'Atelier abandonné de Matoya | ContentFinderCondition 746 ; affiché |
| Like Master, Like Pupil | Les deux Matoya | Quest 69547 (PNJ : Y'shtola, Limsa Lominsa, d'après Game8) ; non repris |
| Arrive at / Clear the Clayclot Cauldron | Aller jusqu'à / Nettoyer la carrière clinquante | InstanceContentTextData 25900, 25901 |
| Arrive at / Clear the Clearnote Cauldron | Aller jusqu'à / Vider la fontaine frisquette | 25902, 25903 |
| Arrive at the Kilnfire Cauldron | Aller jusqu'au brasier bariolé | 25904 |
| Defeat the mother porxie | Calmer la mère porxie | 25905 ; non repris |
| mudman | tadboue | BNpcName 9735 ; affiché |
| mudman's double | petit tadboue | BNpcName 9736 |
| mud bubble | bulle de boue | BNpcName 9737 ; la fiche dit « boule » |
| nixie, unfinished nixie | nixe, petite nixe | BNpcName 9738, 9739 ; affiché |
| icicle | pilier de glace | BNpcName 9740 |
| mother porxie | mère porxie | BNpcName 9741 ; masqué |
| aeolian cave sprite | élémentaire des cavernes venteuses | BNpcName 9742 ; la fiche dit « l'élémentaire du vent » |
| sonny of Ziggy | fiston de Ziggy | BNpcName 9720 ; non cité |
| Hard Rock | Pilier de boue | Action 21631 (une cible, 5 s) |
| Petrified Peat, Quagmire | Roulage de boue, Bourbe | Action 21632 (4 s), 21633 (cercle de rayon 6, 4 s) |
| Peat Pelt, Rocky Roll | Lancer de boue, Roulé-boulé | Action 21634 (4 s), 21635 à 21640 (8 s, puis largeur 4, 6 et 8) |
| Taste Dirt | Jeu de boue | Action 21641 (petit tadboue) |
| Brittle Breccia | Fracas de roche | Action 21645 à 21648 (arc de 270°, rayons 6, 12 et 18, 4 s) |
| Stone Age | Grondement terrestre | Action 21649, 21650 (rayon 20, 5 s) |
| Falling Rock | Chute de pierre | Action 21651, 21652 (rayon 6, 5 s) |
| Crash-smash, Crack | Fracas nerveux, Craquement | Action 22927 (3 s), 22928 (longueur 80, largeur 3) |
| Shower Power, Gurgle | Éclaboussure, Splash | Action 22929 (3 s), 22930 (longueur 60, largeur 10) |
| Pitter-patter | Giboulée | Action 22920 (3 s) |
| Singin' in the Rain | Averse | Action 22921 (40 s) |
| Sea Shanty | Explosion tournicoton | Action 22922 à 22924 |
| Splish-splash, Sploosh | Bulles bouillonnantes, Expiration | Action 22925 (3 s), 22926 (rayon 6) |
| Sputter | Arrosage | Action 22931 (rayon 6, 5 s) |
| Tender Loin | Attendrisseur | Action 22803, 22804 (rayon 60, 5 s) ; nom anglais non repris |
| Huff and Puff | Souffle porcin | Action 22809 (40 × 40, 8 s), 22810, 22811 ; non repris |
| Medium Rear | Cuit à point | Action 22814, 22815 (anneau, rayon 40) |
| Blow It All Down | Grand souffle porcin | Action 22812 ; non repris |
| Meat Mallet | Maillet à viande | Action 22806 (rayon 45, 7 s) |
| Barbeque, To a Crisp | Grillade au barbecue, Roussissement | Action 23331 (2,5 s), 22821 (longueur 10, largeur 40) |
| Minced Meat | Hachoir à viande | Action 22801 (4 s) |
| Buffet | Rafale | Action 22822 (longueur 40, largeur 6, 3 s) |
| Explosion | Explosion | Action 20020 (rayon 80) |
| Open Flame | Flammes nues | Action 22818 (6 s), 22819 (rayon 5) |
| Head in the Clouds | Ennuagé | Status 2472 |
| Arm's Length, Surecast | Portée de bras, Stoïcisme | Action 7548, 7559 |

Objectifs : le français et l'anglais désignent la même chose ; seul le dernier boss y est nommé `[O]`. Les noms des deux premiers viennent de la Base de données d'Éorzéa et de BNpcName. Aucun n'est remplacé par « ??? ».

Masquage : le titre est un nom de lieu, que les notes 5.4 donnent en clair et que la base ne marque pas `SPOILER` : il reste affiché. Le nom du dernier boss dit ce que l'on vient faire dans ce lieu : masqué par prudence. Ceux des deux premiers ne disent rien : affichés. Les noms d'attaque du dernier boss sont des mots de cuisine : ceux qui ne trahissent ni son nom ni l'histoire sont gardés, pour que le joueur reconnaisse l'incantation. Le titre de la quête, son PNJ et son lieu dévoilent l'histoire : la fiche n'a pas d'étape `quete`.

Cartes `[O]` (XIVAPI Map 627 à 630 et 639), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères à icône (60442) : (50.0, 42.5) sur `d4d1/01`, (50.0, 36.4) sur `/02`, (50.0, 50.3) sur `/04`, (50.8, 33.2) sur `/05` (bout de la troisième partie, sans boss). `/03` n'en a pas.

## matoya-normal

Mission 746 : niveau 80, niveau d'objet 470 au moins, 1 à 4 joueurs, 90 minutes `[O]` (XIVAPI ; notes 5.4).

- Plafond d'équipement : la mission n'a pas de plafond propre (`ItemLevelSync` à 0), c'est celui du niveau 80 qui s'applique, 530 `[O]` (`ParamGrow` 80, champ `ItemLevelSync`).
- Donjon demandé par l'épopée, pendant les quêtes du 5.4 `[V]` (CGW, Thonky, Game8, Game Ranbu ; les notes 5.4 masquent la condition).
- Adjuration (*Trust*) `[O]` (notes 5.4) ; Renforts (*Duty Support*) `[O]` (notes 6.1 ; DawnContent 10 pointe sur la mission 746).
- En Renforts ou en Adjuration, un K.O. contre un boss donne à l'essai suivant « Volonté inébranlable », qui évite un K.O. par degré, jusqu'à cinq `[O]` (notes 7.4).
- Mission aléatoire « donjons avancés » `[O]` (XIVAPI, `HighLevelRoulette`).
- Récompenses : équipement de niveau d'objet 485 `[O]` (Base de données d'Éorzéa).

Parcours :

- Trois parties, chacune atteinte par un portail depuis la salle d'entrée : terre, eau, feu `[R]` (Thonky) ; l'ordre est celui des objectifs `[O]`. Un portail ramène à l'entrée après la troisième `[R]` (Thonky) ; après la première et la deuxième, les répliques du jeu invitent à y retourner `[O]` (25916, 25923).
- Le guide est un crapaud (un poroggo) : il fait traverser un gouffre, puis descendre des plateformes `[O]` (InstanceContentTextData 25912 à 25921). Dans la troisième partie, attendre qu'il ouvre le passage dans la lave `[R]` (Thonky).
- Trajet lu sur la carte `/02`. Départ au bout du sud-est : supposé `[?]`, la salle du boss est à l'autre bout. Les traits du trajet passent sur deux vides de la carte : le gouffre, et l'espace avant la salle du boss, que le trajet relie tout droit `[?]`.
- Omis, une seule source (Thonky) : avant le premier boss, le fiston de Ziggy vise un joueur d'une ligne qui le suit ; s'approcher de lui la raccourcit.

Salles : repères à icône de chaque carte, dans l'ordre des objectifs `[O]` ; centres et tailles confirmés par BossMod `[R]` : 50.0, 36.3 (rayon 19,5) sur `/02` ; 50.0, 50.0 (carré de 39 unités) sur `/04` ; 50.0, 42.7 (carré de 39 unités) sur `/01`.

Premier boss :

- Pilier de boue (*Hard Rock*) : gros coup sur le tank `[V]` (les sept).
- Roulage de boue (*Petrified Peat*) : quatre cercles, puis des flaques et des boules `[V]` (PC Invasion, MmoGah, Game8, Game Ranbu). La flaque blesse `[V]` (PC Invasion, Game Ranbu).
- Lancer de boue (*Peat Pelt*) : une boule reliée à chaque joueur ; se placer pour qu'elle traverse et tombe dans un trou du bord `[V]` (les sept). Elle touche de toute façon son joueur `[R]` (Digital Trends). Manquée, elle revient et grossit `[V]` (CGW, Thonky, MmoGah, Game Ranbu). Quatre trous aux coins `[V]` (PC Invasion, CGW), à 32 unités du centre en diagonale `[R]` (BossMod).
- Fracas de roche (*Brittle Breccia*) : trois vagues `[V]` (CGW, Game8, Game Ranbu), devant et sur les côtés `[V]` (CGW, PC Invasion) ; se mettre derrière, ou entrer dans la zone déjà frappée `[V]` (Thonky, PC Invasion). Tourné vers un joueur au hasard `[R]` (MmoGah) : omis.
- Grondement terrestre (*Stone Age*) : dégâts sur tous `[V]` (les sept).
- Trous occupés ensuite par de petits tadboues, qui renvoient la boule `[V]` (CGW, Thonky, MmoGah). Deux sur quatre, deux joueurs par trou libre `[R]` pour la répartition (PC Invasion), `[V]` pour le nombre (PC Invasion, Game8).
- Chute de pierre (*Falling Rock*) : partage `[V]` (CGW, Thonky, PC Invasion, MmoGah).

Deuxième boss :

- Fracas nerveux (*Crash-smash*) : quatre lignes de glace vers le tank, qu'on ne peut pas prendre à sa place ; les autres s'écartent des liens `[V]` (les sept pour l'essentiel ; CGW, Digital Trends, MmoGah pour les liens). Glaçons aux points cardinaux `[R]` (PC Invasion).
- Éclaboussure (*Shower Power*) : trois tuyaux sur quatre, d'un même mur, crachent en ligne `[V]` (CGW, PC Invasion, Digital Trends, MmoGah, Game8). Murs est ou ouest `[R]` (BossMod).
- Giboulée (*Pitter-patter*) : jet d'eau proche du nuage pour y monter, battre les petites nixes, rester sur le nuage pendant l'explosion `[V]` (les sept, sauf Digital Trends pour rester sur le nuage). Nuage au nord `[R]` (BossMod). Redescente automatique `[V]` (MmoGah, Game8, Game Ranbu). Renforts qui attendent le joueur pour monter `[R]` (CGW). Petites nixes pas battues à temps : l'explosion touche aussi le nuage `[R]` (CGW).
- Ensuite, cercles sur les joueurs avec les tuyaux `[V]` (Thonky, Digital Trends, MmoGah, Game8), ou avec les lignes de glace, sauf sur le tank `[V]` (Thonky, Digital Trends).
- Bulles bouillonnantes (*Splish-splash*) : jets à éviter `[V]` (CGW, Thonky, PC Invasion, Game8). Plus larges qu'ils n'en ont l'air `[R]` (MmoGah). Le nuage ne revient pas d'après PC Invasion, tout se répète d'après MmoGah `[?]` : la fiche dit d'éviter les jets tant que le boss n'est pas sur un nuage.

Dernier boss :

- Attendrisseur (*Tender Loin*) : dégâts sur tous `[V]` (CGW, Thonky, PC Invasion, MmoGah, Game Ranbu). Game8 le donne pour un coup sur le tank ; ses lecteurs le corrigent.
- *Huff and Puff* : poussée, puis toute la salle sauf le centre ; se mettre près du boss `[V]` (CGW, Thonky, PC Invasion, Digital Trends, Game Ranbu). Poussée de 15 unités, cercle sûr de 5 unités au centre `[R]` (BossMod). Stoïcisme (*Surecast*) marche pour Digital Trends, pas pour PC Invasion, ni d'après le réglage de BossMod `[?]` : la fiche dit de ne pas y compter.
- Maillet à viande (*Meat Mallet*) : dégâts selon la distance, aller à l'opposé `[V]` (les sept, sauf Game8 qui n'en dit que le type).
- Grillade au barbecue (*Barbeque*) : zone mortelle devant le boss, aspiration croissante, lignes et cercles à éviter en courant `[V]` (les sept pour l'essentiel ; mortelle d'après CGW, Thonky, MmoGah, Game8 et Game Ranbu ; aspiration croissante d'après CGW, MmoGah et Game Ranbu). Actions impossibles pendant l'attaque pour CGW, possibles mais déconseillées pour PC Invasion `[?]` : la fiche dit seulement de ne pas s'arrêter. Zone à l'ouest, 10 unités de profondeur `[R]` (BossMod ; longueur dans les données).
- Hachoir à viande (*Minced Meat*) : gros coup sur le tank `[V]` (les sept, sauf Digital Trends), puis le boss disparaît `[V]` (Thonky, MmoGah, Game8, Game Ranbu).
- Boss caché : battre l'élémentaire avant que la jauge soit pleine `[V]` (Thonky, MmoGah, Game8) ; lignes à éviter `[V]` (Thonky, PC Invasion) ; être lancé en l'air, repérer le boss et la poussée, puis se mettre du côté du boss, comme la première fois `[V]` (CGW, Thonky, PC Invasion, MmoGah, Game8, Game Ranbu). Vers 40 à 50 % de sa vie `[R]` (Digital Trends) : la fiche dit « vers le milieu du combat ».
- Flammes nues (*Open Flame*) : un cercle par joueur, s'écarter `[V]` (CGW, Thonky, PC Invasion, MmoGah, Game8).

Consignes par rôle : les guides distinguent peu les rôles. « Soignez » et « protégez-vous » ne font qu'expliquer ce qu'ils disent des dégâts.

Limites :

- Cinq cartes, mais un seul trajet par difficulté : les deuxième et troisième parties n'ont pas de trajet.
- Schémas indicatifs `[?]` : places des boules et trous bouchés du premier boss, mur et tuyaux allumés, places des jets d'eau, côté du dernier boss, place de l'élémentaire et de ses lignes.
