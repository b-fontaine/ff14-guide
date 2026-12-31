# Sources — fiche d'instance : Alexander - Le Fardeau du Père (normal et sadique)

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Deux missions sur la même carte : le normal (patch 3.01) et le sadique (patch 3.05). Quatrième et dernier combat d'Alexander : le Père (*Alexander: Gordias*). Ce fichier ne raconte rien de l'histoire.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Alexander - The Burden of the Father | https://ffxiv.consolegameswiki.com/wiki/Alexander_-_The_Burden_of_the_Father | 2026-12-31 | combat de 3.01, stratégie non datée | Normal, trois phases |
| CGW — Alexander - The Burden of the Father (Savage) | https://ffxiv.consolegameswiki.com/wiki/Alexander_-_The_Burden_of_the_Father_(Savage) | 2026-12-31 | combat de 3.05, stratégie non datée | Sadique, cinq phases avec tableaux de rotation |
| CGW — The Pulsing Heart ; A Song of Steam and Steel (quêtes) | https://ffxiv.consolegameswiki.com/wiki/The_Pulsing_Heart , `…/A_Song_of_Steam_and_Steel` | 2026-12-31 | 3.01, 3.05 | Déblocages |
| Game8 — 起動編4層(ノーマル) | https://game8.jp/ff14/308601 | 2026-12-31 | mise à jour le 2025-11-20 | Normal, en japonais, indépendant de CGW |
| Akapan (rezel) — 起動編4層（ノーマル）攻略 | https://rezel.hatenablog.com/entry/2015/09/14/174949 | 2026-12-31 | 2015-09-14 (3.0) | Normal, en japonais |
| ff14a.net — 機工城アレキサンダー：起動編（ノーマル） | https://ff14a.net/raids-alexander-added.php | 2026-12-31 | non daté (vers 3.0) | Normal, en japonais, le plus précis sur la fin du combat |
| FFXIV Guild — Alexander (Normal): quick strategy guide | https://ffxivguild.com/ffxiv-alexander-normal-quick-strategy-guide/ | 2026-12-31 | 2015-07-08, modifié le 2018-04-16 | Normal, court |
| Raven's Reminders — The Burden of the Father (A4) | https://ravensreminders.com/tldrguide/alexander-the-burden-of-the-father/ | 2026-12-31 | vers 2022 | Normal, aide-mémoire ; renvoie à CGW pour le détail |
| PlayStation Universe — Alexander Raid walkthrough | https://www.psu.com/news/final-fantasy-xiv-heavensward-alexander-raid-walkthrough-guide-and-tips/ | 2026-12-31 | 2015 | Normal, cinq conseils |
| Death and Taxes — A4S Guide | https://dtguilds.guildwork.com/_/a4s-guide | 2026-12-31 | 3.0x (équipement et jobs de Heavensward) | Sadique, très détaillé, indépendant de CGW |
| Segudia Orlha — journal du Lodestone, 零式4層 | https://jp.finalfantasyxiv.com/lodestone/character/1569100/blog/2446502/ | 2026-12-31 | 2015 (3.05) | Sadique, liste des attaques et de leur ordre ; texte d'un joueur, pas de l'éditeur |
| Matsu Momoko — journal du Lodestone, 零式:起動編4層 | https://na.finalfantasyxiv.com/lodestone/character/481572/blog/2558252/ | 2026-12-31 | 2015 (3.0x) | Sadique vu par un soigneur ; cite le précédent parmi ses références |
| Lovisa — アレキ部資料No.１（起動零式４層 解除） | https://privatter.net/p/3443202 | 2026-12-31 | 2018-05-21 | Sadique à niveau supérieur, « sans restriction » |
| Eorzean Tavern — A4N, A4S The Manipulator Guide | https://eorzeantavern.com/a4n-the-manipulator/ , https://eorzeantavern.com/a4s-the-manipulator/ | 2026-12-31 | « Current for Patch 7.58 » | Réécriture de CGW : pas comptée comme source indépendante |
| Lodestone — notes 3.05, 3.21, 3.3 (en anglais) | https://na.finalfantasyxiv.com/lodestone/topics/detail/44dbad853713a8b307cc4745b8d28688cb23af11 , `…/93afb251b0a22bb2b7bf83f8b85150bc2eef00f6` , `…/197e9c8b2f04efdecffe26bebe43b40551d1e3e8` | 2026-12-31 | 3.05, 3.21, 3.3 | Officiel : ajout du sadique, niveaux d'objet, Écho |
| Base de données d'Éorzéa FR — Alexander - Le Fardeau du Père | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/0e9dbcd3e88 | 2026-12-31 | 7.58 | Officiel : boss « Manipulateur », conditions |
| XIVAPI v2 : ContentFinderCondition, InstanceContent, TerritoryType, Map, BNpcName, Action, Status, DawnContent (en, fr) ; quêtes du cache du jeu | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/d2a4/00` | 2026-12-31 | 7.58 | Noms officiels, missions, quêtes, portées |

Écartée : Rappy-World (2023), qui décrit un combat sans rapport (deux mains, « Photon »). Illisibles : MMOGAH, GameRevolution, Final Fantasy Wiki, Icy Veins, Yamaken, Gametrade (403), utenan (503), gameholic (404), dopr.net (adresse introuvable), Wayback Machine (429). Les résultats de recherche citent dopr.net pour l'ordre des pattes ; la page n'a pas été lue et n'est pas comptée.

## fardeau-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Manipulator | Manipulateur | BNpcName 3772 |
| right foreleg, left foreleg | membre avant droit, membre avant gauche | BNpcName 4346, 4347 |
| right hindleg, left hindleg | membre arrière droit, membre arrière gauche | BNpcName 4348, 4349 |
| jagd doll | poupée jagd | BNpcName 3759 |
| straf doll | poupée straf | BNpcName 3775 |
| panzer doll | poupée panzer | BNpcName 3774 |
| steam bit | foret à vapeur | BNpcName 3773 |
| steam gasket | joint à vapeur | BNpcName 3778 |
| steam pump | pompe à vapeur | BNpcName 3779 |
| steam regulator A, B | régulateur de vapeur α, β | BNpcName 3776, 3777 |
| Hydrothermal Missile | Missile hydrothermique | Action 3931, 3936 (cercle de 3) |
| Mortal Revolution | Révolution mortelle | Action 3932, 5095, 5096 |
| Perpetual Ray | Rayon perpétuel | Action 3933, 3935, 4919, 4920, 5046, 5047 |
| Discoid | Discoïde | Action 3937 |
| Emergency Quarantine | Quarantaine d'urgence | Action 3938 |
| Carnage | Carnage | Action 3939 |
| Carnage Zero | Carnage zéro | Action 3934 |
| Laser Diffusion | Diffusion de laser | Action 3952, 4921 (cercle de 4) |
| Seed of the Sky | Graine du ciel | Action 5072 (cercle de 5) |
| Judgment Nisi | Jugement conditionnel | Action 3940, 3941, 5053, 5054 |
| Final Sentence | Peine capitale | Action 3958 |
| Royal Pentacle | Pentacle royal | Action 3942 |
| Fracture | Fracture | Action 3959 (cercle de 8) |
| Exhaust | Échappement | Action 3949, 3957 (cercle de 8) |
| Kaltstrahl | Kaltstrahl | Action 3947 (cône) |
| Wirbelwind | Wirbelwind | Action 3948 |
| Reducible Complexity | Complexité réductible | Action 3950 |
| Decree Nisi A, Decree Nisi B | Peine provisoire α, Peine provisoire β | Status 707, 708 (avoir les deux « entraînera la peine capitale ») |
| Luminous Aetheroplasm | Éthéroplasma lumineux | Status 706 (« L'effet provoque Échappement s'il est accumulé plusieurs fois. ») |
| Vulnerability Up | Vulnérabilité augmentée | Status 714 et autres |
| Damage Up | Bonus de dégâts | Status 61 et autres |
| Slashing Resistance Down | Résistance au tranchant réduite | Status 572 et autres |
| Blunt Resistance Down | Résistance au contondant réduite | Status 573 et autres |

La fiche écrit « patte » pour ce que le jeu appelle « membre » : le mot est plus clair, le nom du jeu est donné une fois. Le boss est nommé en clair par la base de données officielle française et rien ne le masque `[O]`.

Missions `[O]` : 115, normal, niveau 60, IL 170 ; 119, sadique, niveau 60, IL 205 ; toutes deux 8 joueurs (2 tanks, 2 soigneurs, 4 DPS), 90 minutes, sans queue de phénix, « sans restriction » permis. `ItemLevelSync` vaut 0 : l'équipement reste plafonné par la synchronisation au niveau 60. Aucune des deux missions n'est dans DawnContent : pas de Renforts.

Quêtes `[O]` (cache du jeu), chacune prérequis de la suivante : 67626 « Un danger mécanique » (*Disarmed*), 67627 « Une forteresse mobile » (*Steel and Steam*), 67628 « Le dernier élément » (*Tinker, Seeker, Soldier, Spy*), 67629 « Le cœur du géant » (*The Pulsing Heart*), 67630 « Le trésor de Roundrox » (*Enigma*), 67644 « La ballade du géant mécanique » (*A Song of Steam and Steel*). `ouvre_mission` est vide pour 67629 et désigne le Poing du Père (sadique) pour 67644.

- Normal : ouvert par « Le cœur du géant », auprès de Mide, dans l'Arrière-pays dravanien `[V]` (CGW, page de la mission et page de la quête ; étape de la quête : entrer dans le Fardeau du Père).
- Sadique : ouvert par « La ballade du géant mécanique », donnée par le ménestrel errant à Mor Dhona, après « Le trésor de Roundrox », donc après les quatre combats du normal `[O]` (note 3.05, prérequis du cache). La même quête ouvre tout le sadique d'Alexander : le Père. La progression s'y fait zone par zone (note 3.05 : l'avancée est enregistrée à mesure qu'on progresse) `[O]` : le Fardeau du Père vient après les trois autres. Aucune quête propre à ce combat : pas d'entrée au catalogue du site. La note 3.05 demandait aussi *The Ultimate Ballad* ; ce prérequis n'est plus dans les données du jeu.

Carte `[O]` : `d2a4/00`, « Le Fardeau du Père », SizeFactor 200, la même pour les deux missions. Une seule salle, un disque clair au centre de l'image (centre 50, 50 ; rayon environ 2,4 % de l'image). Avec un recadrage de côté 8, le disque a un rayon d'environ 30 % du recadrage.

Placement des pattes sur les schémas `[?]` : aucune source écrite ne dit de quel côté le boss regarde. Déduction : les poupées jagd arrivent à 2 h, 6 h et 10 h (rezel ; nord-est, nord-ouest et sud chez CGW), et celles de 2 h et 10 h sont près des membres avant (ff14a : près de chaque membre avant, là où se tient le tank ; Death and Taxes : une poupée arrive près d'un membre avant). Le Manipulateur regarderait donc le nord. L'écart entre les pattes sur les schémas est indicatif.

## fardeau-refonte

- Combat non refait `[O]` pour ce qui a été lu. La note 3.21 donne les niveaux d'objet du sadique, y ajoute l'Écho (+10 %) et retouche les mécaniques du Poignet et du Bras du Père ; le Fardeau du Père n'y figure que pour son niveau d'objet. Elle précise que rien ne s'applique au normal.
- Écho du sadique porté à +20 % de PV, de dégâts et de soins à la 3.3 `[O]` ; toujours affiché comme permanent par CGW `[R]`.
- Les notes postérieures à la 3.3 n'ont pas été relues une par une ; une recherche n'a rien trouvé sur ce combat `[?]`.

## fardeau-normal

Règle générale :

- Pas de chemin ni d'ennemis avant : le combat contre le boss commence tout de suite `[R]` (rezel).
- Deux pattes à détruire l'une après l'autre, puis le corps `[V]` (CGW, rezel, ff14a, Raven). Ce sont les deux membres avant `[R]` (ff14a). Ordre libre `[V]` (CGW, FFXIV Guild). Tout le groupe frappe la même : l'autre retrouve toute sa vie quand la première tombe `[V]` (CGW, FFXIV Guild, ff14a). Le tank secondaire n'a pas à tenir l'autre patte `[R]` (rezel).
- Presque toutes les attaques éclaboussent les voisins : rester écartés `[V]` (CGW, PSU).
- Patte détruite : le corps devient attaquable un court moment, puis lance Révolution mortelle, des dégâts sur tout le groupe `[V]` (CGW, rezel, ff14a). ff14a : quand le corps descend vers 90 % la première fois, 80 % la deuxième `[R]`. CGW conseille d'y garder ses grosses attaques `[R]`.

Première patte :

- Discoïde : une marque bleue au-dessus d'un joueur, puis des sphères partent du bord vers lui ; les autres les touchent pour les faire éclater `[V]` (CGW, rezel, ff14a, FFXIV Guild). Environ six sphères `[V]` (rezel ; FFXIV Guild : deux groupes de trois). Les répartir ; surtout les tanks `[V]` (CGW, Game8, Raven). Ne pas éclater à plusieurs au même endroit `[R]` (ff14a). Game8 parle de deux joueurs marqués, les autres d'un seul `[?]` : la fiche écrit « un joueur ».
- Quarantaine d'urgence : le tank secondaire et un DPS sont aspirés dans une autre salle ; ils tuent l'ennemi et reviennent `[V]` (CGW, rezel, Game8, ff14a). Mort là-bas, on ne peut pas être relevé `[V]` (CGW, ff14a).
- Rayon perpétuel : quand de la vapeur sort d'une patte, on peut l'étourdir `[V]` (PSU ; un commentaire de joueur sur Game8, qui juge que ce n'est plus nécessaire avec l'équipement actuel). Le nom de l'attaque n'est donné pour le normal que par ff14a, dans la dernière phase ; le lien avec la vapeur vient des guides du sadique `[R]`.
- Des cercles visent aussi des joueurs au hasard `[R]` (rezel).
- Missile hydrothermique : un coup fort et isolé sur le tank principal, garder sa vie haute `[R]` (ff14a, dans la dernière phase) ; un commentaire de joueur sur Game8 parle d'une zone sans signal sur lui et demande de ne pas s'y empiler `[R]`.

Deuxième patte :

- CGW : plus de sphères `[R]`. rezel écrit que les attaques de la première phase continuent `[?]` : la fiche suit CGW, que confirme le sadique, où Discoïde s'arrête à la deuxième patte.
- Carnage : trois lignes partent du bord vers un joueur ; les autres se mettent dans les lignes, entre le bord et lui, une ligne chacun `[V]` (CGW, Game8, rezel, ff14a). La cible ne bouge pas : les lignes la suivent `[V]` (CGW, Game8, rezel, ff14a). Les trois sur une seule personne la mettent presque à coup sûr K.-O. `[R]` (Game8). Chaque tir éclabousse autour du joueur touché : s'écarter les uns des autres `[R]` (ff14a).
- Trois poupées jagd au bord, à 2 h, 6 h et 10 h `[V]` (rezel ; CGW : gauche, droite et devant). Priorité absolue, chacune tenue et tuée à part `[V]` (CGW, Game8, Raven, ff14a). Elles posent Éthéroplasma lumineux ; quatre cumuls tuent `[V]` (CGW, Raven, PSU ; ff14a écrit cinq, écarté). Les tuer là où elles apparaissent, pas au centre `[R]` (ff14a). Le tank principal prend celle qui arrive près de lui, les DPS les autres `[V]` (rezel, ff14a).
- La Quarantaine continue et tombe souvent en même temps que les poupées `[V]` (CGW : prévoir un remplaçant ; ff14a).

Le corps (dernière phase) :

- Plus de Quarantaine `[V]` (CGW, rezel), plus de poupées `[R]` (CGW). Le corps ne bouge pas ; le tank principal se tient devant lui, les autres loin du tank `[V]` (ff14a, PSU pour le tank devant).
- Carnage zéro : tirs en cercle sur plusieurs joueurs au hasard, inévitables ; s'écarter `[V]` (CGW, Game8, rezel, ff14a).
- Jugement conditionnel : les deux soigneurs reçoivent chacun une peine provisoire, l'une bleue, l'autre rouge ; elle fait des dégâts pendant un temps ; s'ils se touchent, ils meurent `[V]` (CGW, Game8, rezel, ff14a, FFXIV Guild). Elle passe à qui s'approche `[V]` (Game8, ff14a, FFXIV Guild, PSU, rezel). Les soigneurs se tiennent de part et d'autre de la salle `[V]` (CGW, Raven).
- Carnage peut alors viser un soigneur : lui couper ses lignes sans le toucher `[R]` (ff14a).
- Discoïde revient. ff14a : les sphères, puis trois à cinq Rayons perpétuels sur le tank principal `[R]`. CGW : quatre cercles sous des joueurs, puis quatre autres, puis un coup très fort sur le tank, de plus en plus fort `[R]`. Si un soigneur est K.-O., un DPS reçoit la marque du Jugement conditionnel `[R]` (ff14a). Commun aux deux et à Raven : le tank principal est frappé très fort juste après `[V]`.

## fardeau-sadique

Vue d'ensemble :

- Quatre pattes, puis le corps : cinq phases `[V]` (CGW, Death and Taxes, Segudia Orlha, Matsu Momoko). Le boss ne bouge jamais `[R]` (CGW). Limite de temps : 13 min 10 s `[V]` (CGW, Death and Taxes ; environ 13 minutes pour les deux journaux).
- On frappe une seule patte ; quand elle tombe, les autres retrouvent toute leur vie `[R]` (CGW). L'inimitié est partagée entre les pattes et le corps `[R]` (Death and Taxes).
- Ordre : libre `[V]` (CGW, Death and Taxes). Conseillé : arrière, avant, avant, arrière `[V]` (Death and Taxes : arrière gauche, avant gauche, avant droit, arrière droit ; Matsu Momoko : arrière droit, avant droit, avant gauche, arrière gauche). Raison : Carnage tombe pendant les 2e et 3e pattes et se gère mieux autour des pattes avant. CGW préfère les deux arrière puis les deux avant `[R]`.
- Après chaque patte : le corps est attaquable 12 secondes ou jusqu'à 5 % de sa vie `[R]` (CGW), puis Révolution mortelle `[V]` (toutes). Elle frappe plus fort à chaque patte `[V]` (CGW, Segudia Orlha).
- Difficulté : CGW « requires heavy DPS pushing » ; Matsu Momoko chiffre les dégâts à fournir en 2015 (non repris).
- À un niveau supérieur, sans restriction : les poupées et le Jugement conditionnel restent dangereux `[R]` (Lovisa ; CGW pour un joueur seul).

Attaques présentes dès la première patte :

- Missile hydrothermique : frappe le tank principal et ses voisins, jusqu'à la fin ; un DPS ou un soigneur touché meurt ; ne jamais être près de lui `[V]` (CGW, Death and Taxes, Matsu Momoko).
- Graine du ciel : cercles visibles sous quatre joueurs, souvent en deux vagues ; en sortir `[V]` (CGW, Death and Taxes, Segudia Orlha).
- Rayon perpétuel : une patte crache de la vapeur et perd sa résistance à l'étourdissement ; il faut l'étourdir dans les 5 secondes (délai : Death and Taxes), sinon gros dégâts et perte de MP `[V]` (CGW, Death and Taxes, les deux journaux). CGW : un DPS au début, puis un tank. Death and Taxes : le tank principal, placé entre les quatre pattes.
- Discoïde : un joueur marqué, six sphères venues de deux points du bord, trois par point `[V]` (CGW, Segudia Orlha, Matsu Momoko ; Death and Taxes écrit trois points et neuf sphères, écarté). Se les répartir : trois par tank (CGW), ou soigneurs et DPS à distance (Death and Taxes, Matsu Momoko) `[V]` pour « désigner d'avance ».
- Quarantaine d'urgence : tank secondaire et un DPS, contre une poupée panzer `[V]` (CGW, Death and Taxes, Segudia Orlha). Morts là-bas, ils ne sont pas relevés `[V]` (CGW, Segudia Orlha : sauf si un soigneur ou un invocateur y est aspiré ensuite). La poupée réduit la résistance du tank `[V]`. Les sphères suivantes arrivent pendant leur absence `[V]` (CGW, Matsu Momoko).

Deuxième patte :

- Plus de Discoïde ; Carnage le remplace ; la Quarantaine continue `[V]` (CGW, Death and Taxes, Segudia Orlha).
- Carnage : cinq lignes vers un joueur, trois tirent vraiment, impossible de savoir lesquelles `[V]` (CGW, Death and Taxes, les deux journaux). La cible se place sous la patte visée, pour que les DPS au corps à corps coupent des lignes `[V]` (Death and Taxes, Matsu Momoko). Une ligne chacun, écartés ; deux tirs tuent presque à coup sûr `[V]` (Matsu Momoko, Death and Taxes). Si la cible meurt, le boss gagne un Bonus de dégâts permanent `[V]` (CGW, les deux journaux).

Troisième patte :

- Plus de Quarantaine, jusqu'à la fin ; toujours pas de Discoïde ; Carnage continue ; les poupées arrivent `[V]` (CGW, Death and Taxes, Segudia Orlha).
- Une poupée straf au centre, trois poupées jagd au sud, au nord-est et au nord-ouest `[V]` (CGW ; Lovisa : 2 h, 6 h, 10 h). Une jagd tuée normalement revient ; il faut l'affaiblir puis l'amener contre la straf, où elle éclate pour de bon : dégâts sur tout le groupe, selon la vie qui lui reste `[V]` (toutes). Vie à laisser : 25 % ou moins (CGW), 10 % ou moins (Death and Taxes), 8 à 10 % (Matsu Momoko), environ 30 % à niveau supérieur (Lovisa). Un seul joueur par poupée `[R]` (CGW). Quatre cumuls d'Éthéroplasma lumineux : explosion `[V]` (CGW, Segudia Orlha, Lovisa).
- Tank secondaire : tient la straf, qui frappe devant elle (Kaltstrahl) et réduit la résistance au tranchant `[V]` (CGW, Death and Taxes, Segudia Orlha). Ne pas la tuer avant d'y avoir amené les trois jagd `[V]` (CGW, Lovisa). Laissée trop longtemps en vie (38 s chez Death and Taxes), elle lance Wirbelwind, qui vide les MP de tous `[V]` (toutes) ; un soigneur dépense donc les siens juste avant `[R]` (Matsu Momoko).
- Détruire la patte avant une deuxième vague de poupées `[V]` (CGW, Death and Taxes).

Quatrième patte :

- Jugement conditionnel, une seule fois, au début : deux joueurs parmi les soigneurs et les DPS à distance `[V]` (CGW, Death and Taxes, les deux journaux). Peine provisoire α : bleue ; β : rouge `[V]` (Death and Taxes, Segudia Orlha). 30 secondes, des dégâts qui baissent avec le temps, se transmet au contact, mort pour les deux couleurs réunies `[V]`.
- Deux méthodes : se passer les peines jusqu'à la dernière phase, par paires soigneur et DPS à distance ; ou les laisser s'éteindre à l'écart et sacrifier trois joueurs plus tard `[V]` (CGW, Death and Taxes, les deux journaux).
- Les poupées et Discoïde sont là ; Carnage s'arrête pendant cette phase selon Death and Taxes, Segudia Orlha et le tableau de rotation de CGW `[V]` (le texte de CGW dit que tout revient sauf la Quarantaine, écarté).
- Attendre avant de finir la patte si des poupées sont encore là : Révolution mortelle est la plus forte à ce moment `[V]` pour sa force (CGW, Segudia Orlha), `[R]` pour l'attente (CGW : s'arrêter vers 10 %).

Le corps :

- Le tank principal se place d'un côté, les autres loin de lui `[R]` (Death and Taxes). Reviennent Carnage, les poupées, Discoïde, Graine du ciel, Missile hydrothermique `[V]` (CGW, Death and Taxes, Segudia Orlha).
- Carnage zéro : trois joueurs au hasard (CGW, Death and Taxes, Segudia Orlha `[V]` ; six chez Matsu Momoko, écarté), rien à couper, s'écarter.
- Discoïde : la dernière sphère est une grosse pompe à vapeur noire. Tous s'y regroupent, sauf le tank principal, pour partager les dégâts ; elle pose Vulnérabilité augmentée, plus courte si l'on est nombreux `[V]` (CGW, Death and Taxes, les deux journaux). CGW : à quatre ou plus, 12 secondes `[R]`. Ne se regrouper qu'après le dernier tir de Carnage zéro `[V]` (Death and Taxes, Matsu Momoko). Si la pompe suit le tank principal, il met le groupe entre elle et lui `[R]` (Death and Taxes).
- Pentacle royal : cinq coups sur le tank principal puis un Missile hydrothermique `[V]` (CGW, Segudia Orlha). En même temps, six régulateurs de vapeur bleus ou rouges au centre, en nombre variable `[V]` (toutes). Un joueur qui porte la peine de la même couleur les fait disparaître sans danger, perd sa peine et prend quelques secondes de Vulnérabilité augmentée : il attend avant d'en toucher un autre `[V]`. Sans la bonne peine : il meurt, mais le régulateur disparaît `[V]`. S'il en reste, tout le groupe est K.-O. `[V]` ; délai : 20 s (CGW) ou 30 s (Matsu Momoko) `[?]`, non repris.
- Sans les peines : trois joueurs traversent chacun deux régulateurs en Sprint, meurent, puis sont relevés `[V]` (CGW, Death and Taxes, les deux journaux). Au deuxième Pentacle, une Transcendance de soigneur de niveau 3 les relève `[V]` (CGW, Death and Taxes). Death and Taxes y envoie chaque fois le tank secondaire `[R]`.
- La suite d'attaques recommence jusqu'à la limite de temps, où Révolution mortelle se répète `[V]` (CGW, Segudia Orlha).
