---
id: game.artisanat.livraisons-personnalisees.clients
titre: "Commandes spéciales (livraisons personnalisées) — les 12 clients"
type: reference
resume: "Les douze clients, de Zhloe Aliapoh (3.55a) à Tiisol Ja (7.51), avec lieu, niveau de déblocage et quête d'ouverture en français."
tags: ["commandes-speciales", "livraisons-personnalisees", "clients", "zhloe", "nitowikwe", "tiisol-ja"]
publics: ["reprise", "niveau-max"]
patch: "7.58"
maj: 2026-12-29
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/artisanat.md#livraisons-personnalisees
  - sources/recherche/2026-12-06-rapport-deep-research.md#A08
  - sources/game/artisanat.md#verification-xivapi-du-2026-12-06
  - sources/game/actions-xivapi/quetes-diverses.csv
  - sources/game/audit-artisanat.md#general
liens: ["game.artisanat.livraisons-personnalisees.deblocage", "game.artisanat.livraisons-personnalisees.fonctionnement"]
---
Contexte : liste des 12 clients des commandes spéciales (*Custom Deliveries*). Les noms, lieux, coordonnées, niveaux de déblocage et quêtes d'ouverture viennent des données du jeu (XIVAPI v2, feuille `SatisfactionNpc`, version 7.58x1, 2026-12-06) [O] ; les numéros de patch viennent du wiki et du rapport de recherche A08 [R]. Le « niveau de déblocage » est le champ du jeu `LevelUnlock` (niveau du métier à partir duquel le client est proposé ; interprétation du champ `[?]`). Chaque client a 6 livraisons par semaine [O].

| Client | Patch | Niveau de déblocage | Lieu du client (carte de la zone) | Quête d'ouverture (FR, EN), donneur, niveau |
|---|---|---|---|---|
| Zhloe Aliapoh | 3.55a | 55 | Idyllée X:4.7 Y:6.8 | *Zhloe Aliapoh et ses commandes spéciales* (*Arms Wide Open*) — Geimlona, Idyllée X:5.8 Y:7.0, niv. 60 |
| M'naago | 4.1 | 60 | L'Étendue de Rhalgr X:14.7 Y:9.4 | *La nouvelle recrue de Rowena* (*None Forgotten, None Forsaken*) — Galiena, L'Étendue de Rhalgr X:9.8 Y:12.5, niv. 60 |
| Kurenai | 4.3 | 62 | Mer de Rubis X:28.4 Y:15.4 | *Kurenai et ses commandes spéciales* (*The Seaweed Is Always Greener*) — émissaire kojin, Kugane X:10.2 Y:10.0, niv. 62 |
| Adkiragh | 4.5 | 66 | Idyllée X:4.9 Y:6.6 | *Adkiragh et ses commandes spéciales* (*Between a Rock and the Hard Place*) — Geimlona, Idyllée X:5.8 Y:7.0, niv. 66 |
| Kai-Shirr | 5.1 | 70 | Eulmore X:12.3 Y:9.9 | *Kai-Shirr et ses commandes spéciales* (*Oh, Beehive Yourself*) — Kai-Shirr, Eulmore X:11.7 Y:11.8, niv. 70 |
| Ehll Tou | 5.3 | 70 | Azurée X:13.5 Y:11.2 | *Ehll Tou et ses commandes spéciales* (*O Crafter, My Crafter*) — Ehll Tou, Azurée X:13.5 Y:11.2, niv. 70 |
| Charlemend | 5.5 | 70 | Azurée X:8.9 Y:8.6 | *Le comte de Durendaire et ses commandes spéciales* (*You Can Count on It*) — Francel, Azurée X:11.1 Y:14.5, niv. 70 |
| Ameliance | 6.15 | 80 | Vieille Sharlayan X:15.7 Y:7.3 | *Ameliance et ses commandes spéciales* (*Of Mothers and Merchants*) — domestique, Vieille Sharlayan X:12.7 Y:9.7, niv. 80 |
| Anden | 6.3 | 80 | Il Mheg X:16.7 Y:33.9 | *L'enfeuillé doté de parole* (*That's So Anden*) — mouton au regard insistant, Cristarium X:9.3 Y:11.4, niv. 80 |
| Margrat | 6.5 | 80 | Le Labyrinthos X:20.4 Y:20.2 | *La complainte de la chercheuse* (*A Request of One's Own*) — Theopauldin, Vieille Sharlayan X:13.9 Y:15.1, niv. 80 |
| Nitowikwe | 7.15 | 90 | Shaaloani X:14.3 Y:19.4 | *Nitowikwe et ses commandes spéciales* (*Laying New Tracks*) — employée du chemin de fer, Tuliyollal X:14.1 Y:12.1, niv. 90 |
| Tiisol Ja | 7.51 | 90 | Tuliyollal X:15.2 Y:12.1 | *Tiisol Ja et ses commandes spéciales* (*Taco Time*) — Hhuki, Tuliyollal X:13.7 Y:12.2, niv. 90 |

Les coordonnées du client (champ `Level` du jeu) peuvent différer d'un dixième de celles du wiki. Anden et Nitowikwe, mal placés dans l'ancienne version de cette note, sont désormais lus dans le jeu : Anden X:16.7 Y:33.9 (Il Mheg), Nitowikwe X:14.3 Y:19.4 (Shaaloani).

Mirage au rang maximal : impossible avec M'naago, Ehll Tou et Tiisol Ja ; possible avec les neuf autres (confirmé : le champ d'indice de mirage vaut « aucun » pour ces trois clients dans le jeu) [O].

Prérequis et limites : [[game.artisanat.livraisons-personnalisees.deblocage]] ; règles : [[game.artisanat.livraisons-personnalisees.fonctionnement]].
