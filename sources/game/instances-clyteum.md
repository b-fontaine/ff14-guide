# Sources — fiche d'instance : Le Clyteum

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 7.5 (28 avril 2026). Les notes officielles de 7.51, 7.55, 7.56, 7.57 et 7.58 ne le citent pas : aucun changement annoncé depuis sa sortie `[O]`.
Ce fichier ne raconte ni l'intrigue ni les scènes du donjon, et la fiche non plus. La description officielle de la mission, l'introduction des guides, les sections « Dialogue » du Console Games Wiki, les répliques de InstanceContentTextData et la description de la carte de Triple Triade racontent l'histoire : lus, non repris.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 7.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/08da97d52cca7f154f6fd1238a8744f9586bff0d/ | 2027-01-01 | 7.5 | Officiel : ajout du donjon, Renforts, Adjuration, mode exploration, niveau d'objet, missions aléatoires. Conditions d'accès masquées (« ??? ») |
| Lodestone FR — notes 7.51, 7.55, 7.56, 7.57, 7.58 | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 7.51 à 7.58 | Cherchées pour « Clyteum » : aucune mention |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/9b60aea1679/ | 2027-01-01 | « Version : mise à jour 7.58 » | Noms et ordre des boss, récompenses |
| CGW — The Clyteum | https://ffxiv.consolegameswiki.com/wiki/The_Clyteum (lu en texte brut, `action=raw`) | 2027-01-01 | page révisée le 2026-12-13 | Infobox, objectifs, attaques des trois boss, coffres |
| CGW — pages liées | `…/Two_Worlds_Entwined`, `…/Chort`, `…/Eye_of_the_Scorpion`, `…/Malphas` | 2027-01-01 | 7.5 (infobox) | Quête (« unlocks = dg The Clyteum ») ; coordonnées du chort |
| Thonky — The Clyteum, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-clyteum | 2027-01-01 | non daté, décrit la version 7.5 | Attaques des trois boss |
| Icy Veins — The Clyteum Dungeon Guide | https://www.icy-veins.com/ffxiv/the-clyteum-full-dungeon-guide | 2027-01-01 | 7.5, mis à jour le 29 avril 2026 | Attaques, ennemis du chemin. Écrit au lendemain de la sortie ; nomme par erreur le donjon « Mistwake » à deux endroits |
| Game8 — クルティウス魔導工廠攻略 | https://game8.jp/ff14/782225 | 2027-01-01 | 7.5, mis à jour le 11 décembre 2026 | En japonais : principales attaques des trois boss |
| EpicCarry — The Clyteum Dungeon Guide | https://epiccarry.com/blogs/ffxiv-the-clyteum-dungeon-guide/ | 2027-01-01 | mis à jour le 2 août 2026 | Reprend en grande partie CGW et Icy Veins : ne compte pas comme recoupement |
| DVING — The Clyteum Dungeon Guide | https://dving.net/guides/ffxiv-the-clyteum-guide | 2027-01-01 | mis à jour le 18 octobre 2026 | Même réserve |
| Overgear — The Clyteum | https://overgear.com/guides/ffxiv/the-clyteum/ | 2027-01-01 | 24 avril 2026, avant la sortie | Écarté : aucun combat décrit, niveau et entrée faux |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, ContentTodo, InstanceContentTextData, DawnContent, TerritoryType, Map, MapMarker, PlaceName, ParamGrow, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | version de données a6763f1ad063eb10 | Noms officiels, objectifs, Renforts, formes et durées des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/m6d2/01 , `/02`, `/03` | 2027-01-01 | même version | Les trois cartes du donjon, 2048 × 2048 |

Illisibles : Gamer Escape (403), boostmatch.gg (530). Vidéo liée par CGW non regardée.

Indépendance : CGW, Thonky, Icy Veins et Game8 ont des textes rédigés séparément. Leur accord vaut recoupement.

