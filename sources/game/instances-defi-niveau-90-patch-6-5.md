# Sources — fiche d'instance : La Fracture abyssale et La Fracture abyssale (extrême)

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire et une quête de la fin de l'épopée d'Endwalker (6.5). La fiche et la note carrefour n'en reprennent que ce que dit defi-niveau-90-patch-6-5-spoiler.

Deux missions du patch 6.5 : « La Fracture abyssale » (défi d'épopée) et « La Fracture abyssale (extrême) ».

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 6.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/90af3dab13baa2713fc9f0ae37e658422e0d2bf6/ | 2027-01-01 | 6.5 | Ajout des deux missions, accès, échange, mission aléatoire |
| Lodestone FR — 6.51 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/54936c3e67dc1715d2c2b707b591fc872bd74bd0/ | 2027-01-01 | 6.51 | Extrême : place du trou noir corrigée |
| Lodestone FR — 6.55 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/88eefe20e22d5dc194c530bce4968b70d77eb50e/ | 2027-01-01 | 6.55 | Extrême : monture plus fréquente |
| Lodestone FR — 6.58 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/b672ee1f1af71023e9319e6c05b2e5bc925cef03/ | 2027-01-01 | 6.58 | Extrême dans l'outil de mission, monture contre 99 totems |
| Lodestone FR — 7.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/dfacdc73285bfbeca1d9abf632440e46d1c9a99d/ | 2027-01-01 | 7.0 | Écho dans les deux versions |
| Lodestone FR — 6.57, 7.01 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index) | 2027-01-01 | 6.57 à 7.58 | Recherche du nom de la mission dans chaque note : aucune mention |
| XIVAPI v2 (`language=fr` et `en`) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/z5fc/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Missions, quêtes, actions, effets, répliques, carte |
| CGW — The Abyssal Fracture, The Abyssal Fracture (Extreme) | https://ffxiv.consolegameswiki.com/wiki/The_Abyssal_Fracture (`action=raw`) | 2027-01-01 | 6.5 | Les deux combats, avec un schéma des croix de l'extrême |
| Icy Veins — Full Trial Guide et Extreme Trial Guide | https://www.icy-veins.com/ffxiv/the-abyssal-fracture-full-trial-guide ; https://www.icy-veins.com/ffxiv/the-abyssal-fracture-extreme-trial-guide | 2027-01-01 | 6.5, publiés les 2023-10-03 et 2023-10-04 | Les deux combats, par Lyra ; schéma des météores |
| Thonky — The Abyssal Fracture | https://www.thonky.com/final-fantasy-xiv/duties/the-abyssal-fracture | 2027-01-01 | 6.5 | Normal |
| Gamer Escape — Endwalker Guide | https://gamerescape.com/2023/10/06/ffxiv-endwalker-guide-the-abyssal-fracture/ | 2027-01-01 | 6.5, publié le 2023-10-06 | Normal |
| TheGamer — How To Beat… | https://www.thegamer.com/final-fantasy-14-the-abyssal-fracture-zeromus-trial-guide-walkthrough/ | 2027-01-01 | 6.5 | Normal |
| ESTNN — The Abyssal Fracture Guide | https://estnn.com/ffxiv-the-abyssal-fracture-guide/ | 2027-01-01 | 6.5 | Normal |
| Game8 (japonais) | https://game8.jp/ff14/543315 (normal) ; https://game8.jp/ff14/557945 (extrême) | 2027-01-01 | 6.5 | Les deux combats ; l'extrême a un schéma à l'échelle pour presque chaque attaque |
| The Studium — Zeromus Extreme | https://thestudium.gg/extremes/zeromus | 2027-01-01 | 6.5 | Extrême |
| Thaliak — The Abyssal Fracture (Extreme) | https://thaliak.com/extremes/abyssal-fracture/ | 2027-01-01 | 6.5, modifié le 2024-06-22 | Extrême, chronologie commentée |
| BossMod (code source) | https://github.com/awgil/ffxiv_bossmod — `BossMod.Modules/Endwalker/Trial/T07Zeromus.cs` et `Extreme/Ex7Zeromus/` | 2027-01-01 | 6.5 | Formes, tailles et ordre des attaques, relevés en jeu |

