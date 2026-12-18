---
id: api.synchronisation.general.frequences-et-cache
titre: Fréquences de relecture, ETag et débit
type: reference
resume: Relire un personnage rarement (à la demande, au plus 1 fois par jour), les actualités toutes les 30 à 60 minutes ; ETag seulement là où il est honoré (FFXIV Collect), pas au Lodestone.
tags: [frequence, etag, cache, debit, '304']
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: V
sources: [sources/api/personnage-editeur.md#synchronisation-general, sources/api/personnage-editeur.md#personnage-collections, sources/api/personnage-editeur.md#editeur-forums, sources/api/personnage-editeur.md#editeur-lodestone]
liens: [api.synchronisation.general.regle-de-debit, api.personnage.lodestone-scraping.requetes-et-regions, api.synchronisation.general.carrefour]
---
Tests de requêtes conditionnelles du 2026-12-06 :

| Source | Validateur renvoyé | Résultat du test |
|---|---|---|
| FFXIV Collect `/api/characters/<id>` | `etag` faible | `If-None-Match` → **304** [V] |
| Forum RSS | `etag` + `last-modified` | `If-None-Match` et `If-Modified-Since` → **200** (ignorés) [O] |
| Lodestone (pages, Atom) | aucun | `cache-control: s-maxage=60` ; `If-Modified-Since` → 200 [O] |
| lodestonenews.com | — | `max-age=145` [O] |
| Catalogue boutique | — | `max-age=60` [O] |

Fréquences conseillées `[M]` :

| Donnée | Rythme | Déclencheur |
|---|---|---|
| Personnage (profil, jobs) | à la demande, ≥ 24 h entre deux lectures | le joueur ouvre sa fiche, ou après un patch |
| Montures, mascottes | idem, ≥ 24 h | idem |
| Hauts faits | ≥ 24 h | idem ; 403 mémorisé 7 jours |
| FFXIV Collect | ≥ 6 h (classements à 00/06/12/18 h ET) | idem |
| Actualités / maintenance | 30 à 60 min | planificateur |
| Notes de patch, DB version | 1 fois par jour + après annonce de mise à jour | planificateur |
| Boutique, forum | 1 à 4 fois par jour | planificateur |

Débit et conduite sur 429/5xx : règle unique dans [[api.synchronisation.general.regle-de-debit]] (1 requête/s par hôte, 1 en vol). Hors ETag, comparer un **hachage du corps** pour éviter des écritures inutiles. Pages à nombreuses sous-requêtes (montures en User-Agent de bureau) à éviter ([[api.personnage.lodestone-scraping.requetes-et-regions]]).

Retour : [[api.synchronisation.general.carrefour]].
