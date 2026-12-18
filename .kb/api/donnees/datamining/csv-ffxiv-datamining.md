---
id: api.donnees.datamining.csv-ffxiv-datamining
titre: "Dépôt xivapi/ffxiv-datamining : CSV par langue et par patch"
type: pas-a-pas
resume: "Le dépôt xivapi/ffxiv-datamining publie toutes les feuilles du jeu en CSV, par langue, avec un commit par patch (dernier : 7.58h1, 2026-12-01) ; idéal pour une copie locale."
tags: [datamining, csv, github, ffxiv-datamining]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
perime_apres: 2027-02-19
sources:
  - sources/api/donnees.md#datamining
liens: [api.donnees.datamining.export-sqlite, api.donnees.general.licences-conditions, api.donnees.general.versions-patch]
---
Dépôt : https://github.com/xivapi/ffxiv-datamining (533 étoiles, pas de licence déclarée, dernier push 2026-12-01). Commits récents : « 7.58h1 » (2026-12-01), « update submodules » (2026-11-18), « 7.58 » (2026-11-10) `[V]`. Un commit par patch rend le diff entre versions lisible.

## Contenu

`csv/{cn,de,en,fr,ja,ko,tc}/<Feuille>.csv`, plus `docs/` (notes de recherche), `research/`, `ex/` (historique de `ex.json` de SaintCoinach), `uld/`. Les CSV sont produits avec XIVData Oxidizer (`cargo run -- "<dossier du jeu>"`) `[O]`.

## Format observé (`csv/fr/Mount.csv`)

Première ligne : en-tête `#,Singular,Plural,Adjective,…,Icon,…` ; la colonne `#` est le `row_id`. Exemple de ligne : `1,chocobo destrier,chocobos destriers,…`. Les colonnes sans nom explicite peuvent apparaître sous forme `Unknown…` `[V]`. Le dossier `fr` contient plus d'un millier de fichiers (l'API GitHub tronque la liste à 1000) ; `Quest.csv` pèse environ 34 Mo.

```bash
curl -sO https://raw.githubusercontent.com/xivapi/ffxiv-datamining/master/csv/fr/Mount.csv
```
Pour un tout-en-un, cloner le dépôt (plusieurs centaines de Mo `[?]`) ou, mieux, ne télécharger que les feuilles voulues à chaque patch.

## Limites

- Les CSV sont bruts : pas de dépliement des liens entre feuilles (faire des jointures sur `row_id`), noms de colonnes dépendants de l'outil d'extraction.
- Absence de licence déclarée : voir [[api.donnees.general.licences-conditions]].
- Conversion : [[api.donnees.datamining.export-sqlite]]. Fraîcheur et 8.0 : [[api.donnees.general.versions-patch]].
