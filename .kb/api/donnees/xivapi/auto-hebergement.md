---
id: api.donnees.xivapi.auto-hebergement
titre: "Auto-héberger XIVAPI (boilmaster)"
type: pas-a-pas
resume: "boilmaster est le serveur libre (AGPL-3.0) derrière XIVAPI v2 ; il se lance en Docker ou avec cargo, mais demande environ 100 Go de disque pour les fichiers du jeu."
tags: [xivapi, boilmaster, docker, auto-hebergement]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "?"
sources:
  - sources/api/donnees.md#xivapi
  - https://github.com/ackwell/boilmaster
liens: [api.donnees.datamining.export-sqlite, api.donnees.datamining.outils-etat-2026, api.donnees.general.licences-conditions, api.donnees.xivapi.base-et-endpoints]
---
Quand utiliser : si l'on ne veut pas dépendre du service public (disponibilité, débit non garanti) tout en gardant la même API que [[api.donnees.xivapi.base-et-endpoints]]. Sinon, une copie locale en SQLite suffit souvent ([[api.donnees.datamining.export-sqlite]]).

## Ce qu'on sait `[O]` (README de `ackwell/boilmaster`, lu le 2026-12-06)

- Écrit en Rust (1.85 ou plus récent), s'appuie sur la bibliothèque `ironworks` ([[api.donnees.datamining.outils-etat-2026]]) et sur EXDSchema pour nommer les champs.
- Lancement source : `cargo run --release`. Image Docker : `ghcr.io/ackwell/boilmaster:latest`, port 8080 dans l'exemple de `docker-compose`, volume `persist` monté sur `/app/persist`.
- Espace disque : « environ 100 Go libres pour les correctifs » (patchs du jeu téléchargés).
- Configuration : `boilmaster.toml` ; toute clé peut être posée en variable d'environnement `BM_` + chemin en majuscules avec `_` (ex. `http.api1.sheet.limit.default` → `BM_HTTP_API1_SHEET_LIMIT_DEFAULT`). Lue au démarrage seulement.
- Avant toute exposition publique, changer `http.admin.auth.username` et `http.admin.auth.password`.
- Licence AGPL-3.0 : si le serveur est modifié et offert en réseau, publier les modifications.
- Dépôt non archivé, dernier push 2026-10-14 (API GitHub).

## Non vérifié `[?]`

Le mécanisme exact de téléchargement des correctifs (le service public s'appuie sur Thaliak pour repérer les nouvelles versions, constat A10) et la durée de première indexation n'ont pas été lus ni testés. Le serveur lit les fichiers du jeu : voir [[api.donnees.general.licences-conditions]] pour ce que cela implique.
