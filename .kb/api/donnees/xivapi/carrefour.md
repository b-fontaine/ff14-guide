---
id: api.donnees.xivapi.carrefour
titre: "XIVAPI v2 — carrefour"
type: carrefour
resume: "Point d'entrée des notes sur XIVAPI v2, l'API web gratuite qui sert les feuilles de données du jeu (quêtes, objets, actions, montures)."
tags: [xivapi, boilmaster, api, carrefour]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#xivapi
liens: [api.donnees.datamining.carrefour, api.donnees.general.carrefour, api.donnees.xivapi.auto-hebergement, api.donnees.xivapi.base-et-endpoints, api.donnees.xivapi.exemples-quete-objet-action, api.donnees.xivapi.exemples-recette-monture-mascotte-courant, api.donnees.xivapi.icones-et-cartes, api.donnees.xivapi.pagination-et-limites, api.donnees.xivapi.recherche, api.donnees.xivapi.v1-vers-v2, api.personnage.general.carrefour]
---
XIVAPI v2 (`https://v2.xivapi.com/api`) est la source par défaut de ce projet pour lire les données du jeu en français. Notes du sujet :

- [[api.donnees.xivapi.base-et-endpoints]] : URL de base, endpoints et paramètres, un premier appel qui marche.
- [[api.donnees.xivapi.recherche]] : syntaxe de la recherche (`/search`).
- [[api.donnees.xivapi.pagination-et-limites]] : lire tout une feuille, curseurs, débit observé.
- [[api.donnees.xivapi.exemples-quete-objet-action]] : trois requêtes testées, avec réponses.
- [[api.donnees.xivapi.exemples-recette-monture-mascotte-courant]] : quatre autres requêtes testées.
- [[api.donnees.xivapi.icones-et-cartes]] : icônes et cartes en image.
- [[api.donnees.xivapi.v1-vers-v2]] : ce qui a changé, l'ancienne v1.
- [[api.donnees.xivapi.auto-hebergement]] : faire tourner son propre serveur (boilmaster).

Autres carrefours : [[api.donnees.general.carrefour]] (choix de la source), [[api.donnees.datamining.carrefour]] (lire les fichiers du jeu), [[api.personnage.general.carrefour]] (personnages, que XIVAPI ne fournit plus).
