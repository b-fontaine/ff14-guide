---
id: api.synchronisation.general.rgpd
titre: 'Données personnelles : consentement, minimisation, suppression'
type: fiche
resume: Un nom de personnage lié à un joueur est une donnée personnelle ; stocker le minimum, avec consentement, durée limitée et suppression sur demande.
tags: [rgpd, consentement, suppression, donnees-personnelles]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: M
sources: [sources/api/personnage-editeur.md#synchronisation-general]
liens: [api.synchronisation.general.schema-et-identifiants, api.personnage.authentification.jamais-identifiants, game.guides.enfants.carrefour, api.personnage.verification-proprietaire.carrefour, api.editeur.forums.flux-rss, api.synchronisation.general.carrefour]
---
Principes généraux du RGPD (règlement UE 2016/679), rappelés de mémoire et non revérifiés ici `[M]` ; ceci n'est pas un avis juridique.

- **Consentement clair** : avant la première lecture, expliquer en une phrase ce qui est lu (pages publiques de son personnage) et stocké ; case à cocher, horodatée dans `personnage.consent_le` ([[api.synchronisation.general.schema-et-identifiants]]).
- **Minimisation** : stocker nom, monde, ID, niveaux de jobs, possessions ; pas de présentation (hors code de vérification éphémère), pas de liste d'amis ou de « Suivre », pas de contenu de forum d'autrui, rien de financier.
- **Pas d'identifiants Square Enix** : [[api.personnage.authentification.jamais-identifiants]].
- **Durée** : supprimer ou anonymiser un personnage inactif après un délai fixé (ex. 12 mois) ; purge automatique.
- **Suppression** : un bouton « Supprimer mes données » exécute `DELETE FROM personnage WHERE lodestone_id = ?` (cascade sur `lecture`, `job_niveau`, `possession`, `jalon_declare`) [V : cascade testée] ; vider aussi les journaux et sauvegardes selon une durée limitée.
- **Droit d'accès et d'export** : export JSON de ce qui est stocké.
- **Mineurs** : le public inclut des familles ; ne jamais lier le personnage d'un enfant à une identité réelle ni à un compte parent sans accord ([[game.guides.enfants.carrefour]]).
- **Tiers** : lire seulement le personnage vérifié du joueur ([[api.personnage.verification-proprietaire.carrefour]]) ; ne pas aspirer les pages d'autres joueurs.
- Les forums officiels contiennent des messages de joueurs : ne pas les copier en base ([[api.editeur.forums.flux-rss]]).

Retour : [[api.synchronisation.general.carrefour]].
