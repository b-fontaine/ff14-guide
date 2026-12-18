---
id: api.donnees.datamining.exdschema
titre: "EXDSchema : les noms de colonnes des feuilles"
type: fiche
resume: "Les fichiers du jeu n'ont pas de noms de colonnes ; EXDSchema (xivdev/EXDSchema, schémas YAML) les fournit et XIVAPI v2 s'en sert par défaut."
tags: [exdschema, schema, exh, colonnes]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: O
sources:
  - sources/api/donnees.md#datamining
  - sources/api/donnees.md#xivapi
  - sources/api/donnees.md#verification-api-2026-12-06
liens: [api.donnees.datamining.csv-ffxiv-datamining, api.donnees.general.exd-feuilles-et-row-id, api.donnees.general.versions-patch, api.donnees.xivapi.base-et-endpoints]
---
`[O]` (README de `xivdev/EXDSchema`, lu le 2026-12-06 ; dernier push 2026-10-17) :

- Les en-têtes `.exh` sont compilés dans le jeu et perdent leurs noms ; le dépôt rassemble des **schémas YAML** décrivant champs, tableaux, liens entre feuilles et conditions (`switch`). Un `schema.json` valide les fichiers YAML.
- Il vise à être indépendant du langage : Lumina, ironworks et XIVAPI le consomment.
- Chaque réponse XIVAPI cite la révision utilisée : `"schema":"exdschema@2:rev:e773c41a90aed788cf4c1c48469fa85618ef01fb"` (observé).
- Explorer visuellement : EXDViewer (https://xiviewer.app/ ; l'ancienne adresse `exd.camora.dev` redirige (308) vers celle-ci, revérifié le 2026-12-06 `[V]`).

Utilité pour nous : le nom d'une colonne (`Singular`, `ClassJobLevel`, `Recast100ms`) vient de ce schéma, pas du jeu. Si un nom change entre deux révisions, un script cassera : épingler `schema` dans XIVAPI ([[api.donnees.xivapi.base-et-endpoints]]) et vérifier après chaque patch ([[api.donnees.general.versions-patch]]). Les CSV de [[api.donnees.datamining.csv-ffxiv-datamining]] suivent leur propre nommage. Concept de feuille : [[api.donnees.general.exd-feuilles-et-row-id]].
