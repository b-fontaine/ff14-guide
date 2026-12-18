---
id: api.personnage.verification-proprietaire.carrefour
titre: Prouver qu'un personnage appartient au joueur
type: carrefour
resume: 'On fait coller un code court dans la présentation du profil Lodestone, puis on le relit sur la page publique : aucune connexion Square Enix.'
tags: [verification, propriete, presentation, carrefour]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#personnage-verification-proprietaire]
liens: [api.personnage.authentification.pas-d-oauth-officiel, api.personnage.verification-proprietaire.code-dans-presentation, api.personnage.verification-proprietaire.alternatives-client, api.personnage.general.carrefour, api.personnage.authentification.carrefour]
---
Sans OAuth ([[api.personnage.authentification.pas-d-oauth-officiel]]), la preuve de propriété passe par le seul champ qu'un propriétaire peut modifier et que tout le monde peut lire : la présentation du profil.

- [[api.personnage.verification-proprietaire.code-dans-presentation]] : déroulé, code d'exemple, pièges.
- [[api.personnage.verification-proprietaire.alternatives-client]] : plugins Dalamud et ACT, interdits par les conditions d'utilisation, non recommandés.

Utile pour : éviter qu'un joueur suive le personnage d'un autre, ou afficher des données privées à fournir à la main. Contexte : [[api.personnage.general.carrefour]], [[api.personnage.authentification.carrefour]].
