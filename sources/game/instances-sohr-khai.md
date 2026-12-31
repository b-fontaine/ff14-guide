# Sources — fiche d'instance : Sohr Khai

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon a été retouché au patch 6.3 (janvier 2023) : Renforts ajoutés, déroulement des trois combats de boss « ajusté » (mot des notes officielles, qui ne disent pas l'ampleur du changement). Trois guides tiers décrivent la version d'après 6.3, avec des restes de l'ancienne signalés plus bas. Aucun n'a été revérifié au patch 7.58. À ne pas confondre avec Sohm Al, autre donjon de Heavensward.
Ce fichier ne raconte ni l'intrigue ni les scènes du donjon, et la fiche non plus. La description officielle de la mission, le journal de la quête, les répliques des feuilles de données (InstanceContentTextData 12403 à 12419) et les sections « Lore » et « Dialogue » du Console Games Wiki racontent l'histoire : lus, non repris. Les noms que le jeu ne donne pas dans ses objectifs sont marqués SPOILER (voir « sohr-khai-spoiler »).

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/effe38bb429b553455582b9091a34d22bce2af9a/ | 2026-12-31 | 6.3 | Officiel : Renforts ajoutés, combats des trois boss ajustés |
| Lodestone FR — notes de la mise à jour 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2026-12-31 | 6.1 | Dernier combat : sol devenu indestructible, Cautérisation plus forte (dépassé par 6.3) ; mode exploration |
| Lodestone FR — notes de la mise à jour 3.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/3b69361ee7d71a0e4b4eedc153aee74ac5960ec4/ | 2026-12-31 | 3.3 | Ajout du donjon : niveau 60, niveau d'objet 200, 90 minutes ; quête prise auprès d'Alphinaud (nom de la quête masqué) |
| Lodestone FR — index des notes de mise à jour | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | toutes | Les 136 pages liées ont été cherchées pour « Sohr Khai » : cinq le citent (3.3, 3.4, 3.5, 6.1, 6.3) ; 3.4 et 3.5 seulement dans les listes de missions aléatoires |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/a8c7c5c13bd/ | 2026-12-31 | « Version : mise à jour 7.58 » | Composition, niveau d'objet, durée, liste des boss |
| CGW — Sohr Khai | https://ffxiv.consolegameswiki.com/wiki/Sohr_Khai (lu en texte brut, `action=raw`) | 2026-12-31 | page actuelle ; le dernier combat est réécrit pour 6.3 | Quête, entrée, objectifs, ennemis, boss, coordonnées des coffres |
| CGW — page de la quête | https://ffxiv.consolegameswiki.com/wiki/Winning_Over_the_Wyrm (`action=raw`) | 2026-12-31 | 3.3 | Donneur, lieu, « unlocks = dg Sohr Khai » |
| Thonky — Sohr Khai, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/sohr-khai | 2026-12-31 | « Page last updated January 15, 2023 » (après 6.3) | Attaques des trois boss |
| TheGamer — Sohr Khai Dungeon Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-heavensward-sohr-khai-dungeon-guide-walkthrough/ | 2026-12-31 | « Updated January 19, 2023: Patch 6.3 has significantly changed the final boss » | Parcours en bref, attaques des trois boss |
| Item Level Gaming — Sohr Khai Guide for All Roles | https://itemlevel.net/ffxiv-endwalker-sohr-khai-guide-for-all-roles/ | 2026-12-31 | juillet 2022, AVANT 6.3 | Retenu seulement pour le parcours, jamais seul pour un combat |
| FFXIV Pocket Guide — Sohr Khai | https://ffxivguide.akurosia.org/hw/sohr-khai.html | 2026-12-31 | page sans date | Relevé des actions vues par ennemi, avec leur numéro : rattache les actions aux boss |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, TerritoryType, Map, MapMarker, PlaceName, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, objectifs, Renforts, formes et durées des attaques, cartes, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/d2d6/01 (puis /02, /03) | 2026-12-31 | même version | Trois cartes, 2048 × 2048 |

Lu, non retenu comme appui : Eorzean Tavern (https://eorzeantavern.com/sohr-khai/, octobre 2026) reprend le contenu du Console Games Wiki, jusqu'à ses anciens noms d'attaque (« Quasar », « Charge ») : pas une source indépendante. FFXIV Info (https://www.ffxivinfo.com/dungeons/sohr-khai) ne donne que le butin et l'ordre des trois cartes. ffxiv.guide : 404. Gamer Escape et Fandom : non lus. La vidéo liée par le Console Games Wiki n'a pas été regardée.

Indépendance des guides : Console Games Wiki, Thonky et TheGamer sont rédigés séparément, avec des détails différents. Pour les deux premiers boss, le texte du Console Games Wiki emploie d'autres noms que le jeu (« Quasar », « Charge », « Jump ») et date sans doute d'avant 6.3 (interprétation) : une affirmation de ces combats n'est notée `[V]` que si Thonky ou TheGamer, d'après 6.3, la disent aussi, ou si les données actuelles du jeu la confirment.

## sohr-khai-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Sohr Khai | Sohr Khai | ContentFinderCondition 171 ; PlaceName 2090 |
| Winning Over the Wyrm | L'épreuve du dragon sacré | Quest 67780 |
| Overcome Unsevered Despair | Franchir le Désespoir inséparable | InstanceContentTextData 12400 (objectif 1) |
| Overcome Unstifled Prayer | Franchir la Prière irréfrénée | InstanceContentTextData 12401 (objectif 2) |
| Defeat Hraesvelgr | Vaincre Hraesvelgr | InstanceContentTextData 12402 (objectif 3) |
| An Answer of Sorrow | Jardins du Chagrin | carte d2d6/01 ; PlaceName 1705 |
| An Answer of Silence | Promenades du Silence | carte d2d6/02 ; PlaceName 1706 |
| An Answer of Shame | Sanctuaire du Remords | carte d2d6/03 ; PlaceName 1707 |
| Sudden Torment | Tourment soudain | MapMarker 227:1 |
| Unsevered Despair | Désespoir inséparable | PlaceName 1767 ; MapMarker 227:2 |
| Ratatoskr's Peace | Paix de Ratatosk | PlaceName 1771 ; MapMarker 228:1 |
| Unstifled Prayer | Prière irréfrénée | PlaceName 1768 ; MapMarker 228:2 |
| Shattered Remembrance | Réminiscence brisée | MapMarker 229:0 |
| Hraesvelgr | Hraesvelgr | BNpcName 4954 |
| cloud gardener | jardinier des nuages | BNpcName 4928 |
| enchanted fan | ventilateur enchanté | BNpcName 4929 |
| Sohr Khai buzzard | busard de Sohr Khai | BNpcName 4934 |
| Sohr Khai anzu egg | œuf d'anzu de Sohr Khai | BNpcName 4935 |
| Sohr Khai cockerel | coquelet de Sohr Khai | BNpcName 4936 |
| holy wyvern | wyverne sacrée | BNpcName 4941 |
| blizzard dragon | dragon des blizzards | BNpcName 4942 |
| Captain Mogsun | capitaine Mogsun | BNpcName 4944 |
| Pomguard pomfryer | mog-grilleur de la Garde-pompon | BNpcName 4948 |
| Demoniacal Mogcane | bâton mog | BNpcName 4951 |
| prayer wall | mur de la Prière irréfrénée | BNpcName 5043 |
| dark cloud | nuage de foudre | BNpcName 4953 (ligne voisine du boss 2) |
| Pom Praise | Pompon résurrecteur | Action 6015 et 6016 (cercle de rayon 4, 13 s) |
| Demoniacal Mogcane | Bâton mog | Action 6017 (2 s) |
| Pom-bom | Boum boum mog | Action 6212 (rectangle, longueur 40, largeur 4, immédiat) ; 6018, même nom, sans zone |
| Pom Holy | Pompon miraculeux | Action 6020 (cercle de rayon 50, 3 s) |
| 1000-kuponze Charge | Décharge de 1000 Mogs | Action 6019 (cône de rayon 8, immédiat) |
| Pom Flare | Pompon explosif | Action 4428 (autour du lanceur, rayon 21, 6 s) |
| Burning Bright | Étincelles brûlantes | Action 6011 (rectangle, longueur 26, largeur 6, 3 s ; pas de dessin au sol) |
| Touchdown | Atterrissage | Action 6012 (rayon 40, immédiat) |
| Gallop | Galop | Action 5777 (ruée, largeur 10, 4,5 s, avec un dessin au sol), 5778 et 5823 (rectangles 40 × 2 et 4 × 40, 4,9 s) |
| Cloud Call | Nuages d'orage | Action 6009 (4 s) |
| Lightning Bolt | Éclair de foudre | Action 6010 (cercle de rayon 8, 3 s) |
| Rear Hoof | Ruade | Action 6013 (une cible, immédiat) |
| Holy Storm | Tempête miraculeuse | Action 32127 (cercle de rayon 40, 5 s) |
| Diamond Storm | Tempête de diamant | Action 32128 (cercle de rayon 40, 5 s) |
| Holy Orb | Orbe miraculeux | Action 32129 (cercle de rayon 6, 5 s ; dessin au sol avec flèche, `yazirushi`) et 32130 (cercle de rayon 6, immédiat) |
| Hallowed Dive | Piqué miraculeux | Action 32131 (rectangle, longueur 40, largeur 20, 6 s) |
| Akh Morn | Akh Morn | Action 32132 (cercle de rayon 6, 5 s) et 32133 (cercle de rayon 6, immédiat) |
| Frigid Dive | Piqué glacé | Action 32134 (rectangle, longueur 40, largeur 20, 6 s) |
| Frosted Orb | Orbe glacé | Action 32135 (cercle de rayon 6, 5 s) |
| Hallowed Wings | Aile sacrée | Action 32136 et 32137 (rectangle, longueur 50, largeur 22, 6 s ; pas de dessin au sol) |
| Holy Breath | Souffle miraculeux | Action 32139 (cercle de rayon 6, 6 s) ; 32138, même nom, sans zone (5 s) |
| Wyrmclaw | Griffe draconique | Action 32141 (une cible, 5 s) |
| Electrocution | Électrocution | Status 666 : dégâts périodiques de foudre ; ne se retire pas (`CanDispel` faux) |
| Vulnerability Up | Vulnérabilité augmentée | Status 202 : dégâts reçus augmentés |
| Thin Ice | Verglas | Status 911 : sol gelé et glissant |
| Invincibility | Invulnérable | Status 325 |
| HP Boost | Bonus de PV | Status 586 |

Formes : `CastType` 1 = une cible, 2 = cercle, 3 = cône, 4 et 12 = rectangle, 5 = autour du lanceur, 8 = ruée ; `EffectRange` ; `XAxisModifier` = largeur ; `Cast100ms` ; `Omen.Path`. Le rattachement des actions aux boss vient du relevé du Pocket Guide `[R]`, qui concorde avec les noms donnés par Thonky et TheGamer. Le dernier combat a un bloc d'actions neuf (32127 à 32141), les deux premiers gardent leurs anciennes lignes : les données ne disent pas ce que 6.3 y a changé.

Une seule mission porte ce nom : la recherche de « Sohr Khai » dans ContentFinderCondition ne rend que la ligne 171 `[O]`. Il n'existe pas d'autre difficulté. Elle pointe sur le territoire 1112 (`d2d6_re`), le territoire refait `[O]`.

Cartes `[O]` (XIVAPI Map 292 à 294) : trois cartes, SizeFactor 200. 1 % de l'image vaut 10,24 unités de distance du jeu ; dans un recadrage de côté 8, 1 unité ≈ 1,22 %. Repères utiles, en % de l'image : Désespoir inséparable (47.1, 34.5) sur /01, Paix de Ratatosk (53.0, 51.1) et Prière irréfrénée (53.0, 40.7) sur /02 ; sur /03, l'étiquette Réminiscence brisée (58.6, 33.5) est à côté de la plateforme du nord, pas dessus.

## sohr-khai-spoiler

SPOILER (noms que la fiche ne donne pas). Les deux premiers objectifs nomment un lieu, pas un adversaire, ni en français ni en anglais `[O]`. La page officielle de la mission et les notes de 6.3 donnent pourtant ces noms `[O]`. Par prudence, la fiche désigne ces deux boss par leur lieu, comme celle du Laboratoire de magismologie.

| Combat | SPOILER — anglais | SPOILER — français | Feuille, ligne |
|---|---|---|---|
| Désespoir inséparable | Chieftain Moglin | chef de tribu Moglin | BNpcName 4943 |
| Prière irréfrénée | Poqhiraj | Poqhiraj | BNpcName 4952 |

Hraesvelgr est nommé par l'objectif 3 : la fiche emploie ce nom, sans dire qui il est ni pourquoi on le combat. La fiche nomme le capitaine Mogsun et les mogs du premier combat, parce qu'il faut savoir qui viser ; cela laisse deviner la nature du premier boss.

## sohr-khai-normal

Sohr Khai, mission 171 : niveau 60, synchronisé au niveau 60, niveau d'objet moyen 200, 4 joueurs (1 tank, 1 soigneur, 2 DPS), limite de 90 minutes `[O]` (XIVAPI ; Lodestone). Pas de niveau d'objet synchronisé dans les données (`ItemLevelSync` = 0) `[O]`.

- Donjon de l'épopée, ajouté au patch 3.3, dans les suites de Heavensward `[V]` (notes de 3.3 ; genre de la quête dans les données : « Guerre du chant des dragons - Épilogue » ; CGW ; Thonky).
- Déblocage : quête « L'épreuve du dragon sacré » (*Winning Over the Wyrm*, Quest 67780), niveau 60 `[V]` (CGW, Thonky, TheGamer). Donnée par Alphinaud dans l'Avant-pays dravanien, vers 16.7, 23.2 `[O]` (notes de 3.3, qui masquent le nom de la quête). La page du site prend le PNJ et les coordonnées dans les données du jeu.
- Entrée : L'Écume des cieux de Dravania (*The Churning Mists*), vers 7.8, 27.8 `[R]` (CGW).
- Renforts (*Duty Support*) possibles depuis le patch 6.3 `[O]` (notes officielles ; XIVAPI, DawnContent 221 pointe sur la mission 171).
- Trois boss, dans l'ordre des objectifs `[V]` (Lodestone, CGW, Thonky, TheGamer).

Ce que les patchs ont changé `[O]` : en 6.1, dernier combat seulement (sol indestructible) ; en 6.3, « le déroulement du combat […] a été ajusté » pour chacun des trois boss. CGW et TheGamer précisent que le dernier combat se déroule depuis sur une seule grande plateforme ronde `[V]`. TheGamer garde pourtant plus bas une phrase sur « a number of small platforms » : reste de l'ancienne version, contredit par sa propre note de mise à jour. Les plateformes, chutes et tourbillons du guide d'Item Level Gaming pour ce combat sont dépassés : non repris.

Parcours :

- Début : des blocs de pierre endormis barrent la route ; il faut les détruire pour ouvrir `[V]` (TheGamer : « sleeping rocks », qui restent endormis une dizaine de secondes après le premier coup `[R]` ; Item Level Gaming : deux portes, avec deux puis trois blocs). Le nom de ces blocs n'est donné par aucun guide.
- Ventilateurs enchantés : battus, ils laissent un souffle qui projette le joueur en l'air, vers l'avant `[V]` (TheGamer, Item Level Gaming) ; facultatif d'après TheGamer.
- Après le premier boss : un tourbillon, au fond de la salle, emmène à la suite `[R]` (Item Level Gaming, 2022).
- Ensuite : des busards et des œufs d'anzu ; laissés trop longtemps, les œufs éclosent en coquelets qui frappent fort `[R]` (Item Level Gaming ; données : Éclosion, *Hatch*, 15 s, attribuée à l'œuf par le Pocket Guide).
- Dernière partie : battre chaque groupe d'ennemis ouvre le passage suivant `[R]` (TheGamer). Deux wyvernes sacrées, puis un dragon des blizzards qui attaque une plateforme et crée un pont `[R]` (Item Level Gaming, 2022, seul). Données : Cautérisation (*Cauterize*, Action 6241), bande de longueur 48 et de largeur 20, 6 s, attribuée à ce dragon par le Pocket Guide.
- Tracé sur la première carte `[?]` : aucun guide ne décrit le chemin ni ne situe le départ. Lu sur la carte : départ supposé à la salle ronde du sud, puis plein nord jusqu'à la salle du Désespoir inséparable, avec un détour par la galerie courbe de l'ouest là où le chemin droit est coupé.
- Cartes 2 et 3 `[?]` : même lecture, du sud au nord. Les coffres donnés par CGW, convertis en % (`(coordonnée - 1) / 20,5 × 100`), tombent dans la galerie sinueuse (51.7, 57.6) et la grande salle (53.7, 47.3) de la carte 2, et sur les deux plateformes latérales (57.1, 57.6 et 48.8, 58.5) de la carte 3 (interprétation).

Salles des boss `[?]` : aucune source ne donne de coordonnées de boss. Placement d'après les objectifs, les repères nommés et la forme des salles, à confirmer en jeu :

- Premier boss : salle ronde du nord de la carte /01, sous le repère Désespoir inséparable, centre 47.1, 34.5, rayon ≈ 1,9 % (≈ 20 unités).
- Deuxième boss : couloir étroit de la carte /02, sous le repère Prière irréfrénée, centre 52.9, 40.6, ≈ 10 unités de large et 40 de long. Les guides décrivent un couloir étroit.
- Hraesvelgr : plateforme ronde du nord de la carte /03, centre 52.9, 40.2, rayon ≈ 1,9 % (≈ 20 unités). CGW : « one big circular pedestal ».

Premier boss (Désespoir inséparable) :

- Il appelle des mogs pendant tout le combat ; les tuer `[V]` (CGW, TheGamer).
- Capitaine Mogsun (*Captain Mogsun*) : un lien le relie au boss, qui devient invulnérable ; le tuer d'abord, et de nouveau à chaque retour `[V]` (CGW, Thonky, TheGamer ; statut Invulnérable dans le relevé du Pocket Guide). CGW ajoute que le lien demande qu'il soit assez près du boss `[R]`.
- Mog-grilleur de la Garde-pompon (*Pomguard Pomfryer*) : Pompon explosif (*Pom Flare*), grande zone ; à battre tôt `[R]` (Thonky ; TheGamer cite Pom Flare sans dire qui le lance ; données : rayon 21, 6 s).
- Pompon résurrecteur (*Pom Praise*) : un cercle violet sous chaque mog à terre ; attaquer le mog à terre le pousse hors du cercle ; sinon il se relève `[V]` (CGW, Thonky, TheGamer ; données : rayon 4, 13 s). Relevés, ils ont plus de vie qu'avant `[R]` (TheGamer ; statut Bonus de PV dans le Pocket Guide) ; CGW dit seulement « at full health ». CGW conseille de les pousser vers le centre plutôt que vers le bord, où ils deviennent difficiles à déplacer `[R]`.
- Bâton mog (*Demoniacal Mogcane*) : un bâton planté dans la salle frappe en croix peu après, sans marque au sol d'après TheGamer, et donne Vulnérabilité augmentée `[V]` pour l'attaque (Thonky, TheGamer ; données : Boum boum mog, bandes de largeur 4 et de longueur 40), `[R]` pour l'absence de marque (la ligne 6212 porte un dessin au sol, l'attaque est immédiate). CGW ne la cite pas.
- Pompon miraculeux (*Pom Holy*) : dégâts sur tout le groupe, inévitables `[V]` (CGW, qui écrit « Holy » ; TheGamer ; données : rayon 50).
- Décharge de 1000 Mogs (*1000-kuponze Charge*) : cône de rayon 8 dans les données, cité par aucun guide : non repris.

