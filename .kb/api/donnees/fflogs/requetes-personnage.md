---
id: api.donnees.fflogs.requetes-personnage
titre: "FFLogs API v2 — lire un personnage"
type: reference
resume: "La requête GraphQL characterData.character prend (name, serverSlug, serverRegion) ou lodestoneID et expose les classements ; rateLimitData indique les points restants ; schéma lu, requête non exécutée."
tags: [fflogs, graphql, personnage, classements]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "R"
sources:
  - sources/api/donnees.md#fflogs
  - sources/api/donnees.md#verification-api-2026-12-06
liens: [api.donnees.fflogs.authentification, api.donnees.fflogs.utilite-occasionnels]
---
La documentation du schéma (https://www.fflogs.com/v2-api-docs/ff/) répond **200** et se lit sans compte (revérifié le 2026-12-06) ; seule `https://www.fflogs.com/api/docs` renvoie un 302 vers `/human-challenge` `[V]`. Le schéma confirme `CharacterData.character(id, name, serverSlug, serverRegion, lodestoneID)` : `lodestoneID` désigne un personnage « à la place de `id` » `[R]` et `RateLimitData{limitPerHour, pointsSpentThisHour, pointsResetIn}` `[R]`. La requête ci-dessous a été écrite d'après ce schéma mais **n'a pas été exécutée** (aucun client FFLogs, aucun appel authentifié) `[M]`.

```graphql
query {
  characterData {
    # soit (name, serverSlug, serverRegion), soit lodestoneID
    character(lodestoneID: 0) {   # remplacer 0 par l'ID Lodestone du personnage
      name
      zoneRankings            # meilleurs classements par combat pour une zone
    }
  }
  rateLimitData { limitPerHour pointsSpentThisHour pointsResetIn }
}
```
Envoi : `POST https://www.fflogs.com/api/v2/client` avec `{"query": "..."}` et l'en-tête `Authorization: Bearer ...` ([[api.donnees.fflogs.authentification]]).

Ce qu'on peut lire d'un personnage `[M]` : classements par combat et par job, meilleurs pourcentages (« parses »), progression de raid par zone ; les rapports (`reportData`) donnent les combats d'un groupe. Les arguments de `zoneRankings` (`zone`, `difficulty`...) et le coût en points de chaque requête sont à relire dans le schéma officiel avant usage `[?]`. Un personnage peut masquer ses journaux.

La limite est un budget de points par heure (les requêtes lourdes coûtent plus) `[M]`, d'où l'intérêt de `rateLimitData`. Mettre en cache. Les données concernent le contenu de raid : voir [[api.donnees.fflogs.utilite-occasionnels]].
