---
id: api.editeur.classements.pages-et-usage
titre: Pages de classement et usage raisonnable
type: fiche
resume: '`/lodestone/ranking/` propose Cristal, Frontline, Abîme, grandes compagnies et compagnies libres ; les pages sont lourdes (130 Ko) et peu utiles à l''occasionnel.'
tags: [ranking, classements, pvp]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#editeur-classements]
liens: [api.editeur.classements.carrefour]
---
Lu le 2026-12-06 (200, sans compte) :
- `ranking/crucible/`, `ranking/crystallineconflict/`, `ranking/frontline/weekly/`, `ranking/deepdungeon/` à `deepdungeon4/`, `ranking/fc/weekly/`, `ranking/gc/weekly/` [O].
- Structure : mise en page `ranking__layout`, menu de centres de données `ranking__dc*`, lignes `ranking-character__*` ; une page de grandes compagnies pèse ~136 Ko.
- Les classements concernent PvP, Abîme et compagnies : peu de lien avec l'état d'un personnage occasionnel.
- Les mises à jour sont hebdomadaires ou périodiques `[M]` ; ne pas lire plus d'une fois par jour.

Le guide n'en a besoin que pour un « bonus » ; sinon l'ignorer. Retour : [[api.editeur.classements.carrefour]].
