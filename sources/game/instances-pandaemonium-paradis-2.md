# Sources — fiche d'instance : deuxième combat du Paradis du Pandæmonium

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Deuxième des quatre combats du troisième et dernier palier du Pandæmonium, le raid à 8 joueurs d'Endwalker (niveau 90, patch 6.4). Un seul adversaire, fixe, devant une arène en trois plateformes.

**`SPOILER`** : ce fichier nomme le combat, le boss, des quêtes et un PNJ. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Anabaseios: The Tenth Circle | https://ffxiv.consolegameswiki.com/wiki/Anabaseios:_The_Tenth_Circle (`action=raw`) | 2027-01-01 | combat de 6.4 | Attaques du normal, butin |
| CGW — Anabaseios: The Tenth Circle (Savage) | https://ffxiv.consolegameswiki.com/wiki/Anabaseios:_The_Tenth_Circle_(Savage) (`action=raw`) | 2027-01-01 | 6.4, Écho de 20 % à jour | Déroulé complet du sadique |
| CGW — Pandæmonium Awakens | https://ffxiv.consolegameswiki.com/wiki/Pandæmonium_Awakens (`action=raw`) | 2027-01-01 | 6.4 | Quête qui ouvre le combat |
| Icy Veins — The Tenth Circle Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/the-tenth-circle-normal-raid-guide | 2027-01-01 | 2023-05-19 (6.4) | Attaques et stratégie du normal |
| Icy Veins — The Tenth Circle (Savage) (Lyra) | https://www.icy-veins.com/ffxiv/the-tenth-circle-savage-raid-guide | 2027-01-01 | 2023-06-13 (6.4) | Stratégie complète du sadique |
| Gamer Escape — Anabaseios: The Tenth Circle | https://gamerescape.com/2023/05/25/ffxiv-endwalker-guide-anabaseios-the-tenth-circle/ | 2027-01-01 | 2023-05-25 (6.4) | Déroulé du normal, dans l'ordre |
| Game8 — パンデモニウム天獄編2層（ノーマル） | https://game8.jp/ff14/529286 | 2027-01-01 | 6.4 | Normal, en japonais |
| NowFF14 — 「万魔殿パンデモニウム：天獄編2」攻略 | https://nowff14.blogspot.com/2023/05/Pandemonium-Anabaseios-2.html | 2027-01-01 | 2023-05-30 (6.4) | Normal, en japonais |
| FF14予習室 — 万魔殿パンデモニウム：天獄編2 | https://ru-eka.com/archives/11404 | 2027-01-01 | 2023-06-12 (6.4) | Normal pour débutants, en japonais |
| Bear Game — 天獄編ノーマル 2層 簡易解説 | https://www.blogbear.xyz/article/post-37520.html | 2027-01-01 | 6.4 | Normal, résumé en japonais |
| Game8 — パンデモニウム零式天獄編2層 | https://game8.jp/ff14/532718 | 2027-01-01 | 6.4 | Sadique, en japonais, avec l'ordre et l'heure des attaques |
| neko14 — 零式：天獄編・２層攻略めも | https://neko14.com/2023/06/05/post-5817/ | 2027-01-01 | 2023-06-05 (6.4) | Sadique, notes d'un joueur, lu en partie |
| Aether PF Strats — P10S | https://www.thepfstrat.com/p10s | 2027-01-01 | 6.4 | Sadique : places courantes |
| ffxiv_bossmod, modules P10NPandaemonium et P10SPandaemonium | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker | 2027-01-01 | 6.4 et suivants | Code d'un outil tiers, lu pour les formes, le terrain et l'ordre des attaques |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/335e519ce87/ , `…/5f4cfac710d/` | 2027-01-01 | 7.58 | Conditions, butin en français |
| Lodestone — notes 6.4, 6.5, 6.57, 6.58, 7.0 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/7533e7a9b6b72d8e5aad3c1e7c4247967b3ee196` (6.4), `…/e17ce5b98068f6972379cef5adbc6c4b664f9780` (6.5), `…/5178db4decaeb4dc6cd7d6843b6ab0798abe2b00` (6.57), `…/f679ab8855882f6c1d2415fb79067160ef629d31` (6.58), `…/d7db61f938f9cea65e4c5cd261918edb036b3004` (7.0) | 2027-01-01 | 6.4 à 7.0 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, TerritoryType, Map, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/n5ra/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Le guide P10S de The Nerd Stash n'existe plus (erreur 404).

## paradis2-notes

Notes officielles relues pour ce combat `[O]` :

- 6.4 : ajout du palier, niveau 90, niveau d'objet 615 ou plus, 8 joueurs. Jetons à échanger auprès de Mylenie, Labyrinthos (X:8.3 Y:27.6) ou de Djole, Radz-at-Han (X:10.3 Y:9.6) ; un jeton par combat et par semaine à la sortie.
- 6.4, sadique (ouvert le 2023-05-30) : niveau d'objet 635 ou plus pour ce combat ; outil de raid (*Raid Finder*) seulement ; il faut parler à Nemjiji, Labyrinthos (X:8.4 Y:27.4), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet.
- 6.5 : la limite par semaine sur les récompenses du palier normal est supprimée, sauf pour la récompense de fin du quatrième combat.
- 6.57, sadique : plus de limite par semaine, ni sur les coffres ni sur l'entrée ; coffre toujours présent et entier ; accès direct à n'importe quel combat du palier ; l'Écho apparaît, à 10 %.
- 6.58 : Écho à 15 %. 7.0 : Écho à 20 % (PV, dégâts, soins), dès l'entrée, sans augmenter après une défaite. Les données actuelles le confirment pour ce combat (InstanceContentBuff 6, 20 au départ, 0 par défaite), et la fiche du Lodestone indique l'Écho « utilisé par défaut ».
- 7.0 : l'outil de raid ne liste plus que les contenus de la 7.0 et les fatals.

État en 7.58 `[O]` : les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `HighEndDuty` est à faux, `WeekRestriction` à 0. Aucune des notes relues ne retouche les mécaniques de ce combat ; les notes intermédiaires ont été parcourues par la session du premier combat, pas relues ici.

## paradis2-noms

Missions `[O]` (ContentFinderCondition) : 938 « Le Paradis du Pandæmonium - Monochrome » (*Anabaseios: The Tenth Circle*), niveau 90, IL 615, dans la mission aléatoire des raids normaux ; 939, la même « (sadique) », IL 635. 8 joueurs, 90 minutes. Icy Veins écrit 630 pour le sadique : erreur, la note 6.4 et les données disent 635. Pas de Renforts : aucune ligne de DawnContent ne cite les missions du palier (fiche du premier combat). Plafond d'équipement : `ItemLevelSync` à 0, mais le niveau 90 plafonne à 660 (ParamGrow).

Adversaire `SPOILER` : « Vaincre Pandæmonium » (InstanceContentTextData 37100), BNpcName 12354, le même dans les deux versions `[O]`. La description officielle de la mission dit que le bâtiment reçoit une âme et devient un monstre : le nom du boss dévoile l'histoire. Mais ce nom est aussi un mot du titre de la série, présent partout sur le site. Le marquer `revelateur` masquerait ce mot dans toutes les pages. La fiche écrit donc « Le boss », comme les fiches des défis dont le nom est tu.

Ce que la fiche tait ou masque :

- le titre de la mission, masqué par le champ prévu, comme pour le premier combat ;
- le nom du boss, remplacé par « Le boss » ;
- le nom de la quête qui ouvre ce combat, son PNJ et son lieu.

Les noms d'attaques en « pandæmoniaque » sont gardés : ils ne disent rien de plus que le nom de la série.

Déblocage du normal :

- « Le dévoreur d'âmes » (*Eater of Souls*, 70292), Ruissenaud, Labyrinthos, ouvre le palier et le premier combat `[O]` ; son nom est masqué avec le titre du premier combat.
- « Un monstre appelé Pandæmonium » (*Pandæmonium Awakens*, 70293, `SPOILER`), donnée par Lahabrea (`SPOILER`), Prisme de l'Aitia, après 70292, ouvre ce combat (INSTANCEDUNGEON0 = 30128) `[O]`, confirmé par CGW (The Aitiascope, X:11.7 Y:11.3) et FF14予習室 `[V]`. Icy Veins cite *Eater of Souls* à la place : erreur.
- Les deux paliers précédents sont demandés par la chaîne de quêtes : voir `sources/game/instances-pandaemonium-paradis-1.md#paradis1-noms` `[V]`.

