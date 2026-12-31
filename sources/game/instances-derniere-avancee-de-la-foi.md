# Sources — fiche d'instance : La Dernière avancée de la Foi et L'ire de Nidhogg

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme la forme que prend l'adversaire à mi-combat (épopée 3.3). La fiche et la note carrefour n'en reprennent que ce que dit avancee-spoiler.

Deux missions distinctes : « la Dernière avancée de la Foi » (défi d'épopée, patch 3.3) et « l'ire de Nidhogg » (sa version extrême, patch 3.3).

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — toutes les notes de mise à jour de l'index officiel (136 pages, 2.1 à 7.58) | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ ; la 6.3 : `…/topics/detail/effe38bb429b553455582b9091a34d22bce2af9a/` ; la 3.3 : `…/topics/detail/3b69361ee7d71a0e4b4eedc153aee74ac5960ec4` | 2026-12-31 | 2.1 à 7.58 | Recherche de « avancée de la Foi » et « ire de Nidhogg » : voir avancee-refonte |
| CGW — The Final Steps of Faith | https://ffxiv.consolegameswiki.com/wiki/The_Final_Steps_of_Faith (lu en texte brut, `action=raw`) | 2026-12-31 | non daté | Quatre phases |
| Thonky — The Final Steps of Faith, Trial Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-final-steps-of-faith | 2026-12-31 | page non datée | Quatre phases, seuils |
| Guide Strats — The Final Steps of Faith (Unlock + Trial Guide) | https://guidestrats.com/ffxiv-the-final-steps-of-faith/ (copie de la Wayback Machine de 2023) | 2026-12-31 | vers 2022-2023 | Ordre des attaques |
| Gamer Escape — The Final Steps of Faith | https://ffxiv.gamerescape.com/wiki/The_Final_Steps_of_Faith (copie de la Wayback Machine de 2024) | 2026-12-31 | 7.1 environ (liste des défis) | Quatre phases ; noms d'attaques en partie inventés par la page |
| gameranbu — ニーズヘッグ征竜戦 | https://gameranbu.jp/ff14/eabc49e5d9fcec33d66a | 2026-12-31 | 2020-09-09 | Guide japonais, indépendant des précédents |
| IGGM — How To Fight Nidhogg | https://iggm.com/news/ffxiv-how-to-fight-nidhogg-in-final-steps-of-faith-trial | 2026-12-31 | 2025-01-20 | Texte de boutique, peu fiable (invente un point de reprise payant) : ne sert jamais seul |
| CGW — The Minstrel's Ballad: Nidhogg's Rage | https://ffxiv.consolegameswiki.com/wiki/The_Minstrel%27s_Ballad:_Nidhogg%27s_Rage (`action=raw`) | 2026-12-31 | non daté | Déroulé complet de l'extrême, tableaux de rotation |
| Guide Strats — Minstrel's Ballad: Nidhogg's Rage | https://guidestrats.com/ffxiv-minstrels-ballad-nidhoggs-rage/ (copie de la Wayback Machine de 2023) | 2026-12-31 | vers 2022-2023 | Six phases, places |
| gameranbu — 極ニーズヘッグ征竜戦 | https://gameranbu.jp/ff14/e191489953176a602d43 | 2026-12-31 | 2020-09-16 | Guide japonais de l'extrême |
| Tuufless — FFXIV Elemental Raid Macros, Nidhogg EX | https://ffxiv.tuufless.com/3.0_heavensward/extreme_trials/nidhogg (copie de la Wayback Machine de 2023) | 2026-12-31 | époque du patch 3.3 (la page dit que seuls les repères A, B, C existaient) | Aide-mémoire des places (serveurs japonais) |
| CGW — Nidhogg's Rage (quête), An End to the Song (quête) | https://ffxiv.consolegameswiki.com/wiki/Nidhogg%27s_Rage , `…/An_End_to_the_Song` (`action=raw`) | 2026-12-31 | 3.3 | Déblocages |
| XIVAPI v2 : ContentFinderCondition, ContentFinderConditionTransient, InstanceContent, InstanceContentTextData, DawnContent, ParamGrow, Quest, Action, Status, BNpcName, Map (en, fr) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/r1fe/00` | 2026-12-31 | 7.58 | Noms officiels, missions, descriptions, Renforts, tailles des attaques |

Illisibles : GameSkinny et Siliconera (page de protection), Gamer Escape en direct (protégé). Gamer Escape n'a pas de stratégie pour l'extrême. Non vues : les vidéos liées par les wikis.

## avancee-spoiler

- Aucun nom n'est masqué par « ??? » dans les textes lus `[O]`. Les lignes InstanceContentTextData communes aux deux missions (12600 à 12609) ne contiennent pas d'objectif « Vaincre … » : seulement des répliques, qui racontent l'histoire (non reprises).
- La description française de la mission 169 nomme « Nidhogg » `[O]` ; celle de la mission 170 aussi `[O]`. La fiche écrit donc « Nidhogg », et rien d'autre de ces descriptions.
- SPOILER : après les ombres, Nidhogg prend une forme humaine, le corps d'un personnage connu (nommé par Guide Strats et IGGM). La fiche écrit « il change de forme ».
- Ce que le jeu montre de lui-même et que le site ne peut pas taire : le nom de la mission extrême (« l'ire de Nidhogg »). La quête française de l'extrême, « La ballade de l'Avancée de la Foi », ne nomme pas l'adversaire ; son nom anglais (*Nidhogg's Rage*), si.
- Les notes officielles de la 3.3 masquent le nom de la quête de déblocage du défi d'épopée (« Avoir fini la quête "???" ») `[O]`. Le site affiche ce nom, comme pour les autres défis d'épopée.

## avancee-refonte

- Combats non refaits `[O]`. La seule retouche est celle de la 6.3 : « Les indices visuels associés à certains mécanismes ont été modifiés dans les missions suivantes », liste où figurent les deux missions. Les notes ne disent pas quelles attaques. Un guide plus ancien peut donc décrire un marqueur qui a changé d'aspect (flèche ou cercle) : la fiche décrit la marque par ce qu'elle demande.
- Le reste des mentions officielles : ajout (3.3), Écho (3.4), accès par l'outil de raid (3.4), hauts faits (3.3, 3.5) et récompenses (3.57, 4.36, 5.55, 6.0) `[O]`.
- Les territoires 559 (`r1fe`) et 566 (`r1fe_2`) ne portent pas le suffixe `_re` des combats refaits `[O]`.
- Renforts : aucun `[O]`. La feuille DawnContent (missions proposées avec des Renforts ou l'Adjuration) ne contient ni la mission 169 ni la 170.

## avancee-noms

Missions `[O]` :

- 169 « la Dernière avancée de la Foi » (*the Final Steps of Faith*) : niveau 60 (synchronisé à 60), niveau d'objet 205, pas de plafond d'équipement propre à la mission (ItemLevelSync 0), mais le niveau 60 en impose un, 270 (ParamGrow 60, ItemLevelSync), 8 joueurs (2 tanks, 2 soigneurs, 4 DPS), 60 minutes. Dans la mission aléatoire des défis.
- 170 « l'ire de Nidhogg » (*the Minstrel's Ballad: Nidhogg's Rage*) : niveau 60, niveau d'objet 220, 8 joueurs, 60 minutes. Pas dans la mission aléatoire des défis.

Carte `[O]` : `r1fe/00` pour les deux, SizeFactor 400. L'arène y est un carré centré (50 %, 50 %), de 45,7 à 54,3 % de l'image, soit environ 44 unités du jeu de côté (mesuré sur l'image `[?]`, cohérent avec CGW : la bande de Cautérisation, large de 22 `[O]`, couvre la moitié de l'arène).

Quêtes `[O]`, genre « Guerre du chant des dragons - Épilogue » pour les trois premières :

- 67781 « Unis face au mal » (*An End to the Song*), niveau 60, donnée par Aymeric, prérequis 67780 « L'épreuve du dragon sacré ».
- 67782 « Visite au manoir », prérequis 67781.
- 67783 « Un chant pour l'avenir » (*Litany of Peace*), donnée par Aymeric, prérequis 67782.
- 67825 « La ballade de l'Avancée de la Foi » (*Nidhogg's Rage*), niveau 60, Mor Dhona, donnée par Alys, prérequis 67783 ; ouvre l'InstanceContent 20040 (mission 170).

Ennemis `[O]` : brobinyak des ombres (*shadow brobinyak*, 4960), falak des ombres (*shadow falak*, 4961), allosaure des ombres (*shadow dragon*, 4959), griffe de Nidhogg (*Nidhogg's claw*, 4962), croc de Nidhogg (*Nidhogg's fang*, 4963).

Actions `[O]` (tailles en unités du jeu ; séries 6298 à 6320 et 6037 à 6076) :

| Anglais | Français | Lignes | Taille |
|---|---|---|---|
| the Scarlet Whisper | Souffle écarlate | 6298 / 6037 | cône, rayon 10, sans incantation |
| Deafening Bellow | Cri assourdissant | 6299 / 6038, 6076 | toute l'arène ; 6076 : 10 s |
| Cauterize | Cautérisation | 6300 / 6039 | bande de 80 sur 22 ; 3,5 s / 4,5 s |
| Touchdown | Atterrissage | 6301 / 6040 | toute l'arène |
| Horrid Roar | Rugissement horrible | 6302 / 6042, 6043 | cercle, rayon 6 ; 3,5 s |
| Hot Wing | Aile calorifique | 6303 / 6044, 6045 | rectangle de 28 sur 62 ; 4 s |
| Hot Tail | Queue calorifique | 6304 / 6046, 6047 | bande de 62 sur 16 ; 4 s |
| Electric Predation | Prédation électrique | 6305 / 6048 | cône, rayon 8 |
| the Serpent's Apple | Lacération sauvage | 6306 / 6051 | cône, rayon 8 |
| Original Sin | Péché originel | — / 6052 | |
| Ripper Claw | Griffe éventreuse | 6307 / 6053 | cône, rayon 5, 3,5 s |
| Fireball | Boule de feu | — / 6054 | cercle, rayon 6, 3,5 s |
| Bone Shaker | Secousse de carcasse | — / 6056 | toute l'arène |
| Mortal Chorus | Chant mortel | 6320 / 6282 | toute l'arène |
| Final Chorus | Chant ultime | 6308 / 6057, 6058 | toute l'arène |
| Drachenlance | Drachenlance | 6314 / 6069 | cône, rayon 10, sans incantation |
| Ala Morn | Ala Morn | 6313 / 6068 | une cible, 4 s |
| High Jump | Grand saut | 6311 / 6062 | cercle, rayon 8 |
| Super Jump | Super saut | 6318 / 6106 | 9 s |
| Geirskogul | Geirskögul | 6312 / 6066 | bande de 62 sur 8 ; 3 s |
| Soul Tether | Bride de l'âme | — / 6067 | cercle, rayon 5 |
| Flare Star | Astre flamboyant | 6309 / 6060 | cercle, rayon 5 |
| Eye of the Tyrant | Œil du tyran | 6310 / 6061 | cercle, rayon 6, 5 s |
| Darkdragon Dive | Piqué du dragon sombre | — / 6063 à 6065 | cercle, rayon 5, 5 s ; 6065 : toute l'arène |
| Bloodrage | Foudre du ressentiment | 6506, 6507 | toute l'arène |
| Akh Morn | Akh Morn | 6315, 6316 / 6072, 6073 | cercle, rayon 6, 5 s |
| Flame Blast | Fournaise | 6317 / 6075 | bande de 50 sur 17 ; 10,5 s |

- Que la série 6298 soit celle de l'épopée et la série 6037 celle de l'extrême est une déduction (Péché originel, Boule de feu, Bride de l'âme et le long Cri assourdissant, propres à l'extrême d'après les guides, ne sont que dans la seconde) `[?]`. La série de l'épopée contient aussi Astre flamboyant et Œil du tyran, qu'aucun guide de l'épopée ne décrit `[?]` : non repris.
- Le sens du champ `CastType` (cône, bande…) n'est documenté par aucune source lue `[?]` : la fiche ne s'en sert que là où les guides décrivent la même forme.
- L'action s'appelle « Fournaise » (*Flame Blast*) ; Guide Strats l'appelle « Sable Price » dans l'extrême, nom d'une autre attaque.

Effets `[O]` : Croc de Nidhogg (*Fangbound*, 1111 : « Les dégâts subis sont transmis aux crocs de Nidhogg et les revitalisent »), Griffe de Nidhogg (*Clawbound*, 1110 : « Les dégâts subis sont transmis aux griffes de Nidhogg et leur sont également infligés »), Haine amère (*Bitter Hate*, 1066 : « d'importants dégâts s'il est accumulé 8 fois »), Hystérie (*Hysteria*), Maladie (*Disease*), Malus de dégâts (*Damage Down*), Saignement (*Bleeding*), Brûlure (*Burns*).

## avancee-normal

La Dernière avancée de la Foi, mission 169.

- Déblocage `[V]` (CGW, Thonky, Guide Strats, IGGM) : pendant la quête « Unis face au mal ». Pas de Renforts `[O]`.
- Souffle écarlate : cône devant lui, sur le tank ; dos au groupe `[V]` (Thonky, Guide Strats, gameranbu, Gamer Escape). Sans signe au sol `[V]` (gameranbu, IGGM).
- Cri assourdissant : tout le groupe, inévitable `[V]` (tous) ; parfois deux fois de suite `[V]` (CGW, Guide Strats).
- Rugissement horrible : cercles sous plusieurs joueurs `[V]` (tous) ; explosion rapide `[V]` (gameranbu ; Thonky : une lueur au sol prévient juste avant).
- Aile calorifique : tout sauf la ligne de la tête à la queue `[V]` (CGW, Thonky, Guide Strats, gameranbu, Gamer Escape). Gamer Escape seul cite Queue calorifique dès la première forme `[R]` : non repris.
- Se regrouper dans son dos rend l'esquive plus facile `[R]` (Gamer Escape).
- Cautérisation : il s'envole au bord, puis une large bande part devant lui, avec des cercles en même temps `[V]` (CGW, Thonky, Guide Strats, Gamer Escape). Attendre au centre `[R]` (CGW). Largeur : la moitié de l'arène d'après la taille de l'action `[O]` et CGW (extrême) ; un tiers pour Gamer Escape. Atterrissage blesse tout le groupe `[V]` (Guide Strats, gameranbu, IGGM).
- Ombres : à 75 % `[V]` (Thonky, Guide Strats, Gamer Escape ; 70 % pour IGGM). Deux se retiennent, une par tank `[V]` ; tournées vers l'extérieur, une de chaque côté `[V]` (CGW, gameranbu). L'allosaure ne se retient pas et frappe au hasard, bras levé en guise de signe, Malus de dégâts `[V]` (CGW, Thonky, Guide Strats, gameranbu). Un soigneur par tank `[R]` (CGW). Le tuer en premier `[V]` (Gamer Escape, IGGM) ; CGW, Thonky, Guide Strats et gameranbu ne donnent pas d'ordre. Gamer Escape lui prête aussi des boules de feu, que gameranbu exclut `[?]` : non repris.
- Chant mortel puis Chant ultime (forte attaque de groupe) `[V]` (Thonky, Guide Strats, gameranbu) ; projection `[V]` (Thonky, gameranbu, CGW). Ombre restante : le groupe est vaincu `[V]` (CGW, gameranbu, Gamer Escape). CGW parle de huit cercles à ce moment, sans effet utile `[R]` : non repris.
- Ala Morn (gros coup sur le tank), Drachenlance (cône devant), Geirskögul (bande vers un joueur au hasard) `[V]` (Thonky, Guide Strats, gameranbu, CGW).
- Grand saut : plusieurs joueurs marqués (cinq pour gameranbu et Gamer Escape `[V]`), au bord ; flaque qui fait saigner `[V]` (CGW, Thonky, Guide Strats, gameranbu, Gamer Escape). gameranbu : il s'envole avant.
- Super saut : dégâts selon la distance, avec plusieurs Geirskögul `[V]` (Thonky, gameranbu, IGGM ; Guide Strats, Gamer Escape).
- Dernière forme : à 25 % (Thonky), 30 % (IGGM) `[?]` : la fiche écrit « vers 25 % ». Foudre du ressentiment, puis Rugissement horrible et Cautérisation `[V]` (Thonky, Guide Strats, IGGM ; gameranbu met les yeux après l'atterrissage).
- Akh Morn : marque de regroupement, plusieurs coups ; rester jusqu'au bout `[V]` (CGW, Thonky, gameranbu, Gamer Escape, Guide Strats). Un coup de plus à chaque fois `[V]` (CGW, Gamer Escape). Joueur marqué mort : un autre est visé `[V]` (Thonky, Gamer Escape). Remettre Nidhogg dos au groupe après `[R]` (CGW).
- Fournaise : trois boules, explosion en croix, se mettre en diagonale `[V]` (CGW, Thonky, gameranbu, Gamer Escape, IGGM). Côte à côte dans une même case d'une grille de trois sur trois `[R]` (Gamer Escape) ; au centre ou dans un coin `[R]` (Guide Strats). Quatre coins sûrs quand elles sont au centre `[R]` (gameranbu ; la forme des croix va dans ce sens).
- Aile calorifique puis aussitôt Queue calorifique `[V]` (CGW, Thonky, gameranbu, IGGM, Guide Strats).
- Positions des schémas : seuls le centre, les bords, les deux côtés des ombres et la ligne de Nidhogg viennent des sources ; le reste est placé en exemple `[?]`. La largeur exacte de la ligne sûre d'Aile calorifique est supposée égale à celle de Queue calorifique (16) `[?]`.

## avancee-extreme

L'ire de Nidhogg, mission 170. CGW, Guide Strats et gameranbu sont rédigés séparément et concordent sur le déroulé ; Tuufless donne les places.

- Déblocage `[O]` (données) `[V]` (CGW, Guide Strats, gameranbu) : Alys, Mor Dhona, après « Un chant pour l'avenir ». Parler au ménestrel errant suffit `[V]` (CGW : « Completion of this extreme trial is not required to complete the quest » ; Guide Strats).
- Répartir les places avant de commencer `[V]` (CGW pour les tours et les coins, Guide Strats, Tuufless).
- Première forme, jusqu'à 80 % `[V]` (CGW, Guide Strats). Tenir au centre `[R]` (Guide Strats). Souffle écarlate et Cri assourdissant alternent `[V]` (CGW, Guide Strats, gameranbu). Garder ses bonus pour les ombres `[R]` (gameranbu).
- Cautérisation, deux fois, avec Rugissement horrible : cercles au sol (Hystérie), puis marques sur quatre joueurs, inévitables `[V]` (CGW, Guide Strats, gameranbu ; quatre : Guide Strats, gameranbu). Se regrouper, puis s'écarter `[V]` (Guide Strats ; CGW : s'écarter). Bande sur une moitié `[V]` ou le milieu `[R]` (Guide Strats). Première fois du nord ou de l'est, seconde du sud ou de l'ouest `[R]` (gameranbu) : non repris.
- Aile et queue : ordre au hasard, la seconde est l'autre `[V]` (CGW, gameranbu ; Guide Strats : « Hot Wing or Hot Tail »). Rugissement horrible entre les deux `[V]` (Guide Strats, gameranbu).
- Ombres : brobinyak à l'ouest, falak à l'est `[V]` (CGW, Tuufless), allosaure au nord `[V]` (CGW, Tuufless). Ordre brobinyak, falak, allosaure `[V]` (CGW, Guide Strats, gameranbu, Tuufless). Fragilité physique ou magique qui s'accumule, trois coups mortels `[V]` (Guide Strats ; gameranbu pour le falak et « plusieurs fois » pour le brobinyak). Échange sur le falak après le brobinyak `[V]` (CGW, Guide Strats) ; après le deuxième coup du falak pour gameranbu. Péché originel, Maladie `[V]` (CGW, Guide Strats). Quel tank prend quelle ombre : le principal au brobinyak pour Guide Strats, le second pour Tuufless et gameranbu `[?]` : la fiche ne tranche pas. Limite de 90 s `[R]` (CGW).
- Allosaure : Griffe éventreuse (bras levé), Boule de feu sur le plus éloigné, Malus de dégâts `[V]` (CGW, Guide Strats, gameranbu). Il se cambre avant la boule `[R]` (Guide Strats). Joueur éloigné : soigneur `[V]` (Tuufless ; Guide Strats : DPS à distance ou soigneur). Rugissement (Secousse de carcasse) : tous fragilisés, ses attaques deviennent mortelles `[V]` (CGW, vers 60 % de sa vie ; Guide Strats).
- Chant mortel (projection) et Chant ultime ; une ombre en vie : groupe K.-O. `[V]` (CGW, gameranbu, Guide Strats).
- Forme suivante, de 80 à 40 %. Drachenlance, Ala Morn `[V]`. Grand saut sur quatre joueurs, jamais les tanks `[V]` (gameranbu ; CGW : « non-tank players » ; Guide Strats : quatre), au bord `[V]` (CGW ; au sud pour Guide Strats `[R]`) ; flaques qui font saigner `[V]`. Geirskögul depuis les flaques `[V]` (CGW, gameranbu) et depuis Nidhogg `[R]` (CGW).
- Bride de l'âme : lien pris par le second tank, loin du groupe `[V]` (CGW, Guide Strats, gameranbu). Sur un ou deux soigneurs pour CGW, un joueur au hasard pour les deux autres `[?]` : la fiche écrit « souvent un soigneur ». Couleur violette `[R]` (Guide Strats) : non repris.
- Croc et griffe : croc bleu, griffe rouge, trois joueurs chacun `[V]` (CGW, Guide Strats, gameranbu). Bleu : tout dégât reçu soigne le croc ; rouge : les dégâts reçus passent à la griffe `[O]` (descriptions des effets) `[V]`. Griffe invulnérable `[V]` (CGW ; Guide Strats). Tank relié en bleu : échange `[V]` (CGW, Guide Strats, gameranbu dans son texte ; son tableau dit « rouge », en contradiction avec lui-même). Pour CGW le tank principal est toujours en bleu `[R]`. Explosion : groupe K.-O. `[V]` (CGW, Guide Strats). Liens redistribués une fois `[V]` (CGW, Guide Strats).
- Astres flamboyants : boules bleues à toucher par les rouges `[V]` (CGW, Guide Strats) ; elles avancent lentement vers le croc `[R]` (CGW).
- Œil du tyran : regroupement du joueur marqué et des rouges, loin du croc `[V]` (CGW, Guide Strats) ; les deux bleus non marqués restent dehors `[R]` (CGW). Joueur marqué : un bleu (CGW, gameranbu) ou un joueur sans lien (Guide Strats) `[?]` : la fiche dit quoi faire dans les deux cas.
- Quatre tours aux diagonales, au moins un joueur dans chacune `[V]` (CGW, Guide Strats, gameranbu) ; vide : tout le groupe est blessé `[R]` (gameranbu) ; action 6065 sur toute l'arène `[O]`. Tanks et deux DPS `[V]` (CGW ; Guide Strats : tanks au nord-ouest et au nord-est, DPS au sud) ; les quatre DPS pour Tuufless `[?]`. Flaques de feu `[R]` (CGW). Les deux soigneurs marqués `[V]` (CGW, Guide Strats, Tuufless) : dans les coins nord pour Guide Strats, près d'un tank pour CGW, entre les tours vers l'ouest et l'est pour Tuufless `[?]`. Nidhogg inattaquable `[R]` (gameranbu).
- Puis quatre Grand saut, deux liens sur les soigneurs, Geirskögul, et Super saut sur l'une des marques : partir à l'opposé `[V]` (CGW, Guide Strats, gameranbu). Puis Drachenlance, Ala Morn `[V]` (CGW, Guide Strats).
- Passage direct à la dernière forme à 40 % `[V]` (CGW, Guide Strats). Foudre du ressentiment `[V]`. Cautérisation avec marques : tous les joueurs pour CGW, six pour gameranbu `[?]`.
- Akh Morn : un coup de plus à chaque fois `[V]` (CGW, Guide Strats, gameranbu) ; nombre de départ divergent (quatre ou cinq) `[?]`. Haine amère : K.-O. à 8 `[V]` (CGW, Guide Strats ; description `[O]`) ; échange à 5 ou 6 (CGW), 4 ou 5 (Guide Strats) : la fiche écrit « vers 5 » ; après Akh Morn `[R]` (Guide Strats).
- Fournaise, deux cas qui alternent `[V]` (CGW, Guide Strats, gameranbu) :
  1. Deux groupes de boules dans des coins opposés, puis un au centre `[V]` (Guide Strats ; gameranbu : six au bord puis trois au centre ; CGW : le tour puis le centre). Aile calorifique et cercles au sol, aller au centre, puis aux coins avec les marques `[V]` (CGW, Guide Strats). Par deux dans chaque coin `[V]` (Tuufless ; Guide Strats : deux par flanc).
  2. Centre, coin, coin opposé `[V]` (gameranbu, Guide Strats ; CGW : diagonale, dans l'ordre d'apparition). Attendre dans le dernier coin, puis au centre `[V]` (CGW, Guide Strats), puis un bord sûr pour la dernière croix et Queue calorifique, tournée vers un joueur au hasard `[R]` (CGW ; Guide Strats : les flancs de Nidhogg). Que ce bord soit voisin du deuxième coin se déduit de la forme des croix `[?]`.
- Limite de 11 minutes, puis Cri assourdissant qui vainc le groupe `[R]` (CGW ; l'action 6076, longue de 10 s `[O]`, va dans ce sens).
- Non repris : le combat en solo ou sans synchronisation (Guide Strats).
- Positions des schémas : l'ouest, l'est et le nord des ombres, les tours, les marques au sud, les cases des boules et les quatre coins viennent des sources ci-dessus. Les armes, les astres, les bandes, le bord des plongeons et le point d'impact sont placés en exemple `[?]`.
