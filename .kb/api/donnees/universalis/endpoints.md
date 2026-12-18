---
id: api.donnees.universalis.endpoints
titre: "Universalis — endpoints REST"
type: reference
resume: "Base https://universalis.app/api/v2 ; prix actuels /{monde-ou-centre}/{id}, historique /history/…, agrégats /aggregated/…, listes /worlds, /data-centers, /marketable, /tax-rates."
tags: [universalis, endpoints, rest, api]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#verification-api-2026-12-06
  - sources/api/donnees.md#universalis
liens: [api.donnees.universalis.exemples, api.donnees.universalis.mondes-et-centres]
---
Base `https://universalis.app/api/v2` (v1 historique, v3 en développement d'après le dépôt `[R]`). Aucune clé. Tous ces appels ont répondu 200 le 2026-12-06 `[V]`.

| Endpoint | Rôle |
|---|---|
| `GET /{monde\|centre\|région}/{ids}` | prix actuels et statistiques ; `ids` = un ou plusieurs `Item.row_id` séparés par des virgules (100 au plus : au-delà, la réponse reste 200 mais seuls les 100 premiers sont traités, testé le 2026-12-06 `[V]`) |
| `GET /history/{monde\|centre}/{ids}` | dernières ventes |
| `GET /aggregated/{monde\|centre}/{ids}` | prix min, ventes récentes, vitesse de vente, par centre et par région |
| `GET /marketable` | liste des objets échangeables |
| `GET /worlds`, `GET /data-centers` | mondes et centres |
| `GET /tax-rates?world=…` | taxe de vente par ville |
| `GET /extra/stats/most-recently-updated?world=…&entries=N` | objets récemment mis à jour |

## Paramètres utiles (testés)

`listings=N` (nombre d'annonces, 0 pour aucune), `entries=N` (ventes récentes), `fields=…` (réduire la réponse, avec des chemins comme `listings.pricePerUnit`, `items.minPrice` pour plusieurs objets), `entriesToReturn=N` pour `/history`. Utiliser `fields` pour que la réponse reste petite.

Champs principaux d'une réponse : `itemID`, `lastUploadTime` (millisecondes), `listings` (`pricePerUnit`, `quantity`, `hq`, `worldName`), `minPrice`, `minPriceNQ`, `minPriceHQ`, `averagePrice`, `currentAveragePrice`, `regularSaleVelocity`. NQ = qualité normale, HQ = haute qualité.

La page `/marketable` est servie avec `cache-control: public, max-age=300` : les listes changent peu. Les données viennent des joueurs qui envoient ce qu'ils voient (crowdsourcing) : un objet peu consulté peut avoir des prix périmés (`lastUploadTime`). Exemples complets : [[api.donnees.universalis.exemples]]. Mondes : [[api.donnees.universalis.mondes-et-centres]].
