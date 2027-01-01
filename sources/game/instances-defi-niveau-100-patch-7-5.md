# Sources — fiche d'instance : L'Anticréation et L'Anticréation (extrême)

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire et les alliés du dernier défi de l'épopée de Dawntrail (7.5). La fiche et la note carrefour n'en reprennent que ce que dit defi-niveau-100-patch-7-5-spoiler.

Deux missions du patch 7.5 : « L'Anticréation » (défi d'épopée) et « L'Anticréation (extrême) ».

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 7.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/08da97d52cca7f154f6fd1238a8744f9586bff0d/ | 2027-01-01 | 7.5 | Ajout des deux missions, accès, échange |
| Lodestone FR — 7.51 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/448694d78c2aaf2562ec9ace6aae20b08f942613/ | 2027-01-01 | 7.51 | Problèmes corrigés dans les deux combats |
| Lodestone FR — 7.55, 7.56, 7.57, 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index) ; 7.58 : `…/topics/detail/cd7e8b0606659ba1205161051924de7519399399/` | 2027-01-01 | 7.55 à 7.58 | 7.55 et 7.58 : accès et monture ; 7.56 et 7.57 n'en parlent pas |
| XIVAPI v2 (`language=fr`) | https://v2.xivapi.com/api/ | 2027-01-01 | 7.58 | Missions, quêtes, actions, effets, textes, carte |
| CGW — The Unmaking | https://ffxiv.consolegameswiki.com/wiki/The_Unmaking (`action=raw`) | 2027-01-01 | 7.5 | Combat normal, le guide le plus complet |
| CGW — The Unmaking (Extreme), A Grave Presentiment, Beacon in the Dark | https://ffxiv.consolegameswiki.com/wiki/The_Unmaking_(Extreme) (`action=raw`) | 2027-01-01 | 7.5 | Accès, butin, ordre des répliques ; les mécaniques de l'extrême y sont vides |
| Thonky — The Unmaking | https://www.thonky.com/final-fantasy-xiv/duties/the-unmaking | 2027-01-01 | mise à jour du 2026-05-20 | Combat normal, rédigé séparément de CGW |
| WTFDIG — EX8, stratégie « Hector » | https://wtfdig.info/75/ex8#hector (texte, chronologie et schémas) | 2027-01-01 | 7.5 | Extrême, résumé de la vidéo de Hector Hectorson (non regardée) |
| Seina — How to Heal Enuo EX | https://en.seinanities.com/2026/05/ffxiv-enuo-ex-healer-guide.html | 2027-01-01 | 7.5, publié le 2026-05-16 | Extrême, notes d'une personne qui joue Astromancien sur un serveur japonais |
| SSEGold — The Unmaking (Extreme) Trial Guide | https://www.ssegold.com/ffxiv-the-unmaking-extreme-trial-guide | 2027-01-01 | 7.5 | Extrême, résumé court ; site marchand, appui seulement |
| Eorzean Tavern — The Unmaking et The Unmaking (Extreme) | https://eorzeantavern.com/the-unmaking/ | 2027-01-01 | 7.58 | Suit CGW presque mot pour mot : ne compte pas comme source indépendante. La page extrême décrit le combat normal, de son propre aveu : écartée |
| Akurosia — listes des deux missions | https://ffxivguide.akurosia.org/dt/the-unmaking-extreme.html | 2027-01-01 | 7.50 | Listes d'actions et d'effets par ennemi, sans explication |

Refusées à la lecture automatique (403), donc non lues : Icy Veins (deux guides), Game8 (deux guides), Gamer Escape, MMOGah. Non regardées : les vidéos liées par CGW et WTFDIG.

## defi-niveau-100-patch-7-5-spoiler

- La base marque le nom de la mission `SPOILER` ; le titre de la page reste ce nom officiel.
- SPOILER : l'adversaire s'appelle Énuo (*Enuo*), BNpcName 14749 `[O]`. La description française de la mission le nomme et raconte d'où il vient `[O]`. L'objectif français de la quête 71008 n'a pas pu être lu dans XIVAPI (feuille de texte absente) `[?]`. Le nom et la description dévoilent la fin du chapitre : la fiche écrit « le boss ».
- SPOILER : deux alliés, Zero et Golbez, combattent à côté du groupe dans la version normale `[O]` (description, textes 45315 à 45321). La fiche écrit « un personnage allié ».
- Aucun objectif « Vaincre … » dans les textes de la mission (InstanceContentTextData 45300 à 45325) : seulement des répliques, non reprises `[O]`.
- Les armes, le totem et le barde de l'extrême portent un titre du boss (« de seigneur du néant ») : non repris dans la fiche ni dans la note.

