---
id: api.donnees.general.langues
titre: "Langues des données : fr, en, de, ja"
type: reference
resume: "Le jeu fournit les textes en anglais, français, allemand et japonais ; XIVAPI les choisit avec language ou @lang, les CSV par dossier, Teamcraft par clé."
tags: [langues, fr, localisation, language]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: R
sources:
  - sources/api/donnees.md#xivapi
  - sources/api/donnees.md#datamining
  - sources/api/donnees.md#teamcraft
liens: [api.donnees.datamining.csv-ffxiv-datamining, api.donnees.general.choix-source, api.donnees.teamcraft.lire-les-json]
---
Quatre langues sont des textes officiels du client mondial : `en`, `fr`, `de`, `ja`. Les dépôts de CSV ajoutent des versions chinoise (`cn`), coréenne (`ko`) et taïwanaise (`tc`), qui vivent sur des patchs différents `[R]`.

| Source | Comment choisir le français |
|---|---|
| XIVAPI v2 | `language=fr` (défaut pour les champs sans indication), ou `fields=Name@lang(fr)`, ou `Name@fr` dans une recherche |
| CSV ffxiv-datamining | dossier `csv/fr/` ([[api.donnees.datamining.csv-ffxiv-datamining]]) |
| Teamcraft | objet `{"name":{"en":…,"fr":…}}` dans les JSON ([[api.donnees.teamcraft.lire-les-json]]) |
| Garland Tools | `/db/doc/item/fr/3/4551.json` (la langue est dans l'URL) ; recherche `lang=fr` |
| Universalis | pas de texte (identifiants seulement) |

Exemple : la quête 70789 est « Un projet d'envergure cosmique » en français (XIVAPI, Garland et Teamcraft concordent, testé), « A Cosmic Homecoming » en anglais, « Ein Projekt bis in die Unendlichkeit » en allemand (Teamcraft).

Règles : stocker les identifiants, pas les noms ; prévoir un repli sur l'anglais quand le français est vide (les lignes inutilisées ont un nom vide) ; ne jamais traduire à la main un nom que la base fournit (convention du projet, voir [[api.donnees.general.choix-source]]). Les noms de jobs et d'actions du guide sont ceux du français officiel : les lire dans la base plutôt que de les saisir.
