# Sources — fiche d'instance : Le Mont du Supplice et Le Mont du Supplice (extrême)

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire d'un défi de l'épopée d'Endwalker (6.3). La fiche et la note carrefour n'en reprennent que ce que dit defi-niveau-90-patch-6-3-spoiler.

Deux missions du patch 6.3 : « Le Mont du Supplice » (défi d'épopée) et « Le Mont du Supplice (extrême) ».

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 6.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/effe38bb429b553455582b9091a34d22bce2af9a/ | 2027-01-01 | 6.3 | Ajout des deux missions (titres masqués « ??? »), accès, mission aléatoire |
| Lodestone FR — 6.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a25b89e87ce747f28fc45353fcb26b8e56333a86/ | 2027-01-01 | 6.4 | Écho ; extrême déplacé vers l'outil de mission |
| Lodestone FR — 6.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/90af3dab13baa2713fc9f0ae37e658422e0d2bf6/ | 2027-01-01 | 6.5 | Monture plus fréquente, échange contre 99 totems |
| Lodestone FR — 7.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/dfacdc73285bfbeca1d9abf632440e46d1c9a99d/ | 2027-01-01 | 7.0 | Extrême ajouté aux Aventures imaginaires de Khloe |
| Lodestone FR — toutes les autres notes de 6.31 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index) | 2027-01-01 | 6.31 à 7.58 | Recherche du nom de la mission et du boss : aucun changement du combat |
| XIVAPI v2 (`language=fr` et `en`) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/m5fa/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Missions, quêtes, actions, effets, répliques, carte |
| CGW — Mount Ordeals | https://ffxiv.consolegameswiki.com/wiki/Mount_Ordeals (`action=raw`) | 2027-01-01 | 6.3 | Combat normal |
| CGW — Mount Ordeals (Extreme) | https://ffxiv.consolegameswiki.com/wiki/Mount_Ordeals_(Extreme) (`action=raw`) | 2027-01-01 | 6.3 | Extrême : attaques, chronologie, explications détaillées |
| Icy Veins — Mount Ordeals Trial Guide | https://www.icy-veins.com/ffxiv/mount-ordeals-trial-guide | 2027-01-01 | 6.3, 2023-01-10 | Combat normal, par Lyra |
| Icy Veins — Mount Ordeals Extreme Trial Guide | https://www.icy-veins.com/ffxiv/mount-ordeals-extreme-trial-guide | 2027-01-01 | 6.3, ajouté le 2023-01-10 (l'en-tête dit « 2021 », par erreur) | Extrême, par Lyra |
| Thonky — Mount Ordeals | https://www.thonky.com/final-fantasy-xiv/duties/mount-ordeals | 2027-01-01 | 6.3 | Combat normal, rédigé séparément |
| Game8 (japonais) — défi normal | https://game8.jp/ff14/507195 | 2027-01-01 | 6.3, page mise à jour le 2026-09-07 | Combat normal, quelques schémas |
| Game8 (japonais) — défi extrême | https://game8.jp/ff14/507079 | 2027-01-01 | 6.3 | Extrême, environ 50 schémas d'arène relevés |
| BossMod (code source) | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker (T05, Ex5) | 2027-01-01 | — | Formes, règle des anneaux, ordre des attaques |

Non regardées : les vidéos liées par CGW, Icy Veins et Game8.

## defi-niveau-90-patch-6-3-spoiler

- La base marque le nom de la mission `SPOILER` ; la fiche porte `titre_revelateur: true` et un `slug` neutre.
- SPOILER : l'adversaire s'appelle Rubicante, BNpcName 12054 `[O]`. La description de la mission et ses répliques racontent l'histoire : la fiche écrit « le boss ».
- SPOILER : la quête du normal est donnée par Nahbdeen `[O]` : la fiche ne nomme ni la quête, ni le PNJ.
- Aucun objectif « Vaincre … » : `ContentTodo` vaut 0 ; les textes 35700 à 35729 sont des répliques `[O]`. Aucune n'est reprise.
- « Purgatoire vermillon » se dit en anglais *Ordeal of Purgation*, qui reprend un mot du titre anglais : la fiche n'en donne que le nom français.
- La description de l'effet « Malédiction des flammes spectrales » (*Penance*, Status 3477) nomme le boss : l'effet n'est pas cité.
- Le totem de l'extrême porte un titre du boss : non repris dans la fiche ni dans la note.

