# Sources — fiche d'instance : Le Répons final et Le Répons final (extrême)

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire du dernier combat de l'épopée d'Endwalker (6.0). La fiche et la note carrefour n'en reprennent que ce que dit defi-niveau-90-patch-6-0-spoiler.

Deux missions : « le Répons final » (patch 6.0, défi d'épopée) et « le Répons final (extrême) » (patch 6.1).

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2027-01-01 | 6.1 | Ajout de l'extrême, accès, échange ; Écho de la version normale |
| Lodestone FR — 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2027-01-01 | 6.2 | Extrême déplacé vers l'outil de mission, Écho de l'extrême |
| Lodestone FR — 6.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/effe38bb429b553455582b9091a34d22bce2af9a/ | 2027-01-01 | 6.3 | Monture plus fréquente, échange contre 99 totems |
| Lodestone FR — 6.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/90af3dab13baa2713fc9f0ae37e658422e0d2bf6/ | 2027-01-01 | 6.5 | Version normale synchronisée au niveau d'objet 570 |
| Lodestone FR — toutes les autres notes de 6.0 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index) | 2027-01-01 | 6.0 à 7.58 | Recherche du nom de la mission : aucun changement du combat |
| XIVAPI v2 (`language=fr` et `en`) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/u5fb/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Missions, quêtes, actions, effets, carte |
| CGW — The Final Day | https://ffxiv.consolegameswiki.com/wiki/The_Final_Day (`action=raw`) | 2027-01-01 | 6.0, historique 6.5 | Combat normal |
| CGW — The Minstrel's Ballad: Endsinger's Aria | https://ffxiv.consolegameswiki.com/wiki/The_Minstrel's_Ballad:_Endsinger's_Aria (`action=raw`) | 2027-01-01 | 6.1 | Extrême : attaques, chronologie, explications |
| Thonky — The Final Day | https://www.thonky.com/final-fantasy-xiv/duties/the-final-day | 2027-01-01 | 6.0 | Combat normal, rédigé séparément |
| Game8 (japonais) — défi normal | https://game8.jp/ff14/417150 | 2027-01-01 | 6.0, page mise à jour le 2026-09-07 | Combat normal, captures |
| Game8 (japonais) — défi extrême | https://game8.jp/ff14/446913 | 2027-01-01 | 6.1, page mise à jour le 2026-09-28 | Extrême, schémas d'arène relevés, chronologie |
| Elemental Raid Macros | https://meynananeytha.github.io/FFXIV-Elemental-Raid-Macros/6.0_endwalker/extreme_trials/endsinger/ | 2027-01-01 | 6.1 | Extrême : reprend la macro de Game8 (ce n'est donc pas une source indépendante pour les placements) ; règle des cinq têtes, d'après un autre guide |
| BossMod (code source) | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker (T03, Ex3) | 2027-01-01 | — | Formes, tailles, repoussement, ordre des attaques, plan de l'arène |

Non lue : Icy Veins (refuse la lecture automatique, 403). Non regardées : les vidéos liées par CGW.

## defi-niveau-90-patch-6-0-spoiler

- La base marque le nom de la mission `SPOILER` ; la fiche porte `titre_revelateur: true` et un `slug` neutre. Le titre anglais de l'extrême contient le nom du boss.
- SPOILER : l'adversaire s'appelle la chantre de l'anéantissement (*the Endsinger*), BNpcName 10448 `[O]`. Son nom et la description de la mission racontent l'histoire : la fiche écrit « le boss ».
- SPOILER : le nom du lieu (« Orée de la fin »), celui de la quête (« Arpenteur des finitudes », *Endwalker*) et les alliés qui parlent pendant le combat ne sont pas cités dans la fiche.
- SPOILER : en normal, la scène après le deuxième compte à rebours (les alliés rendent des forces au groupe) n'est pas racontée ; la fiche dit seulement que le combat continue.
- L'ennemi de la jauge s'appelle Kakodaimon (CGW, Game8) : la fiche écrit « un autre ennemi ».
- Attaques décrites sans leur nom, ou sans leur nom anglais, parce qu'il dit qui est le boss ou ce qu'il veut : Ultime destin (*Ultimate Fate*), Chaînes du désespoir (*Grip of Despair*), Chronique tourmentante (*Despair Unforgotten*), Chœur aporétique (*Twinsong's Aporrhoia*), Antienne aporétique (*Endsong's Aporrhoia*). Les effets Tourment… citent un personnage dans leur description.
- Le nom du totem de l'extrême (« Totem des finitudes ») n'est pas repris.

