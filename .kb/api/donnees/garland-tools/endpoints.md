---
id: api.donnees.garland-tools.endpoints
titre: "Garland Tools — endpoints JSON db/doc"
type: reference
resume: "Chaque entité a une URL https://www.garlandtools.org/db/doc/{type}/{langue}/{version}/{id}.json, qui renvoie la fiche et les entités liées dans « partials »."
tags: [garland-tools, endpoints, json, doc]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#garland-tools
liens: [api.donnees.garland-tools.etat-2026-et-limites, api.donnees.garland-tools.recherche, api.donnees.general.exd-feuilles-et-row-id]
---
Aucune documentation officielle n'a été trouvée : les formes ci-dessous ont été **observées** le 2026-12-06 `[V]` (réponses 200). Elles peuvent changer sans préavis.

| URL | Contenu |
|---|---|
| `/db/doc/item/{lang}/3/{id}.json` | objet : `name`, `description`, `price`, `ilvl`, `stackSize`, `icon`, `vendors`, `nodes`, `instances`… |
| `/db/doc/npc/{lang}/2/{id}.json` | PNJ : `name`, `title`, `coords`, `zoneid`, `areaid`, apparence |
| `/db/doc/quest/{lang}/2/{id}.json` | quête : `name`, `location`, `patch`, `issuer`, `target`, `reward`, `reqs` |
| `/db/doc/node/{lang}/2/{id}.json` | nœud de récolte |
| `/db/doc/core/{lang}/3/data.json` | index global : patchs, jobs, jours, tables de référence |

`{lang}` : `en`, `fr`, `de`, `ja`. Le numéro avant l'id (2 ou 3) est une version de format propre à chaque type : le type `item` est à `3`, `npc`/`quest`/`node` à `2` ; un mauvais numéro donne 404 (non confirmé pour tous les types `[?]`).

```bash
G=https://www.garlandtools.org
curl -s "$G/db/doc/item/en/3/4551.json" | jq '.item | {name, price, ilvl, icon}'
# {"name":"Potion","price":28,"ilvl":10,"icon":20601}
curl -s "$G/db/doc/quest/fr/2/70789.json" | jq '.quest | {name, location, patch}'
# "Un projet d'envergure cosmique", "Vieille Sharlayan", 7.21
```

Les identifiants sont ceux du jeu ([[api.donnees.general.exd-feuilles-et-row-id]]) : `item` 4551 et `quest` 70789 sont les mêmes que chez XIVAPI. La réponse inclut `partials`, une liste d'entités liées en version réduite (`{"type":"npc","id":"1000996","obj":{…}}`), pour éviter des appels supplémentaires. L'en-tête CORS est ouvert (`access-control-allow-origin: *`). Aucune limite de débit n'a été observée ni lue : rester raisonnable ([[api.donnees.garland-tools.etat-2026-et-limites]]). Recherche : [[api.donnees.garland-tools.recherche]].
