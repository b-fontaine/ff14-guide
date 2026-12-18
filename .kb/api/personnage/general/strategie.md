---
id: api.personnage.general.strategie
titre: 'Du nom du personnage à la base locale : le parcours'
type: pas-a-pas
resume: 'Parcours en 5 étapes : le joueur donne nom et monde, le guide trouve l''ID Lodestone, le joueur le confirme, le guide lit les pages publiques et les stocke.'
tags: [personnage, id-lodestone, parcours]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#personnage-general, sources/api/personnage-editeur.md#personnage-authentification]
liens: [api.personnage.authentification.identifier-par-id, api.personnage.verification-proprietaire.code-dans-presentation, api.personnage.general.donnees-disponibles, api.personnage.lodestone-scraping.requetes-et-regions, api.synchronisation.general.frequences-et-cache, api.personnage.lodestone-scraping.confidentialite-et-erreurs, api.personnage.general.donnees-absentes]
---
Contexte : le guide veut connaître l'état du personnage d'un joueur occasionnel sans lui demander de mot de passe. Les pages et URL citées ont été lues le 2026-12-06 `[O]` ; l'enchaînement en 5 étapes est une conception proposée `[M]`.

1. **Saisie.** Le joueur donne le nom du personnage et son monde (ou son centre de données). Rien d'autre.
2. **Recherche.** Requête sur la page de recherche du Lodestone, `character/?q=<nom>&worldname=<monde>` : le résultat donne l'**ID Lodestone** (entier, ex. `/lodestone/character/1/`) `[O]`. Détail : [[api.personnage.authentification.identifier-par-id]].
3. **Confirmation.** Si plusieurs homonymes, le joueur choisit (classe, niveau et compagnie libre affichés dans les résultats). Pour une preuve de propriété, voir [[api.personnage.verification-proprietaire.code-dans-presentation]].
4. **Lecture.** Pages publiques : profil, classes/jobs, montures, mascottes, hauts faits. Voir [[api.personnage.general.donnees-disponibles]] et [[api.personnage.lodestone-scraping.requetes-et-regions]].
5. **Stockage et rafraîchissement.** On range le résultat dans la base locale avec la date de lecture, puis on relit rarement : [[api.synchronisation.general.frequences-et-cache]].

Si une page répond « Vous n'avez pas accès à cette page » (HTTP 403 `[O]`, observé sur les hauts faits), le joueur a masqué cette donnée : le guide lui demande de la saisir à la main ou de la rendre publique (voir [[api.personnage.lodestone-scraping.confidentialite-et-erreurs]]).

Ce qui reste hors d'atteinte est listé dans [[api.personnage.general.donnees-absentes]].
