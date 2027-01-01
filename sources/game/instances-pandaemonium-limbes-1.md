# Sources — fiche d'instance : premier combat des Limbes du Pandæmonium

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Premier des quatre combats du premier palier du Pandæmonium, le raid à 8 joueurs d'Endwalker (niveau 90, patch 6.01 ; sadique au patch 6.05). Un seul adversaire, dans une arène carrée qui devient ronde.

**`SPOILER`** : ce fichier nomme le boss et des quêtes de la série. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Asphodelos: The First Circle | https://ffxiv.consolegameswiki.com/wiki/Asphodelos:_The_First_Circle (`action=raw`) | 2027-01-01 | combat de 6.01 | Attaques du normal, butin |
| CGW — Asphodelos: The First Circle (Savage) | https://ffxiv.consolegameswiki.com/wiki/Asphodelos:_The_First_Circle_(Savage) (`action=raw`) | 2027-01-01 | 6.05, Écho de 20 % à jour | Déroulé complet du sadique |
| CGW — Pandæmonium: Asphodelos, Pandæmonium: Asphodelos (Savage), The Crystal from Beyond | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | à jour de 6.18 | Déblocage, limites de butin |
| Icy Veins — The First Circle Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/the-first-circle-normal-raid-guide | 2027-01-01 | 2021-12-22 (6.01) | Normal |
| Icy Veins — The First Circle (Savage) (Lyra) | https://www.icy-veins.com/ffxiv/the-first-circle-savage-raid-guide | 2027-01-01 | janvier 2022 (6.05 ; la page affiche 2021 par erreur) | Sadique |
| The Balance — P1S (Lyra, eiryla) | https://thebalanceffxiv.com/encounters/savage/pandaemonium/p1s | 2027-01-01 | 2022-01-05 (6.05) | Sadique ; même auteur qu'Icy Veins, donc pas indépendant de lui |
| AkhMorning — P1S | https://www.akhmorning.com/raids/p1s/ | 2027-01-01 | 2022-01-30 (6.05) | Sadique, chronologie complète |
| Game8 — パンデモニウム辺獄編1層(ノーマル) | https://game8.jp/ff14/418686 | 2027-01-01 | 6.0 | Normal, en japonais |
| Game8 — パンデモニウム零式辺獄編1層 | https://game8.jp/ff14/421207 | 2027-01-01 | 6.05, page revue en 2025 | Sadique, en japonais |
| TechRaptor — Asphodelos The First Circle Raid Guide | https://techraptor.net/gaming/guides/final-fantasy-xiv-asphodelos-first-circle-raid-guide | 2027-01-01 | 2021-12-24 (6.01) | Normal |
| Gamer Guides — P1N | https://www.gamerguides.com/final-fantasy-xiv-endwalker/guide/pandaemonium-raid/boss-fights-normal/p1n-erichthonios-asphodelos-first-circle | 2027-01-01 | 6.01 | Normal, seul guide qui donne l'ordre complet |
| Yumekko Workspace — P1S | https://yumekkodayo.github.io/6.0_endwalker/savage_raids/p1s | 2027-01-01 | 6.05 | Sadique : places courantes et coordonnées des repères |
| ffxiv_bossmod, modules P1NErichthonios et P1SErichthonios | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker | 2027-01-01 | 6.05 et suivants | Code d'un outil tiers, lu pour les formes, la taille de l'arène et l'ordre des attaques |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/87c1d270e4a/ , `…/4b208ad41f2/` | 2027-01-01 | 7.58 | Boss, conditions, butin en français |
| Lodestone — notes 6.01, 6.05, 6.1, 6.18, 6.2, 6.21, 6.25, 6.3 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/bba3f0b1f5c8d2708d7a126957ad76fb30c4eb71/` (6.01), `…/674bcc0a4da4caba1ded710a7af99389094d52a8/` (6.05), `…/c73cd284013587066d8f9e697fab1db9f007372c/` (6.1), `…/aa641701b181ebf66aaf3264896b65acdbd23850/` (6.18), `…/6eee1ca8a733856669d901d95d2fa9db46a466e6/` (6.2), `…/3740d2052d6f21aa5d3b8d4cc94795a082fca0f6/` (6.21), `…/0210a35806ead4c80482b12a3edd9eb5e4db5bb0/` (6.25), `…/764840557caa22a8f77550b480aa3c79b2e733d2/` (6.3) | 2027-01-01 | 6.01 à 6.3 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, DawnContent, Map, Quest, Action, Status, BNpcName, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/n5r1/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Les 50 notes officielles de 6.0 à 7.58 (liste `https://na.finalfantasyxiv.com/lodestone/special/patchnote_log/`) ont été passées à la recherche des mots « Asphodelos » et « Gates of Pand… » : en dehors des huit ci-dessus, seules 6.11, 7.1 et 7.3 en parlent ; 6.11 pour l'accès à un autre combat, 7.1 et 7.3 pour les objectifs d'un carnet hebdomadaire (*Wondrous Tails*). Aucune ne touche ce combat.

