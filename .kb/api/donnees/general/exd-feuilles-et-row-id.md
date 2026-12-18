---
id: api.donnees.general.exd-feuilles-et-row-id
titre: "Feuilles Excel (EXD) du jeu et identifiants stables"
type: fiche
resume: "Le jeu stocke ses données dans des feuilles « Excel » (fichiers EXH/EXD) numérotées par ligne ; ce row_id est l'identifiant stable à utiliser partout."
tags: [exd, feuilles, row-id, schema, exh]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "?"
sources:
  - sources/api/donnees.md#xivapi
  - sources/api/donnees.md#datamining
liens: [api.donnees.datamining.exdschema, api.donnees.general.choix-source, api.donnees.xivapi.base-et-endpoints]
---
## Principe `[O]`

Dans les archives du jeu (SqPack), la catégorie 0A contient des feuilles « Excel » (rien à voir avec Microsoft Excel), faites d'un en-tête (`.exh`) et de données (`.exd`) binaires. Le jeu ne conserve pas les noms de colonnes : c'est le projet EXDSchema qui les fournit ([[api.donnees.datamining.exdschema]]). XIVAPI, Lumina, ironworks et les CSV de datamining lisent toutes ces feuilles.

## Quelques feuilles utiles (noms vérifiés dans `/sheet` ou dans les réponses)

`Quest`, `Item`, `Action`, `Recipe`, `Mount`, `Companion` (mascottes), `Achievement`, `ENpcResident` (PNJ), `PlaceName`, `Map`, `AetherCurrent`, `ClassJob`, `CraftType`, `ItemUICategory`. La liste complète : `GET https://v2.xivapi.com/api/sheet`.

## Identifiants

- Chaque ligne a un `row_id` entier, stable d'un patch à l'autre (une ligne n'est pas réattribuée ; elle peut être vidée) `[M]` : non recoupé sur plusieurs versions ici.
- Exemples réels : quête « Un projet d'envergure cosmique » = `Quest` 70789 ; Potion = `Item` 4551 ; Rempart = `Action` 7531 ; recette de Potion = `Recipe` 1118.
- Une même ligne porte parfois aussi un identifiant texte (`Quest.Id` = `KinGwk101_05253`) : utile pour recouper avec les scripts du jeu, pas pour les liens.
- Les liens entre feuilles sont des `row_id` d'une autre feuille (`IssuerStart` → `ENpcResident` 1052591). XIVAPI les déplie avec `fields=IssuerStart.Singular` ([[api.donnees.xivapi.base-et-endpoints]]).
- Les lignes vides existent (`Singular:""`) : filtrer les noms vides.
- Certaines feuilles ont des sous-lignes (ligne et sous-ligne) : comportement non testé `[?]`.

Les mêmes `row_id` servent chez Garland Tools, Teamcraft et Universalis (`itemID` = `Item.row_id`, vérifié : 4551 partout) : voir [[api.donnees.general.choix-source]].