## clyteum-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Clyteum | Le Clyteum | ContentFinderCondition 1011 ; PlaceName 5529 |
| Two Worlds Entwined | Deux mondes voisins | Quest 71007 |
| Garlemald | Garlemald | PlaceName 3710 |
| Commercium | Commercium | PlaceName 5497 (première carte) |
| Manufactory Vallum | Chemin de l'usine | PlaceName 5498 (deuxième carte) |
| Forum Floricomum | Forum Floricomum | PlaceName 5507 |
| Stockyard | Site de dépôt des ressources | PlaceName 5508 |
| Secure Test Site | Site d'essai sécurisé | PlaceName 5509 |
| Clear the Commercium | Franchir le commercium | InstanceContentTextData 44511 (objectif 1) |
| Defeat the eye of the scorpion | Vaincre l'œil blindé | InstanceContentTextData 44512 (objectif 2) |
| Clear a path to the Clyteum | Atteindre le Clyteum | InstanceContentTextData 44513 (objectif 3) |
| Defeat the chort | Vaincre le chort | InstanceContentTextData 44514 (objectif 4) |
| Clear the Clyteum | Franchir le Clyteum | InstanceContentTextData 44515 (objectif 5) |
| Defeat Malphas | Vaincre Malphas | InstanceContentTextData 44516 (objectif 6) |
| eye of the scorpion | œil blindé | BNpcName 14716 |
| chort | chort | BNpcName 14734 |
| Malphas | Malphas | BNpcName 14758 |
| visitant trapper | trappeur visiteur | BNpcName 14708 |
| Eyes on Me | Œil sur moi | Action 48896 (rayon 35, 5 s) |
| Petrifying Beam | Rayon pétrifiant | Action 48891, 50177, 50178 (cône de rayon 70, 8,5 s) et 48902 (11,5 s) ; dessin au sol `er_gl_fan100` : 100° |
| Motion Scanner | Balayage de scanner | Action 48893 (4 s) |
| Launch | Lancement | Action 48895 (une cible, immédiat) |
| Surface Missile | Missiles sol-sol | Action 48898 (cercle de rayon 5, 3 s) |
| Anti-personnel Missile | Missile antipersonnel | Action 48899 (cercle de rayon 6, 5 s) |
| Penetrator Missile | Missile à énergie cinétique | Action 48901 (cercle de rayon 6, 5 s) |
| Ripples of Gloom | Onde des ténèbres | Action 48884 (5 s) et 49231 (rayon 50) |
| Mortifying Flesh | Boule de chair | Action 48868 à 48876, 50400 (48876 et 50400 : rectangle, longueur 40, largeur 16, 3 s) |
| Bodyweight Exorcism | Chair écraseuse | Action 48878 (rayon 20, 2,8 s, dessin de projection `nockback`) ; 48882 (cercle de rayon 4, 6 s, dessin de tour à partager `share_trap`) |
| Basic Vomit | Vomi basique | Action 50361 (cône de rayon 50, 5 s ; `gl_fan120` : 120°) |
| Evil Emission | Geyser de ténèbres | Action 48885 (cercle de rayon 5, 5 s) |
| Profane Pressure | Détonation ténébreuse | Action 48887 (cercle de rayon 6, 5 s) |
| Rubbish Disposal | Mise au rebut | Action 48920 (rayon 50, 5 s) |
| Scrap Meddle | Récupération de déchets | Action 48921 (2,3 s) |
| Puppet Strings | Fils de marionnette | Action 48922 (5 s) |
| Puppet Pair | Jeu de marionnettes | Action 48923 (5 s) |
| Puppet Mastery | Maîtrise du marionnettiste | Action 48925 (13 s) |
| Wrathful Wire | Fils lubriques | Action 48928 (cercle de rayon 5, 5 s) |
| Gluttonous Wire | Fils gloutons | Action 48930 (cercle de rayon 6, 5 s) |
| String Up | Ensecrètement | Action 48931 (rayon 50, 5 s) ; Status 5407 : « La cible est transformée en marionnette et attaque ses alliées. » |
| Void Dark | Vide ténébreux | Action 50313 (cône de rayon 30, 5 s ; `gl_fan180` : 180°) |
| Shadow Play | Jeu d'ombres | Action 50314 (cercle de rayon 6, 5 s) |
| Arachne Web | Toile d'Arachné | Action 48966 (cercle de rayon 6, 4 s) ; ligne rattachée au donjon par son numéro voisin (interprétation) |
| Motion Tracker | Détections des mouvements | Status 5191 : « Les mouvements de la cible sont détectés. » |
| Petrification | Pétrification | Status 4891 (et d'autres lignes de même nom), non retirable |
| Vulnerability Up | Vulnérabilité augmentée | Status 3366 (et d'autres lignes de même nom) |
| Arm's Length | Portée de bras | Action 7548 (action de rôle) |
| Surecast | Stoïcisme | Action 7559 (action de rôle) |
| Sprint | Sprint | Action 29057 (et d'autres lignes de même nom) |

Écarts entre le français et l'anglais `[O]` : le premier boss est « l'œil blindé » en français, *eye of the scorpion* (l'œil du scorpion) en anglais ; le troisième objectif dit « Atteindre le Clyteum » en français, « Clear a path to the Clyteum » en anglais. La fiche suit le français. Aucun boss n'est masqué par « ??? ».

Lecture des feuilles : `CastType` 2 = cercle, 12 = rectangle, 13 = cône ; `EffectRange` = rayon ou longueur ; `XAxisModifier` = largeur ; `Cast100ms` ; `Omen.Path` = dessin au sol. Les attaques des marionnettes n'ont pas été identifiées dans les feuilles : leurs tailles sont inconnues.

Une seule mission porte ce nom : ContentFinderCondition 1011 `[O]` (données du projet, `missions.json`).

Cartes `[O]` (XIVAPI Map 1198 à 1200), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères (MapMarker 738 à 740), en % de l'image :

- `m6d2/01`, Commercium : Transeptimum (40.5, 65.9), Via Varis (45.4, 50.8), Cardo VI (59.1, 48.3), et avec une icône (60442) Forum Floricomum (57.3, 39.6).
- `m6d2/02`, Chemin de l'usine : Chemin du personnel d'usine (41.0, 61.5), Chemin boisé d'Éblana Nord (52.2, 51.3), et avec une icône Site de dépôt des ressources (52.8, 35.3).
- `m6d2/03`, Le Clyteum : Entrée du Clyteum (44.7, 78.6), Dock I (61.0, 39.1), et avec une icône Site d'essai sécurisé (62.0, 23.9).

## clyteum-normal

Le Clyteum, mission 1011 : niveau 100, niveau d'objet moyen 750 ou plus, 4 joueurs (1 tank, 1 soigneur, 2 DPS), limite de 90 minutes `[O]` (XIVAPI ; notes officielles 7.5).

- Plafond d'équipement : `ItemLevelSync` vaut 0 dans ContentFinderCondition ; ni la fiche ni la note n'en disent rien.
- Donjon demandé par l'épopée `[V]` (CGW, Thonky, Game8). Quête « Deux mondes voisins » (*Two Worlds Entwined*, Quest 71007), niveau 100 ; la mission est ouverte pendant cette quête `[V]` (CGW, Thonky, Icy Veins, Game8). La page du site prend le PNJ et les coordonnées dans les données du jeu.
- Entrée : Garlemald, vers 32.1, 16.4 `[R]` (CGW ; DVING donne la même).
- Renforts (*Duty Support*), Adjuration (*Trust*) et mode exploration possibles `[O]` (notes officielles 7.5 ; XIVAPI, DawnContent 37 pointe sur la mission 1011). L'Adjuration n'y donne pas d'expérience `[R]` (CGW).
- Mission aléatoire « expert », dont le niveau d'objet requis est passé de 735 à 750 `[O]` (notes officielles 7.5 ; `ExpertRoulette`).
- Récompenses : équipement praemagitek de niveau d'objet 765 `[O]` (Base de données d'Éorzéa).
- Trois boss, dans l'ordre : l'œil blindé, le chort, Malphas `[O]` (objectifs du jeu, Base de données d'Éorzéa).

Parcours :

- Trois zones, une carte chacune, un boss au bout de chacune `[O]` (cartes et repères). La première n'offre qu'un chemin. Supposé `[?]` : le point de départ, au bout du sud.
- Entre le premier et le deuxième boss : le trappeur visiteur lance Toile d'Arachné (*Arachne Web*), grand cercle au sol sur un chemin étroit `[R]` (Icy Veins ; EpicCarry le reprend). Les groupes avant le premier et avant le dernier boss n'ont rien de menaçant `[R]` (Icy Veins ; EpicCarry le reprend, en ajoutant que le tank doit se protéger et le soigneur être prêt). S'arrêter dans un endroit large plutôt que dans un couloir `[R]` (EpicCarry seul).
- Icy Veins conseille d'enchaîner tous les groupes jusqu'au mur : non repris, le public du site joue tranquillement.
- Coffres d'après CGW : (9.5, 13.4), (11.6, 11.1), (8.7, 16.0), (13.2, 10.4) `[R]`. Non repris dans la fiche.

Salles des boss : le jeu marque chacune des trois d'un repère à icône, au bout de sa carte `[O]` ; le rattachement de chaque boss à sa salle suit l'ordre des objectifs. CGW nomme Stockyard et Secure Test Site comme salles des boss 2 et 3 et situe le chort en 11.8, 8.2, soit 52.7, 35.1 en % de la carte : au centre de la salle ronde `[V]`.

- Œil blindé : Forum Floricomum, centre vers 57.1, 39.8, rayon ≈ 3,1 % (≈ 32 unités).
- Chort : Site de dépôt des ressources, centre vers 52.7, 35.5, rayon ≈ 1,9 % (≈ 20 unités).
- Malphas : Site d'essai sécurisé, centre vers 61.8, 24.1, rayon ≈ 2,4 % (≈ 25 unités).

Commun aux trois combats : rater une mécanique laisse Vulnérabilité augmentée une minute, cumulable `[R]` (CGW ; DVING le reprend).

Œil blindé :

- Œil sur moi (*Eyes on Me*) : dégâts magiques sur tous `[V]` (CGW, Thonky, Icy Veins, Game8). La première fois, le bord devient dangereux et l'aire se réduit à un carré `[R]` (CGW ; EpicCarry le reprend).
- Rayon pétrifiant (*Petrifying Beam*) : le cône bouge avant de se fixer, à gauche ou à droite ; passer de l'autre côté `[V]` (CGW, Thonky, Icy Veins, Game8 ; données : 100°). Rester près du boss en attendant `[V]` (Thonky, Game8). Sa tête, ou son regard, tourne du côté visé `[V]` (CGW, Game8). Le boss va au mur nord `[R]` (CGW ; Game8 : au fond de la salle). Pétrification si l'on est touché `[R]` (CGW ; le nom de l'attaque s'accorde). EpicCarry déconseille d'attendre l'arrêt complet du cône.
- Missiles sol-sol (*Surface Missile*) : petits cercles dans toute la salle `[V]` (CGW, Thonky ; données : rayon 5). Moment : pendant le deuxième Rayon pétrifiant d'après CGW, après un Œil sur moi tardif d'après Thonky.
- Balayage de scanner (*Motion Scanner*) : bande qui traverse la salle ; bouger ou agir dedans fait exploser et projette en l'air `[V]` (CGW, Icy Veins, Game8 ; Thonky pour le mouvement). Rengainer l'arme pour ne pas bouger `[R]` (Game8) ; les attaques automatiques comptent comme une action `[R]` (EpicCarry). La bande vient de la gauche ou de la droite `[R]` (Game8).
- Missile à énergie cinétique (*Penetrator Missile*) : marque de regroupement `[V]` (CGW, Thonky, Icy Veins). Cible : au hasard d'après CGW, un soigneur d'après Icy Veins, « a player » d'après Thonky. Sans barre d'incantation `[R]` (CGW).
- Missile antipersonnel (*Anti-personnel Missile*) : cercle sur chaque joueur, s'écarter `[V]` (CGW, Thonky ; données : rayon 6). Combiné avec le balayage d'après CGW, juste après d'après Thonky.

Chort :

- Onde des ténèbres (*Ripples of Gloom*) : dégâts sur tous `[V]` (les quatre). Le bord devient dangereux `[V]` (CGW : dès la première fois ; Thonky : « the unsafe ring around the combat area »).
- Boule de chair (*Mortifying Flesh*) : il tourne, frappe en ligne devant lui, roule hors de la salle, puis la traverse en ligne `[V]` (les quatre ; données : largeur 16). Deux traversées plus tard dans le combat `[V]` (CGW, Game8).
- Chair écraseuse (*Bodyweight Exorcism*), première forme : retombe au centre et repousse ; aller au centre après la traversée `[V]` (Thonky ; CGW, Icy Veins, Game8 pour la projection). Portée de bras ou Stoïcisme `[V]` (Game8 ; CGW : « can be prevented with knockback immune »).
- Vomi basique (*Basic Vomit*) : cône devant lui `[V]` (les quatre ; données : 120°). Tourné vers un joueur `[R]` (CGW ; EpicCarry ajoute : pas toujours le tank). Côté ou dos `[R]` (Game8).
- Chair écraseuse, seconde forme : quatre tours l'une après l'autre, tout le groupe dans chacune, dans l'ordre d'apparition `[V]` (Thonky ; CGW, Icy Veins, Game8 : quatre tours à partager). Sprint, et soins importants `[R]` (Game8).
- Geyser de ténèbres (*Evil Emission*) : cercle sur chaque joueur, s'écarter `[V]` (CGW, Thonky, Icy Veins).
- Détonation ténébreuse (*Profane Pressure*) : regroupement `[V]`. Cible : le soigneur (CGW, Icy Veins), au hasard (Thonky).

Malphas :

- Mise au rebut (*Rubbish Disposal*) : dégâts sur tous `[V]` (CGW, Thonky, Icy Veins). La première fois, le bord devient dangereux `[R]` (CGW).
- Jeu d'ombres (*Shadow Play*) : gros coup sur le tank, en cercle `[V]` (CGW, Icy Veins ; données : rayon 6).
- Vide ténébreux (*Void Dark*) : tout ce qui est devant lui ; passer derrière `[V]` (CGW, Thonky, Icy Veins ; données : 180°). Tourné vers un joueur `[R]` (CGW). Rester près de lui `[R]` (EpicCarry).
- Récupération de déchets (*Scrap Meddle*) : bandes, qui laissent des marionnettes `[V]` (les quatre). Des petites et une grande, puis deux grandes `[R]` (CGW ; Game8 confirme deux grandes pour Maîtrise du marionnettiste).
- Fils de marionnette (*Puppet Strings*) : cône des grandes, cercle des petites `[V]` (les quatre). Barre de marionnettiste au-dessus de celles qui attaquent `[R]` (Thonky). La grande d'abord, les petites ensuite `[R]` (CGW). Le cône part vers le milieu de la salle `[V]` (Icy Veins, Game8).
- Jeu de marionnettes (*Puppet Pair*) : toutes à la fois `[V]` (CGW, Thonky). Pas entre les deux grandes, loin des petites `[V]` (Thonky ; Icy Veins : éviter la zone opposée aux deux). Suivi de Vide ténébreux `[R]` (Thonky). Thonky conseille de se tenir près d'une grande.
- Ensecrètement (*String Up*) : bouger jusqu'à la fin du compte à rebours, sinon le personnage attaque ses alliés `[V]` (CGW, Icy Veins, Game8 ; statut 5407). Désaccord `[?]` : Thonky décrit deux symboles, « lecture » (bouger) et « pause » (s'arrêter) ; les trois autres ne parlent que de bouger. La fiche donne la consigne commune et signale l'autre.
- Maîtrise du marionnettiste (*Puppet Mastery*) : les marionnettes tournent autour de la salle puis attaquent de leur place finale `[V]` (les quatre ; données : 13 s). Se tenir près d'une grande, du côté étroit du cône `[V]` (Thonky, Game8).
- Fils lubriques (*Wrathful Wire*) : cercle sur chaque joueur, s'écarter `[V]` (CGW, Icy Veins ; données : rayon 5). Juste après Maîtrise du marionnettiste `[R]` (CGW).
- Fils gloutons (*Gluttonous Wire*) : regroupement `[V]`. Cible : le soigneur (CGW, Icy Veins), au hasard (Thonky).

Consignes par rôle : les guides distinguent peu les rôles. « Soignez » et « protégez-vous » ne font qu'expliquer ce qu'ils disent des dégâts.

Limites :

- Aucune source ne donne la durée des phases, la taille du carré du premier combat, celle des bords dangereux, ni la place des tours et des marionnettes. L'ordre complet des attaques ne vient que de CGW.
- Les schémas sont indicatifs : la taille des cercles, l'ouverture des cônes des boss et la largeur de la traversée du chort suivent les données du jeu à l'échelle de la carte (1 unité ≈ 1,22 % d'un recadrage de côté 8) ; le reste est supposé `[?]`, y compris l'ouverture des cônes et la taille des cercles des marionnettes.