Non lus : Fandom (403), Twinfinite (403). Non regardées : les vidéos liées par CGW et Icy Veins.

## defi-niveau-90-patch-6-5-spoiler

- La base marque le nom de la mission `SPOILER` ; la fiche porte `titre_revelateur: true` et un `slug` neutre.
- SPOILER : l'adversaire s'appelle Zeromus (*Zeromus*), BNpcName 12586 `[O]`. La fiche écrit « le boss ». Une alliée mentionnée par la description de la mission et par ses répliques n'est pas citée non plus.
- SPOILER : la quête d'épopée 70284 « Le héros du néant » (*Down in the Dark*) porte un nom révélateur, et son PNJ aussi : la fiche et la note ne la nomment pas.
- Aucun objectif « Vaincre … » parmi les textes de la mission (InstanceContentTextData 38000 à 38032) : seulement des répliques `[O]`. Aucune n'est reprise.
- Attaques décrites sans être nommées, parce que leur nom français ou anglais évoque l'histoire ou le titre de la mission : Nox abyssal et Écho abyssal, Bactéries du néant, Météores du néant, Déchirure dimensionnelle, Nostalgie, Déferlante dimensionnelle, Flot abyssal, Clous abyssaux, Chaîne abyssale.
- Le totem, les armes, la carte et le barde de l'extrême portent un nom révélateur : non repris.

## defi-niveau-90-patch-6-5-acces

Missions `[O]` (ContentFinderCondition) :

- 964 « La Fracture abyssale » (*the Abyssal Fracture*) : niveau 90, niveau d'objet 625, 8 joueurs, 60 minutes. Dans la mission aléatoire des défis (données et note 6.5).
- 965 « La Fracture abyssale (extrême) » (*the Abyssal Fracture (Extreme)*) : niveau 90, niveau d'objet 640, 8 joueurs, 60 minutes. Dans la mission aléatoire des mentors seulement.
- Patch 6.5 confirmé par la note officielle `[O]`.
- Plafond d'équipement : `ItemLevelSync` vaut 0 pour les deux missions ; la feuille ParamGrow donne 660 au niveau 90, le niveau auquel elles synchronisent `[O]`. Un équipement plus fort est donc ramené à 660.
- Renforts : aucun `[O]`. La feuille DawnContent (missions proposées avec des Renforts ou l'Adjuration) ne contient ni 964 ni 965.
- « Sans restriction » : permis pour les deux (`AllowUndersized`) `[O]`. Un groupe déjà formé y joue à son vrai niveau ; au-delà du niveau 90, c'est bien plus facile (voir `.kb/game/systemes/defis/lancer-en-recherche-equipe.md`) `[R]`.

Accès :

- Normal : pendant la quête d'épopée 70284, niveau 90 ; son paramètre INSTANCEDUNGEON1 vaut 20091, le contenu de la mission 964 `[O]`. Confirmé par CGW et Thonky `[V]` ; Icy Veins écrit « Dawn in the Dark », titre qu'aucune quête ne porte dans les données : erreur de sa part. La note 6.5 masque la quête (« ??? »).
- Extrême : avoir terminé cette quête, puis parler au ménestrel errant à Vieille Sharlayan (12.7, 14.2) `[O]` (note 6.5). La mission n'a pas de quête à elle : aucune entrée au catalogue du site. CGW donne comme condition « Vers sharlayanais » (*I Wandered Sharlayan as a Minstrel*, 69707) `[R]` : PNJ ménestrel errant, prérequis 70000 « Arpenteur des finitudes » `[O]`.
- À la sortie, l'extrême passait par l'outil de raid ; depuis la 6.58, par l'outil de mission `[O]`.
- Écho depuis la 7.0 : après un échec survenu au moins 3 minutes après le début, 10 % de plus par échec, jusqu'à 50 % en normal ; 5 %, jusqu'à 25 % en extrême `[O]`.
- Récompense de l'extrême : échange auprès de Nesvaaz, à Radz-at-Han (10.6, 10.0) `[O]` (6.5). Monture plus fréquente depuis la 6.55, encore plus depuis la 6.58, qui l'échange aussi contre 99 totems `[O]`. Deux totems par victoire, dix pour une arme `[V]` (CGW, Icy Veins).
- Aucune mécanique changée depuis la sortie, sauf la place du trou noir de l'extrême, corrigée en 6.51 `[O]` : les guides d'octobre 2023 restent valables.

Carte `[O]` : `z5fc/00`, SizeFactor 400, la même pour les deux territoires (1168 et 1169). L'arène y est un carré centré (50 %, 50 %), de 160 pixels sur 2048, soit 40 unités du jeu (mesuré sur l'image, et 40 × 40 pour CGW et BossMod `[V]`). Dans la fiche, `cote: 9.3` laisse une marge : l'arène va de 8 à 92 sur les schémas, une unité y vaut 2,1.

