---
id: api.personnage.lodestone-scraping.selecteurs
titre: 'Sélecteurs CSS du Lodestone : structure et exemple'
type: fiche
resume: lodestone-css-selectors décrit, en JSON, le sélecteur, l'attribut et le type de chaque champ ; certaines regex dépendent de la langue du site.
tags: [selecteurs, css, lodestone-css-selectors, json]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
perime_apres: '2027-02-19'
sources: [sources/api/personnage-editeur.md#personnage-lodestone-scraping]
liens: [api.personnage.authentification.identifier-par-id, api.personnage.lodestone-scraping.carrefour, api.personnage.lodestone-scraping.parseurs]
---
Dépôt xivapi/lodestone-css-selectors (v0.52.1). Dossiers : `profile`, `freecompany`, `linkshell`, `cwls`, `pvpteam`, `search`. Fichiers profil : `character`, `attributes`, `gearset`, `classjob`, `achievements`, `minion`, `mount`.
`meta.json` associe chaque fichier à son URL, ex. `profile/classjob.json` → `https://%s.finalfantasyxiv.com/lodestone/character/%d/class_job/`.

Chaque champ : `selector`, parfois `attribute`, `regex` à groupes nommés, `type` (`string`, `integer`, `boolean`), `multiple` pour les listes.

```json
"BIO": { "selector": ".character__selfintroduction", "type": "string" }
```

Observé dans la page FR : classe `.character__selfintroduction` présente ; `.character__class__data > p` contient « Niveau 28 », alors que la regex du dépôt cherche `LEVEL (?P<Level>\d*)` [O]. Même HTML de structure, texte traduit : `na`/`eu`/`jp` « LEVEL », `de` « Stufe », `fr` « Niveau ». **Piège** : pour du français, lire le nombre par une regex `(\d+)` sans le mot.

Autres repères de classes (page FR) : liste de jobs `.character__job__level`, `.character__job__name`, `.character__job__exp` (page `class_job`) ; niveau « - » = job non débloqué.

Exemple exécuté (présentation du personnage) : voir [[api.personnage.authentification.identifier-par-id]] pour l'appel, puis `soup.select_one(".character__selfintroduction")` renvoie « - » si vide [V].

Retour : [[api.personnage.lodestone-scraping.carrefour]] ; parseurs : [[api.personnage.lodestone-scraping.parseurs]].
