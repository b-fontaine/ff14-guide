---
id: api.donnees.garland-tools.noeuds-et-peche
titre: "Garland Tools — nœuds de récolte et pêche"
type: fiche
resume: "Un objet récoltable porte la liste de ses nœuds ; la fiche de chaque nœud donne zone, niveau, coordonnées et objets ; la pêche n'a pas pu être lue."
tags: [garland-tools, noeuds, recolte, peche]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#garland-tools
liens: [api.donnees.teamcraft.depot-et-fichiers, api.donnees.teamcraft.lire-les-json, game.recolte.general.carrefour, game.recolte.pecheur.carrefour]
---
## Du minerai au nœud

La fiche de l'objet 5106 (Copper Ore) contient `"nodes":[153,154]`, et `partials` donne les noms : « Spineless Basin » (zone 43) et « Hammerlea » (zone 42), niveau 5 `[V]`.

```bash
curl -s https://www.garlandtools.org/db/doc/node/en/2/153.json | jq .node
```
Réponse (réelle) : `{"id":153,"name":"Spineless Basin","type":0,"lvl":5,"zoneid":43,"areaid":247,"radius":53,"coords":[19.18,25.68],"items":[{"id":5106},{"id":5488},{"id":4},{"id":6}],"bonus":[5,15],"points":[{"id":30001,"count":4},…]}`. 

À savoir :
- `coords` est la position du centre du nœud en coordonnées de carte, `radius` son rayon. `type` : valeur 0 vue ici pour un nœud de minage ; la correspondance des autres types n'a pas été vérifiée `[?]`.
- `items` contient des identifiants d'objets de la table de loot (6 est l'Éclat de foudre d'après la recette de Potion ; 4 non vérifié).
- `bonus` : bonus de nœud (identifiants dans `core/data.json`, clé `nodeBonusIndex`) `[?]`.
- Nom du nœud : c'est le nom de la zone, pas celui de l'emplacement exact.
- Les horaires des nœuds éphémères/légendaires ne sont pas dans cette fiche : voir [[api.donnees.teamcraft.lire-les-json]] (`nodes.json`, `gathering-items.json`).

## Pêche

Les URL `fishing/en/2/1.json` et `node/en/2/1.json` ont répondu 404 (identifiants inexistants ou mauvais chemin) ; la structure d'un point de pêche chez Garland est donc **non vérifiée** `[?]`. Teamcraft publie `fishing-spots.json` et `fishing-sources.json` : [[api.donnees.teamcraft.depot-et-fichiers]]. Pour le jeu : [[game.recolte.pecheur.carrefour]], [[game.recolte.general.carrefour]].
