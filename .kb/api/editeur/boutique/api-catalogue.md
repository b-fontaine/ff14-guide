---
id: api.editeur.boutique.api-catalogue
titre: API de catalogue de la boutique en ligne
type: reference
resume: '`api.store.finalfantasyxiv.com/ffxivcatalog/api/` renvoie catégories et produits en JSON, sans authentification, mais n''est pas documentée.'
tags: [boutique, api, catalogue, json]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
perime_apres: '2027-02-19'
sources: [sources/api/personnage-editeur.md#editeur-boutique, sources/api/donnees.md#verification-api-2026-12-06]
liens: [game.guides.enfants.carrefour, api.synchronisation.general.frequences-et-cache, api.editeur.boutique.carrefour]
---
Découverte dans le script du site (`main.min.js`, variable `catalogApiBaseUrl`) le 2026-12-06 ; ce n'est pas une API publique officielle `[?]` quant au droit d'usage.

- Base : `https://api.store.finalfantasyxiv.com/ffxivcatalog/api/`.
- `categories?lang=fr-fr` ; `categories/<id>?lang=` ; `categories/<id>/sub/<id>?lang=` ; `products/?lang=fr-fr&currency=EUR` ; `products/ranking?lang=fr-fr&currency=EUR`, `products/hot?lang=fr-fr&currency=EUR` (le paramètre `currency` est **obligatoire** : sans lui, `{"msg":"invalid input parameter","status":20002}` ; avec `EUR`, 200, revérifié le 2026-12-06 [V]) ; `products/<id>?lang=&currency=` [O].
- Testé : `categories` 200 (`cache-control: max-age=60`) ; `products/` 200 : champs `id`, `skuId` (`MOG-01196`), `name`, `price`, `priceText`, `salePrice`, `distributionType`, `isGift`, `cartLimit`, `ranking`, `thumbnailUrl` [O].
- Lecture seule ; aucun jeton. Les noms des produits peuvent contenir des spoilers ou du marketing : ne pas les afficher tels quels à des enfants ([[game.guides.enfants.carrefour]]).

Cadence : au plus quelques fois par jour ([[api.synchronisation.general.frequences-et-cache]]).

Retour : [[api.editeur.boutique.carrefour]].
