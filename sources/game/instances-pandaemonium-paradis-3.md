# Sources — fiche d'instance : troisième combat du Paradis du Pandæmonium

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Troisième des quatre combats du dernier palier du Pandæmonium, le raid à 8 joueurs d'Endwalker (niveau 90, patch 6.4). Un seul adversaire, dans une arène ronde.

**`SPOILER`** : ce fichier nomme le combat, le boss et des quêtes de la série. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Anabaseios: The Eleventh Circle | https://ffxiv.consolegameswiki.com/wiki/Anabaseios:_The_Eleventh_Circle (`action=raw`) | 2027-01-01 | combat de 6.4 | Attaques du normal, quête, butin |
| CGW — Anabaseios: The Eleventh Circle (Savage) | https://ffxiv.consolegameswiki.com/wiki/Anabaseios:_The_Eleventh_Circle_(Savage) (`action=raw`) | 2027-01-01 | 6.4, Écho de 20 % à jour | Déroulé complet du sadique |
| Icy Veins — The Eleventh Circle Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/the-eleventh-circle-normal-raid-guide | 2027-01-01 | 2023-05-19 (6.4) | Attaques et stratégie du normal |
| Icy Veins — The Eleventh Circle P11S (Savage) (Lyra) | https://www.icy-veins.com/ffxiv/the-eleventh-circle-savage-raid-guide | 2027-01-01 | 2023-06-13 (6.4) | Stratégie complète du sadique |
| Gamer Escape — FFXIV Endwalker Guide: Anabaseios: The Eleventh Circle | https://gamerescape.com/2023/05/25/ffxiv-endwalker-guide-anabaseios-the-eleventh-circle/ | 2027-01-01 | 2023-05-25 (6.4) | Déroulé du normal, dans l'ordre |
| Game8 — パンデモニウム天獄編3層（ノーマル） | https://game8.jp/ff14/529282 | 2027-01-01 | 6.4 | Normal, en japonais |
| Game8 — パンデモニウム零式天獄編3層 | https://game8.jp/ff14/532825 | 2027-01-01 | 6.4 | Sadique, en japonais : schémas décrits, chronologie |
| Aether PF Strats — P11S | https://www.thepfstrat.com/p11s | 2027-01-01 | 6.4 | Sadique : placements courants, en résumé |
| ffxiv_bossmod, modules P11NThemis et P11SThemis | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker | 2027-01-01 | 6.4 et suivants | Code d'un outil tiers, lu pour les formes, la taille de l'arène et l'ordre des attaques |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/e142dd574bd/ , `…/d10aca4942d/` | 2027-01-01 | 7.58 | Boss, conditions, butin en français |
| Lodestone — notes 6.4, 6.5, 6.57, 6.58, 7.0 (texte anglais) | adresses dans `sources/game/instances-pandaemonium-paradis-1.md` | 2027-01-01 | 6.4 à 7.0 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, Map, PlaceName, Quest, Action, Status, BNpcName, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/n5rb/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Non lu : la page de Tuufless sur ce combat (erreur 404) et les vidéos citées par les guides.

## paradis3-notes

Notes officielles `[O]`. L'histoire du palier (ajout, jetons, limites par semaine, Écho) est détaillée dans `sources/game/instances-pandaemonium-paradis-1.md#paradis1-notes` ; ce qui concerne ce combat :

- 6.4 : ajout du palier, 8 joueurs, 90 minutes. Jetons à échanger auprès de Mylenie, Labyrinthos (X:8.3 Y:27.6), ou de Djole, Radz-at-Han (X:10.3 Y:9.6). En sadique, niveau d'objet 640 ou plus pour ce combat ; il faut parler à Nemjiji, Labyrinthos (X:8.4 Y:27.4), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet.
- 6.5 : fin de la limite par semaine sur les récompenses du normal (sauf la fin du quatrième combat).
- 6.57, sadique : plus de limite par semaine, coffre toujours présent et entier, accès direct à n'importe quel combat du palier ; Écho à 10 %. 6.58 : Écho à 15 %. 7.0 : Écho à 20 % (PV, dégâts, soins), inscription par l'outil de mission.
- Aucune des cinq notes ne cite une retouche des mécaniques de ce combat.

