# Sources — fiche d'instance : Risette-sur-lune

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Risette-sur-lune (*Smileton*) est un donjon facultatif sorti avec Endwalker (6.0). Une seule version. Les 50 notes officielles françaises de 6.0 à 7.58 liées depuis le journal des mises à jour ont été fouillées (noms du donjon, de la quête et des trois boss). Ce qui a changé `[O]` : plafond d'équipement de 600 et passage de « expert » à « donjons nv 90 » (6.2). Aucun changement de combat signalé : absence de mention, pas une confirmation.

**SPOILER.** Ce fichier nomme la quête, son PNJ et l'endroit où elle mène. La fiche ne les nomme pas. Les répliques et l'intrigue données par CGW ne sont pas reprises.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — page de la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/175e6a7245d/ | 2027-01-01 | « Version : mise à jour 7.58 » | Officiel : nomme les trois boss, récompenses |
| Lodestone FR — notes de la mise à jour 6.2 (et toutes les autres de 6.0 à 7.58) | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ ; les autres liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 6.0 à 7.58 | Officiel : plafond, missions aléatoires |
| Console Games Wiki (CGW) — Smileton | https://ffxiv.consolegameswiki.com/wiki/Smileton (`action=raw`) | 2027-01-01 | 6.0 (infobox), non daté | Objectifs, attaques, coffres |
| CGW — Cutting the Cheese | même site | 2027-01-01 | 6.0 | Quête, condition, étapes |
| Gamer Escape — Smileton | https://gamerescape.com/2021/12/22/ffxiv-endwalker-guide-level-90-dungeon-4th-zone/ | 2027-01-01 | 22 décembre 2021 (6.0) | Le plus détaillé : groupes d'ennemis, attaques dans l'ordre |
| Gamer Guides — accès et trois boss | https://www.gamerguides.com/final-fantasy-xiv-endwalker/guide/dungeons/smileton/how-to-unlock-smileton , `…/face-boss-smileton`, `…/frameworker-boss-smileton`, `…/the-big-cheese-boss-smileton` | 2027-01-01 | 6.0, non daté | Chemin, ordre, conseils par rôle, captures |
| TheGamer — Smileton Dungeon Guide | https://www.thegamer.com/final-fantasy-14-endwalker-smileton-dungeon-guide-walkthrough/ | 2027-01-01 | 20 décembre 2021 (6.0) | Quête, attaques des trois boss |
| Icy Veins — Smileton Full Dungeon Guide | https://www.icy-veins.com/ffxiv/smileton-full-dungeon-guide | 2027-01-01 | 10 décembre 2021 (6.0) | Attaques, ennemis ordinaires |
| FF14予習室 (japonais) | https://ru-eka.com/archives/10220 | 2027-01-01 | captures de janvier 2022 (6.0) | Explication pour débutants ; trajet dessiné sur les trois cartes |
| GAMEONLIFE (japonais) | https://gemajolife.net/ff14/ff14kouryaku/10000 | 2027-01-01 | 6.0, non daté | Attaques ; « pas de personnages du jeu » |
| Game8 (japonais) — スマイルトンの攻略方法 | https://game8.jp/ff14/417265 | 2027-01-01 | mis à jour le 20 novembre 2025 | Attaques, captures animées |
| ゆいのゲーム日記 (japonais) | https://yuigame.com/2022/01/09/ff14-capture-smileton-gimmick-commentary/ | 2027-01-01 | 9 janvier 2022 (6.0) | Résumé des trois boss |
| Sirus Gaming | https://sirusgaming.com/ffxiv-endwalker-dungeon-guide-smileton | 2027-01-01 | non daté (6.0) | Proche d'Icy Veins : ne compte pas comme recoupement |
| Dexerto | https://www.dexerto.com/final-fantasy/how-to-complete-smileton-dungeon-in-ffxiv-endwalker-all-encounters-bosses-how-to-start-1725831/ | 2027-01-01 | 6.0 | Suit CGW de près : ne compte pas comme recoupement |
| BossMod Reborn — module D07Smileton | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Endwalker/Dungeon/D07Smileton | 2027-01-01 | branche `main` | Code d'un outil tiers, lu pour ses seules mesures |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, TerritoryType, Map, MapMarker, Quest, Level, Aetheryte, Action, Status, BNpcName (en, fr, ja) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | version de données a6763f1ad063eb10 | Noms officiels, objectifs, Renforts, formes des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/u5d2/01 , `/02` , `/03` | 2027-01-01 | même version | Les trois cartes, 2048 × 2048 |

