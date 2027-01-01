# Sources — fiche d'instance : La grande prairie de Paglth'an

Compilé le 2027-01-01, état du jeu : patch 7.58. Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 5.5 (avril 2021) `[O]`. Deux notes officielles le citent ensuite : la 6.1 l'ouvre aux Renforts, la 6.3 modifie « les indices visuels associés à certains mécanismes », sans dire lesquels `[O]`. Aucune autre note de 5.5 à 7.58 ne cite de changement de combat, ce qui n'est pas une confirmation.
**SPOILER** : la section « paglthan-noms-spoiler » contient des noms qui dévoilent l'histoire de Shadowbringers. Ce fichier ne raconte ni l'intrigue ni les scènes. La description de la mission et les répliques du Console Games Wiki racontent l'histoire : lues, non reprises.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 5.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/c2f38826a8787c3690c5246530e5fcfd1ad28136 | 2027-01-01 | 5.5 | Officiel : ajout, niveau d'objet, durée, Adjuration. Titre donné en clair, condition d'accès masquée (« ??? ») |
| Lodestone FR — notes de la mise à jour 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2027-01-01 | 6.1 | Officiel : liste des donjons des Renforts |
| Lodestone FR — notes de la mise à jour 6.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/effe38bb429b553455582b9091a34d22bce2af9a/ | 2027-01-01 | 6.3 | Officiel : indices visuels modifiés, sans détail |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : effet « Volonté inébranlable » en Renforts et Adjuration |
| Lodestone FR — les autres notes de 5.55 à 7.58 | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 5.55 à 7.58 | Cherchées pour le nom du donjon et des boss : rien sur les combats (7.1 et 7.4 ne citent que des pièces d'équipement) |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/81f08141768/ | 2027-01-01 | « Version : mise à jour 7.58 » | Boss, récompenses, coffres |
| CGW — Paglth'an | https://ffxiv.consolegameswiki.com/wiki/Paglth%27an (texte brut, `action=raw`) | 2027-01-01 | 5.5, tenu à jour | Objectifs, attaques, vagues, coffres, quête |
| Thonky — Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/paglthan | 2027-01-01 | 5.5, non daté | Attaques des trois boss, chemin |
| PC Invasion, repris par Prima Games | https://primagames.com/gaming/final-fantasy-xiv-paglth-an-dungeon-guide | 2027-01-01 | 5.5 | Attaques et conseils de placement |
| Game8 — パガルザンの攻略方法 | https://game8.jp/ff14/357214 | 2027-01-01 | mis à jour le 20 novembre 2025 | En japonais : trois boss, conseils de placement |
| Game Ranbu — パガルザンの攻略情報まとめ | https://gameranbu.jp/ff14/90f719e93ef1448a33dc | 2027-01-01 | 5.5, 14 avril 2021 | En japonais : ordre des attaques |
| Nerds & Scoundrels — Dungeon Guide | https://www.nerdsandscoundrels.com/ffxiv-paglthan/ | 2027-01-01 | 5.5 | Court : chemin, gravats, zones bleues |
| MmoGah — Dungeon Guide | https://www.mmogah.com/news/ffxiv/ffxiv-55-paglthan-dungeon-guide | 2027-01-01 | 5.5, 30 avril 2021 | Site de vente ; résume une vidéo de MTQcapture, non regardée |
| BossMod Reborn — module D13Paglthan | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Shadowbringers/Dungeon/D13Paglthan | 2027-01-01 | branche principale | Code d'un outil tiers, lu pour les seules mesures : tailles de salle, emplacements |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, ParamGrow, TerritoryType, Map, MapMarker, Quest, Action, Omen, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | 7.58 | Noms officiels, objectifs, tailles et durées des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/w4d1/01 et `/02` | 2027-01-01 | 7.58 | Les deux cartes, 2048 × 2048 |

Non lus : Icy Veins et Guide Strats (page introuvable). Indépendance : CGW, Thonky, PC Invasion, Game8 et Game Ranbu ont des textes rédigés séparément ; leur accord vaut recoupement.

## paglthan-noms-spoiler

**SPOILER.** Noms officiels lus dans XIVAPI v2 `[O]`. « Non repris » : absent de la fiche, parce que le nom est un indice sur l'histoire.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Paglth'an | La grande prairie de Paglth'an | ContentFinderCondition 777 ; affiché |
| The Flames of War | Et soudain, l'embrasement | Quest 69598 (PNJ : G'raha Tia, Azys Lla) ; non repris |
| Arrive at / Clear the gathering ring | Atteindre / Franchir l'autel de Zolm'ak | InstanceContentTextData 25100, 25101 ; non repris |
| Arrive at / Clear the scalekin pen | Atteindre / Franchir l'Enclos à lézards | 25102, 25103 ; non repris |
| Arrive at Sunseat | Atteindre le clos du Crépuscule | 25104 ; non repris |
| Defeat Lunar Bahamut | Vaincre Luna-Bahamut | 25105 ; non repris |
| Amhuluk | Amhuluk | BNpcName 10075 ; affiché |
| magitek fortress | forteresse magitek | BNpcName 10067 ; masqué |
| magitek core | réacteur magitek | BNpcName 10076 ; la fiche dit « le cœur », mot du jeu en français (InstanceContentTextData 25123) |
| Lunar Bahamut | Luna-Bahamut | BNpcName 10077 ; masqué |
| lunar nail | pal grotesque | BNpcName 10074 ; la fiche dit « pal » |
| ball of levin, supercharged levin | orbe de foudre, grand orbe de foudre | BNpcName 10065, 10066 |
| tempered imperial, telotek predator, telotek sky armor | soldat impérial envoûté, prédatrice des Télophores, armure aérienne des Télophores | BNpcName 10068, 10070, 10071 ; non repris |
| debris | tas de gravats | BNpcName 10119 |
| Critical Rip | Griffure critique | Action 23630 (une cible, 5 s) |
| Lightning Bolt | Éclair de foudre | Action 23627 (10 s), 23628 (cercle de rayon 10) |
| Electric Burst | Salve électrique | Action 23629 (4,5 s) |
| Thundercall | Drain fulminant | Action 23632 (4 s) ; orbes : Décharge électrostatique (*Shock*) 23634 (rayon 5), 23635 (rayon 10) |
| Wide Blaster | Fulguration large | Action 24773 (cône de 120°, rayon 26, 4 s) |
| Spike Flail | Fléau à pointes | Action 23631 (cône de 60°, rayon 25, 1 s) |
| Stable Cannon | Tir de canon fortifié | Action 23700 (longueur 60, largeur 10) |
| 2-tonze Magitek Missile | Missiles magitek de 2 tonz | Action 23701 (cercle de rayon 12, 5 s) ; nom non repris |
| Ground-to-ground Ballistic | Projectile à impact terrestre | Action 23703 (5 s) |
| Exhaust, Aethershot | Échappement, Projectile d'éther | Action 23705 (longueur 40, largeur 7, 4 s), 23708 (cercle de rayon 6, 4 s) |
| Magitek Claw | Griffes magitek | Action 23706 (une cible, 4 s) ; non repris |
| Defensive Reaction | Réaction défensive | Action 23710 (rayon 60, 5 s) |
| Twisted Scream | Hurlement de l'Anomalie | Action 23367 (rayon 40, 3 s) ; nom français non repris |
| Upburst, Big Burst | Saillie, Grosse explosion | Action 24667 (rayon 2, 3 s), 23368 (rayon 9, 4 s) ; non repris |
| Perigean Breath | Souffle de périgée | Action 23385 (cône de 90°, rayon 30, 5 s) ; non repris |
| Akh Morn | Akh Morn | Action 23381, 23382 (rayon 4, 5 s) ; non repris |
| Megaflare | MégaBrasier | Action 23372, 23373 (rayon 5, 5 s), 23374 (rayon 6, 3 s) ; non repris |
| Megaflare Dive | Plongeon MégaBrasier | Action 23378 (longueur 41, largeur 12, 4 s) ; non repris |
| Kan Rhai | Kan Rhai | Action 23375 (4 s), 23376 (longueur 30, largeur 6) ; non repris |
| Lunar Flare | LunaBrasier | Action 23369 à 23371 (cercles de rayon 11 et 6, 10 s) ; non repris |
| Gigaflare | GigaBrasier | Action 23383 (rayon 40, 7 s) ; non repris |
| Flatten | Compression | Action 23384 (une cible, 5 s) |
| Lightning Rod | Aimant à foudre | Status 2574 |
| Arm's Length, Surecast | Portée de bras, Stoïcisme | Action 7548, 7559 |

