# Sources — fiche d'instance : La Forteresse de Dzemael

Compilé le 2026-12-30, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon a été retouché deux fois : la carte au patch 6.1, puis des mécanismes en chemin, le placement de monstres et les trois combats au patch 7.4 (16 décembre 2025), qui lui a aussi ouvert les Renforts. Un seul guide lu décrit la version d'après 7.4 (Console Games Wiki) ; les deux autres guides (Icy Veins 2023, TheGamer 2022) décrivent la version d'avant et ne servent ici qu'à ce que 7.4 n'a pas changé. Aucun n'a été revérifié au patch 7.58.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2026-12-30 | 7.4 | Officiel : Renforts ajoutés, mécanismes en route et trois combats « ajustés », sans détail |
| CGW — Dzemael Darkhold | https://ffxiv.consolegameswiki.com/wiki/Dzemael_Darkhold (lu en texte brut, `action=raw`) | 2026-12-30 | page actuelle, section « History » sur le patch 7.4 | Infobox, objectifs, boss et attaques d'après 7.4, coffres, liste de ce que 7.4 a retiré |
| CGW — pages des boss et de la quête | `…/All-seeing_Eye`, `…/Taulurd`, `…/Batraal`, `…/Fort_of_Fear` (`action=raw`) | 2026-12-30 | 2.0 (infobox) | Coordonnées de Batraal (12.8, 7.8) ; quête : donneur, lieu, « unlocks » |
| CGW — Patch 7.4 | https://ffxiv.consolegameswiki.com/wiki/Patch_7.4 (`action=raw`) | 2026-12-30 | 7.4 | Renforts ajoutés à Dzemael Darkhold et The Aurum Vale |
| Icy Veins — Dzemael Darkhold Dungeon Guide and Loot List | https://www.icy-veins.com/ffxiv/dzemael-darkhold-dungeon-guide | 2026-12-30 | « Last Updated: Jul 30, 2023 » (avant 7.4) | Entrée, quête, ancien parcours (terminaux, Voile cristallin), combats d'avant 7.4 |
| TheGamer — FFXIV: Dzemael Darkhold Dungeon Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-dzemael-darkhold-dungeon-guide-walkthrough/ | 2026-12-30 | publié le 19 mai 2022 (avant 7.4 ; l'introduction mentionne pourtant les Renforts) | Déblocage (quête et quêtes de grande compagnie), noms des zones, combats d'avant 7.4 |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/4a36cbca533/ | 2026-12-30 | « mise à jour 7.58 » | Composition, niveau, synchronisation, noms français des trois boss ; ne donne pas la quête |
| XIVAPI v2, feuilles ContentFinderCondition, TerritoryType, Quest, Action, Status, BNpcName, EObjName, PlaceName, InstanceContentTextData, Map, MapMarker (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-30 | version de données a6763f1ad063eb10 | Noms français officiels, formes et tailles des attaques, cartes, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/r1r1/01 , `…/r1r1/02` | 2026-12-30 | même version | Les deux cartes du donjon, 2048 × 2048 |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-30 | 7.58 | Mission 13 ; quête 66515 et son champ `ouvre_mission` |

Illisibles ou non lus : Thonky (404, pas de page sur ce donjon). Aucun second guide décrivant la version d'après 7.4 n'a été trouvé par recherche web.

## dzemael-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Dzemael Darkhold | la Forteresse de Dzemael | ContentFinderCondition 13 |
| All-seeing Eye | œil omniscient | BNpcName 1397 |
| Taulurd | Taulurd | BNpcName 1415 |
| Batraal | Batraal | BNpcName 1396 |
| deepvoid slave | esclave du néant profond | BNpcName 1499 (et 7539) |
| corrupted crystal | cristal corrompu | BNpcName 2154 (et 9971) |
| Void Matter | Matière du néant | Action 45567 (lancement, 7,5 s) et 45568 (cercle de rayon 10, 8 s) |
| Eyes on Me | Œil sur moi | Action 45569 (cercle de rayon 33, 5 s) |
| Blustering Blink | Souffle instantané | Action 45570 (ligne longue de 55, large de 10, 3 s) |
| Double Smash | Double fracas | Action 45571 (cône de rayon 8, 3 s) |
| Elbow Drop | Descente de coude | Action 45572 (cône de rayon 8, 3 s) |
| Straight Punch | Direct | Action 45573 (une cible, immédiat) |
| Firewater | Eau de feu | Action 45575 (cercle de rayon 5, 4 s) |
| Boulderdash | Projection de roche | Action 45576 (une cible, immédiat) |
| Grim Cleaver | Couperet funeste | Action 45577 (une cible, immédiat) |
| Grim Fate | Destin funeste | Action 45578 (une cible, immédiat) |
| Grim Halo | Halo funeste | Action 45579 (cercle de rayon 12 autour du lanceur, 5 s) |
| Hellssend | Envoyé des enfers | Action 45580 (3 s) |
| Desolation | Affliction | Action 45582 (ligne longue de 60, large de 6, 3 s) |
| Aetherial Surge | Bouffée d'éther | Action 45583 (cercle de rayon 6 autour du lanceur, 3 s) |
| Damage Up | Bonus de dégâts | Status 61 (« Les dégâts infligés sont augmentés. ») |
| Crystal Veil | Voile cristallin | Status 322 (« Les dégâts reçus sont grandement réduits. ») |
| Coerthas Central Highlands | Hautes terres du Coerthas central | PlaceName 63 |
| Outer Hold | Mur extérieur | PlaceName 922 |
| Inner Hold | Fort intérieur | PlaceName 923 |
| Guardhouse | Poste de garde | PlaceName 805 |
| Chocobo Stables | Écuries de chocobos | PlaceName 806 |
| The Gullet | Le Gosier | PlaceName 807 |
| Grand Hall | Grand hall | PlaceName 808 |
| Dragonbreath Falls | Cascade du Souffle du dragon | PlaceName 809 |
| Feasting Hall | Mess | PlaceName 810 |
| Knights' Quarters | Quartiers des chevaliers | PlaceName 811 |
| Altar to Saint Daniffen | Autel de saint Daniffen | PlaceName 812 |
| Training Hall | Aire d'entraînement | PlaceName 813 |
| magitek transporter | transporteur magitek | EObjName 2000125 (plusieurs lignes, même nom) |
| Open the grand hall gate | Franchir le grand hall | InstanceContentTextData 2904 |
| Clear the feasting hall | Franchir le mess | InstanceContentTextData 2905 |
| Deactivate the level IV magitek field | Couper le champ magitek niveau IV | InstanceContentTextData 2906 |

Le bloc d'actions 45567 à 45583 `[O]` : ces dix-sept lignes se suivent dans la feuille Action, juste avant des actions sans rapport, et portent exactement les noms des attaques que CGW attribue aux trois boss d'après 7.4 (ligne 45574 sans nom, ligne 45581 « Cristal corrompu »). Rien dans les données lues ne rattache une action à un boss : c'est la suite continue et la concordance des noms qui font penser que ce bloc est celui de la refonte de 7.4 (interprétation). Les formes et tailles ci-dessus viennent de ce bloc (`CastType` : 2 = cercle, 12 = ligne, 13 = cône, 1 = une cible ; `EffectRange`, `XAxisModifier`, `Cast100ms`). N'y figurent pas : *Sea of Pitch*, *Hot Hands*, *Cursed Gaze*, *Dread Gaze*, que seuls les guides d'avant 7.4 citent.

Une seule mission porte ce nom : la recherche de « Dzemael » dans ContentFinderCondition ne rend que la ligne 13. Il n'existe pas d'autre difficulté `[O]`. Deux territoires y renvoient, 171 (`r1r1`) et 1330 (`r1r1_re`) ; la mission pointe sur 1330, le territoire refait `[O]`.

Quêtes `[O]` (XIVAPI et cache du jeu) :

- 66515 « Les ténèbres de la Forteresse de Dzemael » (*Fort of Fear*), quête annexe (genre « Coerthas »), donnée par Carrilaut dans les Hautes terres du Coerthas central, sans quête préalable. Niveau 41 dans les données du jeu (`ClassJobLevel`, cache : `niv: 41`) ; CGW (infobox) et TheGamer écrivent 44 : désaccord non tranché, la page du site affiche le niveau du jeu. Le cache du jeu donne `ouvre_mission: 13` : c'est bien elle qui ouvre le donjon `[O]`.
- 66664, 66665, 66666 « Opération Dzemael » (*Shadows Uncast*), une par grande compagnie (Maelstrom, Deux Vipères, Immortels), niveau 44. TheGamer les présente comme une seconde façon d'ouvrir le donjon, au grade de sergent de première classe `[R]` ; CGW les liste seulement parmi les quêtes liées aux boss. Non reprises dans la fiche.

Description officielle de la mission `[O]` (Lodestone FR, même texte dans XIVAPI) : la famille ishgardaise des Dzemael aménageait cette forteresse dans « des souterrains naturels » pour se défendre contre les dragons, quand des créatures du néant sont apparues dans les tunnels.

Cartes `[O]` (XIVAPI Map 50 et 86) : `r1r1/01` « Mur extérieur » (*Outer Hold*) et `r1r1/02` « Fort intérieur » (*Inner Hold*), SizeFactor 200, sans décalage. Le jeu ne rattache à la mission que la première. La seconde montre aussi le Mur extérieur, en estompé, au même endroit : elle suffit pour tout le donjon. Une coordonnée du jeu *c* tombe à (c − 1) × 200 / 100 / 41 × 100 % de l'image, la formule de `tools/cartes.py`.

Repères `[O]` (XIVAPI MapMarker 104 et 105, un seul repère par carte) : Poste de garde, 1024 × 1362 px, soit 50.0 %, 66.5 % (carte 01) ; Cascade du Souffle du dragon, 511 × 965 px, soit 25.0 %, 47.1 % (carte 02). Les autres noms de salles sont écrits sur l'image, en alphabet éorzéen : lus à l'œil et rapprochés des lignes voisines de PlaceName (805 à 813) `[?]` pour la lecture de chaque étiquette.

## dzemael-normal

La Forteresse de Dzemael, mission 13 : niveau 44, synchronisé au 46, 4 joueurs `[O]` (XIVAPI ; Lodestone : « 1 à 4 joueurs (1 tank, 1 soigneur, 2 DPS) », « Niveau 44 », « Synchronisation au niveau 46 »). 90 minutes `[R]` (CGW).

- Donjon optionnel, hors épopée `[V]` (la quête est du genre « Coerthas », quête annexe ; TheGamer : « optional dungeon »).
- Entrée dans les Hautes terres du Coerthas central (*Coerthas Central Highlands*), 20, 28 `[V]` (CGW, infobox ; Icy Veins : « Entrance: Coerthas Central Highlands (x20, y28) »).
- Déblocage : quête *Fort of Fear* (« Les ténèbres de la Forteresse de Dzemael ») `[V]` (cache du jeu `ouvre_mission` ; CGW « unlocks » ; Icy Veins « Prerequisite quest » ; TheGamer). Carrilaut est en 24.7, 28.8 `[V]` (CGW, TheGamer) ; la page du site prend ses coordonnées dans les données du jeu.
- Renforts (*Duty Support*) possibles depuis le patch 7.4 `[O]` (notes officielles : « Des missions ont été ajoutées au système de renforts. A Realm Reborn : La Forteresse de Dzemael, Le Val d'Aurum »). CGW donne les quatre PNJ (maraudeur, élémentaliste, occultiste, maître d'hast) `[R]`.
- Roulette « gain de niveaux » `[R]` (CGW, `roulette = leveling`).
- Trois boss : *All-seeing Eye* (œil omniscient), Taulurd, Batraal, le dernier `[V]` (CGW, Icy Veins, TheGamer, Lodestone).

Ce que le patch 7.4 a changé :

- Officiel `[O]` (notes de 7.4) : « Une partie des mécanismes rencontrés en cours de route a été modifiée », « Le positionnement d'une partie des monstres a été modifié », et le déroulement des combats contre l'œil omniscient, Taulurd et Batraal « a été ajusté ». Les notes ne disent pas en quoi.
- Détail, CGW seul `[R]` (section « History ») : les terminaux magitek bleus, sur lesquels il fallait rester un moment pour ouvrir une porte, ont été retirés, et les portes sont ouvertes d'emblée ; la barrière juste avant Batraal existe encore, mais tombe quand tous les ennemis de la salle sont vaincus. Les cristaux du donjon n'ont plus leur lumière bleue, qui donnait Voile cristallin (*Crystal Veil*, 80 % de dégâts en moins) et rendait l'œil omniscient vulnérable. L'œil ne patrouille plus dans les couloirs : il attend dans sa salle, désormais ronde, et n'est plus jamais invulnérable.
- En conséquence, tout ce que Icy Veins et TheGamer disent des terminaux, du Voile cristallin, de la patrouille de l'œil et de l'obligation de combattre dans la lumière d'un cristal décrit l'ancienne version : non repris. La demande de départ de cette fiche (« des zones de cristal où il faut rester pour ne pas subir de dégâts ») correspond à cette ancienne version.

Parcours :

- Deux transporteurs magitek : un après le premier boss, un après le deuxième `[R]` (Icy Veins, deux fois : « Interact with the Magitek Transporter to continue » ; TheGamer, pour le premier : « head through the Magitek Transporter that appears » ; tous deux d'avant 7.4, et CGW n'en parle pas). Les cartes montrent trois parties sans couloir entre elles `[O]`, ce qui va dans le même sens.
- Ordre des zones `[V]` : le Mur extérieur jusqu'au Grand hall (objectif du jeu « Franchir le grand hall ») ; puis, dans le Fort intérieur, la Cascade du Souffle du dragon (TheGamer : « After defeating the first boss, you will enter Dragonbreath Falls ») jusqu'au Mess (objectif « Franchir le mess ») ; puis les Quartiers des chevaliers (TheGamer : « Later in the dungeon, in the Knights' Quarters ») jusqu'à Batraal (objectifs « Couper le champ magitek niveau IV », puis vaincre Batraal).
- Coffres `[R]` (CGW ; le Lodestone les liste sans coordonnées) : 12.8, 13.7 (Mur extérieur) ; 6.7, 12.0 et 8.4, 12.3 (Fort intérieur). Soit, sur l'image : 57.6 %, 62.0 % (haut de la salle des Écuries de chocobos) ; 27.8 %, 53.7 % et 36.1 %, 55.1 % (partie ouest du Fort intérieur). Icy Veins (avant 7.4) : le premier est dans une salle à part, sur le chemin du premier boss ; les deux autres sont sur le chemin du deuxième boss, en gardant la droite aux embranchements `[R]`.
- Des cristaux corrompus (*Corrupted Crystal*) orange lancent par moments un cercle autour d'eux, dans la zone de la Cascade et aux Quartiers des chevaliers `[R]` (TheGamer et Icy Veins, avant 7.4 ; CGW liste toujours *Corrupted Crystal* parmi les ennemis ; l'action Bouffée d'éther du bloc de 7.4 est un cercle de rayon 6 autour du lanceur `[O]`). Qu'ils se comportent encore ainsi en chemin après 7.4 n'est confirmé par aucun guide `[?]`. Non repris.
- Les nix blanchâtres (*Bone Nix*) repoussent, au risque d'envoyer un joueur dans un autre groupe d'ennemis : TheGamer seul, avant 7.4 `[?]`. Non repris.
- Tracé (interprétation de la carte, aucun guide ne le décrit en mots) `[?]` :
  - Mur extérieur. Aucune source ne situe le point de départ. La fiche le place au bout du couloir en crochet de l'ouest (45.2 %, 72.6 %), le cul-de-sac le plus éloigné du Grand hall. De là, un seul couloir mène à une salle au sud-ouest, remonte vers un croisement (le Poste de garde est au nord, hors du chemin), part vers l'est, remonte jusqu'à un embranchement (les Écuries de chocobos, au nord, sont un cul-de-sac : c'est là que tombe le premier coffre), continue vers l'est, remonte vers la grande salle carrée du Gosier, puis rejoint par le nord-ouest la salle ronde du Grand hall. Un couloir sort de cette salle au nord-ouest et s'arrête (50.5 %, 54.5 %) : la fiche y fait finir cette partie, sans source.
  - Fort intérieur, partie ouest. Départ supposé dans le renfoncement nord de la Cascade du Souffle du dragon (29.5 %, 43.8 %). Le chemin descend vers l'Aire d'entraînement, passe par la boucle du sud-ouest (deuxième coffre), suit le couloir du bas vers l'est (troisième coffre), puis remonte jusqu'à la salle ronde de l'est, à côté de laquelle la carte écrit *Feasting Hall*.
  - Fort intérieur, partie nord. Départ supposé à l'ouest de la grande salle des Quartiers des chevaliers (45.6 %, 33.6 %) ; le couloir descend, tourne et remonte vers la salle de l'est, à côté de laquelle la carte écrit *Altar to Saint Daniffen*.
- Salles des boss :
  - Batraal : 12.8, 7.8 `[R]` (CGW, page du boss), soit 57.6 %, 33.2 % : dans la salle de l'Autel de saint Daniffen.
  - Œil omniscient : aucune coordonnée. La fiche le place dans la salle ronde du Grand hall (centre 54.7 %, 57.4 %, rayon 1.9 %) : c'est la seule salle ronde du Mur extérieur, CGW dit que son arène est désormais « a simple circular shape », et le premier objectif du jeu nomme le Grand hall `[?]`. « Tenir le boss dos au groupe », dans les consignes du tank, est un conseil général de la fiche, pas un fait tiré d'un guide (CGW ne le donne que pour Batraal).
  - Taulurd : aucune coordonnée. La fiche le place dans la salle ronde du Mess (centre 41.0 %, 47.0 %, rayon 1.4 %), d'après le deuxième objectif du jeu (« Franchir le mess ») et l'ordre du parcours `[?]`.

Œil omniscient (*All-seeing Eye*), d'après 7.4 :

- Souffle instantané (*Blustering Blink*) : attaque en ligne droite devant lui `[R]` (CGW : « a frontal line AoE attack »). La forme concorde avec XIVAPI (ligne large de 10, 3 s de préparation), mais l'attaque est neuve en 7.4 et seul CGW l'attribue à ce boss : la phase reste `R` dans la fiche.
- Matière du néant (*Void Matter*) : une suite de cercles `[V]` (CGW ; XIVAPI : cercle de rayon 10, 8 s). Leur ordre, CGW seul `[R]` : trois cercles contre les murs ; puis trois autres contre les murs, qui laissent le centre libre ; puis un dernier qui couvre le centre. Conseil de CGW : aller au centre, puis en sortir une fois la première série partie (« Dodge to the center, then dodge out after the first set of AoEs go off »). La section « History » parle de « 3 sets of overlapping circular AoEs ».
- Œil sur moi (*Eyes on Me*) : touche toute la salle `[V]` (CGW : « a room-wide AoE » ; XIVAPI : cercle de rayon 33, 5 s). On ne peut pas l'éviter : déduction de « room-wide ».
- Avant 7.4, les guides citaient aussi *Cursed Gaze*, *Dread Gaze* et des renforts (*Mouche Volante*) : absents de la description de CGW et du bloc d'actions de 7.4. Non repris.

Taulurd, d'après 7.4 :

- Direct (*Straight Punch*) : coup immédiat sur sa cible, peu de dégâts `[V]` (CGW : « instant melee attack », « a small amount of damage » ; XIVAPI : une cible, immédiat). TheGamer (avant 7.4) ajoute qu'il repousse sa cible `[?]`. Non repris.
- Double fracas (*Double Smash*) : cône devant lui, gros dégâts, à éviter `[V]` (CGW, Icy Veins, TheGamer ; XIVAPI : cône, 3 s).
- Descente de coude (*Elbow Drop*) : cône devant lui `[V]` (CGW ; XIVAPI : cône, 3 s), plus fort que Double fracas et utilisé sous la moitié de sa vie `[R]` (CGW seul).
- Esclaves du néant profond (*Deepvoid Slave*) : appelés pendant le combat, hors de l'arène, on ne peut pas les cibler ; ils attaquent à distance `[V]` (CGW : « on top of an elevated platform and are untargetable » ; Icy Veins : « untargetable Deepvoid Slaves » ; TheGamer : « outside the arena »). Eau de feu (*Firewater*) : cercles au sol à éviter `[V]` (les trois ; XIVAPI : cercle de rayon 5, 4 s), par séries de quatre dans l'arène depuis 7.4 `[R]` (CGW). Projection de roche (*Boulderdash*) : immédiate `[V]` (CGW : « an instant cast » ; XIVAPI : immédiat) ; inévitable d'après Icy Veins (« unavoidable », avant 7.4) `[R]` ; sur tous les joueurs à la fois depuis 7.4 `[R]` (CGW).
- CGW conseille encore de s'écarter les uns des autres (« spread out ») ; ce conseil date peut-être de l'époque où Eau de feu visait un joueur `[?]`. Non repris.
- Avant 7.4, Icy Veins et TheGamer : à peu de vie, il se donne un bonus de dégâts (*Hot Hands*). Absent de CGW et du bloc d'actions de 7.4 `[?]`. Non repris.

Batraal, d'après 7.4 :

- Destin funeste (*Grim Fate*) : coup immédiat, gros dégâts, sur un seul joueur `[V]` (CGW, liste des attaques : « heavy damage to a single player » ; TheGamer ; XIVAPI : une cible, immédiat). L'introduction de CGW parle pourtant d'un cône devant lui qui touche tous ceux qui s'y trouvent et conseille que seul le tank soit devant le boss : contradiction interne ; la fiche garde le conseil, par prudence `[R]`.
- Couperet funeste (*Grim Cleaver*) : coup immédiat à distance sur un joueur au hasard, dégâts moyens `[V]` (CGW, Icy Veins, TheGamer ; XIVAPI : une cible, immédiat).
- Halo funeste (*Grim Halo*) : cercle autour de lui, dégâts moyens `[V]` (CGW, Icy Veins, TheGamer ; XIVAPI : cercle de rayon 12, 5 s) ; depuis 7.4 il se prépare et s'annonce au sol, alors qu'il était immédiat `[R]` (CGW, cohérent avec les 5 s de XIVAPI).
- Les cristaux : par moments, un rayon violet relie Batraal à un cristal corrompu (*Corrupted Crystal*) ; tant qu'il y est relié, il est invulnérable ; il faut détruire le cristal `[V]` (CGW, Icy Veins, TheGamer). Il y a trois cristaux `[V]` (les trois). Pendant ce temps, Affliction (*Desolation*) : une ligne droite vers un joueur marqué `[V]` (CGW : « mark a player with a crosshair » ; Icy Veins, TheGamer : « a random player » ; XIVAPI : ligne large de 6, 3 s), dégâts énormes, mortels pour la plupart des joueurs `[R]` (CGW seul). Le joueur visé ne doit pas tourner la ligne vers le groupe `[V]` (CGW, TheGamer).
- Le cristal lance aussi Bouffée d'éther (*Aetherial Surge*), un cercle à éviter : Icy Veins seul, avant 7.4 `[R]` ; l'action figure dans le bloc de 7.4 (cercle de rayon 6 autour du lanceur, 3 s) `[O]`.
- Ordre et moment des cristaux, CGW seul `[R]` : le premier est dans le renfoncement derrière le boss, à gauche pour qui entre dans la salle ; puis celui de gauche, près du boss ; puis celui de derrière, à droite ; environ tous les 25 % de la vie du boss. TheGamer : tous les 33 %. Désaccord, non tranché.
- Envoyé des enfers (*Hellssend*) : vers 30 % de sa vie, une fois le troisième cristal détruit, il se donne Bonus de dégâts (*Damage Up*) pour le reste du combat `[V]` (CGW ; TheGamer : « a damage up buff » après les trois cristaux) et lance alors Affliction quand il veut `[V]` (CGW : « at will » ; Icy Veins : « freely cast Desolation »).
- Les flaques noires posées sous les joueurs en fin de combat (*Void Pitch* chez Icy Veins, *Sea of Pitch* chez TheGamer) ont été retirées en 7.4 `[R]` (CGW ; absentes du bloc d'actions). Non reprises.
