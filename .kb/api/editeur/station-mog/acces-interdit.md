---
id: api.editeur.station-mog.acces-interdit
titre: 'Station Mog : aucun accès automatisé'
type: fiche
resume: L'URL de la Station Mog redirige vers une connexion OAuth interne ; le guide ne s'y connecte jamais et ne traite jamais de mot de passe.
tags: [station-mog, oauth, interdit, securite]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#editeur-station-mog, sources/api/personnage-editeur.md#personnage-authentification]
liens: [api.personnage.authentification.pas-d-oauth-officiel, api.personnage.authentification.jamais-identifiants, api.editeur.station-mog.carrefour]
---
Observé le 2026-12-06 : `https://secure.square-enix.com/account/app/svc/mogstation/` → HTTP 302 vers `https://secure.square-enix.com/oauth/oa/oauthauth?response_type=code&redirect_uri=…&client_id=ffxiv_mog…` [O]. Aucune connexion n'a été tentée.

- Il s'agit d'un OAuth de l'éditeur pour son propre service ; aucune offre d'accès tiers trouvée ([[api.personnage.authentification.pas-d-oauth-officiel]]).
- Automatiser la connexion obligerait à manipuler identifiant, mot de passe, parfois jeton à usage unique : **interdit** pour ce guide ([[api.personnage.authentification.jamais-identifiants]]).
- Le Contrat d'utilisateur interdit de partager ses identifiants ; la clause 2.9 précise que le compte ne peut pas être utilisé par un autre que soi [O].
- Ce que le guide peut faire : un lien « Ouvrir la Station Mog » pour que le joueur gère son compte lui-même.

Retour : [[api.editeur.station-mog.carrefour]].
