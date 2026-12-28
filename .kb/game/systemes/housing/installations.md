---
id: game.systemes.housing.installations
titre: 'Logement : mannequins, écurie, jardin, servants, partage et déménagement'
type: fiche
resume: Un domaine accueille mannequins, écurie à chocobos, jardin, sonnette des servants ; il se partage avec 3 amis et se déménage avec 15 % de remise.
tags: [housing, mannequin, ecurie, jardin, servants, partage, demenagement]
publics: [reprise, niveau-max]
patch: '7.58'
maj: '2026-12-29'
fiabilite: R
sources: [sources/game/systemes-d.md#housing, sources/game/audit-systemes.md]
liens: [game.systemes.chocobo-compagnon.carrefour, game.systemes.housing.decorer, game.systemes.housing.demolition-automatique, game.systemes.housing.loterie, game.systemes.jardinage.carrefour, game.systemes.mirages.carrefour, game.systemes.servants.carrefour]
---
Ce qu'on peut installer et faire d'un logement une fois acheté.

## Installations
- **Mannequins** : habillés d'une tenue, avec job, genre, race et pose. Pour exposer des tenues ou décorer ([[game.systemes.mirages.carrefour]]). `[R]`
- **Écurie à chocobos** (*Chocobo Stable*) : toute taille de domaine en a une, pour élever son compagnon ([[game.systemes.chocobo-compagnon.carrefour]]). Les appartements ont une écurie partagée devant l'immeuble. `[R]`
- **Sonnette** (*summoning bell*) : accès aux servants ([[game.systemes.servants.carrefour]]) ; une sonnette et un tableau des ventes (*market board*) sont près des immeubles. `[R]`
- **Jardin** : une, deux ou trois parcelles (petite, moyenne, grande) ; voir [[game.systemes.jardinage.carrefour]]. Pas de jardin en appartement. `[R]`
- **Ateliers et commerçants** : limités selon la taille ([[game.systemes.housing.decorer]]). `[R]`
- **Sonnette, réglage d'accès des visiteurs** : non couverts par les sources lues. Sur la carte, une maison jaune est fermée au public, une bleue est ouverte. `[?]`

## Partager
- Une maison individuelle se partage avec jusqu'à 3 amis (cohabitants, *tenants*) : ils peuvent utiliser écurie et jardin, déplacer et poser des meubles. Un appartement ne se partage pas. `[R]`
- Une maison de CL : l'accès dépend des droits de CL ; les chambres privées sont individuelles. `[M]`
- Livre de correspondance (*Message Book*) : les visiteurs laissent un mot et aiment le domaine. `[R]`

## Déménager
- Se faire attribuer un nouveau terrain par loterie ([[game.systemes.housing.loterie]]) avec environ 15 % de remise ; transfert de 40 objets d'extérieur et 400 d'intérieur, le reste en stock. `[R]`
- Entre maison individuelle et maison de CL : renoncer puis racheter au prix plein. `[R]`
- Renoncer : Logement > Réglages (*Estate Settings*) > « Céder le terrain » (*Relinquish Land*) ; « Détruire la chambre » (*Vacate Chambers*) pour une chambre. Les gils ne sont pas rendus ([[game.systemes.housing.demolition-automatique]]). `[R]`
- La bonne décision pour un joueur occasionnel : un appartement.
