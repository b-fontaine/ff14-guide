# Sources — fiche d'instance : donjon de niveau 90 du patch 6.0

Compilé le 2027-01-01, état du jeu : patch 7.58. Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 6.0 (décembre 2021) `[R]` (Console Games Wiki ; guides datés de décembre 2021). Les notes officielles de 6.01 à 7.58 ne citent aucun changement des attaques ; elles citent des missions aléatoires (6.1, 6.2), des butins (7.1) et la correction d'un effet (7.4, 7.5). Ce silence n'est pas une confirmation.
**SPOILER** : la section « donjon-90-60-noms-spoiler » contient des noms qui dévoilent l'histoire d'Endwalker. Ce fichier ne raconte ni l'intrigue ni les scènes. Les descriptions, objectifs et répliques racontent l'histoire : lus, non repris.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/ba59c193b71/ | 2027-01-01 | « Version : mise à jour 7.58 » | Boss, récompenses |
| Lodestone FR — notes de la mise à jour 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2027-01-01 | 6.1 | Officiel : liste des donjons des Renforts |
| Lodestone FR — notes de la mise à jour 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2027-01-01 | 6.2 | Officiel : mission aléatoire des donjons de niveau 90 |
| Lodestone FR — notes de la mise à jour 7.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/6d522ecb4153f567f7d5f7a80891d8be0e407b0c/ | 2027-01-01 | 7.1 | Officiel : mascotte plus fréquente dans les coffres |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : effet « Volonté inébranlable » ; problème connu avec Glas dans ce donjon |
| Lodestone FR — notes de la mise à jour 7.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/08da97d52cca7f154f6fd1238a8744f9586bff0d/ | 2027-01-01 | 7.5 | Officiel : ce problème est corrigé |
| Lodestone FR — les autres notes de 6.0 à 7.58 | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 6.0 à 7.58 | Cherchées pour le nom du donjon et des boss : rien |
| CGW — la mission | https://ffxiv.consolegameswiki.com/wiki/The_Dead_Ends (texte brut, `action=raw`) | 2027-01-01 | 6.0 | Le plus détaillé : attaques, objectifs, coffres |
| Thonky — Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-dead-ends | 2027-01-01 | 6.0, non daté | Attaques des trois boss |
| Icy Veins — Full Dungeon Guide | https://www.icy-veins.com/ffxiv/the-dead-ends-full-dungeon-guide | 2027-01-01 | 6.0, 10 décembre 2021 | Attaques, ennemis du chemin |
| Prima Games — The Dead Ends guide | https://primagames.com/gaming/endwalker-the-dead-ends-guide | 2027-01-01 | 6.0, 20 décembre 2021 | Attaques, conseils de placement |
| Gamer Guides — accès et trois boss | https://www.gamerguides.com/final-fantasy-xiv-endwalker/guide/dungeons/the-dead-ends/how-to-unlock-the-dead-ends , `…/caustic-grebuloff-boss-the-dead-ends`, `…/peacekeeper-boss-the-dead-ends`, `…/ra-ia-boss-the-dead-ends` | 2027-01-01 | 6.0, non daté | Le seul à décrire le chemin ; conseils par rôle |
| Gamepur — Dungeon Guide | https://www.gamepur.com/guides/final-fantasy-xiv-the-dead-ends-dungeon-guide | 2027-01-01 | 6.0, « plus de quatre ans » | Attaques. Même texte sur doublexp.com : compté une fois |
| BossMod Reborn — module D06DeadEnds | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Endwalker/Dungeon/D06DeadEnds | 2027-01-01 | branche principale | Code d'un outil tiers, lu pour les seules mesures : tailles de salle, emplacements, recul |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, TerritoryType, Map, MapMarker, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | 7.58 | Noms officiels, objectifs, tailles et durées des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/u5d1/01 , `/02` et `/03` | 2027-01-01 | 7.58 | Les trois cartes, 2048 × 2048 |

