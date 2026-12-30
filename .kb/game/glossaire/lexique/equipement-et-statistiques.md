---
id: game.glossaire.lexique.equipement-et-statistiques
titre: Lexique — équipement et statistiques
type: glossaire
resume: 'IL, matéria, sertissage et statistiques (Coups nets, Vivacité, Célérité…) : les mots de l''équipement.'
tags: [glossaire, équipement, statistiques]
publics: [tous]
patch: '7.58'
maj: 2026-12-30
fiabilite: R
sources: [sources/game/equipement.md#formules, sources/game/equipement.md#materia, sources/ffxiv-base-de-connaissances.md#11, sources/game/roles.md#lexique, sources/game/audit-guides-roles.md#glossaire]
liens: [game.roles.notions-de-combat.statistiques, game.roles.notions-de-combat.marches-de-statistiques, game.systemes.materias.plafond-par-piece, game.roles.notions-de-combat.materias, game.glossaire.lexique.carrefour]
---

| FR | EN | Sens |
|---|---|---|
| Niveau d'objet (IL) | *Item Level* (iLvl) | Puissance de l'équipement `[O]` |
| Sertissage | *Materia Melding* | Insérer une matéria `[O]` |
| Critique | *Critical Hit* | Statistique `[O]` |
| Coups nets (dit aussi « coup direct ») | *Direct Hit Rate* | Statistique `[O]` |
| Détermination | *Determination* | Statistique `[O]` |
| Vivacité | *Skill Speed* | Statistique `[O]` ; vitesse des techniques d'arme `[M]` |
| Célérité | *Spell Speed* | Statistique `[O]` ; vitesse des sorts `[M]` |
| Ténacité | *Tenacity* | Statistique `[O]` ; du tank `[M]` |
| Piété | *Piety* | Statistique `[O]` ; du soigneur `[M]` |
| Palier de vitesse | *skill speed tier*, *GCD speed* | Délai entre deux actions qu'un job vise (2,50 s, 2,46 s…) en réglant sa Vivacité ou sa Célérité `[R]` |
| Plafond | *cap*, *overcap* (le dépasser) | Maximum d'une statistique sur une pièce ; au-delà, la valeur passe au rouge au sertissage et le surplus est perdu `[R]` |
| Marche | *tier*, *stat tiering* | Seuil de points à partir duquel l'effet d'une statistique augmente, le jeu arrondissant vers le bas `[R]` |

`[O]` : nom français lu dans les données du jeu (XIVAPI v2, `language=fr`, 2026-12-29) : feuille `BaseParam` 27, 22, 44, 45, 46, 19, 6 ; « Niveau d'objet » (`Addon` 5433) ; « Sertissage » (`Addon` 4420), « Sertissage de matéria » (`GeneralAction` 12). Le jeu distingue Vivacité et Célérité ; la base disait « vivacité » pour les deux. Ce que fait chaque statistique n'est pas dans ces feuilles : `[M]`. Le sigle IL et l'anglais *iLvl* viennent du glossaire du dossier de recherche `[R]`.

Palier de vitesse, plafond, marche `[R]` : sens relu le 2026-12-30 (The Balance, guides des tanks ; Console Games Wiki, *Materia* ; Allagan Studies), voir `sources/game/equipement.md`. Les trois mots français sont ceux que la base a choisis ; ils ne viennent pas du jeu. Détail : [[game.roles.notions-de-combat.marches-de-statistiques]], [[game.systemes.materias.plafond-par-piece]].

Détail : [[game.roles.notions-de-combat.statistiques]], [[game.roles.notions-de-combat.materias]]. Sommaire : [[game.glossaire.lexique.carrefour]].
