---
id: api.personnage.authentification.jamais-identifiants
titre: 'Règle absolue : jamais les identifiants Square Enix'
type: fiche
resume: Le guide ne demande jamais identifiant ni mot de passe Square Enix et n'automatise jamais la connexion à la Station Mog ou au Lodestone.
tags: [securite, mot-de-passe, station-mog, regle]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#personnage-authentification, sources/api/personnage-editeur.md#editeur-conditions-utilisation]
liens: [api.editeur.station-mog.acces-interdit, api.editeur.conditions-utilisation.contrat-utilisateur, api.personnage.authentification.carrefour]
---
Règle de conception, non négociable :

1. **Aucun champ** « identifiant Square Enix », « mot de passe », « code à usage unique » dans le guide, ni dans ses formulaires, journaux ou URL.
2. **Aucune automatisation** de connexion (script, navigateur piloté, session volée) vers la Station Mog, le Lodestone connecté ou la boutique.
3. **Aucune lecture** des cookies ou jetons du joueur.

Pourquoi, avec les textes lus :
- Le Contrat d'utilisateur (FR) interdit de **partager** son identifiant et son mot de passe SQUARE ENIX avec quiconque, hors tuteur légal, enfant mineur et SQUARE ENIX [O].
- Une notice officielle (2021-08-25) rappelle que le personnel ne demande jamais de mot de passe et que les faux sites imitent le Lodestone [O].
- Un guide qui demande ces données ressemble à un site d'hameçonnage et exposerait le joueur à une sanction de compte `[M]`.

Message type pour le joueur : « Je n'ai pas besoin de votre mot de passe. Donnez-moi le nom et le monde de votre personnage ; je lis la page publique de votre personnage. »

Voir aussi : [[api.editeur.station-mog.acces-interdit]], [[api.editeur.conditions-utilisation.contrat-utilisateur]]. Retour : [[api.personnage.authentification.carrefour]].
