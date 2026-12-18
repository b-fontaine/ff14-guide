---
id: api.personnage.collections.carrefour
titre: 'Services de collections : FFXIV Collect et Lalachievements'
type: carrefour
resume: FFXIV Collect expose une API JSON publique (non commerciale) qui reprend les collections du Lodestone ; Lalachievements n'a pas pu être lu.
tags: [collections, ffxiv-collect, lalachievements, carrefour]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: "?"
sources: [sources/api/personnage-editeur.md#personnage-collections]
liens: [api.personnage.collections.ffxiv-collect-api, api.personnage.collections.ffxiv-collect-limites, api.personnage.collections.lalachievements, api.personnage.lodestone-scraping.carrefour, api.personnage.general.carrefour, api.donnees.general.carrefour, game.systemes.montures.carrefour]
---
Alternative légère au scraping direct : interroger un service qui a déjà lu le Lodestone.

- [[api.personnage.collections.ffxiv-collect-api]] : endpoints, objet personnage, exemples testés.
- [[api.personnage.collections.ffxiv-collect-limites]] : usage non commercial, visibilité requise, fraîcheur, pas de recherche par nom.
- [[api.personnage.collections.lalachievements]] : ce qu'on sait, et ce qui reste `[?]`.

Pour lire le Lodestone soi-même : [[api.personnage.lodestone-scraping.carrefour]]. Contexte : [[api.personnage.general.carrefour]]. Données de jeu (montures, objets) : [[api.donnees.general.carrefour]] ; montures côté joueur : [[game.systemes.montures.carrefour]].
