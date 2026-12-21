---
id: api.donnees.general.licences-conditions
titre: "Licences et conditions d'usage des données"
type: fiche
resume: "Les données appartiennent à Square Enix ; les outils sont sous licences libres (MIT, WTFPL, AGPL) ; un usage non commercial avec la mention « © SQUARE ENIX » est le cadre le plus sûr, et rien n'est garanti pour le reste."
tags: [licence, conditions, square-enix, droits]
publics: [tous]
patch: "7.58"
maj: 2026-12-21
fiabilite: "?"
sources:
  - sources/api/donnees.md#datamining
  - sources/api/donnees.md#teamcraft
  - sources/api/donnees.md#xivapi
liens: [api.donnees.datamining.conditions-square-enix, api.donnees.general.carrefour, api.donnees.teamcraft.licence-et-reutilisation, api.donnees.universalis.endpoints, api.donnees.xivapi.auto-hebergement, api.donnees.xivapi.icones-et-cartes]
---
Cette note n'est pas un avis juridique.

## Les données du jeu

- Textes, images, icônes, musiques sont la propriété de Square Enix. La licence officielle d'utilisation des contenus (https://support.na.square-enix.com/rule.php?id=5382&tag=authc, lue le 2026-12-06) autorise de façon révocable un usage **non commercial** de captures, textes en jeu, vidéos, contenus du site officiel et musique, avec la mention « © SQUARE ENIX », sans modification excessive, et interdit la vente et toute recette `[O]`. Elle vise les comptes nord-américains et ne parle ni d'extraction de données ni d'outils tiers.
- Les API (XIVAPI, Garland, Universalis) republient ces données ; leurs conditions propres n'ont pas toutes pu être lues (`[?]` pour Garland, FFLogs).
- Datamining et outils tiers : voir [[api.donnees.datamining.conditions-square-enix]].

## Licences des outils (API GitHub, 2026-12-06)

| Projet | Licence |
|---|---|
| ffxiv-teamcraft | MIT ([[api.donnees.teamcraft.licence-et-reutilisation]]) |
| Universalis (serveur) | MIT |
| Garland Tools (code du dépôt `ufx/GarlandTools`) | MIT |
| Lumina, SaintCoinach | WTFPL |
| ironworks | MIT |
| boilmaster (XIVAPI v2) | AGPL-3.0 ([[api.donnees.xivapi.auto-hebergement]]) |
| Dalamud, Penumbra | AGPL-3.0 |
| xivapi/ffxiv-datamining, EXDSchema | aucune licence déclarée : droits par défaut, usage à demander `[?]` |

Une licence MIT sur du code ne donne aucun droit sur les images ou textes de Square Enix qu'il contient.

## Bonnes pratiques

- Projet non commercial, gratuit et sans publicité, avec « © SQUARE ENIX » en pied de page.
- Mettre en cache, citer la source des données (XIVAPI, Universalis…), identifier son application dans le `User-Agent` quand l'API l'accepte.
- Ne pas recopier les images en masse : appeler `/asset` (cache fourni) ([[api.donnees.xivapi.icones-et-cartes]]). Exception décidée par le propriétaire du site le 2026-12-21 : les cartes de zone du site (65 cartes copiées une fois, réduites, mises en cache, une seconde entre deux requêtes), voir [[api.donnees.xivapi.icones-et-cartes]].
- Données de marché : `buyerName` apparaît dans l'historique d'Universalis ; ne pas afficher de noms de joueurs ([[api.donnees.universalis.endpoints]]).
Retour : [[api.donnees.general.carrefour]].