## defi-niveau-90-patch-6-3-acces

Missions `[O]` (ContentFinderCondition) :

- 886 « Le Mont du Supplice » (*Mount Ordeals*) : niveau 90, niveau d'objet 595, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS), 60 minutes. Dans la mission aléatoire des défis (données et note 6.3) et celle des mentors.
- 924 « Le Mont du Supplice (extrême) » (*Mount Ordeals (Extreme)*) : niveau 90, niveau d'objet 610, 8 joueurs, 60 minutes. Dans la mission aléatoire des mentors, pas dans celle des défis. En 6.3, une équipe complète inscrite par l'outil de raid ignorait le niveau d'objet minimum `[O]` ; non vérifié depuis le passage à l'outil de mission `[?]`, donc absent de la fiche.
- Les deux datent du patch 6.3 : la note 6.3 ajoute « ??? (défi) » (595) et « ??? (extrême) » (610) `[O]` ; CGW donne 6.3 pour les deux `[V]`.
- Plafond d'équipement : `ItemLevelSync` 0 pour les deux missions ; la feuille ParamGrow donne 660 au niveau 90, plafond appliqué par la synchronisation de niveau `[O]`.
- Renforts : aucun `[O]`. La feuille DawnContent (missions proposées avec des Renforts ou l'Adjuration) ne contient ni l'une ni l'autre (contenus 20086 et 20087).
- « Sans restriction » : permis pour les deux (`AllowUndersized`) `[O]`. Un groupe déjà formé y joue à son vrai niveau ; au-delà du niveau 90, c'est bien plus facile (voir `.kb/game/systemes/defis/lancer-en-recherche-equipe.md`) `[R]`.

Accès :

- Normal : pendant la quête d'épopée 70213 « Les menées du néant » (*Desires Untold*), niveau 90 `[O]` ; son paramètre INSTANCEDUNGEON0 vaut 20086, le contenu de la mission 886 `[O]`. Confirmé par CGW, Thonky et Icy Veins `[V]`. La note 6.3 masque la quête (« ??? »).
- Extrême : avoir terminé la quête d'épopée (« ??? » dans la note 6.3), puis parler au ménestrel errant à Vieille Sharlayan (12.7, 14.2) `[O]`. Icy Veins nomme *Desires Untold* `[R]`. CGW donne comme quête requise « Vers sharlayanais » (*I Wandered Sharlayan as a Minstrel*, 69707) `[R]`, donnée par ce ménestrel. Elle sert à tous les extrêmes d'Endwalker : la mission n'a pas de quête à elle, donc aucune entrée au catalogue du site.
- À la sortie, l'extrême passait par l'outil de raid (6.3) ; depuis la 6.4, par l'outil de mission `[O]`.
- Écho depuis la 6.4 : après un échec survenu au moins 3 minutes après le début, 10 % de plus par échec, jusqu'à 50 % en normal ; 5 %, jusqu'à 25 % en extrême `[O]`.
- Récompense de l'extrême : deux totems par victoire, dix pour une arme `[V]` (CGW, Icy Veins ; Game8 pour les deux totems), auprès de Nesvaaz, à Radz-at-Han (10.6, 10.0) `[O]`. La monture tombe plus souvent depuis la 6.5 et s'échange contre 99 totems depuis la 6.5 `[O]`.
- Aucune note de 6.31 à 7.58 ne change une mécanique : les guides de janvier 2023 restent valables.

Carte `[O]` : `m5fa/00`, SizeFactor 400, décalage −100 et −100, la même pour les deux territoires (1095 et 1096). Le disque dessiné est centré (50 %, 50 %) ; son rayon, mesuré sur l'image, est d'environ 79 pixels sur 2048, soit 20 unités du jeu : c'est l'arène de 20 unités de rayon décrite par CGW et BossMod `[V]`. Sur un recadrage de côté 9,3, l'arène va de 8 à 92 et une unité vaut 2,1.

Actions `[O]` (rayon et largeur en unités du jeu ; numéros normal / extrême) :

| Anglais | Français | Numéros | Forme |
|---|---|---|---|
| Inferno | Flambée | 31978 / 32044, 32043 (fin) | toute l'arène |
| Inferno (manteau ouvert) | Flambée | 31962 / 32016 | cercle, rayon 5, à chacun le sien |
| Shattering Heat | Attaque de feu | 31979, 31957 / 32045, 32010 | cercle, rayon 4 (boss) ou 3 (ennemis) |
| Ordeal of Purgation | Purgatoire vermillon | 31940, 33000 / 33001 | incantation de 10 s / 12 s |
| Fiery Expiation | Flamme expiatoire | 31941 / 31983 (triangle), 31984 (carré) | cône ; rectangle 20 sur 80 |
| Arch Inferno | Enfer tourbillonnant | 31943, 31944 / 31993, 31994 | cercle, rayon 5, au centre |
| Inferno Devil | Enfer tournoyant | 31945, 31946 / 31995, 31996 | cercle, rayon 10 |
| Conflagration | Jets enflammés | 31947 / 31997 | bande, largeur 10 |
| Hellscathe | Bouche éruptive | 31951 / — | cercle, rayon 5 |
| Radial Flagration | Jets enflammés radiaux | 31948, 31949 / 31998, 31999 | cônes, portée 21 |
| Spike of Flame | Explosion de feu | — / 32002 | cercle, rayon 5, à chacun le sien |
| Fourfold Flame | Quadruple explosion de feu | — / 32003 | cercle à partager, rayon 6 |
| Twinfold Flame | Double explosion de feu | — / 32004 | cercle à partager, rayon 4 |
| Ghastly Torch | Flamme spectrale | 31956 / 32009 | toute l'arène |
| Ghastly Wind | Vent enflammé spectral | 31958 / 32011 | cône, portée 40 |
| Ghastly Flame | Feu spectral | 31960 / 32013 | cercle, rayon 5 |
| Blazing Rapture | Flammes folles | 31954 / 32007 | toute l'arène |
| Flamerake | Griffes écarlates | 31965 à 31969 / 32023 à 32031 | bande, largeur 12, puis bandes de 8 |
| Soulscald | Calcination terrestre | 31974 / — | |
| Scalding Signal | Calcination terrestre ascendante | — / 32036 | cercle, rayon 10 |
| Scalding Ring | Calcination terrestre circulaire | — / 32037 | anneau, rayon extérieur 20 (intérieur 10 : BossMod) |
| Scalding Fleet | Calcination terrestre brutale | 31976, 31977 / 32038, 32039 | bande, largeur 6 |
| Dualfire | Jets enflammés jumeaux | 32149, 32150 / 32046, 32047 | cône, portée 60 |
| Sweeping Immolation | Vague écarlate | 31970, 31971 / 32032, 32033 | demi-cercle, portée 20 |
| Partial, Total Immolation | Vague écarlate dispersée, concentrée | 31972, 31973 / 32034, 32035 | cercle, rayon 5 (chacun) ou 6 (partage) |
| Flamespire Brand | Marque de flamme maudite | — / 32019 | |
| Blooming, Furious, Stinging Welt | Grosse malédiction explosive, Malédiction explosive massive, Malédiction explosive | — / 32020, 32021, 32022 | cercles, rayon 40, 6 et 6 |
| Flamespire Claw | Griffes enflammées maudites | — / 32040, 32371 | cône, portée 20 |

Effets `[O]` : Étreinte enflammée (*Penitent's Shackles*, Status 3476), tout déplacement est impossible ; Flamme maudite (*Flamespire*, Status 3486 et 3487), une grosse explosion se produit si l'effet est accumulé 5 fois.

## defi-niveau-90-patch-6-3-normal

Le Mont du Supplice, mission 886. CGW, Thonky, Icy Veins et Game8 écrivent séparément et concordent sur les attaques.

- On peut tomber de l'arène `[V]` (CGW, Thonky) ; un joueur tombé peut être relevé après un délai `[R]` (CGW).
- Flambée : tout le groupe `[V]`. Attaque de feu : fort coup sur le premier en inimitié `[V]`, dans un cercle `[O]`.
- Anneaux : trois anneaux, des lignes bleues, huit triangles au bord ; une boule suit la ligne du centre ; le triangle atteint frappe un cône vers le centre ; les joueurs sont immobilisés à la fin de l'incantation ; se placer à côté du triangle `[V]` (les quatre). Ouverture du cône : 60° `[R]` (BossMod ; CGW le dit de l'extrême). Pas de carré orange en normal : aucune source n'en voit (BossMod : « not seen ») `[R]`. Dès la deuxième fois, le trajet peut être coudé `[V]` (Game8, CGW).
- Anneaux qui tournent : l'anneau violet du milieu tourne d'un cran dans le sens des flèches `[V]` (CGW, Thonky, Game8) ; le chemin affiché au départ devient faux `[R]` (Game8). CGW dit que rester près du triangle visé au départ est toujours sûr, parce que la boule part chez un voisin : non repris, rien ne le confirme `[?]`.
- Enfer tourbillonnant : zone dangereuse au centre, deux séries de grands cercles qui tournent au bord `[V]` ; dans le sens des aiguilles d'une montre `[R]` (Game8 ; CGW le dit de l'extrême) ; petits cercles sur des joueurs `[V]` (CGW, Thonky) ; ligne à travers l'arène `[V]` ; huit cônes à la fin `[V]` ; il faut alors avancer d'une place de plus, car les cercles suivent encore `[R]` (Game8). Le milieu repousse ceux qui s'y trouvent d'après Icy Veins, aucun repoussement dans ce combat d'après CGW `[?]` : la fiche dit seulement de ne pas y rester.
- Ennemis : un grand et trois petits ; les battre vite, avant que la jauge monte `[V]` (CGW, Thonky) ; à 100, le groupe meurt `[R]` (CGW ; Thonky dit seulement que la force de l'attaque finale dépend de la jauge). Le grand blesse tout le groupe et laisse une brûlure qui s'accumule `[V]` (CGW, Icy Veins) ; le battre en premier `[V]` (CGW, Game8). Un petit frappe un tank, quelle que soit l'inimitié `[R]` (CGW). Thonky attribue les cercles au sol à Flamme spectrale ; la feuille Action les donne à Feu spectral `[O]`. Puis Flammes folles, gros dégâts et brûlure `[V]`.
- Manteau ouvert : Flambée devient un cercle sur chacun, avec saignement `[V]`.
- Griffes écarlates : une ligne à travers le boss, puis les bandes voisines vers l'extérieur ; entrer dans la ligne dès qu'elle a frappé `[V]` (les quatre). Très rapide `[R]` (Game8).
- Calcination terrestre : une ligne sur chaque joueur, puis les mêmes lignes sur toute la longueur ; se placer entre elles `[V]`.
- Jets enflammés jumeaux : un cône énorme sur chaque tank `[V]` ; tanks devant en V, les autres derrière `[R]` (Game8). Ouverture de 120° `[R]` (BossMod ; CGW le dit de l'extrême). Les deux cônes se recouvrent devant le boss : chaque tank doit seulement rester hors de celui de l'autre.
- Vague écarlate : la moitié devant le boss et un cercle sur chacun `[V]`. Thonky et Game8 décrivent aussi une version avec partage ; CGW et Icy Veins ne citent que les cercles, et BossMod n'a pas vu le partage en normal `[?]` : la fiche dit « d'après deux guides ».
- Ensuite, le boss reprend sa première forme et les deux formes alternent `[V]` (CGW, Icy Veins).

## defi-niveau-90-patch-6-3-extreme

Le Mont du Supplice (extrême), mission 924. CGW, Icy Veins et Game8 écrivent séparément et concordent ; BossMod confirme l'ordre et les formes.

- Places : une place fixe par joueur, deux groupes de quatre, des paires DPS et tank ou soigneur `[V]`. Tanks au nord et au sud, soigneurs à l'ouest et à l'est, DPS en diagonale `[R]` (Game8).
- Règle des anneaux : triangle bleu, cône de 60° ; carré orange, demi-arène du côté du carré `[V]`. Les anneaux à flèches tournent d'un cran, celui du bord avec ses symboles `[V]`. Une personne marquée que les autres suivent `[R]` (CGW).
- 1er : une boule, anneaux du centre et du bord qui tournent, bleu ou orange `[V]` (CGW, Game8). 2e : deux boules, deux carrés, seul le quart opposé est libre `[V]` (les trois) ; seul l'anneau du bord tourne `[R]` (Game8).
- 3e : deux boules à angle droit, huit triangles, seul l'anneau violet tourne ; se tenir entre les deux lignes du centre, à mi-chemin entre deux symboles `[V]` (CGW, Icy Veins « entre deux symboles bleus », Game8 « entre les deux »). Vérifié par le calcul : cette place est hors des deux cônes, que l'une des boules soit déviée ou non.
- 4e : huit carrés, deux boules opposées, seul l'anneau violet tourne, un huitième de libre : celui de la ligne coudée qui tourne dans le sens des flèches, repérée avant la rotation `[V]` (CGW, Game8). Icy Veins écrit « une boule » mais aussi « une seule part libre » : une seule boule laisserait une moitié libre, c'est une erreur.
- 5e : une boule, anneaux du centre et violet, bleu ou orange `[V]`. Deux astuces non reprises, faute de recoupement : rester entre l'est et le nord-est par rapport au boss (CGW) ; un trajet coudé finit sur du bleu, un trajet droit sur de l'orange (Game8) `[R]`.
- 6e : deux boules, seul l'anneau violet tourne, un triangle et un carré voisins ; se placer à côté du triangle, à l'opposé du carré `[V]` (les trois), à une part entière (CGW).
- Attaque de feu après le 2e `[V]`.
- Enfer tourbillonnant : deux groupes de quatre, de part et d'autre, rotation dans le sens des aiguilles d'une montre ; deux attaques parmi trois (partage par quatre, par deux, cercles) ; une ligne entre les deux ; huit cônes de 30° visant les joueurs `[V]`. Tanks et mêlée près du boss, soigneurs et distance au bord `[V]` (CGW, Icy Veins).
- Ennemis : un grand et cinq petits. Nord-est et nord-ouest : lien à prendre par les tanks. Sud-est et sud-ouest : lien violet et cône, à tourner vers le bord. Nord : cercles au sol. Le grand en premier. Jauge à 100 : mort du groupe `[V]`. Icy Veins laisse les tanks devant leur ennemi, CGW et Game8 les éloignent du groupe. Ces liens partent d'abord sur un joueur qui n'est pas tank `[R]` (CGW). Cône des petits du sud : 60° (CGW, suivi par le schéma) ; BossMod met 30°, « à vérifier » `[?]`. Puis Flammes folles `[V]`.
- Marque de flamme maudite et Griffes écarlates : quatre joueurs d'un rôle portent une explosion qui baisse avec la distance, un joueur de l'autre rôle un partage, tous un cercle `[V]`. Trois frappes en croix, droite ou diagonale. Bord dans la trace de la première frappe, centre pour le partage, puis léger retour et écartement `[V]` (les trois). CGW donne 8 unités au cercle final ; la feuille Action dit 6 `[O]`.
- Flambée, manteau ouvert : juste après, un cercle chacun `[V]`.
- Calcination terrestre : circulaire, aux pieds du boss ; ascendante, hors de son cercle ; une ligne sur chacun, à placer sur les traits du sol `[V]`. Huit traits `[R]` (CGW).
- Vague écarlate : derrière lui, entre les traits ; un grand motif sur le manteau pour le partage, plusieurs petits pour l'écartement ; deux joueurs par espace, un près, un loin `[V]`.
- Jets enflammés jumeaux : tanks au nord-est et au nord-ouest, groupe au sud `[V]` (CGW, Icy Veins).
- Griffes enflammées maudites : numéros de 1 à 8, cônes dans l'ordre, liens sur 7 et 8, cinq charges tuent le groupe, pas de cône sous le lien ; le joueur frappé prend le lien de son côté `[V]` (les trois). Impairs au nord-ouest, pairs au nord-est `[V]` (Icy Veins, Game8) ; CGW propose l'inverse ou est et ouest : à convenir avec le groupe. Cône de 120° (CGW, schémas de Game8) ; BossMod met 90°, « à vérifier » `[?]`. L'effet du lien reste environ six secondes après l'échange `[R]` (CGW).
- Fin : Flambée, Calcination et Vague écarlate dans la combinaison inverse de la première `[R]` (CGW), Jets enflammés jumeaux, puis les anneaux 3 et 4 `[V]`, et une longue Flambée qui tue le groupe `[V]`, à 11 minutes `[R]` (CGW).
- Schémas : relevés à l'œil sur ceux de Game8 et ramenés à l'échelle de l'arène `[R]` ; les joueurs sont des exemples. Le centre des grands cercles est estimé à 16 unités du milieu `[?]`.