État en 7.58 `[O]` : les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `HighEndDuty` à faux, `WeekRestriction` à 0 ; en sadique, InstanceContentBuff 6 (20 au départ, 0 par défaite), et la fiche du Lodestone indique l'Écho « utilisé par défaut ». Le champ `ReqInstance` du sadique vaut encore 30127, le premier combat sadique du palier : la note 6.57 annonce pourtant l'accès direct à chaque combat ; la fiche suit la note, et le rôle actuel de ce champ n'est pas connu `[?]`.

## paradis3-noms

Missions `[O]` (ContentFinderCondition) : 940 « Le Paradis du Pandæmonium - Tribunal » (*Anabaseios: The Eleventh Circle*), niveau 90, IL 615, dans la mission aléatoire des raids normaux ; 941, la même « (sadique) », IL 640. 8 joueurs, 90 minutes. Pas de Renforts (`sources/game/instances-pandaemonium-paradis-1.md#paradis1-noms` : aucune ligne de DawnContent pour le palier). Plafond d'équipement : `ItemLevelSync` à 0, mais le niveau 90 plafonne à 660 (ParamGrow, `ItemLevelSync`).

Adversaire : « Vaincre Thémis » (*Defeat Themis*, InstanceContentTextData 37000, BNpcName 12388), le même dans les deux versions, et la fiche du Lodestone le nomme aussi `[O]`. `SPOILER` : c'est un personnage de la série, et la description officielle raconte pourquoi on le combat.

Ce que la fiche tait ou masque :

