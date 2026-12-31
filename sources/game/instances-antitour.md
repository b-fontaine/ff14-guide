# Sources — fiche d'instance : L'Antitour

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon a été retouché au patch 6.3 : Renforts ajoutés, déroulement des combats contre Ziggy et Calcabrina ajusté (c'est le mot des notes officielles ; elles ne disent pas l'ampleur du changement). Le combat contre Zuro Roggo n'y est pas cité. Les trois guides tiers lus décrivent la version d'après 6.3. Aucun n'a été revérifié au patch 7.58.
Ce fichier ne raconte ni l'intrigue ni les scènes, et la fiche non plus. La description officielle de la mission, les sections « Lore » et « Dialogue » du Console Games Wiki, sa page de la quête et les répliques des données du jeu (InstanceContentTextData 9803 et 9804) racontent l'histoire ou le lieu : lus, non repris.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/effe38bb429b553455582b9091a34d22bce2af9a/ | 2026-12-31 | 6.3 | Officiel : Renforts ajoutés, combats de Ziggy et de Calcabrina ajustés |
| Lodestone FR — index des notes de mise à jour | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | toutes | Les 136 pages liées ont été cherchées pour « Antitour » : sept le citent (3.2, 3.26, 3.3, 3.4, 3.5, 6.1, 6.3) ; seule celle de 6.3 touche au déroulé des combats |
| Lodestone FR — notes 3.2, 3.26, 3.3, 3.4, 3.5, 6.1 | `…/topics/detail/c943d037…`, `…/81c5c7d8…`, `…/3b69361e…`, `…/90aa009c…`, `…/90b258ad…`, `…/eb8d77e9…` | 2026-12-31 | 3.2 à 6.1 | Ajout du donjon (3.2), précision requise abaissée (3.26), missions aléatoires et récompenses (3.3 à 3.5), mode exploration (6.1) |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/36e172ff46c/ | 2026-12-31 | page actuelle | Composition, niveau, niveau d'objet, durée, noms des boss, coordonnées des coffres |
| CGW — The Antitower | https://ffxiv.consolegameswiki.com/wiki/The_Antitower (lu en texte brut, `action=raw`) | 2026-12-31 | page actuelle ; vidéo liée « Updated for 6.3 » | Infobox (quête, entrée, Renforts), objectifs, ennemis, attaques des trois boss, coffres |
| CGW — pages liées | `…/The_Word_of_the_Mother`, `…/Matoya's_Cave_(Zone)`, `…/Zuro_Roggo`, `…/Ziggy`, `…/Calcabrina` (`action=raw`) | 2026-12-31 | 3.2 (infobox) | Quête (donneur, lieu, « unlocks = dg The Antitower ») ; accès à la caverne ; les pages des boss ne donnent ni coordonnées ni attaques |
| Thonky — The Antitower, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-antitower | 2026-12-31 | « Page last updated January 15, 2023 » (après 6.3) | Attaques des trois boss |
| TheGamer — The Antitower Dungeon Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-heavensward-the-antitower-dungeon-guide-walkthrough/ | 2026-12-31 | mis à jour le 13 janvier 2023 pour 6.3 (« newest info on the Ziggy and Calcabrina fights ») | Déroulé en trois parties, attaques des trois boss |
| Forum officiel (joueurs) — AntiTower Boss Notes | https://forum.square-enix.com/ffxiv/showthread.php?p=3584093 | 2026-12-31 | 3.2 (23 et 24 février 2016) | Antérieur à 6.3 : ne sert que pour Zuro Roggo, dont le combat n'a pas été annoncé comme modifié |
| FFXIV Pocket Guide (Akurosia) | https://ffxivguide.akurosia.org/hw/the-antitower.html | 2026-12-31 | non daté | Relevé de combat : numéros des actions observées par boss |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, TerritoryType, Map, MapMarker, PlaceName, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, objectifs, Renforts, formes et durées des attaques, cartes, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/d2d5/01 (puis 02 et 03) | 2026-12-31 | même version | Les trois cartes du donjon, 2048 × 2048 |

Illisibles ou absents : Icy Veins et Gamer Escape (403), ffxiv.guide (404), Game8 (404). La vidéo liée par le Console Games Wiki n'a pas été regardée. ffxivinfo.com ouvert mais non dépouillé ; Nova Crystallis (2016) ne décrit pas les combats.