Lu et écarté : Cards Realm (texte vague, lien commercial vers une vente de monnaie du jeu). Vidéo liée par CGW non regardée. Indépendance : CGW, Thonky, Icy Veins, Prima Games, Gamer Guides et Gamepur (« les six ») ont des textes rédigés séparément ; leur accord vaut recoupement.

## donjon-90-60-noms-spoiler

**SPOILER.** Noms officiels lus dans XIVAPI v2 `[O]`. « Non repris » : absent de la fiche et de la note, parce que le nom est un indice sur l'histoire ou répète un nom masqué.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Dead Ends | L'Issue aux Impasses | ContentFinderCondition 792 ; masqué |
| Endwalker | Arpenteur des finitudes | Quest 70000 (PNJ : Alphinaud, Ultima Thulé) ; non repris |
| Meet, then leave the sixth end | Revivre, puis survivre à la fin de la 6e civilisation | InstanceContentTextData 30800, 30801 (objectifs 1 et 2) ; non repris |
| Meet, then leave the eighth end | … de la 8e civilisation | 30802, 30803 (objectifs 3 et 4) ; non repris |
| Meet, then leave the seventeenth end | … de la 17e civilisation | 30804, 30805 (objectifs 5 et 6) ; non repris |
| caustic Grebuloff | Grébuloff en stade terminal | BNpcName 10313 ; masqué |
| Peacekeeper | Pacificateur | BNpcName 10315 ; masqué |
| Ra-la | Ra-la | BNpcName 10316 ; masqué |
| Parties | Ostrakon Hexi, Ostrakon Okto, Ostrakon Dékahepta | Map 736, 737, 738 ; non repris |
| weeping miasma | boule de toxine | BNpcName 10314 ; la fiche dit « nuages » |
| perpetual war machine | drone antipersonnel | BNpcName 10310 ; la fiche dit « petits canons » |
| golden wings | papillon d'or | BNpcName 10317 ; la fiche dit « papillons » |
| Miasmata | Propagation de la toxine | Action 25916 (rayon 40, 5 s) |
| Necrotic Fluid, Necrotic Mist | Explosion de fiel, Brume de toxine mortelle | Action 25919, 28348 (cercles de rayon 6) ; non nommés |
| Cough Up | Épanchement pleural | Action 25917 (4 s), 25918 (cercle de rayon 6) |
| Certain Solitude | Désespoir solitaire | Action 28349 ; non nommé |
| Wave of Nausea | Torrent de toxine | Action 28347 (anneau, intérieur 6, extérieur 40, 5,5 s) |
| Pox Flail | Poing variolé | Action 25920 (une cible, 5 s) |
| Blighted Water | Eau contaminée | Action 25922 (cercle de rayon 6, 5,2 s) |
| Befoulment | Bombe de pus | Action 25924 (cercle de rayon 6, 5,2 s) |
| Decimation | Rayonnement incinérateur | Action 25936 (rayon 40, 5 s) |
| Electromagnetic Repellant | Hyperdécharge électromagnétique | Action 28360 (cercle de rayon 9, 4 s) |
| Order to Fire, Small-bore Laser | Ordre d'attaquer, Laser à faisceau étroit | Action 28351 (5 s), 28352 (longueur 20, largeur 4) |
| Infantry Deterrent | Bombardement de terrassement | Action 28359 (cercle de rayon 6, 5 s) ; non nommé |
| No Future | Pas d'avenir | Action 25927 (cercle de rayon 6, 4 s), 25928 (sur les joueurs, rayon 6) ; non repris |
| Peacefire | Dispenseur de paix | Action 25934 (cercle de rayon 10, 7 s) ; non repris |
| Eclipsing Exhaust | Purge des gaz | Action 25931 (rayon 40, 5 s, recul) |
| Elimination | Laser antipersonnel | Action 25935 (longueur 46, largeur 10, 5 s) |
| Warm Glow | Lumière de la miséricorde | Action 25950 (rayon 40, 5 s) ; non repris |
| Pity | Miséricorde | Action 25949 (une cible, 5 s) ; non repris |
| Prance | Cabriole | Action 25937 (5 s), 25938 |
| Lamellar Light | Phosphorescence | Action 25939 (cercle de rayon 15, 6 s), 25951 (longueur 40, largeur 4, 3 s) |
| Lifesbreath | Vitalisme | Action 25940 (longueur 50, largeur 10, 4 s) |
| Loving Embrace | Aile de la bienveillance | Action 25943, 25944 (demi-cercle de rayon 45, 7 s) ; non repris |
| Benevolence | Philanthropie | Action 25946 (cercle de rayon 6, 5,4 s) ; non repris |
| Still Embrace | Aile du repos éternel | Action 25948 (cercle de rayon 6, 5,4 s) ; non repris |
| Necrosis | Toxine mortelle | Status 2965 (peut être retiré ; met K.O. à la fin) |
| Craven Companionship | Sentiment d'isolement | Status 2966 (Hystérie à la fin si aucun équipier n'est proche) |
| Hysteria | Hystérie | Status 296 |
| Doom | Glas | Status 1769 (ne peut pas être retiré ; disparaît si les PV sont au maximum) |
| Esuna, Arm's Length, Surecast | Guérison, Portée de bras, Stoïcisme | Action 7568, 7548, 7559 |