Actions `[O]` (rayon, longueur et largeur en unités du jeu ; numéros normal / extrême) :

| Anglais | Français | Numéros | Forme |
|---|---|---|---|
| Abyssal Nox | Nox abyssal | 35575 / 35647 | toute l'arène |
| Abyssal Echoes | Écho abyssal | 35578 / 35650 | cercle, rayon 12 |
| Sable Thread | Rayon sombre | 35566, 35570 / 35640, 35643 | bande, largeur 12 |
| Dark Matter | Matière sombre | 35638, 35639 / 35715, 35716 | cercle, rayon 8 |
| Visceral Whirl | Écorchure viscérale | 35579 à 35584 / 35651 à 35656 | deux bandes, largeur 28 |
| Miasmic Blast | Explosion miasmatique | — / 35657 | croix, largeur 10 |
| Flare | Brasier | 35602, 35603, 35605 / 35677, 35680, 35682 | cercle, rayon 5 |
| Scald | Morsure du feu | 35765 / 35766 | cercle, rayon 5 |
| Prominence Spine | Évidence ossuaire | 35606 / 35683 | bande, largeur 10 |
| Nox | Nox | 36135, 36137, 36131 / 36136, 36138, 36132 | cercle, rayon 10 |
| Void Bio | Bactéries du néant | 35607 / 35686 | bulles empoisonnées |
| Big Bang | Big bang | 35587, 35589 / 35660, 35662, 35806 ; fin : 35870 | toute l'arène, et cercles de rayon 5 |
| the Dark Beckons | Ténèbres rongeuses : Gravité | 35594 / 36154 | cercle, rayon 6 |
| the Dark Divides | Ténèbres rongeuses : Pulvérisation | 35593 / 35666 | cercle, rayon 5 |
| the Dark Binds | Ténèbres rongeuses : Chaînes | — / 35669 | |
| Forked Lightning | Éclair ramifié | — / 35668 | cercle, rayon 5 |
| Meteor Impact | Impact de météore | 35595, 35597, 35601 / 35670, 35672, 35676 | trajet, largeur 4 |
| Void Meteor | Météores du néant | 35596 / 35671 | |
| Explosion | Explosion | 36147 / 36148 | cercle, rayon 10 |
| Black Hole | Trou noir | 36133, 36134 / 35689 | cercle |
| Fractured Eventide | Éclat crépusculaire | 35571 à 35574, 35910 / 35644 à 35646, 35762 | bande, largeur 8 |
| Big Crunch | Big crunch | 35588, 36144 / 35661, 36145, 36146 | toute l'arène, et cercles de rayon 5 |
| Sparking Flare | Étincelle de brasier | — / 35678, 35684 | cercle, rayon 4 |
| Branding Flare | Marque de brasier | — / 35679, 35685 | cercle, rayon 4 |
| Rend the Rift | Déchirure dimensionnelle | 35609 / 35853 | toute l'arène |
| Nostalgia ; Bury ; Roar ; Primal Roar | Nostalgie ; Impact ; Rugissement ; Rugissement furieux | 35610 à 35618 / 35691 à 35699 | toute l'arène |
| Dimensional Surge | Déferlante dimensionnelle | 35633 à 35635, 35637 / 35710, 35714 | cercles de rayon 5, lignes ; bande de largeur 14 |
| Flow of the Abyss | Flot abyssal | 36089 / 36090 | |
| Akh Rhai | Akh Rhai | 35619, 35620 / 35700, 35701 | cercle, rayon 5 |
| Umbral Rays | Onde de Ténèbres | — / 35702 | cercle, rayon 6 |
| Umbral Prism | Déluge de Ténèbres | — / 35703 | cercle, rayon 5 |
| Chasmic Nails | Clous abyssaux | 35622, 35628 à 35632 / 35704 à 35709 | cônes |

