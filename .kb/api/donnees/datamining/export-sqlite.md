---
id: api.donnees.datamining.export-sqlite
titre: "Exporter des feuilles du jeu vers SQLite"
type: pas-a-pas
resume: "Un script Python de 15 lignes télécharge un CSV de ffxiv-datamining et le charge dans une table SQLite ; testé sur la feuille Mount en français."
tags: [sqlite, export, csv, python, synchronisation]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#datamining
liens: [api.donnees.datamining.csv-ffxiv-datamining, api.donnees.xivapi.pagination-et-limites, api.synchronisation.general.carrefour]
---
But : avoir une copie locale interrogeable en SQL, rafraîchie à chaque patch ([[api.synchronisation.general.carrefour]]) `[M]` (conseil de conception). Source : [[api.donnees.datamining.csv-ffxiv-datamining]]. Les CSV viennent du dépôt `xivapi/ffxiv-datamining`, dossier `csv/{langue}/{feuille}.csv` `[R]` (README lu).

```python
import csv, io, sqlite3, urllib.request
BASE = "https://raw.githubusercontent.com/xivapi/ffxiv-datamining/master/csv/{lang}/{sheet}.csv"

def charger(db, sheet, lang="fr"):
    raw = urllib.request.urlopen(BASE.format(lang=lang, sheet=sheet)).read().decode("utf-8")
    rows = list(csv.reader(io.StringIO(raw)))
    head = [h or f"c{i}" for i, h in enumerate(rows[0])]
    head[0] = "row_id"
    db.execute(f'DROP TABLE IF EXISTS "{sheet}"')
    db.execute(f'CREATE TABLE "{sheet}" ({", ".join(chr(34)+h+chr(34) for h in head)})')
    db.executemany(f'INSERT INTO "{sheet}" VALUES ({",".join("?"*len(head))})', rows[1:])
    db.commit()

db = sqlite3.connect("ffxiv.db")
charger(db, "Mount")
print(db.execute('SELECT row_id, Singular FROM Mount WHERE Singular != "" LIMIT 3').fetchall())
# [('1', 'chocobo destrier'), ('4', 'goobbue'), ('5', 'chocobo Legacy')]
```
Ce script exact a été exécuté le 2026-12-06 : il produit les trois valeurs ci-dessus `[V]` (un seul essai sur une feuille, `Mount`, en français).

Améliorations à prévoir `[M]` : typer les colonnes (tout est du texte), indexer `row_id`, ne charger que les feuilles utiles (`Quest.csv` : 34 Mo `[V]`, mesuré), joindre les feuilles par `row_id`, enregistrer la version du jeu dans une table `meta`. Autre voie, sans fichier à télécharger : paginer XIVAPI avec `after` ([[api.donnees.xivapi.pagination-et-limites]]) et insérer les lignes. Les liens entre feuilles ne sont pas dépliés dans les CSV (faire les jointures) `[R]`.
