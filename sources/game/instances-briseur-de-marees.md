# Sources — fiche d'instance : Le Briseur de marées (Léviathan)

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le combat date du patch 2.2 et n'a pas été refait (voir briseur-noms) : les guides de 2014 décrivent donc encore le même combat, mais aucun ne dit avoir été revérifié au patch 7.58. Les chiffres de dégâts de l'époque, les conseils d'équipement et les actions de joueur disparues ne sont pas repris dans la fiche.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — The Whorleater (Hard) | https://ffxiv.consolegameswiki.com/wiki/The_Whorleater_(Hard) (lu en texte brut, `action=raw`) | 2026-12-31 | non daté (infobox : patch 2.2) | Déroulé du brutal en deux phases |
| CGW — The Whorleater (Extreme) | https://ffxiv.consolegameswiki.com/wiki/The_Whorleater_(Extreme) (`action=raw`) | 2026-12-31 | non daté (infobox : patch 2.2) | Tableau des capacités, déroulé en trois phases avec seuils de vie |
| CGW — Lord of the Whorl, Whorl of a Time | https://ffxiv.consolegameswiki.com/wiki/Lord_of_the_Whorl , `…/Whorl_of_a_Time` (`action=raw`) | 2026-12-31 | 2.2 (infobox) | Quêtes de déblocage, PNJ, quête précédente |
| Gamer Escape — The Whorleater (Hard), (Extreme) | https://ffxiv.gamerescape.com/wiki/The_Whorleater_(Hard) , `…_(Extreme)` (`action=raw`) | 2026-12-31 | 2.2 (infobox) | Hard : tableau des mécaniques et conseils ; Extreme : composition, ennemis, butin, aucune stratégie écrite |
| Thonky — The Whorleater (Hard), Trial Guide | https://thonky.com/final-fantasy-xiv/duties/the-whorleater-hard | 2026-12-31 | page non datée (le site liste le patch 7.55) | Stratégie courte du brutal |
| Raven's Reminders — Whorleater, The (Hard) | https://ravensreminders.com/tldrguide/whorleater-the-hard/ | 2026-12-31 | publié le 2022-02-11, modifié le 2022-03-26 | Aide-mémoire très court du brutal |
| GameSkinny — FFXIV: The Whorleater Hard Leviathan Fight Guide | https://www.gameskinny.com/tips/ffxiv-the-whorleater-hard-leviathan-fight-guide/ | 2026-12-31 | publié le 2014-03-28 ; tiré d'une vidéo | Brutal, à la sortie du patch 2.2 |
| Nerds & Scoundrels — Whorleater FFXIV | https://www.nerdsandscoundrels.com/whorleater-ffxiv/ | 2026-12-31 | 2021-04-17 | Brutal, extrême et irréel mélangés, peu précis |
| FFXIV Guild — Leviathan Extreme Mode (Whorleater) Guide | https://ffxivguild.com/leviathan-extreme-mode-ffxiv-arr/ et `…/2` | 2026-12-31 | publié le 2014-04-04, modifié le 2018-04-13 ; patch 2.2 | Capacités, ennemis annexes, ordre des phases (que l'auteur dit lui-même « encore flou ») |
| Cloud's Leviathan Guide (ff-mine) | https://cloud7050.github.io/ff-mine/leviathan | 2026-12-31 | non daté (en-tête HTTP : modifié le 2024-02-26) | Guide de joueur de l'extrême, le plus détaillé : mécaniques, ordre avec seuils de vie, placement |
| GAME Watch (Impress), journal « FFXIV » n° 10, en japonais | https://game.watch.impress.co.jp/docs/series/ffxivdiary/20140704_653598.html et `…_653600.html` | 2026-12-31 | publié le 2014-07-04, patch 2.28 | Récit de l'extrême ; lu en japonais par un agent de recherche, lecture rapide |
| Notes de patch officielles 6.0 à 7.58 (en anglais) | liste : https://na.finalfantasyxiv.com/lodestone/special/patchnote_log/ ; 6.1 : https://na.finalfantasyxiv.com/lodestone/topics/detail/c73cd284013587066d8f9e697fab1db9f007372c/ | 2026-12-31 | 6.0 à 7.58 | Cinquante notes parcourues pour « Whorleater », « Whorl », « Leviathan » |
| Lodestone FR — Base de données d'Éorzéa, les deux défis | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/a9147177b7a/ , `…/0850a8627aa/` | 2026-12-31 | « Version : mise à jour 7.58 » | Nom français, niveau, composition, niveau d'objet |
| XIVAPI v2, feuilles ContentFinderCondition, TerritoryType, Map, Quest, Action, Status, BNpcName, EObjName (en, fr) | https://v2.xivapi.com/api/search | 2026-12-31 | 7.58 | Missions, carte, quêtes, noms français officiels |
| Cache du jeu du dépôt : missions.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Missions 72 et 73 |