## defi-niveau-100-patch-7-5-acces

Missions `[O]` (ContentFinderCondition) :

- 1115 « L'Anticréation » (*the Unmaking*) : niveau 100, niveau d'objet 755, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS), 60 minutes. Dans la mission aléatoire des défis (7.5) et celle des mentors.
- 1116 « L'Anticréation (extrême) » (*the Unmaking (Extreme)*) : niveau 100, niveau d'objet 770, 8 joueurs, 60 minutes. Pas dans la mission aléatoire des défis.
- Plafond d'équipement : ItemLevelSync 0 pour les deux missions. La feuille ParamGrow donne 690 au niveau 100, moins que le minimum demandé : ce que cela implique n'est pas établi `[?]`, la fiche n'en dit rien.
- Renforts : aucun `[O]`. La feuille DawnContent (missions proposées avec des Renforts ou l'Adjuration) ne contient ni 1115 ni 1116.

Accès :

- Normal : pendant la quête d'épopée 71008 « Sombre présage » (*A Grave Presentiment*), niveau 100, donnée par Thancred à Garlemald, prérequis 71007 « Deux mondes voisins » `[O]` ; son paramètre INSTANCEDUNGEON0 vaut 20108, le contenu de la mission 1115 `[O]`. Confirmé par CGW et Thonky `[V]`. CGW montre une étape de livraison après le combat `[R]`.
- Extrême : avoir terminé la quête d'épopée (nom masqué « ??? » dans la note 7.5), puis parler au ménestrel errant à Tuliyollal (11.1, 14.6) `[O]`. CGW précise les deux quêtes demandées : « Un ménestrel au Tural » (*How the West Was Sung*, 70540, donnée par ce ménestrel, prérequis 70495 « Le sentier de l'aurore » `[O]`) et « Sombre présage » `[R]`. La mission n'a pas de quête à elle : aucune entrée au catalogue du site.
- Depuis la 7.58, l'extrême se lance depuis l'outil de mission et non plus l'outil de raid `[O]`.
- Récompense : la note 7.5 cite l'échange auprès d'Uah'shepya, à Solution Neuf (8.7, 13.5) `[O]`. La monture tombe plus souvent depuis la 7.55 et la 7.58, et s'obtient depuis la 7.58 contre 99 totems `[O]` ; deux totems par victoire `[R]` (CGW, SSEGold).
- Corrections 7.51 `[O]` : boss difficile à cibler à la manette en vue aérienne ; en extrême, « Défié au combat » restait après la mort de la main, et les mains lançaient leurs actions même vaincues. Aucune mécanique changée depuis.