Effets `[O]` : Glas (*Doom*), PV maximum réduits (*HP Penalty*), Bombe à accélération (*Acceleration Bomb*), Ténèbres rongeuses : Pulvérisation (*Divisive Dark*), Ténèbres rongeuses : Gravité (*Beckoning Dark*), Big bounce (*Big Bounce*), Éclair ramifié (*Forked Lightning*), Chaîne abyssale (*Bonds of Darkness*), Poison violent (*Pollen*), Blessure physique (*Flesh Wound*), Entrave (*Bind*), Résistance au contondant réduite (*Blunt Resistance Down*), Résistance au feu réduite+ (*Fire Resistance Down II*).

## defi-niveau-90-patch-6-5-normal

La Fracture abyssale, mission 964. CGW, Icy Veins, Thonky, Gamer Escape, TheGamer, ESTNN et Game8 concordent sur les attaques ; BossMod donne leur ordre et leurs formes.

- Arène carrée sans mur : on peut tomber ; le joueur tombé peut être ranimé `[V]` (CGW, Icy Veins pour la chute ; CGW pour la suite). Le boss se tient au bord nord `[V]` (Icy Veins : « wall boss » ; schémas de Game8 ; BossMod).
- Ouverture : PV à 1 et Glas, dissipé quand les PV sont pleins `[V]`. Durée : 10 secondes pour CGW, 20 pour TheGamer `[?]` ; la fiche n'en donne pas. Des lignes de lumière partent du centre, un grand cercle explose au bout de chacune `[V]`. Quatre d'après Gamer Escape `[R]` ; directions variables `[R]` (CGW). Le schéma en place quatre dans les diagonales, en exemple `[?]`.
- Rayon sombre : ligne à partager, plusieurs coups `[V]`. Cinq pour Gamer Escape, ESTNN, Game8 et BossMod, six pour CGW : la fiche dit « cinq ou six ». Les deux joueurs les plus proches prennent plus de dégâts `[R]` (CGW).
- Écorchure viscérale : deux triangles sûrs dans deux coins opposés, l'un près du boss, l'autre au fond `[V]` (CGW, TheGamer, Gamer Escape, Icy Veins, ESTNN). Forme exacte : schéma de Game8 (extrême), mêmes bandes dans les données du jeu.
- Matière sombre : trois coups en cercle sur un tank `[V]` ; il s'éloigne du groupe `[V]`.
- Brasier : une tour à prendre tous ensemble, puis une boule de feu qui blesse et tire des lignes `[V]`. Place de la tour non documentée : centre en exemple `[?]`.
- Nox : deux joueurs marqués (un seul pour Icy Veins), un grand cercle suit chacun, trois coups `[V]` (CGW, ESTNN ; BossMod). Aller au fond, puis courir vers l'avant ou sur le côté `[V]` (Gamer Escape, TheGamer).
- Bulles empoisonnées : une rangée part du nord et descend à des vitesses différentes, pendant une autre Écorchure viscérale `[V]`.
- Big bang : des cercles au sol, puis un coup sur tous, PV maximum réduits d'environ un quart `[V]` (la valeur : CGW). Les effets partent ensuite dans cet ordre : Bombe à accélération pendant l'Écorchure viscérale, cercle à partager sur un joueur, cercle sur chacun `[V]` (CGW, Icy Veins, Gamer Escape, Game8, BossMod). Les attaques automatiques comptent comme un mouvement `[V]` (Gamer Escape, Game8).
- Impact de météore : un lien entre le centre et chacun, à étirer jusqu'à ce qu'il s'amincisse, sans croiser les autres trajets `[V]`. Trop court, il tue `[R]` (CGW). Longueur mesurée par BossMod : 18 unités, presque le bord de l'arène `[R]`.
- Trou noir et Éclat crépusculaire : un trou noir grandit depuis un coin du fond et tue ; un rayon part du boss et balaie l'arène ; se mettre derrière lui et le suivre, jusqu'au coin opposé au trou `[V]`. Le rayon part de biais, et l'on attend dans la partie étroite `[R]` (Game8). Deux fois : avant et après les quatre météores `[V]` (Gamer Escape, BossMod ; CGW n'en note qu'une). Angle de départ du rayon : environ 50° sous l'horizontale dans le schéma, estimé `[?]`.
- Quatre météores près des coins, dégâts selon la distance : aller au centre ; puis un second Impact de météore, à ne pas faire passer sur eux, sinon gros dégâts sur tous ; enfin ils explosent en cercle `[V]`.
- Big crunch : des cercles au sol, puis un coup sur tous et des dégâts dans la durée ; les PV maximum reviennent `[V]` (CGW, Icy Veins). Tout recommence jusqu'à environ 25 % des PV du boss `[V]` (CGW, TheGamer).
- Dernière partie : coup sur tous, cercles et lignes au sol, puis sept coups sur tous, le dernier plus fort `[V]` (CGW, Icy Veins, BossMod).
- Flot abyssal : un tiers de l'arène frappé par une large bande devant la fissure reliée au boss `[V]`. Akh Rhai en même temps : un cercle sous chacun, qui frappe longtemps ; en sortir `[V]`. Les poser ensemble (Gamer Escape, Icy Veins) ou écartés (TheGamer, Game8) : les deux se disent `[?]`. Fissure à l'ouest : Game8 et The Studium pour l'extrême `[V]`, supposé identique en normal `[?]`.
- Clous abyssaux : cinq cônes l'un après l'autre, affichés d'avance ; entrer dans un cône qui vient de frapper `[V]`. Blessure physique si l'on est touché, retirée par Guérison (*Esuna*) `[R]` (CGW). Ordre du schéma : celui d'un exemple de Game8.
- Positions des joueurs sur les schémas : exemples `[?]`.