Lus mais écartés : Eorzean Tavern (https://eorzeantavern.com/the-whorleater-hard/ et `…-extreme/`, pages datées d'octobre 2026) : texte vague, probablement généré, avec des erreurs apparentes ; il affirme que les rambardes cèdent aussi en brutal, ce qu'aucune autre source ne dit. gamesnet.pages.dev (brutal) : résumé tronqué d'un autre guide. Un fil du forum officiel français de 2014 sur l'extrême : témoignage d'un joueur, contredit par les guides sur un chiffre. Introuvables (404) : Thonky pour l'extrême, Guide Strats pour l'extrême, la page « /Strategy » de Gamer Escape. Non lus : les wikis Fandom (protégés contre la lecture automatique), les vidéos liées par les wikis.

## briseur-noms

### Missions, carte, absence de version normale `[O]`

- XIVAPI, ContentFinderCondition : deux missions seulement portent ce nom. Ligne 72, « le Briseur de marées (brutal) » (*the Whorleater (Hard)*) : niveau 50, niveau d'objet moyen 60, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS). Ligne 73, « le Briseur de marées (extrême) » (*the Whorleater (Extreme)*) : niveau 50, niveau d'objet moyen 80, 8 joueurs. Il n'existe pas de version normale : la version de l'épopée est la version « brutal ». Le Lodestone donne les mêmes chiffres.
- CGW (page de la quête *Lord of the Whorl*) : malgré son nom, le brutal n'est pas plus difficile qu'un autre défi de l'épopée `[R]`.
- Les deux missions partagent la carte `o1fa/00` (Map 147, lieu « Briseur de marées »). Territoires `o1fa` (brutal) et `o1fa_2` (extrême) : aucun ne porte le suffixe `_re` des combats refaits.
- La carte du jeu montre la barge comme un rectangle clair au centre exact de l'image, plus long du nord au sud que d'est en ouest (environ 5,8 % de l'image en largeur, 7,9 % en hauteur). La fiche recadre sur ce rectangle (`salle` : centre 50-50, côté 10) : c'est une lecture de la carte, pas une source écrite `[?]`. Dans ce recadrage, la barge va à peu près de 21 à 79 en largeur et de 10 à 90 en hauteur.
- Pas de Renforts : missions à 8 joueurs, et aucune note de patch lue ne les y ajoute.

### Le combat n'a pas été refait `[O]`

- Notes de patch officielles 6.0 à 7.58 (en anglais), toutes parcourues : aucune ne cite *The Whorleater (Hard)*. Les seules mentions du défi concernent l'extrême (ou l'irréel, retiré du roulement en 6.1 ; la 6.45 cite un sort de mage bleu du même nom qu'un effet) : coffre d'arme ajouté (6.0) ; un bouclier retiré du butin (6.2) ; et, en 6.1, l'extrême figure dans la liste des missions où l'on peut désormais être ranimé en combat après avoir été mis hors de combat par une chute. Le brutal n'est pas dans cette liste. Les versions françaises des notes et les notes antérieures à 6.0 n'ont pas été lues.
- Second appui, données du jeu : les actions de Léviathan sont dans trois séries anciennes de la feuille Action (1855 à 1879, 2083 à 2098, 2186 à 2203), aucune dans une série récente. La base ne dit pas quelle série sert à quelle version.

### Quêtes de déblocage `[O]`

| Quête (FR — EN) | Ligne Quest | Genre | Lieu | Quête précédente |
|---|---|---|---|---|
| Branle-bas de combat ! — *Lord of the Whorl* | 66897 | Chroniques de la 7e ère astrale (épopée), niveau 50 | Basse-Noscea, PNJ Eynzahr Slafyrsyn | *Into the Heart of the Whorl* (66896) |
| La communauté de l'ombre — *When Yugiri Met the Fraternity* | 66898 | épopée | | 66897 |
| La spirale du chaos — *Through the Maelstrom* | 66899 | épopée, niveau 50 | Limsa Lominsa | 66898 |
| Le reflux du Déchaîneur des marées — *Whorl of a Time* | 66949 | Primordiaux (A Realm Reborn), niveau 50 | Refuge des sables, PNJ Urianger | *Through the Maelstrom* (66899) |

- CGW et Gamer Escape : *Lord of the Whorl* ouvre le brutal, *Whorl of a Time* ouvre l'extrême `[V]`. CGW : il n'est pas nécessaire de réussir l'extrême pour finir *Whorl of a Time*, la quête ne fait que l'ouvrir `[R]`.
- L'extrême demande donc d'avoir vaincu Léviathan en brutal et fini les deux quêtes d'épopée qui suivent, jusqu'à « La spirale du chaos » `[O]` (chaîne des prérequis de la feuille Quest).

### Noms officiels, XIVAPI v2 `[O]`

Le nom français est le même sur toutes les lignes lues, sauf mention.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Leviathan | Léviathan | BNpcName 2505, 2550 |
| Leviathan's tail | queue de Léviathan | BNpcName 2551 |
| wavetooth Sahagin | Sahuagin dent-du-ressac | BNpcName 2552 |
| wavespine Sahagin | Sahuagin épine-du-ressac | BNpcName 2553 |
| gyre spume | écume concentrique | BNpcName 2554 |
| wave spume | écume ondulante | BNpcName 2555 |
| elemental converter | activateur de la barrière | BNpcName 2608, EObjName 2003498 |
| Body Slam | Charge physique | Action 1860, 2090, 2197 |
| Spinning Dive | Piqué tournant | Action 1861, 1869, 2092, 2098, 2186, 2187, 2198 |
| Grand Fall | Chute grandiose | Action 1873, 2095, 2202 |
| Tidal Wave | Raz-de-marée | Action 1872, 2094, 2201 |
| Tidal Roar | Vague rugissante | Action 1867, 1868, 2091, 2199 |
| Dread Tide | Onde terrifiante | Action 1876 à 1879, 2083 à 2085, 2203 |
| Aqua Breath | Aquasouffle | Action 1855, 2086, 2193 |
| Waterspout | Inondation | Action 1858, 1859, 2089, 2196 |
| Scale Darts | Écaille transperçante | Action 1857, 2088, 2195 |
| Tail Whip | Coup caudal | Action 1856, 2087, 2194 |
| Briny Veil (action) | Reflet d'eau (1917), Miroir d'eau (2097) | Action |
| Hydro Shot | Hydro-coup | Action 1864 |
| Stun Shot | Tir tétanisant | Action 1862 |
| Dreadstorm | Tempête d'effroi | Action 1865 |
| Dreadwash | Ablution fatale | Action 1866 |
| Splash | Éclaboussement | Action 1871, 2093, 2200 |
| Aqua Burst | Explosion aquatique | Action 2184 |
| Veil of the Whorl (effet) | Voile du Déchaîneur : « Les attaques à distance sont reflétées. » | Status 478 |
| Mantle of the Whorl (effet) | Manteau du Déchaîneur : « Les attaques magiques sont reflétées. » | Status 477 |
| Briny Mirror (effet) | Reflets d'eau libérés : un reflet d'eau est envoyé quand on reçoit un soin | Status 432 |
| Briny Veil (effet) | Reflet d'eau : rétrécit la portée des actions ; à 16 cumuls, plus aucune action possible | Status 433, 467 |
| Dropsy (effet) | Œdème | Status 272 et suivantes |
| Hysteria (effet) | Hystérie | Status 296 |
| Heavy (effet) | Pesanteur | Status 14 et suivantes |
| Paralysis (effet) | Paralysie | Status 17 et suivantes |
| Water Resistance Down (effet) | Résistance à l'eau réduite | Status 431 |
| Esuna (soigneur) | Guérison | Action 7568 |
| Arm's Length (tanks, DPS de mêlée et à distance physique) | Portée de bras | Action 7548 |
| Surecast (soigneurs, DPS magiques) | Stoïcisme | Action 7559 |
| Rescue (soigneur) | Secours | Action 7571 |

- Les guides anglais disent « elemental converter » ; le jeu en français nomme l'objet « activateur de la barrière ». La fiche emploie le nom français officiel.
- Les données du jeu confirment d'elles-mêmes deux points des guides : la tête reflète les attaques à distance (Status 478), la queue les attaques magiques (Status 477) ; l'effet Reflet d'eau bloque toute action à 16 cumuls (Status 433).

## briseur-brutal

Le Briseur de marées (brutal), mission 72. Le combat se passe sur une barge rectangulaire, plus longue du nord au sud.

- Début : Léviathan est à un bout de la barge (« head of the ship », CGW) ; on l'attaque sans rien avoir à esquiver jusqu'à ce qu'il plonge, vers 90 % de sa vie ou au bout d'un moment `[R]` (CGW).
- Chaque fois que Léviathan disparaît sous l'eau, une gerbe d'eau au bord de la barge montre où il va ressortir `[V]` (CGW, Gamer Escape, Thonky, Raven's Reminders).
- Charge physique (*Body Slam*) : la gerbe paraît sur un grand côté, vers un coin ; Léviathan s'abat sur le pont, la barge penche et tous les joueurs glissent vers ce bout-là ; se trouver sous lui fait mal. Il faut être à l'autre bout de la barge, loin de la gerbe `[V]` (CGW : « move to the opposite end of the ship » ; Gamer Escape : gerbe sur un grand côté, vers un coin, glissade d'environ 80 % de la longueur ; Thonky : « go as far away from it as you can »). CGW ajoute qu'elle étourdit `[R]`. Divergence : GameSkinny (2014, d'après une vidéo) conseille de se regrouper au milieu quand Léviathan est sous l'eau `[?]` ; la fiche suit les trois autres.
- Tête et queue : après la première Charge physique, la tête reste d'un côté de la barge et la queue paraît à l'autre bout ; les deux se laissent attaquer et partagent la même vie `[V]` (CGW, Gamer Escape, Thonky). Il faut un tank sur chacune `[V]` (Gamer Escape, GameSkinny, Raven's Reminders).
- La tête renvoie les dégâts physiques à distance, la queue renvoie les dégâts magiques ; les attaques de mêlée ne sont renvoyées par aucune `[V]` (CGW, Gamer Escape, Raven's Reminders, données du jeu ; Thonky écrit « ranged attacks » pour la tête, sans préciser physiques, et conseille de n'y frapper qu'au corps à corps). Donc : DPS magiques sur la tête, DPS physiques à distance sur la queue. Pour la mêlée, CGW conseille la queue (pour frapper de dos ou de flanc) `[R]` ; Thonky dit seulement de frapper la partie qui ne renvoie pas vos coups.
- Attaques de la tête : Onde terrifiante (*Dread Tide*), gros coup sur le tank qui la tient ; Aquasouffle (*Aqua Breath*), zone autour de la tête ; Vague rugissante (*Tidal Roar*), dégâts inévitables sur tout le groupe `[V]` pour Onde terrifiante et Vague rugissante (CGW, Raven's Reminders) ; Aquasouffle ne repose que sur CGW `[R]`. La queue ne lance qu'Écaille transperçante (*Scale Darts*) sur son tank `[R]` (CGW).
- Inondation (*Waterspout*) : vise un soigneur au hasard, plusieurs coups, et touche aussi ceux qui sont près de lui ; les soigneurs se tiennent écartés l'un de l'autre, les autres ne se collent pas à eux `[V]` (Gamer Escape, Thonky ; CGW dit seulement « joueurs au hasard »).
- Sahuagins épine-du-ressac (*Wavespine Sahagin*) : arrivent par deux ; si on tarde à les tuer, ils lancent Hydro-coup (*Hydro Shot*), une flaque sous un joueur, qui donne Œdème (*Dropsy*) `[R]` (CGW, pour qui l'effet rend plus vulnérable aux attaques d'eau ; les guides de l'extrême et les données du jeu en font des dégâts qui durent `[?]`). Thonky écrit au contraire qu'ils ne font pas de flaque `[?]` : divergence, la fiche dit seulement de sortir de toute flaque.
- Sahuagin dent-du-ressac (*Wavetooth Sahagin*) : arrive seul ; il pose Tempête d'effroi (*Dreadstorm*), une grande flaque qui donne Hystérie (*Hysteria*) : le joueur court au hasard sans pouvoir rien faire, et peut retraverser la flaque, ce qui relance l'effet. À tuer en premier, avant les épine-du-ressac `[V]` (Gamer Escape, Thonky ; CGW : les abattre tout de suite). CGW ne le fait venir que dans la seconde partie du combat ; Gamer Escape et Thonky ne datent pas son arrivée `[?]`.
- Écumes concentriques (*Gyre Spumes*) : quatre à la fois, une à chaque coin de la barge ; elles n'attaquent pas mais vident la jauge de l'activateur de la barrière tant qu'elles vivent. Priorité absolue `[V]` (CGW : par quatre, 8 points chacune toutes les 4 secondes ; Gamer Escape et Thonky : aux coins ; Raven's Reminders, GameSkinny).
- Raz-de-marée (*Tidal Wave*) : Léviathan saute par-dessus la barge, lance Chute grandiose (*Grand Fall*), puis Piqué tournant (*Spinning Dive*), puis Raz-de-marée `[R]` pour l'enchaînement (CGW seul) ; sans la barrière, Raz-de-marée met tout le groupe K.-O. `[V]` (CGW, Gamer Escape, Thonky, Raven's Reminders).
- L'activateur de la barrière (*elemental converter*) est au bout sud de la barge `[V]` (Gamer Escape, Thonky). Un message annonce qu'il est utilisable `[V]` (Gamer Escape, Thonky, Raven's Reminders). Il ne marche que si la jauge est à 30 au moins `[V]` (Gamer Escape, Thonky). Ne pas l'activer dès le message : attendre que Léviathan ait disparu, sinon la barrière est gaspillée `[R]` (Gamer Escape) ; CGW : y courir quand il commence ses Piqués tournants ; Thonky : l'utiliser dès que Léviathan disparaît, s'il est utilisable ; Nerds & Scoundrels : quand tombe le grand cercle ; Raven's Reminders associe Piqué tournant, message et activation, sans ordre. L'instant exact n'est donc pas recoupé `[?]` : la fiche dit « pas avant sa disparition, au plus tard juste après le Piqué ». GameSkinny conseille de désigner d'avance le joueur qui l'active `[R]`.
- Moment du Raz-de-marée : vers 60 % de la vie d'après CGW, vers 40 % d'après Gamer Escape, entre 50 % et 33 % d'après GameSkinny `[?]` : la fiche écrit « vers le milieu du combat ».
- Chute grandiose (*Grand Fall*) : une zone au sol à l'endroit où se tenait un joueur ; qui s'y trouve reçoit Pesanteur (*Heavy*), qui ralentit beaucoup `[R]` (CGW).
- Piqué tournant (*Spinning Dive*) : la gerbe paraît sur un petit côté (nord ou sud) et Léviathan traverse la barge dans sa longueur, en couvrant la moitié du pont ; gros dégâts et projection `[V]` (Gamer Escape : « covering half of the platform », toujours suivi d'une Charge physique ; CGW : dégâts lourds et projection, se déplacer à l'opposé de la gerbe). Laquelle des deux moitiés : celle qui est dans l'axe de la gerbe `[R]` (Nerds & Scoundrels : ne pas être dans la ligne droite qui part de l'éclaboussure ; Raven's Reminders : ne pas se tenir en face de la gerbe).
- Seconde partie, après le premier Raz-de-marée : mêmes attaques ; Léviathan saute de temps en temps par-dessus la barge avec Chute grandiose, et ressort de côtés au hasard ; les Sahuagins continuent d'arriver ; cela se répète jusqu'à sa mort `[R]` (CGW).
- Tomber à l'eau : aucune source retenue ne parle de chute dans le brutal. CGW, sur l'extrême : les rambardes finissent par céder, « ce qui ajoute le risque » d'être projeté hors de la barge `[R]` ; Nerds & Scoundrels : le risque vaut « surtout aux difficultés supérieures » `[R]`. La note de patch 6.1 ne cite que l'extrême parmi les missions à chute `[O]`. Seul Eorzean Tavern, écarté, dit que les rambardes cèdent en brutal. La fiche écrit que, d'après les guides, les rambardes tiennent tout le combat en brutal, sans le présenter comme vérifié en jeu.

## briseur-extreme

Le Briseur de marées (extrême), mission 73. Mêmes attaques que le brutal, plus fortes, et quelques-unes en plus ; les rambardes finissent par céder `[V]` (CGW, FFXIV Guild, Cloud, GAME Watch).

- Début : aucune mécanique avant 90 % de la vie (ou 25 secondes) ; puis Léviathan plonge et revient par une Charge physique `[V]` (CGW ; Cloud ; FFXIV Guild : « 10 % de dégâts »).
- Tête et queue, même vie ; la tête renvoie le physique à distance, la queue la magie `[V]` (CGW, FFXIV Guild, Cloud, données du jeu). Un tank sur chacune `[V]`.
- Qui frappe quoi : DPS physiques à distance sur la queue, DPS magiques sur la tête `[V]` (CGW, Cloud, FFXIV Guild). Mêlée : sur la queue d'après CGW et FFXIV Guild, sur la tête d'après Cloud (parce que le Coup caudal y frappe ceux qui sont près de la queue) `[?]` : divergence, la fiche la dit.
- Onde terrifiante (*Dread Tide*) : part en ligne du tank qui tient la tête ; ce tank se tient dans le coin à côté de la tête, pour que la ligne parte hors de la barge et loin du groupe `[V]` (CGW : « towards the corner to face Dread Tide away from the group » ; Cloud : « always stay in the corner beside the head »).
- Coup caudal (*Tail Whip*) : frappe autour de la queue. CGW : dégâts partagés entre les joueurs touchés ; FFXIV Guild : cône partagé ; Cloud : zone d'environ 9 mètres `[R]` pour la forme.
- Inondation (*Waterspout*) : frappe les deux soigneurs, sans marque au sol ; ils se tiennent écartés, et les autres ne se collent pas à eux `[V]` (CGW, FFXIV Guild, Cloud).
- Reflets d'eau libérés (*Briny Mirror*) : effet posé sur le tank qui tient la queue ; chaque soin direct qu'il reçoit donne au soigneur un cumul de Reflet d'eau (*Briny Veil*, 45 secondes), qui raccourcit la portée de ses sorts ; à 16 cumuls, le soigneur ne peut plus rien lancer `[V]` (CGW, FFXIV Guild, Cloud, données du jeu). Les soins qui n'agissent que dans la durée ne donnent pas de cumul `[V]` (CGW, Cloud, FFXIV Guild) ; ceux qui soignent aussi sur le coup en donnent `[R]` (Cloud). CGW : un seul soigneur à la fois s'occupe de ce tank, et les deux se relaient avant 16 cumuls ; attention aux soins de zone près de lui `[R]`. Cloud : laisser les cumuls expirer quand ils montent `[R]`.
- Gerbes d'eau : Charge physique et Piqué tournant sont tous deux annoncés par une gerbe d'eau au bord de la barge `[V]` (CGW, FFXIV Guild, Cloud, GAME Watch).
- Charge physique (*Body Slam*) : gerbe près d'un des quatre coins ; la barge penche et tout le monde glisse vers le bout (nord ou sud) où est la gerbe, sur environ 60 % de la longueur de la barge ; se trouver sous Léviathan fait très mal `[V]` (CGW : « roughly 60% of the length of the platform towards the spout » ; Cloud : quatre positions, pousse vers le nord ou vers le sud). Parade : courir au bout opposé à la gerbe `[V]` (FFXIV Guild ; CGW pour le brutal).
- Piqué tournant (*Spinning Dive*) : gerbe sur un côté, puis Léviathan traverse la barge en ligne droite : gros dégâts, projection, et Résistance à l'eau réduite `[V]` (CGW, Cloud). Venu du nord ou du sud, il couvre la moitié de la barge ; venu de l'est ou de l'ouest, un tiers `[V]` (FFXIV Guild, Cloud). D'habitude deux Piqués puis une Charge physique `[V]` (CGW, Cloud, GAME Watch) ; le premier part du bout (nord ou sud) où il a disparu, le second de l'autre bout, de face ou de côté `[V]` (Cloud : groupes nord et sud ; FFXIV Guild : nord puis sud, « vertical ou horizontal »). GAME Watch fait partir le premier du coin où était la queue et le second du coin opposé en diagonale `[?]` : divergence sur le point de départ, pas sur l'alternance. GAME Watch : si on a perdu la gerbe de vue, se mettre au milieu de la barge évite au moins la chute, pas le coup `[R]` ; Cloud juge plus sûr d'esquiver vers l'autre côté que de rester au milieu `[R]`.
- Chute grandiose (*Grand Fall*) : plusieurs grands cercles au sol, qui annoncent les Piqués tournants ; Pesanteur (*Heavy*) 30 secondes pour qui s'y trouve `[V]` (CGW, Cloud). CGW : Guérison (*Esuna*) retire Pesanteur `[R]`.
- Sahuagins épine-du-ressac : par deux ; Hydro-coup laisse des flaques qui donnent Œdème ; Tir tétanisant (*Stun Shot*) donne Paralysie `[V]` (CGW, Cloud, FFXIV Guild pour la flaque).
- Sahuagin dent-du-ressac : Ablution fatale (*Dreadwash*) donne Hystérie à tout le groupe quelques secondes (3 d'après CGW, 5 d'après Cloud) ; Tempête d'effroi (*Dreadstorm*) laisse une flaque qui donne Hystérie 10 secondes `[V]` (CGW, Cloud, FFXIV Guild). À tuer en priorité, avant tout le reste `[V]` (CGW, Cloud). L'étourdir en chaîne ; il ne peut plus être étourdi pendant qu'il incante Tempête d'effroi `[V]` (Cloud ; Gamer Escape pour le brutal : « cannot be stunned (but can be pre-stunned) » ; FFXIV Guild conseille aussi d'enchaîner les étourdissements). Quand commencer : sous 80 % de sa vie d'après Cloud, après son troisième sort d'après FFXIV Guild `[?]`. Il en vient un vers 80 % de la vie de Léviathan `[V]` (CGW, Cloud) et un autre dans la dernière partie `[V]` (CGW, Cloud, FFXIV Guild). Sans rambardes, l'Hystérie peut faire courir un joueur dans l'eau `[V]` (FFXIV Guild, Cloud).
- Écumes concentriques (*Gyre Spumes*) : quatre, immobiles ; elles vident la jauge tant qu'elles vivent, et chacune blesse tout le groupe en mourant (Éclaboussement, *Splash*) `[V]` (CGW, Cloud, FFXIV Guild). Elles viennent à 70 % puis à 35 % de la vie `[V]` (CGW, Cloud). Les tuer une par une, tous sur la même `[R]` (Cloud).
- Activateur de la barrière : utilisable une fois toutes les écumes concentriques mortes `[R]` (Cloud ; CGW : les tuer « pour réactiver » l'activateur). Jauge nécessaire : environ 24 d'après Cloud, 27 au minimum et 33 pour être tranquille d'après FFXIV Guild `[?]` : la fiche ne donne pas de chiffre.
- Raz-de-marée (*Tidal Wave*) : toujours annoncé par un seul Piqué tournant venu du nord ou du sud ; activer la barrière juste après ce Piqué `[V]` (CGW, Cloud, FFXIV Guild). Sans barrière, toute l'équipe est K.-O. `[V]`. Cloud précise que ce Piqué unique ne vient qu'une fois les écumes mortes : si Léviathan plonge avant, il fait son enchaînement ordinaire (deux Piqués, Charge physique), et se tromper fait activer la barrière trop tôt ou trop tard `[R]`.
- Rambardes : elles tiennent jusqu'au premier Raz-de-marée, à 70 % ; il les casse. Ensuite Charge physique et Piqué tournant peuvent jeter un joueur à l'eau, ce qui le met K.-O. `[V]` (CGW : « The railings of the platform break » à 70 % ; Cloud : « Tidal Wave at the end of the phase breaks the railings » ; FFXIV Guild).
- Depuis le patch 6.1, un joueur mis hors de combat par une chute peut être ranimé pendant le combat `[O]` (note de patch 6.1). Cloud : attendre la fin de la Charge physique pour accepter d'être ranimé, sinon on retombe aussitôt `[R]`.
- Cloud : Portée de bras (*Arm's Length*) et Stoïcisme (*Surecast*) annulent la glissade de la Charge physique ; un soigneur peut tirer un joueur à lui avec Secours (*Rescue*) `[R]`.
- Écumes ondulantes (*Wave Spumes*), sous 35 % : après les quatre écumes concentriques, quatre écumes ondulantes paraissent, reliées au centre de la barge. Le premier joueur qui en attaque une se la voit attachée : elle le suit lentement. Elles ont beaucoup de vie, on ne les tue pas : elles explosent seules au bout d'une trentaine de secondes, et l'explosion (Explosion aquatique, *Aqua Burst*) fait d'autant plus mal qu'on est près `[V]` (CGW : 30 secondes ; Cloud : 32 secondes). Les tanks les prennent, esquivent le Piqué tournant et la Charge physique, puis les emmènent dans un coin loin du groupe et se protègent `[V]` (CGW : deux chacun, ou les quatre sur un seul, dans des coins séparés ; Cloud : le tank de la queue les prend toutes, dans le coin le plus loin). Cloud : tant qu'elles ne sont attachées à personne, elles vident la jauge `[R]`.
- Pendant les écumes ondulantes, un seul Piqué tournant avant la Charge physique, au lieu de deux `[V]` (Cloud, GAME Watch). CGW écrit « the upcoming Spinning Dives and Body Slam » sans compter `[?]`.
- Après l'explosion : un Piqué tournant puis le second Raz-de-marée, barrière à activer `[V]` (CGW, Cloud).
- CGW : si les écumes concentriques meurent en moins de 30 secondes, les écumes ondulantes ne viennent pas `[R]`.
- Dernière partie, sous 35 % : un Sahuagin dent-du-ressac, puis les attaques habituelles en boucle `[V]` (CGW, Cloud). Si le combat dure trop, Léviathan met toute l'équipe K.-O. `[V]` (CGW : « enrage » ; FFXIV Guild : c'est un dernier Raz-de-marée, qui tue tout le groupe). D'autres Sahuagins épine-du-ressac viennent encore dans cette partie (Cloud) ; FFXIV Guild dit de les ignorer `[R]`.
- Placement des gerbes et dessin des zones : aucune source lue ne donne de plan ; les « infographies » de Cloud sont des images, non lues. Les schémas de la fiche traduisent le texte (coins, moitiés, tiers) `[?]`.
- CGW (page de la quête) : sur les centres de données d'Amérique et d'Europe, les extrêmes se lancent par la Recherche d'équipe, pas par l'Outil de mission ; pour une réussite facile, la page recommande une équipe « sans restriction » (sans synchronisation de niveau) `[R]`.
