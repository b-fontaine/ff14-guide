---
id: api.donnees.xivapi.v1-vers-v2
titre: "XIVAPI — différences entre la v1 et la v2"
type: fiche
resume: "La v2 est une réécriture non compatible (sheets, fields, EXDSchema, nouvelle recherche) ; la v1 répond encore mais seulement par un message de dépréciation, et les endpoints de personnage ont disparu."
tags: [xivapi, v1, v2, migration, deprecation]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#xivapi
  - sources/recherche/2026-12-06-rapport-deep-research.md#a10
liens: [api.donnees.xivapi.auto-hebergement, api.donnees.xivapi.base-et-endpoints, api.donnees.xivapi.recherche, api.personnage.general.carrefour, api.personnage.lodestone-scraping.carrefour]
---
Si un tutoriel parle de `xivapi.com/item/…` ou de `columns=`, il décrit la v1 : ne pas le suivre.

## Ce qui a changé `[O]` (guide de migration)

| v1 | v2 |
|---|---|
| `content`, `indexes` | `sheets` |
| `columns` | `fields` |
| schéma maison | EXDSchema (`xivdev/EXDSchema`) |
| champs calculés nombreux | presque tous retirés (rien d'inventé : seules les données du jeu) |
| `GameContentLinks` (liens inverses) | supprimé |
| syntaxe de recherche multiple (Elasticsearch) | une seule syntaxe ([[api.donnees.xivapi.recherche]]) |

La v2 est une réimplémentation « from scratch » ; le serveur est boilmaster ([[api.donnees.xivapi.auto-hebergement]]).

## État de la v1 en 2026 `[V]`

Testé le 2026-12-06 : `GET https://xivapi.com/item/4551` répond 200 avec un JSON d'erreur `{"Error":true,"Subject":"XIVAPI V1 DEPRECATION", …, "Message":"For migration docs, see https://v2.xivapi.com/docs/migrate"}`. Le domaine `xivapi.com` redirige l'accueil vers `v2.xivapi.com`. Les anciennes pages de documentation `xivapi.com/docs/...` redirigent vers `https://v2.xivapi.com/api/docs`. Ne pas écrire que la v1 est « hors ligne » : elle répond, mais sans données.

## Personnages et compagnies libres

XIVAPI ne fournit plus ces données `[O]` : les endpoints Lodestone de la v1 ont cessé de fonctionner fin 2023 (blocage par le Lodestone après une surutilisation en aval) et aucun retour n'est prévu en v2 (« no current plans »). Voir [[api.personnage.general.carrefour]] et [[api.personnage.lodestone-scraping.carrefour]] ; XIVAPI renvoie vers des parseurs du Lodestone public (nodestone, godestone, NetStone) à héberger soi-même.

Suite : [[api.donnees.xivapi.base-et-endpoints]].