- le titre de la mission et le nom du boss, masqués par les champs prévus ;
- la quête « Ennemi malgré lui » (*The Emissary's Judgment*, 70294), son PNJ (Lahabrea) et son lieu (Maternité démoniaque) ;
- le nom de l'arène, « Prétoire des Quatorze » (*The Chamber of Fourteen*) ;
- le nom anglais de « Médiation » (*Emissary's Will*), qui dit qui est le boss : l'attaque est donnée en français seul.

Déblocage du normal :

- La série commence par « “Tous les démons” » (70011), Nemjiji, Vieille Sharlayan, et le palier par « Le dévoreur d'âmes » (*Eater of Souls*, 70292), Ruissenaud, Labyrinthos, après la fin du deuxième palier `[V]` (voir le fichier du premier combat).
- 70292 ouvre la mission 30126 (premier combat), 70293 la 30128 (deuxième), 70294 la 30130 (celui-ci) ; chacune demande la précédente `[O]`. CGW et Gamer Escape nomment la même quête pour ce combat `[V]`. Icy Veins cite « Pandaemonium Awakens », qui ouvre en fait le deuxième combat : erreur.

Déblocage du sadique : aucune des quêtes du palier (70292 à 70296) ne porte la mission 30131 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Nemjiji `[O]`, après « Rétrospections » (*Guided by the Past*, 70296), la quête qui suit le quatrième combat normal (CGW) `[R]`. Aucun sadique des paliers antérieurs n'est exigé (CGW, page du palier, lue pour le premier combat) `[R]`.

Carte `[O]` : n5rb/00, SizeFactor 400, un disque clair centré, de rayon 4,4 % de l'image, soit 23 unités. ffxiv_bossmod donne une arène de rayon 20 dans les deux versions `[R]` : en sadique, c'est la place du mur bleu mortel (CGW). Aucune source lue ne dit ce que fait le bord en normal : la fiche dit seulement « près du bord ». BM traite un recul au-delà de 18,5 unités comme dangereux `[R]`.

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Eunomia | Eunomia | 33250, 33323 | toute l'arène |
| Diké | Dike | 33251 à 33253, 33325 à 33330 | les deux tanks |
| Styx | Styx | 33243, 33244, 33303, 33304 | cercle à partager, rayon 6 |
| Partage et décision | Divisive Ruling | 33203 à 33205, 33237 à 33239, 33306 à 33308 | ligne de 46, large de 16 |
| Partage et annulation | Divisive Overruling | 33260 à 33262, 34739 à 34741 | ligne de 46, large de 16 |
| Explosion sacrée | Divine Ruination | 33206, 33240, 33263, 33309 | même ligne, large de 26 |
| Onde des ténèbres | Ripples of Gloom | 33207, 33208, 33241, 33242, 33264, 33265, 33310, 33311 | les deux côtés, larges de 16 |
| Médiation Lumière-Ténèbres | Dark and Light | 33219, 33278 | — |
| Pentacles de dissonance | Sigils of Discord | 33220 | — |
| Katakrisis | Katakrisis | 33221, 33222, 33279 à 33281, 34704 | dégâts de déséquilibre |
| Médiation | Emissary's Will | 33223, 33282 | toute l'arène |
| Diné | Dineis | 34597, 34598 | cercle, rayon 4 |
| Rejet et décision | Dismissal Ruling | 33272 à 33275 | recul |
| Rejet et annulation | Dismissal Overruling | 34692 à 34695 | recul |
| Chatoiement interne / Obscurité externe | Inner Light / Outer Dark | 34547, 34548, 34696, 34697 | cercle de 13 / anneau |
| Maintien et décision | Upheld Ruling | 33209, 33210, 34766 à 34769, 33312, 33313 | cercle de 6 (doré) ou de 13 (violet) |
| Maintien et annulation | Upheld Overruling | 33266, 33267, 34771, 34772 | cercle de 6 ou de 13 |
| Éclat de lumière / Cercle ténébreux | Lightburst / Dark Perimeter | 33213, 33214, 33270, 33271, 33316, 33317 | cercle de 13 / anneau |
| Fantasmagorie des préceptes | Shadowed Messengers | 33236, 33305 | doubles du boss |
| Lumière aveuglante | Blinding Light | 33248, 33249, 33321, 33322 | cercle, rayon 6 |
| Jugement et annulation | Jury Overruling | 33254 à 33257 | ligne de 50, large de 8 |
| Chatoiement illusoire / Obscurité illusoire | Illusory Glare / Illusory Gloom | 33258, 33259 | cercle de 5 / anneau jusqu'à 9 |
| Ligne additionnelle / Peine complémentaire | Inevitable Law / Inevitable Sentence | 33276, 33277 | à partager, rayon 6 / 3 |
| Déploiement arcanique | Arcane Revelation | 33293 à 33296 | — |
| Arkhé | Arche | 33299, 33300 | ligne de 50, large de 10 |
| Déflagration éthérée | Unlucky Lot | 33301, 33302 | cercle, rayon 15 |
| Flux lumineux | Lightstream | 33283, 33287, 33288 | ligne de 50, large de 10 |
| Flux sombre | Dark Current | 33284, 33289, 33290 | cercle, rayon 8 |
| Fantasmagorie des lois | Letter of the Law | 34770 | — |
| Double déploiement arcanique | Twofold Revelation | 33297, 33298 | — |
| Onde pénale | Heart of Judgment | 33318 | tours de rayon 4 |
| Médiation ultime | Ultimate Verdict | 33324 | toute l'arène, 10 s d'incantation |

Les anneaux n'ont pas de rayon intérieur dans les données : 8 pour ceux du boss, 2 pour ceux laissés par les joueurs (ffxiv_bossmod) `[R]`. En normal, un commentaire de BM donne 10 pour « Obscurité externe », son code 8 : la fiche retient 8.

États `[O]` (Status 3553 à 3556, 3559) : sans harmonisation avec l'autre élément, « la médiation sera fatale » ; « Marque de disharmonie » (*Polarizing*) donne des dégâts périodiques.

Compétences de joueur `[O]` : Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559), Provocation (*Provoke*, 7533).

Butin (Lodestone) `[O]` : normal, 20 mémoquartz poétiques et des jetons « … rouillés du Paradis » ; sadique, 30 mémoquartz poétiques, un « Codex du Paradis - Tome 3 » et un coffre avec l'équipement de l'Élévation pour le torse et pour les jambes, niveau d'objet 660.

## paradis3-normal

CGW = Console Games Wiki, IV = Icy Veins, GE = Gamer Escape, G8 = Game8, BM = ffxiv_bossmod.

- Eunomia : dégâts sur tous et saignement (les quatre guides) `[V]`.
- Couleurs : anneaux violets ou dorés autour du boss, violet près et doré loin (CGW) ; halo au-dessus de lui (GE), élément dans son bâton (IV, G8) ; même effet pour chaque attaque chez les quatre `[V]`.
- Partage et décision : ligne, puis les côtés (violet) ou une ligne plus large (doré) (les quatre) `[V]`. Le premier est toujours violet (GE) `[R]` : omis.
- Médiation Lumière-Ténèbres : deux cercles, aller dans la couleur opposée à sa marque (les quatre ; l'infobulle des états le confirme) `[V]` ; ouest et est (IV, BM : centres à 12 unités, rayon 8) `[V]`. Un commentaire de BM appelle « light » le cercle où vont les porteurs de la marque de lumière : c'est un nom interne, la fiche suit les guides et le jeu, et ne dit pas quelle couleur est de quel côté. Diné : deux séries de petites zones (CGW, GE), rester groupés (CGW, IV, G8) `[V]`. Médiation : mort dans le mauvais cercle ou dehors (IV, GE, G8) `[V]`.
- Rejet et décision : recul depuis le centre, puis anneau (violet) ou cercle (doré) (les quatre) `[V]` ; recul de 11, cercle doré de 13 : il faut encore s'éloigner (BM, données) `[R]` ; annulable (CGW, IV, GE) `[V]`. Deux fois de suite, une de chaque (IV) `[R]`. « Restez près du boss » avant le recul est déduit de la distance et de la taille de l'arène.
- Diké : un coup lourd sur chaque tank (les quatre) `[V]`.
- Cercles avec recul : rester dans le cercle (IV, GE, G8) `[V]`. Se placer côté boss : calcul d'après BM (le cercle va de 4 à 20 unités du centre, le recul est de 11) `[R]`.
- Maintien et décision, violet : grand cercle sur un tank, puis anneau à l'endroit du saut (les quatre) `[V]` ; le lien ne se casse pas (CGW) et sa longueur n'importe pas (GE) `[V]`. « Vers le centre » pour le tank vient des guides du sadique (IV, G8) ; en normal, GE laisse le choix. Doré : à partager, puis s'éloigner (les quatre) `[V]`. Le premier est violet, le second doré (GE) `[R]`.
- Styx : coup à partager répété (les quatre), cinq coups (GE, BM) `[V]`.
- Troisième retour des cercles : Partage puis Rejet (GE ; G8 décrit les deux sans leur ordre ; IV, avec une coquille sur le second nom) `[V]`. Puis Diké, Diné, Partage, Maintien, Eunomia (IV, GE) `[V]`.
- Fantasmagorie des préceptes : deux doubles sur deux bords perpendiculaires, un de chaque couleur ; éviter la croix, puis entrer dans la ligne violette (les quatre) ; aux coins d'abord, doubles sur les côtés (CGW) ; près du bord (IV, CGW ; G8 : le milieu n'est pas sûr) `[V]`.
- Lumière aveuglante : cercles sur tous, avant le recul (GE, IV ; CGW et G8 sans l'ordre) `[V]`. Puis Rejet et Styx (IV, GE) `[V]`.
- Suite : Diné, Partage, Maintien, Eunomia (GE) ; le combat se répète (IV, GE), probablement depuis les cercles (GE, qui le dit « likely ») `[R]`.

Schémas : la place des doubles hors de l'arène et celles des joueurs sont indicatives `[?]`.

## paradis3-sadique

IV, G8, CGW, BM comme ci-dessus ; PF = Aether PF Strats. « Les quatre » : IV, G8, CGW et BM.

- Mur bleu mortel (CGW) `[R]` ; places d'horloge, équipes et paires (IV, CGW, PF, G8) `[V]`. Après chaque attaque colorée : doré, deux coups à partager à quatre sur les soigneurs ; violet, quatre coups à deux (les quatre) `[V]`, sur les DPS (CGW, BM) ou sur les DPS ou les autres (IV) : la fiche dit « par paires ». Une erreur affaiblit les dégâts infligés (CGW) `[R]`.
- Diké : deux coups sur les deux premiers de l'inimitié, échange entre les deux (CGW, IV, G8, BM) `[V]`.
- Jugement et annulation : ligne sur chacun ; doré, cercle à chaque place puis équipes ; violet, anneau dont le milieu est sûr puis paires (les quatre) `[V]`. Qui bouge en violet : les tanks et soigneurs (IV, PF, dans des sens opposés) ou les DPS (G8) : la fiche dit « convenez ».
- Maintien et annulation : violet, tank au centre, les autres au-delà du cercle du boss (IV, G8, CGW), mortel pour les autres (CGW, G8) ; doré, tous au centre puis dehors par équipes (IV, G8, CGW) `[V]`.
- Partage et annulation : comme en normal, avec le partage (les quatre) `[V]`.
- Styx : 5, 6, 7 puis 8 coups (les quatre) `[V]`. Cible : un soigneur (IV) ou un joueur au hasard (CGW) : omis.
- Déploiement arcanique, panneaux : ceux de la couleur du boss tirent (les quatre) ; recul annulable (CGW, IV), puis couleur (les quatre) `[V]`. Deux coins opposés sûrs (IV ; G8 fait partir de l'ouest et de l'est vers la place sûre) `[V]`. CGW situe les panneaux sur deux « cardinaux » voisins, avec l'ordre violet-doré-doré-violet : avec des lignes droites, ce placement donnerait des places sûres sur les côtés ; les lignes suivent sans doute les diagonales dessinées au sol `[?]`. Pas de schéma.
- Fantasmagorie des préceptes : doubles dans deux coins voisins (CGW ; IV et G8 font attendre à l'ouest et à l'est) ; croix, ligne violette, puis ligne du boss et sa couleur (les quatre), à finir avant les liens (IV, BM) ; boss tourné vers le double doré (CGW, IV) `[V]`. Seconde paire de doubles : lien violet au nord, à portée de corps à corps (IV), les autres au centre (IV, G8 ; CGW sans le nord), un peu au sud (G8) ; puis tous vers le tank (IV, CGW) ; Jugement aussitôt (les quatre) `[V]`.
- Flux lumineux : trois orbes, sud, nord-est, nord-ouest (IV, G8) ; flèches orange dans le sens horaire, bleues dans l'autre (CGW) ; orbe isolé pris comme nord, bleu : ouest, orange : est (CGW), même résultat que l'exemple d'IV `[V]`. BM : sept tirs, 10 degrés à chaque fois, soit 60 degrés ; le schéma vérifie que l'ouest reste libre dans l'exemple. Puis Partage, équipes à gauche et à droite face au boss (CGW, IV) `[V]` ; G8 dit la même chose vu depuis la place sûre.
- Liens : une couleur, loin ; deux couleurs, près (IV, CGW, G8) `[V]` ; environ 20 unités au moins, 7 au plus (BM) `[R]`. Chaque lien unit un DPS à un tank ou à un soigneur (CGW, IV). Deux méthodes de placement (IV : par lien ou par marque ; PF ; G8) : la fiche renvoie au groupe.
- Orbes : ceux de la couleur du boss explosent, rayon 15 ; aller à l'autre couleur ; tourner dans le sens horaire si besoin (IV, CGW, G8) `[V]`.
- Jugement et Partage avec les liens (les quatre) `[V]`. En violet, les liens courts restent ensemble et les liens longs se croisent entre eux (G8) `[R]`, toujours un DPS avec un tank ou un soigneur, puisque le coup vise les DPS (CGW, BM). Médiation tue les porteurs de la marque (CGW, IV) `[V]`. Styx à sept coups, puis Diké (les quatre) `[V]`.
- Flux sombre : trois cercles en ligne, nord-sud ou est-ouest, qui tournent dans le sens des arcs roses (CGW, IV, G8, BM) ; équipes de chaque côté, écartées (IV, CGW, G8) `[V]`. Rotation de 22,5 degrés, huit explosions (BM) `[R]`. Puis Jugement, Maintien, Partage, Eunomia (les quatre) `[V]`.
- Fantasmagorie des lois : orbes et panneaux de la couleur du boss explosent (CGW, G8, BM) `[V]`. IV écrit que la couleur annoncée est la sûre : isolé et contraire aux données relevées par BM, écarté. Tank au lien violet à l'orbe opposé, puis au centre ; groupe loin du centre, puis au centre (IV, G8, CGW, PF), du côté opposé au point de départ (IV) `[V]`. Tours aux quatre coins, deux joueurs chacune (les quatre ; BM : à 11,5 unités du centre) `[V]` ; une tour vide blesse tout le groupe, deux le tuent (CGW) `[R]`. Doubles en croix, ligne violette, Rejet, puis couleur (les quatre) ; Styx à huit coups (CGW, IV, G8, BM) `[V]`.
- Fin : Flux lumineux, Partage, Diké, Jugement, Eunomia, Médiation ultime (CGW, IV, BM ; G8) `[V]`. Fin du temps vers 11 min 15 s (IV) `[R]`.

Schémas : la place des doubles, des orbes et des joueurs est indicative `[?]`.
