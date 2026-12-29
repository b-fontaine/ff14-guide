---
id: game.artisanat.general.rotations-par-palier
titre: "Artisanat — rotations et macros simples par palier"
type: pas-a-pas
resume: "Squelettes d'enchaînement pour quatre paliers (1-14, 15-53, 54-79, 80-100) ; à valider dans le simulateur Teamcraft avant usage."
tags: ["artisanat", "rotation", "macro", "teamcraft"]
publics: ["essai", "reprise", "niveau-max"]
patch: "7.58"
maj: 2026-12-29
fiabilite: M
perime_apres: 2027-02-19
sources:
  - sources/game/artisanat.md#actions
  - sources/game/artisanat.md#outils-de-planification
  - https://wiki.ffxivteamcraft.com/general-features/simulator
  - sources/game/audit-artisanat.md#general
liens: ["game.artisanat.general.actions-communes", "game.artisanat.general.actions-qualite", "game.artisanat.general.statistiques-et-materias"]
---
Contexte : un enchaînement d'actions de synthèse écrit en macro. Les actions, niveaux et coûts viennent du Guide des jobs [O] ; les niveaux cités ici (Vénération 15, Dernières vérifications 42, Bénédiction de Byregot 50, Mémoire musculaire 54, Manipulation 65, Réparation totale 98, Main suprême 100) ont été relus dans les feuilles `CraftAction` et `Action` le 2026-12-29 [O] ; **les enchaînements proposés ici sont des squelettes de bon sens [M], non issus d'un guide lu** : les tester dans le simulateur Teamcraft [R] avec ses propres statistiques. Icy Veins et Dot Esports, qui publient des macros par palier, étaient illisibles le 2026-12-06.

## Règle commune
Finir par une action de progression. Placer les actions de qualité d'abord, puis la progression. Ne pas viser le HQ pour les objets de leveling.

## Palier 1-14
Travail de base (*Basic Synthesis*) jusqu'à remplir la progression. Ouvrage de base (*Basic Touch*) si on veut un peu de qualité.

## Palier 15-53
1. Vénération (*Veneration*), puis Travail de base ; ou
2. Parcimonie (*Waste Not*), Ouvrage de base puis Ouvrage standard (combo à 18 PS), puis Innovation ; terminer par Bénédiction de Byregot (niveau 50) puis Travail de base.
Dernières vérifications (niveau 42) évite de rater de peu la progression.

## Palier 54-79
Ouverture : Mémoire musculaire (*Muscle Memory*, 1er tour) puis Vénération, puis Travail prudent (*Careful Synthesis*) jusqu'à la fin de la progression. Pour la qualité : Véritable valeur (*Reflect*, 1er tour) à la place, puis Ouvrage préparatoire / Ouvrage avancé, Innovation, Grands progrès et Bénédiction de Byregot. Manipulation (65) prolonge la solidité.

## Palier 80-100
Mêmes bases, avec Travail préparatoire (*Groundwork*), Travail minutieux, Main divine (*Trained Finesse*, 10 degrés de Calme intérieur) puis Réparation totale (98) et Main suprême (100). Pour les recettes avancées (*Expert Recipes*), ne pas improviser : utiliser une rotation de guide.

## Macros
Une macro de jeu contient au plus 15 lignes ; une rotation avancée en demande souvent deux ou plus, à enchaîner à la main [R]. Teamcraft exporte les macros depuis son simulateur [R]. Voir [[game.artisanat.general.actions-communes]], [[game.artisanat.general.actions-qualite]] et [[game.artisanat.general.statistiques-et-materias]].