## limbes1-notes

Notes officielles `[O]` :

- 6.01 : ajout du palier, niveau 90, niveau d'objet 565 ou plus, 8 joueurs, 90 minutes, inscription seul possible par l'outil de mission. Les coffres donnent des jetons à échanger auprès de Mylenie, Labyrinthos (X:8.3 Y:27.6) ou de Djole, Radz-at-Han (X:10.3 Y:9.6) ; un jeton par combat et par semaine à la sortie. Ajout à la mission aléatoire des raids normaux.
- 6.05, sadique : niveau d'objet 570 ou plus ; outil de raid (*Raid Finder*) seulement ; pas deux fois le même job ; le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet ; il faut parler à Nemjiji, Labyrinthos (X:8.4 Y:27.4), après la quête « L'ombre du grand geôlier » (*Who Wards the Warders?*, `SPOILER`).
- 6.1 : la limite hebdomadaire sur les récompenses du palier normal est supprimée, sauf pour la récompense de fin du quatrième combat (levée en 6.18). L'écran met plus de temps à s'assombrir après une défaite du groupe.
- 6.18, sadique : plus de limite par semaine, ni sur les coffres ni sur l'entrée ; deux coffres toujours présents ; accès direct à n'importe quel combat du palier.
- 6.2 : les quatre combats sadiques passent dans l'outil de mission.
- 6.21 : l'Écho apparaît en sadique, à 10 %. 6.25 : 15 %. 6.3 : 20 % (PV, dégâts, soins), sans augmenter après une défaite. Les données actuelles le confirment (InstanceContentBuff 6, 20 au départ, 0 par défaite), et la fiche du Lodestone indique l'Écho « utilisé par défaut ». Le normal n'a pas d'Écho (InstanceContentBuff 0).

État en 7.58 `[O]` : pas de Renforts (aucune ligne de DawnContent) ; les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `HighEndDuty` est à faux, `WeekRestriction` à 0. Aucune des notes lues ne retouche les mécaniques de ce combat.

## limbes1-noms

Missions `[O]` (ContentFinderCondition) : 808 « Les Limbes du Pandæmonium - Parvis » (*Asphodelos: The First Circle*), niveau 90, IL 565, dans la mission aléatoire des raids normaux ; 809, la même « (sadique) », IL 570. 8 joueurs, 90 minutes. Pas de Renforts : aucune ligne de DawnContent ne cite ces missions. Plafond d'équipement : `ItemLevelSync` à 0, mais le niveau 90 plafonne à 660 (ParamGrow, `ItemLevelSync`).

Titre : laissé visible. « Parvis » ne désigne que l'entrée du lieu, et « Les Limbes du Pandæmonium » est déjà cité par la base et le site. Le masquer masquerait aussi, partout sur le site, le nom de la quête qui ouvre toute la série.

Adversaire : « Vaincre Érichthonios » (InstanceContentTextData 32100), le même dans les deux versions et les deux langues, et la fiche du Lodestone le nomme aussi `[O]`. Masqué : c'est un personnage de l'histoire du raid, et le même nom est celui d'un PNJ des quêtes suivantes.

Déblocage du normal :