## defi-niveau-90-patch-6-0-acces

Missions `[O]` (ContentFinderCondition) :

- 796 « le Répons final » (*the Final Day*) : niveau 90, niveau d'objet 540, équipement ramené à 570 (`ItemLevelSync`, ajouté en 6.5), 8 joueurs (2 tanks, 2 soigneurs, 4 DPS), 60 minutes. Dans la mission aléatoire des défis et celle des mentors.
- 846 « le Répons final (extrême) » (*the Minstrel's Ballad: Endsinger's Aria*) : niveau 90, niveau d'objet 580, 8 joueurs, 60 minutes. Dans celle des mentors seulement. `ItemLevelSync` 0 : la feuille ParamGrow donne 660 au niveau 90, plafond appliqué par la synchronisation de niveau.
- Renforts : aucun `[O]`. La feuille DawnContent ne contient pas la mission 796 ; les extrêmes n'en ont pas.

Accès :

- Normal : pendant la quête d'épopée 70000 « Arpenteur des finitudes » (*Endwalker*), niveau 90 ; son paramètre INSTANCEDUNGEON1 vaut 20079, le contenu de la mission 796, et INSTANCEDUNGEON0 un donjon fait juste avant `[O]`. Confirmé par CGW, Thonky et Game8 `[V]`.
- Extrême : avoir terminé cette quête, puis parler au ménestrel errant à Vieille Sharlayan (12.7, 14.2) `[O]` (6.1). CGW donne comme quête requise « Vers sharlayanais » (*I Wandered Sharlayan as a Minstrel*, 69707) `[R]`, prérequis 70000 `[O]`. Elle sert à tous les extrêmes d'Endwalker : la mission n'a pas de quête à elle, donc aucune entrée au catalogue du site.
- À la sortie, l'extrême passait par l'outil de raid ; depuis la 6.2, par l'outil de mission `[O]`.
- Écho : en normal depuis la 6.1, 10 % de plus par échec, jusqu'à 50 % ; en extrême depuis la 6.2, 5 %, jusqu'à 25 %. L'échec doit survenir au moins 3 minutes après le début `[O]`.
- Récompense de l'extrême : échange auprès de Nesvaaz, à Radz-at-Han (10.6, 10.0) `[O]` (6.1). Deux totems par victoire `[V]` (CGW, Game8), dix pour une arme `[R]` (CGW). La monture tombe plus souvent et s'échange contre 99 totems depuis la 6.3 `[O]`.
- Aucune note de 6.0 à 7.58 ne change une mécanique du combat : les guides de 2021 et 2022 restent valables.

Carte `[O]` : `u5fb/00`, SizeFactor 400, décalage -100, la même pour les deux territoires (997 et 998). L'arène dessinée est un disque centré (50 %, 50 %), rayon 20 unités du jeu, ce que disent aussi CGW et BossMod `[V]`. Sur un recadrage de côté 10, elle va de 10,9 à 89,1 et une unité vaut 1,95. Le boss est hors de l'arène, au nord `[V]` (CGW pour les bandes, schémas de Game8).

Actions `[O]` (rayon et largeur en unités du jeu ; numéros normal / extrême) :

