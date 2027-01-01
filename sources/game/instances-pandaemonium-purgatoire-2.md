# Sources — fiche d'instance : deuxième combat du Purgatoire du Pandæmonium

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Deuxième des quatre combats du deuxième palier du Pandæmonium, le raid à 8 joueurs d'Endwalker (niveau 90, patch 6.2). Un seul adversaire, dans une arène carrée de seize cases.

**`SPOILER`** : ce fichier nomme le combat, le boss et des quêtes de la série. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Abyssos: The Sixth Circle | https://ffxiv.consolegameswiki.com/wiki/Abyssos:_The_Sixth_Circle (`action=raw`) | 2027-01-01 | combat de 6.2 | Attaques et stratégie du normal |
| CGW — Abyssos: The Sixth Circle (Savage) | https://ffxiv.consolegameswiki.com/wiki/Abyssos:_The_Sixth_Circle_(Savage) (`action=raw`) | 2027-01-01 | 6.2, Écho de 20 % à jour | Déroulé complet du sadique |
| CGW — Pandæmonium: Abyssos, Pandæmonium: Abyssos (Savage) | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | à jour de 6.38 | Déblocage, limites de butin |
| Gamer Escape — FFXIV Endwalker Guide: Abyssos: The Sixth Circle | https://gamerescape.com/2022/08/25/ffxiv-endwalker-guide-abyssos-the-sixth-circle/ | 2027-01-01 | 2022-08-25 (6.2) | Ordre complet des attaques du normal |
| Game8 — パンデモニウム煉獄編2層（ノーマル） | https://game8.jp/ff14/477779 | 2027-01-01 | 6.2 | Normal, en japonais |
| Game8 — パンデモニウム零式煉獄編2層 | https://game8.jp/ff14/479307 | 2027-01-01 | 6.2 | Sadique, en japonais, d'après une vidéo de « Nukemaru » |
| Imasara FF14 — 万魔殿パンデモニウム：煉獄編2 | https://nowff14.blogspot.com/2022/08/Pandemonium-Abyssos-2.html | 2027-01-01 | 2022-08-27, revu 2023-03-06 | Normal, avec schémas des cases et des orbes |
| FF14 Yoshūshitsu — 万魔殿パンデモニウム：煉獄編2 | https://ru-eka.com/archives/10790 | 2027-01-01 | 2022-09-14 (6.2) | Normal : échange des cases, rotation, combinaisons |
| Kamigame — 煉獄編2層（ノーマル） | https://kamigame.jp/ff14/page/257579652137131943.html | 2027-01-01 | 6.2, page arrêtée | Normal |
| ff14a.net — 煉獄編2 ノーマル | https://ff14a.net/raids-pandemonium-abyssos-2 | 2027-01-01 | 6.2 | Normal, résumé |
| Gfinity — FFXIV P6 boss guide (Josh Brown) | https://www.gfinityesports.com/article/ffxiv-p6-boss-guide | 2027-01-01 | 2022-08-27 (6.2) | Normal, résumé |
| Arutora — パンデモニウム零式煉獄編2層攻略 | https://arutora.com/24658 | 2027-01-01 | septembre 2022 (6.2) | Sadique, le plus détaillé, avec schémas |
| Blog du Lodestone — Takke Alexander, chronologie du sadique | https://na.finalfantasyxiv.com/lodestone/character/20369220/blog/5090813/ | 2027-01-01 | 6.2 | Ordre des attaques, d'après « Inumaru » |
| Blog du Lodestone — Pon Daikon, schémas et macros du sadique | https://na.finalfantasyxiv.com/lodestone/character/30439801/blog/5089537/ | 2027-01-01 | 2022-09-03 (6.2) | Numéros, première Cachexie |
| wimn-ff14 — notes sur le sadique | http://wimn-ff14.blogspot.com/2022/09/2-ff14.html | 2027-01-01 | 2022-09-12 (6.2) | Ordre des explosions et des coups |
| XIV JP Raids, Materia Raiding, Aether PF Strats, SaltedXIV — P6S | https://xivjpraids.com/6.0_endwalker/savage_raids/p6s/ , https://materiaraiding.com/archive/endwalker/savage/p6s , https://www.thepfstrat.com/p6s , https://saltedxiv.com/encounters/p6s | 2027-01-01 | 6.2 | Placements courants ; limite de temps (SaltedXIV) |
| ffxiv_bossmod, modules P6NHegemone et P6SHegemone | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker | 2027-01-01 | 6.2 et suivants | Code d'un outil tiers, lu pour les formes, la grille, la taille de l'arène et l'ordre des attaques |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/96af4bd34f2/ , `…/8c58de9229d/` | 2027-01-01 | 7.58 | Boss, conditions, butin en français |
| Lodestone — notes 6.2, 6.3, 6.38, 6.4, 6.41, 6.45, 6.5 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/6eee1ca8a733856669d901d95d2fa9db46a466e6` (6.2), `…/764840557caa22a8f77550b480aa3c79b2e733d2` (6.3), `…/99372e256a66b3103f633b1951efb38c9a050aab` (6.38), `…/7533e7a9b6b72d8e5aad3c1e7c4247967b3ee196` (6.4), `…/6f516e5324d82e5781fcdf0c4d5c29497c2f477c` (6.41), `…/2a6c65f39b5b16b58bd4f0d9b1edaa8c0b7ec4f3` (6.45), `…/e17ce5b98068f6972379cef5adbc6c4b664f9780` (6.5) | 2027-01-01 | 6.2 à 6.5 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, DawnContent, Map, PlaceName, Quest, Action, Status, BNpcName, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/n5r6/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Icy Veins a deux guides de ce combat, mais le site a refusé la lecture (erreur 403) : ils n'ont pas servi. Eorzean Tavern (sadique) a été lu et écarté, parce qu'il reprend le CGW sans rien ajouter.

Notes officielles aussi parcourues, sans rien sur ce combat : 6.21 et 6.25 (autres combats du palier), 6.28, 6.31, 6.35, 6.48, 6.51, 6.55, 6.57, 6.58, 7.0. Les notes 7.01 à 7.58 n'ont pas été relues ; l'état actuel est lu dans les données et sur les fiches du Lodestone, à jour de 7.58.

## purgatoire2-notes

Notes officielles `[O]` :

- 6.2 : ajout du palier, niveau 90, niveau d'objet 585 ou plus, 8 joueurs, 90 minutes, inscription seul possible par l'outil de mission. Première quête « An Unwelcome Visitor », Labyrinthos (X:8.6 Y:27.5), après « Who Wards the Warders? ». Les coffres donnent des jetons à échanger auprès de Mylenie, Labyrinthos (X:8.3 Y:27.6) ou de Djole, Radz-at-Han (X:10.3 Y:9.6) ; un jeton par combat et par semaine à la sortie.
- 6.2, sadique (ouvert le 2022-08-30) : niveau d'objet 605 ou plus ; outil de raid (*Raid Finder*) seulement ; pas deux fois le même job ; il faut parler à Nemjiji, Labyrinthos (X:8.4 Y:27.4), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet.
- 6.3 : la limite hebdomadaire sur les récompenses du palier normal est supprimée, sauf pour la récompense de fin du quatrième combat (levée en 6.38).
- 6.38, sadique : plus de limite par semaine, ni sur les coffres ni sur l'entrée ; deux coffres à chaque fois ; accès direct à n'importe quel combat du palier.
- 6.4 : les quatre combats sadiques passent de l'outil de raid à l'outil de mission (*Duty Finder*).
- Écho du sadique : 10 % en 6.41, 15 % en 6.45, 20 % en 6.5 (PV, dégâts, soins), dès l'entrée, sans augmenter après une défaite. Les données actuelles le confirment (InstanceContentBuff 6, 20 au départ, 0 par défaite), et la fiche du Lodestone indique l'Écho « utilisé par défaut ». Le normal n'a pas d'Écho (InstanceContentBuff 0).

État en 7.58 `[O]` : les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `HighEndDuty` est à faux, `WeekRestriction` à 0. Aucune des notes lues ne retouche les mécaniques de ce combat.

## purgatoire2-noms

Missions `[O]` (ContentFinderCondition) : 880 « Le Purgatoire du Pandæmonium - Croisements » (*Abyssos: The Sixth Circle*), niveau 90, IL 585, dans la mission aléatoire des raids normaux ; 881, la même « (sadique) », IL 605. 8 joueurs, 90 minutes. Pas de Renforts : aucune ligne de DawnContent ne cite la mission 880. Plafond d'équipement : `ItemLevelSync` à 0, mais le niveau 90 plafonne à 660 (ParamGrow, `ItemLevelSync`).

Adversaire : « Vaincre Hégémone » (*Defeat Hegemone*, InstanceContentTextData 34700), le même dans les deux versions, et la fiche du Lodestone le nomme aussi `[O]`. `SPOILER` par prudence : la description officielle de la mission dit qui est le boss, ce qui lui est arrivé et pourquoi on l'affronte, et la note de la base sur les raids récents dit que les noms de ces combats révèlent l'intrigue.

Ce que la fiche tait ou masque :

- le titre de la mission et le nom du boss, masqués par les champs prévus ;
- « Giga Ténèbres d'hémithéos » (*Hemitheos's Dark IV*), l'attaque sur tout le groupe, et le lancer final du même nom : le mot dit ce qu'est le boss ;
- toutes les quêtes du palier, leurs PNJ et le lieu où on les prend.

Déblocage du normal :

- La série commence par « “Tous les démons” » (*The Crystal from Beyond*, 70011), Nemjiji, Vieille Sharlayan, après « Arpenteur des finitudes » (70000) : voir `sources/game/instances-pandaemonium-paradis-1.md#paradis1-noms` `[V]`.
- « L'ombre du grand geôlier » (*Who Wards the Warders?*, `SPOILER`), dernière quête du premier palier, précède « Retour à la case prison » (*An Unwelcome Visitor*, 70171, `SPOILER`), Claudien, Labyrinthos `[O]`, confirmé par CGW `[V]`.
- « Duplicité paternelle » (*Masks of the Father*, 70172, `SPOILER`) ouvre le premier combat du palier (INSTANCEDUNGEON0 = 30116) `[O]`.
- « Médiation père-fils » (*A Keyward's Gaol*, 70173, `SPOILER`), niveau 90, Érichthonios, « Limbes du Pandæmonium - Parvis » : ouvre ce combat (INSTANCEDUNGEON0 = 30120) `[O]`, confirmé par CGW, Gamer Escape et FF14 Yoshūshitsu (X:21.4 Y:18.9) `[V]`. Nom, PNJ et lieu dévoilent l'histoire : la fiche ne cite pas la quête, et n'a donc pas d'étape `{quete}`.

Déblocage du sadique : aucune des quêtes du palier (70171 à 70176) ne porte la mission 30121 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Nemjiji, Labyrinthos `[O]`, après « D'Héphaïstos à Lahabrea » (*Truth Imperfect*, 70176, `SPOILER`), la quête qui suit le quatrième combat normal (CGW) `[R]`. La note officielle masque le nom de la quête.

Carte `[O]` : n5r6/00, « Bloc des organismes parasites » (*The Pestilent Purgatory*), SizeFactor 400, un carré clair centré, de côté 8,5 % de l'image. ffxiv_bossmod donne une arène carrée de 40 unités, soit 7,8 % `[R]` : le reste est la bordure, violette et mortelle (CGW).

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Giga Ténèbres d'hémithéos | Hemitheos's Dark IV | 30798, 30816, 30867 | toute l'arène ; 10 s d'incantation à la fin du sadique |
| Polyomino éthéré | Aetheric Polyominoid | 30803, 30822 | — |
| Polyomino éthéré Σ | Polyominoid Sigma | 30806, 30824 | — |
| Polyomino Giga Ténèbres | Polyominous Dark IV | 30805, 30823 | case de 10 sur 10 |
| Changement éthéréen | Aetherial Exchange | 30797 | — |
| Choros Ixou | Choros Ixou | 30807 à 30810, 30849 à 30854, 31211, 31212 | cônes, portée 40 |
| Parasitage | Transmission | 30799, 30817 | — |
| Exhalaison, Griffe chélique | Reek Havoc, Chelic Claw | 31213, 31214, 31215 | cônes, portée 60 |
| Synergie | Synergy | 30811 à 30813, 30855 à 30857 | deux cercles, rayon 5 |
| Synergie chélique | Chelic Synergy | 30858 | cône, portée 60 |
| Strophe Ixou | Strophe Ixou | 31249, 31251 | — |
| Souffle de cellules parasites | Pathogenic Cells | 30820, 30821, 31252, 31254 | cône, portée 40 |
| Griffes lacérantes | Chelic Vector | 31253, 31255 | cône, portée 40 |
| Cendres ténébreuses | Dark Ashes | 30814, 30815, 30861, 30862 | cercle, rayon 6 |
| Miracle ténébreux | Unholy Darkness | 30829 à 30831, 30847, 30865, 30866, 31247 | cercle à partager, rayon 6 |
| Exo-couperet | Exocleaver | 30825 à 30827 | cônes, portée 30 |
| Panaché ténébreux | Exchange of Agonies | 30828 | — |
| Éclat de noirceur | Darkburst | 30832 à 30834 | cercle, rayon 15 |
| Cercle ténébreux | Dark Perimeter | 30835 à 30837 | anneau, jusqu'à 15 |
| Dôme ténébreux | Dark Dome | 30859, 30860 | cercle, rayon 5 |
| Cachexie | Cachexia | 30838 | toute l'arène |
| Cellules magiques actives | Aetheronecrosis | 30839 | cercle, rayon 8 |
| Double attaque parasitaire | Dual Predation | 30840, 30841 (30842, 30843) | cercle, rayon 5 |
| Ptera Ixou | Ptera Ixou | 30844 à 30846 | deux demi-arènes |
| Sphère sombre | Dark Sphere | 30848, 30863, 30864 | cercle, rayon 10 |

Effets `[O]` (Status) : Mollusque(s) parasite(s) (*Glossomorph*, 3314, 3400), Crustacé parasite (*Chelomorph*, 3315), Incontrôlable (*Out of Control*, 3316, 3362), Rongement cellulaire (*Consumption*, 3317), Résistance aux attaques de mollusques réduite (*Glossal Resistance Down*, 3319), Résistance aux attaques de crustacés réduite (*Chelic Resistance Down*, 3320), Cellules magiques actives (*Aetheronecrosis*, 3321). Compétence de joueur : Provocation (*Provoke*, 7533).

Butin (Lodestone) `[O]` : normal, 10 mémoquartz poétiques, des jetons « … rouillés du Purgatoire » et le rouleau d'orchestrion « Scream » ; sadique, 15 mémoquartz poétiques, un « Codex du Purgatoire - Tome 2 » et des coffres d'équipement pour la tête, les mains et les pieds de niveau d'objet 630.

## purgatoire2-normal

CGW = Console Games Wiki, GE = Gamer Escape, G8 = Game8, IF = Imasara FF14, FY = FF14 Yoshūshitsu, KG = Kamigame, GF = Gfinity, BM = ffxiv_bossmod.

- Polyomino éthéré : quatre aiguilles, chacune au centre de quatre cases, cases qui ondulent à éviter (GE, FY, IF, G8, BM) `[V]`. Grille de 16 cases (ff14a, BM). Bordure violette mortelle (CGW), à éviter (GE) `[V]`.
- Choros Ixou : deux quarts d'arène du côté des mains et des orbes (les sept) ; trois fois de suite la première fois (CGW, IF, GF) ; près du boss, plus facile (IF) `[V]`. GE lit aussi la couleur du centre des orbes (noir : côtés, rouge : devant et derrière) `[R]` : omis, la position suffit.
- Attaque sur tout le groupe (les sept) `[V]`.
- Parasitage : quatre joueurs puis les quatre autres (CGW, GE, G8, IF, GF) ; compte à rebours dans les cinq dernières secondes (CGW, IF, FY) ; figé, cône devant soi (tous) `[V]`. CGW : un tank, un soigneur et deux DPS par groupe `[R]`.
- Synergie : les deux tanks ou les deux premiers de l'inimitié, cercle et saignement (CGW, GE, G8, IF, KG) `[V]` ; tue les autres joueurs (CGW) `[R]`.
- Strophe Ixou : cônes devant et derrière, huit fois, dans le sens des flèches (IF, CGW, GE, FY, KG) `[V]` ; cônes de 45° (BM, ff14a) `[V]`. Le boss change de direction juste avant (FY) `[R]`. Le cône de devant donne un parasite qui fige (GE, ff14a) `[V]`, l'autre un saignement (GE) `[R]`.
- Second Parasitage : tout le monde, 10 ou 20 secondes (CGW, GE) ; Choros Ixou avant le premier groupe, Cendres ténébreuses avec le second (CGW, GE, G8, IF, GF) `[V]`.
- Changement éthéréen et Polyomino Σ : vers 50 % (CGW) ou 60 % (GF) des PV, la fiche dit « vers la moitié » ; les groupes de quatre cases reliés s'échangent (les sept) `[V]`. IF, G8 : fils parallèles ou en croix. Deuxième échange avec deux carrés pleins (GE, IF, KG) `[V]`.
- Σ puis Strophe Ixou (GE, IF, FY, CGW) `[V]`. Parasitage et cases sans échange, Σ avec Choros Ixou, Σ avec Cendres ténébreuses, puis répétition (GE, IF) `[V]` ; la case sûre opposée autour de l'aiguille (FY) `[R]`, vérifiée sur la grille de BM pour les carrés qui ne sont pas pleins.

Schémas : le dessin des cases est celui d'IF (avant l'échange), un exemple parmi d'autres ; les places des joueurs et celle des orbes sont indicatives `[?]`.

