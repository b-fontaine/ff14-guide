---
id: api.donnees.xivapi.exemples-quete-objet-action
titre: "XIVAPI v2 — exemples testés : quête, objet, action"
type: pas-a-pas
resume: "Trois requêtes en français qui fonctionnent (quête 70789, objet 4551, action 7531), avec les extraits de réponse réels du 2026-12-06."
tags: [xivapi, exemples, quete, objet, action, curl]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#xivapi
liens: [api.donnees.general.exd-feuilles-et-row-id, api.donnees.xivapi.base-et-endpoints, api.donnees.xivapi.exemples-recette-monture-mascotte-courant, api.donnees.xivapi.recherche]
---
Base : `B=https://v2.xivapi.com/api`. Les trois requêtes ont été exécutées le 2026-12-06 et leurs extraits sont réels `[V]`. Toutes ces réponses portent `"version":"a6763f1ad063eb10"` (= `latest`, 7.58x1). Rappel des paramètres : [[api.donnees.xivapi.base-et-endpoints]].

## Quête (feuille `Quest`)

```bash
curl -s "$B/sheet/Quest/70789?language=fr&fields=Name,Id,PlaceName.Name,ClassJobLevel,IssuerStart.Singular,GilReward"
```
```json
{"row_id":70789,"fields":{"ClassJobLevel":[10,0],"GilReward":922,"Id":"KinGwk101_05253",
 "IssuerStart":{"value":1052591,"sheet":"ENpcResident","row_id":1052591,"fields":{"Singular":"Namingway"}},
 "Name":"Un projet d'envergure cosmique","PlaceName":{"value":3706,"sheet":"PlaceName","row_id":3706,"fields":{"Name":"Vieille Sharlayan"}}}}
```
`ClassJobLevel` est un tableau (niveau requis en premier). `Id` est l'identifiant textuel interne ; `row_id` est l'identifiant stable ([[api.donnees.general.exd-feuilles-et-row-id]]). Le nom anglais de cette quête est « A Cosmic Homecoming » (recherche en `language=en`). Pour trouver une quête par nom, voir [[api.donnees.xivapi.recherche]].

## Objet (feuille `Item`)

```bash
curl -s "$B/sheet/Item/4551?language=fr&fields=Name,Description,Icon,StackSize,PriceMid,ItemUICategory.Name"
```
Extrait réel : `"Description":"Cette mixture restaure instantanément un petit nombre de PV."`, `"Icon":{"id":20601,"path":"ui/icon/020000/020601.tex","path_hr1":"ui/icon/020000/020601_hr1.tex"}`, `"ItemUICategory":{"value":44,…,"fields":{"Name":"Médicament"}}`. Le nom français de l'objet 4551 est « Potion ». Piège : demander `LevelItem` entier renvoie toute la ligne de niveau d'objet (des dizaines de champs) ; écrire `LevelItem.value` ou ne rien demander.

## Action (feuille `Action`) avec description

```bash
curl -s "$B/sheet/Action/7531?language=fr&fields=Name,ClassJobLevel,Recast100ms&transient=Description"
```
```json
{"row_id":7531,"fields":{"Name":"Rempart","ClassJobLevel":8,"Recast100ms":900},
 "transient":{"Description":"Réduit de 20% vos dégâts subis.\nAugmente de 15% les effets curatifs sur vous.\nDurée : 20s"}}
```
Avec `language=en` : `"Name":"Rampart"`. Le texte de description est dans la ligne « transitoire » : d'où `transient=Description`. `Recast100ms` est en dixièmes de seconde (900 = 90 s). Le champ `ClassJob` vaut `{"value":-1}` pour cette action de rôle (partagée entre jobs) : interprétation `[?]`, non confirmée par une source.

Voir ensuite [[api.donnees.xivapi.exemples-recette-monture-mascotte-courant]].
