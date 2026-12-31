# Sources — fiche d'instance : Le Vigile du Crépuscule

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon (Heavensward, patch 3.0) a été retouché au patch 7.5, qui lui a ouvert les Renforts et « ajusté » ses trois combats. Un seul guide lu décrit la version d'après 7.5 (Console Games Wiki, section « History ») ; Gamer Escape, GameSkinny (2015) et FFXIV Guild (2015) décrivent la version d'avant et ne servent ici qu'à recouper ce que le CGW décrit encore de la même façon. Aucun n'a été revérifié au patch 7.58.
À ne pas confondre avec Le Vigile de Pierre (*The Stone Vigil*), autre donjon, de A Realm Reborn (`sources/game/instances-vigile-de-pierre.md`).

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 7.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/08da97d52cca7f154f6fd1238a8744f9586bff0d/ | 2026-12-31 | 7.5 (« Actualisé le lundi 11 mai 2026 ») | Officiel : ajout aux Renforts, trois combats « ajustés », sans détail |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/df5ab8bfd61/ | 2026-12-31 | page actuelle | Composition, niveau, synchronisation, niveau d'objet, 90 minutes, noms français des trois boss, quatre coffres (sans coordonnées), description ; ne donne pas la quête |
| CGW — The Dusk Vigil | https://ffxiv.consolegameswiki.com/wiki/The_Dusk_Vigil (lu en texte brut, `action=raw`) | 2026-12-31 | page actuelle, dernière révision le 2026-07-09, section « History » sur le patch 7.5 | Infobox, Renforts, objectifs, ennemis, attaques des trois boss, coffres, changements du patch 7.5 |
| CGW — pages des boss et de la quête | `…/Towering_Oliphant`, `…/Ser_Yuhelmeric`, `…/Opinicus`, `…/For_All_the_Nights_to_Come` (`action=raw`) | 2026-12-31 | 3.0 (infobox) | Coordonnées de l'olifant (11, 11) ; quête : donneur, lieu, prérequis, « unlocks » |
| CGW — Patch 7.5 | https://ffxiv.consolegameswiki.com/wiki/Patch_7.5 (`action=raw`) | 2026-12-31 | 7.5 | Renforts ajoutés à The Dusk Vigil et Shisui of the Violet Tides |
| Gamer Escape — The Dusk Vigil | https://ffxiv.gamerescape.com/w/index.php?title=The_Dusk_Vigil&action=raw | 2026-12-31 | non daté ; ne mentionne ni les Renforts ni le patch 7.5 : avant 7.5 | Objectifs, attaques des trois boss, conseils, coffres |
| GameSkinny — FFXIV Heavensward Dusk Vigil Dungeon Guide | https://www.gameskinny.com/tips/ffxiv-heavensward-dusk-vigil-dungeon-guide/ | 2026-12-31 | publié le 24 juin 2015 (3.0, avant 7.5) ; la page prévient qu'elle peut être périmée | Attaques des trois boss, vues par un joueur à la sortie du donjon |
| FFXIV Guild — Heavensward Dungeons & Trials (Story) Quick Guides | https://ffxivguild.com/heavensward-dungeons-trials-story-quick-guides/ | 2026-12-31 | juin 2015 (3.0, avant 7.5) | Trois lignes par boss ; un commentaire de lecteur sur la charge du premier boss |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, DawnContent, TerritoryType, Quest, Action, Status, BNpcName, PlaceName, InstanceContentTextData, Map, MapMarker (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, formes et tailles des attaques, carte, repères |
| XIVAPI v2, image de la carte | https://v2.xivapi.com/api/asset/map/r2d1/00 | 2026-12-31 | même version | La carte du donjon, 2048 × 2048 |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Mission 36 ; quêtes 67647 et 67142 |

Gamer Escape et GameSkinny ne sont pas indépendants : leurs descriptions des attaques sont presque mot pour mot les mêmes. Ils comptent ici pour une seule source, d'avant 7.5. Un `[V]` de ce fichier veut donc dire : décrit par le CGW (à jour) et recoupé par cette famille de guides de 2015 ou par FFXIV Guild, pas deux témoins de la version 7.58. La section « Bosses » du CGW elle-même n'a pas été entièrement réécrite après 7.5 (voir la contradiction sur les gravats).

