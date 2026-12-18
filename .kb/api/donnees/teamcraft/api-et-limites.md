---
id: api.donnees.teamcraft.api-et-limites
titre: "Teamcraft — API éventuelle, fraîcheur et pièges"
type: fiche
resume: "Teamcraft ne propose pas d'API publique documentée pour ses données ; le dépôt est mis à jour après chaque patch mondial (quêtes : 15 novembre 2026), avec un décalage possible."
tags: [teamcraft, api, fraicheur, limites]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "?"
perime_apres: 2027-02-19
sources:
  - sources/api/donnees.md#teamcraft
liens: [api.donnees.general.versions-patch, api.donnees.teamcraft.depot-et-fichiers, api.donnees.xivapi.carrefour]
---
## API

Aucune API HTTP documentée pour les données n'a été trouvée : les fichiers du dépôt sont la voie d'accès recommandée. L'application Teamcraft elle-même s'appuie sur ses propres services (comptes, listes, synchronisation) et sur un service de base de données dont les conditions n'ont pas été lues `[?]` : ne pas s'y connecter sans accord.

## Fraîcheur `[V]`

`quests.json` : dernier commit le 2026-11-15, message « feat(db): sync after latest global patch » ; précédent : 2026-09-08, « global 7.56 data ». Les mises à jour suivent donc les patchs (7.56 puis rattrapage) avec un décalage de jours ou de semaines. Comparer avec [[api.donnees.xivapi.carrefour]] qui répond avec 7.58x1 le 2026-12-06 : si le décalage gêne, préférer XIVAPI.

## Pièges

- Fichiers très gros ; entrées vides ; clés texte (`"70789"`) à convertir en nombres.
- Le dépôt change de structure avec les versions de l'application (le dépôt utilise Nx) : épingler un commit.
- Les fichiers `*.index` sont des index de recherche propres à l'application, pas des données à réutiliser `[?]`.
Voir aussi [[api.donnees.teamcraft.depot-et-fichiers]], [[api.donnees.general.versions-patch]].