Carte `[O]` : `z5fd/01`, SizeFactor 400, la même pour les deux territoires (1361 et 1362). L'arène y est un disque centré (50 %, 50 %), de rayon 3,9 % de l'image, soit environ 20 unités du jeu (mesuré sur l'image `[?]`). La grande salle des ombres n'a pas de carte.

Ennemis `[O]` : grande ombre insondable (*looming shadow*, 14752), ombre insondable (*uncast shadow*, 14753), lumière perçant les ténèbres (*beacon in the dark*, 14754), main protectrice, assaillante et guérisseuse de l'ombre insondable (*protective*, *aggressive*, *soothing shadow*, 14755 à 14757), grand vortex de néant (*yawning void*, 14750), vortex de néant (*void*, 14751). La fiche appelle les deux derniers « faille » et « orbe ».

Actions `[O]` (rayon et largeur en unités du jeu ; lignes normal / extrême) :

| Anglais | Français | Lignes | Forme |
|---|---|---|---|
| Meteorain | Pluie de météorites | 49971 / 50049 | toute l'arène |
| Almagest | Almageste | 49928, 49972 / 50050 | toute l'arène ; 50050 : 9 s |
| Naught Wakes | Vitalisation du néant | 49929 / 49973 | |
| Naught Grows | Abcès du néant | 49931 à 49934 / 49975 à 49980 | normal : cercles de rayon 40 (faille) et 12 (boss) ; extrême : en plus deux anneaux, rayons extérieurs 60 et 40 |
| Naught Hunts | Poursuite du néant | 49939 / 49992 | |
| Endless Chase | Néant traqueur | 49940 / 49993 | cercle, rayon 6 |
| Naught Hunts Another | Poursuite renouvelée du néant | 49941 / — | |
| Vacuum | Vortex du néant | 49942, 49949 / 49994, 50001 | cercle final, rayon 7 |
| Silent Torrent | Flot d'énergie | 49943 à 49948 / 49995 à 50000 | bandes courbes, trois longueurs |
| Gaze of the Void | Torrents chaotiques | 49950 à 49953 / 50002 à 50005 | cônes, portée 40 |
| All for Naught | Domaine du néant | 49954 / 50010 | |
| Looming Emptiness | Grand impact de vacuité | 49955 / 49981, 49982, 50011 | |
| Empty Shadow | Impact de vacuité | 49956 / 50013 | extrême : cercle, rayon 6 |
| Nothingness | Rayon du néant | 49958 / 50017 | bande, largeur 4 |
| Lightless World | Monde sans Lumière | 49959 à 49961 / 50029 à 50031 | toute l'arène |
| Meltdown | Fusion ancestrale | 49962 à 49964 / 50040 à 50042 | cercles, rayon 5 |
| Deep Freeze | Congélation ancestrale | 49965, 49966 / 50043, 50044 | |
| Shrouded Holy | Miracle d'ombre | 49967, 49968 / 50045, 50046 | cercle, rayon 6 |
| Dimension Zero | Dimension zéro | 49969, 49970 / 50047, 50048 | bande, largeur 8 |
| Return to Nothing | Onde régressive | — / 49983 | ligne, largeur 6 |
| Great Return to Nothing | Grande onde régressive | — / 49984 | ligne, largeur 6 |
| Passage of Naught | Onde accumulatrice | — / 49985 à 49987 | bande, largeur 16 |
| Airy Emptiness | Onde diffusée | — / 50032, 50034 | cônes |
| Dense Emptiness | Onde concentrée | — / 50033, 50035 | cônes |
| Voidal Turbulence | Maelström du néant | — / 50036, 50038 | cônes |
| Drain Touch | Toucher aspirant | — / 50018 | 5 s |
| Weight of Nothing | Onde de particules haute tension | — / 50020, 50021 | bande, largeur 8 |
| Demon Eye | Œil diabolique | — / 50022, 50023 | |
| Curse of the Flesh | Malédiction pathogène | — / 50024, 50025 | |

CGW écrit « Nothingless » pour *Nothingness* et prête la même forme aux rayons des petites ombres.

Effets `[O]` : Corrosion par le néant (*Unbecoming*, 4882), Vulnérabilité augmentée (*Vulnerability Up*), Chaînes de flammes (*Chains of Condemnation*, 4562 : « subit des dégâts de feu si elle se déplace »), Réfrigération (*Freezing Up* : gelé si l'on ne bouge pas jusqu'à la fin), Défié au combat (*Gauntlet Taken*, 5357 et suivants : seules les attaques contre l'auteur du défi ont un effet), Maladie (*Disease*), Pétrification (*Petrification*). Actions des joueurs : Guérison (*Esuna*), Interjection (*Interject*).

- La forme se déduit des champs `CastType` et `Omen`, dont le sens n'est documenté par aucune source lue `[?]` : la fiche ne s'en sert que là où un guide décrit la même forme.

## defi-niveau-100-patch-7-5-normal

L'Anticréation, mission 1115. CGW et Thonky concordent sur les attaques et leur ordre.

- On peut tomber du bord dans l'arène, pas dans la salle des ombres `[R]` (CGW). Une attaque évitable donne Vulnérabilité augmentée une minute `[R]` (CGW).
- Pluie de météorites : tout le groupe `[V]`.
- Abcès du néant : flèches bleues vers une faille hors de l'arène, grand cercle autour d'elle, affiché tard ; s'en éloigner `[V]`.
- Torrents chaotiques : orbes l'un après l'autre, cônes dans le même ordre, le premier est l'orbe brillant `[V]` ; rester près du centre et suivre `[V]`. Dix orbes, les deux premières places frappées deux fois `[R]` (CGW). Sens des aiguilles d'une montre pour CGW, l'un ou l'autre pour Thonky `[?]` : la fiche dit « suivez le tour ». Cônes de 45° : déduit de dix orbes dont deux se superposent `[?]`.
- Congélation ancestrale : marques sur les deux tanks, loin des autres `[V]` ; deux coins voisins `[R]` (Thonky).
- Poursuite du néant : deux joueurs reliés à deux orbes qui les suivent en semant des cercles ; courir ; puis deux autres joueurs `[V]`. Ces cercles ne donnent pas Vulnérabilité augmentée `[R]` (CGW).
- Miracle d'ombre : se regrouper sur le joueur marqué `[V]` ; un soigneur pour CGW, un joueur au hasard pour Thonky `[?]`.
- Fusion ancestrale : des ronds au sol, puis un cercle sur chacun, s'écarter `[V]` ; les ronds naissent sous les joueurs `[R]` (CGW).
- Vortex du néant : bandes courbes, puis une explosion en cercle au bout de chacune `[V]` ; huit bandes, orbe noir au bout `[R]` (CGW). Chercher l'endroit où les bouts sont loin les uns des autres `[R]` (Thonky).
- Domaine du néant : passage aux ombres `[V]`. S'éloigner de la marque de proximité, tuer vite les ennemis pour garder la jauge basse, suivre la lumière jusqu'à la lumière perçant les ténèbres `[V]`. Grande ombre à l'impact, reliée au tank principal, petites ombres sous les ronds, vaincu à 100, Corrosion par le néant `[R]` (CGW).
- Monde sans Lumière : six coups ; s'abriter derrière l'allié (SPOILER : Zero, zone *Passage of Arms*) `[R]` (CGW ; Eorzean Tavern le répète ; Thonky n'en parle pas).
- Retour : Abcès du néant autour du boss, puis du boss et d'une faille, puis des deux failles déplacées par Vitalisation du néant ; le cercle est au bout des flèches `[V]`. Aller au bord pour les deux failles `[R]` (Thonky). Deuxième faille à l'opposé de la première `[R]` (CGW). Almageste : tout le groupe `[V]`.
- Dimension zéro : ligne à partager, plusieurs coups `[V]`, trois `[R]` (CGW). Puis tout se répète `[R]` (CGW).
- Positions des schémas : aucune source ne donne de coordonnées ; seuls repères lus, le centre, le bord, les coins. Tout est placé en exemple `[?]`.

## defi-niveau-100-patch-7-5-extreme

L'Anticréation (extrême), mission 1116. WTFDIG et Seina écrivent séparément (l'un d'après une vidéo américaine, l'autre d'après des groupes japonais) et concordent sur l'ordre des attaques.

- Places fixes, partenaires et groupes de quatre `[V]` (WTFDIG, SSEGold).
- Abcès du néant : cercle, loin de la faille ; anneau, près d'elle `[V]` (WTFDIG, Seina ; SSEGold : « donut or circle »). Onde régressive : un orbe, les deux tanks devant ; deux orbes, un groupe de quatre par orbe avec un tank devant `[R]` (WTFDIG), et deux liens partagent le groupe en deux `[V]` (Seina).
- Fusion ancestrale : serrés au centre jusqu'à la fin de l'effet, puis courir `[V]` (WTFDIG, Seina, SSEGold). Les guides l'appellent *Pyretic* ; le jeu montre Chaînes de flammes (*Chains of Condemnation*) dans la liste d'Akurosia `[R]`, qui ne punit que le mouvement `[O]`. Places fixes ensuite `[R]` (WTFDIG).
- Onde diffusée : par deux, dans les diagonales ; Onde concentrée : par quatre, sur les soigneurs, ouest et est `[V]` (WTFDIG ; Seina : cônes partagés à quatre ou à deux). Quatre cônes et deux cônes `[R]` (schémas de WTFDIG).
- Torrents chaotiques : cônes, puis orbes au bord, jaunes d'abord, violets ensuite `[V]` (WTFDIG, Seina). Les deux premiers orbes, plus gros, pour les tanks ; puis dans le sens des aiguilles d'une montre soigneurs, mêlée, distance, comptés pour chaque couleur ; les deux joueurs du rôle ensemble ; attendre la fin de Vulnérabilité augmentée `[R]` (WTFDIG), prise par rôle `[V]` (SSEGold). Deux orbes voisins à la fois tuent `[R]` (Seina).
- Vortex du néant : à l'opposé de la bande courte, près du centre `[V]` (WTFDIG, Seina). Une onde suit `[V]`.
- Congélation ancestrale : tanks à l'écart `[V]` ; tout le monde bouge jusqu'à la fin de l'effet `[V]` (WTFDIG, Seina, description de Réfrigération). Les tanks sont au nord-ouest et au nord-est sur le schéma de WTFDIG, au sud-ouest et au nord-ouest dans son texte `[?]` : la fiche dit « un coin ».
- Ombres. Un choc qui repousse, puis la grande ombre `[V]` (WTFDIG, SSEGold). Maelström du néant : quatre tours `[V]` (SSEGold, WTFDIG) ; quatre joueurs marqués d'un cône, à placer entre les tours, les quatre autres une tour chacun `[R]` (schéma de WTFDIG) ; se tenir entre les marques pour ne pas toucher les tours `[V]` (Seina). Marqués DPS sur le schéma de WTFDIG, tours aux DPS pour Seina `[?]` : la fiche ne dit pas quel rôle. Deux séries `[R]` (WTFDIG).
- Mains : une par rôle, Toucher aspirant (tank), Malédiction pathogène (soigneur), Œil diabolique (DPS) `[V]` (WTFDIG, SSEGold). Interrompre, retirer l'effet, éviter le regard `[R]` (WTFDIG). Le regard peut aussi pétrifier tanks et soigneurs mal tournés `[R]` (Seina, qui l'écrit avec réserve). Défié au combat `[O]`.
- Lumière perçant les ténèbres à vaincre aussi en extrême `[V]` (CGW, SSEGold). Temps limité, environ deux minutes `[R]` (WTFDIG).
- Monde sans Lumière : plusieurs coups très forts, à couvrir de soins et de protections `[V]` (Seina, SSEGold). Aucune source ne parle d'un abri en extrême `[?]` : la fiche n'en promet pas.
- Double Abcès du néant : boss et faille, cercle ou anneau chacun `[V]` (WTFDIG, Seina).
- Vitalisation du néant : rayons `[V]` (WTFDIG, SSEGold, Seina). Deux petites boules : rayons sur les côtés, milieu libre ; une grosse boule : rayon au milieu, aller vers la paire `[V]` (Seina ; schémas de WTFDIG). Deux salves `[V]`.
- Miracle d'ombre : quatre et quatre, ouest et est, au bord du cercle du boss `[V]` (WTFDIG, Seina).
- Dimension zéro : trois coups, puis quatre `[R]` (Seina) ; sur les soigneurs `[R]` (SSEGold). Aucune place donnée : pas de schéma.
- Vortex du néant puis Fusion ancestrale à la suite `[V]` (WTFDIG, Seina), Sprint conseillé `[R]` (Seina). Torrents chaotiques puis Almageste ensuite `[V]`.
- Poursuite du néant avec les rayons : au milieu jusqu'à leur passage, puis courir le long du bord ; seconde salve par le milieu ; puis une onde ; le tout deux fois `[R]` (WTFDIG), confirmé dans ses grandes lignes par Seina et SSEGold `[V]`. Sens de la course `[?]` : des aiguilles d'une montre pour WTFDIG (qui propose aussi une variante), l'inverse dans la stratégie de SSEGold, qui note que beaucoup de groupes prennent le premier ; Seina n'en donne pas.
- Fin : ordre identique chez WTFDIG et Seina `[V]`. Dernière Almageste fatale `[V]` (CGW, réplique ; WTFDIG ; Seina), à onze minutes `[R]` (SSEGold).
- Positions des schémas : relevées à l'œil sur ceux de WTFDIG et ramenées à l'échelle de l'arène `[?]`.
