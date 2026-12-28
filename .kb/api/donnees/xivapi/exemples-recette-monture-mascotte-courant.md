---
id: api.donnees.xivapi.exemples-recette-monture-mascotte-courant
titre: "XIVAPI v2 — exemples testés : recette, monture, mascotte, vent éthéré"
type: pas-a-pas
resume: "Comment lire une recette, chercher une monture ou une mascotte et lister les vents éthérés (*Aether Currents*) par zone, requêtes vérifiées le 2026-12-06."
tags: [xivapi, exemples, recette, monture, mascotte, vent-ethere, courant-etheré, curl]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: "V"
sources:
  - sources/api/donnees.md#xivapi
liens: [api.donnees.teamcraft.carrefour, api.donnees.xivapi.exemples-quete-objet-action, api.donnees.xivapi.pagination-et-limites, game.vol.general.carrefour]
---
Suite de [[api.donnees.xivapi.exemples-quete-objet-action]]. Base : `B=https://v2.xivapi.com/api`.

## Recette (feuille `Recipe`)

Les ingrédients sont un tableau : la syntaxe `Ingredient[0]` est refusée (400), utiliser `Ingredient[].Name`.

```bash
curl -sG "$B/search" --data-urlencode 'sheets=Recipe' --data-urlencode 'query=ItemResult.Name="Potion"' \
  --data-urlencode 'fields=ItemResult.Name,CraftType.Name,RecipeLevelTable.ClassJobLevel,AmountResult,Ingredient[].Name,AmountIngredient' \
  --data-urlencode 'language=fr'
```
Extrait : recette `row_id` 1118, `AmountResult:3`, `CraftType` « Alchimie », niveau 12, `AmountIngredient:[1,1,1,0,0,0,1,1]` et ingrédients « Eau distillée », « Gui de Tinolqa », « Chanterelle », puis des lignes vides (`row_id:0`, `Name:""`) et deux éclats (« Éclat d'eau », « Éclat de foudre »). Il y a toujours 8 emplacements : ignorer ceux à 0 `[V]` (requête exécutée et revérifiée par un vérificateur indépendant le 2026-12-06). Les quantités sont dans `AmountIngredient`, à l'indice correspondant.

## Monture (feuille `Mount`) et mascotte (feuille `Companion`)

```bash
curl -sG "$B/search" --data-urlencode 'sheets=Mount' --data-urlencode 'query=Singular~"chocobo"' \
  --data-urlencode 'fields=Singular,Icon,Order' --data-urlencode 'limit=2' --data-urlencode 'language=fr'
# row_id 25 "gros chocobo", row_id 45 "chocobo noir" (Icon.id 4013 et 4036)
curl -sG "$B/search" --data-urlencode 'sheets=Companion' --data-urlencode 'query=Singular~"carbuncle"' \
  --data-urlencode 'fields=Singular,Icon' --data-urlencode 'language=fr'
# row_id 151 "Carbuncle péridot", 152 "Carbuncle héliodore"
```
Le nom d'une monture ou d'une mascotte est dans `Singular`, pas `Name`. Certains noms français sortent en minuscules (« chocobo destrier ») ou mêlés d'anglais (« chocobo Legacy ») : c'est la donnée du jeu, ne pas « corriger » à la main `[V]` (réponses réelles, ids 25, 45, 151, 152). Les lignes sans nom (`Singular:""`) sont des emplacements vides. Les listes complètes se récupèrent par [[api.donnees.xivapi.pagination-et-limites]]. Le lien entre une monture et l'objet qui la débloque n'a pas été testé `[?]`.

## Vents éthérés (feuilles `AetherCurrent`, `AetherCurrentCompFlgSet`)

```bash
curl -s "$B/sheet/AetherCurrentCompFlgSet/1?language=fr&fields=Territory.PlaceName.Name,Territory.Name"
# {"row_id":1,"fields":{"Territory":{"value":397,…,"fields":{"Name":"r2f1","PlaceName":{…"Name":"Hautes terres du Coerthas occidental"}}}}}
curl -s "$B/sheet/AetherCurrentCompFlgSet?limit=2&language=fr&fields=Territory,AetherCurrents[].Quest.Name"
```
Un ensemble (`AetherCurrentCompFlgSet`) correspond à une zone et liste jusqu'à 15 vents éthérés (« courants éthérés » dans d'anciens guides) `[V]` (requêtes exécutées) ; ceux qui sont liés à une quête ont `Quest` renseigné (ex. vent 2818048 → quête 67144, « Une trahison millénaire »), les autres (`Quest.value: 0`) sont des vents à trouver en exploration. Les coordonnées des vents ne figurent pas dans ces champs : non testé `[?]` (chercher côté Teamcraft : [[api.donnees.teamcraft.carrefour]]). Côté jeu, les vents éthérés servent à débloquer le vol : [[game.vol.general.carrefour]].