Deuxième boss (Prière irréfrénée) :

- Murs des deux côtés du couloir, que certaines attaques détruisent ; derrière, le sol est électrifié et donne Électrocution, des dégâts lourds qui durent `[V]` (CGW, Thonky, TheGamer) et qu'on ne peut pas retirer `[V]` (CGW : « cannot be dispelled » ; données). L'effet est temporaire `[R]` (Thonky ; 12 s relevées par le Pocket Guide).
- Étincelles brûlantes (*Burning Bright*, « Quasar » chez CGW) : ligne de foudre droit devant lui `[V]` ; elle vise un joueur au hasard d'après TheGamer et Item Level Gaming `[R]`. Rester sur la ligne du milieu du couloir, devant ou derrière le boss, pour qu'elle ne touche aucun mur `[V]` (CGW, Thonky, TheGamer). Thonky ajoute qu'on peut sortir de devant lui pour l'éviter `[R]`. Pas de marque au sol `[V]` (CGW : « unmarked » ; données).
- Atterrissage (*Touchdown*) : il s'envole, une marque se pose à un bout du couloir ; plus on est loin, moins on prend de dégâts ; courir à l'autre bout `[V]` (CGW, Thonky, TheGamer).
- Galop (*Gallop*, « Charge » chez CGW), juste après : il traverse le couloir ; on ne peut pas l'éviter `[R]` (CGW, Item Level Gaming). Se coller à un mur encore debout, sur un côté, loin du centre de la ligne `[V]` (CGW, Thonky, TheGamer) : on est poussé contre le mur. Une marque au sol l'annonce `[R]` (Thonky ; données : dessin au sol). Au centre, on est projeté en l'air, avec Vulnérabilité augmentée `[V]` (Thonky, TheGamer). S'il n'y a plus de mur à portée, CGW conseille le centre : la projection fait moins mal que le sol électrifié `[R]`.
- Nuages d'orage (*Cloud Call*) : une marque violette sur un joueur au hasard, puis un nuage de foudre reste là où il se trouve et frappe en cercle à répétition (Éclair de foudre, *Lightning Bolt*), avec Vulnérabilité augmentée à chaque coup `[V]` (CGW, Thonky, TheGamer ; données : rayon 8). Où le poser : à mi-longueur, contre un mur ou le sol électrifié, pour laisser les deux bouts libres `[V]` (CGW, Thonky) ; de préférence près d'un mur déjà détruit, car le nuage casse les murs voisins `[R]` (CGW). Le tank éloigne le boss du nuage `[R]` (CGW).
- Ruade (*Rear Hoof*) : une cible, immédiat ; relevée par le Pocket Guide seul : non reprise.

