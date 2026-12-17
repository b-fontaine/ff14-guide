---
id: api.donnees.universalis.limites-de-debit
titre: "Universalis — limites de débit et bonnes pratiques"
type: fiche
resume: "Une rafale de 80 requêtes simultanées a produit 2 réponses 429 ; les limites officielles chiffrées n'ont pas pu être lues, donc limiter le débit côté client et mettre en cache."
tags: [universalis, rate-limit, 429, cache]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#universalis
  - sources/api/donnees.md#verification-api-2026-12-06
liens: [api.synchronisation.general.regle-de-debit, api.donnees.universalis.carrefour, api.donnees.universalis.websocket, api.synchronisation.general.carrefour]
---
## Observé le 2026-12-06 `[V]`

80 requêtes `GET /Chaos/4551?listings=0&entries=0` lancées par 40 en parallèle : 78 réponses 200 et **2 réponses 429** (« Too Many Requests »). Un seul essai, non reproductible à l'identique. En outre, l'appel isolé n'a montré aucun en-tête `ratelimit`/`retry-after`. `/marketable` est servi avec `cache-control: public, max-age=300`.

## Non lu

La documentation officielle (https://docs.universalis.app/) répond 200 mais est rendue par JavaScript : elle n'est **pas analysable par curl** (revérifié le 2026-12-06) ; le dépôt (`docs/design/*.md`) ne donne pas de chiffres de débit. De mémoire, l'API accepterait de l'ordre de 25 requêtes par seconde `[M]` : **chiffre non vérifié**, à ne pas utiliser pour dimensionner. Le 429 observé ci-dessus venait d'une **rafale de 80 requêtes simultanées**, pas d'un rythme soutenu.

## Pratique

- Regrouper : une requête peut contenir plusieurs identifiants (`/Chaos/4551,4552`), mais seuls les 100 premiers sont traités : avec 101, 151 ou 301 identifiants la réponse est 200 et `itemIDs` n'en contient que 100 `[V]`.
- Appliquer la règle unique du dépôt : 1 requête par seconde, attente croissante sur 429 / 5xx ([[api.synchronisation.general.regle-de-debit]]).
- Mettre en cache les réponses quelques minutes (le marché bouge peu à l'échelle d'une visite) ; stocker `lastUploadTime` pour juger de la fraîcheur.
- Pour du temps réel, passer par [[api.donnees.universalis.websocket]] plutôt que d'interroger en boucle.
- Identifier son application (en-tête `User-Agent`) `[M]`.
Synchronisation locale : [[api.synchronisation.general.carrefour]]. Retour : [[api.donnees.universalis.carrefour]].
