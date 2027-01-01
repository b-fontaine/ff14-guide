# Sources — fiche d'instance : La tour de Zott

Compilé le 2027-01-01, état du jeu : patch 7.58. Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 6.0 (décembre 2021) `[R]` (Console Games Wiki ; guides datés de décembre 2021). Les notes officielles de 6.0 à 7.58 (50 pages) ne citent aucun changement des attaques ; elles citent ce donjon pour les Renforts (6.1) et pour l'expérience en Adjuration (6.58), et les donjons de niveau 81 à 89 pour l'expérience (6.01). Ce silence n'est pas une confirmation.
**SPOILER** : la section « zott-noms » contient le nom masqué du dernier boss. Ce fichier ne raconte ni l'intrigue ni les scènes. La description officielle et les répliques racontent l'histoire : lues, non reprises, sauf les trois phrases qui annoncent une attaque.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/9c317b74e3a/ | 2027-01-01 | « Version : mise à jour 7.58 » | Boss, récompenses |
| Lodestone FR — notes de la mise à jour 6.01 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/efea5cb2d733ecccb3179e6c1226c02f51819631/ | 2027-01-01 | 6.01 | Officiel : plus d'expérience dans les donjons de niveau 81 à 89 |
| Lodestone FR — notes de la mise à jour 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2027-01-01 | 6.1 | Officiel : liste des donjons des Renforts |
| Lodestone FR — notes de la mise à jour 6.58 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/b672ee1f1af71023e9319e6c05b2e5bc925cef03/ | 2027-01-01 | 6.58 | Officiel : plus d'expérience pour les personnages de l'Adjuration dans ce donjon |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : effet « Volonté inébranlable » |
| Lodestone FR — les autres notes de 6.0 à 7.58 | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 6.0 à 7.58 | Cherchées pour le nom du donjon et des boss : seulement des peluches (6.15) |
| CGW — la mission | https://ffxiv.consolegameswiki.com/wiki/The_Tower_of_Zot (texte brut, `action=raw`) | 2027-01-01 | 6.0 | Le plus détaillé : attaques, objectifs, coffres |
| Thonky — Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-tower-of-zot | 2027-01-01 | 6.0, non daté | Attaques des trois boss |
| Icy Veins — Full Dungeon Guide | https://www.icy-veins.com/ffxiv/the-tower-of-zot-full-dungeon-guide | 2027-01-01 | 6.0, 7 décembre 2021 | Attaques, ennemis du chemin |
| Gamer Guides — accès et trois boss | https://www.gamerguides.com/final-fantasy-xiv-endwalker/guide/dungeons/the-tower-of-zot/how-to-unlock-tower-of-zot , `…/minduruva-boss-tower-of-zot`, `…/sanduruva-boss-tower-of-zot`, `…/the-magus-sisters-boss-tower-of-zot` | 2027-01-01 | 6.0, mis à jour en janvier 2023 | Le chemin, conseils par rôle. |
| TheGamer — Dungeon Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-endwalker-tower-of-zot-dungeon-guide-walkthrough/ | 2027-01-01 | 6.0, 6 décembre 2021 | Attaques, quête |
| BossMod Reborn — module D01TowerOfZot | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Endwalker/Dungeon/D01TowerOfZot | 2027-01-01 | branche principale | Code d'un outil tiers, lu pour les mesures, les emplacements et la liste des attaques |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, ParamGrow, TerritoryType, Map, MapMarker, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | 7.58 | Noms officiels, objectifs, tailles et durées des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/m5d1/01 , `/02` et `/03` | 2027-01-01 | 7.58 | Les trois cartes, 2048 × 2048 |

Lu et écarté : Eorzean Tavern et TJPedia, qui reprennent le texte du Console Games Wiki (non comptés comme sources). Vidéo liée par CGW non regardée. Indépendance : CGW, Thonky, Icy Veins, Gamer Guides et TheGamer (« les cinq ») ont des textes rédigés séparément ; leur accord vaut recoupement.

## zott-noms

