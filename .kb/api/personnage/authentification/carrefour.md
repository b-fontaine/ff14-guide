---
id: api.personnage.authentification.carrefour
titre: 'Authentification : pas de « connexion FF14 » officielle'
type: carrefour
resume: Aucun OAuth ni API de personnage publics de Square Enix ; on identifie le personnage par son ID Lodestone, jamais par les identifiants du joueur.
tags: [authentification, oauth, square-enix, carrefour]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#personnage-authentification]
liens: [api.personnage.authentification.pas-d-oauth-officiel, api.personnage.authentification.identifier-par-id, api.personnage.authentification.jamais-identifiants, api.personnage.verification-proprietaire.carrefour, api.editeur.station-mog.carrefour, api.editeur.conditions-utilisation.carrefour, api.personnage.general.carrefour]
---
Question de départ : « se connecter avec son compte FF14 » pour lire son personnage. Réponse établie : **non, rien d'officiel pour un site tiers**.

- [[api.personnage.authentification.pas-d-oauth-officiel]] : ce qui existe réellement (OAuth interne, connexion Lodestone) et ce qu'on n'a pas trouvé.
- [[api.personnage.authentification.identifier-par-id]] : la solution réaliste, nom + monde, puis ID Lodestone.
- [[api.personnage.authentification.jamais-identifiants]] : règle absolue sur les mots de passe et la Station Mog.

Voir aussi : [[api.personnage.verification-proprietaire.carrefour]] (prouver la propriété), [[api.editeur.station-mog.carrefour]], [[api.editeur.conditions-utilisation.carrefour]], [[api.personnage.general.carrefour]].
