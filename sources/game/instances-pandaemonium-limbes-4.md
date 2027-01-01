# Sources — fiche d'instance : dernier combat des Limbes du Pandæmonium

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Quatrième et dernier combat du premier palier du Pandæmonium, le raid à 8 joueurs d'Endwalker (niveau 90, patch 6.01 ; sadique, patch 6.05). Un seul adversaire ; la version sadique se joue en deux parties.

**`SPOILER`** : ce fichier nomme le combat, le boss, ses attaques et des quêtes de la série. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Asphodelos: The Fourth Circle | https://ffxiv.consolegameswiki.com/wiki/Asphodelos:_The_Fourth_Circle (`action=raw`) | 2027-01-01 | combat de 6.01 | Attaques du normal, butin |
| CGW — Asphodelos: The Fourth Circle (Savage) | https://ffxiv.consolegameswiki.com/wiki/Asphodelos:_The_Fourth_Circle_(Savage) (`action=raw`) | 2027-01-01 | 6.05, Écho de 20 % à jour | Déroulé des deux parties |
| CGW — Pandæmonium: Asphodelos, et (Savage) | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | à jour de 6.18 | Déblocage, jetons |
| Gamer Escape — FFXIV Endwalker Guide: Asphodelos: The Fourth Circle | https://gamerescape.com/2021/12/25/ffxiv-endwalker-guide-asphodelos-the-fourth-circle/ | 2027-01-01 | 2021-12-25 (6.01) | Normal, attaque par attaque, dans l'ordre |
| Icy Veins — The Fourth Circle Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/the-fourth-circle-normal-raid-guide | 2027-01-01 | 2021-12-22 (6.01) | Attaques et stratégie du normal |
| Gamer Guides — (P4N) | https://www.gamerguides.com/final-fantasy-xiv-endwalker/guide/pandaemonium-raid/boss-fights-normal/p4n-hesperos-asphodelos-fourth-circle | 2027-01-01 | 6.0x | Normal, par rôle |
| FF14予習室 — 辺獄編4 | https://ru-eka.com/archives/10349 | 2027-01-01 | 2022-04-16 (6.1) | Normal, en japonais : couleurs des colonnes |
| Kamigame — 辺獄編4層(ノーマル) | https://kamigame.jp/ff14/page/260488611642773607.html | 2027-01-01 | 6.0x, page figée | Normal, en japonais |
| ff14a.net — 辺獄編4 ノーマル | https://ff14a.net/raids-pandemonium-asphodelos-4 | 2027-01-01 | 6.01 | Normal, en japonais, liste d'attaques |
| The Balance — P4S, première et seconde partie | https://www.thebalanceffxiv.com/encounters/savage/pandaemonium/p4s-p1/ , `…/p4s-p2/` | 2027-01-01 | 6.05 | Stratégie complète du sadique |
| Game8 — 零式辺獄編4層前半, 後半 | https://game8.jp/ff14/421733 , https://game8.jp/ff14/422515 | 2027-01-01 | 6.05 | Sadique, en japonais, pas à pas |
| Arutora — 零式辺獄編4層前半, 後半 | https://arutora.com/23802 , https://arutora.com/23843 | 2027-01-01 | 2022-01 (6.05) | Sadique, en japonais, déroulé et explications |
| XIV JP Raids — P4S P1, P2 | https://xivjpraids.com/6.0_endwalker/savage_raids/p4s_1/ , `…/p4s_2/` | 2027-01-01 | 6.0x | Places et méthodes courantes |
| Materia Raiding — P4S | https://materiaraiding.com/archive/endwalker/savage/p4s | 2027-01-01 | 6.0x | Places, variantes de l'acte II |
| ffxiv_bossmod, modules P4NHesperos, P4S1Hesperos, P4S2Hesperos | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker | 2027-01-01 | 6.0x et suivants | Code d'un outil tiers, lu pour les formes, les positions et l'ordre des attaques |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/8766feb6d35/ , `…/ae08cc4d4bf/` | 2027-01-01 | 7.58 | Boss, conditions, butin en français |
| Lodestone — notes 6.01, 6.05, 6.1, 6.11, 6.18, 6.2, 6.21, 6.25, 6.3 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/…` : `bba3f0b1f5c8d2708d7a126957ad76fb30c4eb71` (6.01), `674bcc0a4da4caba1ded710a7af99389094d52a8` (6.05), `c73cd284013587066d8f9e697fab1db9f007372c` (6.1), `6a3e8bf216810babcbe07b2842488577ec22cb54` (6.11), `aa641701b181ebf66aaf3264896b65acdbd23850` (6.18), `6eee1ca8a733856669d901d95d2fa9db46a466e6` (6.2), `3740d2052d6f21aa5d3b8d4cc94795a082fca0f6` (6.21), `0210a35806ead4c80482b12a3edd9eb5e4db5bb0` (6.25), `764840557caa22a8f77550b480aa3c79b2e733d2` (6.3) | 2027-01-01 | 6.01 à 6.3 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, DawnContent, Map, Quest, Action, Status, BNpcName, Item, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/n5r4/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Notes officielles aussi parcourues, sans mention de ce palier : 6.08, 6.15, 6.28, 6.31, 6.35, 6.38, 6.4, 6.41. Les notes suivantes n'ont pas été relues ; l'état actuel est lu dans les données et sur la fiche du Lodestone, à jour de 7.58. Page du sadique d'Icy Veins : introuvable. Guides de Fanbyte : pages sans texte lisible.

## limbes4-notes

Notes officielles `[O]` :

- 6.01 : ajout du palier, niveau 90, niveau d'objet 565 ou plus. Les coffres donnent des jetons à échanger auprès de Mylenie, Labyrinthos (X:8.3 Y:27.6) ou de Djole, Radz-at-Han (X:10.3 Y:9.6) ; un jeton par combat et par semaine à la sortie. Ce combat donne en plus une Épée rouillée des Limbes (*Unsung Blade of Asphodelos*) par semaine, à échanger contre un Mini-mémoquartz allagois (*Discal Tomestone*), lui-même utile pour une arme.
- 6.05, sadique : niveau d'objet 580 ou plus pour ce combat, 120 minutes, outil de raid (*Raid Finder*) seulement ; il faut parler à Nemjiji, Labyrinthos (X:8.4 Y:27.4) après « Who Wards the Warders? ». Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet.
- 6.1 : la limite hebdomadaire du palier normal est supprimée, sauf pour l'Épée rouillée ; il en faut 4 au lieu de 7. L'écran met plus longtemps à s'assombrir après une défaite. Correction d'un défaut où des effets au sol disparaissaient quand les cases changeaient.
- 6.11 : avoir fini ce combat en sadique est demandé pour le raid fatal ajouté par ce patch.
- 6.18 : la limite de l'Épée rouillée est supprimée. Sadique : deux coffres toujours présents, plus de limite par semaine ni sur les coffres ni sur l'entrée, accès direct à n'importe quel combat du palier.
- 6.2 : les quatre combats sadiques passent dans l'outil de mission.
- 6.21 : l'Écho apparaît en sadique, à 10 %. 6.25 : 15 %. 6.3 : 20 % (PV, dégâts, soins), dès le début du combat, sans augmenter après une défaite. Les données actuelles le confirment (InstanceContentBuff 6, 20 au départ, 0 par défaite). Le normal n'a pas d'Écho (InstanceContentBuff 0).

État en 7.58 `[O]` : les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `HighEndDuty` est à faux. Le champ `ReqInstance` du sadique cite encore le premier combat sadique (30112) ; la fiche suit la note 6.18, qui donne l'accès direct. Aucune des notes lues ne retouche les mécaniques de ce combat.

## limbes4-noms

Missions `[O]` (ContentFinderCondition) : 800 « Les Limbes du Pandæmonium - Abîme » (*Asphodelos: The Fourth Circle*), niveau 90, IL 565, 90 minutes, dans la mission aléatoire des raids normaux ; 801, la même « (sadique) », IL 580, 120 minutes. 8 joueurs. Pas de Renforts : aucune ligne de DawnContent ne cite ces missions. Plafond d'équipement : `ItemLevelSync` à 0, mais le niveau 90 plafonne à 660 (ParamGrow).

Adversaire : « Vaincre Hespéros » (*Defeat Hesperos*, InstanceContentTextData 32500), le même dans les deux versions et les deux langues, et la fiche du Lodestone le nomme `[O]`. `SPOILER` : masqué, comme le titre.

Noms tus dans la fiche, parce qu'ils disent ce qu'est le boss ou laissent deviner l'histoire : « Gémellité du demi-dieu » (*Demigod Double*, 28280) ; les attaques « … d'hémithéos » (*Hemitheos's …*, 27149 à 27163) ; « Pieu dans le cœur » (*Heart Stake*, 27179) ; « La Tragédie des épines : acte I » à « acte IV », « acte final », « rappel » (*Akanthai*, 27148, 28340 à 28343, 27190), abrégées en « acte I » et ainsi de suite ; « Coup de cothurne » et « Piétinement de cothurne » (*Kothornos Kick*, *Kothornos Quake*), décrits. « Racle de sang », « Bélos enchanté » et « Chlamyde retournée » sont gardés : on doit les lire à l'écran, et ils ne racontent rien.

Déblocage du normal :

- La série commence par « “Tous les démons” » (*The Crystal from Beyond*, 70011), Nemjiji, Vieille Sharlayan X:9.6 Y:12.0, après « Arpenteur des finitudes » (70000, la dernière quête d'épopée de la 6.0) `[O]`, confirmé par CGW et Icy Veins `[V]`.
- Ensuite, chacune précédée de la précédente `[O]` : « Aux portes du pénitencier » (70012, mission 30111), « En eaux troubles » (70013, 30113), « Changement de décor » (70014, 30109), puis « L'ombre du grand geôlier » (*Who Wards the Warders?*, 70015, mission 30107, ce combat). `SPOILER` : ces quêtes, leurs PNJ (Thémis, Érichthonios) et leur lieu (parvis du Pandæmonium). CGW, Icy Veins, Gamer Escape et Kamigame nomment la même quête pour ce combat `[V]`.

Déblocage du sadique : aucune de ces quêtes ne porte la mission 30108 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Nemjiji, Labyrinthos, après « L'ombre du grand geôlier » (note 6.05, CGW, The Balance) `[V]`.

Carte `[O]` : n5r4/00, « Limbes du Pandæmonium - Abîme » (*The Sanguine Limbo*), SizeFactor 400, la seule carte de ce lieu dans la feuille Map, et celle des deux missions. Un carré clair centré, un peu plus grand que l'arène. ffxiv_bossmod : carré de 40 unités de côté en normal et dans la première partie du sadique, cercle de 20 unités de rayon dans la seconde, au même centre `[R]` ; CGW dit aussi que l'arène devient ronde et plus petite `[V]`.

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Éviscération élégante | Elegant Evisceration | 26649, 27144, 27216 | cercle, rayon 5 |
| Lever de rideau | Setting the Scene | 27083 | — |
| Pinax | Pinax | 27087 | — |
| Pinax de poison, de feu, d'eau, de foudre | Acid, Lava, Well, Levinstrike Pinax | 27092 à 27095 (sadique) ; 27196 à 27199 (normal) | case de 20 × 20 en sadique ; aucune zone en normal |
| Mèchanè de poison | Acid Mekhane | 27088, 27192 | cercle, rayon 5 |
| Mèchanè de feu | Lava Mekhane | 27089, 27193 | cercle, rayon 6 |
| Mèchanè d'eau | Well Mekhane | 27090, 27194 | toute la salle, recul |
| Mèchanè de foudre | Levinstrike Mekhane | 27091, 27195 | toute la salle |
| Racle de sang | Bloodrake | 27096, 27200 | toute la salle |
| Décollation | Decollation | 27145, 27147, 27217 | toute la salle |
| Embrochement infernal | Hell Skewer | 27215 | ligne, large de 6 |
| Bélos enchanté : rotation | Belone Coils | 27101 | cercles de rayon 4 |
| Bélos enchanté : explosion | Belone Bursts | 27097 | orbes |
| Bélos enchanté : persona, vengeance, élémentaire | Director's, Vengeful, Elemental Belone | 27110, 28194, 27122 | — (sadique) |
| Chlamyde d'éther, Chlamyde retournée | Aetheric, Inversive Chlamys | 27116, 27117 à 27121, 28437 | cercle, rayon 5 (sadique) |
| Périacte | Periaktoi | 27124 | les quatre cases (sadique) |
| Frappe mouvante, vers le nord, le sud, l'est, l'ouest | Northerly, Southerly, Easterly, Westerly Shift ; Shifting Strike | 27133 à 27142, 27210 à 27214, 28078 à 28082 | éventail depuis le bord, ou recul |
| Flux ardent | Searing Stream | 27181 | toute la salle |
| Haie d'épines | Wreath of Thorns | 27183 à 27186, 27188, 27189 | — |
| (explosion des épines) | Hemitheos's Fire IV | 27149 | cercle, rayon 20 |
| (tour des épines) | Hemitheos's Thunder III | 27150 | cercle, rayon 4 |
| Frappe introspective, Frappe visionnaire | Nearsight, Farsight | 27174 à 27176, 28123 | cercle, rayon 5 |
| Dessein noir | Dark Design | 27177, 27178 | cercle, rayon 6 |
| Impulsion ultime | Ultimate Impulse | 27180, 27191 | toute la salle |
| Impulsion fugace | Fleeting Impulse | 27164, 28344 | cercle, rayon 5 |
| Pointe infernale | Hell's Sting | 27166 à 27169 | éventails |
| (coup partagé entre tanks) | Demigod Double | 28280 | cercle, rayon 6 |
| (bond, secousse) | Kothornos Kick, Kothornos Quake | 27170 à 27173 | cercle, rayon 10 ; éventail |

Effets `[O]` (Status) : Marque de ruine III (*Thrice-come Ruin*, 2530), Rôle tragique (*Role Call*, 2802), Résistance tragique (*Miscast*, 2803), Malédiction des attaquants, des guérisseurs, des protecteurs (*Acting DPS, Healer, Tank*, 2925 à 2927), Épines d'éther (*Thornpricked*, 2804). Compétences de joueur : Portée de bras (*Arm's Length*), Stoïcisme (*Surecast*), Provocation (*Provoke*).

Butin (Lodestone) `[O]` : normal, 10 mémoquartz poétiques, des jetons « … rouillé(e)s des Limbes », la mascotte Nosferatu et le rouleau d'orchestrion « Hic Svnt Leones » ; sadique, 15 mémoquartz poétiques, un « Codex des Limbes - Tome 4 », des armes de niveau d'objet 605 et un coffre d'équipement pour le torse (600).

## limbes4-normal

CGW = Console Games Wiki, GE = Gamer Escape, IV = Icy Veins, GG = Gamer Guides, RU = FF14予習室, KG = Kamigame, BM = ffxiv_bossmod.

- Pointes mortelles au bord (CGW, GE, IV, RU) `[V]`. Éviscération, Décollation, Racle de sang (tous) `[V]`. Cercle de rayon 5 autour du tank : données.
- Première case : foudre ; la case n'est pas dangereuse, sauf la flaque du milieu (GE, IV, GG, RU) ; dégâts depuis le centre de la salle, aller au bord ou dans un coin (tous), partir avant la marque (GG, RU) `[V]`. L'absence de zone de case en normal est aussi dans les données.
- Deuxième case : eau, recul depuis le centre, rester près de lui ou annuler le recul (GE, IV, GG, CGW) ; 13 unités (BM) ; viser un coin (IV) ; Embrochement ensuite (GE, GG) `[V]`.
- Embrochement infernal : ligne vers un joueur au hasard (GE, IV, GG) `[V]`.
- Trois cases : foudre, eau, poison (GE, GG), ordre au hasard (GE, GG ; CGW annonce un ordre fixe : non retenu) ; la flaque qui jaillit montre la case qui agit (IV, GG, RU) ; couleurs bleu, blanc, vert, rouge (RU) `[R]` ; s'écarter pour le poison (CGW, GE, IV, GG) `[V]` ; deux cercles tuent (CGW) `[R]`. La phase est étiquetée R à cause des couleurs.
- Cercles à rôle barré : quatre, au moins un joueur chacun, mort si le rôle correspond (CGW, GE ; KG : gros dégâts et malus) ; bouclier bleu tank, croix verte soigneur, épée rouge DPS (IV) `[V]`. Un cercle manqué : un cumul de fragilité (CGW). Places exactes non trouvées : pas de schéma.
- Frappe mouvante : épée, sur les côtés ; cape, juste devant (CGW, GE, IV, GG, RU, KG) `[V]` ; éventail de 120°, recul de 23 unités (BM) ; trois de suite la première fois (GE ; GG : jusqu'à trois ; IV : deux fois deux).
- Orbes : huit, un par joueur, rôle barré de ce joueur, toucher celui d'un autre rôle (CGW, GE, IV, RU, KG) ; trois tuent, deux au plus (IV, GE, RU) `[V]` ; les orbes avancent vers leur joueur (RU ; BM pour le sadique) `[V]`. GG décrit un autre fonctionnement (amener son orbe à un joueur) : isolé, non retenu. Un groupe ordinaire a 4 orbes de DPS, que seuls tanks et soigneurs peuvent toucher : déduction.
- Quatre cases : feu, partage (CGW, GE, IV, GG) ; ligne après la première, cercles après la troisième (GE ; IV pour les cercles) `[V]` ; transcendance conseillée (GG) `[R]`.
- Suite : Frappe, Décollation, Racle, orbes, Frappe, Décollation, puis reprise à l'Éviscération et aux quatre cases (GE) ; répétition (IV, GG) `[V]`.

Schémas : le bord où va le boss, le sens de la ligne et les points sûrs sont des exemples. Foudre : le rayon de 20 unités du cercle rouge vient de BM ; la zone s'affaiblit avec la distance, elle n'a pas de bord net.

## limbes4-sadique-1

Première partie, début. BA = The Balance, G8 = Game8, AR = Arutora, JP = XIV JP Raids, MR = Materia Raiding.

- Équipes de quatre, places, moitiés (CGW, BA) ; passage à moins de 50 % (CGW, BA, AR, G8) avant 7 min 12 s (BA) ; reprise à la seconde partie après une défaite, perdue si l'on quitte (CGW) `[V]` pour l'essentiel, `[R]` pour la reprise.
- Deux Racles : première liaison, pas de lignes ; seconde, pas de malédiction (CGW, BA, AR, G8) `[V]`.
- Persona : quatre malédictions, deux par moitié (AR, G8) ; transmission par contact, résistance ensuite (CGW, AR, G8, données) ; méthode dite « YPP », tanks et soigneurs au nord, DPS au sud (AR, G8, JP, MR) `[V]`.
- Chlamyde retournée : lignes interceptées entre le boss et le groupe serré, puis écartement (CGW, BA, AR, G8) `[V]`.
- Éviscération : deux coups, invulnérabilité ou échange (CGW, BA, AR, G8) ; trois fois (G8, AR, BM) `[V]`.
- Cases : foudre ou eau, puis feu ou poison (CGW, BA, AR, G8, BM) ; ne pas être sur la case qui agit, dégâts et malus (CGW, AR ; G8 : mort) ; feu sur les deux soigneurs, sans marque (CGW, BA, AR, G8) `[V]`.
- Troisième case pendant l'incantation de Frappe mouvante, puis quatrième (BA, AR, G8, BM) ; épée ou cape qui brille (CGW, BA, AR, G8) ; un seul sort contre le recul peut couvrir la vague et la cape (G8) `[V]`, `[R]` pour ce dernier point.

Schéma des cases : les deux cases allumées sont un exemple ; leur disposition change d'un combat à l'autre. Les pas de sûreté au sud tiennent compte des cercles de feu de 6 unités.

## limbes4-sadique-2

Première partie, fin.

- Racle relié à trois cases, la quatrième est le refuge (CGW, BA, AR, G8) ; l'élément compte, car les cases sont posées de nouveau ensuite (CGW, AR) `[V]`.
- Vengeance : malédiction d'un autre rôle (CGW, BA, AR, données) ; un seul orbe du bon rôle l'efface (G8, AR ; BA en demande deux : écarté) ; orbe relié au plus proche, dont il prend le rôle (BA, AR) ; deux joueurs par orbe, le troisième tue (CGW, AR, G8) ; orbe d'en face, puis le suivant en sens horaire (BA, G8, JP) `[V]`. D'autres placements existent (MR, JP) : la fiche dit « méthode courante ».
- Périacte : trois cases mortelles, la quatrième fait mal (CGW, BA, G8) `[V]`.
- Tours : deux séries ; les premières avec des lignes pour la moitié barrée (CGW, BA, G8) ; premières tours, pas de lignes ensuite ; secondes tours, pas de malédiction (CGW, BA, G8) `[V]`.
- Fin : cases et Frappe, puis trois Décollations, la première dès la dernière case (BA, AR, BM), la quatrième mortelle (CGW, BA, AR, G8) `[V]`.

## limbes4-sadique-3

Seconde partie, début.

- Épines : zones montrées, épines, puis liens qui donnent l'ordre (CGW, BA, AR, G8) ; un lien change de couleur environ deux secondes avant de céder (CGW, AR) `[V]`.
- Acte I : deux côtés, huit tours, deux autres côtés (CGW, BA, AR, G8, BM) `[V]` ; tour vide, mort du groupe (AR) `[R]`. Explosions de rayon 20 à 18 unités du centre, tours à 4,95 et 11,3 unités sur chaque axe (BM).
- Introspective et visionnaire (CGW, BA, AR, G8) `[V]`. Après l'acte I, l'acte III et l'acte final (AR, BM) `[V]`.
- Acte II : coup à partager entre tanks ou invulnérabilité (les quatre) ; marques (les quatre) ; sur le tank du lien violet, rien ne s'affiche selon G8 et BM ; The Balance dit « violet ou rien ». Groupes de trois pour le rouge (AR, G8 ; BA : chaque coup partagé avec deux autres). Places (G8, AR, JP) : violet, tank au nord-ouest, soigneur au sud-est ; premier temps, tank rouge et verts au nord ou à l'ouest, soigneur rouge et DPS rouges au sud ou à l'est ; second temps, sens horaire pour tous sauf le tank rouge, DPS rouges un de chaque côté `[V]`. BA et MR proposent d'autres répartitions : la fiche dit « méthode courante ».
- Acte III : côté relié d'abord, bond sur le plus éloigné, trois éventails sur les plus proches, recul du centre, puis l'inverse (les quatre, BM) ; celui qui a pris le bond ne doit pas prendre d'éventail (BA, AR) `[V]`. Sort contre le recul : au bond (AR), ou dans les tours et aux éventails (BA) ; la fiche retient les éventails, parce que l'effet dure 6 secondes et que la vague finit 6,7 secondes après le bond (BM). Le boss atterrit sur sa cible (BM) ; les joueurs des premières tours partent après le bond (BA, AR) ; au second tour, le bond précède les tours de 0,6 seconde (BM), il faut déjà y être (AR) `[V]`. Second tour : trois méthodes (BA, AR, G8, JP), laissées au groupe.
- Coup et saignement sur les deux premiers de la liste de cibles (les quatre) `[V]`, 15 secondes, non retirable (BA) `[R]`.

Schémas : positions des explosions et des tours dans BM ; places des joueurs indicatives `[?]`. Acte II, côtés sûrs : calculés avec ces positions, à plus de 20 unités des deux explosions. Le centre de chaque tour est à 19,8 unités de l'explosion voisine, de rayon 20 : il faut en prendre le bord opposé (G8, BA). Acte III : largeur des éventails non confirmée, donc pas dessinée.

## limbes4-sadique-4

Seconde partie, fin.

- Acte IV : bleu relié à une tour, violet à une explosion ; bleu, en face plus un cran horaire ; violet, un cran horaire (CGW, BA, AR, G8, JP, MR) ; départ après le second Flux ardent (CGW, BA, AR, G8) `[V]`. Tours aux côtés ou aux coins, au hasard (AR, G8).
- Violets : regroupement au sud-ouest, nord ou nord-est d'abord, sens horaire (AR, G8, JP, MR ; BA : départ au sud) ; fragilité de deux secondes (AR, G8) ; fini avant Impulsion ultime, fragilité tombée (CGW, BA, AR, G8) `[V]`.
- Acte final : liens à garder, huit coups numérotés, tours reliées une par une en sens horaire depuis un côté (CGW, BA, AR, G8) `[V]`. Puis Frappe introspective ou visionnaire, Flux ardent, et de nouveau le coup à partager entre tanks (CGW, BA, AR, BM) `[V]`. Les deux épines de plus sont à deux coins opposés (BA, AR, G8).
- Rappel : 12, 22, 32, 42 s (CGW, BA, BM) ou 13, 23, 33, 43 s (AR, G8, JP) : la fiche dit « environ ». DPS à 11 s, tanks et soigneurs à 6 s (AR, G8, JP ; MR donne aussi l'inverse) ; deux passages (les quatre) `[V]`.
- Pointe infernale : huit parts visibles, puis les intervalles sans marque (CGW, BA, AR, G8, BM) ; malus de dégâts (CGW, BA, AR) ; quatre fois (AR, BM) `[V]`. Parts de 30° (BM).
- Limite : seconde Impulsion ultime lente, 8 min 25 s (BA ; AR : 8 min 23 s) `[V]`.

Schémas : départs et orientations donnés en exemple.
