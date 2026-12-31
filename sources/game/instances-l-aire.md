# Sources — fiche d'instance : L'Aire

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon a été retouché au patch 6.2 (23 août 2022) : Renforts ajoutés, déroulement des combats des trois boss ajusté (c'est le mot des notes officielles ; elles ne disent pas l'ampleur du changement), comportement d'une partie des monstres modifié. Les deux guides tiers lus décrivent la version d'après 6.2. Aucun n'a été revérifié au patch 7.58.
Ce fichier ne raconte ni l'intrigue ni les scènes du donjon, et la fiche non plus. La description officielle de la mission, les sections « Lore » et « Dialogue » du Console Games Wiki, le journal de la quête et les répliques des feuilles de données (InstanceContentTextData 8505 à 8524) nomment des personnages et racontent l'histoire : lus, non repris.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2026-12-31 | 6.2 | Officiel : Renforts ajoutés, combats de Rangda, Gyascutus et Nidhogg ajustés, comportement d'une partie des monstres modifié, scènes modifiées |
| Lodestone FR — index des notes de mise à jour | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | toutes | Les 137 pages liées depuis cet index ont été cherchées pour « L'Aire » : sept le citent (3.1, 3.2, 4.1, 5.1, 6.1, 6.2, 6.3), seule celle de 6.2 touche aux combats |
| Lodestone FR — notes 3.1, 3.2, 4.1, 5.1, 6.1, 6.3 | `…/topics/detail/6f2a8c19…`, `…/c943d037…`, `…/22f879d7…`, `…/7e1681a9…`, `…/eb8d77e9…`, `…/effe38bb…` | 2026-12-31 | 3.1 à 6.3 | Points d'expérience et prix de revente (3.1), mission aléatoire des mentors (3.2), une peinture (4.1), niveau d'objet nécessaire 110 (5.1), mode exploration (6.1), correction d'un bogue de barde (6.3) |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/339c4923556/ | 2026-12-31 | « Version : mise à jour 7.58 » | Composition, niveau, synchronisation, niveau d'objet, durée, noms des trois boss |
| CGW — The Aery | https://ffxiv.consolegameswiki.com/wiki/The_Aery (lu en texte brut, `action=raw`) | 2026-12-31 | page actuelle (dernière révision du 2026-12-13) ; dit que l'ajout des Renforts en 6.2 a beaucoup changé la progression | Infobox (quête, entrée, Renforts), objectifs, ennemis, attaques des trois boss |
| CGW — pages liées | `…/Into_the_Aery`, `…/Rangda`, `…/Gyascutus`, `…/Nidhogg`, `…/The_Aery_(Entrance)`, `…/Leyak`, `…/The_Sable_Price`, `…/Ahleh` (`action=raw`) | 2026-12-31 | 3.0 (infobox) | Quête (donneur, lieu, « unlocks = dg The Aery ») ; entrée ; les pages des boss ne donnent ni coordonnées ni attaques |
| Thonky — The Aery, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-aery | 2026-12-31 | « Page last updated October 13, 2022 » (après 6.2) | Déroulé par objectif, attaques des trois boss |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, TerritoryType, Map, MapMarker, PlaceName, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, objectifs, Renforts, formes et durées des attaques, carte, repères |
| XIVAPI v2, image de la carte | https://v2.xivapi.com/api/asset/map/d2d2/00 | 2026-12-31 | même version | La seule carte du donjon, 2048 × 2048 |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Mission 39 ; quête 67170 |

Illisibles ou absents : TheGamer (quatre adresses essayées : 404, aucune page trouvée), Icy Veins (`/ffxiv/the-aery-dungeon-guide` : 404), Gamer Escape (403), Final Fantasy Wiki de Fandom (403), guidestrats.com (404). GameSkinny a un guide de 2015, antérieur à la refonte : non retenu. La vidéo liée par le Console Games Wiki (« The Aery Guide (Updated for 6.2) ») n'a pas été regardée.

