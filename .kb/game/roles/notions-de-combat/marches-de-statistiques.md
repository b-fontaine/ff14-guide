---
id: game.roles.notions-de-combat.marches-de-statistiques
titre: Les marches des statistiques
type: fiche
resume: "Le jeu arrondit vers le bas : une statistique n'agit que par marches, par exemple une marche de Critique tous les 13 ou 14 points au niveau 100."
tags: [statistiques, marches, arrondi, palier, critique, coups nets, vivacité, tiering]
publics: [niveau-max, tous]
patch: "7.58"
maj: 2026-12-30
fiabilite: R
perime_apres: 2027-02-19
sources:
  - sources/game/equipement.md#formules
  - https://www.akhmorning.com/allagan-studies/stats/crit/
  - https://www.akhmorning.com/allagan-studies/stats/dh/
  - https://www.akhmorning.com/allagan-studies/how-to-be-a-math-wizard/shadowbringers/functions/
  - sources/game/equipement.md#recoupement-vivacite
  - sources/game/equipement.md#celerite
  - https://math.xivgear.app/math/sks
  - https://github.com/xiv-gear-planner/gear-planner/blob/main/packages/xivmath/src/xivmath.ts
liens: [game.roles.notions-de-combat.statistiques, game.roles.notions-de-combat.carrefour, game.roles.tank.statistiques, game.roles.soigneur.statistiques, game.glossaire.lexique.carrefour]
---

Contexte : les sous-statistiques (Critique, Coups nets, Détermination, Vivacité, Ténacité) se comptent en points ; ce qu'elles font est décrit dans [[game.roles.notions-de-combat.statistiques]].

**L'arrondi vers le bas.** Les formules de la communauté arrondissent chaque étape vers le bas : l'effet d'une statistique n'avance que par marches d'un millième (0,1 %). Entre deux marches, des points en plus ne changent rien. `[R]` (Allagan Studies, relu le 2026-12-30)

**Une marche de Critique tous les 13 ou 14 points.** Au niveau 100, les chances de critique gagnent 0,1 % tous les 13,9 points (2780 / 200), soit tantôt 13, tantôt 14 points. `[R]` (Allagan Studies, page *Critical Hit*, relue le 2026-12-30)

**Coups nets : une marche tous les 5 ou 6 points.** Les chances de coup net avancent tous les 2780 / 550 points, soit environ 5 points. `[R]` (Allagan Studies, page *Direct Hit*, relue le 2026-12-30)

**La vitesse : des marches de 0,01 s.** Le délai entre deux techniques d'arme se calcule au centième de seconde et, arrondi vers le bas lui aussi, ne baisse que par marches de 0,01 s ; d'où l'idée de palier de vitesse (*GCD tier*), propre à chaque job. `[R]` (Allagan Studies, page *Speed*, relue le 2026-12-30).

**Les seuils de Vivacité au niveau 100.** Premier point de Vivacité donnant chaque délai, pour un délai de base de 2,5 s, sans effet d'accélération. Calculés avec la formule d'Allagan Studies et recoupés le 2026-12-30 avec xivgear.app (page de calcul *Skill Speed* lue dans un navigateur, et code source de l'outil) : les dix valeurs concordent. `[V]`

- 2,49 s à 442 points ; 2,48 s à 527 ; 2,47 s à 613 ; 2,46 s à 698 ; 2,45 s à 784. `[V]` (Allagan Studies et xivgear.app, 2026-12-30)
- 2,44 s à 870 points ; 2,43 s à 955 ; 2,42 s à 1 041 ; 2,41 s à 1 126 ; 2,40 s à 1 212. `[V]` (Allagan Studies et xivgear.app, 2026-12-30)
- De 420 points (la valeur de base au niveau 100) à 441, le délai reste à 2,50 s. `[V]` (mêmes sources)
- Ces seuils valent aussi pour la Célérité, la vitesse des sorts : les deux sources donnent une seule formule pour la Vivacité et la Célérité. `[V]` (Allagan Studies, page *Functions*, et code source de xivgear.app, fonction `spsToGcd`, lus le 2026-12-30)

Ces seuils valent pour le niveau 100 seulement : un chiffre calculé avec les constantes du niveau 90 tombe à côté (exemple : 532 points donnent 2,47 s au niveau 90, mais 2,48 s au niveau 100) `[V]`. Les deux sources sont communautaires ; l'éditeur ne publie pas ces formules `[R]`.

**Pourquoi ça compte.** C'est la raison pour laquelle les guides placent parfois une matéria de Détermination « pour une marche » (*stat tiering*) : elle sert à franchir un seuil plutôt qu'à empiler. `[R]` (The Balance, Paladin et Chevalier noir, relus le 2026-12-30). Pour un joueur occasionnel, inutile de compter : l'écart est minime `[M]`.

**Prudence.** Ces formules ne viennent pas de l'éditeur : la communauté les a mesurées. L'auteur d'Allagan Studies se dit confiant qu'elles valent pour Dawntrail, mais ne l'a pas vérifié `[R]`. Valeurs du niveau 100 (SUB = 420, DIV = 2780) lues dans les exemples des pages *Critical Hit* et *Direct Hit*, la page *Parameters* n'en donnant aucune `[R]`.

Rôles : [[game.roles.tank.statistiques]], [[game.roles.soigneur.statistiques]]. Sommaire : [[game.roles.notions-de-combat.carrefour]]. Mots : [[game.glossaire.lexique.carrefour]].
