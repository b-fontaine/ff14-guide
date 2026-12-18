---
id: api.donnees.xivapi.recherche
titre: "XIVAPI v2 — syntaxe de recherche"
type: reference
resume: "/search prend sheets et query ; chaque clause est champ+opérateur+valeur, avec + et - pour imposer ou exclure, et le suffixe @langue pour chercher dans une autre langue."
tags: [xivapi, search, recherche, syntaxe]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#xivapi
  - https://v2.xivapi.com/docs/guides/search/
liens: [api.donnees.xivapi.base-et-endpoints, api.donnees.xivapi.pagination-et-limites, api.donnees.xivapi.v1-vers-v2]
---
`GET /search` interroge une ou plusieurs feuilles `[O]`. Paramètres : `sheets` (liste séparée par des virgules), `query`, `fields`, `language`, `limit`, `cursor`. Voir aussi [[api.donnees.xivapi.base-et-endpoints]].

## Clauses `[O]`

`[champ][opérateur][valeur]`, séparées par des espaces.

- Opérateurs : `=` égalité exacte, `~` correspondance partielle de texte, `>=` `>` `<=` `<` pour les nombres.
- Valeurs : texte entre guillemets, nombre, `true`/`false`.
- `+clause` : doit correspondre ; `-clause` : ne doit pas correspondre ; sans préfixe, au moins une clause doit correspondre et le `score` classe les résultats.
- Groupes : `+(ClassJobLevel=80 ClassJobLevel=90)`.
- Champ imbriqué : `ItemResult.Name`, tableau : `ClassJobLevel[0]`, `BaseParam[].Name`, langue : `Name@ja`.
- Avec plusieurs feuilles, seuls les champs communs à toutes sont utilisables.

La requête doit être encodée (le `+` en particulier) : avec curl, utiliser `-G --data-urlencode`.

## Exemples testés

```bash
curl -sG "https://v2.xivapi.com/api/search" \
  --data-urlencode 'sheets=Quest' \
  --data-urlencode 'query=+Name~"cosmique" +ClassJobLevel[0]>=10' \
  --data-urlencode 'fields=Name' --data-urlencode 'language=fr' --data-urlencode 'limit=3'
# {"results":[{"score":1.47,"sheet":"Quest","row_id":67555,"fields":{"Name":"La lance cosmique"}},
#             {"score":1.27,"sheet":"Quest","row_id":70789,"fields":{"Name":"Un projet d'envergure cosmique"}}]}
```

Recherche d'un mot dans deux langues à la fois (testé, `Item`) : `Name@fr="Potion" Name@ja~"ポーション"`, puis `fields=Name@lang(ja),Name@lang(fr),Name@lang(de)` renvoie `"Heiltrank"`, `"Potion"`, `"ポーション"`.

## Pièges

- `~"Cosmo"` ne trouve pas « cosmique » : la correspondance partielle porte sur des mots/sous-chaînes du texte, tester avec le mot entier `[V]` (essai : « Cosmo » en français n'a rien renvoyé, « cosmique » a fonctionné).
- Le tri est par pertinence, pas par identifiant : pour tout lister, préférer `/sheet` ([[api.donnees.xivapi.pagination-et-limites]]).
- Il n'existe plus de recherche inversée (`GameContentLinks`) en v2 : [[api.donnees.xivapi.v1-vers-v2]].
