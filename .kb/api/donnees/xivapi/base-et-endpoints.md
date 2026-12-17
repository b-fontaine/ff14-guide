---
id: api.donnees.xivapi.base-et-endpoints
titre: "XIVAPI v2 — URL de base, endpoints et paramètres"
type: reference
resume: "L'API v2 tient en sept endpoints GET sous https://v2.xivapi.com/api, sans clé, et se pilote avec language, fields, transient, version et schema."
tags: [xivapi, endpoints, parametres, curl]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: O
sources:
  - sources/api/donnees.md#xivapi
  - https://v2.xivapi.com/api/openapi.json
liens: [api.donnees.general.langues, api.donnees.general.versions-patch, api.donnees.xivapi.auto-hebergement, api.donnees.xivapi.exemples-quete-objet-action, api.donnees.xivapi.pagination-et-limites, api.donnees.xivapi.recherche]
---
XIVAPI v2 est un serveur [[api.donnees.xivapi.auto-hebergement|boilmaster]] public. Aucune clé n'est demandée `[O]` (testé le 2026-12-06 : requêtes anonymes, réponses 200, en-tête `access-control-allow-origin: *`, donc appelable depuis un navigateur).

## Endpoints `[O]` (lus dans `openapi.json`, testés)

| Endpoint | Rôle |
|---|---|
| `GET /version` | liste des versions du jeu connues |
| `GET /sheet` | liste des feuilles (EXD) |
| `GET /sheet/{feuille}` | lignes d'une feuille (`rows`, `after`, `limit`) |
| `GET /sheet/{feuille}/{ligne}` | une ligne |
| `GET /search` | recherche (voir [[api.donnees.xivapi.recherche]]) |
| `GET /asset?path=…&format=…` | un fichier du jeu converti (icône) |
| `GET /asset/map/{territoire}/{index}` | une carte assemblée |
| `GET /docs`, `/openapi.json` | documentation interactive et spécification |

## Paramètres `[O]`

- `language` : `en`, `ja`, `de`, `fr` (langue des champs de texte). Voir [[api.donnees.general.langues]].
- `fields` : champs à renvoyer, séparés par des virgules ; `Relation.Champ` pour suivre un lien (`PlaceName.Name`) ; `Tableau[].Champ` pour un tableau ; `Name@lang(de)` pour une autre langue.
- `transient` : champs de la ligne « transitoire » associée (ex. `Description` d'une action).
- `version` : version du jeu (`7.58`, `latest` ou clé hexadécimale). Voir [[api.donnees.general.versions-patch]].
- `schema` : schéma EXDSchema à appliquer (par défaut le plus récent).
- `limit`, `after`, `rows`, `cursor`, `query`, `sheets` : voir [[api.donnees.xivapi.pagination-et-limites]].

## Premier appel

```bash
curl -s "https://v2.xivapi.com/api/version"
# {"versions":[…,{"key":"a72e645591e5bf8b","names":["7.58"]},{"key":"a6763f1ad063eb10","names":["latest","7.58x1"]}]}
```

Sans `fields`, une ligne renvoie tous ses champs (parfois très volumineux : un objet entraîne la table des niveaux d'objet). Toujours préciser `fields`. Les erreurs sont des JSON `{"code":404,"message":"not found: the Excel sheet \"Nope\" could not be found"}` (feuille ou ligne inconnue, 404 ; paramètre invalide, 400).

Suite : [[api.donnees.xivapi.exemples-quete-objet-action]].
