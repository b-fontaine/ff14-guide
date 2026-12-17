---
id: api.donnees.general.choix-source
titre: "Quelle source de données pour quel besoin"
type: reference
resume: "XIVAPI v2 pour lire les feuilles du jeu à la demande, les JSON de Teamcraft ou les CSV pour une copie locale, Universalis pour les prix, FFLogs pour les combats ; rien de fiable pour le personnage côté API."
tags: [choix, comparaison, xivapi, teamcraft, universalis]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
perime_apres: 2027-02-19
sources:
  - sources/api/donnees.md#xivapi
  - sources/api/donnees.md#teamcraft
  - sources/api/donnees.md#universalis
liens: [api.donnees.datamining.csv-ffxiv-datamining, api.donnees.datamining.export-sqlite, api.donnees.datamining.outils-etat-2026, api.donnees.fflogs.carrefour, api.donnees.garland-tools.carrefour, api.donnees.general.exd-feuilles-et-row-id, api.donnees.general.meteo-calculee, api.donnees.general.versions-patch, api.donnees.teamcraft.carrefour, api.donnees.universalis.carrefour, api.donnees.xivapi.carrefour, api.donnees.xivapi.exemples-recette-monture-mascotte-courant, api.donnees.xivapi.icones-et-cartes, api.personnage.general.carrefour, api.synchronisation.general.carrefour]
---
Tableau de décision (état du 2026-12-06, patch 7.58 ; chaque ligne résume des essais réels `[V]` sur XIVAPI, Teamcraft et Universalis, les autres sources étant `[R]`) :

| Besoin | Source conseillée | Note |
|---|---|---|
| Quête, objet, action, PNJ, monture, mascotte, haut fait, carte, en français, à la demande | XIVAPI v2 | [[api.donnees.xivapi.carrefour]] |
| Copie locale complète d'une feuille | CSV `xivapi/ffxiv-datamining` ou export SQLite | [[api.donnees.datamining.csv-ffxiv-datamining]], [[api.donnees.datamining.export-sqlite]] |
| Où trouver un objet (vendeurs, nœuds, pêche, instances) | JSON Teamcraft ou Garland Tools | [[api.donnees.teamcraft.carrefour]], [[api.donnees.garland-tools.carrefour]] |
| Recettes et ingrédients | XIVAPI (`Recipe`), ou Teamcraft (`recipes.json`) | [[api.donnees.xivapi.exemples-recette-monture-mascotte-courant]] |
| Prix et historique du marché | Universalis | [[api.donnees.universalis.carrefour]] |
| Performances en combat (classements) | FFLogs | [[api.donnees.fflogs.carrefour]] |
| Météo d'une zone | calcul local | [[api.donnees.general.meteo-calculee]] |
| Icônes, cartes | XIVAPI `/asset` | [[api.donnees.xivapi.icones-et-cartes]] |
| État d'un personnage | pas d'API officielle ; parseurs du Lodestone `[O]` | [[api.personnage.general.carrefour]] |
| Lire les fichiers du jeu soi-même | Lumina, ironworks, SaintCoinach | [[api.donnees.datamining.outils-etat-2026]] |

## Règles de choix

1. Un seul identifiant relie tout : le `row_id` de la feuille ([[api.donnees.general.exd-feuilles-et-row-id]]) `[V]`. Stocker cet identifiant, pas le nom.
2. Pour un site : copier les données utiles en local à chaque patch plutôt que d'appeler une API tierce à chaque visite ([[api.synchronisation.general.carrefour]]) `[M]` (conseil de conception).
3. Les données les plus fraîches viennent du jeu lui-même (XIVAPI, ffxiv-datamining) ; les agrégateurs (Teamcraft, Garland) ajoutent des liens utiles mais peuvent avoir du retard (Garland annonçait « 7.5 » le 2026-12-06 alors que le jeu est en 7.58) `[V]`.
4. Après Evercold (8.0, 2027-02-23) tout est à revérifier : [[api.donnees.general.versions-patch]].
