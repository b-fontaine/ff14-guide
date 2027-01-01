# Sources — fiche d'instance : donjon de niveau 90 du patch 6.5

Compilé le 2027-01-01, état du jeu : patch 7.58. Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 6.5 (octobre 2023) `[O]`. De 6.5 à 7.58, une seule note officielle le cite pour un combat : la 7.0 corrige le retrait de Glas (*Doom*) par une action de barde, contre le premier boss `[O]`. Les autres ne citent pas de changement, ce qui n'est pas une confirmation.
**SPOILER** : la section « donjon-90-65-noms-spoiler » contient des noms qui dévoilent l'histoire d'Endwalker. Ce fichier ne raconte ni l'intrigue ni les scènes. La description de la mission, la page de la quête et les répliques du Console Games Wiki racontent l'histoire : lues, non reprises.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/90af3dab13baa2713fc9f0ae37e658422e0d2bf6/ | 2027-01-01 | 6.5 | Officiel : ajout, niveau d'objet, durée, Renforts, Adjuration, mode exploration. Condition d'accès masquée (« ??? ») |
| Lodestone FR — notes de la mise à jour 7.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/dfacdc73285bfbeca1d9abf632440e46d1c9a99d/ | 2027-01-01 | 7.0 | Officiel : Péon du Contemplateur retire correctement Glas contre le premier boss |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : effet « Volonté inébranlable » en Renforts et Adjuration |
| Lodestone FR — les autres notes de 6.51 à 7.58 | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 6.51 à 7.58 | Cherchées pour le nom du donjon : rien |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/f3d52caf5b5/ | 2027-01-01 | « Version : mise à jour 7.58 » | Boss, récompenses |
| CGW — la mission, la quête et les trois boss | https://ffxiv.consolegameswiki.com/wiki/The_Lunar_Subterrane (texte brut, `action=raw`), `…/Down_in_the_Dark`, `…/Dark_Elf`, `…/Damcyan_Antlion`, `…/Durante` | 2027-01-01 | 6.5 | Objectifs, attaques, coffres, quête (« unlocks ») |
| Thonky — Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-lunar-subterrane | 2027-01-01 | 6.5, non daté | Attaques des trois boss |
| Gamer Escape — Endwalker Guide | https://gamerescape.com/2023/10/05/ffxiv-endwalker-guide-the-lunar-subterrane/ | 2027-01-01 | 6.5, 5 octobre 2023 | Le plus détaillé : ordre des attaques, ennemis du chemin |
| Icy Veins — Full Dungeon Guide | https://www.icy-veins.com/ffxiv/the-lunar-subterrane-full-dungeon-guide | 2027-01-01 | 6.5, 3 octobre 2023 | Attaques, bords dangereux |
| Gfinity — boss guide | https://www.gfinityesports.com/article/ffxiv-lunar-subterrane | 2027-01-01 | 6.5, 6 octobre 2023 | Conseils de placement |
| Game8 — 月の地下渓谷の攻略 | https://game8.jp/ff14/543314 | 2027-01-01 | 6.5, mis à jour le 12 mars 2026 | En japonais : trois boss, conseils de placement |
| BossMod Reborn — module D13LunarSubterrane | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Endwalker/Dungeon/D13LunarSubterrane | 2027-01-01 | branche principale | Code d'un outil tiers, lu pour les seules mesures : tailles de salle, emplacements |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, ContentTodo, InstanceContentTextData, DawnContent, ParamGrow, TerritoryType, Map, MapMarker, Quest, Action, Omen, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | 7.58 | Noms officiels, objectifs, tailles et durées des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/z5d2/01 et `/02` | 2027-01-01 | 7.58 | Les deux cartes, 2048 × 2048 |

Non lus : Destructoid et Fanbyte (refus 403). Vidéo liée par CGW non regardée. Indépendance : CGW, Thonky, Gamer Escape, Icy Veins, Gfinity et Game8 ont des textes rédigés séparément ; leur accord vaut recoupement.

## donjon-90-65-noms-spoiler

