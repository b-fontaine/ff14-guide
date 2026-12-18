---
id: api.personnage.collections.ffxiv-collect-api
titre: 'API FFXIV Collect : endpoints et objet personnage'
type: reference
resume: '`https://ffxivcollect.com/api/` sert les collections du jeu et celles d''un personnage par ID Lodestone, en JSON, en 4 langues, avec ETag.'
tags: [ffxiv-collect, api, json, montures, minions]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#personnage-collections, sources/api/donnees.md#verification-api-2026-12-06]
liens: [api.synchronisation.general.frequences-et-cache, api.personnage.collections.ffxiv-collect-limites, api.personnage.collections.carrefour]
---
Documentation : `https://ffxivcollect.com/api/docs` (collection Postman). Tous les appels ci-dessous ont été testés le 2026-12-06, sans clé.

- Catalogue : `GET /api/mounts`, `/minions`, `/achievements`, `/emotes`, `/orchestrions`, `/hairstyles`, `/outfits`, `/relics`, `/triad/cards`, `/leves`, etc., plus `…/<id>`.
- Langue : `?language=fr` (aussi `en`, `de`, `ja`) ne s'applique **qu'au catalogue** [V] : `GET /api/mounts/8?language=fr` renvoie la description en français, mais `/api/characters/<id>/mounts/owned?language=fr` renvoie la description en anglais (paramètre ignoré, revérifié le 2026-12-06). Pour des noms français, lire le catalogue et croiser par `id` avec les possessions.
- Recherche (Ransack) : `ATTRIBUT_LOCALE_PRÉDICAT=valeur`, par exemple `/api/minions?name_en_start=wind-up`, `id_in=1..5` ; les critères sont combinés en ET.
- Personnage : `GET /api/characters/<id_lodestone>` ; possessions `GET /api/characters/<id>/mounts/owned` et `…/missing` ; idem `/minions/…`.

Objet `characters/<id>` : `id`, `name`, `server`, `data_center`, `last_parsed`, `verified`, puis pour chaque collection `{count, total, public}` (achievements, mounts, minions, emotes, facewear…), plus des classements.

```bash
curl -s -A "ff14-guide/0.1" "https://ffxivcollect.com/api/characters/<id>"
curl -s -A "ff14-guide/0.1" "https://ffxivcollect.com/api/characters/<id>/mounts/owned"   # descriptions en anglais ; croiser par id avec /api/mounts?language=fr
```

Cache : `ETag` faible et `cache-control: max-age=0, private, must-revalidate` : envoyer `If-None-Match` pour économiser ([[api.synchronisation.general.frequences-et-cache]]).
Un `404` sur un ID inconnu [O]. Limites et conditions : [[api.personnage.collections.ffxiv-collect-limites]].

Retour : [[api.personnage.collections.carrefour]].
