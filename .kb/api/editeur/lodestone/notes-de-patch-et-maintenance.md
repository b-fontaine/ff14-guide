---
id: api.editeur.lodestone.notes-de-patch-et-maintenance
titre: Repérer un patch ou une maintenance sur le Lodestone
type: fiche
resume: Les notes de patch sont listées sur `/lodestone/special/patchnote_log/` ; les maintenances arrivent dans la catégorie 2 du flux ; le patch courant se lit dans la base de données.
tags: [patch, notes-de-patch, maintenance, detection]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
perime_apres: '2027-02-19'
sources: [sources/api/personnage-editeur.md#editeur-lodestone, sources/api/personnage-editeur.md#editeur-base-de-donnees-eorzea]
liens: [api.editeur.base-de-donnees-eorzea.structure-url, api.synchronisation.general.detection-patch-et-reprise, api.editeur.lodestone.flux-atom, api.editeur.lodestone.carrefour]
---
Au 2026-12-06 :
- **Liste des notes de mise à jour** : `/lodestone/special/patchnote_log/`, une rubrique par extension (Dawntrail, Endwalker…) ; chaque « Mise à jour 7.5x » est un lien `/lodestone/topics/detail/<hash>/` [O].
- **Annonce d'une mise à jour** : entrée « Mise à jour de FINAL FANTASY XIV (1 déc.) » (catégorie Mises à jour, 3) [O]. Le contenu des notes est dans le détail, pas dans le flux.
- **Maintenance** : catégorie 2 ; texte « Du 7 décembre 2026 à 12h jusqu'au 8 décembre 2026 à 5h (heure de Paris) » pour le Lodestone lui-même [O].
- **Patch courant lisible par machine** : bandeau « Version : mise à jour 7.58 » de la base de données d'Éorzéa, et suffixe `?n7.58` des URL d'images ([[api.editeur.base-de-donnees-eorzea.structure-url]]) [O].
- Dawntrail est au patch 7.58 ; Evercold (8.0) arrive le 2027-02-23 : les structures décrites ici sont à revérifier à cette date.

Utilisation : [[api.synchronisation.general.detection-patch-et-reprise]]. Flux : [[api.editeur.lodestone.flux-atom]].

Retour : [[api.editeur.lodestone.carrefour]].