Hraesvelgr (combat refait en 6.3) :

- Griffe draconique (*Wyrmclaw*) : gros coup sur le tank `[V]` (CGW, Thonky, TheGamer ; données : une cible, 5 s).
- Tempête miraculeuse (*Holy Storm*) : dégâts sur tout le groupe, inévitables `[V]` (CGW, Thonky, TheGamer).
- Aile sacrée (*Hallowed Wings*) : une de ses ailes brille ; ce côté de la plateforme est frappé ; passer de l'autre `[V]` (CGW, Thonky, TheGamer ; données : rectangle de largeur 22, soit à peu près une moitié).
- Piqué miraculeux (*Hallowed Dive*) : il quitte la plateforme et la traverse au milieu ; d'abord sur un côté, puis retour au milieu une fois qu'il est passé, parce que des cercles (Orbe miraculeux, *Holy Orb*) avancent le long des côtés `[V]` (CGW, Thonky, TheGamer ; données : bande de largeur 20, cercles de rayon 6 avec une flèche au sol).
- Akh Morn : marque de regroupement sur un joueur, plusieurs coups de suite ; rester groupés jusqu'au dernier `[V]` (CGW, Thonky, TheGamer).
- Tempête de diamant (*Diamond Storm*) : dégâts sur tout le groupe, puis le sol gèle : chaque pas fait glisser un peu dans la direction prise `[V]` (CGW, Thonky, TheGamer ; statut Verglas).
- Piqué glacé (*Frigid Dive*) : même bande au milieu, sur le sol gelé `[V]` (les trois ; données : largeur 20).
- Orbe glacé (*Frosted Orb*) : des cercles au sol ; ne glisser que si l'on est dans un cercle `[V]` (CGW, TheGamer ; données : rayon 6). Désaccord sur le moment : pendant le Piqué glacé (CGW, TheGamer) ou après (Thonky).
- Souffle miraculeux (*Holy Breath*) : un cercle sur chaque joueur, qui le suit `[R]` pour « suit » (Thonky) ; s'écarter les uns des autres `[V]` (CGW, Thonky, TheGamer ; données : rayon 6).
- Ensuite, les mêmes attaques reviennent jusqu'à la fin `[V]` (CGW, TheGamer). L'ordre de la fiche suit la liste de CGW.

Consignes par rôle : les guides ne distinguent presque pas les rôles. Les consignes du tank et du soigneur sur les gros coups et les dégâts de groupe ne font qu'expliquer « tankbuster » et « raidwide ».

Limites :

- Aucune source ne donne le nombre de mogs, de bâtons, de cercles ou d'orbes, ni la place des boss dans leur salle, ni le sens (nord-sud ou est-ouest) des traversées de Hraesvelgr.
- Les schémas sont indicatifs : tailles tirées des données du jeu ramenées à l'échelle de la carte ; place, nombre et orientation sans source, sauf mention.
