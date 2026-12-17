---
id: api.donnees.xivapi.pagination-et-limites
titre: "XIVAPI v2 — pagination et limites de débit"
type: reference
resume: "Les feuilles se parcourent avec limit et after, les recherches avec le curseur next ; aucune limite de débit n'est documentée et 60 requêtes parallèles ont toutes réussi."
tags: [xivapi, pagination, cursor, after, debit]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#xivapi
  - sources/api/donnees.md#verification-api-2026-12-06
liens: [api.synchronisation.general.regle-de-debit, api.donnees.general.choix-source, api.donnees.xivapi.icones-et-cartes, api.donnees.xivapi.v1-vers-v2, api.synchronisation.general.carrefour]
---
## Parcourir une feuille

`GET /sheet/{feuille}?limit=N&after=ID` renvoie N lignes après la ligne `ID` `[O]`. `rows=1,2,3` demande des lignes précises (ne pas combiner avec `after`, comportement indéfini). Testé :

```bash
curl -s "https://v2.xivapi.com/api/sheet/Mount?limit=2&fields=Singular&language=fr&after=3"
# {"rows":[{"row_id":4,"fields":{"Singular":"goobbue"}},{"row_id":5,"fields":{"Singular":"chocobo Legacy"}}]}
```

Boucle : relancer avec `after` = dernier `row_id` reçu, jusqu'à une liste vide. Certaines feuilles ont des sous-lignes (`ligne:sous-ligne`) ; dans ce cas la clé de ligne de la réponse les mentionne (non testé ici `[?]`).

## Parcourir une recherche

Quand les résultats sont partiels, la réponse contient `next` ; le renvoyer en `cursor` `[O]`. Avec un curseur, `sheets` et `query` sont ignorés ; `fields` n'est **pas reporté** : répéter `fields` (et `language`) avec le curseur, sinon la réponse revient avec les champs par défaut `[V]` (testé le 2026-12-06 : sans `fields`, `Icon`, `Name` et `Singular` ; avec `&fields=Name`, `Name` seul). L'absence de `next` signifie la fin. Testé (le curseur est un UUID) :

```bash
NEXT=$(curl -sG "$B/search" --data-urlencode 'sheets=Item' --data-urlencode 'query=Name~"Potion"' \
  --data-urlencode 'fields=Name' --data-urlencode 'limit=2' | jq -r .next)
curl -s "$B/search?cursor=$NEXT&limit=2&fields=Name"   # répéter fields avec le curseur
```

Le curseur est éphémère : ne pas le stocker (durée de vie non documentée `[?]`).

## Débit

- Aucune limite de débit n'est écrite dans la documentation `[O]` (pages recherche, logiciels, openapi) ; côté client, appliquer [[api.synchronisation.general.regle-de-debit]].
- Observé le 2026-12-06 : 60 requêtes `GET /sheet/Item/{n}` lancées par 20 en parallèle, 60 réponses 200, pas d'en-tête `ratelimit` ni `retry-after` `[V]` (un seul essai : ne pas en déduire une garantie).
- Les icônes sont servies avec `cache-control: public, max-age=604800, immutable` (voir [[api.donnees.xivapi.icones-et-cartes]]).
- Bonne pratique : copier localement ce dont on a besoin et ne pas interroger l'API à chaque affichage ; voir [[api.donnees.general.choix-source]] et [[api.synchronisation.general.carrefour]]. Le projet XIVAPI rappelle que l'accès Lodestone a disparu à cause d'une surutilisation en aval ([[api.donnees.xivapi.v1-vers-v2]]).