**SPOILER.** Noms officiels lus dans XIVAPI v2 `[O]`.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Tower of Zot | La tour de Zott | ContentFinderCondition 783 ; en clair |
| In the Dark of the Tower | La tour des fausses divinités | Quest 69913 (PNJ : Krile, Vieille Sharlayan) ; en clair |
| Arrive at / Clear Ingenuity's Ingress | Atteindre / Franchir la chambre de l'habileté | InstanceContentTextData 27100, 27101 |
| Arrive at / Clear Prosperity's Promise | Atteindre / Franchir la chambre de la fortune | 27102, 27103 |
| Arrive at Wisdom's Ward | Atteindre la chambre de la sagesse | 27104 |
| Defeat the Magus Sisters | Vaincre les sœurs Magus | 27105 ; `SPOILER`, masqué |
| Insatiable flame, consume our foe! | Que les flammes vous consument ! | 27126 |
| Glacial ice, entomb our foe! | Que le froid vous glace les os ! | 27127 |
| Thunderous tempest, smite our foe! | Que la foudre vous réduise en miettes ! | 27128 |
| Minduruva | Anabella | BNpcName 10256 ; en clair |
| Sanduruva | Samanta | BNpcName 10257 ; en clair |
| Cinduruva | Maria | BNpcName 10259 ; `SPOILER`, non nommée dans la fiche |
| the Magus Sisters | sœurs Magus | BNpcName 10265 ; `SPOILER`, masqué |
| berserker sphere | sphère berserk | BNpcName 10258 ; la fiche dit « sphères » |
| Zot hypertuned, Zot roader | hyper-renforcé de Zott, magna rouleur de Zott | BNpcName 10383, 10389 |
| Zot armored fiend, Zot sky armor | fiélon blindé de Zott, armure aérienne de Zott | BNpcName 10388, 10380 ; non nommés |
| Zot predator, Mark II Zot colossus | prédatrice de Zott, colosse magitek II de Zott | BNpcName 10386, 10381 ; non nommés |
| Manusya Bio | Bactérie manusya | Action 25248, 25290 (une cible, 4 s) |
| Manusya Blizzard III | Méga Glace manusya | Action 25238, 25286 (cône de rayon 40, 4 s) |
| Manusya Fire III | Méga Feu manusya | Action 25237 (anneau, extérieur 40, 4 s) |
| Manusya Thunder III | Méga Foudre manusya | Action 25239 (cercle de rayon 3, 4 s) |
| Manusya Bio III | Méga Bactérie manusya | Action 25240 (cône de rayon 40, 4 s) |
| Transmute Fire III, Blizzard III, Thunder III, Bio III | Manipulation magique : Méga Feu, Méga Glace, Méga Foudre, Méga Bactérie | Action 25242, 25371, 25372, 25373 (2,7 s) |
| Dhrupad | Dhrupad | Action 25244, 25281 (4 s) |
| Isitva Siddhi | Isitva Siddhi | Action 25257, 25280 (une cible, 4 s) |
| Prapti Siddhi | Prapti Siddhi | Action 25256, 25275 (longueur 40, largeur 4, 2 s) |
| Manusya Berserk | Berserk manusya | Action 25249, 25276 (3 s) ; Status 2651 |
| Explosive Force | Détonation | Action 25250, 25277 |
| Sphere Shatter | Rupture | Action 25252, 25279 (cercle de rayon 15) ; non nommée |
| Prakamya Siddhi | Prakamya Siddhi | Action 25251, 25278 (cercle de rayon 5, 4 s) |
| Manusya Stop | Stop manusya | Action 25255 ; Status 2653 (le temps s'arrête à la fin du compteur) |
| Temporal Displacement | Arrêt du temps | Status 900 ; non nommé |
| Manusya Confuse | Confusion manusya | Action 25253 ; Status 2652 |
| Samsara | Samsara | Action 25273 (cercle de rayon 40, 3 s) |
| Manusya Faith, Manusya Reflect | Foi manusya, Reflet manusya | Action 25258, 25259 ; non nommées |
| Delta Attack | Attaque delta | Action 25260, 25261, 25262 (5 s) |
| Delta Fire III | Méga Feu delta | Action 25263 (anneau, extérieur 40), 25264 (longueur 44, largeur 10), 25265 (cercle de rayon 6 sur un joueur, 5 s) |
| Delta Blizzard III | Méga Glace delta | Action 25266 (cône de rayon 40), 25267 (longueur 44, largeur 4), 25268 (rayon 40, 5 s) |
| Delta Thunder III | Méga Foudre delta | Action 25269 (cercle de rayon 3), 25270 (cercle de rayon 5), 25271 (longueur 40, largeur 10), 25272 (cercle de rayon 5 sur un joueur, 5 s) |
| Poison | Poison | Status 18 (peut être retiré) |
| Esuna, the Warden's Paean | Guérison, Péon du Contemplateur | Action 7568, 3561 |

Écarts entre le français et l'anglais `[O]` : les trois ennemies n'ont pas les mêmes prénoms dans les deux langues. Les deux premiers boss ne sont nommés dans aucun objectif : leurs noms viennent de la Base de données d'Éorzéa et de BNpcName. Aucun nom n'est remplacé par « ??? ».

Masquage :

- Titre en clair : c'est le nom d'un lieu, la base le donne déjà sans la marque `SPOILER`, et il ne dit rien de l'intrigue.
- Deux premiers boss en clair : leurs prénoms ne disent rien de l'histoire.
- Dernier boss masqué : son nom dit qui sont les trois ennemies. La fiche désigne l'ennemie à battre en premier par « celle qui est là dès le début ».

Cartes `[O]` (XIVAPI Map 701, 702, 703), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères à icône (60442) : (51.8, 33.2) sur `m5d1/01`, (53.2, 39.6) sur `m5d1/02`, (49.3, 50.3) sur `m5d1/03`. Passages d'un niveau à l'autre (60446, 60447) : au nord de la première salle, puis au nord de la deuxième.

## zott-normal

Mission 783 : niveau 81, synchronisée au niveau 82, niveau d'objet 500 au moins, 1 à 4 joueurs, 90 minutes `[O]` (XIVAPI).

- Plafond d'équipement : 530 `[O]`. La mission n'a pas de plafond propre ; c'est celui du niveau 82 (ParamGrow 82, `ItemLevelSync` 530).
- Premier donjon d'Endwalker, demandé par l'épopée au niveau 81 `[V]` (CGW, Icy Veins, Gamer Guides, TheGamer ; Quest 69913).
- Renforts (*Duty Support*) `[O]` (notes 6.1 ; DawnContent 12 pointe sur la mission 783). Adjuration (*Trust*) `[O]` (notes 6.58). Mode exploration `[O]` (`AllowExplorerMode`).
- En Renforts ou en Adjuration, un K.O. contre un boss donne à l'essai suivant « Volonté inébranlable », qui évite un K.O. par degré, jusqu'à cinq `[O]` (notes 7.4).
- Mission aléatoire « gain de niveaux » `[O]` (XIVAPI, `LevelingRoulette`).
- Récompenses : armes, armures et accessoires de niveau d'objet 520 `[O]` (Base de données d'Éorzéa) ; aussi CGW, Icy Veins.
- Trois boss `[O]` (Base de données d'Éorzéa) ; le dernier est un groupe de trois ennemies.

Parcours :

- Trois niveaux, trois cartes, un seul chemin, un boss par carte `[O]` (cartes, objectifs). Supposé `[?]` : le point de départ, au bout du sud de la première carte.
- Groupes de trois ou quatre ennemis, à prendre ensemble si le tank et le soigneur suivent `[R]` (Gamer Guides). « Un groupe à la fois » à la première visite : conseil de prudence, pas un fait de source.
- Cercle, cône et lignes dessinés par les ennemis `[R]` (Icy Veins). Hyper-renforcé : demi-cercle du côté du bras annoncé `[R]` (Icy Veins). Magna rouleur : gros coup sur le tank sans avertissement `[R]` (Icy Veins).

Salles : repères à icône de chaque carte, dans l'ordre des objectifs `[O]` ; centres et tailles confirmés par BossMod `[R]` : salles rondes, rayon de 19,5 unités pour les deux premières, 19,6 pour la troisième.

Premier boss :

- Bactérie manusya (*Manusya Bio*) : gros coup sur le tank et poison à retirer `[V]` (les cinq ; Thonky ne parle pas de le retirer ; Status 18). En ouverture `[R]` (Gamer Guides). Un Barde peut le retirer `[R]` (Icy Veins).
- Méga Glace (*Blizzard III*) : cônes fins autour du boss, se mettre entre deux `[V]` (les cinq). Douze cônes `[R]` (CGW) ; visibles à mi-incantation `[R]` (Gamer Guides) ; 20° `[R]` (BossMod).
- Méga Feu (*Fire III*) : sûr près du boss `[V]` (les cinq) ; 5 unités `[R]` (BossMod).
- Méga Foudre (*Thunder III*) : cercles en croix qui avancent vers le mur `[V]` (les cinq). En diagonale `[V]` (CGW, Gamer Guides).
- Méga Bactérie (*Bio III*) : moitié de la salle devant le boss, sûr dans son dos `[V]` (les cinq). Rester près de lui `[V]` (Gamer Guides, TheGamer). Écart : TheGamer dit que le boss se tourne vers le tank, Gamer Guides vers un côté. Dans la série d'ouverture, elle suit Méga Foudre `[R]` (Gamer Guides).
- Manipulation magique (*Transmute*) : sphère envoyée vers une marque, le sort part de là `[V]` (les cinq). Après la première série de sorts `[V]` (Gamer Guides, TheGamer). La sphère ne dit pas son sort `[R]` (Gamer Guides). Méga Glace la première fois `[V]` (CGW, Gamer Guides), avec Méga Bactérie en même temps `[R]` (CGW). Un autre sort du boss pendant ce temps `[V]` (Icy Veins, Gamer Guides, Thonky).
- Deux sphères plus tard `[V]` (Thonky, Icy Veins, Gamer Guides, TheGamer), suivies d'un sort du boss ; résolution dans l'ordre, sud-ouest, sud-est puis boss `[R]` (Thonky). Écart : pour une seule sphère, Icy Veins fait partir le sort du boss avant celui de la sphère ; Gamer Guides dit « en même temps » ; d'où « d'après un guide ». Des effets sur le boss rappellent les sorts `[R]` (Thonky). Méga Feu et Méga Bactérie, les plus dangereux : aller vers la marque `[R]` (Gamer Guides) ; petite zone libre derrière la marque `[R]` (Thonky). « Du côté du mur » est déduit `[?]` : Gamer Guides place la marque au bord de la salle. « En diagonale de la marque » pour Méga Foudre `[R]` : Thonky fait partir les cercles de la marque, CGW et Gamer Guides donnent la diagonale pour ce sort.
- Dhrupad : tous sauf le tank, l'un après l'autre, perte de points de vie `[V]` (CGW, Icy Veins, Gamer Guides). Écart : Thonky et TheGamer disent tous les joueurs ; non repris. Ne se retire pas `[V]` (Icy Veins, Gamer Guides). Après chaque sphère `[V]` (CGW, Gamer Guides). Le tank n'est visé que s'il ne reste que trois joueurs debout `[R]` (Gamer Guides) ; non repris.

Deuxième boss :

- Isitva Siddhi sur le tank `[V]` (les cinq), en ouverture `[R]` (Gamer Guides). Prapti Siddhi : une ligne vers chaque joueur, l'un après l'autre `[V]` (les cinq).
- Berserk manusya (*Manusya Berserk*) : cinq sphères et un trou ; aller au trou, contre le mur `[V]` (les cinq). Le trou est à la place d'une sixième sphère `[R]` (TheGamer). Perte de contrôle si touché `[V]` (CGW, Icy Veins, Gamer Guides ; Status 2651). Prakamya Siddhi juste après, cercle autour du boss `[V]` (CGW, Thonky, Icy Veins, Gamer Guides). Écart : TheGamer le place devant le boss ; les données donnent un cercle.
- Stop manusya (*Manusya Stop*) : figés l'un après l'autre, ligne inévitable sur chacun `[V]` (CGW, Thonky, Icy Veins, Gamer Guides). Écart : TheGamer dit que tous sont figés ; non repris. S'écarter autour du boss `[V]` (CGW, TheGamer). Boss au centre `[R]` (CGW).
- Confusion manusya (*Manusya Confuse*) : cinq copies qui font des gestes, le vrai boss immobile, se mettre derrière lui contre le mur `[V]` (CGW, Thonky, Icy Veins, Gamer Guides ; TheGamer : aller vers lui). Il garde les effets posés sur lui `[V]` (CGW, Gamer Guides). Explosion presque aussitôt après la fin du déguisement `[R]` (CGW) ; ne pas attendre `[R]` (Gamer Guides). Les autres joueurs prennent aussi son apparence `[R]` (Thonky ; Status 2652 : vision brouillée).
- Le boss reprend en boucle depuis Stop manusya `[V]` (Icy Veins, Gamer Guides).

Dernier boss :

- Une ennemie d'abord seule, rejointe par les deux premiers boss `[V]` (CGW, Thonky, TheGamer).
- La battre en premier `[V]` (CGW, Thonky, Gamer Guides, Icy Veins) : elle relève les autres `[V]` (CGW, Thonky, Gamer Guides) ; Icy Veins dit que les autres ne peuvent pas être battues avant elle. Écart : TheGamer dit que battre n'importe laquelle suffit ; non repris. En jaune `[R]` (Thonky). Ensuite, plus d'attaque à trois `[V]` (CGW, Icy Veins).
- Samsara : dégâts sur tous `[V]` (les cinq), en ouverture `[V]` (CGW, Gamer Guides), et après chaque série d'attaques `[V]` (CGW, Gamer Guides).
- Attaque delta (*Delta Attack*) : trois formes, annoncées par une phrase à l'écran `[V]` (les cinq ; InstanceContentTextData 27126 à 27128).
- Froid : impact plus faible de loin, cônes et lignes `[V]` (CGW, Thonky, Icy Veins, Gamer Guides ; TheGamer sans les lignes). Premier impact au centre, aller vers le bord `[V]` (Gamer Guides, TheGamer). Second impact `[V]` (Thonky, Icy Veins, Gamer Guides), du côté où l'on a couru `[R]` (Thonky). Écart : Icy Veins parle d'aller d'un côté à l'autre de la salle, sans citer le centre.
- Foudre : cercles en croix et larges lignes `[V]` (CGW, Thonky, Icy Veins, Gamer Guides), cercles de tailles différentes `[O]` (Action 25269, 25270), puis marque à partager `[V]` (les cinq). Croix autour de chaque ennemie `[R]` (CGW) ; Gamer Guides ne parle que de celle du premier boss.
- Feu : anneaux, lignes, puis s'écarter `[V]` (CGW, Thonky, Icy Veins, Gamer Guides ; TheGamer sans les lignes). Deux anneaux de suite, le premier abri au centre, puis une ligne dessus `[V]` (CGW, Gamer Guides). Second abri autour du premier boss `[R]` (Gamer Guides ; TheGamer : près d'une des ennemies). Cercles des joueurs qui explosent quelques secondes après le second anneau `[V]` (CGW, Gamer Guides). Écart : Icy Veins dit les anneaux au hasard.
- Entre deux attaques à trois `[V]` (les cinq, chacun en partie) : Bactérie manusya sur le tank (Gamer Guides ; CGW : effets du premier boss à retirer), Isitva Siddhi (Icy Veins ; Action 25280), Prapti Siddhi et Dhrupad (Icy Veins, Gamer Guides, TheGamer) ; deux lignes de suite `[R]` (Gamer Guides). Soin ou bouclier de groupe quand l'attaque à trois se prépare `[R]` (Gamer Guides).
- Une fois la première vaincue : attaques simples des deux autres `[V]` (CGW, Icy Veins), à battre l'une puis l'autre `[R]` (Gamer Guides). Cônes fins et sphères possibles `[R]` : Action 25276 à 25279, 25285 et 25286 `[O]` ne sont pas celles des deux premiers combats, et BossMod les attend dans celui-ci ; aucun guide n'en parle, ni ne dit quand. D'où « peuvent aussi revenir, d'après les données du jeu ».

Consignes par rôle : les guides distinguent peu les rôles. « Soignez » et « protégez-vous » ne font qu'expliquer ce qu'ils disent des dégâts.

Limites :

- Un seul trajet par fiche : les chemins du deuxième et du troisième niveau ne sont pas dessinés.
- Pas de schéma pour la foudre du dernier boss : aucune source ne donne le tracé.
- Ordre exact des attaques : peu documenté. La fiche écrit « pendant le combat » quand aucune source ne le donne.
- Schémas indicatifs `[?]` : nombre et écart des cercles de la croix, direction de la demi-salle, distance des marques au centre, distance des sphères au centre et place du trou, places des joueurs, places des abris au bord.
