# Sources — fiche d'instance : donjon de niveau 90 du patch 6.1

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Donjon de l'épopée, ajouté par la mise à jour 6.1 (Endwalker) `[O]`, sortie en avril 2022 `[R]`. Une seule version. Les notes officielles françaises de 6.11 à 7.58 listées sur la page du journal des mises à jour ont été fouillées (nom du donjon, « Ambujam », « Kapikulu », « char cuirassé ») : elles ne citent que le plafond d'équipement et les missions aléatoires (6.2, 6.3), ainsi que des objets de décor et la description d'une mascotte. Aucun changement de combat signalé : absence de mention, pas une confirmation.

**SPOILER** : la section « donjon-90-61-noms-spoiler » contient le nom du donjon, de sa quête et de ses lieux. Ce fichier ne raconte ni l'intrigue ni les scènes. Les répliques reproduites par le Console Games Wiki racontent l'histoire : rien n'en est repris.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2027-01-01 | 6.1 | Officiel : ajout du donjon, conditions, Renforts, Adjuration ; le nom du donjon et la quête sont masqués (« ??? ») |
| Lodestone FR — notes de la mise à jour 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2027-01-01 | 6.2 | Officiel : plafond d'équipement fixé à 600 ; le nom est donné en clair |
| Lodestone FR — notes de la mise à jour 6.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/effe38bb429b553455582b9091a34d22bce2af9a/ | 2027-01-01 | 6.3 | Officiel : passe de « expert » à « donjons nv 90 » |
| Lodestone FR — notes de la mise à jour 7.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/dfacdc73285bfbeca1d9abf632440e46d1c9a99d/ | 2027-01-01 | 7.0 | Officiel : mission aléatoire « donjons avancés » |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : effet « Volonté inébranlable » avec les Renforts et l'Adjuration |
| Lodestone FR — autres notes de 6.11 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 6.11 à 7.58 | Officiel : rien sur les combats |
| Lodestone FR — page de la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/d56ff366a07/ | 2027-01-01 | actuel | Officiel : nomme les boss, équipement de niveau d'objet 575, mémoquartz poétiques |
| CGW — la mission et les trois boss | https://ffxiv.consolegameswiki.com/wiki/Alzadaal%27s_Legacy_(Duty) (`action=raw`), `…/Ambujam`, `…/Armored_Chariot`, `…/Kapikulu` | 2027-01-01 | 6.1 (infobox), non daté | Objectifs, attaques, coffres |
| Gamer Escape — FFXIV Endwalker Guide | https://gamerescape.com/2022/04/14/ffxiv-endwalker-guide-alzadaals-legacy/ | 2027-01-01 | 14 avril 2022 (6.1) | Ennemis, attaques dans l'ordre |
| Thonky — Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/alzadaals-legacy | 2027-01-01 | non daté | Attaques des trois boss |
| TheGamer — Dungeon Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-endwalker-alzadaals-legacy-dungeon-guide-walkthrough/ | 2027-01-01 | 13 avril 2022 (6.1) | Ennemis, attaques |
| Icy Veins — Full Dungeon Guide | https://www.icy-veins.com/ffxiv/alzadaals-legacy-full-dungeon-guide | 2027-01-01 | 12 août 2022 (6.1) | Attaques ; inverse deux attaques du dernier boss (voir plus bas) |
| Game8 — アルザダール海底遺跡群の攻略方法 | https://game8.jp/ff14/449322 | 2027-01-01 | 20 novembre 2025 | En japonais : attaques, conseils de placement |
| Game Ranbu — アルザダール海底遺跡群の攻略 | https://gameranbu.jp/ff14/a372b6ee3de19a0be7a6 | 2027-01-01 | 11 mai 2022 (6.1) | En japonais : plus court |
| BossMod Reborn — module D09AlzadaalsLegacy | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Endwalker/Dungeon/D09AlzadaalsLegacy | 2027-01-01 | branche principale | Code d'un outil tiers, lu pour les seules mesures : tailles de salle, emplacements |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, Quest, BNpcName, Action, Status, ParamGrow, Map, MapMarker (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | version de données a6763f1ad063eb10 | Mission, objectifs, noms français, forme et durée des attaques, repères des cartes |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/m5d4/01 (à `/03`) | 2027-01-01 | même version | Plan des trois parties |