**SPOILER.** Noms officiels lus dans XIVAPI v2 `[O]`. « Non repris » : absent de la fiche et de la note, parce que le nom est un indice sur l'histoire.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Lunar Subterrane | Le Souterrain lunaire | ContentFinderCondition 823 ; masqué |
| Down in the Dark | Le héros du néant | Quest 70284 (PNJ : Varshahn, Lune rouge) ; non repris |
| Arrive in the cloven crystal square | Atteindre la place du cristal | InstanceContentTextData 37800 (objectif 1) ; non repris |
| Clear the cloven crystal square | Franchir la place du cristal | 37801 (objectif 2) ; non repris |
| Arrive at the bloodied barbican | Atteindre les portes du château de Baron | 37802 (objectif 3) ; non repris |
| Clear the bloodied barbican | Franchir les portes du château de Baron | 37803 (objectif 4) ; non repris |
| Arrive in the Carnelian Courtyard | Atteindre la cour du château de Baron | 37804 (objectif 5) ; non repris |
| Clear the Carnelian Courtyard | Vaincre Durante | 37805 (objectif 6) ; non repris |
| dark elf | Elfe noir | BNpcName 12500 ; masqué |
| Damcyan antlion | fourmilion de Damcyan | BNpcName 12484 ; masqué |
| Durante | Durante | BNpcName 12584 ; masqué |
| hexing staff, stone pillar, aetheric charge | canne des ténèbres, colonne, globe magique | BNpcName 12501, 12485, 12585 |
| voidmoon plague, voidmoon dahak, voidmoon archaeodemon, voidmoon Humbaba | ahriman, dahaka, archéodémon, humbaba « lunaire du néant » | BNpcName 12573, 12651, 12652, 12653 ; la fiche dit « l'ahriman » |
| frenzied morbol, manticore, behemoth | morbol, manticore, béhémoth « enragé » | BNpcName 12578, 12655, 12656 |
| original hellhound, original gargoyle, vampiress | limier originel, gargouille originelle, vampiresse | BNpcName 12658, 12660, 12582 |
| Souvenirs et salles | Place du cristal ; Souvenirs de Golbez, Portes du château de Baron, Cour du château de Baron | repères MapMarker 579 (carte 01) et 580 (carte 02) ; non repris |
| Hexing Staves | Cannes des ténèbres | Action 34777 (3 s) |
| Ruinous Confluence | Cruci-cannes | Action 35205 (5 s) ; dégâts : Déflagration (*Ruinous Hex*) 34789, 35254 (croix, longueur 40, largeur 8) |
| Shadowy Sigil | Sceau des ténèbres | Action 34779, 34780 (6 s) ; dégâts : Explosion 34787 (case de 8 × 8) |
| Sorcerous Shroud | Disparition ténébreuse | Action 34778 (5 s) |
| Void Dark II | Extra Ténèbres du néant | Action 34781, 34788 (cercle de rayon 6, 5 s) ; nom non repris |
| Staff Smite | Coup de canne | Action 35204 (une cible, 5 s) |
| Abyssal Outburst | Onde noire | Action 34782 (rayon 60, 5 s) |
| Sandblast | Explosion sableuse | Action 34813 (rayon 60, 5 s) |
| Landslip | Sol mouvant | Action 34818 (7 s), 34819 (longueur 40, largeur 10) |
| Antlion March | Marche des fourmilions | Action 34816 (5,5 s), 34817 (charge, largeur 8) ; nom non repris, il contient celui du boss |
| Towerfall | Écroulement | Action 34820 (longueur 40, largeur 10, 2 s) ; nom non repris |
| Earthen Geyser | Geyser terrestre | Action 34821, 34822 (cercle de rayon 10, 5 s) |
| Pound Sand | Martèlement terrestre | Action 34443 (cercle de rayon 12, 6 s) |
| Old Magic | Déferlante magique | Action 35011 (rayon 60, 5 s) |
| Duplicitous Battery | Multi-décharges | Action 36057 (6 s), 34994 (cercle de rayon 5) |
| Forsaken Fount | Globes magiques | Action 35003 (3 s) ; explosions 35006 (rayon 11, 5 s) et 35005 (rayon 9, 12 s) |
| Fallen Grace | Descente obscure | Action 35882 (cercle de rayon 6, 5 s) |
| Contrapasso | Contrapasso | Action 35905 (rayon 60, 3 s) |
| Antipodal Assault | Percée antipodale | Action 35007 (5 s), 35008 (charge, largeur 8) |
| Hard Slash | Taillade violente | Action 35009 (cône de 90°, rayon 50, 5 s) |
| Twilight Phase | Ombre du crépuscule | Action 36055 (6 s), 36056 (longueur 60, largeur 20) |
| Dark Impact | Décharge obscure | Action 35001 (7 s), 35002 (cercle de rayon 25, 8 s) |
| Death's Journey | Cortège funèbre | Action 34995 (cercle de rayon 8, 6 s), 34996 (cônes de 30°, rayon 30) |
| Arcane Edge | Oblitérateur magique | Action 35010 (une cible, 5 s) |
| Stare, Bad Breath, Trounce, Ravenous Bite | Regard blême, Mauvaise haleine, Écrabouillement, Morsure vorace | Action 35855 (longueur 60, largeur 8), 34909 (cône de 120°, rayon 17) ou 35857 (cône de 90°, rayon 9), 35960 (cône de 60°, rayon 40), 35961 (une cible, 4 s) |
| Doom | Glas | Status 3364 (peut être retiré) |
| Dark Whispers | Marque des Ténèbres | Status 3731 (réduit le délai de Glas s'il se cumule) |
| Six Fulms Under | Enfoncement | Status 567 (ralentit, puis tue) |
| Esuna, the Warden's Paean, Arm's Length, Surecast | Guérison, Péon du Contemplateur, Portée de bras, Stoïcisme | Action 7568, 3561, 7548, 7559 |

Écarts entre le français et l'anglais `[O]` : l'objectif 6 nomme le boss en français et la salle en anglais ; les deux premiers boss ne sont nommés dans aucun objectif. Leurs noms viennent de la Base de données d'Éorzéa et de BNpcName. Aucun n'est remplacé par « ??? ».

Masquage : la base marque le titre `SPOILER`. Le nom du dernier boss dévoile l'histoire. Les deux premiers sont masqués par prudence ; celui du deuxième porte un nom de lieu qui est un indice.

Cartes `[O]` (XIVAPI Map 864 et 865), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères à icône (60442) : (53.7, 39.9) sur `z5d2/01`, (49.8, 57.7) et (49.9, 10.9) sur `z5d2/02`.

## donjon-90-65-normal

Mission 823 : niveau 90, niveau d'objet 620 au moins, 1 à 4 joueurs, 90 minutes `[O]` (XIVAPI ; notes 6.5).

- Plafond d'équipement : la mission n'a pas de plafond propre (`ItemLevelSync` à 0), c'est celui du niveau 90 qui s'applique, 660 `[O]` (`ParamGrow` 90, champ `ItemLevelSync`).
- Donjon demandé par l'épopée, pendant les quêtes du 6.5 `[V]` (CGW, Thonky, Gamer Escape, Icy Veins, Game8 ; les notes 6.5 masquent la condition).
- Renforts (*Duty Support*), Adjuration (*Trust*), mode exploration `[O]` (notes 6.5 ; DawnContent 23 pointe sur la mission 823).
- En Renforts ou en Adjuration, un K.O. contre un boss donne à l'essai suivant « Volonté inébranlable », qui évite un K.O. par degré, jusqu'à cinq `[O]` (notes 7.4).
- Mission aléatoire « donjons avancés » `[O]` (XIVAPI, `HighLevelRoulette`).
- Récompenses : équipement de niveau d'objet 635 `[O]` (Base de données d'Éorzéa) ; aussi CGW, Icy Veins, Game8.
- Trois boss `[O]` (Base de données d'Éorzéa).

Parcours :

- Trois parties, deux cartes, un seul chemin `[O]` (cartes, objectifs). La première carte est en plusieurs morceaux séparés ; la seconde porte les deux dernières parties. Supposé `[?]` : le point de départ de la seconde, au bout du sud ; l'ordre des objectifs et des coffres (CGW) y conduit.
- Regard blême (*Stare*), ahriman : longue ligne sur un joueur au hasard `[R]` (Gamer Escape ; données).
- Mauvaise haleine (*Bad Breath*), morbol : cône sur un joueur au hasard, nombreux effets néfastes `[R]` (Gamer Escape ; données). Écrabouillement (*Trounce*), béhémoth : très long cône `[R]` (les mêmes).
- Morsure vorace (*Ravenous Bite*), limier : gros coup sur le tank `[R]` (Gamer Escape ; données).
- Autres cônes et cercles des ennemis ordinaires, la plupart sur un joueur au hasard `[R]` (Gamer Escape) : non détaillés dans la fiche.
- Icy Veins juge les groupes sans danger, et Gamer Escape en décrit plusieurs à la fois : non repris, le public du site joue tranquillement.

Salles : repères à icône de chaque carte, dans l'ordre des objectifs `[O]` ; centres et tailles confirmés par BossMod `[R]` : 53.8, 40.1 (carré, 31 unités de côté) ; 50.0, 58.8 (39 × 50, puis 39 × 40) ; 50.0, 11.7 (rayon 22,5, puis 20).

Premier boss :

- Damier de seize cases `[V]` (Icy Veins ; données et BossMod).
- Cannes des ténèbres (*Hexing Staves*), deux cannes, croix à Cruci-cannes (*Ruinous Confluence*) `[V]` (les six). Glas à qui est touché, à retirer `[V]` (CGW, Gamer Escape, Icy Veins ; Status 3364). Chaque erreur raccourcit le délai suivant `[V]` (CGW ; Status 3731) ; écart : pour Icy Veins, c'est le cumul qui donne Glas. Le barde peut retirer Glas `[O]` (notes 7.0).
- Sceau des ténèbres (*Shadowy Sigil*) : les cases du même symbole que le boss explosent `[V]` (les six). Carré bleu, triangle violet `[V]` (CGW, Icy Veins ; rose pour Gamer Escape).
- Cannes rendues invisibles par Disparition ténébreuse (*Sorcerous Shroud*), cercles d'Extra Ténèbres du néant (*Void Dark II*), puis croix `[V]` (les six).
- Trois cannes : une seule case sûre `[V]` (Gamer Escape, Icy Veins, Gfinity). Cercles et symboles avant les croix `[V]` (CGW, Gamer Escape, Gfinity, Game8).
- Coup de canne (*Staff Smite*) : gros coup sur le tank ; Onde noire (*Abyssal Outburst*) : dégâts sur tous `[V]` (CGW, Thonky, Gamer Escape, Gfinity). Onde noire deux fois, puis reprise aux trois cannes `[R]` (Gamer Escape).

Deuxième boss :

- Explosion sableuse (*Sandblast*) : dégâts sur tous `[V]` (les six). Bord dangereux, Emboué (*Sludge*) 20 secondes `[R]` (CGW) ; bord à éviter `[V]` (CGW, Thonky). Les deux bouts seulement, nord et sud `[R]` (BossMod) ; CGW écrit « surrounded » : la fiche dit « le bord, surtout aux deux bouts ».
- Sol mouvant (*Landslip*) : quatre couloirs `[V]` (CGW, Gamer Escape, Icy Veins), poussée dans le sens des flèches `[V]` (les mêmes et Gfinity). Longueur : la moitié du terrain (CGW), deux colonnes (Gfinity), 20 unités (BossMod) `[V]` ; Gamer Escape écrit trois colonnes, non retenu. Se placer au début des flèches `[R]` (Game8). Portée de bras et Stoïcisme l'annulent `[V]` (CGW, Icy Veins, Game8) ; effet de 6 s, recharge de 120 s `[O]` (Action 7548, 7559). Les garder pour la seconde poussée et les lancer en fin d'incantation : déduit de ces durées (incantation de 7 s).
- Charges `[V]` (les six), annoncées par des lignes rouges `[V]` (Thonky, Game8), au nombre de cinq `[V]` (Gamer Escape, Gfinity). Deux colonnes touchées `[V]` (CGW, Gamer Escape, Icy Veins, Gfinity), marquées d'un point d'exclamation `[V]` (CGW, Gamer Escape, Icy Veins). Place souvent sûre près du boss `[R]` (Game8).
- Nouvelle poussée, et chute des deux colonnes sur toute la rangée `[V]` (les six ; Icy Veins ne la relie pas à la poussée). Arriver sur une rangée sans colonne touchée `[V]` (Gamer Escape, Gfinity, Thonky).
- Geyser terrestre (*Earthen Geyser*) : dégâts à partager, sur le soigneur `[V]` (CGW, Icy Veins) ; Thonky écrit « un joueur au hasard ». Sables mouvants qui tuent si on y reste `[V]` (CGW, Gamer Escape, Icy Veins, Gfinity). Ils retiennent vers le centre `[R]` (Game8). Sprint `[V]` (Gfinity, Game8).
- Martèlement terrestre (*Pound Sand*) : grand cercle à fuir `[V]` (les six). Son centre diverge `[?]` : sous le soigneur (CGW), sur un joueur (Icy Veins, Gamer Escape), sous le boss (Thonky, Gfinity). La fiche ne le dit pas.
- Nouvelle Explosion sableuse, puis reprise aux charges `[R]` (Gamer Escape). Aucun guide ne cite de gros coup sur le tank.

Dernier boss :

- Déferlante magique (*Old Magic*) : dégâts sur tous `[V]` (les six). Bord dangereux après le premier coup `[R]` (Icy Veins ; BossMod).
- Multi-décharges (*Duplicitous Battery*) : deux spirales ; attendre dans la seconde, puis passer à la place de la première `[V]` (les six).
- Globes magiques (*Forsaken Fount*) : quatre orbes en ligne au milieu, grands cercles `[V]` (CGW, Gamer Escape ; Thonky et Game8 pour les cercles).
- Spirales avec Descente obscure (*Fallen Grace*), un cercle sur chacun `[V]` (CGW, Thonky, Gamer Escape, Gfinity, Game8 ; Icy Veins cite les cercles sans les relier aux spirales). S'écarter pendant le passage d'une spirale à l'autre `[V]` (Gamer Escape, Game8) ; écart : Thonky dit d'attendre la seconde spirale.
- Trois orbes coupées par Contrapasso, milieu sûr `[V]` (CGW, Icy Veins, Game8). Contrapasso blesse tout le groupe `[V]` (CGW, Thonky, Icy Veins).
- Cinq orbes, dont une à l'écart : place sûre sous celle-ci `[V]` (Gamer Escape, Gfinity ; CGW : une seule case libre sur neuf ; Icy Veins : un coin).
- Cinq orbes comme sur un dé : centre sûr `[R]` (Gamer Escape seul ; Icy Veins ne cite qu'un coin libre).
- Percée antipodale (*Antipodal Assault*) : ligne à partager, charge jusqu'au bord `[V]` (les six). Taillade violente (*Hard Slash*) : cône depuis le bord, se placer à côté du boss `[V]` (Thonky, Gamer Escape, Icy Veins, Game8).
- Ombre du crépuscule (*Twilight Phase*) : deux rangées de piquants, lignes du côté de leurs pointes `[V]` (CGW, Thonky, Gamer Escape, Gfinity) ; flancs du boss, un peu à l'écart `[R]` (Game8) ; à plus de 10 unités de l'axe d'après les données.
- Décharge obscure (*Dark Impact*) : grand cercle au bout du trait, s'en éloigner `[V]` (les six, sauf Icy Veins, qui ne dit pas où aller) ; au bord opposé `[V]` (Gamer Escape, Gfinity, Game8).
- Cortège funèbre (*Death's Journey*) : cercle sous le boss et huit cônes centrés sur les traits `[V]` (les six ; huit : CGW, Gamer Escape).
- Oblitérateur magique (*Arcane Edge*) : gros coup sur le tank `[V]` (CGW, Gamer Escape). Ordre des attaques et reprise `[R]` (Gamer Escape).

Consignes par rôle : les guides distinguent peu les rôles. « Soignez » et « protégez-vous » ne font qu'expliquer ce qu'ils disent des dégâts.

Limites :

- Aucune source ne dessine les deux spirales : pas de schéma.
- Schémas indicatifs `[?]` : place des cannes, répartition des symboles, trajet des charges, colonnes touchées, sens des couloirs, direction de la ligne d'orbes, distance parcourue par les moitiés, place du boss.
