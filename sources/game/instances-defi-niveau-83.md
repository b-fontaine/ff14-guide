# Sources — fiche d'instance : Le Cratère des Martyrs et Le Cratère des Martyrs (extrême)

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire d'un défi de l'épopée d'Endwalker (6.0). La fiche et la note carrefour n'en reprennent que ce que dit defi-niveau-83-spoiler.

Deux missions du patch 6.0 : « Le Cratère des Martyrs » (défi d'épopée) et « Le Cratère des Martyrs (extrême) ».

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 6.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/ec1ebd5869e7f913e1e99a3e4f0db60e00c076c2/ | 2027-01-01 | 6.0 | Ajout de deux défis d'Endwalker, titres masqués « ??? » |
| Lodestone FR — 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2027-01-01 | 6.1 | Écho des deux versions ; extrême déplacé vers l'outil de mission |
| Lodestone FR — 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2027-01-01 | 6.2 | Monture plus fréquente, échange contre 99 totems |
| Lodestone FR — 6.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/90af3dab13baa2713fc9f0ae37e658422e0d2bf6/ | 2027-01-01 | 6.5 | Extrême ajouté aux Aventures imaginaires de Khloe |
| Lodestone FR — toutes les autres notes de 6.0 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index) | 2027-01-01 | 6.0 à 7.58 | Recherche du nom de la mission et du boss : aucun changement du combat |
| XIVAPI v2 (`language=fr` et `en`) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/u5fa/00` | 2027-01-01 | 7.58 | Missions, quêtes, actions, effets, carte |
| CGW — The Dark Inside | https://ffxiv.consolegameswiki.com/wiki/The_Dark_Inside (`action=raw`) | 2027-01-01 | 6.0 | Combat normal |
| CGW — The Minstrel's Ballad: Zodiark's Fall | https://ffxiv.consolegameswiki.com/wiki/The_Minstrel%27s_Ballad:_Zodiark%27s_Fall (`action=raw`) | 2027-01-01 | 6.0 | Extrême : attaques, chronologie, explications |
| Icy Veins — The Dark Inside (guide complet et guide rapide) | https://www.icy-veins.com/ffxiv/the-dark-inside-full-trial-guide | 2027-01-01 | 6.0, 2021-12-10 | Combat normal, par Lyra |
| Icy Veins — Zodiark's Fall Extreme | https://www.icy-veins.com/ffxiv/zodiarks-fall-extreme-trial-guide | 2027-01-01 | 6.0, 2021-12-15 | Extrême, par Clees |
| Thonky — The Dark Inside | https://www.thonky.com/final-fantasy-xiv/duties/the-dark-inside | 2027-01-01 | 6.0 | Combat normal, rédigé séparément |
| Game8 (japonais) — défi normal | https://game8.jp/ff14/417015 | 2027-01-01 | 6.0, page mise à jour le 2026-09-07 | Combat normal, schémas |
| Game8 (japonais) — défi extrême | https://game8.jp/ff14/417435 | 2027-01-01 | 6.0 | Extrême, une vingtaine de schémas relevés |
| BossMod (code source) | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker (T01, Ex1) | 2027-01-01 | — | Formes, positions, ordre des attaques |

Non regardées : les vidéos liées par CGW et Game8. Gamer Escape refuse la lecture automatique.

## defi-niveau-83-spoiler

- La base marquait `SPOILER` le nom de la version extrême, pas celui de la version normale. Au moindre doute on masque : la fiche porte `titre_revelateur: true` pour les deux, et un `slug` neutre.
- SPOILER : l'adversaire s'appelle Zordiarche (*Zodiark*), BNpcName 10456 `[O]` ; le titre anglais de l'extrême le nomme. La fiche écrit « le boss ».
- SPOILER : la quête du normal est 69934 « La fin d'un long sommeil » (*The Martyr*), donnée par un « chien nimbé de lumière » à Mare Lamentorum `[O]` : nom, PNJ et lieu racontent l'histoire, la fiche ne donne rien de tout cela.
- SPOILER : l'attaque qui ferme la première partie du normal, « Contrôle total » (*Complete Control*, 26420), évoque l'intrigue : non citée.
- L'attaque Kokytos porte le nom d'un boss marqué révélateur dans une autre fiche : le site l'aurait masquée dans les consignes. La fiche écrit « la première attaque ».
- SPOILER : les récompenses de l'extrême portent un titre du boss : non reprises dans la fiche ni dans la note.
- `ContentTodo` vaut 0 pour les deux missions : aucun objectif « Vaincre … » à suivre `[O]`.

## defi-niveau-83-acces

Missions `[O]` (ContentFinderCondition) :

- 802 « Le Cratère des Martyrs » (*the Dark Inside*) : niveau 83, synchronisation au niveau 84, aucun niveau d'objet minimum, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS), 60 minutes. Dans la mission aléatoire des défis et celle des mentors.
- 803 « Le Cratère des Martyrs (extrême) » (*the Minstrel's Ballad: Zodiark's Fall*) : niveau 90, niveau d'objet 560, 8 joueurs, 60 minutes. Dans la mission aléatoire des mentors seulement. Icy Veins dit qu'un groupe complet ignorait le niveau d'objet minimum en 6.0 `[R]` ; non vérifié depuis `[?]`, donc absent de la fiche.
- Plafond d'équipement : `ItemLevelSync` 0 pour les deux missions ; la feuille ParamGrow donne 533 au niveau 84 et 660 au niveau 90 `[O]`.
- Renforts : aucun `[O]`. La feuille DawnContent ne contient ni l'une ni l'autre.
- « Sans restriction » : permis pour les deux (`AllowUndersized`) `[O]`. Au-delà du niveau 90, c'est bien plus facile (voir `.kb/game/systemes/defis/lancer-en-recherche-equipe.md`) `[R]`.

Accès :

- Normal : pendant la quête d'épopée 69934, niveau 83 `[O]` ; son paramètre INSTANCEDUNGEON0 vaut 20080, le contenu de la mission 802 `[O]`. Confirmé par CGW, Thonky, Icy Veins et Game8 `[V]`.
- Extrême : avoir terminé la dernière quête de l'épopée 6.0, puis parler au ménestrel errant à Vieille Sharlayan (12.7, 14.2) `[R]` (Icy Veins). CGW donne comme quête requise « Vers sharlayanais » (*I Wandered Sharlayan as a Minstrel*, 69707) `[R]`. Elle sert à tous les extrêmes d'Endwalker : la mission n'a pas de quête à elle, donc aucune entrée au catalogue du site. La note 6.0 ne dit rien de l'accès.
- L'extrême est passé de l'outil de raid à l'outil de mission en 6.1 `[O]`.
- Écho depuis la 6.1 : après un échec survenu au moins 3 minutes après le début, 10 % de plus par échec, jusqu'à 50 % en normal ; 5 %, jusqu'à 25 % en extrême `[O]`.
- Récompense de l'extrême : un totem par victoire `[R]` (CGW, Icy Veins) ; la monture tombe plus souvent depuis la 6.2 et s'échange contre 99 totems auprès de Nesvaaz, à Radz-at-Han (10.6, 10.0) `[O]`.
- Aucune note de 6.01 à 7.58 ne change une mécanique : les guides de décembre 2021 restent valables.

Carte `[O]` : `u5fa/00`, SizeFactor 400, décalage −100 et −100, la même pour les deux territoires (992 et 993). Le carré dessiné est centré (50 %, 50 %) et mesure environ 167 pixels sur 2048, soit 42 unités ; l'arène en fait 40 `[V]` (CGW, BossMod). Sur un recadrage de côté 9,3, elle va de 8 à 92 et une unité vaut 2,1. Le boss reste hors de l'arène, d'un seul côté `[V]` (CGW, Game8) ; BossMod et Game8 placent ce côté au nord.

Actions `[O]` (en unités du jeu ; numéros normal / extrême) :

| Anglais | Français | Numéros | Forme |
|---|---|---|---|
| Kokytos | Kokytos | 27687, 27743 / 27744 | toute l'arène |
| Exoterikos | Exoterikos | 27702, 26561 / 26561 | incantation |
| Esoterikos | Esoterikos | 26569 / 26560 | incantation |
| Esoteric Sect (triangle) | Cabale ésotérique | 26572 / 26598 | cône, portée 47 (60° : BossMod, CGW) |
| Esoteric Dyad (carré) | Dyade ésotérique | 26571 / 26597 | rectangle 21 sur 42 |
| Esoteric Ray (vert) | Rayon ésotérique | 26570 / 26596 | bande, largeur 14 |
| Triple Esoteric Ray | Rayon ésotérique triple | 26564 | incantation |
| Trimorphos Exoterikos | Trimorphos Exoterikos | 26562 | incantation de 13 s |
| Ania | Ania | 27490 / 27491 | cercle, rayon 3 |
| Paradeigma | Paradeigma | 26568, 26559 / 26559 | incantation |
| Meteoros Eidolon (bête) | Meteoros | 26566 / 26594 | cercle, rayon 15 |
| Opheos Eidolon (serpent) | Opheos | 26567 / 26595 | bande, largeur 11 |
| Keraunos Eidolon (oiseau) | Keraunos | — / 26593 | anneau, rayon 15 (intérieur 5 : BossMod, CGW) |
| Phlegethon | Phlégéthon | 26574 / 26602 | cercle, rayon 5 |
| Styx | Styx | 26588 / 26612 | cercle à partager, rayon 5 |
| Astral Flow | Flux astral | 28361, 26159, 26160 / 26210, 26211 | incantation de 10 s |
| Adikia | Adikia | 25512, 26585 / 25513, 26610 | cercle, rayon 21 |
| Algedon | Algedon | 26579 / 26606 | bande, largeur 30 |
| Astral Eclipse, Explosion | Éclipse astrale, Explosion | 26563, 26573 / 26563, 26599 | cercles, rayon 10 |
| Phobos | Phobos | 26582, 26583 / 26608 | toute l'arène |
| Infernal Stream, Infernal Torrent | Courant infernal, Torrent infernal | — / 21201, 26592 | ligne ; cône, portée 35 |
| Apomnemoneumata | Apomnemoneumata | — / 26600, 26601, 28026, 28027, 26613 | toute l'arène |

Effets `[O]` : Lien des Ténèbres (*Tenebrous Grasp*, Status 2832), tout déplacement est impossible ; Déluge de Ténèbres (*Umbral Rays*, Status 2909), le corps est affaibli et les dégâts reçus augmentent.

## defi-niveau-83-normal

Mission 802. CGW, Thonky, Icy Veins et Game8 écrivent séparément et concordent sur les attaques.

- On peut tomber de l'arène `[R]` (CGW).
- Kokytos : 1 point de vie pour tous `[V]` (les quatre) ; aucun dégât aussitôt après `[R]` (Icy Veins).
- Signes : triangle violet, cône étroit à son origine, se placer du même côté sans être devant ; carré rouge, moitié d'arène de son côté `[V]` (les quatre). La couleur du rayon annonce la forme `[R]` (CGW).
- Ania : coup sur le premier en inimitié `[V]` ; un DPS ou un soigneur pris dans le cercle en meurt `[R]` (Game8).
- Paradeigma : deux béhémoths, un cercle chacun, deux quarts libres ; deux serpents, un couloir chacun sur quatre `[V]` (les quatre).
- Phlégéthon : trois vagues de cercles sous les joueurs `[V]`. Styx : partage en plusieurs coups `[V]`, cinq `[V]` (Game8, BossMod).
- Signe et créatures ensemble, puis une scène et la deuxième partie `[V]` (Thonky, Game8).
- Flux astral : le sol tourne d'un quart de tour avec les créatures, les joueurs sont immobiles `[V]` (les quatre). On peut attaquer pendant la rotation, sauf la première fois `[V]` (Game8, Icy Veins).
- Adikia : deux grands cercles à l'ouest et à l'est, sûr au nord et au sud `[V]`. CGW la range dans la première partie ; Thonky, Icy Veins et Game8 dans la deuxième : suivis par la fiche.
- Rayons verts : le milieu d'abord ou les côtés d'abord, puis l'inverse `[V]` (les quatre).
- Algedon : bande diagonale depuis un coin du nord jusqu'au coin opposé ; sûrs, les deux autres coins `[V]` (CGW, Thonky, et la forme des données). Icy Veins conseille « le coin opposé » au boss : contredit par la largeur et la longueur de la bande, non repris. Elle pousse hors de l'arène et s'affiche tard `[R]` (CGW).
- Éclipse astrale : trois dessins posés dans le sens contraire d'une montre (ouest, sud, est), qui tombent dans cet ordre ; le dessin bascule vers l'arène `[V]` (les quatre). Trois dessins possibles, de quatre ou cinq étoiles pour neuf places `[V]` (CGW, BossMod, schémas de Game8).
- Trimorphos Exoterikos : trois signes, sur les trois côtés libres, dans l'ordre d'apparition `[V]` (CGW, Thonky, Icy Veins).
- Ensuite, les attaques se combinent jusqu'à la fin `[V]` (Thonky, Icy Veins). Exemples des deux cercles avec un carré et des rayons avec un signe `[R]` (Icy Veins).
- Phobos existe dans les données pour le normal (26582, 26583), mais aucun guide ne le décrit : omis `[?]`.

## defi-niveau-83-extreme

Mission 803. CGW, Icy Veins et Game8 écrivent séparément et concordent ; BossMod confirme l'ordre et les formes.

- Durée : environ 11 minutes 30 avant l'attaque finale `[V]` (CGW, Icy Veins). Sauf pendant Ania, tout le groupe peut rester ensemble et suivre un joueur marqué `[R]` (CGW).
- Ania : échange de tanks, effet de 30 secondes `[V]` (les trois). Phobos : dégâts et saignement `[V]` ; 15 secondes `[R]` (CGW).
- Styx vise un soigneur `[R]` (CGW). Nombre de coups : 6, 7, 8, 9 puis 9 (Game8, BossMod), ou 10 au dernier (Icy Veins) `[?]` : la fiche dit « neuf au moins ».
- Ordre des créatures `[V]` (les trois et BossMod) : 1. quatre oiseaux ; 2. deux oiseaux et deux bêtes, avec Algedon ; 3. deux serpents, un signe, rotation ; 4. deux serpents à l'ouest ou à l'est, avec Adikia ; 5. oiseaux et bêtes, feu, rotation ; 6. quatre oiseaux, deux serpents, feu, rotation, puis Styx ; 7. deux serpents, signe, feu, rotation, puis Phlégéthon et Styx ; 8. oiseaux et bêtes, signe, feu, rotation ; 9. comme le 6, avec un signe.
- 4 : le milieu du bord nord ou du bord sud, hors des serpents `[V]` (CGW) ; au nord, au bord ou un peu en retrait selon les serpents `[V]` (Icy Veins, Game8).
- 8 : signe carré au sud `[V]` (Icy Veins, BossMod, schéma de Game8) ; CGW dit « un signe au hasard ».
- Esoterikos : le second signe est devant le boss `[V]` (Icy Veins, BossMod, Game8).
- Sphères : quatre, environ 40 secondes, jauge à 100 = mort du groupe ; trois rangées de trois signes dans un ordre variable ; garder celles du nord pour la mêlée `[V]` (CGW, Icy Veins). Places sûres relevées sur les schémas de Game8 `[V]` (CGW).
- Éclipse astrale : sept étoiles, deux trous `[V]` (les trois). Sprint si le trou suivant n'est pas voisin `[R]` (Game8 ; CGW dit qu'il l'est toujours). Suivie des rayons verts la première fois, d'Algedon la seconde `[V]`.
- Ligne de feu : d'un coin à l'autre, tourne avec le sol, brûle les deux quarts balayés ; la place sûre de l'oiseau est coupée en deux `[V]` (les trois).
- Algedon : les deux coins que le boss ne vise pas `[V]` (CGW, schéma de Game8). Icy Veins ajoute le coin opposé : non repris, comme en normal.
- Fin : Apomnemoneumata tue le groupe `[V]` (CGW, Icy Veins).
- Schémas : formes et positions de BossMod et de la feuille Action, exemples relevés sur ceux de Game8. Le côté de départ et le sens de rotation changent à chaque fois. La place exacte des quatre sphères est estimée à l'œil `[?]`.
