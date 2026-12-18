---
id: api.synchronisation.general.carrefour
titre: 'Synchronisation avec une base locale : vue d''ensemble'
type: carrefour
resume: 'Architecture conseillée pour stocker personnage, actualités et fiches : base SQLite, clés stables, ETag quand il marche, débit bas, reprise sur erreur, RGPD.'
tags: [synchronisation, base-locale, sqlite, carrefour]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: V
sources: [sources/api/personnage-editeur.md#synchronisation-general]
liens: [api.synchronisation.general.regle-de-debit, api.synchronisation.general.architecture, api.synchronisation.general.schema-et-identifiants, api.synchronisation.general.frequences-et-cache, api.synchronisation.general.detection-patch-et-reprise, api.synchronisation.general.rgpd, api.personnage.general.carrefour, api.editeur.general.carrefour, api.donnees.general.carrefour, api.donnees.datamining.carrefour]
---
Le guide lit des sources externes (Lodestone, FFXIV Collect, flux, XIVAPI) et garde un état local. Six questions :

- [[api.synchronisation.general.architecture]] : quels composants, dans quel ordre, avec quelles garanties.
- [[api.synchronisation.general.schema-et-identifiants]] : schéma SQLite indicatif, clés, pièges d'ID.
- [[api.synchronisation.general.frequences-et-cache]] : à quelle fréquence relire quoi, ETag, débit.
- [[api.synchronisation.general.regle-de-debit]] : la règle unique de débit (1 req/s) et la conduite sur 429.
- [[api.synchronisation.general.detection-patch-et-reprise]] : détecter un patch, reprendre après erreur.
- [[api.synchronisation.general.rgpd]] : consentement, minimisation, suppression.

Sources de données : [[api.personnage.general.carrefour]], [[api.editeur.general.carrefour]], [[api.donnees.general.carrefour]], [[api.donnees.datamining.carrefour]].
