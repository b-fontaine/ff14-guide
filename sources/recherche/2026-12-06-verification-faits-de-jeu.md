# Vérification indépendante des faits de jeu — 2026-12-06

Vérificateur en lecture seule, n'ayant rédigé aucune note. Référence : données du jeu via XIVAPI v2, version 7.58x1.
Périmètre : `.kb/game/` systemes, reliques, vol, extensions, guides. Scripts : `/tmp/claude-1000/s/567080810307/scratchpad/verif-faits/` (`cmp1.py` courants, `cmp2.py` quêtes à courant, `cmp3.py` donjons/défis/raids, `cmp4.py` donjons optionnels).
Consigné par la session principale à partir du rapport remis par le vérificateur.

## Taux d'exactitude

| Catégorie | Faits contrôlés | Erreurs de fond | Écarts de précision | Exactitude |
|---|---|---|---|---|
| Quêtes de déblocage de systèmes | ≈ 215 quêtes, ≈ 950 faits | 12 lignes | ≈ 8 coordonnées | ≈ 98 % |
| Courants éthérés de terrain, 18 zones ShB/EW/DT | 108 coordonnées | 5 | 30 de 0,11 à 0,16 | 73/108 à ±0,1 ; 103/108 à ±0,2 |
| Quêtes à courant, mêmes zones | 90 quêtes | 0 | 7 coordonnées | 100 % hors arrondi |
| Donjons, défis, raids | 221 lignes + 15 paliers de raids | 0 | 0 | 100 % |
| Faits annexes (≈ 760 noms de montures, grades, prix, niveaux d'objet) | ≈ 850 | 5 | 0 | ≈ 99 % |

Sur plus de 1 100 noms (FR et EN) de quêtes, donjons, défis, raids et montures : aucune invention trouvée.
Les écarts de 0,11 à 0,16 vont tous dans le même sens (notes plus basses de ≈ 0,1) : valeurs tronquées au lieu d'être arrondies.

## Erreurs à corriger (chemins sous `.kb/game/`)

### Courants à plus de 0,2 d'écart

| Fichier:ligne | Écrit | Données du jeu | Correction |
|---|---|---|---|
| `vol/dawntrail/living-memory.md:35` (courant 8) | X:37.7 Y:10.7 | AetherCurrent 2818486, Level 10509607 : 27.81, 10.70 | X:27.8 Y:10.7 |
| `vol/dawntrail/yak-tel.md:29` (courant 4) | X:17.5 Y:6.7 | AetherCurrent 2818439, Level 10509548 : 17.80, 6.45 | X:17.8 Y:6.4 |
| `vol/shadowbringers/amh-araeng.md:28` (courant 4) | X:30.3 Y:10.4 | AetherCurrent 2818253, Level 7936870 : 30.43, 11.02 | X:30.4 Y:11.0 |
| `vol/shadowbringers/tempest.md:27` (courant 1, étiqueté `[V]`) | X:5.3 Y:19.4 (wiki et TheGamer concordent) | AetherCurrent 2818307, Level 7936997 : 6.00, 19.54 | Donner les deux valeurs, étiqueter `[?]` : la donnée du jeu a peut-être gardé une ancienne position (emplacements ajustés au patch 6.0) ; à contrôler en jeu |
| `vol/shadowbringers/tempest.md:30` (courant 4) | X:29.1 Y:7.2 | AetherCurrent 2818298, Level 7936970 : 28.67, 7.17 | X:28.7 Y:7.2 |

### Coordonnées tronquées (écart 0,11 à 0,16) : à recalculer et arrondir au dixième

Courants de terrain, fichiers `vol/` et lignes :
- ShB : `amh-araeng` 25 ; `il-mheg` 25, 28 ; `kholusia` 28 ; `tempest` 29.
- EW : `garlemald` 25 ; `thavnair` 26, 28.
- DT : `heritage-found` 27, 30, 33, 34 ; `kozamauka` 27, 34, 35 ; `living-memory` 32, 33 ; `shaaloani` 26, 32, 34 ; `urqopacha` 28, 30, 32, 33, 34 ; `yak-tel` 26, 27, 30, 31, 34.

Départs de quêtes à courant : `amh-araeng.md` 39, 41, 42 ; `kholusia.md` 38, 39, 41 ; `lakeland.md` 41.

Les valeurs exactes sont à relire dans les sorties de `cmp1.py` et `cmp2.py` ou à recalculer (formule dans `sources/game/vol-1.md`).

### Autres erreurs de fond

| Fichier:ligne | Écrit | Données du jeu | Correction |
|---|---|---|---|
| `systemes/montures/epopee-et-quetes.md:25` | trois fois « À chacun sa monture (Limsa Lominsa) » | Quest 66238 « (Ul'dah) », 66237 « (Limsa Lominsa) », 66236 « (Gridania) » | Immortels → (Ul'dah) ; Deux Vipères → (Gridania) |
| `systemes/bozja/deblocage.md:19` | « niveau 80 » | Quest 69477 : niveau 71 (Marsak, Gangos X:6.5 Y:5.8) | niveau 71 |
| `systemes/reconstruction-doma/deblocage.md:16` | Kozakura X:5.5 Y:5.7 | Quest 68622, ENpcResident 1024791 : 7.22, 7.38 | X:7.2 Y:7.4 |
| `systemes/carnet-exploration/extensions-et-outils.md:19` | *Sights of the North*, niveau 50 | Quest 67643 : niveau 52 | niveau 52 |
| `systemes/raids/liste-raids-a-8-anciens.md:27` | Urianger X:6 Y:4 | Quest 66695 : 6.07, 5.00 | X:6.1 Y:5.0 |
| `extensions/endwalker/deblocages.md:37` | quête *Bitter Cold* | Quest 70115 : EN « Bitter Snow », FR « La bête venue du froid » (Shirabaht, Radz-at-Han X:7.8 Y:9.4) | *Bitter Snow*, ajouter le nom FR |
| `systemes/housing/quartiers-et-quetes.md:18` | Brumée : PNJ « Rerenasu… » | Quest 66750 : Ahctkoen, Basse-Noscea X:31.7 Y:20.3, niveau 5 | PNJ Ahctkoen, Basse-Noscea, niveau 5 |
| `systemes/housing/quartiers-et-quetes.md:19` | Lavandière : « Ferry Skipper… ou Romarique » | Quest 66748 : Margeria, Forêt centrale X:21.7 Y:21.9, niveau 10 | Margeria, niveau 10 |
| `systemes/housing/quartiers-et-quetes.md:20` | La Coupe : « Ivory Sparrow… » | Quest 66749 : Imme, Thanalan occidental X:26.1 Y:24.2, niveau 5 | Imme, niveau 5 |
| `systemes/housing/quartiers-et-quetes.md:21` | Shirogane : « Kimachi… » | Quest 68167 : Tsurubami, Kugane X:12.0 Y:9.9, niveau 61 | Tsurubami, niveau 61 |
| `systemes/housing/quartiers-et-quetes.md:22` | Empyrée : « Thomelin… » | Quest 69708 : Gondelimbaud, Ishgard - L'Assise X:10.0 Y:11.8, niveau 60 | Gondelimbaud, niveau 60 |
| `systemes/grandes-compagnies/approvisionnement-et-livraisons.md:32` | « Sergent 3e classe » | GCRank ligne 5 : « adjudant » (= *Sergeant Third Class*) | « adjudant » |
| `systemes/gold-saucer/deblocage-et-points.md:18` | « niveau requis non précisé » | Quest 65970 : niveau 15 | niveau 15 `[O]` |
| `systemes/carnet-exploration/extensions-et-outils.md:25` | doute `[?]` | Quest 70542 *Sights of the West* = « L'exploratrice du sud du nouveau continent » ; 70543 *Sights of the West and Beyond* = « …du nord du nouveau continent » | lever le `[?]` |

### Coordonnées arrondies à l'entier

| Fichier:ligne | Écrit | Données | Correction |
|---|---|---|---|
| `systemes/montures/premier-chocobo.md:33` | Swift Ryder X:8 Y:8 | 8.41, 8.95 | X:8.4 Y:8.9 |
| `systemes/montures/premier-chocobo.md:31` | Vorsaile Heuloix X:9 Y:11 | 9.74, 11.15 | X:9.7 Y:11.1 |
| `systemes/escouades/debloquer.md:29` | officier Maelstrom X:13 Y:12 | 13.17, 12.74 | X:13.2 Y:12.7 |
| `systemes/gold-saucer/cactpot.md:17` | Mini Cactpot X:5 Y:6 | 5.14, 6.57 | X:5.1 Y:6.5 |
| `systemes/gold-saucer/cactpot.md:24` | Jumbo Cactpot X:8 Y:5 | 8.58, 5.94 | X:8.5 Y:5.9 |
| `reliques/armes-anima/animated-awoken.md:17` | Syndony X:22 Y:5 | ENpcResident 1016289 : 22.66, 5.89 | X:22.6 Y:5.8 |

Écarts de 0,11 à 0,16 : `reliques/armes-zodiaque/zenith.md:17` et `atma.md:15` (Gerolt X:30.2 → 30.3) ; `systemes/carnets-hebdomadaires/carnet-d-objectifs.md:19` (X:11.4 → 11.5) ; `systemes/chasse/monnaies-et-recompenses.md:24` (J'lakshai X:11.8 → 12.0) ; `systemes/carnet-exploration/extensions-et-outils.md:22` (Babeth Ironheart Y:16.8 → 16.9).

### Noms traduits à la main au lieu du nom officiel

| Fichier:ligne | Écrit | Officiel (données) |
|---|---|---|
| `systemes/felicite-insulaire/greniers-et-monnaies.md:20-21` ; `systemes/teintures/types-et-prix.md:20` | « Cauris de marins », « Cauris d'insulaire », « 500 cauris » | Item 37549 « Assignat insulaire azur » (*Seafarer's Cowrie*) ; Item 37550 « Assignat insulaire émeraude » (*Islander's Cowrie*) |
| `systemes/carnets-hebdomadaires/carnet-d-objectifs.md:19`, `systemes/escouades/debloquer.md:22,30`, `systemes/estheticien/deblocage-et-sonnette.md:18`, `systemes/grandes-compagnies/choisir.md:22`, `systemes/montures/premier-chocobo.md:32` | « Ponts d'en haut », « Pont supérieur », « Ponts supérieurs » | « Limsa Lominsa - Le Tillac » |
| `systemes/recyclage/deblocage.md:18` | « Pas de Thal » | « Ul'dah - Faubourg de Thal » |
| `systemes/escouades/debloquer.md:32`, `systemes/grandes-compagnies/choisir.md:24`, `systemes/montures/premier-chocobo.md:33` | « Marches de Nald » | « Ul'dah - Faubourg de Nald » |
| `systemes/chasse/deblocage.md:27-29` | PNJ « Hume Lout », « Diminutive Gleaner » | « Hume robuste », « Lalafell menu » |

Quêtes citées en anglais dont le nom français est dans les données : *Sylph-management* = « Le danger des Sylphes » ; *Litany of Peace* = « Un chant pour l'avenir » ; *Every Little Thing She Does Is Mahjong* = « Les tuiles font le mur » ; *Bottled Fantasy* = « Une décoction miraculeuse » ; *The Ultimate Weapon* = « L'ultime passe d'armes ».

Typographie : « Tam-Tara », « Toto-Rak » ont un demi-cadratin dans les données (écart mineur).

## Faits douteux non tranchés

- `systemes/grandes-compagnies/grades-et-promotions.md:23-33` : la colonne des sceaux semble décalée d'un rang par rapport à `GrandCompanyRank.RequiredSeals` ; le total « 44 000 » est à vérifier en jeu. Étiqueter `[?]`.
- `extensions/endwalker/equipement.md:5,23,28` : Credendum « IL 660 » ; dans les données 55 pièces à 650 et 45 à 660 → « IL 650-660 ». `extensions/shadowbringers/equipement.md:5,21` : Cryptlurker « IL 530 » ; 80 pièces à 520 et 20 à 530 → « IL 520-530 ».
- `systemes/donjons/liste-stormblood.md:40` : série « Conte des quatre animaux sacrés » introuvable dans les données ; déjà `[?]`, à supprimer ou sourcer.
- `reliques/armes-zodiaque/animus.md:16` : *Trials of the Braves* est donnée par Jalzahn (Forêt du nord X:29.6 Y:19.7), pas par G'jusana ; phrase ambiguë à réécrire.

## Jugement d'ensemble

1. Noms de quêtes, donjons, défis, raids et montures très fiables.
2. Faits chiffrés exacts presque partout ; 12 erreurs de fond isolées, dont 5 lignes de logement à reprendre en bloc.
3. Coordonnées de courants et de PNJ : point faible (troncature systématique, quelques arrondis à l'entier, 5 courants faux ou douteux dont un étiqueté `[V]`).
4. Défaut de méthode récurrent : noms de lieux et de monnaies traduits à la main.
5. Rien à jeter. Une fois ces corrections faites, les notes `vol/` ShB/EW/DT et les listes de donjons, défis et raids peuvent passer en `[V]`.

## Corrections appliquées

Appliquées le 2026-12-06 sur `.kb/game/systemes/`, `reliques/`, `vol/`, `extensions/` (le reste du rapport relève d'un autre lot). Règle d'arrondi : dixième le plus proche (demi vers le haut) ; le rapport donnait parfois la valeur tronquée (ex. Mini Cactpot Y:6.5 pour 6.57 → écrit 6.6). Toute correction issue des données du jeu porte `[O]`.

**Courants de terrain, 108 coordonnées recalculées** (AetherCurrent → Level, formule `vol-1.md`) dans les 18 notes `vol/shadowbringers`, `vol/endwalker`, `vol/dawntrail` : `[V]` si wiki et jeu concordent à ±0,1 (102), `[O]` sinon (5), `[?]` (1). Divergents : `living-memory` n°8 (X:37.7 → 27.8), n°5 (écart 0,2) ; `yak-tel` n°4 (17.8 / 6.5) ; `amh-araeng` n°4 (30.4 / 11.0) ; `tempest` n°4 (28.7 / 7.2) ; `tempest` n°1 `[?]` : wiki et TheGamer 5.3 / 19.4, jeu 6.0 / 19.5, non tranché. Les textes d'« Ordre conseillé » et de « Pièges » qui citent ces valeurs sont alignés ; `fiabilite` passée à `V` pour heritage-found, kozamauka, living-memory, shaaloani, urqopacha, yak-tel, amh-araeng, kholusia, lakeland.
**Départs de quêtes à courant** : 21 coordonnées arrondies (dont les 7 du rapport) dans `vol/` (amh-araeng, kholusia, lakeland, heritage-found, living-memory, garlemald, thavnair, ultima-thule, il-mheg).
**Autres erreurs de fond** : `montures/epopee-et-quetes`, `bozja/deblocage` (niv. 71, X:6.5 Y:5.8), `reconstruction-doma/deblocage`, `carnet-exploration/extensions-et-outils` (niv. 52 ; doute Dawntrail levé), `raids/liste-raids-a-8-anciens`, `extensions/endwalker/deblocages` (*Bitter Snow*), `housing/quartiers-et-quetes` (5 lignes, colonne Niv. ajoutée), `grandes-compagnies/approvisionnement-et-livraisons` (adjudant), `gold-saucer/deblocage-et-points` (niv. 15).
**Coordonnées arrondies** : `montures/premier-chocobo`, `escouades/debloquer`, `gold-saucer/cactpot`, `reliques/armes-anima/animated-awoken` (+ Ardashir, Rowena), `reliques/armes-zodiaque/zenith` et `atma`, `carnets-hebdomadaires/carnet-d-objectifs`, `chasse/monnaies-et-recompenses` et `chasse/deblocage`, `carnet-exploration/extensions-et-outils` ; en plus, relus dans les données : Syntgoht (`recyclage/deblocage`, X:14.1 Y:10.1), I'tolwann (`escouades/debloquer`).
**Noms officiels** : Le Tillac, Faubourg de Thal/Nald (et L'Entrepont pour *Lower Decks*) dans 13 fichiers dont `quetes-tribales`, `carnet-exploration/arr-1-a-40`, `extensions/*/deblocages`, `reliques/armes-manderville` ; assignats insulaires azur/émeraude (`felicite-insulaire` x4, `teintures/types-et-prix`) ; Hume robuste, Lalafell menu (`chasse/deblocage`) ; quêtes *Le danger des Sylphes*, *Un chant pour l'avenir*, *Les tuiles font le mur*, *Une décoction miraculeuse*, *L'ultime passe d'armes* (13 fichiers, y compris `vol/`).
**Faits douteux** : IL 650-660 (`extensions/endwalker/equipement`) et 520-530 (`extensions/shadowbringers/equipement`) ; sceaux de `grandes-compagnies/grades-et-promotions` étiquetés `[?]` ; série « Conte des quatre animaux sacrés » retirée de `donjons/liste-stormblood` ; phrase de `reliques/armes-zodiaque/animus` réécrite (Jalzahn, X:29.6 Y:19.7).
**Non appliqué** : demi-cadratin de « Tam-Tara » et « Toto-Rak » (écart mineur de typographie) ; les noms de PNJ anglais restants (ex. « Wing of Protection Scout », « Billebaut ») ne figurent pas au rapport, non vérifiés ; la colonne des sceaux des grades reste à contrôler en jeu ; `tempest` n°1 à départager en jeu. `systemes/montures/defis-extremes.md` (autre lot) : non modifié par ce lot, sauf peut-être sa ligne `sources` (ajout possible de ce rapport).