Illisibles ou non lus : Icy Veins et TheGamer (404 aux adresses essayées, pas de page trouvée par recherche web sur ce donjon), guidestrats.com (404), Final Fantasy Wiki de Fandom (403). Les trois vidéos liées par le CGW n'ont pas été regardées. Aucun second guide décrivant la version d'après 7.5 n'a été trouvé.

## crepuscule-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Dusk Vigil | le Vigile du Crépuscule | ContentFinderCondition 36 |
| For All the Nights to Come | L'ombre du crépuscule | Quest 67647 |
| Sounding Out the Amphitheatre | Du sang sur les planches | Quest 67142 |
| Coerthas Western Highlands | Hautes terres du Coerthas occidental | PlaceName 2200 |
| towering oliphant | olifant | BNpcName 3405 |
| Ser Yuhelmeric | Yuhelmeric Brillelame | BNpcName 3406 |
| frozen knight | chevalier gelé | BNpcName 3407 |
| frozen chirurgeon | chirurgien gelé | BNpcName 3408 |
| Opinicus | Opinicus | BNpcName 3409 |
| Trunk Tawse | Fouetté de trompe | Action 3670 (une cible, 5 s) |
| Rock of Ages | Âge de pierre | Action 3671 (cercle de rayon 5, immédiat) |
| Wooly Inspiration | Inspiration laineuse | Action 3672 (cône, 2,5 s) |
| Rout | Charge pachydermique | Action 3674 (charge, large de 10, 5 s) |
| Rear | Ruade | Action 3675 (cercle de rayon 6 autour du lanceur, 4 s) |
| Prehistoric Trumpet | Trompette préhistorique | Action 3676 (autour du lanceur, portée 60, 5 s) |
| Skullsplinter | Éclate-crâne | Action 46872 (une cible, 5 s) ; ancienne ligne 3677 |
| Tumulus | Tumulus | Action 46866 (cercle de rayon 6, 5 s) ; ancienne ligne 3678 (3 s) |
| Death Spiral | Spirale de la mort | Action 46867 (lancement, 5 s) et 46868 (anneau, portée 40, 6 s) ; ancienne ligne 3680 |
| Brain Drain | Aspiration cérébrale | Action 3691 (autour du lanceur, portée 60, 3 s) |
| Hell Slash | Taillade infernale | Action 341 et autres lignes du même nom (une cible, immédiat) |
| Rictus | Rictus | Action 3684 (cercle de rayon 10, 5 s) |
| Lifeless Wind | Vent inerte | Action 3689 (cercle de rayon 10, 5 s) |
| Golden Talons | Serres dorées | Action 3692 (une cible, 5 s) |
| Freefall | Chute libre | Action 3693 (cercle de rayon 8, 5 s) |
| Alpine Draft | Vent alpin | Action 3694 (ligne longue de 60, large de 5, 2,5 s) |
| Whirling Gaol | Geôle tournoyante | Action 3695 (lancement, 6 s) et 3697 (cercle de rayon 8, 6 s) |
| Winds of Winter | Vents d'hiver | Action 3696 (toute la salle, portée 60, 6 s) |
| falling rubble | Éboulement | Action 3700 (cercle de rayon 2, 2,5 s) |
| Down for the Count | Au tapis | Status 625 et autres lignes du même nom (« Impossible d'utiliser des actions ou de se déplacer. ») |
| Stun | Étourdissement | Status 2 (« Toute action est impossible. ») |
| Fetters | Attache | Status 292 et autres lignes du même nom (« Toute action est impossible. ») |
| Wind Resistance Down | Résistance au vent réduite | Status 685 et autres (« La résistance à l'élément vent est réduite. ») |
| Damage Up | Bonus de dégâts | Status 61 (« Les dégâts infligés sont augmentés. ») |
| Haste | Hâte | Status 8 (vitesse d'attaque augmentée, temps de lancement réduits) |
| Outer Training Grounds | Cour d'enceinte extérieure | PlaceName 1531 |
| Barracks | Caserne des chevaliers | PlaceName 1532 |
| Inner Keep | Intérieur du bastion | PlaceName 1533 |
| Gathering Hall | Square de la revue | PlaceName 1534 |
| Lord Commander's Seat | Salle de commandement | PlaceName 1535 |
| Saint Guenriol's Chapel | Chapelle Saint-Guenriol | PlaceName 1536 |
| Outer Walls | Remparts du bastion | PlaceName 1537 |
| Clear the outer training grounds | Franchir la cour d'enceinte extérieure | InstanceContentTextData 8100 |
| Topple the towering oliphant | Vaincre l'olifant | InstanceContentTextData 8101 |
| Clear the barracks | Franchir la caserne des chevaliers | InstanceContentTextData 8102 |
| Slay Ser Yuhelmeric | Vaincre Yuhelmeric Brillelame | InstanceContentTextData 8103 |
| Clear the keep | Franchir le bastion | InstanceContentTextData 8104 |

Les objectifs du jeu `[O]` nomment les deux premiers boss en clair (lignes 8101 et 8103) : rien n'est masqué, la fiche les nomme comme le jeu. La ligne 8105 est vide : le sixième objectif (« Defeat Opinicus » d'après le CGW et Gamer Escape `[R]`) n'a pas été trouvé dans cette feuille. Le nom « Opinicus » vient de BNpcName 3409, de la page du Lodestone (onglet des boss : « Olifant », « Yuhelmeric Brillelame », « Opinicus ») et des notes officielles de 7.5 `[O]`.

Les blocs d'actions `[O]`. Les lignes 3670 à 3700 de la feuille Action se suivent et portent les noms des attaques que les guides attribuent aux trois boss (bloc d'origine, patch 3.0). Les lignes 46866 à 46872 forment un petit bloc neuf (Tumulus, Spirale de la mort deux fois, puis deux lignes « Vent ancien » et une « Ossification », puis Éclate-crâne), parmi d'autres actions qui semblent liées aux donjons retouchés en 7.5. Rien dans les données lues ne rattache une action à un boss : c'est la suite des lignes et la concordance des noms qui le font penser (interprétation). Formes et tailles ci-dessus : `CastType` (1 = une cible, 2 = cercle, 3 = cône, 4 et 12 = ligne, 5 et 6 = autour du lanceur, 8 = charge, 10 = anneau), `EffectRange`, `XAxisModifier`, `Cast100ms`. *Ancient Aero* (Vent ancien) et *Ossify* (Ossification), voisines de ce bloc, ne sont citées par aucun guide lu : non reprises `[?]`.

Une seule mission porte ce nom : la recherche de « Dusk Vigil » dans ContentFinderCondition ne rend que la ligne 36. Il n'existe pas d'autre difficulté `[O]`. La mission pointe sur le territoire 1366 (`r2d1_re`), dont le suffixe `_re` est celui des territoires refaits `[O]` ; carte `r2d1/00`.

Quêtes `[O]` (XIVAPI et cache du jeu) :

- 67647 « L'ombre du crépuscule » (*For All the Nights to Come*), quête annexe (genre « Coerthas », *Coerthan Sidequests*), niveau 51, donnée par Wealdtheow dans les Hautes terres du Coerthas occidental. Quête préalable : 67142 « Du sang sur les planches » (*Sounding Out the Amphitheatre*), niveau 51, que le cache du jeu range dans un genre d'épopée (genre 3).
- Le cache du jeu donne `ouvre_mission: None` pour 67647, et XIVAPI `InstanceContentUnlock: 0` : les données du jeu lues ne rattachent pas la quête à la mission. Le lien vient de la description officielle de la mission (qui nomme Wealdtheow) `[O]` et des wikis `[R]` (CGW : `req-quest`, et « unlocks : The Dusk Vigil » sur la page de la quête ; Gamer Escape : « Unlock Quest »).

Description officielle de la mission `[O]` (Lodestone FR, même texte dans XIVAPI) : une ancienne forteresse qui protégeait Ishgard, très endommagée par le Fléau, abandonnée à la neige et au froid des Hautes terres du Coerthas occidental, devenue le repaire de créatures dangereuses ; Wealdtheow demande d'y récupérer un joyau.

Carte `[O]` (XIVAPI Map 243) : `r2d1/00`, une seule carte, SizeFactor 200, sans décalage. Une coordonnée du jeu *c* tombe à (c − 1) × 200 / 100 / 41 × 100 % de l'image, la formule de `tools/cartes.py`.

Repères `[O]` (XIVAPI MapMarker 188, sept lignes ; position en pixels sur 2048, puis en % de l'image) :

| Lieu | Pixels | % |
|---|---|---|
| Cour d'enceinte extérieure | 836, 1096 | 40.8, 53.5 |
| Caserne des chevaliers | 1300, 1070 | 63.5, 52.2 |
| Intérieur du bastion | 1212, 680 | 59.2, 33.2 |
| Remparts du bastion | 1313, 395 | 64.1, 19.3 |
| Square de la revue | 1024, 1024 | 50.0, 50.0 |
| Salle de commandement | 1412, 780 | 68.9, 38.1 |
| Chapelle Saint-Guenriol | 888, 248 | 43.4, 12.1 |

Les quatre premiers sont des étiquettes de quartier (sans icône), posées à côté du tracé ; les trois derniers portent une icône (60442) et tombent chacun dans une salle : le carré au bout de la grotte, le grand carré de l'est, le rond du nord.

## crepuscule-normal

Le Vigile du Crépuscule, mission 36 : niveau 51, synchronisé au 52, niveau d'objet moyen 100, 4 joueurs `[O]` (XIVAPI ; Lodestone : « 1 à 4 joueurs (1 tank, 1 soigneur, 2 DPS) », « Niveau 51 », « Synchronisation au niveau 52 », « Niv. objet moyen : 100 ou plus », « Temps limite : 90 minutes »).

- Donjon de Heavensward `[O]` (notes de 7.5, rubrique « Heavensward » ; CGW : « Dungeons (Heavensward) », patch 3.0). GameSkinny : le premier nouveau donjon de l'extension `[R]` ; c'est celui de plus bas niveau de la liste des donjons de Heavensward (51) `[O]`.
- Donjon optionnel, hors épopée `[V]` (la quête est du genre « Coerthas », quête annexe `[O]` ; CGW : « Sidequests »). La quête demande toutefois d'avoir terminé une quête d'épopée de niveau 51, « Du sang sur les planches » `[O]`.
- Déblocage : quête « L'ombre du crépuscule » (*For All the Nights to Come*), Wealdtheow, Hautes terres du Coerthas occidental `[V]` (CGW, Gamer Escape ; description officielle). Wealdtheow est en 16.9, 22.8 `[R]` (CGW) ; la page du site prend ses coordonnées dans les données du jeu.
- Entrée dans les Hautes terres du Coerthas occidental, 20, 7 `[R]` (CGW, infobox).
- Renforts (*Duty Support*) possibles depuis le patch 7.5 `[O]` (notes officielles : « Des missions ont été ajoutées au système de renforts. Heavensward : Le Vigile du Crépuscule » ; XIVAPI : ligne 237 de DawnContent pour la mission 36). CGW donne les quatre PNJ (maraudeur, élémentaliste, occultiste, maître d'hast) `[R]`.
- Mission aléatoire « gain de niveaux » `[O]` (XIVAPI `LevelingRoulette`) ; CGW : `roulette = leveling`.
- Trois boss, dans l'ordre : l'olifant (*Towering Oliphant*), Yuhelmeric Brillelame (*Ser Yuhelmeric*), Opinicus `[V]` (objectifs du jeu, Lodestone, CGW, Gamer Escape, GameSkinny).

Ce que le patch 7.5 a changé :

- Officiel `[O]` (notes de 7.5) : « Le déroulement du combat contre l'olifant a été ajusté », de même contre Yuhelmeric Brillelame et contre Opinicus. Les notes ne disent pas en quoi, et ne parlent ni du terrain ni des monstres en chemin.
- Détail, CGW seul `[R]` (section « History » : « minor changes were made to the bosses with the implementation of Duty Support ») :
  - olifant : Fouetté de trompe est désormais un gros coup annoncé sur le tank (« a telegraphed tankbuster ») ; il revient au centre avant Trompette préhistorique ;
  - Yuhelmeric : Éclate-crâne est désormais un gros coup annoncé sur le tank ;
  - Opinicus : Serres dorées s'annonce ; Chute libre affiche un marqueur d'écartement (« Spread AoE telegraph ») ; le boss revient au centre pour Chute libre et Geôle tournoyante ; Vents d'hiver est désormais la seule attaque qui détruit les tas de gravats.
- En conséquence, ce que Gamer Escape et GameSkinny disent de Fouetté de trompe, d'Éclate-crâne et de Serres dorées (attaque « frontale », peut-être en cône) et des gravats détruits par Vent alpin et Chute libre décrit l'ancienne version : non repris.

Parcours :

- Objectifs du jeu, dans l'ordre `[O]` : franchir la cour d'enceinte extérieure, vaincre l'olifant, franchir la caserne des chevaliers, vaincre Yuhelmeric Brillelame, franchir le bastion, puis (CGW, Gamer Escape `[R]`) vaincre Opinicus.
- La carte montre un seul chemin, sans embranchement autre que de petites salles sur le côté `[O]` (lecture de l'image) : une grotte sinueuse au sud-ouest (étiquette « Cour d'enceinte extérieure »), une salle carrée (« Square de la revue »), un couloir bordé de six petites cellules (« Caserne des chevaliers »), une grande salle carrée (« Salle de commandement »), puis une suite de salles et de couloirs (« Intérieur du bastion », « Remparts du bastion ») jusqu'à une salle ronde (« Chapelle Saint-Guenriol »).
- Aucun guide lu ne décrit le parcours. FFXIV Guild (2015) : pas de monstre ni de mécanisme notable en chemin `[R]`. GameSkinny (2015) : les ennemis y frappent plus fort qu'on ne s'y attend `[R]`.
- Quatre coffres `[V]` pour leur nombre (Lodestone, CGW, Gamer Escape) ; coordonnées `[R]` (CGW et Gamer Escape, mêmes valeurs) : 13.8, 11.1 ; 15.8, 10.3 ; 12.7, 5.8 ; 10.3, 5.6. Soit, sur l'image : 62.4 %, 49.3 % (une cellule au sud du couloir de la caserne) ; 72.2 %, 45.4 % (petite salle à l'est du couloir qui monte vers la Salle de commandement) ; 57.1 %, 23.4 % (bout ouest du long couloir du nord) ; 45.4 %, 22.4 % (dernier couloir avant la chapelle).
- Tracé (lecture de la carte, aucun guide ne le décrit) `[?]` : le point de départ n'est situé par aucune source ; la fiche le place au fond de la grotte, au sud-ouest (35.6 %, 74.0 %), seul bout du chemin opposé à la salle ronde. Le reste suit le seul chemin que montre la carte.
- Salles des boss :
  - olifant : 11, 11 `[R]` (CGW, page du boss), soit 48.8 %, 48.8 % : dans la salle carrée, où tombe le repère « Square de la revue » (50.0 %, 50.0 %) `[O]`. La salle va de 48 à 52 % en largeur et en hauteur.
  - Yuhelmeric Brillelame : aucune coordonnée. La fiche le place dans la grande salle où tombe le repère « Salle de commandement » (un carré : centre 68.8 %, 38.3 % ; de 66.8 à 70.8 % et de 36.3 à 40.3 %) : c'est la première grande salle après la caserne (objectifs « Franchir la caserne des chevaliers », puis « Vaincre Yuhelmeric Brillelame ») `[?]`.
  - Opinicus : aucune coordonnée. La fiche le place dans la salle ronde du bout du chemin, où tombe le repère « Chapelle Saint-Guenriol » (centre 43.3 %, 12.2 %, rayon 1.8 %) : c'est la dernière salle, et les guides parlent du centre de la salle et d'une arène qui rappelle celle de Garuda `[?]`.

Olifant (*Towering Oliphant*), d'après 7.5 :

- Fouetté de trompe (*Trunk Tawse*) : gros coup annoncé sur le tank `[R]` (CGW : « Telegraphed physical tankbuster »). XIVAPI : une cible, 5 s de préparation `[O]`. Avant 7.5, Gamer Escape et GameSkinny : attaque frontale de dégâts moyens.
- Ruade (*Rear*) : cercle autour du boss, à éviter `[V]` (CGW, Gamer Escape, GameSkinny ; XIVAPI : rayon 6, 4 s).
- Trompette préhistorique (*Prehistoric Trumpet*) : dégâts sur tout le groupe `[V]` (CGW : « Party-wide magical damage » ; Gamer Escape, GameSkinny : « Room-wide AoE » ; XIVAPI : portée 60). Inévitable : déduction de « room-wide ». Le boss revient au centre avant `[R]` (CGW, « History »).
- L'enchaînement `[V]` pour l'essentiel (CGW, Gamer Escape, GameSkinny) :
  - Âge de pierre (*Rock of Ages*) vise un joueur au hasard, marqué d'une cible, et lui donne Au tapis (*Down for the Count*) : il ne peut ni bouger ni agir `[V]`.
  - Inspiration laineuse (*Wooly Inspiration*) : cône tourné vers ce joueur ; il attire les joueurs pris dedans vers le boss, les étourdit, puis les projette `[V]`. GameSkinny : peu de dégâts, ne vise jamais le tank `[R]`.
  - Âge de pierre est un cercle de rayon 5 dans XIVAPI `[O]` : qu'il touche aussi les voisins du joueur visé n'est dit par aucun guide `[?]`, à vérifier en jeu.
  - Puis un second Âge de pierre sur un joueur au hasard (aucune source ne dit que c'est un autre joueur ; Gamer Escape : on peut être immobilisé plusieurs fois de suite), suivi de Charge pachydermique (*Rout*) : une ligne droite vers ce joueur, gros dégâts `[V]`. Les dégâts se partagent entre ceux qui sont dans la ligne `[V]` (CGW : « actually a stack - one of the party can stand between the Oliphaunt and the targeted player to share the damage » ; Gamer Escape : « Damage can be shared with players inside the AoE »). Un lecteur de FFXIV Guild (2015) : le tank peut encaisser la charge à la fin de l'enchaînement `[R]`.
  - FFXIV Guild : s'écarter du joueur visé (« Isolate targeted guy ») `[R]`. Gamer Escape : le soigneur garde des soins prêts pour le joueur immobilisé, qui peut l'être plusieurs fois de suite `[R]`. GameSkinny : soigner vite le joueur visé par la charge s'il a peu de vie `[R]`.

Yuhelmeric Brillelame (*Ser Yuhelmeric*), d'après 7.5 :

- Éclate-crâne (*Skullsplinter*) : gros coup annoncé sur le tank `[R]` (CGW). XIVAPI, ligne neuve 46872 : une cible, 5 s `[O]`. Avant 7.5 : attaque frontale de dégâts moyens (Gamer Escape, GameSkinny).
- Tumulus : cercle autour du boss `[V]` (CGW, Gamer Escape, GameSkinny ; XIVAPI : rayon 6, 5 s).
- Aspiration cérébrale (*Brain Drain*) : dégâts sur tout le groupe, et des ennemis se relèvent `[V]` (CGW : « Party-wide magical damage that also summons adds » ; Gamer Escape : « Room-wide AoE that revives adds » ; GameSkinny : « revives random bodies on the ground »).
- Les ennemis relevés, CGW seul `[R]` : la première fois, deux chevaliers gelés (*Frozen Knight*, armes rouges, au corps à corps) ; la deuxième, deux chirurgiens gelés (*Frozen Chirurgeon*, armes bleues, lanceurs de sorts) ; la troisième, deux de chaque. Les chevaliers lancent Rictus, un cercle autour d'eux : si le boss le touche, il gagne Bonus de dégâts (*Damage Up*), qui se cumule. Les chirurgiens lancent Vent inerte (*Lifeless Wind*), un cercle autour d'eux : si le boss le touche, il gagne Hâte (*Haste*), qui se cumule. XIVAPI : Rictus et Vent inerte, cercles de rayon 10, 5 s `[O]`. Autres attaques des renforts (cônes et cercles à éviter) : CGW `[R]`, non détaillées dans la fiche.
- Nombre de vagues : le CGW en décrit trois sans dire qu'il n'y en a pas d'autre ; FFXIV Guild : « Kill them all, again. Twice. » `[R]`.
- Conseil `[V]` : tuer vite ces ennemis et tenir le boss loin d'eux (CGW : « Keep the boss away from the adds and kill them quickly, as they can give the boss buffs at close range » ; Gamer Escape : « kill the adds ASAP, but keep them away from the boss »). La raison diffère : pour Gamer Escape (avant 7.5), le boss gagne un bonus de dégâts à leur mort ; pour CGW, par leurs cercles. La fiche suit CGW pour la raison `[R]`.
- Spirale de la mort (*Death Spiral*) : grand anneau, le centre près du boss est sûr `[V]` (CGW : « Large donut-shaped AoE » ; Gamer Escape : « Room-wide doughnut AoE » ; GameSkinny : « a safe zone centered on the boss » ; XIVAPI, ligne neuve 46868 : anneau, 6 s). Souvent juste après l'appel des renforts `[R]` (CGW).
- Taillade infernale (*Hell Slash*) : repousse `[V]` (CGW : « strong knockback » ; Gamer Escape, GameSkinny : « knockback », dégâts moyens), souvent suivie de Spirale de la mort `[R]` (CGW). Revenir près du boss après avoir été repoussé : déduction de ces deux faits.
- GameSkinny : le boss aurait lancé Vent inerte vers la moitié de sa vie ; Gamer Escape le range parmi ses attaques (« Roomwide AoE »). CGW l'attribue aux chirurgiens `[?]`. La fiche suit CGW.

Opinicus, d'après 7.5 :

- La salle : des tas de gravats (« crumbled piles of masonry ») sont répartis dans la salle au début ; ils servent d'abri, comme les piliers contre Garuda `[V]` (CGW, GameSkinny, Gamer Escape ; FFXIV Guild : « Hide behind rocks »). De nouveaux tas tombent du plafond, dans de petits cercles annoncés au sol, qui blessent `[V]` (CGW ; Gamer Escape : « Being hit by falling rubble also leads to damage » ; GameSkinny ; XIVAPI : Éboulement, cercle de rayon 2, 2,5 s).
- Quelle attaque détruit les gravats : l'introduction du CGW dit « any of the boss's attacks », sa section « History » dit que depuis 7.5 seul Vents d'hiver les détruit : contradiction interne `[?]`. Avant 7.5, Gamer Escape : Vent alpin et Chute libre les détruisent. La fiche suit la section « History », plus récente, et le dit.
- Serres dorées (*Golden Talons*) : gros coup annoncé sur le tank `[R]` (CGW). XIVAPI : une cible, 5 s `[O]`.
- Vent alpin (*Alpine Draft*) : ligne droite annoncée, vers un joueur au hasard `[V]` (CGW ; Gamer Escape, GameSkinny : « Straight line AoE » ; XIVAPI : ligne large de 5, 2,5 s).
- Chute libre (*Freefall*) : il se tourne vers un joueur et saute sur lui, dans un grand cercle annoncé `[V]` (CGW ; Gamer Escape : « Targeted AoE attack » ; XIVAPI : cercle de rayon 8, 5 s). Depuis 7.5, un marqueur d'écartement l'annonce `[R]` (CGW, « History ») : s'écarter des autres, déduction de « Spread ».
- Geôle tournoyante (*Whirling Gaol*) : tout le bord de la salle pousse vers le centre ; s'abriter derrière un tas de gravats empêche d'être entraîné `[V]` (CGW, Gamer Escape, GameSkinny, FFXIV Guild). Au centre : Attache (*Fetters*), des dégâts et un cumul de Résistance au vent réduite (*Wind Resistance Down*) `[V]` (CGW ; Gamer Escape : dégâts et « wind resistance down » ; GameSkinny : immobilisé, projeté en l'air, puis l'affaiblissement).
- Vents d'hiver (*Winds of Winter*) : touche toute la salle, dégâts moyens, et donne un cumul de Résistance au vent réduite ; on l'évite en plaçant un tas de gravats entre soi et le boss `[V]` (CGW : « Avoid by standing so there is a pile of rubble between you and the boss » ; Gamer Escape : « To avoid debuff, stand behind rubble » ; GameSkinny le suppose). L'attaque détruit tous les tas, et de nouveaux tombent `[R]` (CGW).
- GameSkinny : le vrai danger du combat est le cumul de Résistance au vent réduite (un joueur de son groupe en est mort après avoir subi chaque Geôle tournoyante) `[R]`.
- Conseils généraux de la fiche, qui ne sont tirés d'aucun guide : « utilisez une action défensive » (tank, sur les trois gros coups annoncés) ; « à condition d'avoir assez de vie » (DPS qui partage la charge de l'olifant) ; « si c'est vous qui êtes marqué, c'est à un autre de s'y placer » (tank) ; « dès que l'un d'eux prépare un cercle, emmenez Yuhelmeric plus loin » (façon d'appliquer le conseil du CGW) ; « sortez de toute zone qui s'annonce au sol » contre Yuhelmeric (prudence, parce que le bloc d'actions neuf contient deux attaques qu'aucun guide ne décrit).
- Le cercle au centre pendant Geôle tournoyante est « gris » d'après GameSkinny seul (2015) `[R]` : la fiche ne reprend pas la couleur.
