# Sources — fiche d'instance : Le Trône du Sacrifice et Le Trône du Sacrifice (extrême)

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire d'un défi qui conclut l'épopée de Shadowbringers (patch 5.3). La fiche et la note carrefour n'en reprennent que ce que dit defi-niveau-80-patch-5-3-spoiler.

Deux missions du patch 5.3 : « Le Trône du Sacrifice » (défi d'épopée) et « Le Trône du Sacrifice (extrême) ».

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — 5.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/c7292355899ba4a73a772acc2d349cb618657cfa | 2027-01-01 | 5.3 | Ajout des deux missions (noms masqués « ??? »), accès à l'extrême, échange |
| Lodestone FR — 5.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/bc8f4a5330e6081e382f2d9a8d6bbee238ce4769 | 2027-01-01 | 5.4 | Écho dans les deux versions ; extrême déplacé vers l'outil de mission |
| Lodestone FR — 5.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/c2f38826a8787c3690c5246530e5fcfd1ad28136 | 2027-01-01 | 5.5 | Extrême : monture plus fréquente, et contre 99 totems |
| Lodestone FR — 6.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/ec1ebd5869e7f913e1e99a3e4f0db60e00c076c2/ | 2027-01-01 | 6.0 | « Sans restriction » ouvert aux missions de Shadowbringers ; coffre d'arme |
| Lodestone FR — 5.31 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index) | 2027-01-01 | 5.31 à 7.58 | Recherche du nom de la mission dans chaque note : rien sur les mécaniques |
| XIVAPI v2 (`language=fr` et `en`) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/n4ff/01` | 2027-01-01 | version de données a6763f1ad063eb10 | Missions, quêtes, actions, effets, répliques, carte |
| CGW — The Seat of Sacrifice ; The Seat of Sacrifice (Extreme) | https://ffxiv.consolegameswiki.com/wiki/The_Seat_of_Sacrifice ; https://ffxiv.consolegameswiki.com/wiki/The_Seat_of_Sacrifice_(Extreme) (`action=raw`) | 2027-01-01 | 5.3, retouché depuis | Les deux combats |
| Thonky — The Seat of Sacrifice | https://www.thonky.com/final-fantasy-xiv/duties/the-seat-of-sacrifice | 2027-01-01 | 5.3 | Normal |
| FF14 Yoshūshitsu (japonais) | https://ru-eka.com/archives/5564 | 2027-01-01 | 5.3, publié le 2021-09-23 | Normal, pour débutants |
| Game8 (japonais) — normal ; extrême | https://game8.jp/ff14/346769 ; https://game8.jp/ff14/346577 | 2027-01-01 | 5.3, pages mises à jour en 2026 | Les deux combats ; schémas d'arène de l'extrême relevés |
| HungryChad — normal ; extrême | https://www.hungrychad.com/2020/08/ffxiv-the-seat-of-sacrifice-normal-guide.html ; https://www.hungrychad.com/2020/08/ffxiv-the-seat-of-sacrifice-extreme-guide.html | 2027-01-01 | 5.3, août 2020 | Ordre des attaques, placements |
| PC Gamer — extrême | https://www.pcgamer.com/ffxiv-seat-of-sacrifice-extreme/ | 2027-01-01 | 5.3, 2020 | Extrême |
| Neko14 (japonais) — extrême | https://neko14.com/2020/08/13/post-920/ | 2027-01-01 | 5.3, août 2020 | Extrême, vu par un soigneur |
| BossmodReborn (code source) | https://github.com/FFXIV-CombatReborn/BossmodReborn — `T04WarriorOfLightP1.cs`, `Ex6WarriorOfLight.cs` | 2027-01-01 | 5.3 | Formes et tailles des attaques |

Non lus : Gamer Escape (page vide). Écartés : Toolify et Eorzean Tavern, qui contredisent les autres et semblent générés. Non regardées : les vidéos liées par CGW et FF14 Yoshūshitsu.

## defi-niveau-80-patch-5-3-spoiler

- Le titre est masqué (`titre_revelateur: true`) et le `slug` neutre, par prudence : la note 5.3 l'a masqué (« ??? ») à la sortie.
- SPOILER : l'adversaire s'appelle Guerrier de la Lumière primordial (*Warrior of Light*), BNpcName 9462 `[O]` ; c'est Élidibus (*Elidibus*) d'après la description anglaise de la mission. La fiche écrit « Le boss », sans marque : le nom anglais est aussi celui qu'on donne au joueur, et le masquer toucherait tout le site.
- SPOILER : les quêtes 69313 « Des Guerriers pas comme les autres » (*The Converging Light*) et 69314 « Porteur d'espoir » (*Hope's Confluence*), ainsi que leurs PNJ, ne sont pas cités dans la fiche.
- SPOILER : aucun objectif « Vaincre … » trouvé pour ces missions ; seulement des répliques (InstanceContentTextData 25401 à 25440) `[O]`, qui racontent l'histoire. Aucune n'est reprise, pas même celle qui annonce le moment de la Transcendance.
- SPOILER : les scènes du milieu du combat (le lieu où le groupe est emporté, celui qui l'aide) ne sont pas racontées.
- SPOILER : les alliés du boss sont des aventuriers d'autrefois, un par job (mages noir et blanc, chevalier noir, barde, ninja, invocateur, guerrier). La fiche décrit l'attaque, pas qui la lance, et écrit « deux ennemis » pour ceux de l'extrême.
- Attaques décrites sans être nommées : Sommation des braves (*Specter of Light*), Lame de Lumière (*Sword of Light*), Âme brave, Desperado et Météore flamboyants (*Radiant Braver*, *Desperado*, *Meteor*), Pas vers la transcendance (*To the Limit*), Taillade croisée ultime (*Ultimate Crossover*), Ascendance, Téléportation absolue (*Absolute Teleport*), Invincibilité véritable (*True Hallowed Ground*).
- La quête 69198 est citée dans un texte, pas par une étape `quete` : une fiche au titre masqué masquerait son nom sur tout le site, alors qu'elle sert à plusieurs extrêmes.

## defi-niveau-80-patch-5-3-acces

Missions `[O]` (ContentFinderCondition) :

- 738 « Le Trône du Sacrifice » (*the Seat of Sacrifice*) : niveau 80, niveau d'objet 465, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS), 60 minutes. Dans la mission aléatoire des défis et celle des mentors.
- 739 « Le Trône du Sacrifice (extrême) » (*the Seat of Sacrifice (Extreme)*) : niveau 80, niveau d'objet 480, 8 joueurs, 60 minutes. Dans celle des mentors seulement.
- Plafond d'équipement : `ItemLevelSync` vaut 0 pour les deux ; la feuille ParamGrow donne 530 au niveau 80, le niveau auquel elles synchronisent `[O]`.
- Renforts ni Adjuration : aucun `[O]`. La feuille DawnContent ne contient ni 738 ni 739.
- « Sans restriction » : permis pour les deux (`AllowUndersized`), depuis la 6.0 `[O]`.

Accès :

- Normal : pendant la quête d'épopée 69314, niveau 80 ; son paramètre INSTANCEDUNGEON0 vaut 20071, le contenu de la mission 738 `[O]`. Confirmé par CGW et Thonky `[V]`. La quête d'avant, 69313, ouvre un donjon (INSTANCEDUNGEON0 = 75) `[O]`. Game8 cite la 69313 comme quête de départ `[R]` : la fiche suit les données.
- Extrême : avoir fini une quête d'épopée masquée « ??? » (celle du normal `[R]`, d'après Neko14), puis parler au ménestrel itinérant à Cristarium (7.5, 12.5) `[O]` (5.3). CGW demande la quête 69198 « Un ménestrel du premier monde » (*Minstrel from Another Mother*) `[R]`, prérequis 69190, dernière quête de la 5.0 `[O]`. Elle précède donc ce défi et sert aux extrêmes de l'épopée de Shadowbringers : la mission n'a pas de quête à elle, et aucune entrée au catalogue du site. Il faut avoir réussi le normal, sans avoir fini toute l'épopée de la 5.3 `[R]` (Neko14).
- À la sortie, l'extrême passait par l'outil de raid ; depuis la 5.4, par l'outil de mission `[O]`.
- Écho depuis la 5.4 : après un échec survenu au moins 3 minutes après le début, 10 % de plus par échec, jusqu'à 50 % en normal ; 5 %, jusqu'à 25 % en extrême `[O]`.
- Récompense de l'extrême : échange auprès de Fathard, à Eulmore (10.2, 11.7) `[O]` (5.3). Monture plus fréquente depuis la 5.5, et contre 99 Totems de Lumière `[O]`.
- Aucune mécanique changée depuis la sortie dans les notes 5.31 à 7.58 `[O]` : les guides de 2020 et 2021 restent valables.

Carte `[O]` : `n4ff/01`, SizeFactor 400, la même pour les deux territoires (922 et 923). Le carré dessiné est centré (50 %, 50 %) et large d'environ 50 unités du jeu (mesuré) ; CGW donne 50 × 50, réduit à 40 × 40 par le bord dangereux `[V]` (CGW, BossmodReborn). Dans la fiche, `cote: 10` : une unité vaut 1,95, et l'arène utile va de 10,9 à 89,1.

Le bord : mortel pour CGW, saignement pour PC Gamer et BossmodReborn `[?]` : la fiche dit « dangereux ». En normal, BossmodReborn donne la même arène de 40 et le même saignement, et Thonky parle d'une zone qui blesse `[V]`.

Actions `[O]` (rayon et largeur en unités du jeu ; numéros normal / extrême) :

| Anglais | Français | Numéros | Forme |
|---|---|---|---|
| Terror Unleashed | Déchaînement de la terreur | 20263 / 20233 | tout le groupe |
| Solemn Confiteor | Confiteor solennel | 20266 / 20236 | cercle, rayon 6 |
| Coruscant Saber | Fureur flamboyante | 20240, 20241 / 20209, 20210 | cercle, rayon 10 ; anneau (trou de 5 pour BossmodReborn) |
| Imbued Coruscance | Magilame Fureur flamboyante | 20299, 20300 / 20297, 20298 | les mêmes |
| Absolute Fire III ; Absolute Blizzard III | Méga Feu absolu ; Méga Glace absolue | 20270, 20269 | tout le groupe |
| Absolute Stone III | Méga Terre absolue | — / 20268, 20203 | cônes étroits |
| Absolute Holy | Miracle absolu | 20267, 20237 / 20202 | cercle à partager, rayon 6 |
| Absolute Flash | Magilame Flash | — / 20271, 20206 | regard |
| Imbued Saber | Magilame | 20242, 20243 / 20211 à 20214 | |
| Quintuplecast | Quintuple sort | — / 20207 | |
| Sword of Light, Shining Wave | Lame de Lumière, Épée flamboyante | 20290, 20262 / 20232 | cône, rayon 50 (53° pour BossmodReborn : le triangle) |
| Cauterize | Cautérisation | 20261 / 20231 | bande de 40, largeur 20 |
| The Bitter End | Éradication | 20264 / 20234 | une cible |
| Elddragon Dive | Piqué du dragon ancien | 20265 / 20235 | tout le groupe |
| Meteor Impact ; Meteoric Burst | Impact de météore ; Rafale de Météore | 20257, 20258 / 20227, 20228 | cercle, rayon 4 ; tout le groupe si vide |
| Brimstone Earth | Terre de soufre | 20254 / 20223 | cercle, rayon 6, puis grandit |
| Deluge of Death | Averse mortelle | 20256 / 20226 | dégâts selon la distance |
| Radiant Braver | Âme brave flamboyante | 20246 / 20215 | cône (90° pour BossmodReborn) |
| Radiant Desperado | Desperado flamboyant | 20248 / 20217 | bande, largeur 8 |
| Radiant Meteor | Météore flamboyant | 20251 / 20220 | cercle, rayon 20 |
| Suiton: San ; Katon: San | Suiton : San ; Katon : San | 20252, 20253 / 20221, 20222 | recul de 30 (BossmodReborn) ; partage, rayon 6 |
| Flare Breath | Souffle brasier | 20260 / 20230 | cône (90° pour BossmodReborn) |
| Perfect Decimation | Décimation parfaite | 20259 / 20229 | cônes (45° en normal pour BossmodReborn) |
| Ultimate Crossover | Taillade croisée ultime | 21627, 21628 / 21372, 20826 | tout le groupe |

Effets `[O]` : Marcheur des limbes véritable (*True Walking Dead*, 2303) disparaît si l'on récupère l'équivalent de ses PV maximums ; Chaleur (*Pyretic*, 960) blesse à chaque action ; Congélation (*Deep Freeze*, 3480). Actions de rôle `[O]` : Interjection (*Interject*, 7538), Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559), Provocation (*Provoke*, 7533).

## defi-niveau-80-patch-5-3-normal

Le Trône du Sacrifice, mission 738. CGW, Thonky, FF14 Yoshūshitsu, Game8 et HungryChad écrivent séparément et concordent.

- 1 PV pour tous, remonter au maximum avant la fin du compte à rebours `[V]` ; environ 15 secondes, tanks les plus longs à soigner, un bouclier ne compte pas `[R]` (FF14 Yoshūshitsu).
- Épée entourée d'anneaux : sûr au pied du boss ; sans anneaux : cercle autour de lui `[V]` (CGW, HungryChad, Game8). Cercles sous quatre joueurs `[V]`.
- Feu : symbole « pause », ne rien faire 3 secondes, attaques automatiques comprises ; glace : symbole « lecture », bouger `[V]` (Thonky, CGW, FF14 Yoshūshitsu). Rouge et bleu, et marcher quand on a oublié l'élément `[R]` (FF14 Yoshūshitsu).
- Élément mis en réserve, relâché avec le coup d'épée, sans symbole `[V]` (CGW, FF14 Yoshūshitsu).
- Triangle : départ au nord, sûr au nord-ouest et au nord-est ; un dragon au nord frappe ensuite une moitié `[V]` (FF14 Yoshūshitsu, Game8 ; Thonky pour la règle). Taille du triangle : BossmodReborn `[R]`. Le dragon à l'est du schéma est un exemple.
- Transcendance de DPS hors d'une incantation : le boss se rend invincible 8 secondes `[R]` (CGW).
- Touches : 15 secondes, la jauge ne doit pas se vider, un seul échec fait perdre tout le monde `[V]` (CGW, Thonky, FF14 Yoshūshitsu) ; même un joueur K.-O. participe `[R]` (CGW). Pas d'annonce avant `[R]` (FF14 Yoshūshitsu).
- Transcendance de tank de niveau 3 obligatoire `[V]` ; trois barres rendues au groupe `[R]` (CGW). Moment : environ 5 secondes après les quatre barres du boss (HungryChad) ; au message du jeu (CGW, BossmodReborn) ; barres pleines et réplique terminée (Game8, FF14 Yoshūshitsu). Le moment est donc `[V]`, le délai de 5 secondes `[R]`. Point de reprise ensuite `[V]`.
- Quatre cercles à deux joueurs `[V]`. Places variables, relevées seulement par BossmodReborn `[R]` : pas de schéma.
- Deux zones qui grandissent dans deux coins opposés, avec le dragon ; puis marque de distance sur un joueur, partage sur un autre `[V]` (CGW, Thonky, HungryChad, FF14 Yoshūshitsu). Dragon au nord `[V]` (CGW, FF14 Yoshūshitsu) ; HungryChad dit un côté au hasard. Coins et taille finale (15, lue pour l'extrême) du schéma : exemple `[?]`.
- Une barre : trois joueurs (CGW, FF14 Yoshūshitsu, Game8 ; HungryChad dit deux), cônes sans marque au sol, côtés différents `[V]`. Le quatrième côté laissé libre du schéma est un exemple `[?]`.
- Deux barres : une ligne par soigneur, l'une après l'autre, à gauche et à droite du boss, quatre et quatre ; deux touches tuent `[V]` (FF14 Yoshūshitsu, CGW, Thonky).
- Trois barres : quatre joueurs, très grands cercles ; s'écarter `[V]` (Thonky, Game8, FF14 Yoshūshitsu) ; marqués dans les coins `[V]` (Thonky, FF14 Yoshūshitsu), les autres au milieu `[R]` (Thonky).
- Deux triangles `[V]` ; règle des départs voisins ou opposés `[R]` (FF14 Yoshūshitsu), conforme à la géométrie de BossmodReborn.
- Vague : recul depuis un bord, se tenir près de l'eau, ou l'annuler ; puis partage `[V]` (Thonky, Game8, CGW).
- Quatre petits dragons reliés à quatre joueurs, à tourner vers l'extérieur `[V]` ; cercles sur quatre joueurs en même temps `[R]` (Game8). Place des dragons dans le schéma : reprise de l'extrême `[?]`.
- Huit cônes en deux fois `[V]` (CGW, Thonky, HungryChad), d'abord aux points cardinaux `[R]` (HungryChad) ; feu (Game8) ou glace (HungryChad) en même temps `[R]`.
- Ordre de la deuxième partie, puis reprise depuis le début `[V]` (HungryChad, Game8 pour l'ordre ; HungryChad pour la reprise).

## defi-niveau-80-patch-5-3-extreme

Le Trône du Sacrifice (extrême), mission 739. CGW, Game8, HungryChad, PC Gamer et Neko14 écrivent séparément et concordent.

- Places : tanks et soigneurs aux points cardinaux, DPS dans les diagonales ; une paire par coin `[V]` (Game8, HungryChad, PC Gamer, CGW). Coins du schéma : tank et DPS au nord-ouest et au sud-est, soigneur et DPS au nord-est et au sud-ouest `[V]` (Game8, HungryChad).
- 1 PV : 12 secondes `[R]` (CGW). Cercles sous tous, au centre, puis huit cônes `[V]`.
- Barres : 3 météores sur les quatre DPS ou les quatre tanks et soigneurs, 2 lignes sur les soigneurs, 1 cône par rôle ; rien ne marque les cibles `[V]` (CGW, Game8). Dans la première partie, toujours 3, puis 2, puis 1 `[V]`.
- Cônes : tanks au nord, DPS au sud, soigneurs à l'est ou à l'ouest `[V]` (Game8, HungryChad). Game8 et Neko14 signalent aussi un soigneur de chaque côté `[R]`.
- Coup d'épée chargé : terre d'abord, lumière ensuite ; feu ou glace, et forme de l'épée, inversés la seconde fois `[V]` (CGW, Game8).
- Trois triangles : un bord sur quatre reste libre, partage juste après `[V]`. Petites places du schéma : schéma de Game8 et géométrie de BossmodReborn `[R]`.
- Coup de tank : fragilité physique de 15 secondes (CGW), échange `[V]`.
- Dragon, cercles au centre, regard `[V]` ; le dragon charge après le regard pour Game8, avant pour HungryChad `[?]` : la fiche dit qu'ils se chevauchent ; effet du regard : dégâts réduits (CGW) ou étourdissement (Game8) `[?]`.
- Deux ennemis : à l'ouest et à l'est, éloignés (proches, ils sont protégés), sort à couper `[V]` (CGW, HungryChad, Game8, PC Gamer). Marques sur les quatre DPS (CGW, HungryChad, chronologie de Game8 ; son texte dit trois). Partages soigneur et tank, cercles pour les DPS, liens pour tanks et soigneurs `[V]`. Chaque ennemi rend une barre et demie `[V]` (CGW, Game8).
- Transcendance de tank obligatoire : dès que les quatre barres sont pleines, ou à la réplique qui suit `[V]` (Game8, CGW). Le groupe perd beaucoup de PV même protégé `[R]` (Neko14).
- Dernière partie : quatre séries dans un ordre au hasard, les cinq sorts toujours en deuxième `[V]` (CGW, Game8, PC Gamer).
- Cinq sorts annoncés par des symboles, puis triangles plus rapides sans partage et coup de groupe `[V]`.
- Vague : quatre partages à deux, le long du bord de l'eau, ou recul annulé et paires en croix autour du boss `[V]` (Game8, Neko14 ; CGW et HungryChad pour la première façon). Eau à l'est ou à l'ouest `[V]` (Game8, Neko14). Élément chargé avant : terre ou lumière `[V]` (CGW, Game8) ; HungryChad dit feu, glace ou terre. L'ordre des paires change selon les guides : celui du schéma suit HungryChad `[R]`.
- Dragons et flèches rouges : marqués aux points cardinaux, liens dans les coins, puis on inverse `[V]`.
- Zones : DPS dans les coins, puis trois marques, un partage au centre `[V]` (Game8, HungryChad). CGW dit quatre joueurs et trois joueurs au hasard, PC Gamer quatre joueurs `[?]`. Trois marques, sur un tank, un soigneur et un DPS `[R]` (Game8). Tank au nord, DPS au sud `[R]` (Game8) ; soigneur à l'est dans sa macro, à l'ouest sur son schéma `[?]` : la fiche dit de choisir.
- Huit cercles, paires 1-5, 2-6, 3-7, 4-8 `[V]`.
- Dernière attaque : incantation de 10 secondes `[R]` (CGW).
- Schémas relevés à l'œil sur ceux de Game8 et ramenés à l'échelle `[R]`.