- « “Tous les démons” » (*The Crystal from Beyond*, 70011), niveau 90, Nemjiji, Vieille Sharlayan, après « Arpenteur des finitudes » (*Endwalker*, 70000, la dernière quête d'épopée de la 6.0) `[O]`, confirmé par CGW et Icy Veins `[V]`. Position calculée depuis les données : X:9.6 Y:12.0 ; CGW et Icy Veins écrivent Y:11.9 (arrondi par défaut). Aucune mission n'est attachée à cette quête `[O]`.
- « Aux portes du pénitencier » (*Where Familiars Dare*, 70012, `SPOILER`), niveau 90, Thémis, Elpis : c'est elle qui porte ce combat (INSTANCEDUNGEON0 = 30111) `[O]`, confirmé par la note 6.01, CGW et Icy Veins `[V]`. La première quête finit devant ce même PNJ (CGW). La fiche la tait : son PNJ et son lieu dévoilent l'histoire.

Déblocage du sadique : aucune des quêtes du palier (70011 à 70015) ne porte la mission 30112 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Nemjiji, Labyrinthos X:8.4 Y:27.4, après « L'ombre du grand geôlier » (70015), la dernière quête du palier normal `[O]` (note 6.05), confirmé par CGW, Icy Veins et AkhMorning `[V]`. The Balance écrit un niveau d'objet de 580 : erreur, les données et la note disent 570. Le niveau n'est pas contrôlé pour un groupe complet (note 6.05 `[O]`, Icy Veins).

Carte `[O]` : n5r1/00, « Limbes du Pandæmonium - Parvis » (*The Gates of Pandæmonium*), SizeFactor 400, un carré clair centré d'environ 50 unités de côté. ffxiv_bossmod donne une arène de 40 unités de côté, puis un cercle de rayon 20 `[R]`.

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Chaîne punitive | Gaoler's Flail | 26073, 26074, 28066, 28067 (normal) ; 26102 à 26107, 28070 à 28077 (sadique) | demi-cercle (normal) ; 270°, cercle de rayon 12, ou anneau (sadique) |
| Chaîne de rétribution | Aetherflail | 26079, 26080 ; 26114 à 26119 | les mêmes, avec l'explosion du sol |
| Chaîne transperçante | Pitiless Flail | 26085 | ligne, largeur 6 |
| Chaîne transperçante sacrée / infernale | Pitiless Flail of Grace / of Purgation | 26126 / 26127 | ligne, largeur 6 (sadique) |
| Miracle véritable | True Holy | 26087, 26130 | cercle à partager, rayon 6 |
| Brasier véritable | True Flare | 26131 | décroît avec la distance (sadique) |
| Geôle limbique | Shining Cells | 26089, 26134 | toute l'arène |
| Occlusion terminale | Slam Shut | 26090, 26135 | toute l'arène |
| Chaînes explosives | Aetherchain | 26091, 26137 | — |
| Corrosion élémentaire | Intemperance | 26094, 26142 | — |
| Exécution corrosive | Intemperate Torment | 26095 ; 26143, 26144 | — |
| Déchaînement de feu / de glace | Hot Spell / Cold Spell | 26096, 26097, 27845, 27846 ; 26145, 26146 | case de 19 × 19 (normal), 12 × 12 (sadique) |
| Déchaînement funeste | Disastrous Spell | 26147 | case de 12 × 12 (sadique) |
| Déferlement élémentaire | Painful Flux | 26098, 26148 | les lignes entre les cases |
| Chaîne de supplice | Heavy Hand | 26099, 26153 | un tank |
| Chaînes torrentielles | Warder's Wrath | 26100, 26154 | toute l'arène |
| Chaîne de malédiction | Aetherial Shackles | 26149 | — (sadique) |
| Chaîne de malédiction quadruple | Fourfold Shackles | 26150 | — (sadique) |
| Exécution maudite | Chain Pain | 26151, 26152 | cercle, rayon 4 (violet) ou 8 (rouge) |
| Chaîne à retardement | Shackles of Time | 26140 | — (sadique) |
| Descente aux limbes | Lethe | 26136 | toute l'arène (sadique) |

Compétences de joueur `[O]` : Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559), Provocation (*Provoke*, 7533).

