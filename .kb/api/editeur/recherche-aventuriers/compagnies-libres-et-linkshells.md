---
id: api.editeur.recherche-aventuriers.compagnies-libres-et-linkshells
titre: Compagnies libres, linkshells et équipes PvP
type: fiche
resume: Les compagnies libres ont un identifiant entier de 64 bits ; recherches et fiches sont des pages HTML publiques.
tags: [compagnie-libre, linkshell, pvpteam, identifiant]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#editeur-recherche-aventuriers, sources/api/personnage-editeur.md#personnage-lodestone-scraping]
liens: [api.synchronisation.general.schema-et-identifiants, api.editeur.recherche-aventuriers.carrefour]
---
- **Compagnie libre (CL)** : recherche `/lodestone/freecompany/?q=<nom>&worldname=<monde>` ; fiche `/lodestone/freecompany/<id>/` (200), membres `/member/` selon les gabarits de `meta.json` [O].
- **Identifiant** : grand entier, ex. `9236038410806755330`, qui **dépasse** le maximum d'un entier signé 64 bits (9 223 372 036 854 775 807) : stocker en texte ou en entier non signé (`INTEGER` de SQLite est signé : prendre `TEXT`) ([[api.synchronisation.general.schema-et-identifiants]]).
- **Linkshell** : `/lodestone/linkshell/?q=…` (200) ; **linkshell inter-mondes** : `/lodestone/crossworld_linkshell/` ; **équipes PvP** : `/lodestone/pvpteam/`.
- Dans une fiche de personnage, le lien de CL se lit par `.character__freecompany__name a` [O].

Intérêt pour le guide occasionnel : faible (pas de donnée de progression). Ne lire que si le joueur le demande.

Retour : [[api.editeur.recherche-aventuriers.carrefour]].
