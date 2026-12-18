---
id: api.donnees.teamcraft.depot-et-fichiers
titre: "Teamcraft — dépôt et fichiers de données"
type: reference
resume: "Les données extraites sont dans libs/data/src/lib/json du dépôt ffxiv-teamcraft/ffxiv-teamcraft (branche staging) : plus de 150 fichiers JSON, dont items, recipes, quests, npcs, nodes, fishing-spots, instances, maps, weathers."
tags: [teamcraft, github, json, fichiers]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#teamcraft
liens: [api.donnees.teamcraft.licence-et-reutilisation, api.donnees.teamcraft.lire-les-json, api.donnees.xivapi.exemples-recette-monture-mascotte-courant]
---
Dépôt : https://github.com/ffxiv-teamcraft/ffxiv-teamcraft (branche par défaut `staging`, dernier push 2026-12-01, non archivé, 1976 étoiles) `[V]`. Dossier : `libs/data/src/lib/json/`. Fichier brut : `https://raw.githubusercontent.com/ffxiv-teamcraft/ffxiv-teamcraft/staging/libs/data/src/lib/json/<fichier>.json`.

## Fichiers utiles (taille observée)

| Fichier | Contenu probable | Taille |
|---|---|---|
| `items.json` | objets, noms 4 langues | 9,7 Mo |
| `recipes.json`, `recipes-per-item.json` | recettes | 13,6 Mo, 14,8 Mo |
| `quests.json` | quêtes (noms, récompenses, bannière) | 2,3 Mo |
| `npcs.json`, `shops.json`, `shops-by-npc.json` | PNJ et boutiques | 17 Mo, 9 Mo, 29 Mo |
| `nodes.json`, `gathering-items.json`, `gathering-point-to-node-id.json` | récolte | 0,4 Mo, 0,3 Mo, 0,1 Mo |
| `fishing-spots.json`, `fishing-sources.json`, `fishes.json` | pêche | 0,15 Mo, 0,5 Mo, 22 ko |
| `instances.json`, `maps.json`, `places.json`, `aetherytes.json` | donjons, cartes, lieux, éthérytes | 1,5 Mo, 0,5 Mo… |
| `weathers.json`, `hunts.json`, `treasures.json` | météo (noms), chasses, trésors | petits |
| `achievements.json`, `titles.json`, `leves.json`, `actions.json` | hauts faits, titres, ordonnances, actions | 1 à 6,5 Mo |

Les noms viennent de la liste du dossier (API GitHub) ; seuls `quests.json` et `weathers.json` ont été téléchargés et ouverts ici. Les autres fichiers sont supposés de même forme `[?]`. Ni montures, ni mascottes, ni recettes de livraison n'apparaissent en fichier dédié dans la liste : pour eux, passer par [[api.donnees.xivapi.exemples-recette-monture-mascotte-courant]]. Sous-dossiers : `tw`, `ko`, `zh` (autres régions), `db` (pages de base de données), `extracts`, `handmade` (données saisies à la main).

Lecture : [[api.donnees.teamcraft.lire-les-json]]. Licence : [[api.donnees.teamcraft.licence-et-reutilisation]].