Butin (Lodestone) `[O]` : normal, 10 mémoquartz poétiques et des jetons « … rouillé(e)s des Limbes » ; sadique, 15 mémoquartz poétiques, un « Codex des Limbes - Tome 1 » et deux coffres d'accessoires de l'Asphodèle de niveau d'objet 600.

## limbes1-normal

CGW = Console Games Wiki, IV = Icy Veins, TR = TechRaptor, GG = Gamer Guides, G8 = Game8, BM = ffxiv_bossmod.

- Le mur du carré tue (IV, G8) `[V]`.
- Chaîne punitive : tout le côté de la main qui fait tourner la chaîne ; aller de l'autre côté (les cinq guides, BM : 180°) ; aucun marquage au sol (TR, G8) `[V]`. Visible vers 40 % de l'incantation (IV). Deux fois au début, une par bras (GG seul) `[R]` : la fiche dit seulement que l'attaque revient et de regarder à chaque fois.
- Chaînes torrentielles : dégâts sur tous (les cinq) ; Chaîne de supplice : coup lourd (les cinq) `[V]`.
- Chaîne transperçante : ligne qui suit un joueur, recul pour tous ceux qu'elle touche (les cinq) ; se tenir près du boss (CGW, G8 ; GG « distance proche à moyenne ») ; les compétences contre le recul fonctionnent (CGW, IV, TR) ; recul de 11 unités (BM) `[V]`. Puis Miracle véritable, à partager (les cinq), sur le même joueur, environ 5 secondes après (TR : 6, BM : 5,1) `[V]`.
- Corrosion élémentaire : couleur sur chacun, quatre quarts, trois cristaux ; prendre la couleur inverse, la sienne devenant celle qu'on vient de recevoir (les cinq) ; du bas vers le haut (CGW, IV, GG, G8) `[V]`. La croix tue (CGW, TR, BM) `[V]`.
- Geôle limbique : dégâts, arène ronde un peu plus petite (CGW), cases de deux couleurs ; Chaînes explosives : la couleur des boules explose (les cinq) `[V]`. Les sources disent « bleu » (CGW, IV), « lumière » (G8, TR) ou « glace » (GG) pour la couleur claire ; les données disent Lumière. Deux fois de suite, la seconde avec l'autre couleur (GG ; CGW : « après les deux premières ») ; l'alternance (GG seul) `[R]` n'est pas reprise dans la fiche. Deux anneaux de huit cases, limite à 11,5 unités (BM) `[R]`.
- Chaîne de rétribution : côté de la chaîne et couleur des boules (les cinq) ; le côté d'abord (IV) `[V]`. Chaîne transperçante entre les deux (GG) `[R]` : la fiche dit « peut revenir ».
- Occlusion terminale : dégâts et retour au carré (CGW, IV, TR, GG) `[V]`.
- Seconde Corrosion élémentaire : Chaîne punitive lancée pendant les explosions, qui frappe après la dernière (CGW, IV ; TR : on a le temps ; G8 : recevoir le cristal du bon côté) `[V]`. GG la place après le deuxième cristal : même moment, compté depuis le début de l'incantation.
- Puis deux Chaînes torrentielles et un coup lourd (IV), nouvelle Geôle limbique, et tout se répète sans nouveauté (IV, TR, GG) `[V]` pour la répétition, `[R]` pour les deux coups de suite.

Schémas : le côté de la chaîne, la place des couleurs et celle des joueurs sont des exemples `[?]`. Les cases extérieures, en parts d'anneau dans le jeu, sont dessinées en rectangles un peu plus étroits.

## limbes1-sadique

