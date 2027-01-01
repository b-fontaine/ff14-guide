# Sources — fiche d'instance : Poids lourds-légers CCA - match 3

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Troisième des quatre combats du deuxième palier de l'Arcadion, le raid à 8 joueurs de Dawntrail (niveau 100). Un seul adversaire, sur trois arènes successives.

SPOILER : ce fichier donne le nom du boss et celui de la quête, que la fiche et la note taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — AAC Cruiserweight M3 | https://ffxiv.consolegameswiki.com/wiki/AAC_Cruiserweight_M3 (`action=raw`) | 2027-01-01 | combat de 7.2 | Déroulé complet du normal |
| CGW — AAC Cruiserweight M3 (Savage) | https://ffxiv.consolegameswiki.com/wiki/AAC_Cruiserweight_M3_(Savage) (`action=raw`) | 2027-01-01 | Écho de 20 %, donc à jour de 7.5 | Presque vide : la partie stratégie n'est pas écrite |
| CGW — AAC Cruiserweight Tier, AAC Cruiserweight Tier (Savage) | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | 7.38 | Déblocage, butin |
| Icy Veins — AAC Cruiserweight M3 Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-cruiserweight-m3-normal-raid-guide | 2027-01-01 | mis à jour le 2025-03-27 (7.2) | Normal |
| Icy Veins — AAC Cruiserweight M3 Savage Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-cruiserweight-m3-savage-raid-guide | 2027-01-01 | 2025-04-07 (7.2) | Stratégie complète du sadique |
| Gamer Escape — FFXIV Dawntrail Guide: AAC Cruiserweight M3 (Michelle Folts) | https://gamerescape.com/2025/04/02/ffxiv-dawntrail-guide-aac-cruiserweight-m3/ | 2027-01-01 | 2025-04-02 (7.2) | Déroulé du normal |
| Game8 — クルーザー級3層ノーマルの攻略 | https://game8.jp/ff14/678718 | 2027-01-01 | combat de 7.2 | Normal, en japonais |
| Game8 — クルーザー級零式3層の攻略 | https://game8.jp/ff14/681274 | 2027-01-01 | mis à jour le 2026-03-12 | Sadique, en japonais |
| いまさら攻略FF14 — クルーザー級3層 | https://nowff14.blogspot.com/2025/03/ARC2-CR3.html | 2027-01-01 | 2025-03 (7.2) | Normal, en japonais |
| BEAR GAME — クルーザー級 3層 ギミック簡易攻略解説 | https://www.blogbear.xyz/article/post-48820.html | 2027-01-01 | 2025 (7.2) | Normal, court |
| Skycoach — FFXIV AAC Cruiserweight Raid Guide | https://skycoach.gg/blog/final-fantasy-xiv/articles/aac-cruiserweight-raid-guide | 2027-01-01 | 7.2 | Normal ; site marchand, appui secondaire : il décrit la première arène comme ronde, à tort |
| MMOGAH — M7 Savage Mechanics Guide | https://www.mmogah.com/news/ffxiv/ffxiv-aac-cruiserweight-m7-savage-mechanics-guide-how-to-defeat-the-brute-abombinator | 2027-01-01 | 7.2 | Sadique, d'après la vidéo de Hector Lectures ; site marchand |
| bossmod (awgil), modules du normal et du sadique | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Dawntrail | 2027-01-01 | branche principale | Relevé du combat : ordre des attaques, tailles, dimensions des arènes |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/9f10feac1d7/ , `…/4ff435d67fa/` | 2027-01-01 | 7.58 | Boss, conditions, butin en français |
| Lodestone — notes 7.2, 7.21, 7.25, 7.3, 7.31, 7.35, 7.38, 7.4, 7.41, 7.45, 7.5, 7.51, 7.55, 7.56, 7.57, 7.58 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/3c4910f373e497acd3428c37f6358e341e4cc06d` (7.2), `…/85a6675e2d561446784faae5a43fac4af65554f1` (7.38), `…/c04405c6cbe8519a0b6c8aa5e4d88a5d447419c9` (7.3), `…/06944d892fd98cc00b2a28ff77edbafa4f7eef54` (7.4), `…/fa89e48b03a6bf6deac50a23fdfc39f7df64fb2a` (7.41), `…/2e8a10c44121af50ce86e1b605e10608e15f24d6` (7.45), `…/07320affa7e0fcd9685afcbe54fbf55405b6d822` (7.5) ; les autres depuis https://na.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 7.2 à 7.58 | Accès, butin, Écho ; recherche du nom du palier et du boss dans chacune |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, TerritoryType, Map, Quest, Action, Status, BNpcName, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , cartes : `/api/asset/map/x6r7/01` à `03` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, cartes |

Trouvé mais non lisible : Hardcore Gamer (page du sadique absente), Altema, dopr.net, 馬鳥速報 (la page ne rend pas les explications).

## match3-notes

Notes officielles `[O]` :

- 7.2 : ajout du palier, niveau 100, niveau d'objet 715 ou plus, 8 joueurs, 90 minutes ; il faut d'abord faire la quête « Souls under Siege ». Les coffres donnent des jetons à échanger auprès de Hhihwi, Solution Neuf (X:8.7 Y:13.4).
- 7.2, sadique (ouvert le 2025-04-01) : niveau d'objet 740 ou plus pour ce match ; il faut parler à Gabbro, Solution Neuf (X:22.3 Y:17.1), après une quête dont la note masque le nom. À l'origine, inscription par l'outil de raid seulement.
- 7.3 : la limite hebdomadaire sur les récompenses du palier normal est supprimée, sauf pour la récompense de fin du match 4 (libérée en 7.38).
- 7.38 : en sadique, plus de limite hebdomadaire d'entrée ni de butin, coffres toujours complets, et les joueurs peuvent aller directement à n'importe quel match.
- 7.4 : les quatre matchs sadiques passent dans l'outil de mission (*Duty Finder*).
- 7.41, 7.45, 7.5 : l'Écho s'applique au sadique, 10 % puis 15 % puis 20 % (PV, dégâts, soins), dès le début du combat, sans augmenter après une défaite. Les données le confirment en 7.58 (InstanceContentBuff 6 : 20 ; 0 pour le normal).
- 7.51 à 7.58 : rien sur ce palier. Aucune note lue ne retouche les mécaniques de ce combat.

Le CGW date de la 7.38 la fin de toute limite du palier normal : c'est la date de la dernière, celle du match 4 ; les jetons du match 3 sont libres depuis la 7.3 `[O]`.

Les données (InstanceContent, champ `ReqInstance`) rattachent les sadiques 2, 3 et 4 au sadique 1 (30146). La note 7.38 dit que l'accès est direct : la fiche la suit.

## match3-noms

Missions `[O]` (ContentFinderCondition) : 1023 « Poids lourds-légers CCA - match 3 », niveau 100, IL 715, outil de mission et mission aléatoire des raids normaux ; 1024 « Poids lourds-légers CCA - match 3 (sadique) », niveau 100, IL 740, outil de mission (`IsInDutyFinder` vrai). 8 joueurs, 90 minutes. Plafond d'équipement : `ItemLevelSync` à 0, et la valeur de ParamGrow au niveau 100 (690) est inférieure au minimum demandé ; le plafond réel n'est donc pas établi `[?]`, la fiche n'en parle pas.

SPOILER. Adversaire : « Vaincre Brute Bombinator » (InstanceContentTextData 42016, les deux versions), *Brute Abombinator* en anglais (BNpcName 13756) ; la fiche du Lodestone le nomme aussi `[O]`. Ce nom et la description de la mission disent ce qu'est devenu un adversaire du premier palier : la fiche le masque. Les plantes s'appellent « germe de Bombinator » (*blooming abomination*, 13755) `[O]` : la fiche dit « les plantes ».

Déblocage du normal :

- Il faut avoir fini le premier palier : Icy Veins demande le quatrième match des poids mi-lourds, CGW la quête qui le termine (*The Neoteric Witch*), et les données la donnent comme quête préalable (70501) `[V]`.
- La série commence à Solution Neuf par « Le nouveau challenger de l'Arcadion » (*A New Challenger Appears*) `[O]` (note `game.systemes.raids.liste-raids-a-8-recents`).
- « Le mal rongeur d'âme » (*Souls under Siege*, 70825), niveau 100, Yaana, Solution Neuf : ouvre le palier `[O]`.
- 70826 ouvre le match 1, 70827 le match 2, chacune demande la précédente ; Yaana, Locaux de la Société de l'Arcadion (*Greenroom*) `[O]`.
- SPOILER : « La revanche du roi de la triche » (*Twisted Vengeance*, 70828), même PNJ et même lieu, demande 70827 ; c'est elle qui porte la mission (INSTANCEDUNGEON0 = 30149) `[O]`. Son nom annonce l'adversaire : la fiche ne la nomme pas.

Déblocage du sadique : aucune quête lue dans la suite de ce palier (70825 à 70830) ne porte la mission 30150 `[O]`, donc pas d'entrée au catalogue du site. Parler à Gabbro `[O]` après avoir fini le palier en normal (*The Lone Wolf*, 70830) `[V]` (note 7.2, CGW ; Icy Veins écrit par erreur le palier précédent, et IL 735 au lieu de 740).

Cartes `[O]` : x6r7/01 (« Division résidentielle 8-71 »), x6r7/02 (« Division résidentielle 8-72 »), x6r7/03 (intérieur de celle-ci), SizeFactor 400. Première arène : carré clair de 46,1 % à 53,9 %, soit 40 unités de côté. Deuxième : rectangle de 25 × 50, le long du nord au sud. Troisième : carré clair de 50 unités, dont 40 praticables d'après bossmod `[R]` ; le reste est le bord en feu.

Attaques `[O]` (Action ; taille en unités du jeu, N = normal, S = sadique) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Impact brutal | Brutal Impact | N 42264, 42265 ; S 42331, 42332 | tout le terrain |
| Massue de pierre | Stoneringer: The Bludgeoning | N 42266, 42290 | prépare l'arme |
| Épée de pierre | Stoneringer: The Stabbing | N 42267, 42291 | prépare l'arme |
| Arme de pierre | Stoneringer | S 42333, 42334, 42367, 42368 | prépare l'arme |
| Armes de pierre jumelles | Stoneringer 2: Stoneringers | N 42314, 42315 ; S 42400, 42401 | les deux armes |
| Swing brutal | Brutish Swing | N 42270, 42271 ; S 42337, 42338 | cercle de 12, ou anneau (9 à l'intérieur, d'après bossmod) |
| Swing brutal (depuis un mur) | Brutish Swing | N 42293, 42317, 42303, 42319 ; S 42386, 42387, 42403, 42405 | demi-cercle de 25, ou tout sauf 22 (bossmod) |
| Impact brutal (tanks) | Brutal Smash | N 42272, 42273 ; S 42341, 42342 | cercle de 6 ; même nom français que l'attaque de groupe |
| Balayage proche, Balayage éloigné | Smash Here, Smash There | S 42335, 42336 | vise le plus près ou le plus loin |
| Sac de spores, Pollen | Spore Sac, Pollen | N 42281 à 42283 ; S 42345 à 42347 | cercles de 8 |
| Impact épineux | Pulp Smash | N 42276 à 42278 ; S 42359 à 42361 | cercle de 6 |
| Onde épineuse, Déferlante épineuse | The Unpotted, It Came from the Dirt | N 42280, 42279 ; S 42363, 42362 | cônes (30° d'après bossmod), cercle de 6 |
| Bourrasque croisée | Crossing Crosswinds | N 43276 ; S 43278 | croix, largeur 10 |
| Bourrasque circulaire | Winding Wildwinds | N 43275 ; S 43277 | anneau (5 à l'intérieur, d'après bossmod) |
| Grande tempête de vent | Hurricane Force | S 42348 | tout le terrain |
| Vague de pétrification | Quarry Swamp | N 42285 ; S 42357 | tout ce que le boss voit |
| Explosion | Explosion | N 42286 ; S 42358 | dégâts selon la distance |
| Néo-spéciale brutale (SPOILER) | Neo Bombarian Special | N 42287 ; S 42364 | tout le terrain, projection |
| Regard brutal | Glower Power | N 42310, 43339 ; S 42373, 43340, 43338, 43358 | bande, largeur 14 |
| Frappe de foudre (S : Doigt filiforme) | Electrogenetic Force | N 42311 ; S 42374 | cercle de 6 par joueur |
| Étincelle brutale | Abominable Blink | N 42306, 43154 ; S 42377, 43156 | dégâts selon la distance |
| Règne des épines | Revenge of the Vines | N 42307, 42552 ; S 42375, 42553 | tout le terrain |
| Nuage de spores | Sporesplosion | N 42308, 42309 ; S 42378, 42379 | cercles de 8 |
| Explongeon | Powerslam | N 42312 ; S 42398 | tout le terrain |
| Lariat épineux | Lashing Lariat | N 42321 à 42324 ; S 42407 à 42410 | bande, largeur 32 |
| Plongeon brutal | Slaminator | N 42327, 42328 ; S 42413, 42414 | tour, rayon 8 |
| Éparpillement des graines | Sinister Seeds | S 42349, 42350, 42353 | cercle de 6, puis cercles de 7 |
| Poussée d'épines | Roots of Evil | S 42354 | cercle de 12 |
| Ensevelissement | Impact | S 42355, 42356 | cercle de 6 |
| Grille épineuse | Tendrils of Terror | S 42352, 42394, 42397 | croix, largeur 4 |
| Mise à mort épineuse | Thorny Deathmatch | S 42376 | lien |
| Mise à mort épineuse gigantesque | Demolition Deathmatch | S 42390 | trois liens |
| Mise à mort épineuse emprisonnée | Debris Deathmatch | S 42416 | quatre liens |
| Dissémination de graines | Strange Seeds | S 42391, 42392, 43274 | cercle de 6 |
| Grosse graine | Killer Seeds | S 42395 | cercle de 6 |
| Spéciale brutale ultime (SPOILER) | Special Bombarian Special | S 42417 à 42419 | tout le terrain |

SPOILER : « Spéciale brutale » est l'attaque propre au boss du match 3 du premier palier (37899 à 37908 et 37931 à 37941) `[O]`. La fiche décrit ces deux attaques sans les nommer. « Impact brutal » et « Lariat épineux » rappellent aussi ce boss, plus faiblement : la fiche les garde, le joueur les lit à l'écran.

États `[O]` (Status) : Mise à mort épineuse I à IV (*Thorns of Death*, 4499 à 4502 et 4466 à 4469 : au niveau IV, les PV tombent d'un coup), Malédiction pétrificante (*Stone Curse*, 4537 : une attaque met à terre).

Butin (Lodestone) `[O]` : normal, 10 mémoquartz mathématiques et 5 mnémoniques, jetons « Holo-… des poids lourds-légers » (casque, armure, gantelet, jambard, accessoire), rouleau d'orchestrion « Not Afraid » ; sadique, 15 mémoquartz mnémoniques, un « Registre des poids lourds-légers - tome 3 », coffres d'équipement de torse et de jambes de niveau d'objet 760, deux matériaux de renforcement.

## match3-normal

CGW = Console Games Wiki, IV = Icy Veins, GE = Gamer Escape, G8 = Game8, IM = いまさら攻略, BG = BEAR GAME, SK = Skycoach, BM = bossmod.

- Plateforme carrée, on peut en tomber (CGW, IV, IM) `[V]`.
- Impact brutal : trois coups (CGW, GE, G8, BM), puis six (CGW, GE, BM), puis huit (GE, IM ; G8 dit huit dès la première fois de la dernière arène) `[V]`. CGW ne cite pas les huit.
- Massue : cercle autour du boss ; épée : tout sauf près du boss (tous) `[V]`. L'arme se voit dans sa main (GE, IM). Puis coup partagé entre les deux tanks (tous) `[V]`. Quel tank est marqué : le second pour CGW, l'un des deux pour GE et IM ; la fiche dit « un tank ».
- Sac de spores : quatre cercles, deux tiges chacun (CGW, GE, G8, IM), un cercle au bout de chaque tige (les quatre) `[V]`. Les quatre premiers points explosent-ils une seconde fois ? Oui pour G8 et IM (douze cercles), CGW et GE n'en comptent que huit `[?]` : la fiche conseille de ne pas s'y réfugier. Il reste deux places sûres au milieu (IV, GE, SK), deux dans des coins (GE, recoupé par IV et G8 en sadique) `[V]`. Le dessin exact n'est pas documenté en normal : pas de schéma.
- Impact épineux : partage à huit, sur un soigneur (IV), un joueur au hasard (CGW, IM) ; puis cercle rouge et huit cônes (CGW, GE, G8) `[V]`. Angle de 30° : BM ; orientation non sourcée, le schéma le dit.
- Plantes : trois croix, un anneau (CGW, GE, G8, SK) ; à interrompre (CGW, IV, G8, IM) ; l'anneau d'abord (GE, G8, IM, SK) `[V]`. Les corps servent d'abri (CGW, IV, G8, IM) `[V]`.
- Vague de pétrification : se cacher derrière une plante, vivante ou non (tous) `[V]`. Se retourner : GE le conseille en plus et dit que cela ne suffit pas ; SK dit que c'est inutile. Pétrifié, tout dégât est mortel (CGW, IV, BG) `[V]`.
- Explosion : trois chutes en triangle ; du troisième repère vers le premier (IV, G8, BG) ou à l'opposé du premier en tournant (CGW) `[V]`. IM prévient de ne pas aller jusqu'au bord `[R]`. Une nouvelle arme est préparée à ce moment (IV, GE, BM) `[V]`.
- Projection vers le nord : bord nord (CGW, IV, GE, G8) `[V]` ; au milieu du bord : BM `[R]`, cohérent avec la largeur de la deuxième arène `[O]`.
- Deuxième arène : trois murs, nord, nord-est, sud-ouest (CGW) ; trois murs (IV, GE) `[V]`. Massue d'abord (CGW, G8, IM), puis épée avec saut (CGW, G8, IM, GE) `[V]`. Compétence de charge dangereuse (CGW, IV, IM) `[V]`. Pas de coup sur les tanks (CGW, GE) `[V]`.
- Regard brutal : ligne et cercle par joueur (tous) `[V]`. Étincelle brutale : un tank (tous), marqué au hasard ou le second (IM) `[V]`. Règne des épines (tous) `[V]`.
- Nuage de spores : trois vagues (CGW, IV, GE, G8, IM) avec l'épée et un saut (CGW, G8, IM) `[V]` ; aller vers le mur à la liane (CGW, IV, GE, IM) `[V]` ; SK dit l'inverse, écarté.
- Explongeon : gros dégâts, le sol casse (tous) `[V]`.
- Troisième arène : bord en feu (CGW, SK), zone de dégâts (IM) `[V]`. Deux armes, celle qui brille (tous) ; Règne des épines sans incantation (CGW, GE, G8) `[V]`.
- Lariat : le côté du bras qui brille, plus de la moitié (CGW, GE, G8, BG, SK) ; il finit au mur d'en face (CGW, IV, GE) `[V]`. Puis l'arme opposée (GE, IV, CGW) `[V]`. Un tiers de l'arène reste sûr (CGW) `[R]`. Quel bras brille par rapport à l'arme : non précisé en normal, voir sadique.
- Plongeon brutal, tour à prendre tous ensemble (tous) `[V]`. Puis pétrification (CGW, GE, G8, IM) et Impact brutal (CGW, GE, G8, BM) `[V]`.
- Suite : arme simple et coup des tanks, Impact épineux, deux armes avec Regard brutal (CGW, GE, G8, BM), Règne des épines avec la seconde (CGW, G8, BM) `[V]`, puis répétition (tous) `[V]`.

## match3-sadique

IV, G8, CGW et BM comme ci-dessus ; HL = MMOGAH, d'après Hector Lectures.

- Une esquive ratée : dégâts réduits de 35 % (*Damage Down*) pendant 30 s (CGW) `[R]`. Deux équipes de quatre et places fixes (IV, G8) `[V]`.
- Impact brutal : six coups, jusqu'à huit (G8, HL) `[V]`.
- Balayage proche ou éloigné après la zone de l'arme (IV, G8, HL) `[V]` ; invulnérabilité d'un tank possible (G8, HL) `[V]`, dans la première arène seulement (G8) `[R]`. Quatre fois (IV, BM) `[V]`.
- Éparpillement des graines : les quatre plus proches et les quatre plus loin, attribution au hasard (HL, IV, G8) ; graines et lignes en huit directions ; quatre cercles à déposer, qui réexplosent en plus grand (IV, G8, HL) `[V]`. Le sens de rotation et les places changent selon la méthode : la fiche n'en impose pas.
- Ensevelissement : un partage par soigneur, quatre et quatre (IV, G8, HL ; BM : deux à quatre joueurs) `[V]` ; est et ouest, ou coins intérieurs, selon l'attribution (IV), toujours est et ouest dans une méthode de HL : la fiche renvoie à la méthode du groupe. Les cercles déposés explosent en grand environ 5 s après (BM) ; s'en éloigner (IV, HL) `[V]`. Vulnérabilité magique (IV) `[R]`.
- Plantes : deux anneaux et deux croix, les tanks interrompent les anneaux (G8, IV, HL) ; Grande tempête de vent si elles survivent, fatale au groupe (HL, BM ; G8 et IV donnent la même échéance) `[V]`.
- Impact épineux : partage, puis un cône par joueur, chacun sa direction (IV, G8, HL) `[V]`. Projection au nord (IV, G8, HL) `[V]`.
- Suite mur, Regard brutal, Règne des épines, trois fois (IV ; G8 et HL pour les deux premières et la dernière) `[V]` ; cercles des joueurs non affichés (IV) `[R]`.
- Mise à mort épineuse : lien sur le joueur visé en priorité, blesse selon la distance ; échange par Provocation si le tank lié est marqué (IV, G8, HL) `[V]`.
- Mise à mort épineuse gigantesque : trois liens (IV, G8, HL) `[V]` ; échangeables avant de devenir une ronce seulement (HL) `[R]`. Étincelle dans le coin (IV, HL) `[V]`.
- Dissémination de graines : quatre fois deux joueurs, un DPS et un tank ou soigneur (IV, HL), puis Grosse graine par paires (IV, G8, HL) `[V]`. Méthodes différentes d'un guide à l'autre (Bilibili, Zenith, さり式, いしあ式, EU Fixed) : aucune n'est détaillée.
- Troisième arène : bord mortel (IV) `[R]`. Lariat : l'arme utilisée disparaît et le boss balaie de ce côté ; côté sûr, le bras qui tient encore une arme (IV dans sa liste des attaques, G8, et HL : à l'opposé de l'arme qui a brillé) `[V]`. IV, dans sa stratégie, dit l'inverse de sa propre liste : non repris.
- Plongeon brutal pris par un tank invulnérable (IV, G8, HL) `[V]`.
- Mise à mort épineuse emprisonnée : quatre liens pour soigneurs et distance (IV, G8, HL) ; un lien trop tendu tue (G8, HL) ; Grosse graine par paires aux quatre côtés ; plantes pétrifiées puis tuées d'un coup (IV, G8, HL) `[V]`.
- Seconde série de graines : mêlée au nord-ouest (IV, G8, HL) ; places aux bords ou un peu à l'intérieur des coins ; puis regroupement au centre si la mêlée a les graines, au sud-ouest sinon (IV, G8) `[V]`.
- Dernier mélange : quatre graines d'un groupe de rôles, arme, Lariat, quatre autres graines, seconde arme, Plongeon (IV, G8, HL) `[V]`.
- Fin : balayage, Impact brutal, puis Spéciale brutale ultime, qui met fin au combat (IV, G8, HL) `[V]` ; vers 11 min 10 s (IV seul) `[R]`.
