# Sources — fiche d'instance : Worqor Zormor

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 7.0 (2024) `[R]`. Parmi les notes officielles de 7.0 à 7.58, seule la 7.58 le nomme, pour l'expérience des personnages de l'Adjuration ; aucune ne cite un changement de ses combats `[O]`, ce qui n'est pas une confirmation. À ne pas confondre avec le défi Worqor Lar Dor.
**SPOILER** : la section « worqor-noms » contient des noms qui dévoilent l'histoire de Dawntrail. Ce fichier ne raconte ni l'intrigue ni les scènes. La description de la mission, l'introduction des guides et les répliques du Console Games Wiki racontent l'histoire : lues, non reprises.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 7.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/dfacdc73285bfbeca1d9abf632440e46d1c9a99d/ | 2027-01-01 | 7.0 | Officiel : nouveaux donjons (sans les nommer), catégorie Dawntrail dans les Renforts |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : effet « Volonté inébranlable » en Renforts et Adjuration |
| Lodestone FR — les autres notes de 7.01 à 7.58 | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 7.01 à 7.58 | Cherchées pour « Zormor » et le nom des boss : un meuble de jardin (7.15), et la 7.58 (https://fr.finalfantasyxiv.com/lodestone/topics/detail/cd7e8b0606659ba1205161051924de7519399399/), qui cite le donjon pour l'expérience gagnée par les personnages de l'Adjuration |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/3234aee78f4/ | 2027-01-01 | en ligne au 7.58 | Boss, récompenses (niveau d'objet 660) |
| CGW — Worqor Zormor | https://ffxiv.consolegameswiki.com/wiki/Worqor_Zormor (page et texte brut, `action=raw`) | 2027-01-01 | 7.0 (infobox) | Objectifs, attaques des trois boss, Renforts, Adjuration, mission aléatoire |
| Thonky — Worqor Zormor, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/worqor-zormor | 2027-01-01 | non daté | Attaques des trois boss, jets de vent |
| Icy Veins — Worqor Zormor Dungeon Guide | https://www.icy-veins.com/ffxiv/worqor-zormor-full-dungeon-guide | 2027-01-01 | 7.0, 30 juin 2024 | Liste courte des attaques, ennemis ordinaires |
| Game8 — ウォーコーゾーモーの攻略とマップ | https://game8.jp/ff14/621917 | 2027-01-01 | 7.0, mis à jour le 12 mars 2026 | En japonais : trois boss, conseils de placement, captures et courtes vidéos regardées |
| Game8 (anglais) — Worqor Zormor Dungeon Guide | https://game8.co/games/Final-Fantasy-XIV/archives/463170 | 2027-01-01 | 7.05 | Même éditeur que le précédent : les deux comptent pour une source |
| Prima Games — Worqor Zormor guide (repris de PC Invasion) | https://primagames.com/gaming/worqor-zormor-dungeon-ffxiv-dawntrail-guide-encounters-mechanics-and-rewards | 2027-01-01 | 7.0 | Récit d'une visite : trois boss, groupes d'ennemis |
| BossMod Reborn — module D02WorqorZormor | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Dawntrail/Dungeon/D02WorqorZormor | 2027-01-01 | branche principale | Code d'un outil tiers, lu pour les seules mesures : tailles de salle, emplacements, distances de poussée |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContentTextData, DawnContent, ParamGrow, Map, MapMarker, PlaceName, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | version de données a6763f1ad063eb10 | Noms officiels, objectifs, tailles et durées des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/y6d2/01 à `/03` | 2027-01-01 | même version | Les trois cartes, 2048 × 2048 |

Vidéo liée par CGW non regardée. Gamer Escape : aucun guide de ce donjon trouvé. Indépendance : CGW, Thonky, Icy Veins, Game8 et Prima Games ont des textes rédigés séparément ; leur accord vaut recoupement.

## worqor-noms

**SPOILER.** Noms officiels lus dans XIVAPI v2 `[O]`. « Non repris » : absent de la fiche et de la note, parce que le nom est un indice sur l'histoire.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Worqor Zormor | Worqor Zormor | ContentFinderCondition 824 |
| The High Luminary | Le grand chaman | Quest 70427 (Urqopacha) ; non repris |
| Arrive in the calmgrounds | Atteindre le Campement tranquille | InstanceContentTextData 38100 |
| Clear the calmgrounds | Franchir le Campement tranquille | 38101 |
| Arrive on Morgardar Ridge | Atteindre les quartiers royaux de Morgar | 38102 ; non repris |
| Clear Morgardar Ridge | Franchir les quartiers royaux de Morgar | 38103 ; non repris |
| Arrive in Karryor the Resting | Atteindre le mausolée de Karryor | 38104 ; non repris |
| Defeat Gurfurlur | Vaincre Gurfurlur | 38105 |
| Ryoqor Terteh | Ryoqor Terteh | BNpcName 12699 |
| Kahderyor | Kahderyor | BNpcName 12703 |
| Gurfurlur | Gurfurlur | BNpcName 12705 ; masqué |
| Rorrlo Teh, Qorrlo Teh | rorrlo teh, qorrlo teh | BNpcName 12701, 12700 ; « petits » et « gros sbires » dans la fiche |
| snowball | boule de neige | BNpcName 12702 |
| crystalline debris | roche cristallisée | BNpcName 12704 |
| biting wind | vent mordant | BNpcName 12706 ; « tornades » dans la fiche |
| aura sphere | sphère de brutalité | BNpcName 12708 ; « sphères » dans la fiche |
| Worqor sloth | paresseux de Worqor | BNpcName 12815 |
| Calmgrounds | Campement tranquille | repère MapMarker 632 (carte 01) |
| Morgardar Ridge | Mur céleste de Morgardar | repère MapMarker 633 (carte 02) |
| — | Quartiers royaux de Morgar, Mausolée de Karryor | repères MapMarker 634 (carte 03) ; non repris |
| Frosting Fracas | Voix des frimas | Action 36280 (rayon 60, 5 s) |
| Fluffle Up | Réunion au sommet | Action 36265, 36714 |
| Cold Feat | Glacement | Action 36266 (CGW et Game8 écrivent « Cold Feet ») |
| Ice Scream | Voix des gelées | Action 36270 (rectangle 20 × 20, 12 s) ; nom non repris |
| Frozen Swirl | Cercle glacé | Action 36272 (cercle de rayon 15, 12 s) |
| Snowscoop | Boules de neige à gogo | Action 36275 |
| Snow Boulder | Grosse boule de neige | Action 36278 (longueur 50, largeur 6, 4 s) ; nom non repris |
| Sparkling Sprinkling | Chute de givre | Action 36281 (cercle de rayon 5 sur un joueur, 5 s) ; l'action du boss, 36713, s'appelle Précipitation givrante |
| Wind Unbound | Relâche de vent | Action 36282 (rayon 60, 5 s) |
| Crystalline Crush | Écrasement minéral | Action 36153 (cercle de rayon 6) |
| Earthen Shot | Géo-tir | Action 36295 (cercle de rayon 6 sur un joueur) |
| Wind Shot | Aéro-tir | Action 36296 (anneau, rayon extérieur 10) |
| Crystalline Storm | Pluie minérale | Action 36290 (longueur 50, largeur 2) |
| Seed Crystals | Piège cristallin | Action 36298 (cercle de rayon 6 sur un joueur) |
| Seed Crystals, Crystal Burden, Crystallized | Petit piège cristallin, Grand piège cristallin, Cristallisation | Status 3809, 3810, 3811 |
| Sharpened Sights | Iris perçants | Action 36287 |
| Eye of the Fierce | Œil de rapace | Action 36297 ; nom non repris |
| Stalagmite Circle | Cercle pierreux | Action 36293 (cercle de rayon 15, 5 s) |
| Cyclonic Ring | Anneau cyclonique | Action 36294 (anneau, rayon extérieur 40, 5 s) |
| Heaving Haymaker | Déblayage | Action 36375 (rayon 60) |
| Stonework | Dallage | Action 36301 |
| Allfire | Grande éruption | Action 36303 à 36305 (carrés de 10 ; 7 s, 8,5 s, 10 s) |
| Volcanic Drop | Obus volcanique | Action 36306 (cercle de rayon 6 sur un joueur, 5 s) |
| Great Flood | Grande inondation | Action 36307 (rectangle 80 × 60, 7 s) |
| Sledgehammer | Triple horion | Action 36313, 36314, 39260 (longueur 60, largeur 8) |
| Arcane Stomp | Appuis solides | Action 36319 |
| Shroud of Eons | Protection des héros d'antan | Action 36321, 36322 ; non repris |
| Enduring Glory | Fierté des Yok Huy | Action 36320 (rayon 60, 6 s) ; la fiche ne donne que l'anglais |
| Windswrath | Grosse tempête | Action 36310 (7 s), 39074 (15 s) |
| Whirlwind | Tornade | Action 36311 (cercle de rayon 5) |
| Arm's Length, Surecast | Portée de bras, Stoïcisme | Action 7548, 7559 : annulent la plupart des poussées |

Les objectifs français et anglais ne nomment pas de la même façon la deuxième partie (un lieu de la carte 02 en anglais, un lieu de la carte 03 en français). Aucun objectif n'est enregistré sous la forme « ??? ». Ils ne nomment que le dernier boss ; les deux autres noms viennent de la Base de données d'Éorzéa et de BNpcName `[O]`.

Masquage. Le titre est le nom d'une montagne : en clair. Ryoqor Terteh et Kahderyor sont des créatures, sans rôle dans l'histoire d'après les sources lues : en clair. Gurfurlur est masqué, et le nom de la quête, qui le désigne, n'est pas repris.

Lecture des feuilles : `CastType` 2 = cercle, 10 = anneau, 12 = rectangle ; `EffectRange` = rayon ou longueur ; `XAxisModifier` = largeur.

Cartes `[O]` (XIVAPI Map 902 à 904), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères à icône, en % : `y6d2/01` (58.0, 66.3) et (39.5, 61.8) ; `y6d2/02` (35.9, 57.4), (46.5, 51.9) et (36.7, 53.7) ; `y6d2/03` (41.1, 52.0), (44.9, 44.4) et (44.6, 31.4).

## worqor-normal

Mission 824 : niveau 93, synchronisé au niveau 94, niveau d'objet moyen 635 ou plus `[O]` (XIVAPI) ; 1 à 4 joueurs, 90 minutes `[V]` (CGW, Game8). Une seule mission porte ce nom `[O]`.

- Plafond : aucun plafond propre à la mission (`ItemLevelSync` 0) ; celui du niveau 94 est 663 `[O]` (ParamGrow 94).
- Donjon demandé par l'épopée, ouvert pendant une quête de niveau 93 `[V]` (CGW, Thonky, Icy Veins, Game8 ; niveau de la quête dans les données).
- Adjuration (*Trust*) `[O]` (notes 7.58). Renforts (*Duty Support*) `[V]` (DawnContent 25 pointe sur la mission ; CGW).
- Depuis 7.4, dans les donjons joués en Renforts ou en Adjuration, un joueur mis K.O. par un boss reçoit à l'essai suivant « Volonté inébranlable », un degré par K.O. (5 au plus), chaque degré évitant un K.O. `[O]`.
- Mission aléatoire « gain de niveaux » `[R]` (CGW).
- Équipement de niveau d'objet 660 `[O]` (Base de données d'Éorzéa).
- Trois boss `[O]` (Base de données d'Éorzéa).

Parcours :

- Trois cartes : 01 (première partie et premier boss), 02 (deuxième partie), 03 (deuxième boss, dernière partie, dernier boss) `[O]` (repères). Départ au bout de l'est de la carte 01 : supposé, c'est le bout du chemin opposé au boss `[?]`. Le tracé est posé à l'œil sur le chemin dessiné `[?]`.
- Première partie : quatre groupes d'ennemis `[R]` (Prima Games). Les ennemis frappent fort ; ne pas enchaîner plusieurs groupes si l'on n'est pas à l'aise `[R]` (Icy Veins). Prima Games juge les paires faisables dans la première partie, mais y déconseille de trop en prendre dans la deuxième, où son tank est mort.
- Deuxième partie : jets de vent sur des cristaux, pour franchir les coupures du chemin `[V]` (Thonky, Icy Veins). Chemin étroit et paresseux qui frappe un cône devant lui, à ne pas tourner vers le groupe `[R]` (Icy Veins).
- Dernière partie : cônes et cercles, chemin plus large `[R]` (Icy Veins).
- Attaques de zone à partir de trois ennemis `[R]` (Prima Games).

Salles : repères de la carte `[O]`, centres donnés par BossMod (−108, 119 ; −53, −57 ; −54, −195), qui tombent sur les mêmes points `[V]`.

- Premier boss : ronde, centre 39.5, 61.6 de la carte 01 ; rayon sûr de 20 unités une fois le bord gelé `[R]` (BossMod).
- Deuxième : ronde, centre 44.8, 44.4 de la carte 03 ; rayon 19,5 unités.
- Troisième : carrée, centre 44.7, 31.0 de la carte 03 ; carré sûr de 40 unités de côté.

Commun : rater une mécanique laisse Vulnérabilité augmentée une minute, cumulable `[R]` (CGW). Aucun guide ne décrit un gros coup sur le tank seul.

Premier boss :

- Voix des frimas : dégâts de groupe `[V]` (les cinq) ; bord de la salle dangereux `[V]` (CGW, Thonky, Game8).
- Réunion au sommet, première fois : quatre sbires, chacun un quart de salle, flèche orange `[V]` (CGW, Game8 ; Thonky, Prima Games sans la flèche). Glacement en gèle deux, reliés au boss, qui frappent en second `[V]` (les cinq) ; attendre devant les gelés puis passer là où les autres ont frappé `[V]` (les cinq). Les deux qui frappent ensemble sont en diagonale `[R]` (vidéo de Game8).
- Deuxième fois : grands cercles, même règle `[V]` (les cinq).
- Petits et gros : Game8 nomme ainsi les deux sortes `[R]`.
- Boules de neige : deux vagues de lignes `[V]` (CGW, Icy Veins, Game8, Prima Games) et un cercle sur chaque joueur `[V]` (les cinq). Passer là où la première vague est passée `[V]` (Icy Veins, Game8, Prima Games). Lignes qui se croisent vers le milieu de la salle, plus écartées au bord `[R]` (vidéo de Game8). S'écarter dès que les boules apparaissent `[R]` (Game8).
- Dans la vidéo de Game8 sur les huit sbires, le joueur est touché ; un lecteur le signale sur la page. Elle ne sert pas de preuve de placement.
- Huit sbires, quatre gelés `[V]` (CGW, Thonky, Game8). Méthode : gros gelé d'abord, puis petit gelé `[V]` (CGW, Game8).

Deuxième boss :

- Relâche de vent : dégâts de groupe `[V]` (les cinq).
- Écrasement minéral : cercle où tous se regroupent, cristaux laissés au sol `[V]` (CGW, Thonky, Icy Veins, Game8).
- Géo-tir : grand cercle sur les cristaux, un cercle par joueur `[V]` (les cinq). Aéro-tir : anneau sur les cristaux et un anneau par joueur, se serrer sur les cristaux `[V]` (CGW, Thonky, Game8 ; Icy Veins : se serrer ou s'écarter). L'ordre des deux varie selon le guide : la fiche dit de lire le nom.
- Pluie minérale : trois lignes fines qui laissent des cristaux `[V]` (CGW, Thonky). Géo-tir : larges bandes le long des lignes ; Aéro-tir : tout sauf les lignes `[V]` (CGW, Thonky, Game8 ; Prima Games pour la seconde). Quatre espaces sûrs, trois au bord et un au milieu, joueurs à distance au bord `[R]` (Game8) ; les positions de BossMod donnent le même compte. Ne jamais être trois dans le même espace `[R]` (Game8).
- Piège cristallin : un cercle par joueur, puis chacun est pris et doit casser sa roche, puis aider `[V]` (CGW, Thonky, Game8, Prima Games) ; K.O. si l'on tarde `[V]` (CGW, Game8 ; Status 3811).
- Iris perçants : les deux attaques suivantes portent un regard, dont l'anneau se referme sur le boss `[V]` (CGW, Icy Veins ; Thonky, Game8, Prima Games pour l'anneau). Cercle pierreux : autour du boss ; Anneau cyclonique : tout sauf contre lui `[V]` (les cinq). Ne pas continuer à frapper `[R]` (Prima Games).

Dernier boss :

- Déblayage : dégâts de groupe `[V]` (les cinq), bord dangereux `[V]` (CGW, Thonky, Game8).
- Dallage : feu ou eau d'abord `[R]` (CGW). Couleurs : rouge, bleu, vert `[V]` (Thonky, Prima Games).
- Feu : carrés qui s'étendent depuis la pierre, entrer là où les premiers ont explosé `[V]` (Thonky, Game8, Prima Games ; CGW, Icy Veins pour l'extension). Place de la pierre, au milieu d'une moitié de salle, entourée des quatre premières dalles `[R]` (déduit de la vidéo de Game8, où les deux pierres se font face, et du rythme 4, 8, 4 dalles chez BossMod). Cercle sur chaque joueur `[V]` (CGW, Thonky, Icy Veins, Game8), après le feu `[R]` (Game8, texte et vidéo). Icy Veins écrit « pierre de terre » pour le feu : lapsus.
- Eau : poussée depuis un côté `[V]` (les cinq), se coller à ce côté `[V]` (Game8, Prima Games). 25 unités d'après BossMod `[R]`, pour un carré de 40. Annulable `[V]` (CGW, Game8 ; description des actions).
- Triple horion : ligne à partager, trois coups `[V]` (CGW, Thonky, Icy Veins, Game8) ; joueur au hasard `[R]` (Game8).
- Appuis solides : sphères vers le boss, à prendre avant lui `[V]` (les cinq) ; elles renforcent qui les prend `[V]` (CGW, Icy Veins, Game8). Inutile de toutes les avoir `[V]` (Prima Games ; CGW : danger au-delà de six). Nombre total non trouvé.
- Enduring Glory : dégâts de groupe selon les sphères prises `[V]` (CGW, Thonky, Game8, Prima Games). Transcendance du tank pour survivre à plus de six `[R]` (CGW).
- Vent : poussée depuis le centre, quatre tornades, seconde poussée `[V]` (CGW, Thonky, Game8) ; rester près de la pierre `[V]` (Thonky, Prima Games) ; passer derrière une tornade `[R]` (Thonky) ; garder l'annulation pour la seconde `[R]` (Game8). 15 unités d'après BossMod `[R]`.
- Feu et eau ensemble : se faire pousser dans les premières dalles de feu `[V]` (Thonky, Game8). Les deux durent 7 s dans les données `[O]`.

Limites :

- Les schémas sont indicatifs `[?]` : tailles issues des données, places et orientations données en exemple. Les sbires mélangés et les boules de neige sont une disposition possible, pas une disposition relevée.
- La flèche du schéma des sbires indique où aller ensuite.
- Les conseils « soignez », « réduisez les dégâts » ne font qu'expliquer ce que les guides disent des dégâts.
- Les notes 7.0 signalent un défaut connu : certains boss des donjons 7.0 frappent plus large que la zone affichée `[O]`, sans dire lesquels. Aucune note lue ne dit si ce donjon est concerné : la fiche n'en dit rien.
