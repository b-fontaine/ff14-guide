# Sources — fiche d'instance : La Chrysalide

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le défi date du patch 2.5 (janvier 2015) et aucune note officielle de patch ne le retouche depuis (voir `chrysalide-refonte`). Les stratégies lues datent de 2015 ou ne sont pas datées : aucune ne dit avoir été revérifiée au patch 7.58. Leurs conseils datés (actions de joueur précises à lancer avant le portail, comme *Sacred Soil* ou *Hallowed Ground*, chiffres de dégâts de l'époque) ne sont pas repris dans la fiche.

Règle « pas de spoiler » : ce fichier et la fiche nomment l'adversaire et ses attaques, rien de l'intrigue (voir `chrysalide-spoiler`). Les pages lues racontent les scènes et citent des dialogues ; la description officielle de la mission résume ce qui la précède : rien n'en est repris ici ni dans la fiche.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — The Chrysalis | https://ffxiv.consolegameswiki.com/wiki/The_Chrysalis (lu en texte brut, `action=raw`) | 2026-12-31 | 2.5 (infobox) ; le chapeau cite le patch 6.2, la page a donc été revue depuis | Infobox, quête requise, déroulé en quatre phases avec seuils de vie |
| CGW — An Uninvited Ascian | https://ffxiv.consolegameswiki.com/wiki/An_Uninvited_Ascian (`action=raw`) | 2026-12-31 | 2.5 (infobox) | La quête ouvre le défi ; PNJ, lieu, quêtes précédente et suivante. Le journal de quête raconte l'intrigue : non repris |
| CGW — Nabriales | https://ffxiv.consolegameswiki.com/wiki/Nabriales (`action=raw`) | 2026-12-31 | 2.5 (infobox) | Boss du défi, niveau 50 ; aucune coordonnée, aucune stratégie. Le reste de la page est de l'intrigue : non repris |
| Gamer Escape — The Chrysalis | https://ffxiv.gamerescape.com/wiki/The_Chrysalis (`action=raw`) | 2026-12-31 | 2.5 (infobox) | Quête de déblocage, composition, ennemis, tableau des attaques en trois phases, conseils |
| Gamer Escape — An Uninvited Ascian | https://ffxiv.gamerescape.com/wiki/An_Uninvited_Ascian (`action=raw`) | 2026-12-31 | 2.5 (infobox, page générée depuis les données du jeu) | Objectifs de la quête, quête requise |
| Thonky — The Chrysalis, Trial Guide | https://thonky.com/final-fantasy-xiv/duties/the-chrysalis | 2026-12-31 | page non datée | Déblocage, déroulé en deux phases |
| GameSkinny — FFXIV: The Chrysalis Trial Fight Guide | https://www.gameskinny.com/tips/ffxiv-the-chrysalis-trial-fight-guide/ | 2026-12-31 | publié le 2015-01-23 (patch 2.5) ; la page se dit elle-même ancienne | Attaques et déroulé en trois phases |
| Billet de joueuse « FFXIV – the Chrysalis » (A.C. Flory), repris par Goodreads | https://www.goodreads.com/author_blog_posts/9135110-ffxiv-the-chrysalis | 2026-12-31 | publié le 2015-09-28 | Récit d'une première tentative : orbes, Supplice et portail, cercles des météores. S'appuie sur une vidéo (MrHappy) non lue |
| Lodestone FR — Base de données d'Éorzéa, La Chrysalide | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/2fac3746c16/ | 2026-12-31 | « Version : mise à jour 7.58 » | Nom français, niveau, composition, niveau d'objet, temps limite, boss ; ne donne pas la quête de déblocage |
| Lodestone FR — notes de mise à jour, de 2.5 à 7.58 | index : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (123 pages lues, de « Mise à jour 2.5 » à « Mise à jour 7.58 ») | 2026-12-31 | 2.5 à 7.58 | Recherche du mot « Chrysalide » dans chaque page |
| XIVAPI v2, feuilles ContentFinderCondition, ContentFinderConditionTransient, InstanceContent, InstanceContentTextData, TerritoryType, Map, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 (7.58) | Noms français officiels, mission, territoire, carte, formes des attaques |
| XIVAPI v2, image de la carte | https://v2.xivapi.com/api/asset/map/z1e9/00 | 2026-12-31 | 7.58 | Forme et taille de l'arène |
| Cache du jeu du dépôt : quetes-jeu.json, missions.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Mission 84, quête 65905 et ses voisines |

Introuvables ou non lus : Guide Strats (`guidestrats.com/ffxiv-the-chrysalis/`, page introuvable, erreur 404) ; TheGamer, FFXIV Guild et FFXIV Info (aucune page trouvée pour ce défi) ; Icy Veins (aucun guide de ce défi dans les résultats de recherche) ; les vidéos liées par les wikis et par le billet.

## chrysalide-noms

Noms officiels lus dans XIVAPI v2 `[O]`. Les actions du combat se suivent dans la feuille Action, lignes 3420 à 3444, entre celles d'autres instances du patch 2.5.

| Anglais | Français | Feuille, ligne | Forme lue dans la feuille |
|---|---|---|---|
| the Chrysalis | La Chrysalide | ContentFinderCondition 84 ; PlaceName 1390 | |
| Nabriales | Nabriales | BNpcName 3287 | |
| shadow sprite | élémentaire des ombres | BNpcName 3292 (une autre ligne, 6346, « élémentaire d'ombre », est bien plus récente) | |
| aetherial tear | déchirure dimensionnelle | BNpcName 3293 | |
| dark aether isten / sina / salas | isten / sina / salas d'éther sombre | BNpcName 3289, 3290, 3291 | |
| extension | extension | BNpcName 3294 | |
| Spark | Étincelle | Action 3432, 3433 | cible unique ; incantation 3 s (3432) |
| Double | Double | Action 3443 | incantation 2 s |
| Triple | Triple | Action 3444 | incantation 2 s |
| Dark IV | Giga Ténèbres | Action 3420 | cercle, portée 50 (toute l'arène) |
| Isten Burst / Sina Burst / Salas Burst | Isten / Sina / Salas | Action 3421, 3422, 3423 | cercles de portée 5, 10 et 8 |
| Dark II | Extra Ténèbres | Action 3424 | cône, portée 50 ; incantation 2,5 s |
| Extend | Prolongation | Action 3425 | |
| Blight | Supplice | Action 3426 ; effet : Status 659 | cercle, portée 55 |
| Aetherial Pull | Succion d'éther | Action 3427 | cercle, portée 50 |
| Aetherial Tide | Ingestion d'éther | Action 3428 | cercle, portée 50 |
| Comet | Comète | Action 3429 | cercle, portée 50 |
| Meteor | Météore | Action 3430 | cercle, portée 50 |
| End of Days | Jugement dernier | Action 3434, 3435 | ligne, longueur 50, largeur 8 ; incantation 2,5 s |
| Quake III | Méga Séisme | Action 3437 | cercle, portée 55 ; incantation 3,5 s |
| Suppuration (effet) | Morsure du feu | Status 375 et suivantes (même nom et même description sur toutes les lignes lues) | « Les PV maximums sont réduits et les dégâts reçus sont augmentés. » |
| Blight (effet) | Supplice | Status 659 (et 2192) | « Des dégâts périodiques neutres sont subis et les dégâts reçus sont augmentés. » |
| Physical Vulnerability Up (effet) | Vulnérabilité physique augmentée | Status 56 et suivantes | « Les dégâts physiques reçus sont augmentés. » |
| Magic Vulnerability Up (effet) | Vulnérabilité magique augmentée | Status 60 et suivantes | « Les dégâts magiques reçus sont augmentés. » |
| Heavy (effet) | Pesanteur | Status 14 et suivantes | « La vitesse de déplacement est réduite. » |
| Damage Up (effet) | Bonus de dégâts | Status 61 et suivantes | |
| Limit Break | Transcendance | Action 209 | |
| Provoke (action de tank) | Provocation | Action 7533 | |
| Shirk (action de tank) | Dérobade | Action 7537 | |
| Sprint | Sprint | Action 3 | |

- Une autre ligne Status porte le nom anglais *Blight* : 373, « Insoignabilité » (les soins n'ont aucun effet). Sa description ne correspond pas à ce que CGW décrit (dégâts qui durent, dégâts reçus augmentés) ; les lignes 659 et 2192, « Supplice », y correspondent et portent le même nom français que l'action 3426. La fiche écrit « Supplice » `[O]` pour le nom, `[R]` pour le rattachement à cette ligne.
- Les orbes : les lignes BNpcName 3289 à 3291 (isten, sina, salas d'éther sombre) suivent Nabriales et précèdent l'élémentaire des ombres, et Gamer Escape les liste parmi les ennemis du défi ; ce sont très probablement les trois sortes d'orbes `[?]`. Aucune source lue ne dit quel nom va avec quelle couleur : la fiche écrit « orbes noirs » et « orbes rouges », ce que disent les guides, sans les nommer.
- *Tenfold* : nom que Gamer Escape donne à l'allongement des effets dans le portail. Aucune action de ce nom dans la série du combat ; l'action de Nabriales s'appelle Prolongation (*Extend*, Action 3425), que Thonky cite. La fiche écrit Prolongation.
- « extension » (BNpcName 3294) : listée par Gamer Escape parmi les ennemis, décrite par aucune source lue. Non citée dans la fiche.
- Comète et Météore : les guides emploient *comet* et *meteor* l'un pour l'autre (Thonky et GameSkinny : *comets* et *large* ou *giant comet* ; CGW, Gamer Escape et le billet : *meteors*). Les deux actions existent (3429, 3430) ; laquelle désigne les petites et laquelle la grande n'est dit par aucune source `[?]`. La fiche écrit « comètes » pour les petites et « grand météore » pour celle du centre, sans donner ces mots pour des noms d'action.

## chrysalide-spoiler

Le jeu masque-t-il le nom de l'adversaire ? Non `[O]` :

- La description de la mission dans l'outil de mission (ContentFinderConditionTransient 84, français) nomme « l'Ascien Nabriales » ; c'est ce qu'un joueur lit avant d'entrer.
- La page du Lodestone français liste « Boss : Nabriales ».
- La mission n'a pas de liste d'objectifs : les lignes InstanceContentTextData 7800 à 7806 que désigne InstanceContent 20029 sont des répliques du combat, pas des objectifs du type « Vaincre ??? ». Aucun texte du jeu ne remplace son nom par des points d'interrogation.

La règle des consignes (ne pas nommer un boss que le jeu masque) ne s'applique donc pas : la fiche nomme Nabriales, comme la fiche de Porta Decumana nomme son adversaire. Elle ne dit rien d'autre : ni qui il est, ni pourquoi on le combat, ni ce qui se passe avant et après. SPOILER, à ne pas reprendre dans la fiche ni dans la note : tout le reste de la description officielle de la mission (les personnages et l'objet qu'elle cite), le journal de la quête, les répliques du combat, la page CGW du personnage.

Le titre français de la quête, « Retour de bâton », est affiché par le site à partir des données du jeu, comme pour toutes les fiches. Son titre anglais, *An Uninvited Ascian*, que le site affiche aussi et que la note carrefour cite selon la convention (français suivi de l'anglais), dit à quel groupe appartient l'adversaire, comme la description officielle (« l'Ascien Nabriales ») : écart assumé, signalé dans la PR ; la fiche et la note n'emploient pas ce mot ailleurs.

## chrysalide-deblocage

- Mission : La Chrysalide (*the Chrysalis*), ContentFinderCondition 84, InstanceContent 20029, type Défis, niveau 50 (synchronisé à 50), niveau d'objet moyen 90, pas de synchronisation du niveau d'objet (ItemLevelSync 0), 8 joueurs (2 tanks, 2 soigneurs, 4 DPS), limite de 60 minutes, équipe réduite permise `[O]` (XIVAPI ; Lodestone : « 1 à 8 joueurs (2 tanks, 2 soigneurs, 4 DPS) », « Niveau 50 », « Niv. objet moyen : 90 ou plus », « Temps limite : 60 minutes »). Mode exploration indisponible `[O]` (Lodestone).
- Une seule version : la recherche de « Chrysalis » (anglais) et de « Chrysalide » (français) dans ContentFinderCondition ne rend que la ligne 84 `[O]`. CGW le dit aussi : c'est le seul défi de l'épopée sans version extrême `[R]`. Clé de difficulté de la fiche : `normal`.
- Pas de Renforts `[R]` (aucune source ne l'affirme en toutes lettres ; la fiche ne l'écrit pas, la page l'affiche d'après le champ `renforts`, absent ici) : la composition est de 8 joueurs ; Gamer Escape laisse le champ « Duty Support » vide `[R]` ; les notes de patch lues ne l'ajoutent pas aux Renforts `[O]` (aucune mention depuis la 3.2).
- Quête de déblocage : *An Uninvited Ascian*, « Retour de bâton », Quest 65905, quête d'épopée de niveau 50, donnée par Edelstein dans le Thanalan septentrional `[V]` pour le lien entre la quête et le défi (CGW, infobox de la mission : « req-quest = An Uninvited Ascian », et infobox de la quête : « unlocks = tr The Chrysalis » ; Gamer Escape : « Unlock Quest = An Uninvited Ascian » ; Thonky : « unlocked by the level 50 Main Scenario Quest An Uninvited Ascian »). Nom français, niveau, PNJ et lieu : données du jeu `[O]`. La feuille Quest ne relie pas la quête à la mission (champs InstanceContent et InstanceContentUnlock vides, comme pour les autres défis de l'épopée) : le lien ne repose que sur les trois sources tierces.
- Le défi se fait pendant la quête, depuis l'outil de mission `[V]` (Gamer Escape, objectifs de la quête : « Use the Duty Finder to confront Nabriales in the Chrysalis » ; CGW, journal de la quête : le défi « can be accessed via the Duty Finder » ; Thonky : vaincre le boss valide un objectif de la quête).
- Place dans l'épopée : quêtes de la 7e ère astrale (JournalGenre 2, « Chroniques de la 7e ère astrale »), celles qui suivent la fin de A Realm Reborn ; patch 2.5 `[V]` (CGW, Gamer Escape). « Qui suivent la fin de A Realm Reborn » est une déduction de cette catégorie et de ce patch, aucune source ne l'écrit ainsi. Quête précédente : *On the Counteroffensive*, « Contre-offensive » (Quest 65904) ; suivante : *In Memory of Moenbryda* (Quest 65965) `[O]` (données du jeu ; CGW donne les mêmes). Le titre de la quête suivante est un élément d'intrigue : SPOILER, non cité dans la fiche.
- Roulette : Mission aléatoire : défis `[R]` (CGW, Gamer Escape). Récompense : 15 mémoquartz allagois poétiques `[O]` (Lodestone ; InstanceContent : FinalBossCurrencyA 15).

## chrysalide-refonte

Le combat a-t-il été refait ? Rien ne l'indique `[O]` :

- Les 123 pages de notes de mise à jour du Lodestone français, de la 2.5 à la 7.58, ont été lues à la recherche du mot « Chrysalide ». Il n'apparaît que dans trois : la 3.0 (listes de missions concernées par des changements généraux de récompenses et d'expérience), la 3.1 (expérience au-delà du niveau 50) et la 3.2 (une liste de défis). Aucune ne décrit un changement du combat. Rien dans les notes 6.1 à 7.4, celles des refontes des donjons et défis de A Realm Reborn.
- La mission pointe sur le territoire 426, `z1e9`, dont le nom ne finit pas par `_re` (marque des territoires refaits, par exemple `w1d5_re` pour le Praetorium) `[O]`.
- Les actions du combat sont dans la série d'origine de la feuille Action (3420 à 3444, patch 2.5), pas dans une série récente `[O]`.
- CGW, dont le chapeau a été revu après le patch 6.2, décrit le même combat que les guides de 2015 `[R]`.

Les guides de 2015 valent donc pour la version actuelle, à ceci près que les joueurs sont aujourd'hui plus forts au niveau 50 qu'en 2015 : la difficulté ressentie et la durée de chaque partie ne sont pas revérifiées `[?]`. La fiche ne reprend aucun chiffre de dégâts.

## chrysalide-combat

Un seul adversaire, Nabriales. Découpage : CGW compte quatre phases, Gamer Escape et GameSkinny trois, Thonky deux ; tous décrivent le même enchaînement.

Seuils de vie (les guides divergent, la fiche écrit « vers ») :

- Premiers orbes : à 80 % `[V]` (CGW : « At 80% » ; Thonky : « At around 80% health »).
- Seconds orbes : à 40 % (CGW) ou vers 35 % (Thonky) `[R]` chacun ; GameSkinny : il y a deux séries d'orbes ; le billet : « Nabriales will call the orbs twice » `[V]` pour le nombre.
- Portail : à 20 % (CGW, Thonky : « At around 20% health »), vers 15 % (Gamer Escape), entre 10 et 20 % (GameSkinny) : « vers 20 % » `[V]`.

Attaques de tout le combat :

- Étincelle (*Spark*) : attaque magique sur le joueur qui a l'attention du boss (le tank) `[V]` (Thonky : « on the player with the highest enmity » ; GameSkinny : « cast on the person with aggro » ; Gamer Escape : « moderate damage to the MT »).
- Double (*Double*) : la prochaine attaque est lancée deux fois ; toujours suivi d'Étincelle `[V]` (Gamer Escape, GameSkinny, Thonky, CGW). Triple (*Triple*) : trois fois de suite, plus tard dans le combat `[V]` (CGW : phase 3, après les seconds orbes ; Thonky : « Eventually », avant les seconds orbes ; Gamer Escape, GameSkinny). Le moment exact où Triple commence diverge `[?]`. Gamer Escape : Triple peut mettre le tank K.-O. sans soin entre les coups `[R]`.
- Réponse des tanks : actions qui réduisent les dégâts, ou échange du boss entre les deux tanks `[V]` (Gamer Escape : « use cooldowns for Triple Spark or tank swap » ; CGW : un tank utilise Provocation pendant que l'autre utilise Dérobade ; GameSkinny : les deux méthodes, et il dit que l'échange pendant l'incantation ne marche qu'une fois sur deux `[R]`).
- Jugement dernier (*End of Days*) : Nabriales se téléporte, puis tire une longue attaque en ligne droite `[V]` (CGW : « teleport around and cast End of Days, a dodgeable straight line AoE » ; Gamer Escape ; Thonky ; GameSkinny). Où il se téléporte : « to an edge of the area » (Thonky), « to a random part of the room » (Gamer Escape) `[R]` chacun. Qui est visé : un joueur au hasard `[R]` (Gamer Escape seul). Forme : ligne de longueur 50 et de largeur 8 `[O]` (Action 3434). On l'évite d'un pas de côté `[V]` (Gamer Escape : « Sidestep to avoid » ; GameSkinny : « very easy to dodge » ; CGW : « dodgeable »). Un joueur touché reçoit Morsure du feu (*Suppuration*) : vie maximale réduite, dégâts reçus augmentés `[V]` (Thonky ; Gamer Escape, qui écrit « Supparation » ; description du Status `[O]`). Quand elle commence : après les premiers orbes selon Thonky ; après les seconds selon CGW ; Gamer Escape et GameSkinny la rangent dans les attaques de toute la première phase, donc peut-être dès le début `[?]`. La fiche écrit « Selon les guides : dès le début, ou seulement après les orbes ».
- Méga Séisme (*Quake III*) : dégâts à tout le groupe `[V]` (les quatre guides). Après les seconds orbes `[V]` (Thonky ; GameSkinny : « After the second Dark IV » ; CGW le range en phase 3). GameSkinny : il ouvre avec juste après la seconde Giga Ténèbres, il faut donc que tout le monde ait été soigné `[R]`.

Les orbes :

- Nabriales va au centre de l'arène et ne peut plus être ciblé `[V]` (Thonky : « go to the center of the area and become untargetable » ; GameSkinny : « teleports to the center of the room and starts channeling » ; Gamer Escape).
- Des orbes noirs et des orbes rouges apparaissent et avancent vers lui ; les joueurs doivent les absorber avant qu'ils l'atteignent `[V]` (les cinq sources). Ils partent du pourtour de l'arène et dérivent lentement vers le centre ; on en absorbe un en passant dedans `[R]` (le billet ; GameSkinny : « randomly spawn around the room »).
- Orbe noir : dégâts physiques et Vulnérabilité physique augmentée ; orbe rouge : dégâts magiques et Vulnérabilité magique augmentée ; l'effet se cumule si on prend plusieurs fois la même couleur, il faut donc alterner `[V]` (Gamer Escape, GameSkinny, Thonky, le billet). L'effet d'une couleur remplace celui de l'autre `[R]` (Gamer Escape ; Thonky dit que le rouge réduit la vulnérabilité physique et inversement). Gamer Escape : quatre ou cinq cumuls sont en général mortels `[R]`. GameSkinny : les tanks peuvent en prendre quelques-uns de la même couleur à la suite, personne d'autre `[R]`.
- CGW dit autre chose sur un point : il parle de « big » et « small orbs » (les gros donnant la vulnérabilité physique, les petits la magique) au lieu de noirs et rouges `[R]`. Les quatre autres sources parlent de couleurs : la fiche écrit noirs et rouges `[V]`.
- Chaque orbe qui atteint Nabriales lui donne un cumul qui renforce Giga Ténèbres (*Dark IV*), l'attaque sur tout le groupe qu'il lance à la fin des orbes `[V]` (Gamer Escape : « a stack of Damage Up, which will increase the damage of Dark IV » ; Thonky ; le billet ; CGW : « For each orb that hits him he will gain a stack »). Gamer Escape : au-delà de sept cumuls, les joueurs qui ont peu de vie tombent ; à dix, tout le groupe tombe probablement `[R]` ; CGW : sept cumuls, c'est la mort immédiate pour qui n'est pas tank `[R]`. La fiche ne donne pas de chiffre.
- Se regrouper pour être soignés `[R]` (CGW : « Stack up for heals […] if you have 3+ stacks »). Le « you » est ambigu : cumuls de Nabriales ou cumuls de vulnérabilité des joueurs `[?]` ; la fiche conseille le regroupement sans condition, en l'attribuant à un guide. Après Giga Ténèbres, Nabriales reprend ses attaques sur le tank `[V]` (Thonky : « Afterward, Nabriales will continue to cast Spark and Double » ; Gamer Escape : « Signals the repeat of Part 1 »). GameSkinny : tout le monde doit avoir été soigné après la seconde Giga Ténèbres `[R]`.
- Élémentaires des ombres (*Shadow Sprite*) : un orbe rouge d'aspect un peu différent devient un élémentaire des ombres quand un joueur ou Nabriales l'absorbe `[V]` (Gamer Escape, Thonky). Deux à quatre par série `[R]` (Gamer Escape). Ils lancent Extra Ténèbres (*Dark II*), une grande attaque en cône `[V]` (Gamer Escape, GameSkinny, Thonky : le cône couvre la longueur de l'arène ; CGW : « Small adds […] perform a cone AoE » ; Action 3424 : cône, portée 50 `[O]`), qui inflige Pesanteur (*Heavy*) pendant dix secondes `[R]` pour la durée (Gamer Escape), `[V]` pour l'effet (Gamer Escape, GameSkinny). Thonky : le cône vise un joueur au hasard `[R]`. Il faut les tuer tout en continuant d'absorber les orbes `[V]` (GameSkinny : « While dealing with the orbs you also need to kill these » ; Thonky). Ils ont peu de vie `[R]` (CGW). Un tank peut les prendre et les tourner dos au centre de l'arène `[R]` (Gamer Escape).

Le portail :

- Vers 20 % de sa vie, Nabriales lance Supplice (*Blight*) puis Prolongation (*Extend*), et crée un portail au milieu de l'arène, qui attire tous les joueurs `[V]` (Thonky nomme les deux actions ; Gamer Escape : il se téléporte ailleurs, laisse un portail au centre et pose un effet de dégâts qui durent sur tout le monde ; CGW ; GameSkinny ; le billet). CGW écrit « At 20%, he will perform Meteor » et dit que le sol devient rouge `[R]`.
- Supplice : dégâts qui durent et dégâts reçus fortement augmentés `[V]` (CGW ; description du Status 659 `[O]` ; le billet : dégâts qui durent, inévitables).
- Les effets actifs sur un joueur au moment où il est aspiré voient leur durée multipliée par dix `[V]` (CGW : « Any buffs/debuffs […] will have their duration multiplied by 10 » ; Gamer Escape ; GameSkinny ; Thonky : « greatly increased »). Cela vaut aussi pour Supplice `[V]` (CGW : « buffs/debuffs » ; GameSkinny : « buffs and debuffs » ; le billet).
- Le portail aspire par à-coups ; on peut y résister un moment en courant vers le bord `[V]` (Gamer Escape : « The portal will pulse, sucking players towards it a few times (players can move away […]) before it finally pulls everyone in » ; CGW : « You can run to the edge and keep running while you are sucked in » ; le billet). Le but est d'attendre la fin de Supplice avant d'entrer `[V]` (le billet : courir jusqu'à ce que Supplice s'efface ; CGW : un joueur encore sous Supplice qui prend une comète meurt probablement). CGW ajoute qu'on est aspiré d'office quand Supplice arrive à zéro `[R]`. Le billet : rester loin du centre, où l'on est aspiré tout de suite, et la traction rend difficile de courir et d'agir à la fois `[R]`.
- Juste avant d'entrer, lancer ses actions bénéfiques : protections pour les tanks, soins qui durent, actions qui augmentent les dégâts pour les DPS `[V]` (CGW, Gamer Escape, GameSkinny, Thonky). Sprint : pour les tanks (CGW), pour tout le monde (Gamer Escape) `[V]` pour les tanks. Gamer Escape : les boucliers posés par les soigneurs servent moins, ils se brisent quand même `[R]`. CGW : poser les soins qui durent sur les deux tanks `[R]`.

Les comètes et la déchirure :

- Une fois aspiré, on se retrouve ailleurs (CGW : « sent to a new room ») `[R]` ; à la fin, on est renvoyé dans l'arène (Thonky : « players will be returned to the area ») `[R]`.
- Des comètes tombent sans arrêt ; des cercles au sol montrent où `[V]` (CGW : « landing circle » ; le billet : cercles jaunes pour les petites, cercle rouge pour la grande `[R]` pour les couleurs ; Gamer Escape).
- Si personne ne se tient dans le cercle quand une comète tombe, tout le groupe subit de gros dégâts ; un seul joueur par cercle suffit `[V]` (CGW, Gamer Escape, Thonky, GameSkinny). Ce sont les tanks qui les prennent `[V]` (les quatre guides). Si les tanks ne peuvent pas tout couvrir, un autre joueur se place dans le cercle `[V]` (Thonky ; GameSkinny : un DPS à distance prend celles qui tombent près du groupe ; CGW : tout joueur sans Supplice peut le faire sans peine). Gamer Escape dit autre chose : « Only tanks should stand in these » `[R]` ; la fiche suit les trois autres et signale cet avis. Un joueur qui n'est pas tank et qui porte encore Supplice y laisse probablement la vie `[R]` (CGW).
- Le billet dit autre chose sur un point : une petite comète qui touche le sol deviendrait une déchirure, et mettre un tank dessous l'empêcherait `[R]`. Les guides disent que la déchirure apparaît après la chute de la première comète, quoi qu'on fasse (les quatre), et à l'endroit où elle est tombée (CGW, Thonky, GameSkinny ; Gamer Escape ne dit pas où) `[V]` (CGW : « Once it lands a tear will appear on its location » ; Gamer Escape : « Spawns after the touchdown of the first Meteor » ; Thonky ; GameSkinny : « always spawns where the first comet lands »). La fiche suit les quatre guides.
- La déchirure dimensionnelle (*Aetherial Tear*) doit être détruite pour sortir `[V]` (CGW : « must be killed to end the phase » ; Thonky ; GameSkinny). Tous l'attaquent ; un DPS utilise la Transcendance (*Limit Break*) sur elle `[V]` (Thonky : « A DPS player should use Limit Break » ; CGW et Gamer Escape : un DPS de mêlée ; le billet). Il faut donc garder la Transcendance pour ce moment `[V]` (CGW : « Save the Limit Break » ; Gamer Escape : « Do not use the Limit Break in this phase! »). Les DPS se regroupent d'avance juste à côté du premier cercle `[R]` (CGW).
- Un grand météore descend lentement au milieu de la salle ; s'il touche le sol avant que la déchirure soit détruite, toute l'équipe est mise K.-O. `[V]` (CGW, Thonky, GameSkinny ; le billet). Il faut alors tout recommencer depuis le début du combat `[V]` (Thonky : « start over from the beginning of the duty » ; Gamer Escape : « start over again from Phase 1 »). Environ 60 secondes `[R]` (GameSkinny seul).
- Un soigneur peut rester près du centre, pour attaquer la déchirure tout en soignant les tanks `[R]` (CGW). Sprint : CGW dit à la fois de le lancer juste avant le portail et de le garder pour après les premières comètes ; les deux conseils ne s'accordent pas. Gamer Escape recoupe le premier (« All classes should pop Sprint before entering ») : la fiche le reprend et signale l'autre.

La fin :

- La déchirure détruite, les joueurs reviennent dans l'arène et Nabriales reprend ses attaques d'avant jusqu'à sa défaite `[V]` (Thonky ; CGW : « he simply recycles mechanics from Phase 2 » ; Gamer Escape ; GameSkinny : toutes les attaques sauf Giga Ténèbres ; Gamer Escape : « Uses the same mechanics as Phase 1, Part 1 », les orbes étant sa « Part 2 » : donc plus d'orbes `[V]`).

## chrysalide-salle

- Carte : `z1e9/00` (Map 207, SizeFactor 400), seule carte du territoire 426 `[O]`. L'image montre un disque clair, centré au milieu de l'image (50 %, 50 %), d'un diamètre d'environ 10,5 % de l'image (mesuré sur l'image : environ 215 pixels sur 2048) `[O]`. Rien d'autre n'y est dessiné.
- La fiche place la salle au centre, avec un recadrage carré de 12,8 % de côté : le disque y a un rayon d'environ 41 unités sur 100. À l'échelle de la carte, ce diamètre fait un peu plus de 50 mètres du jeu ; la ligne de Jugement dernier (largeur 8 `[O]`) fait alors environ 12 unités de large sur le schéma (calcul, pas une mesure en jeu `[?]`).
- La salle des comètes : CGW dit qu'on est envoyé dans une autre salle ; aucune source lue ne la décrit, et le territoire n'a qu'une carte. La fiche dessine les deux phases des comètes sur le même fond, le disque de l'arène, faute de mieux `[?]` : la forme et la taille réelles de cette salle ne sont pas documentées.
- Positions dans les schémas : aucune source ne donne de position précise, sauf « au centre » (Nabriales pendant les orbes, le portail, le grand météore) `[V]`, « du pourtour vers le centre » (les orbes) `[R]` et « là où tombe la première comète » (la déchirure) `[V]`. Le reste (bord où Nabriales reparaît pour Jugement dernier, emplacement des cercles des comètes, place de chaque rôle) est un exemple qui traduit le texte `[?]`.