| Anglais | Français | Numéros | Forme |
|---|---|---|---|
| Elegeia, Elegeia Unforgotten | Élégie, Chronique élégiaque | 26156, 26242 / 28662 | toute l'arène |
| Stellar Collision | Collision planétaire | 26158, 26171 / — | cercle, rayon 30 |
| Rubistellar Collision | Collision incarnate | — / 28666, 28675 | cercle, rayon 30 |
| Caerustellar Collision | Collision azurée | — / 28667, 28677 | repoussement |
| Fatalism | Fatalisme | 26162 / 28669 | |
| Galaxias | Galaxias | 27753 / — | repoussement |
| Elenchos | Élenchos | 26178, 26180 / 28704, 28706 | bande, largeur 14 au centre ; côtés : 13 (BossMod) |
| Death's Embrace, Pharmakon | Étreinte de la mort, Pharmakon | 26185, 26188 / — | cône ; cercle, rayon 6 |
| Aporrhoia | Aporie | 26173, 26174 / — | bandes, largeur 5 |
| Hubris | Hubris | 26194 / 28716 | cercle, rayon 6 (BossMod) |
| Ekstasis, Epigonoi | Extase, Épigonoï | 26181, 26182 / — | cercle, rayon 6 |
| Interstellar | Danse des astres | 26189, 26619 / — | bande, largeur 28 |
| Nemesis | Némésis | 26190, 26196 / — | cercle, rayon 6 |
| Meteor Radiant, Crash | Radiance météorique, Collision | 26198, 26199 / — | cercle, rayon 15 |
| Meteor Outburst, Dead Star | Explosion météorique, Effondrement planétaire | 26204, 26205, 24142 / — | cercle, rayon 6 |
| Katastrophe | Catastrophisme | 26203 / — | toute l'arène |
| Ultimate Fate | Ultime destin | 27481 / — | toute l'arène |
| Telos, Telomania | Télos, Télomanie | 26206, 26207 / 28718, 29379 | toute l'arène |
| Diairesis | Diérèse | — / 28668, 28678 | demi-cercle, rayon 20 |
| Katasterismoi | Catastérisme | — / 28713, 28714 | tours, rayon 4 |
| Grip of Despair | Chaînes du désespoir | — / 28701 | liens |
| Eironeia | Ironie | — / 28719 | cercle à partager, rayon 6 (BossMod) |
| Twinsong's Aporrhoia, Aporrhoia Unforgotten | Chœur aporétique, Chronique aporétique | — / 28679, 28680 | |
| Necrotic Fluid | Explosion de fiel | — / 28681 | cercle, rayon 15 |
| Wave of Nausea | Torrent de toxine | — / 28682, 28691 | anneau, rayon extérieur 15 |
| Theological Fatalism | Fatalisme théologique | — / 28683 | |
| Despair Unforgotten | Chronique tourmentante | — / 28690 | |
| Befoulment | Bombe de pus | — / 28692 | cercle, rayon 10 |
| No Future | Pas d'avenir | — / 28693 | dégâts qui baissent avec la distance (Game8) |
| Benevolence | Philanthropie | — / 28694 | cercle à partager, rayon 6 |
| Endsong's Aporrhoia, Endsong | Antienne aporétique, Ultime antienne | — / 29361, 28699, 28700 | cercle, rayon 15 |

Effets `[O]` (Status 2989 à 2992) : Tourment toxique (*Echoes of Nausea*) provoque l'anneau, Tourment de l'avenir incertain (*Echoes of the Future*) les dégâts selon la distance, Tourment de pus (*Echoes of Befoulment*) le grand cercle, Tourment de la philanthropie (*Echoes of Benevolence*) le partage. CGW intervertit les deux premiers : la fiche suit les données et Game8, et décrit les marques sans nommer les effets.

## defi-niveau-90-patch-6-0-normal

Le Répons final, mission 796. CGW, Thonky et Game8 écrivent séparément et concordent sur les attaques.