## defi-niveau-90-patch-6-5-extreme

La Fracture abyssale (extrême), mission 965. CGW, Icy Veins, The Studium, Thaliak et Game8 écrivent séparément et concordent ; les schémas suivent Game8, Icy Veins (météores) et CGW (croix).

- Préparation : un partenaire chacun (un DPS avec un tank ou un soigneur), une paire par coin, tanks et mêlée au nord ; groupes de quatre pour les tours `[V]` (Icy Veins, The Studium, CGW, Game8).
- Ouverture : comme en normal, mais deux séries de cercles ; passer là où la première vient d'exploser `[V]` (The Studium, Thaliak, Game8 ; CGW : deux séries). Neuf cases, cinq puis quatre `[V]` (Thaliak, BossMod). Le schéma prend la série « coins et centre » en premier, en exemple `[?]`.
- Rayon sombre : six coups, puis un de plus à chaque fois ; les deux premiers de la file prennent plus : les tanks devant `[V]` (Game8 écrit cinq coups, CGW, Thaliak et BossMod six). Matière sombre : trois coups sur chacun des deux tanks `[V]`.
- Écorchure viscérale : deux triangles sûrs, puis trois croix dont les bras traversent l'arène ; le refuge des croix est dans un des coins qui étaient frappés juste avant, sur le coin ou juste à côté `[V]` (CGW, The Studium, Game8). Un seul bras touché ne tue pas `[R]` (Game8). Schéma : un des six motifs de CGW (Thaliak n'en compte que trois), d'après CGW et Game8.
- Brasier : deux tours, au nord-ouest et au sud-est, quatre joueurs chacune ; tanks et mêlée au nord-ouest `[V]`. Les lignes laissent le centre ou les côtés libres `[V]` (Icy Veins, CGW, Thaliak), parfois le nord-est et le sud-ouest `[V]` (CGW, schéma de Game8).
- Bulles empoisonnées et Écorchure viscérale : refuge du nord conseillé `[R]` (CGW).
- Big bang : un cercle sur chacun en plus de ceux du sol ; PV maximum réduits de 30 % ; Éclair ramifié sur deux DPS, cercle à partager sur un soigneur `[V]` (CGW, Icy Veins ; Thaliak dit deux joueurs quelconques ; valeur de 30 % : CGW seul).
- Météores : quatorze comètes tombent, rester vers le centre ; puis un rôle entier (DPS, ou tanks et soigneurs) est relié au bord sud, et l'autre quelques secondes après. Étirer le lien, poser son météore au nord, ne croiser aucune comète : trajet rouge, tout le groupe meurt ; se tenir dans le trajet d'un autre tue aussi ; mieux vaut mourir seul d'un lien trop court `[V]` (CGW, Icy Veins, The Studium, Thaliak, Game8). Ordre de gauche à droite fixé d'avance `[V]` ; il varie d'un guide à l'autre. Schéma : premier motif d'Icy Veins.
- Chaînes : chaque DPS lié à un tank ou à un soigneur ; DPS au refuge du nord, tanks et soigneurs à celui du sud `[V]`. Puis Bombe à accélération, croix, cercle sur chacun `[V]`.
- Ensuite Matière sombre sur les tanks, Éclair ramifié à l'écart, les quatre autres ensemble au centre `[V]`. Un tank peut se servir de son ultime défensif `[R]` (Game8).
- Trou noir : posé par un joueur marqué, dans le coin nord du côté que regarde le boss, puis on suit le rayon `[V]` (CGW, The Studium, Thaliak, Game8). Icy Veins le pose au bord est ou ouest `[R]`. Big crunch ensuite, avec un cercle sur chacun `[V]`.
- Étincelle ou Marque de brasier : deux tours côte à côte au centre, quatre joueurs chacune, puis un coin par paire ; Étincelle : s'écarter ; Marque : se serrer à deux. Nox sur deux joueurs, cinq coups, à emmener vers le coin voisin ; les autres au centre `[V]`. Ensuite l'autre des deux `[V]` (CGW, Icy Veins).
- Boucle jusqu'à environ 25 % des PV du boss `[V]`.
- Dernière partie : sept coups sur tous, le dernier plus fort `[V]` (CGW, The Studium), les trois derniers pour Game8, de plus en plus forts pour Thaliak. Puis la large bande d'un tiers de l'arène, avec l'une de ces trois choses : Akh Rhai sur chacun, un cercle à deux sur tout un rôle, ou un cercle à partager à huit `[V]` (CGW, The Studium, Thaliak, Game8 ; Icy Veins n'a pas vu la troisième).
- Clous abyssaux avec une seconde bande et des cercles sous les joueurs `[V]`.
- Temps limite : environ 11 minutes, puis Big bang tue tout le monde `[V]` (CGW, Icy Veins, Thaliak).
- Positions des schémas : relevées à l'œil sur ceux de Game8, d'Icy Veins et de CGW `[?]`.
