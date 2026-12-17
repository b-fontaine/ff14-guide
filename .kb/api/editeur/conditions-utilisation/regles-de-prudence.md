---
id: api.editeur.conditions-utilisation.regles-de-prudence
titre: Règles de prudence pour lire le Lodestone
type: fiche
resume: 'Pas de robots.txt publié : se limiter aux pages publiques, au débit faible, sans contourner de protection, avec identification honnête et suppression sur demande.'
tags: [prudence, robots-txt, debit, regles]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: M
sources: [sources/api/personnage-editeur.md#editeur-conditions-utilisation, sources/api/personnage-editeur.md#personnage-lodestone-scraping]
liens: [api.synchronisation.general.regle-de-debit, api.personnage.collections.lalachievements, api.synchronisation.general.frequences-et-cache, api.synchronisation.general.rgpd, api.personnage.verification-proprietaire.alternatives-client, api.editeur.conditions-utilisation.materiel-et-lodestone, api.editeur.conditions-utilisation.carrefour]
---
Fait : `robots.txt` renvoie **404** sur `fr/na/eu/de/jp.finalfantasyxiv.com`, `www`, `store`, `secure.square-enix.com` ; 302 vers « notfound » sur `forum.square-enix.com` ; 301 sur `lodestone.finalfantasyxiv.com` [O, testé deux fois sur plusieurs hôtes]. Donc aucune consigne robots ne s'applique, mais ce silence n'est pas un droit.

Règles retenues (prudence, pas avis juridique `[M]`) :
1. **Pages publiques uniquement.** Jamais de page de compte, jamais derrière une connexion, jamais de contournement d'un 403 ou d'une vérification anti-bot (voir le cas Lalachievements : [[api.personnage.collections.lalachievements]]).
2. **Débit faible** : règle unique de [[api.synchronisation.general.regle-de-debit]] (1 requête/s par hôte, 1 connexion à la fois, arrêt dès 429 ou 5xx, reprise espacée), relecture rare ([[api.synchronisation.general.frequences-et-cache]]). XIVAPI a vu son trafic Lodestone bloqué après surutilisation (constat A11).
3. **Cache d'abord** : ne rien relire sans nécessité.
4. **Identification honnête** : User-Agent explicite avec un contact ; pas d'usurpation de navigateur.
5. **Pas de données de joueurs au-delà du besoin** : [[api.synchronisation.general.rgpd]].
6. **Aucun outil de client** (plugins, hooks mémoire) : [[api.personnage.verification-proprietaire.alternatives-client]].
7. **Droits** : mention « © SQUARE ENIX », pas de monétisation, retrait sur demande ([[api.editeur.conditions-utilisation.materiel-et-lodestone]]).
8. **Plan B** : si l'éditeur change ses règles ou bloque, désactiver la lecture et passer en saisie manuelle.

Retour : [[api.editeur.conditions-utilisation.carrefour]].