Non lus : Twinfinite et Fanbyte (accès refusé), Guidestrats (page disparue), la vidéo liée par CGW. Écarté : TechBriefly (14 avril 2022), qui dit que les mains à deux points tirent en premier, contre Gamer Escape et Thonky. Aucun guide écrit en français trouvé. Indépendance : les guides retenus sont rédigés séparément et ne donnent pas les mêmes détails ; leur accord vaut recoupement.

## donjon-90-61-noms-spoiler

**SPOILER.** Noms officiels lus dans XIVAPI v2 `[O]`. « Non repris » : absent de la fiche.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Alzadaal's Legacy `SPOILER` | Le legs d'Alzadaal `SPOILER` | ContentFinderCondition 844 ; masqué sur le site |
| Alzadaal's Legacy (quête) `SPOILER` | Le legs d'Alzadaal `SPOILER` | Quest 70065 (PNJ : Y'shtola, Thavnair) ; non repris |
| The Bhaflau Remnants | Ruines de Bhaflau | repère de la carte m5d4/01 ; non repris |
| The Arrapago Remnants | Ruines d'Arrapago | repère de la carte m5d4/02 ; non repris |
| The Zhayolm Remnants | Ruines de Zhayolm | repère de la carte m5d4/03 ; non repris |
| Undersea Entrance | Hall dévasté | repère de la carte m5d4/01 ; non repris |
| The Threshold of Bounty | Chambre de l'Abondance | repère de la carte m5d4/02 ; non repris |
| Weaver's Warding | Chambre scellée du tisserand | repère de la carte m5d4/03 ; non repris |
| Alzadaal's rampart | rempart d'Alzadaal | BNpcName 11227 ; la fiche dit « rempart » |
| Alzadaal's qutrub, Alzadaal's mimic | qutrub, mimic d'Alzadaal | BNpcName 11218, 11237 ; la fiche dit « des ennemis », « des coffres piégés » |

Choix du titre : les notes officielles 6.1 cachent le nom du donjon, puis la 6.2 le donne. Ce qu'il dévoile est mince ; il est masqué par prudence.

## donjon-90-61-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Ambujam | Ambujam | BNpcName 11241 |
| scarlet tentacle, cyan tentacle | tentacule pourpre, tentacule turquoise | BNpcName 11242, 11243 |
| Armored Chariot | char cuirassé | BNpcName 11239 |
| armored drudge | esclave cuirassé | BNpcName 11240 ; la fiche dit « main mécanique », d'après le nom de l'attaque (CGW : « Death Claw ») |
| Kapikulu | Kapikulu | BNpcName 11238 |
| Big Wave | Lame de fond | Action 28512 |
| Tentacle Dig | Tentacule enfoui | Action 28501, 28505 |
| Toxin Shower, Corrosive Venom | Vénénochorie, Acidochorie | Action 28508, 29158 |
| Toxic Fountain | Jet toxique (incantation), Jet empoisonné (cercles) | Action 29466, 29467 |
| Corrosive Fountain | Jet d'acide | Action 29556 |
| Articulated Bits | Main autonome | Action 28441 |
| Assault Cannon | Canon d'assaut | Action 28442 à 28445 |
| Cannon Reflection | Canon à réfraction | Action 28455 |
| Diffusion Ray | Rayon diffuseur | Action 28446 |
| Graviton Cannon | Canon gravitationnel | Action 29555 |
| Rail Cannon | Canon électrique | Action 28447 |
| Billowing Bolts | Diffraction textile | Action 28528 |
| Spin Out | Toupie mortelle | Action 28515 |
| Basting Blade | Lame rayonnante | Action 28520 |
| Crewel Slice | Lame dansante | Action 28530 |
| Wild Weave | Étoffes virevoltantes | Action 28521 |
| Power Serge | Étoffes chargées | Action 28522 |
| Mana Explosion | Explosion de mana | Action 28523 |
| Magnitude Opus | Craquement terrestre | Action 28527 |
| Rotary Gale | Bourrasque tranchante | Action 28525 |
| Spinning, Dizzy | Tournis, Vertigo | Status 2973, 2974 |

## donjon-90-61-normal

Fiche technique :

- Niveau 90, niveau d'objet minimum 560, 1 à 4 joueurs, 90 minutes `[O]` (notes 6.1, ContentFinderCondition 844).
- Plafond d'équipement : 600, fixé par la mise à jour 6.2 `[O]` (notes 6.2, `ItemLevelSync`).
- Renforts et Adjuration `[O]` (notes 6.1 ; DawnContent 19). Depuis 7.4, en Renforts ou en Adjuration, un joueur mis K.O. par un boss reçoit à l'essai suivant « Volonté inébranlable », un degré par K.O. (5 au plus), chaque degré évitant un K.O. `[O]`.
- Mission aléatoire : « expert » en 6.1 et 6.2, « donjons nv 90 » en 6.3 `[O]` ; aujourd'hui « donjons avancés » (`HighLevelRoulette`), issue de la fusion faite en 7.0 `[O]`.
- Déblocage : quête d'épopée 70065, niveau 90, pendant les quêtes de la 6.1 `[V]` (données du jeu, Gamer Escape, Icy Veins, TheGamer, Game8). La fiche ne la nomme pas.
- Butin : équipement de niveau d'objet 575 `[O]` (Lodestone).

Objectifs français du jeu `[O]` (InstanceContentTextData 32800 à 32805) : « Atteindre » puis « Franchir » le hall dévasté, puis la chambre de l'Abondance, « Atteindre la chambre scellée du tisserand », « Vaincre Kapikulu ». Les objectifs anglais donnent d'autres noms aux lieux, mais le même ordre et le même boss. Les deux premiers boss n'y sont pas nommés ; la page officielle du Lodestone les nomme (Ambujam, Char cuirassé).

Trajet :

- Trois cartes `[O]` : m5d4/01 à 03, sans embranchement. Le tracé de la fiche est posé à l'œil sur la deuxième ; son point de départ, la salle du bas, est supposé `[?]`, d'après le sens des objectifs et le repère de la partie suivante en haut. Le tracé franchit un vide de la carte juste avant le boss.
- Salles `[O]` : nommées par les objectifs, placées d'après les repères des cartes. Centres et tailles mesurés sur les cartes et confirmés par BossMod `[V]` : rayon ou demi-côté d'environ 19,5 unités ; 19,5 sur 24,5 pour la dernière.
- Première partie : des ennemis sautent des fourrés avec un cercle au sol `[V]` (Gamer Escape, Thonky, TheGamer, Icy Veins).
- Deuxième partie : les remparts appellent des renforts par vagues ; les abattre d'abord `[V]` (Gamer Escape, Thonky, TheGamer, Icy Veins, Game8). Abattu assez vite, les dernières vagues ne viennent pas `[V]` (Gamer Escape, Game8).
- Troisième partie : des coffres-monstres surgissent sur le chemin `[V]` (Icy Veins, Gamer Escape).
- Les renforts posent des zones au sol `[R]` (Gamer Escape).

Ambujam :

- Lame de fond : dégâts de groupe `[V]` (tous sauf Game Ranbu) et perte de PV `[V]` (CGW, Gamer Escape, Thonky, TheGamer, Icy Veins) ; non retirable `[V]` (Gamer Escape, Thonky, TheGamer) ; 12 secondes `[R]` (Gamer Escape).
- Tentacule enfoui : un tentacule, puis deux `[V]` (Gamer Escape, Thonky, Game8, Game Ranbu, CGW) ; les remous montrent le trajet `[V]` ; grand cercle au point d'arrêt (rayon 21, incantation de 2,5 s, Action 28508 et 29158), à fuir avant qu'il paraisse `[V]` (Thonky, Game8).
- CGW explique comment prévoir la place sûre dès le départ des remous, et Gamer Escape donne un autre repère : trop complexe pour la fiche, omis. Points d'arrêt du schéma : d'après BossMod (le premier en diagonale, à environ 10 unités du centre, le second à 15 unités sur un axe) `[R]` ; la combinaison montrée est un exemple.
- Jet toxique : trois groupes de cercles (rayon 8), qui explosent dans l'ordre d'apparition `[V]` (Gamer Escape, TheGamer, CGW, Icy Veins, Game8, Game Ranbu ; Thonky n'en compte que deux). Attendre sur le dernier groupe, aller sur le premier `[V]` (Game8, Game Ranbu). Quatre, six puis deux cercles `[R]` (Gamer Escape). Certains repoussent : CGW et Icy Veins `[V]`, le Jet d'acide seul d'après BossMod `[R]`.
- Ordre : un tentacule, deux tentacules, cercles `[V]` (Gamer Escape, Thonky) ; ensuite, cercles, coup de groupe, deux tentacules, coup de groupe, en boucle `[R]` (Gamer Escape).

Char cuirassé :

- Main autonome, première forme : foudre sous le boss (rayon 6), quatre mains dans les coins, marquées d'un ou deux points, tirs renvoyés qui couvrent un quart de salle chacun (cône de 90°, Action 28455) `[V]` (Gamer Escape, CGW, Thonky, TheGamer). Les mains à un point d'abord, en diagonale `[V]` (Gamer Escape, Thonky). Attendre près d'un « 2 », puis aller où le premier tir est tombé `[V]` (Thonky, Game8). Le tir dure : attendre la fin `[V]` (CGW, Gamer Escape).
- Seconde forme : deux mains en coin et deux paires sur les bords, toutes ensemble `[V]` (Gamer Escape, CGW, Thonky, Icy Veins). Bande étroite sûre à côté de la paire, dans un quart sans main de coin `[V]` (Gamer Escape, CGW ; Game8 : entre la main tournée vers le boss et la paire). Rayons larges de 8 (Action 28444). Le bord d'où tirent les paires et la place exacte de la bande ne viennent d'aucune source : le schéma est déduit `[?]`.
- Les deux formes alternent `[V]` (CGW, Gamer Escape).
- Canon gravitationnel : un cercle par joueur (rayon 6), sans incantation affichée `[V]` (Gamer Escape, Game8), pendant la première forme à partir de sa deuxième fois `[V]` (Gamer Escape, CGW : une Main autonome sur deux depuis la troisième). Éviter d'abord les rayons `[R]` (Game8).
- Rayon diffuseur : dégâts de groupe ; Canon électrique : gros coup sur le tank `[V]` (tous sauf Game Ranbu).

Kapikulu :

- Diffraction textile : dégâts de groupe `[V]`. Pointes au bord dès le début `[V]` (CGW, Thonky, TheGamer, Game8) ; largeur de la bande d'après BossMod (environ 5 unités) `[R]`.
- Toupie mortelle : carrés de pointes, attraction, déplacement forcé, direction modifiable lentement `[V]` (CGW, Gamer Escape, Thonky, TheGamer, Icy Veins, Game8). Main au-dessus de la tête `[V]` (CGW, Thonky, Icy Veins, Game8). Dix secondes, puis deux secondes sans pouvoir bouger `[R]` (CGW). Carrés de 6 unités de côté (Action 28519) ; leur place et le chemin du schéma sont des exemples `[?]`.
- Lame rayonnante : pendant la toupie à partir de la deuxième fois, un coup d'un tiers de la largeur (15 unités, Action 28520) `[V]` (Gamer Escape, Icy Veins), deux fois de suite `[V]` (CGW, Gamer Escape). D'abord le milieu, ensuite un côté ; longer un côté puis revenir au milieu `[V]` (CGW, Gamer Escape). Le boss bondit au bord opposé `[R]` (CGW ; Thonky : « au bord »).
- Lame dansante : gros coup sur le tank `[V]` (les six).
- Étoffes virevoltantes, puis Étoffes chargées : toutes les étoffes de la couleur du lien explosent (rayon 15, Action 28523) `[V]`, celle du lien comprise `[V]` (Gamer Escape, Thonky ; CGW dit « les autres ») ; aller sous une étoffe de l'autre couleur `[V]` (Thonky, Game8, Game Ranbu). Six étoffes sur deux colonnes, couleurs en quinconce : d'après BossMod `[R]`.
- Bourrasque tranchante : un cercle par joueur (rayon 5) ; Craquement terrestre : à partager (rayon 6) `[V]` (CGW, Gamer Escape, TheGamer ; Thonky pour la première). Icy Veins inverse les deux : écarté. L'une ou l'autre après chaque série d'étoffes `[R]` (Gamer Escape). Le schéma montre la première.
- Ordre des attaques `[R]` (Gamer Escape) : coup de groupe, toupie, tank, coup de groupe, étoffes, écart ou partage, toupie avec lames, tank, coup de groupe, étoffes, écart ou partage.

Places des joueurs dans les schémas : indicatives `[?]`.
