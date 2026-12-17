---
id: api.donnees.universalis.exemples
titre: "Universalis — exemples testés avec curl"
type: pas-a-pas
resume: "Prix de la Potion (objet 4551) sur le centre Chaos, deux objets à la fois, agrégats et historique, avec les réponses réelles du 2026-12-06."
tags: [universalis, exemples, curl, prix, historique]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#universalis
liens: [api.donnees.general.licences-conditions, api.donnees.universalis.limites-de-debit, api.donnees.xivapi.exemples-quete-objet-action]
---
Base : `U=https://universalis.app/api/v2`. Identifiants d'objets : voir [[api.donnees.xivapi.exemples-quete-objet-action]] (Potion = 4551).

## Prix actuels, réponse allégée

```bash
curl -s "$U/Chaos/4551?listings=2&entries=2&fields=itemID,lastUploadTime,listings.pricePerUnit,listings.quantity,listings.hq,listings.worldName,minPrice,minPriceNQ,minPriceHQ,regularSaleVelocity,averagePrice"
```
```json
{"itemID":4551,"lastUploadTime":1796521111452,
 "listings":[{"pricePerUnit":1,"quantity":24,"worldName":"Moogle","hq":false},{"pricePerUnit":1,"quantity":7,"worldName":"Louisoix","hq":false}],
 "regularSaleVelocity":33.57143,"averagePrice":26.6875,"minPrice":1,"minPriceNQ":1,"minPriceHQ":2}
```
Une Potion vaut 1 gil au plus bas sur Chaos : c'est un objet de base. Convertir `lastUploadTime` (ms) en date : 1796521111452 ≈ 2026-12-06.

## Plusieurs objets

```bash
curl -s "$U/Light/4551,4552?listings=0&entries=0&fields=items.itemID,items.minPrice,items.averagePrice"
# {"items":{"4551":{"itemID":4551,"averagePrice":0,"minPrice":1},"4552":{"itemID":4552,"averagePrice":0,"minPrice":3}}}
```
Avec plusieurs identifiants, les objets sont dans `items`, indexés par identifiant.

## Agrégats centre et région

```bash
curl -s "$U/aggregated/Elemental/4551"
# {"results":[{"itemId":4551,"nq":{"minListing":{"dc":{"price":1,"worldId":48},"region":{"price":1,"worldId":24}},
#  "recentPurchase":{…},"averageSalePrice":{"dc":{"price":7.1875},"region":{"price":10294.1}},
#  "dailySaleVelocity":{"dc":{"quantity":55.1},"region":{"quantity":139.5}}},"hq":{…}}]}
```

## Historique des ventes

```bash
curl -s "$U/history/Chaos/4551?entriesToReturn=2"
```
Chaque entrée : `hq`, `pricePerUnit`, `quantity`, `timestamp` (secondes), `worldName`, `worldID`, et `buyerName` (nom du joueur acheteur : ne pas l'afficher ni le stocker, [[api.donnees.general.licences-conditions]]). La réponse contient aussi `regularSaleVelocity`, `stackSizeHistogram`.

## Taxe de vente

```bash
curl -s "$U/tax-rates?world=Moogle"
# {"Limsa Lominsa":5,"Gridania":5,"Ul'dah":5,"Ishgard":3,"Kugane":0,"Crystarium":3,"Old Sharlayan":0,"Tuliyollal":3}
```
Valeurs en pourcentage `[V]`. Ne jamais boucler sur des milliers d'objets sans lire [[api.donnees.universalis.limites-de-debit]].
