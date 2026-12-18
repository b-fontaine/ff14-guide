---
id: api.donnees.xivapi.icones-et-cartes
titre: "XIVAPI v2 — icônes et cartes en image"
type: pas-a-pas
resume: "/asset convertit un fichier .tex du jeu en png, jpg ou webp et /asset/map assemble une carte de zone ; les chemins viennent du champ Icon des lignes."
tags: [xivapi, asset, icones, cartes, images]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#xivapi
  - https://v2.xivapi.com/api/openapi.json
liens: [api.donnees.datamining.carrefour, api.donnees.general.licences-conditions]
---
## Icônes

Une ligne qui a une icône renvoie `Icon.id`, `Icon.path` et `Icon.path_hr1` (haute résolution) : par exemple `ui/icon/020000/020601.tex` pour la Potion (objet 4551). On l'obtient en image avec :

```bash
curl -s -o potion.png "https://v2.xivapi.com/api/asset?path=ui/icon/020000/020601.tex&format=png"
```
Testé : `png` donne une image 40x40 (2,9 ko), `webp` et `jpg` répondent aussi (200) ; avec `020601_hr1.tex` on obtient la version haute résolution (le `webp` pèse 7,8 ko). La réponse porte `cache-control: public, max-age=604800, immutable` : un cache navigateur ou CDN suffit, inutile de recopier les icônes si le site peut appeler l'API (CORS ouvert). Le paramètre `format` est requis `[O]` ; `version` est optionnel.

Le dossier d'une icône se déduit de son id : `ui/icon/` + id arrondi au millier inférieur sur 6 chiffres + `/` + id sur 6 chiffres (20601 → `020000/020601`, 4013 → `004000/004013`) `[V]` : déduit des chemins renvoyés, plutôt que de le recalculer, lire `Icon.path`.

## Cartes

`GET /asset/map/{territoire}/{index}` assemble la carte d'un territoire `[O]`. Les valeurs viennent du champ `Id` de la feuille `Map` (forme `s1d1/00`). Testé : `/asset/map/s1d1/00` renvoie un JPEG 2048x2048 d'environ 500 ko (Sastasha, `PlaceName` 35, `SizeFactor` 200).

```bash
curl -sG "$B/search" --data-urlencode 'sheets=Map' --data-urlencode 'query=Id="s1d1/00"' \
  --data-urlencode 'fields=Id,SizeFactor,PlaceName.Name'
```
`SizeFactor` sert à convertir une coordonnée 2D du jeu (`X:7.3 Y:6.0`) en pixels ; la formule exacte n'a pas été vérifiée ici `[?]`.

## Droits

Les images sont des contenus Square Enix : voir [[api.donnees.general.licences-conditions]] (usage non commercial, mention « © SQUARE ENIX »). Alternative locale : [[api.donnees.datamining.carrefour]].
