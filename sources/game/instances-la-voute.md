# Sources — fiche d'instance : La Voûte

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 3.0 (Heavensward). Le patch 6.2 (23 août 2022) y a ajouté les Renforts et n'a changé que « le positionnement d'une partie des monstres » et des indices visuels : les notes ne citent aucun combat de boss, qui n'ont donc sans doute pas été refaits (interprétation) : un guide de 2015 est tenu pour encore valable pour eux. Aucun guide n'a été revérifié au patch 7.58.

Ce fichier ne raconte ni l'intrigue ni les scènes du donjon, et la fiche non plus. La description officielle de la mission, le journal de la quête, les répliques affichées pendant les combats et les sections « Lore », « Dialogue » et « Duty Support » du Console Games Wiki nomment des personnages et racontent l'histoire : lus, non repris. Les seuls passages marqués SPOILER ci-dessous sont les noms des trois boss et un mot sur le déroulé, que la fiche ne donne pas (voir « la-voute-spoiler »).

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2026-12-31 | 6.2 | Officiel : La Voûte ajoutée aux Renforts ; « Le positionnement d'une partie des monstres a été modifié » ; indices visuels de certains mécanismes modifiés |
| Lodestone FR — index des notes de mise à jour | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | toutes | Les 143 liens de l'index ont été téléchargés et cherchés pour « La Voûte » : six pages la citent (3.1, 3.2, 4.4, 5.1, 6.1, 6.2), voir « la-voute-normal » |
| Lodestone FR — notes 3.1, 3.2, 4.4, 5.1, 6.1 | `…/topics/detail/6f2a8c191fb77c45b711fdee13414a027fb57a2c`, `…/c943d03754b1b6b7b654986a73d17865e9119f1e`, `…/ce74e2ad1e57b12fe53b8ba0fd64915062c02ca7`, `…/7e1681a9fe909378b0c6433f0087bd5726356933`, `…/eb8d77e9276687d34630094f0449af5d93b50015/` | 2026-12-31 | 3.1 à 6.1 | Officiel : expérience et prix de revente (3.1), mission aléatoire des mentors (3.2), escouades (4.4), niveau d'objet minimal 115 (5.1), une liste de donjons (6.1, objet non relevé). Aucune ne touche aux combats |
| CGW — The Vault | https://ffxiv.consolegameswiki.com/wiki/The_Vault (lu en texte brut, `action=raw`) | 2026-12-31 | page actuelle ; dit que l'ajout des Renforts en 6.2 a changé la progression et les boss | Infobox (quête, entrée, niveaux, modes), ennemis, attaques des trois boss, coordonnées des quatre coffres |
| CGW — A Knight's Calling | https://ffxiv.consolegameswiki.com/wiki/A_Knight%27s_Calling (`action=raw`) | 2026-12-31 | 3.0 | Quête : donneuse, lieu, « unlocks = dg The Vault » |
| CGW — Patch 6.2 | https://ffxiv.consolegameswiki.com/wiki/Patch_6.2 (`action=raw`) | 2026-12-31 | 6.2 | Renforts pour cinq donjons dont The Vault |
| Thonky — The Vault, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-vault | 2026-12-31 | « Page last updated October 12, 2022 » (après 6.2) | Déroulé du chemin salle par salle, attaques des trois boss, scène à la fin |
| GameSkinny — FFXIV Heavensward: The Vault Dungeon Guide | https://www.gameskinny.com/88xga/ffxiv-heavensward-the-vault-dungeon-guide | 2026-12-31 | publié le 29 juin 2015 (patch 3.0) | Attaques des trois boss, avant et après le changement de phase ; dit les groupes d'ennemis du chemin difficiles |
| FFXIV Info — The Vault Dungeon | https://www.ffxivinfo.com/?p=2655 | 2026-12-31 | page de 2021 | Déblocage (quête, donneuse, lieu), quatre cartes « dans l'ordre d'entrée » ; aucune mécanique |
| XIVAPI v2, feuilles ContentFinderCondition, ContentFinderConditionTransient, InstanceContent, InstanceContentTextData, DawnContent, TerritoryType, Map, MapMarker, PlaceName, Quest, Action, Status, BNpcName, Item (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, objectifs, Renforts, formes et durées des attaques, cartes, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/r2d2/01 à /04 | 2026-12-31 | même version | Les quatre cartes du donjon, 2048 × 2048 |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Mission 34 ; quête 67176 |

Illisibles ou absents : TheGamer (404 aux deux adresses essayées), guidestrats (404), Icy Veins (aucune page pour ce donjon ; la page trouvée porte sur un raid fatal), Gamer Escape et Fandom (protégés, non essayés de nouveau). La vidéo liée par le Console Games Wiki n'a pas été regardée.

Indépendance des sources : le Console Games Wiki, Thonky et GameSkinny ont des textes distincts (plans, vocabulaire et détails différents) ; ils sont comptés comme trois sources indépendantes.

## la-voute-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Vault | La Voûte | ContentFinderCondition 34 ; PlaceName 2327 |
| A Knight's Calling | Le devoir du chevalier | Quest 67176 |
| Hilda | Hilda | ENpcResident 1012780 (donneuse de la quête) |
| Foundation | Ishgard - L'Assise | PlaceName 2300 |
| The Pillars | Ishgard - Les Contreforts | PlaceName 2301 |
| Defeat Ser Adelphel (objectif 1) | Vaincre le chevalier de l'Azur | InstanceContentTextData 8200 |
| Defeat Ser Grinnaux (objectif 2) | Vaincre le chevalier de l'Azur | InstanceContentTextData 8201 |
| Defeat Ser Charibert (objectif 3) | Vaincre le chevalier de l'Azur | InstanceContentTextData 8202 |
| Heavens' Ward | l'Azur | Item 13627 (« Heavens' Ward Helm Fragment », « Fragment de casque de l'Azur ») : équivalence des deux termes |
| Chantry Nave | Nef de la chapelle | Map 248 (r2d2/01) |
| Chantry Cloister | Aile de la chapelle | Map 249 (r2d2/02) |
| Inner Sanctum | Patio | Map 250 (r2d2/03) |
| Hall of the Spear | Sanctuaire de l'Azur | Map 251 (r2d2/04) |
| Vault Nave | Nef de La Voûte | MapMarker 183:1 |
| Saint Thordan's Basilica | Cathédrale Saint-Thordan | MapMarker 183:2 |
| The Quire | Chœur | MapMarker 183:3 |
| Chantry Lift | Escalier de la chapelle | MapMarker 184:1 |
| East Sanctum Lift | Escalier est du patio | MapMarker 185:0 |
| Chapter House | Kiosque du patio | MapMarker 185:2 |
| West Sanctum Lift | Escalier ouest du patio | MapMarker 185:3 |
| Spear Lift | Escalier du sanctuaire de l'Azur | MapMarker 186:0 |
| Rotunda | Rotonde du sanctuaire de l'Azur | MapMarker 186:2 |
| The Chancel | Salle de prière du sanctuaire de l'Azur | MapMarker 186:3 |
| Temple banneret | lancier ishgardais | BNpcName 3319 |
| Vault ostiary | moine-chevalier de La Voûte | BNpcName 3841 |
| Vault friar | moine de La Voûte | BNpcName 3842 |
| Vault deacon | diacre de La Voûte | BNpcName 3843 |
| Vault priest | prêtre de La Voûte | BNpcName 3844 |
| Vault auditor | archer de La Voûte | BNpcName 4401 |
| face of the hero | visage du héros | BNpcName 3848 |
| white knight | cavalier blanc | BNpcName 3845 |
| black knight | cavalier noir | BNpcName 3846 |
| cathedral gargoyle | gargouille de la cathédrale | BNpcName 3847 |
| dawn knight | cavalier de l'aube | BNpcName 3851 |
| dusk knight | cavalier du crépuscule | BNpcName 3852 |
| holy flame | feu sacré | BNpcName 4400 |
| aetherial tear | déchirure dimensionnelle | BNpcName 3293 (même nom français que l'action Dimensional Rip) |
| brightsphere | sphère incandescente | BNpcName 4385 |
| Fast Blade | Lame rapide | Action 717 et autres lignes |
| Bloodstain | Tache de sang | Action 4747 (cercle de rayon 5, 2,5 s) |
| Overpower | Domination | Action 720 et autres (cône de rayon 6) |
| Rive | Coupure | Action 1135 et autres (ligne de 30 sur 2, 2,5 s) |
| Advent | Avènement | Action 4122, 4979, 4980 (cercle de rayon 80, immédiat) |
| Heavenly Slash | Lacération céleste | Action 4125 (cône de rayon 8, immédiat) |
| Holiest of Holy | Saint des saints | Action 4126 (rayon 80, 3 s) |
| Holy Shield Bash | Coup de bouclier saint | Action 4127 (une cible, 4 s) |
| Solid Ascension | Ascension solide | Action 4128, 4129 (une cible, immédiat) |
| Shining Blade | Lame brillante | Action 4130 (ruée large de 6, immédiate) ; d'autres lignes, hors de ce donjon, disent « Lame étincelante » |
| Execution | Exécution | Action 4131 (cercle de rayon 5, immédiat) |
| Bright Flare | Flamboiement | Action 4132 (cercle de rayon 5 autour de la sphère, immédiat) |
| Heavy Swing | Swing céleste | Action 4133 (cône de rayon 8, immédiat) ; d'autres lignes, hors de ce donjon, disent « Coup puissant » ou « Swing violent » |
| Hyperdimensional Slash | Lacération hyperdimensionnelle | Action 4134 (ligne de 45 sur 8, 3 s) |
| Faith Unmoving | Foi immuable | Action 4135 (rayon 80, 3 s) |
| Dimensional Collapse | Effondrement dimensionnel | Action 4136 (lancement, 2,5 s) ; 4137, 4138, 4139 (portions de rayon 7, 12 et 17, 3 s) |
| Dimensional Rip | Déchirure dimensionnelle | Action 4140 (cercle de rayon 5, 3 s) |
| Stellar Implosion | Implosion stellaire | Action 4141 (cercle de rayon 5, immédiat) |
| Dimensional Torsion | Torsion dimensionnelle | Action 4142 (une cible) |
| Altar Candle | Cierge funéraire | Action 4144 (une cible, immédiat) |
| Heavensflame | Flamme céleste | Action 4145 (lancement, 2,5 s) et 4146 (cercle de rayon 5, 3 s) |
| Holy Chain | Chaîne sacrée | Action 4147 (lancement, 2 s) et 4148 |
| Altar Pyre | Bûcher funéraire | Action 4149 (rayon 80, 3 s) |
| Pure of Heart | Pureté du cœur | Action 4151 (rayon 80) |
| White Knight's Tour | Tour de cavalier blanc | Action 4152 (ligne de 40 sur 4, 3 s) |
| Black Knight's Tour | Tour de cavalier noir | Action 4153 (ligne de 40 sur 4, 3 s) |
| Turret Charge | Charge blanche ; Charge noire | Action 4154 ; 4155 (un seul nom anglais, deux noms français) |
| Sacred Flame | Flamme sacrée | Action 4156 (rayon 80, immédiat) |
| Black Nebula | Nébuleuse noire | Action 4162 (rayon 30, 4 s) |
| Summon Familiar | Invocation du familier | Action 4981 (5 s) |
| Arm's Length | Portée de bras | Action 7548 (action de rôle du joueur) |
| Surecast | Stoïcisme | Action 7559 (action de rôle du joueur) |
| Stun | Étourdissement | Status 2 |
| Bleeding | Saignement | Status 273 |
| Slow | Lenteur | Status 9 |
| Heavy | Pesanteur | Status 14 |
| Vulnerability Up | Vulnérabilité augmentée | Status 64 |

Non trouvé dans les données : « Horror's Eye » (attaque des gargouilles, citée par Thonky) ; la fiche ne la nomme pas. « Dimensional Rift » (GameSkinny) est le Dimensional Rip des données.

## la-voute-spoiler

SPOILER (noms et déroulé que la fiche ne donne pas). Dans le jeu en français, les trois objectifs du donjon disent « Vaincre le chevalier de l'Azur », sans nom `[O]` ; les objectifs anglais nomment les trois boss, et leur nom s'affiche en combat dans les deux langues (BNpcName) `[O]`. La fiche suit les objectifs français et dit « premier », « deuxième », « troisième chevalier de l'Azur » : ce numéro n'est pas un nom du jeu, c'est l'ordre des objectifs.

| Rang | SPOILER — anglais | SPOILER — français | Feuille, ligne |
|---|---|---|---|
| Premier chevalier | Ser Adelphel Brightblade, puis Ser Adelphel | sire Adelphel | BNpcName 3849, 3634 |
| Deuxième chevalier | Ser Grinnaux the Bull, puis Ser Grinnaux | sire Grinnaux | BNpcName 3850, 3639 |
| Troisième chevalier | Ser Charibert | sire Charibert | BNpcName 3642 (4142 : « Ser Charibert the Stern », même nom français) |

Non repris dans la fiche, ni dans la note, ni dans l'index : qui sont ces chevaliers, pourquoi on les combat, ce qui arrive au premier et au deuxième au milieu de leur combat, au-delà des mécaniques (la fiche dit seulement que le combat change et que de nouvelles attaques arrivent), les compagnons proposés par les Renforts, et tout ce qui se passe après le dernier boss. Thonky dit seulement qu'une scène suit le donjon et recommande de la regarder `[R]` : c'est la seule chose que la fiche en dit.

## la-voute-normal

### Données du jeu `[O]`

- Mission 34 (ContentFinderCondition) : donjon, niveau 57, synchronisé au niveau 58, niveau d'objet moyen 115, 4 joueurs (1 tank, 1 soigneur, 2 DPS), 90 minutes, mode exploration possible. Aucune autre mission ne s'appelle « La Voûte » : une seule version.
- Renforts : DawnContent 217 pointe sur la mission 34. Les notes 6.2 le confirment.
- Quatre cartes, toutes de facteur 200 : r2d2/01 Nef de la chapelle (celle que le jeu donne à la mission), /02 Aile de la chapelle, /03 Patio, /04 Sanctuaire de l'Azur. Chaque carte montre en estompé le contour des précédentes.
- Repères des cartes (MapMarker 183 à 186, en pixels sur 2048, convertis en % de l'image) : Nef de La Voûte 49.9, 58.4 ; Cathédrale Saint-Thordan 44.9, 49.8 ; Chœur 49.8, 40.3 ; passage vers l'Aile de la chapelle 54.9, 39.6 (carte 01) ; Escalier de la chapelle 58.1, 49.8 ; passage vers le Patio 62.5, 50.0 (carte 02) ; Escalier est du patio 58.6, 49.8 ; Kiosque du patio 50.0, 57.0 ; Escalier ouest du patio 41.0, 49.8 ; passage vers le Sanctuaire de l'Azur 36.4, 50.0 (carte 03) ; Escalier du sanctuaire de l'Azur 41.5, 49.8 ; Rotonde 44.2, 54.7 ; Salle de prière 50.0, 50.3 (carte 04).
- Objectifs : trois, voir « la-voute-noms ». Les lignes suivantes d'InstanceContentTextData (8203 à 8208) sont des répliques : non reprises.
- Quête 67176 « Le devoir du chevalier » : épopée de Heavensward, niveau 57, donnée par Hilda à Ishgard - L'Assise. Le cache du dépôt ne lie pas la quête à la mission (`ouvre_mission` vide) : le lien vient des guides.

### Notes officielles `[O]`

- 6.2 : La Voûte rejoint les Renforts (avec Sohm Al et L'Aire). Section des donjons ajustés : pour La Voûte, seulement « Le positionnement d'une partie des monstres a été modifié ». Les indices visuels de certains mécanismes ont été modifiés dans plusieurs missions dont La Voûte.
- 5.1 : niveau d'objet minimal fixé à 115. 3.1 : davantage d'expérience. Rien sur les combats dans aucune autre note.
- Conclusion (interprétation) : les trois combats de boss n'ont pas été refaits ; seuls des ennemis du chemin ont été déplacés. Le Console Games Wiki écrit pourtant que les Renforts ont changé « la progression et les boss », sans dire quoi `[?]`.

### Déblocage

- Quête « A Knight's Calling », niveau 57, donnée par Hilda à Foundation (12.9, 11.4), qui ouvre le donjon : CGW (infobox de la quête et du donjon), Thonky, FFXIV Info (X:12, Y:11) `[V]`.
- Entrée du donjon : The Pillars, 11, 7, d'après l'infobox du CGW `[R]`. Nom français de la zone : Ishgard - Les Contreforts (PlaceName 2301) `[O]`.

### Chemin

- Thonky, seul guide à décrire le chemin `[R]` : on avance par la grande arche et une petite grille ; après les ennemis, à l'est par la grille qui s'ouvre, puis au nord ; plus loin un diacre et un grand groupe de lanciers ; au nord par une petite grille, puis à l'ouest et en haut de l'escalier, la salle du premier boss. Ensuite : un escalier, un coffre dans une alcôve à gauche, un couloir d'ennemis, une salle avec un coffre ; près du mur est, deux visages du héros attaquent et lancent Black Nebula, qui touche tous les joueurs proches ; la porte de l'est s'ouvre ; au bout de la partie suivante, un cavalier blanc et un cavalier noir tirent une attaque en ligne vers un joueur au hasard ; puis la salle du deuxième boss. Ensuite : à l'ouest, deux autres visages du héros et deux cavaliers dans une salle à coffre ; porte de l'ouest ; un coffre à gauche, un escalier, des ennemis, puis au sud un prêtre de La Voûte qui lance Summon Familiar et fait venir quatre gargouilles, chacune avec un grand cercle ; puis à l'est, et au nord en haut de l'escalier, le dernier boss.
- GameSkinny : les groupes d'ennemis du chemin sont nombreux et frappent fort, c'est le plus dur du donjon `[R]`.
- Coffres (CGW) `[R]` : 12.7, 10.6 ; 12.5, 10.9 ; 9.6, 10.9 ; 10.0, 10.8.
- Lecture des cartes (interprétation) `[?]` : les directions de Thonky suivent la carte 01 de la Nef de La Voûte (sud) au Chœur (salle ronde du nord), puis le couloir courbe vers l'Aile de la chapelle ; la carte 02 jusqu'à l'Escalier de la chapelle ; la carte 03 de l'Escalier est au Kiosque du patio (salle ronde du sud), puis à l'Escalier ouest ; la carte 04 de l'escalier à la Rotonde (sud-ouest), puis à l'est et au nord jusqu'à la Salle de prière. Les trois boss sont donc placés au Chœur, au Kiosque du patio et à la Salle de prière. Aucune source ne donne les coordonnées des boss : à confirmer en jeu. Les coffres 1 et 2 tombent bien sur la carte 02 (57.1, 46.8 et 56.1, 48.3), le coffre 3 dans la salle de l'Escalier ouest de la carte 03 (42.0, 48.3), le coffre 4 près de l'arrivée de la carte 04 (43.9, 47.8), ce qui va dans le même sens.

### Premier chevalier de l'Azur

- Début : il est entouré de trois ennemis à très peu de vie (CGW) ; ce début ressemble aux groupes du chemin, avec des ennemis déjà vus (GameSkinny) `[V]`. Attaques de ce début (GameSkinny seul) `[R]` : Fast Blade, coup simple ; Bloodstain, cercle autour de lui.
- Bascule : vers 30 % de vie (CGW), 25 % (GameSkinny), « quand sa vie est épuisée » (Thonky), il repousse tout le monde (Advent d'après GameSkinny, peu de dégâts) et le vrai combat commence `[V]` ; le seuil exact diverge `[?]`.
- Heavenly Slash : frappe devant lui ; le tank le tient dos au groupe (Thonky ; GameSkinny : gros dégâts, sans doute un cône frontal) `[V]`. Données : cône de rayon 8.
- Holy Shield Bash : il vise un joueur, saute sur lui, l'étourdit, puis enchaîne (CGW ; GameSkinny : cible au hasard ; Thonky : le premier de la liste d'inimitié, puis deux coups de Solid Ascension) `[V]` ; qui est visé diverge `[?]`.
- Holiest of Holy : dégâts modérés sur tout le groupe (les trois) `[V]`.
- Shining Blade : il traverse la salle plusieurs fois et laisse des sphères de lumière qui explosent après un délai (les trois ; Thonky : Bright Flare, dégâts et Bleeding à proximité ; GameSkinny : chercher un coin sans sphère) `[V]`. Données : explosion de rayon 5.
- Fin des ruées : il vise un joueur et retombe sur lui (CGW, GameSkinny) ; Thonky : plus tard dans le combat, Execution, un cercle qui suit un joueur au hasard, lequel s'écarte des autres `[V]`. Données : cercle de rayon 5.

### Deuxième chevalier de l'Azur

- Début : peu de vie, puis il repousse tout le monde et le vrai combat commence (CGW ; GameSkinny : Advent à 50 % ; Thonky) `[V]`. Attaques de ce début (GameSkinny seul) `[R]` : Overpower, cône devant lui ; Rive, ligne vers un joueur au hasard.
- Dimensional Collapse : des arcs rouge et noir dessinés au sol, à ne pas occuper (Thonky ; GameSkinny : zone au dessin inhabituel, aller dans un endroit sûr ; CGW : plusieurs motifs au sol) `[V]`. Données : portions de rayon 7, 12 et 17.
- Heavy Swing : sur le premier de la liste d'inimitié (Thonky) ; gros dégâts en cône frontal (GameSkinny) `[V]`. Données : cône de rayon 8.
- Hyperdimensional Slash : une large ligne tirée vers un joueur au hasard, deux fois de suite d'après le CGW ; elle repousse d'après Thonky ; là où elle touche le mur apparaît une Aetherial Tear (les trois) `[V]`. S'en approcher crée un lien : dégâts répétés (Dimensional Torsion d'après Thonky) et Vulnerability Up qui s'accumule (Thonky, GameSkinny) ; s'éloigner casse le lien (GameSkinny) `[V]`. Conseil du CGW seul `[R]` : faire tirer les lignes vers le même pan de mur, pour garder les déchirures groupées.
- Faith Unmoving : repousse tout le groupe (les trois) ; droit à l'opposé du boss, après deux déchirures ; ne pas avoir une déchirure dans le dos ; Arm's Length ou Surecast annulent la poussée (CGW seul pour ces précisions) `[R]`.
- Dimensional Rip : un cercle qui laisse une flaque au sol ; y marcher déclenche Stellar Implosion (dégâts, Heavy) et fait disparaître la flaque (Thonky) ; y entrer la fait exploser (GameSkinny) ; un cercle qui blesse (CGW, « Dimensional Rift ») `[V]`.

### Troisième chevalier de l'Azur

- Pas de bascule : il est à pleine puissance dès le début (CGW, GameSkinny) `[V]`. Combat éprouvant pour le soigneur : beaucoup de dégâts magiques rapprochés (GameSkinny) `[R]`.
- Altar Candle : gros coup magique sur le premier de la liste d'inimitié (Thonky, GameSkinny) `[V]`.
- Altar Pyre : dégâts sur tout le groupe (les trois) `[V]`.
- Heavensflame : des cercles de feu au sol (CGW : anneaux de flammes ; Thonky : flaque de feu temporaire ; GameSkinny : un cercle sous chaque joueur, à quitter avant la fin de l'incantation) `[V]`. Données : cercles de rayon 5, 3 s.
- Holy Chain : deux joueurs sont enchaînés ; ils s'éloignent l'un de l'autre pour casser la chaîne (les trois) ; sinon dégâts répétés (CGW) `[V]`.
- Les cavaliers : une rangée à trous de cavaliers blancs et noirs, qu'on ne peut pas cibler, traverse la salle (les trois) ; ils partent toujours du même côté (CGW), du bord nord vers le sud (Thonky) ; on se place dans un trou de la rangée (GameSkinny) `[V]`. Être touché : Slow (CGW), Turret Charge et Bleeding (Thonky) : l'état diverge `[?]`.
- À la moitié de la vie : il disparaît, puis revient au centre (GameSkinny), sans pouvoir être ciblé (Thonky), avec un cavalier de l'aube et un cavalier du crépuscule, qui tirent des attaques en ligne (White Knight's Tour, Black Knight's Tour) et qu'on peut ignorer en évitant leurs lignes ; des feux sacrés (Holy Flame) apparaissent autour de la salle, huit d'après Thonky ; il faut les tuer vite, ils ont peu de vie (GameSkinny) ; il lance ensuite Pure of Heart sur toute la salle, et chaque feu restant ajoute des dégâts (Sacred Flame) ; avec trop de feux restants, le groupe ne survit pas (Thonky) `[V]`.
- Ensuite : mêmes attaques, mais deux rangées de cavaliers (CGW, GameSkinny) et deux séries de cercles de feu (CGW seul) `[V]` pour les rangées, `[R]` pour les cercles.

### Après le donjon

- Thonky : la fin du donjon valide un objectif de la quête ; une scène suit, qu'il recommande de regarder `[R]`. Rien d'autre n'est repris.
