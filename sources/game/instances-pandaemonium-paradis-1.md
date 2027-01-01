# Sources — fiche d'instance : premier combat du Paradis du Pandæmonium

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Premier des quatre combats du troisième et dernier palier du Pandæmonium, le raid à 8 joueurs d'Endwalker (niveau 90, patch 6.4). Un seul adversaire, dans une arène ronde.

**`SPOILER`** : ce fichier nomme le combat, le boss et des quêtes de la série. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Anabaseios: The Ninth Circle | https://ffxiv.consolegameswiki.com/wiki/Anabaseios:_The_Ninth_Circle (`action=raw`) | 2027-01-01 | combat de 6.4 | Attaques du normal, butin |
| CGW — Anabaseios: The Ninth Circle (Savage) | https://ffxiv.consolegameswiki.com/wiki/Anabaseios:_The_Ninth_Circle_(Savage) (`action=raw`) | 2027-01-01 | 6.4, Écho de 20 % à jour | Déroulé complet du sadique |
| CGW — Pandæmonium, Pandæmonium: Anabaseios (Savage), Eater of Souls | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | à jour de 7.0 | Déblocage, limites de butin |
| Icy Veins — The Ninth Circle Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/the-ninth-circle-normal-raid-guide | 2027-01-01 | 2023-05-19 (6.4) | Attaques et stratégie du normal |
| Icy Veins — The Ninth Circle P9S (Savage) (Lyra) | https://www.icy-veins.com/ffxiv/the-ninth-circle-savage-raid-guide | 2027-01-01 | 2023-06-02 (6.4) | Stratégie complète du sadique |
| Gamer Escape — FFXIV Endwalker Guide: Anabaseios: The Ninth Circle | https://gamerescape.com/2023/05/25/ffxiv-endwalker-guide-anabaseios-the-ninth-circle/ | 2027-01-01 | 2023-05-25 (6.4) | Déroulé du normal, forme par forme |
| Game8 — パンデモニウム天獄編1層（ノーマル） | https://game8.jp/ff14/529281 | 2027-01-01 | 6.4 | Normal, en japonais |
| Game8 — パンデモニウム零式天獄編1層 | https://game8.jp/ff14/532345 | 2027-01-01 | 6.4 | Sadique, en japonais, d'après une vidéo de « Nukemaru » |
| The Nerd Stash — P9S Guide (Julio La Pine) | https://thenerdstash.com/ffxiv-p9s-guide-anabaseios-the-ninth-circle-savage | 2027-01-01 | 2023-05-31 (6.4) | Sadique, résumé |
| Aether PF Strats — P9S | https://www.thepfstrat.com/p9s | 2027-01-01 | 6.4 | Sadique : ordre des tours, placements courants |
| ffxiv_bossmod, modules P9NKokytos et P9SKokytos | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker | 2027-01-01 | 6.4 et suivants | Code d'un outil tiers, lu pour les formes, la taille de l'arène et l'ordre des attaques |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/27ea99ce75a/ , `…/aec1462687d/` | 2027-01-01 | 7.58 | Boss, conditions, butin en français |
| Lodestone — notes 6.4, 6.5, 6.57, 6.58, 7.0 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/7533e7a9b6b72d8e5aad3c1e7c4247967b3ee196` (6.4), `…/e17ce5b98068f6972379cef5adbc6c4b664f9780` (6.5), `…/5178db4decaeb4dc6cd7d6843b6ab0798abe2b00` (6.57), `…/f679ab8855882f6c1d2415fb79067160ef629d31` (6.58), `…/d7db61f938f9cea65e4c5cd261918edb036b3004` (7.0) | 2027-01-01 | 6.4 à 7.0 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, DawnContent, Map, PlaceName, Quest, Action, BNpcName, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/n5r9/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Notes officielles aussi parcourues, sans rien sur ce combat : 6.41, 6.45, 6.48, 6.51, 6.55, 7.01, 7.05, 7.1, 7.11, 7.15, 7.16, 7.18, 7.2, 7.21, 7.25, 7.3, 7.31, 7.35, 7.38, 7.4, 7.5, 7.56 (la 7.1 cite seulement le palier dans une liste). Les notes 7.41, 7.45, 7.51, 7.55, 7.57 et 7.58 n'ont pas été relues ; l'état actuel est lu dans les données et sur la fiche du Lodestone, à jour de 7.58.

## paradis1-notes

Notes officielles `[O]` :

- 6.4 : ajout du palier, niveau 90, niveau d'objet 615 ou plus, 8 joueurs, 90 minutes, inscription seul possible par l'outil de mission. Quête « Eater of Souls », Ruissenaud, Labyrinthos (X:8.6 Y:27.5), après « Truth Imperfect ». Les coffres donnent des jetons à échanger auprès de Mylenie, Labyrinthos (X:8.3 Y:27.6) ou de Djole, Radz-at-Han (X:10.3 Y:9.6) ; un jeton par combat et par semaine à la sortie.
- 6.4, sadique (ouvert le 2023-05-30) : niveau d'objet 630 ou plus ; outil de raid (*Raid Finder*) seulement ; pas deux fois le même job ; il faut parler à Nemjiji, Labyrinthos (X:8.4 Y:27.4), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet.
- 6.5 : la limite hebdomadaire sur les récompenses du palier normal est supprimée, sauf pour la récompense de fin du quatrième combat.
- 6.57, sadique : plus de limite par semaine, ni sur les coffres ni sur l'entrée ; coffre toujours présent et entier ; accès direct à n'importe quel combat du palier ; l'Écho apparaît, à 10 %.
- 6.58 : Écho à 15 %, et fin de la limite sur la récompense du quatrième combat normal. 7.0 : Écho à 20 % (PV, dégâts, soins), dès le début du combat, sans augmenter après une défaite. Les données actuelles le confirment (InstanceContentBuff 6, 20 au départ, 0 par défaite), et la fiche du Lodestone indique l'Écho « utilisé par défaut ».
- 7.0 : l'outil de raid ne liste plus que les contenus de la 7.0 et les fatals ; les missions de 6.x peuvent se faire avec l'option « Sans restriction ».

État en 7.58 `[O]` : les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `HighEndDuty` est à faux, `WeekRestriction` à 0. Aucune des notes lues ne retouche les mécaniques de ce combat.

## paradis1-noms

Missions `[O]` (ContentFinderCondition) : 936 « Le Paradis du Pandæmonium - Métempsycose » (*Anabaseios: The Ninth Circle*), niveau 90, IL 615, dans la mission aléatoire des raids normaux ; 937, la même « (sadique) », IL 630. 8 joueurs, 90 minutes. Pas de Renforts : aucune ligne de DawnContent ne cite ces missions. Plafond d'équipement : `ItemLevelSync` à 0, mais le niveau 90 plafonne à 660 (ParamGrow, `ItemLevelSync`).

Adversaire : « Vaincre Cocyte » (*Defeat Kokytos*, InstanceContentTextData 36223), le même dans les deux versions, et la fiche du Lodestone le nomme aussi `[O]`. `SPOILER` par prudence : la note de la base sur les raids récents dit que les noms de ces combats révèlent l'intrigue, et la description officielle de la mission raconte le début du palier.

Ce que la fiche tait ou masque :

- le titre de la mission et le nom du boss, masqués par les champs prévus ;
- « Dévoration d'âme » (*Ravening*) et « Renvoi d'âme » (*Disgorge*), le changement de forme, décrits sans être nommés ;
- le nom des quêtes qui précèdent et qui ferment le palier, et leur PNJ.

Déblocage du normal :

- La série commence par « “Tous les démons” » (*The Crystal from Beyond*, 70011), Nemjiji, Vieille Sharlayan, après « Arpenteur des finitudes » (70000, la dernière quête d'épopée de la 6.0) `[O]`, confirmé par CGW `[V]`.
- « D'Héphaïstos à Lahabrea » (*Truth Imperfect*, 70176, `SPOILER`), dernière quête du deuxième palier, précède la suivante `[O]` ; Gamer Escape et CGW demandent aussi la fin du deuxième palier `[V]`.
- « Le dévoreur d'âmes » (*Eater of Souls*, 70292), niveau 90, Ruissenaud, Labyrinthos : ouvre à la fois le palier et ce combat (INSTANCEDUNGEON0 = 30126) `[O]`, confirmé par CGW, Icy Veins et Gamer Escape `[V]`. Icy Veins situe Ruissenaud à « Old Sharlayan » : erreur de lieu, les coordonnées sont celles du Labyrinthos. Le nom de la quête décrit le boss : il est masqué avec le titre.

Déblocage du sadique : aucune des quêtes du palier (70292 à 70296) ne porte la mission 30127 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Nemjiji, Labyrinthos `[O]`, après « Rétrospections » (*Guided by the Past*, 70296), la quête qui suit le quatrième combat normal (CGW) ; Icy Veins : après le palier normal. La note officielle masque le nom de la quête. CGW : aucun sadique antérieur n'est exigé `[R]`.

Carte `[O]` : n5r9/00, « Nappe stagnante » (*The Aetherial Slough*), SizeFactor 400, un disque clair centré, de rayon 5,8 % de l'image, soit 30 unités. ffxiv_bossmod donne une arène de rayon 20 `[R]` : c'est la place du mur violet, qui entoure l'arène après la première attaque (CGW, Icy Veins).

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Augure de gloutonnerie | Gluttony's Augur | 33046, 33100 | toute l'arène |
| Dévoration d'âme | Ravening | 33048 à 33050, 33147 | changement de forme |
| Déferlante d'âme | Soul Surge | 33051 | toute l'arène (sadique) |
| Double sort | Dualspell | 33053, 33108, 33109 | — |
| Méga Feu | Fire III | 33054, 33056, 33102 | cercle de rayon 6, ou 12 agrandi |
| Méga Glace | Blizzard III | 33055, 33057, 33103, 33111, 33113 | anneau ; disque sûr de 14, ou 8 agrandi (ffxiv_bossmod) |
| Sort englobant | Global Spell | 33089, 33090 | toute l'arène |
| Invocation de feu et de glace | Iceflame Summoning | 34529 (34530 à 34533) | cercles de rayon 8, ou 16 agrandis |
| Briseur de rocs archaïque | Archaic Rockbreaker | 33064, 33066, 33119, 33121, 33122 | cercle central de 6, explosions de rayon 8, coup à partager de 6 |
| Démolition archaïque | Archaic Demolish | 33071, 33072, 33133, 33134 | cercle à partager, rayon 6 |
| Uppercut pénétrant | Ascendant Fist | 33073, 33135 | un tank |
| Coups de pied pivotants avant / arrière en série | Front / Rear Combination | 33095 à 33098, 33127 à 33130 | cercle de 12 ou anneau de 8 à 20, puis demi-arène |
| Charybde | Charybdis | 33074, 33075, 33136, 33137 | cercle, rayon 6 |
| Rugissement bestial | Beastly Roar | 33080 | recul |
| Attaque subite violente | Pulverizing Pounce | 33087 | cercle à partager, rayon 6 |
| Ravage glouton | Gluttonous Rampage | 33081 | — |
| Comète, Impact de comète | Comet, Comet Impact | 33076, 33077, 33138, 33139 | dégâts selon la distance |
| Météore écliptique | Ecliptic Meteor | 33083, 33141, 33160 | toute l'arène |
| Éclatement | Burst | 33078, 33140 | cercle, rayon 10 |
| Bile de bête | Beastly Bile | 33085, 33086, 33143, 33144 | cercle, rayon 6 |
| Mort double | Duality of Death | 33105 à 33107 | deux cercles, rayon 6 |
| Flammes empilées | Pile Pyre | 33110, 33112 | cercle à partager, rayon 6 ou 12 |
| Méga Foudre | Thunder III | 33114, 33115 | ligne de 40, large de 8 ou 16 |
| Invocation d'éclairs | Levinstrike Summoning | 33148 | — |
| Combo mixte | Scrambled Succession | 33149 | — |
| Impact de feu / de glace démoniaque | Firemeld / Icemeld | 33152, 33155 | cercle de 6 / de 20 |
| Décharge électrostatique | Shock | 33151, 33153, 33154 | explosion de 6, tour de 3, toute l'arène si la tour est vide |
| Double esprit démoniaque | Two Minds | 33156, 33157 | — |
| Éclair | Thunderbolt | 33145, 33146 | cône, portée 40 |
| Furie de bête | Beastly Fury | 33158 | toute l'arène |
| Combo chimérique | Chimeric Succession | 33211 | — |
| Coups enflammés avant / arrière en série | Front / Rear Firestrikes | 34702, 34703 | cercle à partager de 6, puis demi-arène |
| Désintégration | Disintegration | 33162 | toute l'arène, 10 s d'incantation |

Compétences de joueur `[O]` : Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559), Provocation (*Provoke*, 7533).

Butin (Lodestone) `[O]` : normal, 20 mémoquartz poétiques et des jetons « … rouillés du Paradis » ; sadique, 30 mémoquartz poétiques, un « Codex du Paradis - Tome 1 » et des coffres d'accessoires de l'Élévation de niveau d'objet 660. CGW ajoute en normal le rouleau d'orchestrion « One Amongst the Weary » `[R]`.

## paradis1-normal

CGW = Console Games Wiki, IV = Icy Veins, GE = Gamer Escape, G8 = Game8, BM = ffxiv_bossmod.

- Augure de gloutonnerie : dégâts sur tous (les cinq) `[V]`. Mur autour de l'arène après la première attaque, à ne pas toucher (IV) ; il tue (CGW, sadique) ; la fiche du normal dit « n'y touchez pas » `[V]`, sans dire ce qu'il fait.
- Trois formes annoncées par leur couleur, bleu glacier, rouge, vert (CGW ; vert confirmé par G8 en sadique) `[R]` ; ordre mage, combattant, bête (IV, GE, CGW, G8) `[V]`.
- Méga Feu : quatre joueurs marqués (CGW, GE, G8), cercle agrandi la première fois (GE, IV ; BM pour les tailles) ; aller au bord (CGW, GE) `[V]`.
- Méga Glace : disque sûr réduit la première fois (les quatre guides) `[V]`.
- Double sort : un seul des deux éléments s'agrandit, celui du symbole affiché (les quatre) ; triangle rouge ou hexagone bleu (GE) `[V]`. Trois joueurs marqués au lieu de quatre (GE seul) `[R]` : la fiche dit « les marqués ». Sort englobant : dégâts et saignement (les quatre) `[V]`.
- Briseur de rocs archaïque : recul depuis le centre, se placer juste hors du cercle (CGW, IV, GE) ; recul de 10 (BM) ; annulable (GE ; BM le traite aussi comme annulable) `[V]`. Explosions au bout des traits (les quatre), en deux vagues (G8, BM) `[V]`.
- Démolition archaïque : deux groupes (les quatre) sur les soigneurs (IV, GE, G8) `[V]`. Uppercut pénétrant : coup lourd (les quatre) `[V]`, sur le tank en tête de l'inimitié (IV, G8).
- Coups de pied : anneau puis demi-arène (IV, GE, G8) ; cercle ou anneau (CGW, et les données ont les deux formes) `[V]`. Aucun guide ne décrit un cas avec le cercle : la fiche le signale en une phrase. Avant au premier passage, arrière au second (IV, GE) ; G8 dit l'un ou l'autre.
- Charybde : quatre flaques qui restent (les quatre) `[V]` ; les poser au bord (IV) `[R]`, ou proches les unes des autres ou bien espacées (G8) `[R]` ; elles durent 20 s (BM) `[R]`.
- Rugissement bestial : recul, avec quatre cercles (les quatre) `[V]` ; annulable (CGW, GE) `[V]`. Attaque subite violente : à partager (les quatre) `[V]`.
- Ravage glouton : liens à étirer (IV, GE, CGW ; G8 dit seulement de s'éloigner), coups l'un après l'autre, puis chute au milieu (les quatre) `[V]` ; lien fin et violet une fois étiré (CGW, GE) `[V]`, vers 13 à 15 unités (BM) `[R]`. CGW place les tanks au nord-ouest et au nord-est, le groupe au sud `[R]` : la fiche dit « chacun de son côté ».
- Comète : trois rochers (IV, GE, CGW), un seul intact (les quatre), quatrième côté vide (CGW, GE, IV) ; Météore écliptique mortel sans abri (IV, G8), puis explosion du rocher (CGW, IV, GE) `[V]`. L'abri se juge un peu avant la fin de l'incantation (G8) `[R]`.
- Invocation de feu et de glace : deux sphères de chaque, une couleur grandit, se placer entre les autres (CGW, IV, GE) `[V]` ; deux fois de suite (GE) `[R]`. Aucune source ne donne la position des sphères : pas de schéma.
- Ensuite : mage (sphères, Double sort, Sort englobant), combattant (arrière), bête (comètes avec quatre cercles, coup à partager, liens), puis répétition (GE ; IV pour les variantes ; CGW « se répète ») `[V]`.

Schémas : la distance des tourbillons au centre (13,5 unités) et les places des joueurs sont indicatives `[?]`.

## paradis1-sadique

IV, G8, CGW, BM comme ci-dessus ; NS = The Nerd Stash, PF = Aether PF Strats.

- Mur mortel (CGW) `[R]` ; places d'horloge, équipes et paires (IV, CGW, PF, G8) `[V]`. Une erreur affaiblit les dégâts infligés (CGW, IV pour les fissures) `[V]`. Changement de forme avec dégâts sur tous (les cinq) `[V]`. Deux cercles au sol (IV, G8) `[V]`.
- Mort double : deux éléments, deux coups, échange au milieu de l'incantation (IV, G8, CGW, NS) `[V]`.
- Double sort : feu, foudre, feu, toujours avec la glace ; paires ou horloge ; premier ou second cercle au sol (IV, G8, CGW) `[V]`. La troisième fois, l'autre symbole que la première (CGW, G8) `[V]`.
- Uppercut pénétrant : échange pendant l'incantation (IV, G8, CGW) `[V]`. Murs de glace aux quatre côtés ou aux quatre coins, recul par paires (les quatre guides) ; recul non annulable (CGW, BM), de 21 unités (BM) ; cercle central mortel (CGW) ; coup à partager à deux à l'arrivée (IV, G8, CGW) `[V]`. NS dit qu'on meurt si on est seul contre le mur : c'est l'effet du coup à partager.
- Fissures et coups de pied : cercle ou anneau, demi-arène, puis l'inverse (IV, G8, CGW, NS) `[V]` ; deux places sûres opposées, mieux vaut le coup de pied que la fissure (IV) `[R]`. G8 les lit sur les traits courts `[R]` : omis.
- Démolition archaïque : équipes ouest et est (IV, G8) `[V]`. Augure qui retire les murs (IV, CGW, BM), puis second Uppercut (CGW, BM, G8) `[V]`.
- Invocation d'éclairs et Combo mixte : orbes 1, 3, 5, 7 et joueurs 2, 4, 6, 8, marques bleues pour les autres (IV, G8, CGW, PF) ; tours 6, 8, 2, 4 (IV, G8, CGW, PF, BM) ; coups 2, 4, 6, 8 ; glace à l'opposé du groupe `[V]` et de la tour, le groupe au-delà du centre, à hauteur du cercle intérieur (IV) `[R]`. La glace a un rayon de 20, celui de l'arène (données, BM) : depuis le mur, elle atteint encore le centre. Tour vide : tout le groupe meurt (G8), dégâts massifs et malus (CGW). Trois méthodes au moins pour les déplacements (IV, PF) : la fiche renvoie au groupe.
- Double esprit démoniaque : au hasard, plus rapide (IV, G8, CGW, NS) `[V]`.
- Charybde et Comète : tourbillons aux côtés ou aux coins, rochers aux autres places, deux fendus (IV, G8, CGW) `[V]`. Éclair sur les quatre plus proches, Bile de bête sur le plus éloigné, à quatre sur un rocher fendu (IV, CGW, BM) ; deux fois, avec échange (les quatre guides) `[V]` ; cônes écartés vers les tourbillons (CGW, G8) `[V]` ; premier rocher fendu depuis le nord, sens horaire (IV, G8) `[V]`. Qui commence aux éclairs : les DPS (IV, PF, NS), les tanks et soigneurs (G8) ; la fiche dit « convenu ».
- Météore écliptique : rocher intact sans marque, puis s'éloigner (IV, G8, CGW, NS) ; Furie de bête (IV, G8, CGW) `[V]`.
- Retour : Mort double, recul par paires, fissures, Double sort feu et glace (IV, G8, CGW) `[V]` ; toujours feu et glace (CGW), probablement (G8).
- Combo chimérique : ordre 1, 2, 3, 4 (IV, G8, CGW, PF) `[V]` ; joueurs les plus éloignés (CGW, G8) ou au hasard (IV) : la fiche dit « souvent ». 1 et 2 au bord de deux côtés, 3 et 4 les remplacent, le reste à l'opposé (G8, PF ; IV place les 1 et 3 au nord et fait remplacer par 2 et 4) `[V]` pour le principe ; le côté dépend du groupe. Coups enflammés : à partager à quatre (IV, G8, CGW, BM), puis demi-arène ; avant, attirer vers le bord puis passer derrière ; arrière, passer de l'autre côté du boss (IV ; G8 aussi, mais en disant de le tourner vers le bord, ce qui enverrait le coup sur l'arène : la fiche suit IV). Les deux dernières glaces tombent environ 1 s et 4 s après le saut (BM) et atteignent le centre : « sans aller jusqu'au centre » est une déduction, aucun guide ne le dit `[?]`. 3 remplace 1 : aussi NS. Exemple de places de la fiche : G8 `[R]`.
- Fin : Double sort, Augure, Double sort, Mort double, Double sort, Augure, puis Désintégration (IV, G8, BM ; CGW sans le détail) `[V]`, vers 9 min 58 s (IV) `[R]`.

Schémas : la distance des tourbillons et des rochers au centre (14 unités), l'ordre des rochers fendus et les places des joueurs sont indicatifs `[?]`.
