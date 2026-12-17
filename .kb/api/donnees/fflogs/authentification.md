---
id: api.donnees.fflogs.authentification
titre: "FFLogs API v2 — authentification OAuth (client credentials)"
type: pas-a-pas
resume: "Créer un client API sur fflogs.com, échanger identifiant et secret contre un jeton à POST /oauth/token, puis appeler le GraphQL public sur /api/v2/client avec Authorization: Bearer."
tags: [fflogs, oauth, client-credentials, token]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "R"
sources:
  - sources/api/donnees.md#fflogs
  - sources/api/donnees.md#verification-api-2026-12-06
liens: [api.donnees.fflogs.requetes-personnage, api.donnees.fflogs.utilite-occasionnels, api.personnage.authentification.carrefour]
---
## Flux `[R]` (recherche web du 2026-12-06 ; schéma officiel lisible sur `/v2-api-docs/ff/`)

1. Sur le compte FFLogs, créer un « client » API (identifiant + secret). Le secret ne doit jamais être mis dans une page web ni dans ce dépôt.
2. Demander un jeton :
```bash
curl -s -u "$FFLOGS_ID:$FFLOGS_SECRET" -d grant_type=client_credentials https://www.fflogs.com/oauth/token
```
3. Appeler le GraphQL public avec `Authorization: Bearer <jeton>`, endpoint `https://www.fflogs.com/api/v2/client` : données publiques uniquement, sans l'autorisation du joueur. Un autre flux (code d'autorisation) existe pour les données privées d'un utilisateur, sous `/api/v2/user` `[M]`.

## Testé sans identifiants (2026-12-06) `[V]`

`POST https://www.fflogs.com/oauth/token` avec `grant_type=client_credentials` mais sans `client_id` : réponse 400, `{"error":"invalid_request", … "hint":"Check the `client_id` parameter"}` : l'endpoint existe et attend bien un client. `https://www.fflogs.com/api/docs` renvoie un 302 vers `/human-challenge` (vérification anti-bot : ne pas la contourner) alors que `https://www.fflogs.com/v2-api-docs/ff/` répond 200 (revérifié le 2026-12-06). **Aucun appel authentifié n'a été fait** (pas de client enregistré).

## Conséquences

- Le jeton et le secret doivent rester côté serveur : un site statique ne peut pas appeler FFLogs directement sans exposer le secret ([[api.donnees.fflogs.utilite-occasionnels]]).
- Les conditions d'utilisation (https://articles.fflogs.com/help/rpg-logs-api-terms-of-service) n'ont pas pu être lues `[?]`.
Suite : [[api.donnees.fflogs.requetes-personnage]]. Cas des comptes joueurs : [[api.personnage.authentification.carrefour]].