- Arène ronde sans rebord : on peut tomber `[R]` (CGW ; Thonky le sous-entend).
- Élégie : tout le groupe, puis deux astres tournent sur le bord, l'un lent, l'autre rapide ; là où ils se rencontrent, un cercle couvre presque toute l'arène. Suivre le lent, aller à l'opposé `[V]`. L'endroit du choc au nord-est dans les schémas est un exemple `[?]` : aucune source ne liste les endroits possibles en normal.
- Galaxias : repousse depuis le centre ; se tenir au centre, ou annuler le recul `[V]` (Portée de bras, *Arm's Length* ; Stoïcisme, *Surecast*). 13 unités d'après BossMod `[R]` : il faut donc partir à moins de 7 unités du centre.
- Élenchos : bouche qui brille, bande au milieu ; traînées sombres sous les yeux, bandes sur les deux côtés `[V]`.
- Étreinte de la mort : un cône sur chaque joueur, à ne pas superposer, puis une plume tombe là où chacun se tenait et explose en cercle `[V]`.
- Aporie : quatre têtes au nord, une bande devant chacune `[V]`. Place exacte des bandes dans le schéma `[?]`.
- Hubris : un cercle sur chaque tank `[V]`.
- Chronique élégiaque puis Fatalisme : le choc est enregistré et se rejoue au même endroit, avant que les astres ne se touchent `[V]`. Un trait rouge relie le boss à l'astre qui va rejouer `[R]` (Game8 ; BossMod suit le même lien).
- La deuxième fois, Galaxias arrive avant le choc rejoué `[V]` (Thonky, Game8).
- Extase : cinq cercles, puis une tête à chaque endroit, dont la flaque grandit ; il reste quatre petits espaces au bord `[V]` (Thonky ; CGW et Game8 pour le bord). Où : aux points cardinaux (CGW) ou dans les diagonales (Game8) `[?]`. La fiche dit de chercher un trou au bord, entre deux têtes, et n'a pas de schéma.
- Danse des astres : le boss disparaît, revient à un des quatre bords et balaie le milieu ; se mettre sur les côtés ; des joueurs portent un cercle `[V]` (quatre, CGW).
- Ensuite, deux chocs enregistrés de suite, rejoués dans le même ordre (CGW), `[V]` (Thonky, Game8 pour les deux chocs) ; ordre : Galaxias, premier choc rejoué, cercles sur des joueurs, second choc rejoué `[R]` (Game8). Némésis vise tout le monde (CGW) ou cinq joueurs (Game8) `[?]` : la fiche dit « des joueurs ». Aporie et Élenchos se combinent, comme Étreinte de la mort et Élenchos `[R]` (Game8).
- Vers 45 % des PV `[R]` (Thonky), une scène, puis un autre ennemi et une jauge qui monte : le vaincre avant 100 `[V]`. Radiance météorique : des traits colorés montrent où les astres tombent ; Explosion météorique : un cercle sur chacun `[V]`. Catastrophisme : tout le groupe `[R]` (Thonky, et les données).
- Compte à rebours de 10 secondes : un tank lance la Transcendance de niveau 3 quand il reste environ 5 secondes ; elle met environ 2 secondes à partir et dure 8 secondes `[V]` (Thonky, Game8). La jauge de Transcendance est rechargée juste avant : on peut s'en servir avant la phase de la jauge `[R]` (CGW).
- Deuxième compte à rebours : rien à faire, la scène suit `[V]` (CGW, Thonky).
- Dernière partie : Télos sur tout le groupe ; Télomanie, plusieurs coups sur tout le groupe, puis des cercles sous des joueurs, trois séries `[V]` (Thonky ; CGW pour le nombre). CGW décrit les premiers coups comme quatre balayages ; BossMod compte cinq coups sur tout le groupe. Le boss frappe plus fort après chaque Télomanie, et les dégâts du groupe augmentent aussi `[R]` (CGW).

## defi-niveau-90-patch-6-0-extreme

Le Répons final (extrême), mission 846. CGW et Game8 écrivent séparément et concordent ; BossMod confirme l'ordre et les formes. Un seul long combat, sans changement de phase `[V]`.

- Chronique élégiaque : tout le groupe, deux astres de même couleur et une tête au centre qui frappe la moitié de l'arène devant elle. Astres rouges : cercle géant ; bleus : repoussement depuis le choc `[V]`. Le choc a lieu dans une diagonale (NE, SE, SO, NO) `[V]` (CGW, Elemental Raid Macros). CGW le place à 90° du départ de l'astre lent, les schémas de Game8 plutôt à 45° `[?]` : la fiche dit de suivre l'astre lent. Recul : 25 unités (BossMod) ou 30 (CGW) `[?]` ; les protections contre le recul ne marchent pas `[R]` (CGW).
- Catastérisme, avec les liens et Élenchos : huit tours en deux colonnes de quatre ; chaque lien unit un DPS à un tank ou un soigneur et se casse en s'éloignant ; puis chacun dans sa tour, côté extérieur ou intérieur selon Élenchos `[V]`. Tanks et soigneurs à l'ouest, DPS à l'est, du nord au sud : tanks puis soigneurs `[R]` (Game8) ; CGW confirme la séparation, à l'est et à l'ouest ou au nord et au sud. Élenchos au milieu déborde d'une unité dans la moitié extérieure des tours (centre à 5,9 unités de l'axe, bande jusqu'à 7) : se tenir au bord de la tour.
- Télos, puis Hubris : cercle sur les deux premiers en inimitié ; le second tank doit être deuxième `[V]`.
- Ironie : un partage à quatre sur chaque soigneur `[V]`. Groupes : un tank, un soigneur, deux DPS `[R]` (Game8). Quand Élenchos arrive avec, groupes au nord et au sud `[R]` (Game8).
- Fatalisme : deux chocs rejoués dans deux diagonales opposées, dans l'ordre où les astres se séparent ; Élenchos suit `[V]`.
- Chœur aporétique : une tête au centre frappe la moitié devant elle et tourne d'un quart dans le sens des aiguilles d'une montre ; quatre têtes dans les diagonales alternent cercle et anneau, les opposées faisant la même chose. Trois fois. Se mettre sous une tête à anneau, derrière celle du centre, puis suivre dans le sens des aiguilles `[V]`. Fatalisme théologique : 1, 2 ou 3 anneaux lumineux, autant de coups en arrière. Trouver la moitié épargnée par la tête du centre ; y regarder le coin qui a servi au premier ou au troisième coup : 1 ou 3, y aller ; 2, prendre l'autre coin épargné `[V]` (CGW, Game8, Elemental Raid Macros). Un Élenchos et les deux partages suivent `[V]`.
- Chronique tourmentante : trois séries, dans un ordre qui change, à retenir : quatre joueurs (les DPS, ou les tanks et soigneurs) avec une marque qui blesse moins de loin pendant que les quatre autres portent un partage et trois anneaux, l'inverse, et un grand cercle sur chacun `[V]`. Porteurs de la marque en diagonale au bord, les autres au centre `[R]` pour les diagonales (Game8), `[V]` pour le bord et le centre (CGW, Game8). Grands cercles : un tank au nord, les soigneurs à l'est et à l'ouest, les DPS dans les diagonales, l'autre tank au centre `[R]` (Game8 ; CGW dit « clock spots »). Élenchos entre la deuxième et la troisième `[V]` (Game8, BossMod). Puis 1, 2 ou 3 anneaux sur chaque joueur rejouent la marque reçue autant de coups plus tôt : deux DPS et deux tanks ou soigneurs vont au bord, les autres au centre `[V]`. Places au bord : marque à porter loin, tank au nord, soigneur au sud, DPS à l'est ; grand cercle à l'ouest `[R]` (Game8). Rien ne garantit un tank et un soigneur parmi les deux : le conseil « prenez le bord libre le plus proche » est éditorial `[?]`.
- Télomanie : cinq coups sur tout le groupe, le dernier laisse une blessure de 15 secondes `[V]`.
- Antienne aporétique : six têtes au bord ; quatre anneaux lumineux volent chacun vers une tête, qui explose en grand cercle ; rester près des deux épargnées ; trois fois, puis Élenchos `[V]`.
- Deuxième Fatalisme double : la seconde paire est de l'autre couleur `[R]` (CGW). Bleus puis rouges est le cas dangereux ; viser un point d'où fuir et sprinter `[R]` (Game8). Tours et Élenchos suivent la première fois, Télos la seconde `[V]`.
- Fin : Télos, puis un long compte à rebours qui met tout le groupe K.-O. vers 11 minutes et demie `[V]` (CGW ; Game8 : incantation à 10 min 57).
- Ordre : voir le fichier Ex3EndsingerStates de BossMod, la chronologie de Game8 et celle de CGW, qui concordent `[V]`.
- Schémas : relevés à l'œil sur ceux de Game8 et ramenés à l'échelle de l'arène `[R]`. Trou de l'anneau : 5 unités dans BossMod pour les têtes, 6 pour les joueurs, avec un point d'interrogation `[?]`. Largeur sûre au milieu quand Élenchos frappe les côtés : 14 unités si les bandes touchent celle du milieu, environ 8 sur le schéma de Game8 `[?]`.
