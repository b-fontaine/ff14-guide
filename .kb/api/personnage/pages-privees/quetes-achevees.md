---
id: api.personnage.pages-privees.quetes-achevees
titre: "Page « Quêtes achevées » : pagination, filtres et champs"
type: reference
resume: "La page quest/ liste toutes les quêtes terminées, 50 par page, avec pour chacune l'identifiant de sa fiche, l'heure d'achèvement, la catégorie et le nom."
tags: [lodestone, quetes, pagination, selecteurs, epopee]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: O
sources:
  - sources/api/lodestone-pages-privees.md#quetes
liens: [api.personnage.pages-privees.carrefour, api.personnage.pages-privees.relier-aux-donnees-du-jeu, api.personnage.pages-privees.acces-par-le-navigateur, api.editeur.base-de-donnees-eorzea.carrefour]
---
`/lodestone/character/<id>/quest/`, visible du seul propriétaire connecté `[O]`.

- Total : `.parts__total`. 50 quêtes par page, `?page=N` (34 pages pour 1 689 quêtes) `[O]`.
- Tri : `order=1` (libellé « chronologique ») donne les plus récentes d'abord ; `order=2` l'inverse `[O]`.
- Filtres : `category1` de 0 à 7 (Épopée ARR à Endwalker, Épopée Dawntrail, Chroniques d'une nouvelle ère, Quêtes annexes, Peuples alliés ×2, Classe/job, Divers) `[O]`.
- Par catégorie de journal : `/quest/genre/<n>/`, et `/quest/genre/<n>/<lieu>/` pour les quêtes annexes. Le menu ne propose que les catégories où le personnage a une quête `[O]`.

Une entrée est un `li.entry__quest` `[O]` :

| Champ | Où le lire |
|---|---|
| fiche de la quête | attribut `href` du premier `div` : `/lodestone/playguide/db/quest/<hash>/` ([[api.editeur.base-de-donnees-eorzea.carrefour]]) |
| date et heure d'achèvement | nombre passé à `ldst_strftime(…)` dans le `script` : horodatage Unix |
| catégorie et nom | texte de `.entry__quest__name` : `Catégorie "Nom"` |
| icône du type de quête | `.entry__quest__icon img` |

Pièges `[O]` : le `href` est porté par un `div`, pas par un lien ; la date affichée est écrite par JavaScript, le HTML brut contient « - » ; le nom peut commencer par une espace.

Pour tout lire : une requête par page, une par seconde au plus. Pour une mise à jour : `order=1` et s'arrêter à la première quête déjà connue.

Suite : [[api.personnage.pages-privees.relier-aux-donnees-du-jeu]]. Accès : [[api.personnage.pages-privees.acces-par-le-navigateur]]. Retour : [[api.personnage.pages-privees.carrefour]].