Mêmes abréviations ; TB = The Balance (même auteur qu'IV : les deux comptent pour une source), AM = AkhMorning, YU = Yumekko.

- Places : tanks au nord et au sud, soigneurs à l'ouest et à l'est, près du centre ; DPS vers les coins (TB, G8, YU) `[V]`. CGW : tanks et mêlée près, soigneurs et distance loin. Repères de YU : 3,3 unités du centre sur les axes, 10 et 10 vers les coins.
- Chaîne de malédiction : violet, trois plus proches ; rouge, trois plus éloignés ; deux cercles reçus tuent ou presque (CGW, IV, AM, G8) `[V]`. Échange avec un partenaire (TB, G8, YU, AM ; IV : avec le joueur suivant dans le sens horaire) `[V]`. Durée de 13 secondes puis 5 (BM, AM) `[V]`. Chaînes torrentielles pendant l'attente (CGW, AM, BM, TB) `[V]`.
- Chaîne punitive : faucille 270°, boule, anneau, dans l'ordre d'apparition (CGW, IV, AM, G8) ; deux faucilles, ou boule et anneau (les quatre) ; une paire puis l'autre (TB, AM) ; 3 secondes d'écart (AM ; BM) `[V]`.
- Chaîne transperçante : échange par Provocation pendant l'incantation ; sacrée, partage ; infernale, s'éloigner (CGW, IV, AM, G8) `[V]`. CGW dit d'échanger juste après le recul : la fiche suit les trois autres. Recul de 15 unités (BM). Coller le boss (G8, TB pour l'arène ronde), viser un coin (TB) `[V]`. Les compétences contre le recul ne fonctionnent pas selon G8, sont utilisables selon AM : divergence, omise.
- Neuf cases : huit cases occupées aux première et troisième explosions, nord et sud à la deuxième ; main haute ou basse (CGW, IV, AM, G8) `[V]`. Cristal du milieu violet et mortel (IV, AM ; « à ne pas prendre » G8 ; CGW « gros dégâts »), sauf au nord, rouge, et au sud, bleu (CGW, BM) `[V]`. Lignes : mortelles (BM), gros dégâts (CGW).
- Règle de la deuxième explosion : premier et dernier cristal différents, centre ; identiques, changer de couleur (G8, CGW, AM, TB) `[V]`.
- Échange entre le tank du nord et un DPS voisin : les deux changent toujours de couleur, puis échangent leurs cases si le dernier cristal est de leur couleur (G8) ; échange seulement quand le sud n'a pas trois cristaux bleus (YU, AM) `[V]`. Vérifié sur les deux répartitions de cristaux relevées par BM. TB écrit que les deux échangent toujours : faux pour la répartition « trois bleus au sud » d'après ces relevés ; non retenu. DPS au nord-ouest (G8, YU) ou au nord-est (IV, TB). AM propose aussi une rotation de tout le groupe : omise.
- Geôle limbique : gros dégâts (IV, AM, G8 ; CGW : dégâts inévitables) `[V]`. Chaîne de rétribution : une faucille, et la boule ou l'anneau, et une couleur ; une seule case pour les deux coups (CGW, IV, AM, G8) `[V]`.
- Chaîne à retardement : environ 15 secondes (BM, AM) ; marqué sur la couleur claire, les autres sur le rouge (TB, G8, YU) ; dégâts dans la durée en cas d'erreur (IV, G8) ; Chaîne de supplice juste avant (CGW, IV, AM) `[V]`. Occlusion terminale ensuite (les quatre) : forts dégâts (IV), modérés (AM) ; la fiche ne tranche pas.
- Chaîne de malédiction quadruple : 3, 8, 13, 18 secondes, violet près, rouge loin, place selon la durée, dans le sens horaire (IV, G8, YU ; CGW pour le principe) ; ne pas bouger (IV, AM, G8) `[V]`. Le premier coin change selon les groupes (nord-ouest ou nord-est : YU) : la fiche dit de le décider.
- Secondes neuf cases : boule et anneau, entre la deuxième et la troisième explosion (CGW, IV, AM, G8, BM) `[V]`.
- Dernière partie : deux mélanges dans un ordre variable ; Chaîne à retardement et échange des tanks ; Chaîne de malédiction et deux Chaînes explosives, la seconde en même temps que les cercles (CGW, TB, AM, G8, BM) `[V]`.
- Fin : trois Chaînes de rétribution, trois Chaînes torrentielles, Descente aux limbes (TB, AM, BM) `[V]`, vers 10 minutes (AM, CGW ; IV et TB donnent 10 min 20 s, et TB aussi 10 min 02 s).

Schémas : les places des joueurs sont indicatives `[?]` ; les rayons des cercles viennent des données.
