---
id: api.donnees.garland-tools.etat-2026-et-limites
titre: "Garland Tools — état en 2026 et limites"
type: fiche
resume: "Garland répond toujours mais indique encore le patch 7.5, n'a pas de documentation ni de limite de débit publiées et son dépôt est inactif depuis 2023 : à utiliser en complément, jamais comme source unique."
tags: [garland-tools, etat, limites, risques]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "R"
perime_apres: 2027-02-19
sources:
  - sources/api/donnees.md#garland-tools
liens: [api.donnees.garland-tools.endpoints, api.donnees.general.choix-source, api.donnees.general.licences-conditions, api.donnees.teamcraft.carrefour, api.donnees.xivapi.carrefour]
---
## Constats du 2026-12-06

- Les URL de [[api.donnees.garland-tools.endpoints]] répondent (200) et la quête 70789 y est présente, avec le même nom français que chez XIVAPI `[V]`.
- Retard : `core/en/3/data.json` renvoie `patch.current = "7.5"` alors que le jeu est en 7.58 `[V]`. Les nouveautés récentes peuvent manquer.
- Dépôt `ufx/GarlandTools` (API GitHub) : licence MIT, dernier push 2023-10-18 `[R]`. Ce dépôt porte le code client ; il ne dit pas comment les données sont mises à jour. L'API de données n'est pas documentée : aucune garantie de stabilité.
- Aucune information de débit ni conditions d'utilisation lues `[?]`.

## Conseils

- Ne pas bâtir de fonction critique dessus : préférer [[api.donnees.xivapi.carrefour]] pour les données de base, [[api.donnees.teamcraft.carrefour]] pour « où trouver ».
- Si on l'utilise : mettre en cache (les fichiers changent par patch), prévoir un repli si l'URL tombe en 404, ne pas faire de requêtes en masse, identifier l'application.
- Recouper avec une deuxième source avant d'afficher une coordonnée ou un prix de vendeur `[M]`.
Voir [[api.donnees.general.licences-conditions]] et [[api.donnees.general.choix-source]].