Illisibles : Gamer Escape Wiki et Pro Game Guides (contrôle anti-robot). Introuvables : Thonky, Guide Strats (404). Aucun guide écrit en français trouvé. Vidéo liée par CGW non regardée.

Indépendance : CGW, Gamer Escape, Gamer Guides, TheGamer, Icy Veins, FF14予習室, GAMEONLIFE et Game8 (« les huit ») sont rédigés séparément. Leur accord vaut recoupement.

## risette-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Smileton | Risette-sur-lune | ContentFinderCondition 794 |
| Cutting the Cheese | La face cachée de la lune `SPOILER` | Quest 69703 |
| Endwalker | Arpenteur des finitudes | Quest 70000 (quête préalable, dernière de l'épopée 6.0) |
| panic-stricken Loporrit | Loporrite tout affolé `SPOILER` | ENpcResident 1041861 |
| Arrive at, Clear Smileport | Atteindre, Franchir la porte de la Gaieté | InstanceContentTextData 30600, 30601 |
| Arrive at, Clear the Welcome Wheel | Atteindre, Franchir la place de l'Hospitalité | 30602, 30603 |
| Arrive at the Frame | Atteindre la Matrice du Bonheur | 30604 |
| Defeat the Big Cheese | Vaincre le Béatotron | 30605 |
| Face | visage imperturbable | BNpcName 10331 |
| relatively small face | visage changeant | BNpcName 10332 |
| Frameworker | ouvrier modeleur | BNpcName 10333 |
| printed worker | ouvrier manufacturé | BNpcName 10334 |
| smiley supporter | unité d'assistance tout sourire | BNpcName 10335 |
| the Big Cheese | Béatotron | BNpcName 10336 |
| Lines of Fire | Extériorisation | Action 26421 (3 s) |
| Frowny Face, Smiley Face | Humeur massacrante, Humeur euphorique | Action 26422, 26423 (rectangle, longueur 45, largeur 6, 7 s) |
| Mixed Feelings | Humeur instable | Action 26424 (rectangle, longueur 60, largeur 2, 7 s) |
| Smiley Face | Chouchou | Status 2763 (subir encore l'humeur euphorique augmente les dégâts) |
| Frowny Face | Souffre-douleur | Status 2764 (subir encore l'humeur massacrante augmente les dégâts) |
| Down for the Count | Au tapis | Status 783 |
| Upside Down | Saute d'humeur | Action 26425 (3 s) |
| Off My Lawn | Bourrade amicale | Action 26430, 27742 (rectangle 31 × 30, 5 s) |
| Temper, Temper | Flammes crépitantes | Action 26432 (cercle de rayon 5, 5 s) |
| Heart on Fire IV | Giga Feu crépitant | Action 26434 (une cible, 5 s) |
| Temper's Flare | Brasier crépitant | Action 26435 (rayon 60, 5 s) |
| Steel Beam | Assaut tailladant avant | Action 26436 (une cible, 5 s) |
| Circular Saw | Assaut tailladant omnidirectionnel | Action 26437 (rayon 40, 5 s) |
| Leap Forward | Assaut plongeant avant | Action 26438, 26439 (cercle de rayon 15, 7 s) |
| Omnidimensional Onslaught | Assaut omnidirectionnel en deux temps | Action 26441 (cône de 45°, `gl_fan045_1bf`, 5 s) |
| Print Workers | Manufacture d'ouvrier | Action 28092 (3 s) |
| Explosives Distribution | Distributeur de charges explosives | Action 26446 (3 s) |
| Iron Kiss | Charge explosive | Action 26445 (cercle de rayon 16, 1,5 s) |
| Right, Left Disassembler | Atomiseur droit, Atomiseur gauche | Action 26447, 26448 (rectangle, longueur 30, largeur 10, 8 s) |
| Piercing Missile | Missiles foreurs | Action 26449 (une cible, 5 s) |
| Violent Discharge | Décharge forcée | Action 26450 (rayon 60, 5 s) |
| Electric Arc | Arc électrique | Action 26451 (cercle de rayon 8, 5 s) |
| Leveling Missile | Missile de nivellement | Action 26453 (cercle de rayon 6, 5 s) |
| Dispense Explosives | Explosifs de forage | Action 27696 (3 s) ; japonais 採掘爆弾設置, « pose » |
| Explosive Power | Pose de mines de forage | Action 27697 (3 s) ; japonais 採掘爆弾起爆, « mise à feu » |
| Excavated | Mine de forage | Action 27698 (cercle de rayon 8) |
| Fire Fighter | Outils d'incinération | Action 26972, 28172 (anneau, intérieur 3, extérieur 12) ; nommé dans la fiche |
| Burst | Explosion ou Grosse explosion, selon la ligne | Action, ligne de ce donjon non identifiée ; piste : 26987, Grosse explosion, cercle de rayon 7, 3 s `[?]` ; la fiche ne donne que l'anglais |
| Portée de bras, Stoïcisme, Guérison | *Arm's Length*, *Surecast*, *Esuna* | Action 7548, 7559, 7568 |

Écarts et choix :

- Piège de nom `[O]` : en français, l'attaque 27697 s'appelle « Pose de mines de forage » alors qu'elle fait exploser les mines (japonais ; anglais d'après CGW, Gamer Escape, Gamer Guides, TheGamer, Icy Veins). La fiche le dit.
- Les objectifs ne nomment que le dernier boss ; la page officielle nomme les trois `[O]`. Aucun n'est masqué par le jeu, aucun ne dévoile l'histoire : en clair, comme le titre, déjà en clair dans la base.
- La quête, son PNJ et l'endroit où elle envoie (Mare Lamentorum `SPOILER`) en disent quelque chose : remplacés par une phrase neutre.

Cartes `[O]` (XIVAPI Map 706, 707, 708), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères (MapMarker 466 à 468), en % de l'image :

- `u5d2/01`, « Endroit du décor » : Porte de la Gaieté (43.2, 43.9).
- `u5d2/02`, « Envers du décor » : Espace de détente (43.9, 58.6), Eurythmorium (51.8, 51.8), Place de l'Hospitalité (55.4, 39.1).
- `u5d2/03`, « Décor en construction » : Route de la Liesse (54.7, 42.5), Matrice du Bonheur (43.5, 37.1).

## risette-normal

Mission 794 : niveau 90 (synchronisé à 90), niveau d'objet moyen 540 ou plus, 4 joueurs, limite de 90 minutes `[O]` (XIVAPI).

- Synchronisation du niveau d'objet à 600, ajoutée par la mise à jour 6.2 `[O]` (notes 6.2 ; `ItemLevelSync`).
- Donjon facultatif. Quête annexe 69703, niveau 90, à Vieille Sharlayan, X:11.8 Y:11.4 (calculé depuis la position du PNJ ; aussi CGW, TheGamer), à une trentaine d'unités à l'est de la grande éthérite (repère de la carte de la ville) `[O]` ; icône bleue des quêtes de déblocage (`EventIconType` 8) `[O]`. Elle ouvre le donjon `[V]` (CGW, TheGamer, Gamer Escape, Icy Veins, GAMEONLIFE). Elle fait d'abord voyager, puis entrer dans le donjon `[V]` (CGW, TheGamer).
- Condition : avoir fini la dernière quête de l'épopée de la 6.0 `[V]` (XIVAPI, `PreviousQuest` ; CGW, Game8, FF14予習室).
- Ni Renforts ni Adjuration `[O]` : la mission n'est pas parmi les 77 lignes de la feuille DawnContent. GAMEONLIFE le dit aussi pour l'Adjuration `[R]`. Mode exploration (`AllowExplorerMode`) et option « Sans restriction » (`AllowUndersized`) `[O]`. Qu'on puisse finir le donjon seul ainsi n'a pas été lu.
- Missions aléatoires `[O]` : « expert » jusqu'à la 6.1, puis « donjons nv 90 » (6.2) ; aujourd'hui « donjons avancés » (`HighLevelRoulette`).
- Récompenses : accessoires de niveau d'objet 560, mémoquartz allagois poétiques `[O]` (page de la mission).
- Trois boss, dans l'ordre `[O]` (page de la mission).

Parcours :

- Trois parties, trois cartes, un boss au bout de chacune `[O]` (cartes, objectifs). Un seul chemin `[R]` (FF14予習室 le trace sur les trois cartes ; cohérent avec le dessin des cartes).
- Première partie : des plateformes séparées, reliées par des portes noires qui téléportent `[V]` (TheGamer, Icy Veins, GAMEONLIFE, FF14予習室). Six morceaux, puis la salle du boss. Un trait continu sur cette carte traverserait le vide à chaque porte : non tracé.
- Deuxième partie : tracé de la fiche, d'après FF14予習室 `[R]` et le dessin de la carte `[O]`. Les coffres de CGW tombent sur ce chemin : (9.6, 12.8) et (11.6, 10.8) ; (12.5, 11.5) et (11.4, 8.4) sur la troisième carte `[R]`.
- Troisième partie : aucun mur, on peut réunir les quatre groupes, ce qui finit souvent mal ; les prendre deux par deux `[R]` (Gamer Guides). Un groupe à la fois pour une première visite : conseil de prudence, non tiré d'un guide.
- Ennemis ordinaires : pas de gros coup, mais beaucoup d'attaques automatiques si le tank est peu équipé `[R]` (Icy Veins). Cercles, lignes et cônes au sol `[V]` (Icy Veins, Gamer Escape ; données). Dans la troisième partie, Fire Fighter en anneau autour de l'unité d'assistance, Burst en cercle autour de la dynamite `[V]` (Icy Veins, Gamer Escape ; anneau aussi dans Gamer Guides), Burst pouvant suivre Fire Fighter `[R]` (Icy Veins). Eaux souillées (*Sewer Water*), demi-cercle à gauche ou à droite `[V]` (Icy Veins, Gamer Guides) : non détaillé dans la fiche.

Salles, d'après le dessin des cartes, conformes aux repères et aux centres de BossMod `[V]` :

- Premier boss : carré de 30 unités, centre (43.46, 43.95) sur `u5d2/01`. Écart : BossMod donne 40 unités de côté. 30 est retenu : c'est la mesure de la carte, la largeur de la poussée (31 × 30), et la somme de quatre rangées de 6 et trois lignes de 2.
- Deuxième : cercle de rayon 20 unités, centre (55.37, 39.06) sur `u5d2/02`.
- Dernier : rectangle de 29 × 20 unités, centre (43.46, 37.11) sur `u5d2/03`.

Commun aux trois combats : rater une mécanique laisse Vulnérabilité augmentée deux minutes, cumulable `[R]` (CGW).

Visage imperturbable :

- Il se tient au bout de la salle opposé à l'arrivée `[R]` (capture de Gamer Guides), donc au nord d'après la carte ; il ne bouge pas `[R]` (Gamer Guides).
- Extériorisation (*Lines of Fire*), première attaque `[V]` (Gamer Guides, Gamer Escape) : lien avec les visages d'un côté, à l'est ou à l'ouest `[R]` (Icy Veins), puis de l'autre côté `[V]` (Gamer Guides, GAMEONLIFE). Quatre rangées ; visage bleu : Chouchou ; visage rouge : Souffre-douleur `[V]` (les huit). Alterner les couleurs ; deuxième fois la même : gros dégâts et Au tapis ; troisième : K.O. `[V]` (CGW, TheGamer, Gamer Guides, Gamer Escape).
- Lignes minces entre les rangées : mortelles `[V]` (CGW, FF14予習室) ; Gamer Escape dit « seulement des dégâts » `[?]`. La fiche écrit « peuvent vous mettre K.O. ».
- Bourrade amicale (*Off My Lawn*) : poussée du nord ou du sud `[V]` (Icy Veins, Gamer Guides, Game8) ; GAMEONLIFE ne cite que le nord. D'une rangée `[V]` (Gamer Guides, Gamer Escape, Game8, FF14予習室, GAMEONLIFE, ゆい) ; 8 unités `[R]` (BossMod), soit l'écart entre deux rangées. Un cercle par joueur en même temps, Flammes crépitantes (*Temper, Temper*) `[V]` (TheGamer, Gamer Escape, Gamer Guides). Les actions contre le recul marchent `[V]` (CGW, Gamer Escape, GAMEONLIFE).
- Saute d'humeur (*Upside Down*) : tous les visages se retournent, les couleurs s'inversent `[V]` (CGW, TheGamer, Gamer Guides, GAMEONLIFE, Gamer Escape). Game8 dit « au hasard » : non repris, les données et les autres parlent d'un retournement. Entre les deux côtés de la deuxième série `[R]` (Gamer Guides) ; Gamer Escape le place juste avant.
- Ensemble : se placer une rangée avant `[V]` (Gamer Escape, GAMEONLIFE, Game8, FF14予習室). La poussée passe d'abord : incantation de 5 s contre 7 s `[O]` ; aussi FF14予習室.
- Giga Feu crépitant (*Heart on Fire IV*) sur le tank, Brasier crépitant (*Temper's Flare*) sur tous `[V]` (les huit, sauf FF14予習室).
- Si le soigneur tombe, le combat est souvent perdu `[R]` (Gamer Guides).

Ouvrier modeleur :

- Assaut tailladant omnidirectionnel (*Circular Saw*) en ouverture, sur tous ; Assaut tailladant avant (*Steel Beam*) sur le tank `[V]` (CGW, TheGamer, Gamer Guides, Gamer Escape, Icy Veins ; ouverture : Gamer Guides, Gamer Escape).
- Assaut plongeant avant (*Leap Forward*) : il va au centre et se tourne `[R]` (Gamer Escape), saut devant lui, grand cercle à l'arrivée `[V]` (les huit), flèches `[V]` (TheGamer, Gamer Guides, Gamer Escape, Game8). Aller à l'opposé `[V]` (CGW, TheGamer, FF14予習室, Gamer Guides). Longueur du saut : non documentée `[?]`.
- Manufacture d'ouvrier (*Print Workers*) : deux robots reliés, deux copies qui sautent `[V]` (les huit). La première fois, plutôt vers le centre `[R]` (Gamer Guides). Ensuite, les robots se déplacent `[V]` (TheGamer, Gamer Escape) et visent des endroits différents `[V]` (Gamer Guides, Game8). Se cacher du regard des robots `[R]` (FF14予習室).
- Assaut omnidirectionnel en deux temps (*Omnidimensional Onslaught*) : quatre cônes, puis quatre entre eux `[V]` (CGW, TheGamer, Gamer Guides, Gamer Escape, GAMEONLIFE, Game8). D'abord en croix (nord, sud, est, ouest) `[V]` (CGW, Gamer Guides).
- Copies puis saut du boss `[V]` (Gamer Guides, Gamer Escape, FF14予習室, GAMEONLIFE). Copies avec les cônes `[V]` (Gamer Escape, Icy Veins, GAMEONLIFE, Game8).
- Le garder à son point de départ, entre les deux robots `[R]` (Gamer Guides).

Béatotron :

- Il ne bouge pas `[R]` (Gamer Guides). On arrive par l'est de la salle `[O]` (carte) ; il est au bout opposé, à l'ouest `[R]` (FF14予習室 : carte avec la position du joueur ; GAMEONLIFE : « côté du boss » et « côté de l'entrée »). Le rayon de 30 × 10 couvre alors exactement une moitié de la salle `[O]` (données). Écart : Gamer Guides et Icy Veins parlent de tapis « à l'ouest et à l'est » : à comprendre comme à gauche et à droite face au boss, seul sens compatible avec la carte.
- Distributeur de charges explosives (*Explosives Distribution*), première attaque `[V]` (Gamer Guides, Gamer Escape) : une bombe par tapis roulant. Une flèche, elle s'arrête près du boss, le fond est sûr ; trois flèches, elle va au fond, le côté du boss est sûr `[V]` (les huit, CGW disant « plusieurs »). ゆい se contredit sur ce point : non comptée. Écart : TheGamer et Sirus décrivent aussi d'autres endroits sûrs, non repris. Zone visible trop tard `[R]` (FF14予習室 ; Action 26445 : 1,5 s). Place exacte des bombes : supposée `[?]`.
- Missiles foreurs (*Piercing Missile*) sur le tank, Décharge forcée (*Violent Discharge*) sur tous `[V]` (CGW, TheGamer, Gamer Guides, Icy Veins, Gamer Escape, GAMEONLIFE). Gamer Escape parle d'éclaboussures autour du tank : non repris, les données donnent une seule cible. Plus fort si l'on a raté une esquive `[R]` (Gamer Guides).
- Explosifs de forage (*Dispense Explosives*) : deux mines `[V]` (les huit ; aussi ゆい), du même côté, une devant et une au fond, l'autre côté restant libre `[V]` (Gamer Escape, FF14予習室, Game8). Elles explosent si l'on s'approche `[V]`, et repoussent `[V]` (TheGamer, Gamer Escape) ; Paralysie `[V]` (Gamer Guides, ゆい), à retirer avec Guérison `[R]` (Gamer Guides). Plus larges que ce qu'on voit `[V]` (Gamer Escape, FF14予習室). Explosives Distribution arrive pendant qu'elles sont là `[V]` (Gamer Guides, Gamer Escape, GAMEONLIFE). Pose de mines de forage (*Explosive Power*) les fait exploser `[V]` (voir `risette-noms`).
- FF14予習室 propose que le tank fasse sauter exprès la mine proche du boss sous une action qui annule les dégâts `[R]` : non repris, trop risqué pour un débutant.
- Atomiseur gauche ou droit (*Left*, *Right Disassembler*) : bras du boss ; face à lui, le côté sûr est celui que dit le nom `[V]` (Gamer Escape, FF14予習室, GAMEONLIFE, ゆい ; CGW, TheGamer et Game8 : côté du point de vue du boss). Avec les bombes `[V]` (Gamer Guides, Gamer Escape, FF14予習室, Game8, GAMEONLIFE).
- Arc électrique (*Electric Arc*) : se regrouper ; Missile de nivellement (*Leveling Missile*) : s'écarter `[V]` (les huit, sauf FF14予習室 ; aussi ゆい). Dans l'ordre de Gamer Escape, des mines sont aussi au sol pour le premier `[R]`. Le second pendant que des mines sont au sol `[V]` (Gamer Escape, Game8) ; un joueur peut se placer entre les deux mines `[R]` (Game8).
- Mines, bombes et rayon ensemble vers la fin `[V]` (Gamer Guides, Gamer Escape). Quand les mines et la bombe lointaine sont toutes deux du côté épargné par le rayon, la place est très réduite : attendre les bombes au fond de l'autre côté, puis revenir vite `[V]` (Gamer Escape, ゆい), par le milieu de la salle `[R]` (ゆい). Les mines sont encore au sol `[V]` (Gamer Escape, ゆい). Où s'arrêter exactement : aucun guide ne le précise, la fiche ne le dit donc pas. Avec une seule flèche de ce côté, place correcte devant la mine du fond `[R]` (Gamer Escape) ; non dessiné : avec les places supposées des bombes, ce coin n'apparaît pas.

Consignes par rôle : les guides distinguent peu les rôles. « Soignez » et « protégez-vous » ne font qu'expliquer ce qu'ils disent des dégâts.

Limites :

- Les schémas sont indicatifs `[?]` : tailles des zones et des salles d'après les données, les mesures et les cartes ; couleurs des rangées, sens de la poussée, sauts, mines, bombes et place des joueurs sont des exemples.
- Presque tous les guides datent de décembre 2021 et janvier 2022 ; aucune note officielle ne signale de changement depuis.