Indépendance : le Console Games Wiki (CGW), Thonky et TheGamer ont des textes différents, avec des détails propres à chacun. Leur accord vaut recoupement.

## antitour-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Antitower | L'Antitour | ContentFinderCondition 141 ; PlaceName 2088 |
| The Word of the Mother | La voix de la planète | Quest 67768 |
| The Rising Stones | Refuge des roches | PlaceName 481 |
| Matoya's Cave | Caverne de Matoya | PlaceName 2036 |
| The Dravanian Hinterlands | Arrière-pays dravanien | PlaceName 2001 |
| Clear the Manifest | Franchir le Manifeste | InstanceContentTextData 9800 (objectif 1) |
| Clear Where Hearts Leap | Franchir Où-les-cœurs-bondissent | InstanceContentTextData 9801 (objectif 2) |
| Clear Where All Witness | Franchir Où-tous-sont-témoins | InstanceContentTextData 9802 (objectif 3) |
| Zuro Roggo | Zuro Roggo le Ténor | BNpcName 4805 |
| poroggo choirtoad | poroggo choriste | BNpcName 4806 |
| Ziggy | Ziggy | BNpcName 4808 |
| stardust | poussière d'étoile | BNpcName 4810 |
| Calca / Brina | Calca / Brina | BNpcName 4811, 4812 |
| Calcabrina | Calcabrina | BNpcName 4813 |
| Water Bomb | Bombe à eau | Action 5538 (cercle de rayon 6, 3 s) |
| Toy Hammer | Jouet marteau | Action 5539 (une cible, 3 s) |
| Odious Croak | Chœur de casseroles | Action 5540 (cône de rayon 11, immédiat) |
| Frog Song | Chant batracien | Action 5541 (cercle de rayon 40, immédiat) |
| Discordant Harmony | Harmonie dissonante | Action 5543 (cercle de rayon 6, immédiat, sans dessin au sol) |
| Jittering Glare | Lumière ardente | Action 5545 et 31832 (cône de rayon 40, 3 s ; dessin au sol `gl_fan030` : 30°) |
| Jittering Jounce | Vague ardente | Action 31833 (6 s), 31834 (4 s, sans nom français), 31840 (ligne de largeur 6, immédiat) |
| Gyrating Glare | Lumière tournoyante | Action 31835 (cercle de rayon 40, 5 s) |
| Jittering Jab | Coup ardent | Action 31837 (une cible, 5 s) |
| Mystic Light | Lumière mystique | Action 31838 (cercle de rayon 12, 6 s) |
| Deep Fracture | Fracture profonde | Action 31839 (cercle de rayon 11, 4 s) |
| Heat Gaze | Regard de chaleur | Action 5551 (Calca : cône de rayon 19, 3 s, `gl_fan060` : 60°) et 5552 (Brina : rayon 10, 3 s, dessin en anneau `gl_sircle_1005` : de 5 à 10) |
| Knockout | Coup de grosse tête | Action 5556 (une cible, 4 s) |
| Brace / Breach | Protection / Entame | Action 5557 (3 s) / 5558 (une cible, immédiat) |
| Terrifying Glance | Yeux terrifiants | Action 5559 (cône de rayon 40, immédiat, sans dessin au sol) |
| Slapstick | Férule | Action 5560 (cercle de rayon 40, immédiat) |
| Dollhouse | Maison de poupée | Action 5561 (3 s) |
| Esuna | Guérison | Action 7568 (action de rôle) |
| Limit Break | Transcendance | `.kb/game/glossaire/lexique/combat-et-roles.md` |
| Concussion | Commotion cérébrale | Status 997 et 3513 : empêche d'agir, augmente les dégâts subis ; peut être retirée (`CanDispel`) |
| Toad | Crapaud | Status 439 : empêche toute action |
| Damage Down | Malus de dégâts | Status 696 |
| Confused | Confusion | Status 11 : fait attaquer les alliés ; ne peut pas être retirée (`CanDispel` faux) |
| Bleeding | Saignement | Status 642 |
| Directional Parry | Parade directionnelle | Status 680 |

