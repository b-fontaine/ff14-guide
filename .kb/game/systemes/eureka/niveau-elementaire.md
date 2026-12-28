---
id: game.systemes.eureka.niveau-elementaire
titre: "Eurêka : niveau élémentaire, roue des éléments, plateau Magia"
type: fiche
resume: "On progresse par niveau élémentaire (partagé entre jobs) ; chaque ennemi a un élément, et un élément frappe celui situé deux crans plus loin sur la roue."
tags: ["eureka", "niveau-elementaire", "elements", "magia"]
publics: ["reprise", "extension"]
patch: "7.58"
maj: 2026-12-29
fiabilite: R
sources:
  - sources/game/exploration-reliques.md#eureka
  - sources/game/audit-systemes.md
liens: ["game.systemes.eureka.carrefour", "game.systemes.eureka.zones"]
---
**Niveau élémentaire** (*Elemental Level*) `[O]` : il remplace le niveau de job dans Eurêka. Il monte en tuant des monstres et en finissant des monstres célèbres (*notorious monsters*), il est commun à tous tes jobs et il est gardé d'une visite à l'autre. Il n'y a **pas d'XP de job** : Eurêka ne fait pas monter les jobs. L'Écho donne +150 %. `[R]`

**Mort et pénalités.** Se faire mettre KO fait perdre de l'XP élémentaire, sauf si un autre joueur te relève dans les 10 minutes ; aucune perte jusqu'au niveau 5. `[R]`

**Roue des éléments.** Six éléments : foudre, feu, eau, glace, terre, vent. Un élément est « fort » contre celui situé deux positions plus loin dans le sens horaire de la roue. Pour frapper fort un ennemi :

| Ennemi | Attaque avec | Défense avec |
|---|---|---|
| Foudre | Terre | Foudre |
| Feu | Vent | Feu |
| Eau | Foudre | Eau |
| Glace | Feu | Glace |
| Terre | Eau | Terre |
| Vent | Glace | Vent |

**Plateau Magia** (*Magia Board*). Tu fixes de la magicite sur un plateau à six cases (jusqu'à 7 magicites, 5 par élément) pour renforcer ton affinité. Les cinq premiers emplacements viennent de l'histoire d'Anemos ; le 6e et le 7e s'obtiennent avec des butins de Pyros et d'Hydatos. Tu fais tourner le plateau en cours de route : macros `/magiaattack`, `/magiadefense` ou `/magiaauto`. `[R]`

À Pyros et Hydatos, les ennemis ont un bonus passif d'élément : vent = esquive, feu = dégâts, glace = PV, foudre = pas de paralysie, eau = pas d'étourdissement, terre = pas de poids. `[R]`

Suite : [[game.systemes.eureka.zones]]. Retour : [[game.systemes.eureka.carrefour]].