Déblocage du sadique : aucune quête du palier (70292 à 70296) ne porte la mission 30129 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Nemjiji, Labyrinthos `[O]`, après la quête qui suit le quatrième combat normal (70296, CGW) ; Icy Veins : après le palier normal `[R]`. Aucun palier sadique antérieur n'est exigé (CGW, fiche du premier combat) `[R]`.

Carte `[O]` : n5ra/00, « Maternité démoniaque » (*The Dæmons' Nest*), SizeFactor 400, décalage -100, soit 4 pixels par unité et le point (100, 100) au centre. ffxiv_bossmod donne le terrain `[R]` : plateforme centrale de 26 sur 30 (X 87 à 113, Z 85 à 115), deux plateformes de 8 sur 30 (X 71 à 79 et 121 à 129, Z 70 à 100), ponts larges de 2 à Z 92,5. La forme claire de la carte correspond, zones de poison comprises `[V]`.

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Crachat de toile | Silkspit | 33369, 33370, 33404, 33405 | cercle, rayon 7 |
| Grande toile | Entangling Web | 33371, 33372, 33406, 34593, 34594 | cercle de 10 (poteaux) ou de 5 (joueurs) |
| Piliers pandæmoniaques | Pandæmoniac Pillars | 33373, 33408 | tours de rayon 2 (Impact, *Bury*) |
| Emprisonnement | Imprisonment | 33378, 33413 | cercle, rayon 4 |
| Croissance de canon | Cannonspawn | 33380, 33415 | anneau, de 3 à 7 (normal) ou 8 (sadique) |
| Électrochoc damnant | Peal of Damnation | 34736 | ligne de 50, large de 7 (sadique) |
| Rayon pandæmoniaque | Pandæmoniac Ray | 33381 à 33383, 33417 à 33419 | moitié de l'arène, 30 sur 50 |
| Sentier de Jade | Jade Passage | 33420 | ligne de 80, large de 2 (sadique) |
| Atterrissage | Touchdown | 33384, 33385, 33421, 33422 | cercle de 4, porté à 20 (ffxiv_bossmod) |
| Assaut sismique | Harrowing Hell | 33386 à 33391, 34485 à 34488, 33423 à 33428, 34489 à 34492 | toute l'arène, huit coups puis recul |
| Plumes fendantes | Parted Plumes | 33392, 33393, 33429, 33430 | cônes, portée 50, 20° (ffxiv_bossmod) |
| Pattes effilées | Wicked Step | 33394 à 33396, 33433 à 33435 | deux tours de rayon 4 |
| Fusion pandæmoniaque | Pandæmoniac Meltdown | 33398, 33399, 33437, 33438, 34737 | ligne de 50, large de 6 ; large de 4 pour les deux marqués (sadique) |
| Saisie d'âme | Soul Grasp | 33400, 33401, 33439, 33440 | cercle à partager, rayon 4, quatre coups |
| Ultima | Ultima | 33403, 33445 | toute l'arène |
| Ailes fendantes | Dividing Wings | 33431, 33432 | cône, portée 60, 120° (ffxiv_bossmod) |
| Toile dense | Steel Web | 34595, 33407 | cercle à partager, rayon 6 |
| Toile pandæmoniaque | Pandæmoniac Web | 34596 | — |
| Miracle pandæmoniaque | Pandæmon's Holy | 33446 | cercle, rayon 36 |
| Anneau pandæmoniaque | Circles of Pandæmonium | 33447 | anneau, de 12 (ffxiv_bossmod) à 40 |
| Lien, Double lien, Quadruple lien pandæmoniaque | Dæmoniac, Duodæmoniac, Tetradæmoniac Bonds | 33441 à 33443, 34734 | cercle de 6, ou de 4 à partager |
| Tourelles pandæmoniaques | Pandæmoniac Turrets | 34735 | huit tours |
| Électrochoc condamnant | Peal of Condemnation | 33416 | ligne de 50, large de 5, recul |

États `[O]` (Status) : « Capture d'âme : Entrave » (3547, K.O. au cinquième degré), « Poison concentré » (3692, dégâts et soins reçus réduits), « Lien », « Double lien » et « Quadruple lien pandæmoniaque » (3550, 3551, 3696), « Résistance aux Ténèbres réduite » (3323). Compétences de joueur `[O]` : Guérison (*Esuna*, 7568), Sprint (3).

Butin (Lodestone) `[O]` : normal, 20 mémoquartz poétiques et des jetons « … rouillés du Paradis » (tête, torse, pieds, accessoire ; mains, jambes, pieds, accessoire) ; sadique, un « Codex du Paradis - Tome 2 » et des coffres de l'Élévation pour la tête, les mains et les pieds, niveau d'objet 660. CGW : 30 mémoquartz poétiques en sadique, rouleau d'orchestrion « One Amongst the Weary » en normal `[R]`.

## paradis2-normal

CGW = Console Games Wiki, IV = Icy Veins, GE = Gamer Escape, G8 = Game8, NF = NowFF14, YS = FF14予習室, BG = Bear Game, BM = ffxiv_bossmod.

- Liquide vert entre les plateformes : poison fort (IV, NF, YS, CGW) ; on tombe des bords (CGW, IV, NF) `[V]`.
- Crachat de toile : trois joueurs (IV, GE, NF, BG), lien avec un joueur ou un poteau trop proche (tous), joueurs collés qui tombent au cinquième degré (CGW, IV, G8, données), fil rompu en le traversant (tous) `[V]`. Se placer entre les poteaux (GE, NF) `[V]`.
- Piliers : six tours (CGW, GE, NF), une par joueur ; cage = cercle, lasers = anneau (CGW, GE, NF, BG) ; G8 décrit l'effet autrement mais avec les mêmes deux formes ; s'éloigner suffit dans les deux cas (IV, NF, YS) `[V]`. Cages la première fois (GE, NF, BG), lasers la deuxième (GE, BG) `[V]`. Compte à rebours mortel, à retirer (CGW, IV, YS) `[V]`.
- Ultima : dégâts et saignement (CGW, IV, G8, NF) `[V]`. Fusion : ligne à partager ; Saisie d'âme : quatre coups (IV, GE, NF) sur le tank attaqué, à deux (IV, G8, NF, YS, BG) `[V]`.
- Grande toile : cercles sur les poteaux, plus petits sur quelques joueurs (GE, BG), dont le nombre varie (GE : deux, puis six ; BG : trois), ponts quand un poteau de l'avant est touché (GE, G8, NF, BG), fils qui ralentissent (IV, GE, G8) `[V]`. Crachat de toile à quatre ensuite (GE, NF) `[V]`.
- Rayon : du côté du regard (tous) ; atteint les plateformes (GE ; taille des données 30 sur 50) ; joueur touché qui perd le contrôle (CGW ; en sadique aussi IV, G8, NK) `[V]`.
- Plumes : deux départs opposés (GE, NF), un sens ou l'autre (GE, NF, YS), dernière part puis première (GE, G8, NF, YS, BG, CGW), cercle central à éviter (GE, IV, G8) `[V]`.
- Atterrissage : un seul pont (IV, NF, GE « noter lesquels »), après un Rayon (IV, GE) ; centre mortel (CGW, IV, BG) `[V]`. La marge est mince : rayon 20 depuis le centre (BM), la plateforme voisine commence à 21.
- Assaut sismique : huit coups (GE, NF, BM ; G8 compte neuf avec le recul), recul depuis l'avant (tous), non annulable (G8, BM), de 25 unités (BM) ; après une Fusion (YS, IV, GE) `[V]`. GE juge les dégâts faibles un à un, G8 et YS les jugent très forts : la fiche suit ces derniers, par prudence.
- Pattes effilées : une tour par tank (CGW, IV, GE, NF, YS, BG) ; la seconde frappe plus tard (IV, CGW, BM) `[V]` ; un tank seul peut prendre les deux (CGW) `[R]`.
- Suite : répétition (IV, GE, NF) `[V]` ; le nombre de toiles augmente (CGW, NF : cinq joueurs) `[V]`.

Schémas `[?]` : place du boss (il est fixe, au nord de la plateforme centrale, mais aucune source ne donne un point), des poteaux (aux extrémités des ponts et aux coins sud d'après G8, sans coordonnées), des cercles de Grande toile, des piliers et des joueurs. Le sens et le départ de l'éventail sont un exemple.

## paradis2-sadique

CGW, IV, G8, BM comme ci-dessus ; PF = Aether PF Strats, NK = neko14.

- Poison : 45 s (CGW, IV), presque toujours mortel (CGW) `[V]`. Équipes, paires, places (IV, CGW, PF, G8) ; tanks et soigneurs à gauche, DPS à droite (IV, PF, G8) `[V]`. La plupart des erreurs affaiblissent les dégâts infligés (CGW) `[R]`.
- Ultima, Saisie d'âme à deux ou avec invulnérabilité (IV, CGW, NK) `[V]`.
- Ailes fendantes et Toile dense : un DPS et un tank ou soigneur reliés, deux autres marqués, partage à trois sans se coller, fils rompus par les joueurs reliés (IV, CGW, G8, PF) `[V]`. Places : objets à l'est et à l'ouest ou au nord-est et au nord-ouest, groupes nord/sud ou ouest/est selon les guides : la fiche dit « d'un côté, de l'autre ».
- Anneau : près du boss ; Miracle : hors du cercle au sol (CGW, IV, G8) ; zone affichée très brièvement (CGW) `[V]`.
- Pattes effilées : tank projeté sur la plateforme opposée (CGW, IV, G8) ; tour vide mortelle (CGW) `[V]` pour l'essentiel. Grande toile : deux tanks, un soigneur, un DPS, cercles qui se touchent et touchent les poteaux (CGW, IV, G8, BM) `[V]`.
- Piliers : huit tours (CGW, IV, G8), trois, deux, trois ; tanks à l'avant (CGW, G8). Deux anneaux voisins se chevauchent (CGW, IV). L'arrière balayé par une ligne : CGW, NK et BM (34736) `[V]`, non cité par IV ni G8.
- Crachat de toile à huit : quatre au centre, deux par plateforme (IV, CGW, G8) `[V]` ; places exactes selon le groupe.
- Liens : simple pour tous, double pour quatre, quadruple pour deux ; premiers liens double ou quadruple, deuxièmes toujours double, troisièmes toujours quadruple, quatrièmes double ou quadruple (CGW, IV, G8) `[V]`. IV écrit deux fois le même nom pour deux effets : coquille. Fusion : une ligne à six et deux joueurs marqués (CGW, IV, G8) `[V]`. Atterrissage : une seule plateforme (PF, G8, CGW) ou les deux (IV). Retour au centre ensuite (IV) `[R]` ; l'Ultima qui suit efface les ponts (CGW) `[R]`. Double lien à deux exactement, lignes des deux marqués mortelles si elles se croisent (CGW) `[R]`.
- Tourelles : 1 et 3 au nord, 2 et 4 au sud (CGW, G8) ; joueur le plus proche visé, tank derrière lui, quatrième aux tanks seuls (CGW, IV, G8, PF) `[V]`. L'ordre des autres diffère d'un guide à l'autre : la fiche dit « convenue d'avance ». Recul de 17 unités (BM), à prendre dans l'axe nord-sud sous peine de tomber (NK) `[R]` ; G8, IV et PF acceptent un angle pour préparer la quatrième salve.
- Rayon : moitié, puis sphères et lignes fines (CGW, IV, G8) ; CGW place les sphères au milieu, IV et G8 du côté frappé : la fiche suit ces deux guides ; les lignes traversent toute l'arène (taille de 80, BM) `[V]`.
- Troisièmes liens avec toiles, piliers et rayon : premier effet pendant le Rayon, second pendant les lignes (CGW, IV, G8, BM) `[V]`. Passage jugé le plus difficile par G8 et NK ; IV le cite parmi les plus difficiles.
- Deuxièmes Ailes sur les plateformes, cône vers le sud, groupes au nord (CGW, IV, G8) `[V]`.
- Toile pandæmoniaque : trois cercles au sud, partage à trois, cônes à l'est et à l'ouest, puis deuxième rangée par les trois joueurs libérés, devant la première (CGW, IV, G8, PF) ; message du jeu (CGW, IV) `[V]`. IV précise qu'un Miracle tombe en même temps ; l'ordre des attaques de BM le confirme `[V]`. Attendre que le cercle se fixe, puis en sortir (NK, IV) `[V]`. Joueurs reliés hors de portée du boss, cône qui ne descend pas vers le groupe (NK) `[R]`. La limite exacte du Miracle n'est donnée par aucun texte `[?]`.
- Assaut sismique : tanks devant, huit coups de plus en plus rapprochés, recul non annulable, mur qui retient (CGW, IV, G8, BM) `[V]`. Transcendance de tank (CGW, G8, PF) `[V]`.
- Fin : Plumes avec Rayon, lignes, puis Anneau ou Miracle ; Crachat ; Piliers ; Fusion ; Assaut sans mur (CGW, IV, G8, BM) `[V]`. Limite vers 10 min 28 s à 10 min 40 s (IV) `[R]`.

Schémas `[?]` : mêmes réserves ; les places du Crachat de toile, des toiles du mur et des joueurs sur les plateformes sont des exemples. L'anneau sûr (rayon 12 autour du bord avant) vient de BM `[R]`.