Écarts entre le français et l'anglais `[O]` : le premier boss est dit « en stade terminal » en français, « caustic » en anglais. Aucun boss n'est nommé dans un objectif ; leurs noms viennent de la Base de données d'Éorzéa et de BNpcName. Aucun n'est remplacé par « ??? ».

Masquage : la base marque le titre `SPOILER`. Les trois boss sont des indices sur ce que le donjon raconte.

Cartes `[O]` (XIVAPI Map 736, 737, 738), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères à icône (60442) : (45.8, 34.2) sur `u5d1/01`, (43.7, 36.4) sur `u5d1/02`, (42.2, 31.1) sur `u5d1/03`.

## donjon-90-60-normal

Mission 792 : niveau 90, niveau d'objet 540 au moins, 1 à 4 joueurs, 90 minutes `[O]` (XIVAPI).

- Plafond d'équipement : 570 `[O]` (`ItemLevelSync` 570) ; aussi CGW.
- Donjon demandé par l'épopée, au niveau 90, à la fin du 6.0 `[V]` (CGW, Icy Veins, Prima Games).
- Renforts (*Duty Support*) `[O]` (notes 6.1 ; DawnContent 18 pointe sur la mission 792). Adjuration (*Trust*) `[V]` (CGW ; les notes 7.5 parlent pour ce donjon de l'effet propre aux deux systèmes). Mode exploration `[O]` (`AllowExplorerMode`).
- En Renforts ou en Adjuration, un K.O. contre un boss donne à l'essai suivant « Volonté inébranlable », qui évite un K.O. par degré, jusqu'à cinq `[O]` (notes 7.4). Avant la 7.5, mourir de Glas contre le dernier boss ne la donnait pas : corrigé `[O]` (notes 7.5).
- Mission aléatoire « donjons avancés » `[O]` (XIVAPI, `HighLevelRoulette` ; notes 6.2).
- Récompenses : accessoires de niveau d'objet 560 `[O]` (Base de données d'Éorzéa) ; aussi CGW, Icy Veins.
- Trois boss `[O]` (Base de données d'Éorzéa).

Parcours :

- Trois parties, trois cartes, un seul chemin, un boss par carte `[O]` (cartes, objectifs). Portes qui s'ouvrent quand les groupes sont vaincus `[R]` (Gamer Guides). Supposé `[?]` : le point de départ, au bout du sud de la première carte ; Gamer Guides dit seulement de partir vers le nord.
- Première partie : flaques de poison `[V]` (CGW, Icy Veins). Deuxième : tirs au sol sur le chemin `[V]` (Gamer Guides ; Icy Veins : des zones au sol). Troisième : Creeping Hush, cône sur un joueur au hasard `[R]` (Icy Veins).
- Les ennemis frappent fort `[V]` (Icy Veins, Prima Games, Gamer Guides). Prendre ce que le tank et le soigneur supportent `[R]` (Gamepur).
- Cercles et lignes des autres ennemis : non détaillés dans la fiche.

Salles : repères à icône de chaque carte, dans l'ordre des objectifs `[O]` ; centres et tailles confirmés par BossMod `[R]` : rayon de 19,5 unités pour les trois, 16 pour la deuxième une fois le feu en place.

Premier boss :

- Vent vers le nord ou le sud, annoncé par un message `[V]` (Prima Games, Gamer Guides ; direction : Icy Veins). Propagation de la toxine (*Miasmata*) : dégâts sur tous, puis nuages qui explosent et avancent avec le vent `[V]` (les six). Placement : dans un trou entre les nuages `[V]` (Thonky, Gamer Guides), du côté d'où vient le vent `[R]` (Prima Games ; Gamepur est ambigu). Écart : Gamer Guides conseille de suivre lentement le vent ; non repris.
- Toxine mortelle (*Necrosis*) : à retirer, sinon mort `[V]` (CGW, Icy Veins, Gamer Guides ; Status 2965).
- Épanchement pleural (*Cough Up*) : trois cercles de suite `[V]` (CGW, Gamer Guides, Gamepur, Prima Games), puis se regrouper `[V]` (CGW, Thonky, Icy Veins, Prima Games, Gamer Guides ; Status 2966). Marque rouge au-dessus de la tête `[V]` (CGW, Thonky, Gamer Guides). Hystérie, et risque d'être pris par l'attaque suivante `[V]` (Icy Veins, Gamer Guides, Gamepur). Gamepur attribue l'Hystérie aux cercles : faux d'après Status 2966.
- Torrent de toxine (*Wave of Nausea*) : sûr sous le boss `[V]` (les six). Gamer Guides dit aussi le bord de la salle : non repris, l'anneau va jusqu'à 40 unités `[O]`. Toxine mortelle si touché `[R]` (CGW).
- Nuages et anneau ensemble `[V]` (Thonky, Icy Veins, Prima Games, Gamer Guides, Gamepur). Abri sous le boss, côté vent, entre deux nuages `[R]` (BossMod ; Thonky : sous le boss, hors des cercles).
- Poing variolé (*Pox Flail*) sur le tank, Eau contaminée (*Blighted Water*) à partager, Bombe de pus (*Befoulment*) à écarter `[V]` (les six).

Deuxième boss :

- Rayonnement incinérateur (*Decimation*) : dégâts sur tous et anneau de feu `[V]` (CGW, Icy Veins, Prima Games, Gamer Guides ; Thonky : les dégâts). En ouverture `[R]` (Gamer Guides). Hyperdécharge électromagnétique (*Electromagnetic Repellant*) : champ sous le boss `[V]` (CGW, Thonky, Icy Veins, Prima Games, Gamer Guides), qui disparaît pendant les vagues de cercles `[R]` (Gamer Guides).
- Ordre d'attaquer (*Order to Fire*) : canons autour du boss, lignes vers l'extérieur, se mettre entre deux `[V]` (les six ; Icy Veins ne dit pas où se mettre), plutôt vers le bord `[V]` (Gamer Guides ; CGW : les lignes se rejoignent près du boss). Cercle sur chacun en même temps `[V]` (CGW, Thonky, Icy Veins, Prima Games, Gamer Guides).
- Vagues de cercles (Action 25927) : attendre dans un trou, puis entrer là où ça vient d'exploser `[V]` (les six, sauf Icy Veins : « esquiver »). Deux vagues, puis trois `[V]` (CGW, Gamer Guides). Depuis le centre ou depuis le bord `[V]` (CGW, Gamepur). Jamais sûr sous le boss `[V]` (CGW, Gamer Guides). Cercle sur chacun `[V]` (Icy Veins, Prima Games, Gamer Guides ; Action 25928) ; les cercles du sol d'abord `[R]` (Prima Games).
- Grands cercles qui tournent (Action 25934) `[V]` (les six), dans le sens horaire `[V]` (Gamer Guides, Gamepur), avec le champ électrique `[V]` (CGW, Icy Veins), et parfois les canons `[V]` (CGW, Thonky, Icy Veins, Gamer Guides, Gamepur). Tourner avec eux `[V]` (CGW, Gamepur). Écart : Gamer Guides dit d'avancer vers les cercles, et Gamepur de coller le boss : non repris, le centre est électrifié. Repartir dès que les canons ont tiré `[R]` (Thonky).
- Purge des gaz (*Eclipsing Exhaust*) : recul depuis le centre, cercles au bord avec des trous `[V]` (CGW, Thonky, Icy Veins, Prima Games, Gamer Guides). Rester près du centre, décalé vers un trou `[V]` (Prima Games, Gamer Guides). Actions contre le recul `[V]` (Thonky, Icy Veins, Gamer Guides). Aucune source ne dit si le champ électrique est éteint à ce moment. Recul de 11 unités `[R]` (BossMod) : parti à plus de 5 unités du centre, on finit dans le feu.
- Laser antipersonnel (*Elimination*) : ligne sur le tank, les autres à l'écart `[V]` (CGW, Prima Games, Gamer Guides, Gamepur ; forme : Action 25935). Mortel pour un autre joueur `[R]` (CGW).

Dernier boss :

- Dégâts sur tous (Action 25950), gros coup sur le tank (25949), coup à partager (25946), cercle sur chacun (25948) `[V]` (les six). Environ la moitié des points de vie pour le premier `[R]` (Gamer Guides).
- Cabriole (*Prance*) : quatre bonds `[V]` (CGW, Thonky, Gamer Guides, Gamepur), cercles qui explosent dans l'ordre `[V]` (CGW, Icy Veins, Gamer Guides). Attendre dans le dernier, puis aller au premier `[V]` (CGW, Prima Games, Gamer Guides). Gamepur envoie vers le deuxième : non repris.
- Vitalisme (*Lifesbreath*) : bond au bord, ligne au milieu, puis papillons qui tirent devant eux ; se mettre derrière `[V]` (les six ; Icy Veins ne donne que la direction des tirs). Tournés deux par deux, rangée à traverser avant le tir `[R]` (CGW).
- Glas : disparaît quand les points de vie sont au maximum `[O]` (Status 1769) ; aussi CGW, Icy Veins. Gamer Guides dit que Guérison le retire : faux d'après Status 1769.
- Aile qui brille : moitié de la salle frappée de ce côté `[V]` (les six). Avec les papillons la deuxième fois `[V]` (CGW, Icy Veins, Thonky ; Prima Games). Les papillons tirent d'abord `[V]` (CGW, Thonky).

Consignes par rôle : les guides distinguent peu les rôles. « Soignez » et « protégez-vous » ne font qu'expliquer ce qu'ils disent des dégâts.

Limites :

- Pas de schéma pour les vagues de cercles du deuxième boss : aucune source n'en donne le tracé. Ni pour les trois cercles du premier boss.
- Ordre exact des attaques : peu documenté. La fiche écrit « pendant le combat » quand aucune source ne le donne.
- Schémas indicatifs `[?]` : nombre et places des nuages, nombre de canons, places des grands cercles et des trous, places et ordre des bonds, nombre et sens des papillons, côté de l'aile.
