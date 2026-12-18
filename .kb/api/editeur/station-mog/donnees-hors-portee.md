---
id: api.editeur.station-mog.donnees-hors-portee
titre: 'Station Mog : données que le guide ne lit pas'
type: fiche
resume: 'Abonnement, paiements, temps de jeu, services optionnels : tout cela reste derrière la connexion et se demande au joueur.'
tags: [station-mog, abonnement, donnees]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: M
sources: [sources/api/personnage-editeur.md#editeur-station-mog]
liens: [api.editeur.guides-du-jeu.play-guide, api.synchronisation.general.rgpd, api.editeur.station-mog.carrefour, api.personnage.general.donnees-absentes]
---
Le contenu exact des pages de la Station Mog n'a **pas** été lu (connexion exigée, volontairement non tentée). D'après le Contrat d'utilisateur et le Lodestone `[M]` :

- gestion de l'abonnement et du mode de paiement, achats de la boutique, codes cadeaux ;
- services optionnels (renommage, transfert, serviteur supplémentaire) décrits dans le Play Guide ([[api.editeur.guides-du-jeu.play-guide]]) ;
- sécurité du compte (jetons logiciels et authentificateurs : notice officielle du 2026-09-15 sur les jetons logiciels, via résumé) `[R]`.

Pour le guide : demander au joueur en clair (« Avez-vous un abonnement actif ? ») plutôt que de le lire. Ne rien stocker de financier ([[api.synchronisation.general.rgpd]]).

Retour : [[api.editeur.station-mog.carrefour]] ; données de personnage : [[api.personnage.general.donnees-absentes]].