## purgatoire2-sadique

AR = Arutora, TA = Takke Alexander, PD = Pon Daikon, WI = wimn-ff14, JP = XIV JP Raids, MR = Materia Raiding, PF = Aether PF Strats, SX = SaltedXIV ; les autres comme ci-dessus.

- Ordre des attaques : TA, AR, CGW et BM concordent `[V]`.
- Préparation : place, équipes (CGW, AR, TA, JP) `[V]` ; places en croix (AR, TA, JP) `[V]`. Une erreur affaiblit les dégâts (CGW, AR) `[V]` ; limite de temps large (AR) `[R]`.
- Synergie chélique à partager, ou invincibilité ; Synergie avec échange (CGW, G8, AR, TA, PD, WI) ; la première est toujours chélique, la deuxième toujours Synergie, puis au hasard (AR ; G8 et TA en partie) `[V]`. Échange pendant l'incantation (PD, BM) ou après (CGW) : la fiche ne tranche pas.
- Signes : + ligne et colonne, × diagonales (CGW, G8, AR, BM) `[V]`. Premier Polyomino : deux +, deux cases du milieu l'une au-dessus de l'autre (AR, PD) ; G8, JP et MR prennent les cases sûres à l'ouest et à l'est `[V]`. Coup à partager par équipe, Exo-couperet en deux fois, décalé (les cinq), sens horaire (G8, AR, TA, JP) `[V]`.
- Souffle de cellules parasites : dans l'ordre, un quart d'arène (les cinq) `[V]` ; impairs et pairs face à face, ouest et est (G8, AR, JP, MR) ou nord et sud (PF, TA, PD) `[V]`. CGW et PF décrivent aussi une méthode en cercle. Deuxième souffle : parasite (CGW, AR) `[V]`.
- Panaché ténébreux, première et troisième fois : quatre cercles, trois anneaux, un coup à partager (G8), cercles aux coins, le reste au centre (CGW, G8, AR, TA) ; les fils échangent les marques (tous) `[V]`. Choros Ixou en deux coups, le second sur les côtés épargnés (les cinq) `[V]`.
- Parasitage : serpent devant, aile derrière (CGW, G8, AR, TA, BM) `[V]`.
- Σ et Dôme ténébreux : une seule case, au milieu (AR, G8) ; lecture « fil parallèle au fond, case du milieu en bas à gauche » (AR, TA, PD) `[V]`. G8 donne une autre lecture (la case la plus proche du × relié par le fil oblique) : omise. Attendre au coin intérieur puis aller au coin opposé (AR, G8, TA) `[V]`.
- Panaché ténébreux, deuxième fois : deux cercles, deux coups à partager, tanks et soigneurs à l'ouest, DPS à l'est (G8, JP, MR, PF, TA ; PD nord et sud) `[V]`.
- Σ et Miracle ténébreux : deux cases du milieu en diagonale, près du coin où les signes se serrent (AR, G8, TA) `[V]`. Le schéma est le premier exemple d'AR, recalculé avec les règles de BM.
- Cendres ténébreuses et Choros Ixou (CGW, G8, AR, TA) `[V]`.
- Cachexie : violet (mollusques) à l'ouest, côté de l'aile ; vert (crustacés) à l'est, côté du serpent (G8, AR, JP, MR, PF, PD, CGW) ; 8, 12, 16, 20 s (les sept) ; ordre 20, 8, 12, 16 (G8, AR, PF, TA, PD) ; explosion puis coup physique mortel (AR, CGW) `[V]`. Les joueurs à 20 explosent après le premier coup (WI, BM, G8) `[V]`. Placement du schéma : G8, AR, JP ; une autre méthode range chaque côté en colonne par rôle (JP, MR) `[R]`.
- Ptera Ixou : changer de côté (CGW, G8, PF) ; même règle des couleurs (AR, TA) `[V]`.
- Polyomino, Sphère sombre et Dôme ténébreux : deux × au milieu en diagonale, quatre joueurs au milieu, quatre au bord (AR, G8), ceux du milieu au nord, à l'est, au sud et à l'ouest du boss (PD) `[V]`. G8 écrit « Cendres ténébreuses » dans ce passage : les autres sources et BM disent Sphère sombre.
- Σ et Choros Ixou : deux cases au bord, dont une couverte (AR, G8, TA) ; attendre au centre (CGW) `[V]`. Les lectures rapides diffèrent d'un guide à l'autre : omises.
- Seconde Cachexie : couleur seule, côté fixe, parasites, quatre cases sûres, un cercle et un coup à partager par groupe (AR, G8, TA, CGW, JP) ; trois joueurs au milieu, le cercle au bord, deux cases plus loin (AR, TA, JP) `[V]`.
- Transcendance de tank conseillée (CGW, G8, AR, TA, WI) `[V]` ; à 3 secondes (AR) ou environ 5 (PD) `[R]`.
- Fin : Polyomino et Dôme ténébreux (une case du milieu, G8), deux + et Choros Ixou, coup lourd, attaque sur le groupe, lancer final (CGW, G8, AR, TA, BM) `[V]`, vers 10 min 40 s (SX) `[R]`.

Schémas : les places des joueurs, des numéros et des durées sont indicatives `[?]`.
