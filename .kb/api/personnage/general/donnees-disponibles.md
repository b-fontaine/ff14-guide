---
id: api.personnage.general.donnees-disponibles
titre: Données de personnage lisibles sur le Lodestone
type: reference
resume: Profil, classes/jobs, montures, mascottes et compagnie libre sont lisibles ; hauts faits et attributs dépendent des réglages de confidentialité du joueur.
tags: [lodestone, profil, montures, jobs, hauts-faits, confidentialite]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#personnage-general, sources/api/personnage-editeur.md#personnage-collections]
liens: [api.personnage.lodestone-scraping.requetes-et-regions, api.personnage.collections.ffxiv-collect-api, api.personnage.general.carrefour]
---
URL relatives à `https://fr.finalfantasyxiv.com/lodestone/character/<id>/` (testé le 2026-12-06 sur un personnage public, sans compte). Les mêmes chemins existent sur `na`, `eu`, `de`, `jp`.

| Donnée | URL | Observé | Peut être masquée ? |
|---|---|---|---|
| Profil : race, divinité, compagnie libre, classe active et niveau, présentation | `/` | 200 [O] | non (page de base) |
| Équipement porté (icônes + infobulles `/equipment/tooltip/<n>`) | `/` | 200 [O] | non observé |
| Attributs (Force, etc.) | `/` (bloc replié) | présent [O] | réglage joueur [M] |
| Classes et jobs, niveau, expérience | `/class_job/` | 200 [O] | non observé |
| Montures | `/mount/` | 200 [O] | onglet grisé et 404 si vide [O] |
| Mascottes (minions) | `/minion/` | 404 quand vide [O] | idem |
| Accessoire de visage | onglet grisé [O] | — | — |
| Hauts faits | `/achievement/` | **403** sur le personnage testé [O] | oui, par défaut masqués d'après FFXIV Collect [R] |
| Compagnie libre | `/lodestone/freecompany/<id>/` | 200 [O] | non |

Notes :
- Un niveau de job vaut « - » quand le job n'est pas débloqué (page `class_job`) [O].
- La liste exacte des réglages de confidentialité du compte n'a pas été lue [M] ; ne pas la présumer.
- Les montures et mascottes n'affichent que des icônes avec un User-Agent de bureau : voir [[api.personnage.lodestone-scraping.requetes-et-regions]].
- Les hauts faits ont aussi un agrégat chez [[api.personnage.collections.ffxiv-collect-api]].

Retour : [[api.personnage.general.carrefour]].
