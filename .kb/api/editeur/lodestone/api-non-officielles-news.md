---
id: api.editeur.lodestone.api-non-officielles-news
titre: 'lodestonenews.com : API JSON communautaire des actualités'
type: fiche
resume: lodestonenews.com renvoie les actualités du Lodestone en JSON par catégorie et par langue ; la catégorie maintenance donne début et fin.
tags: [lodestonenews, api, maintenance, json]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#editeur-lodestone]
liens: [api.editeur.lodestone.flux-atom, api.editeur.lodestone.carrefour]
---
Service communautaire (même auteur que FFXIV Collect ; code `skyborn-industries/lodestone`), **pas** de Square Enix.

Testé le 2026-12-06, HTTP 200, sans clé :
- `GET https://lodestonenews.com/news/maintenance` → tableau d'objets `{id, url, title, time, start, end}` ; l'objet de la maintenance du Lodestone du 7 déc. donnait `start` `2026-12-07T11:00:00Z` et `end` `2026-12-08T04:00:00Z` [O].
- `GET /news/all` → objet avec `topics` et d'autres catégories ; `GET /news/updates?locale=fr` → liste en français. Autres catégories annoncées sur le site : topics, notices, maintenance, updates, status, developers' blog.
- `cache-control: max-age=145` [O]. Documentation détaillée non lue.

Avantage : horaires de maintenance déjà extraits. Limites : dépendance à un tiers bénévole, régions `na/eu/fr/de/jp` ; prévoir un repli sur les flux officiels ([[api.editeur.lodestone.flux-atom]]).

Autres projets de ce genre (paquets `lodestone-news`, `mattantonelli/lodestone`) cités par une recherche web : non vérifiés `[?]`.

Retour : [[api.editeur.lodestone.carrefour]].