Indépendance des deux guides : pour Gyascutus et pour une partie de Nidhogg, le Console Games Wiki et Thonky ont des phrases presque identiques (l'un a repris l'autre). Leur accord ne vaut alors pas recoupement. Une affirmation de ces combats n'est notée `[V]` que si les données du jeu l'appuient aussi (forme de l'attaque, cible, durée) ou si les deux guides la disent avec des mots et des détails différents ; sinon elle reste `[R]`. Pour Rangda, les deux textes sont rédigés séparément.

## l-aire-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Aery | L'Aire | ContentFinderCondition 39 ; PlaceName 2050 |
| Into the Aery | La colère du dragon | Quest 67170 |
| Foundation | Ishgard - L'Assise | PlaceName 2300 |
| Aery Exterior | Périphérie de L'Aire | PlaceName 1573 |
| Aery Interior | Cœur de L'Aire | PlaceName 1574 |
| Aery Apex | Sommet de L'Aire | PlaceName 1575 |
| Akh Fahl Lye | Akh Fahl Lye | PlaceName 1577 |
| Ten Oohr | Ten Oohr | PlaceName 1580 |
| Errn Scorh | Errn Scorh | PlaceName 1581 |
| Nidhogg An | Nidhogg An | PlaceName 1582 |
| Rangda | Rangda | BNpcName 3452 |
| Gyascutus | Gyascutus | BNpcName 3455 |
| Nidhogg | Nidhogg | BNpcName 3458 (boss de l'instance : InstanceContent 39, `BNpcBaseBoss`) |
| leyak | leyak | BNpcName 3453 |
| blackened statue | statue noircie | BNpcName 3454 (ligne voisine de Rangda et du leyak) |
| the Sable Price | gemme ébène | BNpcName 3460 |
| Ahleh | Ahleh | BNpcName 3462 |
| smoldering dragon | dragon flamboyant | BNpcName 3445 |
| Clear the Aery exterior | Franchir la périphérie de L'Aire | InstanceContentTextData 8500 (objectif 1) |
| Defeat Rangda | Vaincre Rangda | InstanceContentTextData 8501 (objectif 2) |
| Clear the Aery interior | Franchir le cœur de L'Aire | InstanceContentTextData 8502 (objectif 3) |
| Defeat Gyascutus | Vaincre Gyascutus | InstanceContentTextData 8503 (objectif 4) |
| Clear Errn Scorh | Franchir Errn Scorh | InstanceContentTextData 8504 (objectif 5) |
| Levinbolt | Fulguration | Action 4270 (cercle de rayon 4, 3 s) |
| Electric Predation | Prédation électrique | Action 3887 (cône de rayon 8, immédiat) et 4719 (cône de rayon 8, 3 s ; dessin au sol `gl_fan120` : 120°) |
| Ionospheric Charge | Charge ionosphérique | Action 3888 (une cible, 3 s) |
| Electric Cachexia | Cachexie électrique | Action 3889 (autour du lanceur, rayon 60, 7 s) |
| Electrocution | Électrocution | Action 3890 (une cible, 3 s) et 3891 (ligne, immédiat) |
| Reflux | Reflux | Action 3894 |
| Inflammable Fumes | Gaz inflammable | Action 30181 (4 s) |
| Burst | Explosion | Action 30183 (immédiat) et 30184 (cercle de rayon 10, 10 s) |
| Ashen Ouroboros | Ignition annulaire | Action 30190 (anneau de rayon extérieur 20, 8 s) |
| Proximity Pyre | Ignition circulaire | Action 30191 (cercle de rayon 12, 4 s) |
| Crippling Blow | Coup handicapant | Action 30193 (une cible, 5 s) |
| Deafening Bellow | Cri assourdissant | Action 30206 (cercle de rayon 80, 5 s) et 31233 (cercle de rayon 55, 4 s) |
| Body Slam | Charge physique | Action 31234 (cercle de rayon 30, 4 s ; dessin au sol de projection, `nockback`) |
| Hot Wing | Aile calorifique | Action 30194 (lancement, 3 s) et 30195 (rectangle, longueur 30, largeur 68, 3,5 s) |
| Hot Tail | Queue calorifique | Action 30196 (lancement, 3 s) et 30197 (rectangle, longueur 68, largeur 16, 3,5 s) |
| Cauterize | Cautérisation | Action 30198 (rectangle, longueur 80, largeur 22, 5 s) |
| Horrid Roar | Rugissement horrible | Action 30200 (cercle de rayon 6, 4 s ; dessin au sol en forme d'œil, `eye_omen`) et 30202 (cercle de rayon 6, 5 s) |
| the Sable Price | Flamme ébène entravante | Action 30203 (une cible, 3 s) |
| Sable Weave | Flamme ébène | Action 30204 (une cible, 15 s) |
| the Scarlet Price | Souffle écarlate | Action 30205 (une cible, 5 s) |
| Massacre | Massacre | Action 30207 et 30208 (cercle de rayon 80, 6 s) |
| Roast | Rôtissage | Action 30209 (rectangle, longueur 30, largeur 8, 4 s) |
| Horrid Blaze | Souffle horrible | Action 30224 (cercle de rayon 6, 7 s) |
| Arm's Length | Portée de bras | Action 7548 (action de rôle) |
| Surecast | Stoïcisme | Action 7559 (action de rôle) |
| Prey | Marquage | Status 420 (et d'autres lignes de même nom) : « Fait l'objet du marquage d'un prédateur, qui sera transféré à un autre personnage s'il passe à proximité. » |
| Paralysis | Paralysie | Status 17 (et d'autres lignes de même nom) : « Une paralysie empêche parfois d'effectuer des actions. » |
| Heavy | Pesanteur | Status 14 (et d'autres lignes de même nom) : « La vitesse de déplacement est réduite. » |

Le nom du dernier boss `[O]` : les feuilles de données donnent cinq objectifs (8500 à 8504) ; le sixième n'y a pas de ligne de texte. Le Console Games Wiki et Thonky l'écrivent « Defeat Nidhogg » `[R]`, et le jeu nomme lui-même ce boss hors de l'instance : la page officielle de la mission liste « Boss : Rangda, Gyascutus, Nidhogg », sa description le nomme, et les notes officielles de 6.2 écrivent « Le déroulement du combat contre Nidhogg a été ajusté ». Le nom n'est donc pas masqué : la fiche l'emploie, sans rien dire de qui il est. L'intitulé français exact du sixième objectif n'a pas été lu `[?]` : la fiche ne le cite pas.

Le bloc d'actions 30181 à 30209 et 30224 `[O]` : ces lignes se suivent dans la feuille Action et portent les noms des attaques que les guides attribuent à Gyascutus et à Nidhogg d'après 6.2 ; les lignes voisines portent les attaques d'autres instances refaites au même patch (Sohm Al, Le Gardien du lac, La Voûte). Les lignes 31233 et 31234 (Cri assourdissant, Charge physique) sont plus loin, parmi des lignes ajoutées ensuite ; elles portent les noms de deux attaques que les guides donnent à Gyascutus. Les attaques de Rangda gardent leurs lignes d'origine (3887 à 3894, 4719), alors que les notes de 6.2 disent ce combat ajusté : le déroulé a pu changer sans que les actions changent (interprétation) `[?]`. Rien dans les données lues ne rattache une action à un boss : c'est la suite continue et la concordance des noms qui le font penser (interprétation). Les formes et durées ci-dessus en viennent (`CastType` : 1 = une cible, 2 = cercle, 3 et 13 = cône, 4 et 12 = rectangle, 5 = autour du lanceur, 10 = anneau ; `EffectRange` ; `XAxisModifier` = largeur ; `Cast100ms` ; `Omen.Path`). D'autres lignes du bloc (Extra Feu, Pyrosouffle, Déchéance humaine, Rituel destructeur, Cendrage universel, Méga Feu de tyran, Atterrissage) ne sont citées par aucun guide lu : non reprises.

Une seule mission porte ce nom : la recherche de « Aery » dans ContentFinderCondition ne rend que la ligne 39 `[O]`. Il n'existe pas d'autre difficulté. La mission pointe sur le territoire 1065 (`d2d2_re`), le territoire refait `[O]`.

Carte `[O]` (XIVAPI Map 252) : une seule carte, `d2d2/00`, SizeFactor 200, sans étage. Sept repères nommés (MapMarker 193), en % de l'image : Périphérie de L'Aire (83.5, 59.9), Cœur de L'Aire (63.3, 53.4), Sommet de L'Aire (39.1, 43.9), Akh Fahl Lye (78.8, 35.5), Ten Oohr (47.2, 61.9), Errn Scorh (49.7, 40.5), Nidhogg An (49.5, 29.5). Ces positions sont celles des étiquettes, pas le centre des salles. À ce SizeFactor, 1 % de l'image vaut 10,24 unités de distance du jeu (2 pixels par unité).

## l-aire-normal

L'Aire, mission 39 : niveau 55, synchronisé au niveau 56, niveau d'objet moyen 110, 4 joueurs (1 tank, 1 soigneur, 2 DPS), limite de 90 minutes `[O]` (XIVAPI ; Lodestone : « 1 à 4 joueurs (1 tank, 1 soigneur, 2 DPS) », « Niveau 55 », « Synchronisation au niveau 56 », « Niv. objet moyen : 110 ou plus », « Temps limite : 90 minutes »). Pas de niveau d'objet synchronisé dans les données (`ItemLevelSync` = 0) `[O]`.

- Donjon de l'épopée de Heavensward (patch 3.0) `[V]` (genre de la quête dans les données : « Chroniques ishgardaises » ; CGW : « level 55 Heavensward dungeon », « type = main scenario », « patch = 3.0 » ; Thonky : « level 55 Main Scenario Quest »).
- Déblocage : quête « La colère du dragon » (*Into the Aery*, Quest 67170), niveau 55 `[V]` (CGW, infobox du donjon « req-quest = Into the Aery » et page de la quête « unlocks = dg The Aery » ; Thonky : « unlocked by the level 55 Main Scenario Quest Into the Aery »). Donnée à Ishgard - L'Assise (*Foundation*), vers 13, 11 `[V]` (CGW ; données du jeu : lieu du donneur dans le territoire d'Ishgard - L'Assise ; la base donne 13.4, 11.1 dans `.kb/game/vol/heavensward/ecume-des-cieux-de-dravania.md`). La page du site prend le PNJ et les coordonnées dans les données du jeu.
- Entrée : Ishgard - L'Assise (*Foundation*), vers 7.5, 10.2 `[R]` (CGW, page du lieu-dit ; l'infobox du donjon arrondit à 7, 10).
- Renforts (*Duty Support*) possibles depuis le patch 6.2 `[O]` (notes officielles : « Le système de renforts a été ajouté aux donjons ci-dessous. […] Heavensward : Sohm Al, L'Aire, La Voûte » ; XIVAPI, DawnContent 216 pointe sur la mission 39). CGW donne les quatre PNJ `[R]` : non repris dans la fiche.
- Trois boss, dans l'ordre : Rangda, Gyascutus, Nidhogg `[V]` (Lodestone, CGW, Thonky).

Ce que le patch 6.2 a changé `[O]` (notes officielles, section des donjons ajustés, « L'Aire ») :

- « Le déroulement du combat contre Rangda a été ajusté. »
- « Le déroulement du combat contre Gyascutus a été ajusté. »
- « Le déroulement du combat contre Nidhogg a été ajusté. »
- « Le comportement d'une partie des monstres a été modifié. »
- « Une partie des scènes cinématiques a été modifiée. »
- CGW : depuis 6.2, le dernier combat ne demande plus que de vaincre le boss (« the focus should be entirely on defeating » le boss) `[R]`. La fiche ne décrit donc aucune autre tâche.
- Les autres notes qui citent L'Aire (3.1, 3.2, 4.1, 5.1, 6.1, 6.3) ne touchent pas au déroulé des combats `[O]`. Celle de 5.1 fixe le niveau d'objet nécessaire à 110.

Parcours (Thonky pour le déroulé ; noms et objectifs du jeu `[O]`) :

- Objectifs du jeu, dans l'ordre `[O]` : franchir la périphérie de L'Aire ; vaincre Rangda ; franchir le cœur de L'Aire ; vaincre Gyascutus ; franchir Errn Scorh ; puis le dernier boss.
- Première partie (périphérie) : des cercles de Fulguration (*Levinbolt*) visent régulièrement les joueurs `[R]` (Thonky : « periodically be targeted with small circle attack markers of Levinbolt » ; données : cercle de rayon 4, 3 s). Vaincre les ennemis ouvre les barrières vers la zone suivante ; la carte montre des culs-de-sac `[R]` (Thonky : « Keep an eye on the map to avoid going into a dead end »).
- Deuxième partie (cœur), après Rangda : partir vers le sud-ouest depuis la salle de Rangda pour descendre ; quand le chemin est barré, vaincre le dragon flamboyant (*Smoldering Dragon*) pour l'ouvrir `[R]` (Thonky).
- Troisième partie (Errn Scorh), après Gyascutus : vaincre les ennemis fait tomber des piliers ; on traverse sur ces piliers vers les zones suivantes `[R]` (Thonky : « Kill the enemies up ahead to make pillars fall. Go across the pillars to the next areas »).
- Tracé sur la carte : aucune source lue ne décrit le chemin ni ne situe le point de départ. Le tracé de la fiche est lu sur la carte, d'après la forme des galeries et l'ordre des repères nommés : départ supposé au petit rond du sud, montée par la périphérie vers la salle ronde d'Akh Fahl Lye, sortie par l'ouest (« southwest » chez Thonky), descente par les galeries du cœur vers la salle ronde de Ten Oohr, galerie du nord-ouest, traversée des ruines d'Errn Scorh vers le nord, puis la salle ronde de Nidhogg An `[?]`. Entre la petite salle au bout de la galerie du nord-ouest et les ruines d'Errn Scorh, la carte ne dessine pas de passage : c'est là que la fiche suppose les piliers tombés, sans source.

Salles des boss : aucune source lue ne donne de coordonnées (les infobox du CGW sont vides). Placement d'après l'ordre des objectifs du jeu, les repères nommés et la forme des salles `[?]`, à confirmer en jeu :

- Rangda : salle ronde d'Akh Fahl Lye, au bout de la périphérie, centre vers 78.6, 35.6, rayon ≈ 2,3 % de l'image (≈ 24 unités). Thonky : la suite part « southwest from Rangda's area ».
- Gyascutus : salle ronde de Ten Oohr, au bout du cœur, centre vers 47.1, 61.8, rayon ≈ 2,3 % (≈ 24 unités).
- Nidhogg : salle ronde de Nidhogg An, au nord d'Errn Scorh, centre vers 49.4, 29.3, rayon ≈ 3,0 % (≈ 31 unités).

Rangda (combat ajusté en 6.2 ; actions sur leurs lignes d'origine) :

- Prédation électrique (*Electric Predation*) : cône devant lui ; le tank le tourne dos au groupe `[V]` (Thonky : « keep Rangda facing away from the rest of the party » ; données : cône de 120°, rayon 8). CGW ne la cite pas.
- Cachexie électrique (*Electric Cachexia*) : longue incantation qui frappe toute la salle sauf une petite zone autour du boss ; on reste près de lui `[V]` (CGW, qui écrit « Electric Cachexis » : « A long-cast attack that will attack everyone outside of Rangda's melee range » ; Thonky : « the donut attack […] hits all but a small area around the boss » ; données : 7 s). Aucune source ne donne la taille de la zone sûre.
- Électrocution (*Electrocution*) : repousse tous les joueurs ; revenir près du boss pour ne pas être pris par la Cachexie électrique `[R]` (Thonky seul).
- Leyaks (*Leyak*) : apparaissent pendant le combat ; les tuer `[V]` (CGW : « Kill the Leyak adds as they spawn » ; Thonky). Leur attaque Reflux inflige Pesanteur (*Heavy*) `[R]` (Thonky).
- Charge ionosphérique (*Ionospheric Charge*) : un lien relie un joueur au boss ; ce joueur doit toucher une des grandes statues du bord de la salle pour lui passer le lien `[V]` (Thonky : « a tether between one player and the boss », « touch one of the statues around the edge to transfer the tether to it » ; CGW : « When Rangda places the Prey debuff on you, run to one of the tall pillars encircling the room to transfer it » ; données : statut Marquage, transférable). Désaccord de vocabulaire : « statues » chez Thonky, « tall pillars » chez CGW ; les données du jeu ont, entre Rangda et Gyascutus, un ennemi nommé statue noircie (*blackened statue*) : le rapprochement avec ce combat est probable sans être prouvé (interprétation), et la fiche dit seulement « statues ». Pendant ce temps, les autres joueurs sont visés par un ou plusieurs cercles à la suite `[R]` (Thonky). Sinon, le joueur lié prend des dégâts et Paralysie (*Paralysis*) `[R]` (Thonky). Un autre joueur peut prendre le lien en passant entre le boss et le joueur lié, puis l'amener à une statue `[R]` (Thonky ; la description du statut dans les données parle aussi d'un transfert à un personnage proche).
- Le paragraphe du CGW sur Rangda garde un vocabulaire d'avant 6.2 (« Prey debuff », comparaison avec un ancien donjon) : il a pu ne pas être réécrit. Il concorde avec Thonky sur le fond.

Gyascutus (combat ajusté en 6.2, actions sur de nouvelles lignes ; textes des deux guides presque identiques) :

- Coup handicapant (*Crippling Blow*) : gros coup sur le tank `[V]` (CGW : « Tankbuster » ; Thonky : « high-damage attack on the player highest on the enmity list » ; données : une cible, 5 s).
- Cri assourdissant (*Deafening Bellow*) : dégâts sur tout le groupe, inévitables `[V]` (CGW : « Unavoidable raidwide damage » ; Thonky, qui écrit « Deafening Blow » : « damages all players » ; données : cercle de rayon 55 ou 80).
- Ignition circulaire (*Proximity Pyre*) : cercle centré sur le boss `[V]` (CGW, Thonky ; données : cercle de rayon 12, 4 s).
- Ignition annulaire (*Ashen Ouroboros*) : anneau sur le bord de la salle `[V]` (CGW, Thonky ; données : anneau de rayon extérieur 20, 8 s). Aucune source ne donne le rayon intérieur.
- Gaz inflammable (*Inflammable Fumes*) `[R]` (CGW et Thonky, même texte) : à la première incantation, un anneau dangereux apparaît autour de la zone de combat ; il ne faut pas y mettre le pied (Thonky : « When the boss first casts » ; CGW : « Whenever this is cast » ; aucun ne dit combien de temps l'anneau reste). À chaque incantation, des ronds de gaz tournent autour du boss ; on peut d'abord y marcher. Le boss lance ensuite Ignition annulaire ou Ignition circulaire, et les ronds de gaz explosent en même temps : il faut une place hors des ronds de gaz et hors de l'autre attaque. Données : Explosion (*Burst*), cercle de rayon 10, 10 s, dans le même bloc `[O]`. Nombre de ronds et sens de rotation : aucune source.
- Charge physique (*Body Slam*) : repousse tous les joueurs depuis le centre ; se tenir près du centre pour ne pas être projeté dans l'anneau dangereux du bord, ou utiliser une action qui empêche la projection (Portée de bras, *Arm's Length* ; Stoïcisme, *Surecast*) `[R]` (CGW et Thonky, même texte ; données : dessin au sol de projection, rayon 30, 4 s).

Nidhogg (combat ajusté en 6.2, actions sur de nouvelles lignes) :

- Cri assourdissant (*Deafening Bellow*) : dégâts sur tout le groupe, inévitables `[V]` (CGW, Thonky ; données : cercle de rayon 80).
- Souffle écarlate (*The Scarlet Price*) : gros coup sur le tank `[V]` (CGW : « Tankbuster » ; Thonky, sans le nommer : « target the player highest on the enmity list with a high-damage attack » ; données : une cible, 5 s).
- Queue calorifique (*Hot Tail*) : bande qui traverse toute la plateforme dans l'axe du boss `[V]` (CGW, Thonky : « a line attack across the length of the area in the direction that Nidhogg is facing » ; données : rectangle de longueur 68 et de largeur 16).
- Aile calorifique (*Hot Wing*) : deux bandes, une de chaque côté de la plateforme, sous les ailes `[V]` (CGW, Thonky : « two line attacks on each side of the area under Nidhogg's wings » ; données : rectangle de 30 sur 68). La largeur du couloir sûr entre les deux n'est donnée par aucune source.
- Ces deux attaques s'accompagnent parfois de cercles en forme d'œil sous des joueurs pris au hasard : en sortir `[V]` (CGW, Thonky ; données : Rugissement horrible, cercle de rayon 6 avec un dessin au sol en forme d'œil).
- Cautérisation (*Cauterize*) : bande de feu qui traverse la plateforme sur toute sa longueur `[V]` (CGW ; Thonky : « a fiery line attack across the length of the platform » ; données : rectangle de longueur 80 et de largeur 22, 5 s). Nidhogg quitte la plateforme pour la lancer `[R]` (CGW seul : « will leave the arena and cast a fiery line attack »). En même temps, un cercle marque chaque joueur et le suit : s'écarter les uns des autres `[V]` (CGW : « Horrid Roar : Nidhogg will also leave a circle marker on each player, who should also spread out » ; Thonky : « circle markers that follow the players. Make sure not to overlap » ; données : Rugissement horrible, cercle de rayon 6). Thonky ne lie pas ces cercles à Cautérisation : le moment vient du CGW seul `[R]`.
- Gemme ébène (*the Sable Price*) : un joueur pris au hasard est soulevé et retenu par la gemme, qui incante Flamme ébène (*Sable Weave*) ; les autres doivent détruire la gemme avant la fin de l'incantation, sinon le joueur retenu est mis hors de combat `[V]` (CGW : « begins Sable Weave to kill them if not destroyed in time » ; Thonky : « If The Sable Price is not destroyed before it finishes casting Sable Weave, the trapped player will die » ; données : incantation de 15 s).
- Vers la moitié de sa vie d'après CGW seul (« around 50% HP », `[R]`), Nidhogg se retire du combat (CGW : « leaves the arena » ; Thonky : « become untargetable ») et appelle plusieurs dragons, dont Ahleh, qui vise un joueur au hasard avec Rôtissage (*Roast*), une bande `[V]` pour l'appel des ennemis (CGW, Thonky), `[R]` pour Ahleh (Thonky ; données : rectangle de longueur 30 et de largeur 8, 4 s). Une jauge de rancœur (*Nidhogg's Rancor*) monte tant que ces ennemis sont là `[V]` (CGW, Thonky). Désaccord sur la suite : d'après CGW, si la jauge atteint 100, Massacre met tout le groupe hors de combat ; d'après Thonky, Massacre est lancé une fois les ennemis vaincus, et sa force dépend du niveau atteint par la jauge. Les deux mènent à la même consigne : tuer ces ennemis le plus vite possible. Le nom français de la jauge n'a pas été lu `[?]` : la fiche dit « une jauge ».
- Souffle horrible (*Horrid Blaze*) : après Massacre, un joueur pris au hasard porte une marque de regroupement ; les autres se regroupent sur lui pour partager les dégâts `[V]` (CGW : « A stack marker that occurs after the party withstands Massacre » ; Thonky : « targeting a random player with a stack marker » ; données : cercle de rayon 6, 7 s).
- Ensuite, les mêmes attaques reviennent jusqu'à la fin `[R]` (CGW : « the mechanics repeat themselves »).

Consignes par rôle : les guides lus ne distinguent presque pas les rôles. Les consignes du tank et du soigneur dans les phases « coups » (se protéger, soigner aussitôt) ne font qu'expliquer « Tankbuster » et « raidwide » ; « soignez le groupe aussitôt après » Massacre de même. Le reste répète la consigne commune.

Limites :

- Aucune source lue ne donne l'ordre exact des attaques des trois boss, le nombre de Leyaks, de statues ou de ronds de gaz, ni la place de Nidhogg sur sa plateforme.
- Deux guides tiers seulement, dont les textes se recoupent en partie mot pour mot (voir plus haut).
- Les schémas de la fiche sont indicatifs : la taille des cercles et la largeur des bandes suivent les données du jeu ramenées à l'échelle de la carte (1 unité ≈ 1,22 % d'un recadrage de côté 8), mais leur place, leur nombre et l'orientation des cônes et des bandes ne viennent d'aucune source, sauf mention.