Objectifs : le français et l'anglais désignent les boss de la même façon ; seul le dernier y est nommé `[O]`. Les noms des deux premiers viennent de la Base de données d'Éorzéa et de BNpcName. Aucun n'est remplacé par « ??? ».

Masquage : le titre est un nom de lieu, que les notes 5.5 donnent en clair et que la base ne marque pas `SPOILER` : il reste affiché. Le nom du dernier boss dévoile l'histoire. Celui du deuxième dit qui attaque : masqué par prudence. Celui du premier ne dit rien : affiché.

Cartes `[O]` (XIVAPI Map 666 et 667), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères à icône (60442) : (39.8, 53.5) et (73.5, 43.5) sur `w4d1/01`, (83.8, 48.8) sur `w4d1/02`.

## paglthan-normal

Mission 777 : niveau 80, niveau d'objet 490 au moins, 1 à 4 joueurs, 90 minutes `[O]` (XIVAPI ; notes 5.5).

- Plafond d'équipement : la mission n'a pas de plafond propre (`ItemLevelSync` à 0), c'est celui du niveau 80 qui s'applique, 530 `[O]` (`ParamGrow` 80, champ `ItemLevelSync`).
- Donjon demandé par l'épopée, pendant les quêtes du 5.5 `[V]` (CGW, Thonky, Game Ranbu ; les notes 5.5 masquent la condition). Écart : Game8 cite une autre quête, non retenue.
- Adjuration (*Trust*) `[O]` (notes 5.5) ; Renforts (*Duty Support*) `[O]` (notes 6.1 ; DawnContent 11 pointe sur la mission 777).
- En Renforts ou en Adjuration, un K.O. contre un boss donne à l'essai suivant « Volonté inébranlable », qui évite un K.O. par degré, jusqu'à cinq `[O]` (notes 7.4).
- Mission aléatoire « donjons avancés » `[O]` (XIVAPI, `HighLevelRoulette`).
- Récompenses : équipement de niveau d'objet 505 `[O]` (Base de données d'Éorzéa).
- Trois boss `[O]` (Base de données d'Éorzéa).

Parcours :

- Trois parties, deux cartes, un seul chemin `[O]` (cartes, objectifs). Trajet lu sur la première carte ; les coffres 1 à 3 (57.6, 55.1 ; 70.7, 50.7 ; 82.9, 39.5) sont dessus `[O]`. Départ au bout de l'ouest : supposé `[?]`, l'ordre des objectifs y conduit.
- Tas de gravats à détruire dans la première partie `[R]` (Nerds & Scoundrels ; CGW le liste parmi les ennemis).
- Zones bleues d'un allié `[V]` (Thonky, Nerds & Scoundrels). Y attirer les ennemis, et leur place sur le chemin du deuxième boss `[R]` (Thonky).
- Monture avec laquelle interagir pour rejoindre la dernière partie `[R]` (Thonky).

Salles : repères à icône de chaque carte, dans l'ordre des objectifs `[O]` ; centres et tailles confirmés par BossMod `[R]` : 39.8, 53.4 (rayon 19,5) ; 73.4, 43.5 (carré de 29 unités, et plateforme de 14 unités au nord) ; 83.8, 48.8 (rayon 19,5). Le recadrage du deuxième boss est décalé au nord (42.5) pour montrer la plateforme.

Premier boss :

- Griffure critique (*Critical Rip*) : gros coup sur le tank `[V]` (les cinq).
- Éclair de foudre (*Lightning Bolt*) : cercle sur chaque joueur et sur des paratonnerres ; le passer à un paratonnerre libre `[V]` (les cinq). Chacun le sien, à distance des autres `[V]` (Thonky, Game8). S'éloigner ensuite `[V]` (PC Invasion, Nerds & Scoundrels). Le garder augmente les dégâts de foudre subis `[V]` (CGW, Thonky, Game8, Game Ranbu). Huit paratonnerres à 20 unités du centre `[R]` (BossMod).
- Salve électrique (*Electric Burst*) : dégâts sur tous `[V]` (les cinq), toujours après la foudre `[R]` (Game8).
- Drain fulminant (*Thundercall*) : orbes au bord, une grosse et plusieurs petites `[V]` (PC Invasion, Game8 ; Thonky et Game Ranbu disent grosses et petites, sans nombre). Elles frappent plusieurs fois `[V]` (CGW, Thonky, PC Invasion).
- Fulguration large (*Wide Blaster*), puis Fléau à pointes (*Spike Flail*) `[V]` (CGW, Thonky, PC Invasion, Game8) ; se mettre sur le côté `[V]` (PC Invasion, MmoGah).
- Foudre avec les orbes : paratonnerre libre entre deux petites orbes `[R]` (Game8), loin de la grosse `[R]` (Game8) ; foudre et orbes ensemble `[V]` (CGW, PC Invasion, Game8, Thonky). Mieux vaut une orbe que la foudre `[R]` (PC Invasion).

Deuxième boss :

- Vagues d'ennemis ; deux canons sur trois tirent en ligne ; se mettre devant celui qui ne brille pas `[V]` (CGW, PC Invasion, Game8, Nerds & Scoundrels ; Thonky sans le nombre). Canons au nord `[V]` (Thonky, BossMod). Tank qui rassemble les ennemis `[R]` (Game8).
- Grand cercle sur un joueur au hasard `[V]` (CGW, PC Invasion) ; il tombe parfois sur la ligne sûre `[R]` (Game8). Projectile d'éther (*Aethershot*) et Échappement (*Exhaust*) en seconde vague `[R]` (CGW ; formes dans les données). Une ennemie saute sur le tank (CGW) : sans danger d'après BossMod, omis.
- Cercle lumineux qui lance sur la plateforme `[V]` (CGW, Thonky, PC Invasion, Nerds & Scoundrels). Il est au pied du mur nord, au milieu `[R]` (BossMod) ; Nerds & Scoundrels écrit « au centre de la salle ».
- Réaction défensive (*Defensive Reaction*) : dégâts sur tous `[V]` (les cinq), répétés `[V]` (Thonky, Game8).
- Rejet à la moitié de la vie, seconde vague, seconde montée `[V]` (CGW, Game8). Si le cœur survit, nouvelle vague `[V]` (Game8, Nerds & Scoundrels).
- Missiles lents, d'est et d'ouest `[V]` (CGW, Game8), en seconde vague `[V]` (CGW, Game8, Nerds & Scoundrels). Cinq groupes de trois `[R]` (CGW). Passer d'une ligne à l'autre `[R]` (Thonky).
- Projectile à impact terrestre (*Ground-to-ground Ballistic*) : poussée depuis le centre `[V]` (les cinq) ; se laisser pousser vers le canon éteint, ou l'annuler par Portée de bras ou Stoïcisme `[V]` (Game8 ; Game Ranbu). Seulement quand le canon du milieu est éteint `[R]` (CGW). Poussée de 10 unités `[R]` (BossMod). En seconde vague pour CGW ; Thonky la décrit dès la première `[?]` : la fiche dit « surtout la seconde ».
- Transcendance (*Limit Break*) à garder pour la seconde montée `[R]` (Thonky).

Dernier boss :

- Hurlement (*Twisted Scream*) : dégâts sur tous, puis pals qui explosent dans l'ordre de leur arrivée `[V]` (CGW, Thonky, PC Invasion, Game8). Se placer près des derniers `[R]` (Thonky), puis passer à la place des premiers une fois ceux-ci explosés `[V]` (Thonky, MmoGah). CGW dit les dégâts du cri légers, Thonky les dit élevés : la fiche ne tranche pas. Deux vagues de pals, puis trois à partir du troisième cri `[R]` (CGW) : omis.
- Cône vers un joueur au hasard `[V]` (CGW, Thonky).
- Partage en quatre coups `[V]` (CGW, PC Invasion, Nerds & Scoundrels).
- Marqueurs sur tous, puis second cercle à la même place `[V]` (les cinq). Aller au bord `[R]` (Thonky). Ne pas le prendre pour une zone à occuper `[R]` (Game8).
- Traversée de la salle avec pals sur les côtés `[V]` (CGW, PC Invasion, Game8, Thonky). Se mettre près des derniers pals, puis revenir au milieu `[V]` (PC Invasion, Game8, Nerds & Scoundrels). Projection `[R]` (CGW).
- Kan Rhai : croix à poser au bord, puis à quitter ; coups répétés `[V]` (Thonky, PC Invasion, CGW). Plusieurs joueurs plus tard `[V]` (CGW, PC Invasion). Un joueur au hasard pour CGW et Game8 ; jamais le tank pour Game Ranbu `[?]`.
- Cercles qui rétrécissent : place sûre au centre ou au bord, selon qu'un cercle occupe le milieu `[V]` (CGW, Thonky, PC Invasion, Game Ranbu).
- Forte explosion sur tous `[V]` (les cinq). Compression (*Flatten*) : gros coup sur le tank `[V]` (CGW, Thonky, Game8, Game Ranbu), tard dans le combat `[R]` (CGW).
- Ordre des attaques `[R]` (Game Ranbu, pour l'essentiel ; CGW).

Consignes par rôle : les guides distinguent peu les rôles. « Soignez » et « protégez-vous » ne font qu'expliquer ce qu'ils disent des dégâts.

Limites :

- Aucune source ne situe les orbes du premier boss, les pals ni les cercles qui rétrécissent : pas de schéma pour ces phases, sauf la traversée, où le côté des pals est un exemple.
- Schémas indicatifs `[?]` : paratonnerres déjà chargés, canons allumés, rangs et sens des missiles, place et direction des boss, place de la croix.
