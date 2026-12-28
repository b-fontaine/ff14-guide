---
id: api.personnage.pages-privees.carrefour
titre: "Lodestone connecté : les pages réservées au propriétaire"
type: carrefour
resume: "Connecté à son compte, le joueur voit dix sections de plus sur son personnage, dont la liste datée de ses quêtes achevées et ses monnaies."
tags: [lodestone, session, quetes, monnaies, progression]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: O
sources:
  - sources/api/lodestone-pages-privees.md#sections
liens: [api.personnage.pages-privees.sections, api.personnage.pages-privees.quetes-achevees, api.personnage.pages-privees.relier-aux-donnees-du-jeu, api.personnage.pages-privees.vol-par-les-hauts-faits, api.personnage.pages-privees.fraicheur, api.personnage.pages-privees.acces-par-le-navigateur, api.personnage.general.carrefour, api.personnage.authentification.carrefour]
---
Le Lodestone public ne montre qu'une partie d'un personnage. Quand le propriétaire est connecté, le même profil expose aussi sa progression : c'est la seule source connue, hors du jeu, pour savoir où en est un joueur `[O]` (observé le 2026-12-06).

- [[api.personnage.pages-privees.sections]] : la liste des 18 pages, publiques ou réservées.
- [[api.personnage.pages-privees.quetes-achevees]] : structure de la page « Quêtes achevées » (pagination, filtres, champs).
- [[api.personnage.pages-privees.relier-aux-donnees-du-jeu]] : passer d'une quête du Lodestone à sa ligne dans les données du jeu, et en déduire les déblocages.
- [[api.personnage.pages-privees.vol-par-les-hauts-faits]] : savoir dans quelles zones le personnage vole, par un haut fait par zone.
- [[api.personnage.pages-privees.fraicheur]] : certaines sections datent de plusieurs années.
- [[api.personnage.pages-privees.acces-par-le-navigateur]] : comment y accéder sans jamais manipuler les identifiants du joueur.

Contexte : [[api.personnage.general.carrefour]] (pages publiques) et [[api.personnage.authentification.carrefour]] (pas de connexion officielle pour les applications tierces).
