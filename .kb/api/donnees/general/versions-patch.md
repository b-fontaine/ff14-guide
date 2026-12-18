---
id: api.donnees.general.versions-patch
titre: "Versions du jeu : suivre et épingler un patch"
type: fiche
resume: "XIVAPI expose chaque version (7.0 … 7.58, latest) ; épingler une version rend les résultats reproductibles, et la 8.0 (2027-02-23) obligera à tout resynchroniser."
tags: [version, patch, epingler, 7.58, evercold]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
perime_apres: 2027-02-19
sources:
  - sources/api/donnees.md#xivapi
  - sources/api/donnees.md#garland-tools
liens: [api.donnees.general.exd-feuilles-et-row-id, api.synchronisation.general.carrefour]
---
## Voir les versions

```bash
curl -s https://v2.xivapi.com/api/version
```
Le 2026-12-06 : une liste de versions de `7.0` à `7.58`, avec des variantes intermédiaires (`7.57x1`, `7.58x1`…). `7.58` = clé `a72e645591e5bf8b` ; `latest` = `7.58x1` = clé `a6763f1ad063eb10`. La clé hexadécimale est aussi renvoyée dans chaque réponse (`"version"`) `[V]`. Les versions antérieures à 7.0 ne figurent pas (essai `version=6.0` : 400 « unknown version »).

## Épingler

Ajouter `&version=7.58` (nom ou clé) à `/sheet`, `/search`, `/asset` : testé sur l'action 7531 → réponse `"version":"a72e645591e5bf8b"`. Sans paramètre, le serveur répond avec la dernière version, donc les réponses changent à chaque patch. Le schéma de colonnes peut aussi être épinglé (`schema=…`), et chaque réponse indique le sien (`exdschema@2:rev:e773c41a…`) `[V]`.

## Fraîcheur des sources (2026-12-06)

- XIVAPI : 7.58x1 (à jour).
- `xivapi/ffxiv-datamining` : commit « 7.58h1 » du 2026-12-01 `[V]`.
- Teamcraft : dernière synchronisation de `quests.json` le 2026-11-15 (« sync after latest global patch ») `[V]`.
- Garland Tools : `core/data.json` indique `patch.current` = `7.5` `[V]` : en retard.

## Plan pour la 8.0

Evercold sort le 2027-02-23. À ce moment : relancer les synchronisations ([[api.synchronisation.general.carrefour]]), vérifier que `latest` pointe sur 8.0 avant de s'en servir en production, comparer les `row_id` utilisés, et garder une copie 7.58 si on doit décrire l'ancien état. Les identifiants peuvent aussi changer de schéma (nouvelles colonnes) : épingler `schema`. Voir [[api.donnees.general.exd-feuilles-et-row-id]].
