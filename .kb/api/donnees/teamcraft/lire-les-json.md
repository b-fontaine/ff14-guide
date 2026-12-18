---
id: api.donnees.teamcraft.lire-les-json
titre: "Teamcraft — lire les JSON en français"
type: pas-a-pas
resume: "Télécharger quests.json, l'ouvrir comme un dictionnaire indexé par identifiant et lire name.fr ; même schéma d'identifiants que XIVAPI."
tags: [teamcraft, json, python, exemple]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#teamcraft
liens: [api.donnees.datamining.export-sqlite, api.donnees.general.exd-feuilles-et-row-id, api.donnees.general.langues, api.donnees.xivapi.icones-et-cartes]
---
Les fichiers sont des objets JSON dont la clé est le `row_id` du jeu ([[api.donnees.general.exd-feuilles-et-row-id]]) et dont les noms sont répartis par langue.

```python
import json, urllib.request
URL = "https://raw.githubusercontent.com/ffxiv-teamcraft/ffxiv-teamcraft/staging/libs/data/src/lib/json/quests.json"
quetes = json.load(urllib.request.urlopen(URL))     # 2,3 Mo, 5533 entrées le 2026-12-06
q = quetes["70789"]
print(q["name"]["fr"], q["rewards"])
# Un projet d'envergure cosmique [{'id': 48750, 'amount': 1}]
```
Structure observée d'une quête : `name` (`en`, `ja`, `de`, `fr`), `icon` et `banner` sous la forme `/api/asset?path=ui/icon/…&format=png` (le même format que [[api.donnees.xivapi.icones-et-cartes]], à préfixer par `https://v2.xivapi.com`), et `rewards` (liste d'objets `id` + `amount`). Beaucoup d'entrées sont vides (`"name":{"en":"",…}`) : filtrer. `weathers.json` suit le même schéma : `{"1":{"name":{"en":"Clear Skies","fr":"Dégagé",…}}}`.

Les nombreux fichiers volumineux (13 à 29 Mo) sont lourds à charger : télécharger une fois par patch, convertir en SQLite ([[api.donnees.datamining.export-sqlite]]), ne pas les charger dans le navigateur d'un visiteur.

Autres langues : les sous-dossiers `tw`, `ko`, `zh` contiennent des fichiers préfixés (`tw-actions.json`) `[V]` (noms de fichiers seulement). Voir [[api.donnees.general.langues]].
