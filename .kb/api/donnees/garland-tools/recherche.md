---
id: api.donnees.garland-tools.recherche
titre: "Garland Tools — recherche par nom"
type: reference
resume: "GET /api/search.php?text=…&lang=fr renvoie une liste mêlant objets, actions, PNJ ; type=npc restreint le type."
tags: [garland-tools, recherche, search]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#garland-tools
liens: [api.donnees.garland-tools.endpoints, api.donnees.xivapi.recherche]
---
Testé le 2026-12-06 `[V]` (requête exécutée, réponse réelle, revérifiée par un vérificateur indépendant) :

```bash
curl -s "https://www.garlandtools.org/api/search.php?text=potion&lang=fr"
```
Réponse (début) :
```json
[{"type":"action","id":"35106","obj":{"i":35106,"n":"Potion","c":405,"j":null,"t":4,"l":0}},
 {"type":"item","id":"4551","obj":{"i":4551,"n":"Potion","l":10,"c":20601,"t":44,"p":28,"g":4,"f":[{"id":1118,"job":14,"lvl":12}],"r":1}}, …]
```
Les clés sont abrégées : `i` identifiant, `n` nom, `l` niveau, `c` icône (id d'icône), `t` catégorie, `p` prix, `f` recettes (`id`, `job`, `lvl`), `g` patch (interprétation de `g` et `c` : déduite des valeurs, `[?]`). Le champ `type` dit où aller chercher la fiche : voir [[api.donnees.garland-tools.endpoints]].

Autre essai `[V]` : `type=npc&text=Halone&lang=en` renvoie `[{"type":"npc","id":"1044305","obj":{"i":1044305,"n":"Halone","l":4031}}]` (ici `l` serait un identifiant de lieu, non confirmé `[?]`).

La recherche XIVAPI est plus expressive ([[api.donnees.xivapi.recherche]]) ; Garland sert surtout à retrouver une fiche déjà enrichie (vendeurs, nœuds).