Noms des boss : les trois objectifs nomment des salles, pas des boss, et ne masquent aucun nom (pas de « Vaincre ??? ») `[O]`. La page officielle de la mission liste en clair « Zuro Roggo le Ténor », « Ziggy » et « Calcabrina, Brina, Calca », et les notes officielles de 6.3 citent Ziggy et Calcabrina `[O]`. Aucun n'est un personnage de l'intrigue. La fiche les nomme donc, comme celle de Sohm Al (brutal) dans le même cas (la fiche en brouillon de la Grande bibliothèque de Gubal, sur sa branche, fait le même choix pour le brutal).

Rattachement des actions aux boss : le relevé d'Akurosia attribue à Zuro Roggo 5537 à 5542, à Ziggy 5544 à 5547, 31831 à 31833, 31835 à 31837 et 31840, à Calcabrina 5555 à 5561, aux Calca et Brina 5551 et 5552, aux poussières d'étoile 5549, 5550, 31838 et 31839 `[R]`. Pour Ziggy, deux séries existent : l'ancienne (Lumière mystique : rayon 7, 20 s) et la nouvelle (31831 à 31840 : rayon 12, 6 s) ; les guides d'après 6.3 correspondent à la nouvelle (Coup ardent n'existe que là) — interprétation. Les actions de Calcabrina gardent leurs lignes d'origine : les données ne disent pas ce que 6.3 y a changé. Une action sans nom, 32370 (cône de rayon 40, 4 s), est relevée chez Zuro Roggo ; aucun guide n'en parle `[?]` : non reprise.

Une seule mission porte ce nom : la recherche de « Antitower » ne rend que la ligne 141 `[O]`. Il n'existe pas d'autre difficulté. La mission pointe sur le territoire 1111 (`d2d5_re`).

Cartes `[O]` : trois cartes, SizeFactor 200. Repères nommés (MapMarker 212 à 214), en % de l'image ; ce sont les positions des étiquettes, pas les centres des salles :

- `d2d5/01`, Plérôme : Manifeste (14.3, 25.4) ; passage marqué « Étages inférieurs » (14.3, 22.6).
- `d2d5/02`, Étages inférieurs : Où-les-cœurs-bondissent (68.1, 63.5) ; passage marqué « Étages supérieurs » (72.6, 63.4).
- `d2d5/03`, Étages supérieurs : Où-les-esprits-travaillent-dur (74.5, 42.1), Où-les-âmes-se-reposent (78.6, 36.4), Où-tous-sont-témoins (72.5, 32.4).

## antitour-normal

L'Antitour, mission 141 : niveau 60, synchronisé au niveau 60, niveau d'objet moyen 180, 4 joueurs (1 tank, 1 soigneur, 2 DPS), limite de 90 minutes `[O]` (XIVAPI ; Lodestone). Pas de niveau d'objet synchronisé dans les données `[O]`.

- Donjon de l'épopée des suites de Heavensward (patch 3.2) `[V]` (genre de la quête : « Guerre du chant des dragons - Épilogue » ; CGW : « type = main scenario », « patch = 3.2 » ; Thonky : « level 60 Main Scenario Quest » ; notes 3.2).
- Déblocage : quête « La voix de la planète » (*The Word of the Mother*, Quest 67768), niveau 60 `[V]` (CGW, Thonky, TheGamer). Donnée au Refuge des roches (*The Rising Stones*) `[V]` (données du jeu ; CGW arrondit à 6, 5, TheGamer donne 6.0, 6.0). La page du site prend le PNJ et les coordonnées dans les données du jeu.
- Entrée : Caverne de Matoya (*Matoya's Cave*), vers 6.8, 6.4 `[R]` (CGW). On entre dans la caverne depuis l'Arrière-pays dravanien, vers 12.8, 37.1 ; elle n'a pas d'éthérite `[R]` (CGW).
- Renforts (*Duty Support*) possibles depuis le patch 6.3 `[O]` (notes officielles ; XIVAPI, DawnContent 220 pointe sur la mission 141). Les PNJ sont des personnages de l'histoire : non repris.
- Trois boss, dans l'ordre : Zuro Roggo, Ziggy, Calcabrina `[V]` (Lodestone, CGW, Thonky, TheGamer).

Ce que le patch 6.3 a changé `[O]` (notes officielles) : « Le déroulement du combat contre Ziggy a été ajusté. » et « Le déroulement du combat contre Calcabrina a été ajusté. » Rien sur Zuro Roggo.

Parcours (TheGamer seul, `[R]`) :

- Première partie : battre chaque groupe d'ennemis, puis activer le tremplin (« jump pad ») pour passer à la zone suivante ; un seul groupe à la fois.
- Deuxième partie, après le premier boss : des portes au bord du chemin laissent sortir de petits ennemis de feu, à prendre vite en charge.
- Troisième partie : des ennemis tombent du plafond ; les rassembler avec les autres et les battre avec des attaques de zone.
- Tracé `[?]` : aucune source ne décrit le chemin. Sur la première carte, quatre plateformes s'alignent du sud au nord et le Manifeste, que nomme le premier objectif, est la seule grande salle ronde, tout au nord : la fiche suppose donc un départ au sud. Le passage vers la carte suivante est au nord du Manifeste, ce qui appuie ce sens ; de même, celui de la carte 02 est à l'est de la salle de Ziggy. Les ronds au bout des plateformes correspondent sans doute aux tremplins (interprétation).
- Coffres, en coordonnées de jeu (`[O]` : Lodestone, les quatre ; CGW donne les mêmes) : 15.0, 15.8 et 14.2, 14.6 tombent dans deux ronds de la carte 02, 16.4, 9.9 et 16.8, 8.2 dans les deux salles carrées de la carte 03, par calcul (X % = (X − 1) / 20,5 × 100). Leur ordre confirme le sens de parcours des cartes 02 et 03.

Salles des boss `[?]`, à confirmer en jeu : aucune source ne donne de coordonnées. Chaque objectif nomme une salle, et chaque salle nommée est la seule grande salle ronde de sa carte. Rayon de chacune ≈ 2,0 % de l'image (≈ 20 unités) :

- Zuro Roggo : le Manifeste, `d2d5/01`, centre vers 14.3, 25.6.
- Ziggy : Où-les-cœurs-bondissent, `d2d5/02`, centre vers 68.1, 63.4.
- Calcabrina : Où-tous-sont-témoins, `d2d5/03`, centre vers 72.6, 32.2.

Zuro Roggo (combat non cité par les notes de 6.3) :

- Bombe à eau (*Water Bomb*) : cercles au sol `[V]` (CGW : deux joueurs visés ; Thonky ; TheGamer : endroits au hasard ; données : rayon 6).
- Bulles, Harmonie dissonante (*Discordant Harmony*) : elles explosent après un délai, sans dessin au sol, avec des dégâts et un malus de dégâts `[V]` (CGW et forum 2016 : deux bulles, sans dessin au sol ; Thonky ; TheGamer, qui donne le nom ; données : rayon 6).
- Chœur de casseroles (*Odious Croak*) : cône continu devant lui `[V]` (CGW : sans dessin au sol ; Thonky ; TheGamer ; données : rayon 11). Dure une dizaine de secondes `[R]` (TheGamer). Aucune source ne donne l'ouverture.
- Jouet marteau (*Toy Hammer*) : gros coup sur le tank, qui l'assomme 10 s ; Guérison (*Esuna*) le libère `[V]` (CGW, TheGamer ; données : retirable). Akurosia relève 12 s. CGW dit le coup sans annonce (« untelegraphed ») alors que les données lui donnent 3 s d'incantation : écart non tranché. Le boss enchaîne avec Chœur de casseroles sur le tank `[R]` (TheGamer ; dans le même sens, le message de forum de 2016 parle de dégâts continus jusqu'à la fin de l'effet). Ce message croyait l'effet non retirable : contredit par CGW, TheGamer et les données.
- Chant batracien (*Frog Song*) : deux joueurs changés en crapauds, incapables d'agir ; dégâts continus sur le groupe ; tuer les deux poroggos choristes arrête tout `[V]` (CGW, Thonky, TheGamer). Les joueurs changés sont le soigneur et un DPS `[R]` (CGW seul). Des cercles visent les crapauds sans arrêt `[V]` (TheGamer ; forum 2016 ; CGW : Bombe à eau en continu). S'arrête aussi si l'effet expire `[R]` (CGW).

Ziggy (combat ajusté en 6.3) :

- Lumière tournoyante (*Gyrating Glare*) : dégâts sur tout le groupe `[V]` (CGW, Thonky, TheGamer).
- Coup ardent (*Jittering Jab*) : gros coup sur le tank `[V]` (CGW, Thonky, TheGamer ; données : une cible, 5 s).
- Poussières d'étoile (*Stardust*) et Lumière mystique (*Mystic Light*) : quatre roches qu'on ne peut pas attaquer, chacune avec un cercle autour d'elle `[V]` (CGW et TheGamer pour le nombre, Thonky ; données : rayon 12). Quatre petites places sûres contre le mur `[R]` (CGW). Les roches restent ensuite dans la salle `[V]` (CGW, TheGamer).
- Lumière ardente (*Jittering Glare*) : cône étroit vers un joueur au hasard `[V]` (CGW, Thonky, TheGamer ; données : 30°).
- Vague ardente (*Jittering Jounce*) : lien vers un joueur, qui se met derrière une roche `[V]` (CGW, Thonky, TheGamer). Peut se répéter `[R]` (CGW : « one or more times »).
- Fracture profonde (*Deep Fracture*) : la roche touchée explose en grand cercle `[V]` (CGW, Thonky, TheGamer ; données : rayon 11, 4 s). Désaccord sur le déclencheur : la roche touchée explose (CGW, TheGamer), ou explose quand Ziggy lance Lumière tournoyante (Thonky) ; TheGamer dit aussi que Lumière tournoyante fait exploser les roches restantes. La consigne est la même : s'éloigner des roches.

Calcabrina (combat ajusté en 6.3) :

- Six poupées d'abord, trois Calca et trois Brina ; quand elles sont vaincues, elles se réunissent en une grande `[V]` (CGW, Thonky, TheGamer). Calca : cône devant elle ; Brina : anneau autour d'elle `[V]` (Thonky, TheGamer ; données). Brina rouges, Calca bleues `[R]` (Thonky). Elles changent de place `[R]` (TheGamer). Rester contre une Brina met à l'abri de son anneau : déduit du dessin au sol des données (interprétation). Transcendance d'un DPS à distance quand elles sont groupées `[R]` (Thonky).
- Yeux terrifiants (*Terrifying Glance*) : œil rouge sur un joueur, puis large cône vers lui ; tourner le dos au boss évite Confusion, même dans le cône `[V]` (CGW, Thonky, TheGamer). Confusion : on frappe ses alliés, 10 s `[V]` (Thonky pour l'effet, TheGamer et Akurosia pour la durée).
- Coup de grosse tête (*Knockout*) : gros coup sur le tank `[V]` (CGW, Thonky, TheGamer ; données).
- Protection (*Brace*) : trois côtés protégés, un côté ouvert ; frapper un côté protégé blesse et repousse, Entame (*Breach*) `[V]` (CGW et TheGamer ; Thonky pour les dégâts). Boucliers violets `[R]` (CGW). Le côté ouvert est le devant `[R]` (TheGamer) ; CGW et Thonky disent seulement de chercher le côté libre.
- Maison de poupée (*Dollhouse*) : deux joueurs changés en poupées, une Calca et une Brina, qui bougent au hasard ; Férule (*Slapstick*) blesse tout le groupe en continu ; tuer les poupées délivre les joueurs `[V]` (CGW, Thonky, TheGamer). Elles lancent cônes et anneaux `[V]` (CGW, Thonky). Saignement sur les joueurs changés `[R]` (CGW). Délivrer le soigneur en premier `[R]` (TheGamer).

Consignes par rôle : les guides distinguent peu les rôles. « Utilisez une action de protection », « soignez aussitôt », « prenez-la sur vous » et « évitez de la faire pivoter » expliquent les mots « tankbuster », « party-wide damage » et le côté ouvert ; ce sont des conseils de la fiche, pas des citations.

Limites :

- Aucune source ne donne l'ordre exact ni la fréquence des attaques. « Plusieurs fois dans le combat » vient de TheGamer, qui dit que chaque boss répète ses attaques.
- Les schémas sont indicatifs : la taille des zones suit les données du jeu (1 unité ≈ 1,22 % d'un recadrage de côté 8), mais leur place, leur nombre et leur orientation ne viennent d'aucune source, sauf mention. L'ouverture des cônes de Chœur de casseroles et de Yeux terrifiants est inconnue.
