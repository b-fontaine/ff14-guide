---
id: api.donnees.datamining.outils-etat-2026
titre: "Datamining — outils et état en 2026"
type: reference
resume: "Lumina (C#) et ironworks (Rust) sont à jour et lisent les fichiers du jeu ; SaintCoinach est l'ancêtre, peu actif ; boilmaster s'appuie sur ironworks."
tags: [datamining, lumina, ironworks, saintcoinach, etat]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "R"
perime_apres: 2027-02-19
sources:
  - sources/api/donnees.md#datamining
liens: [api.donnees.datamining.conditions-square-enix, api.donnees.datamining.csv-ffxiv-datamining, api.donnees.datamining.exdschema, api.donnees.general.meteo-calculee, api.donnees.xivapi.carrefour]
---
Tous ces outils lisent les fichiers de l'installation du jeu (archives SqPack) : il faut donc le jeu installé, ou une copie des fichiers.

| Outil | Langage | Licence | Dernier push (API GitHub, 2026-12-06) | État |
|---|---|---|---|---|
| **Lumina** `NotAdam/Lumina` | C# / .NET | WTFPL | 2026-11-25 | actif, base de la plupart des plugins Dalamud `[R]` |
| **ironworks** `ackwell/ironworks` | Rust | MIT | 2026-09-05 | actif ; utilisé par boilmaster |
| **SaintCoinach** `xivapi/SaintCoinach` | C# | WTFPL | 2025-10-27 | maintenu à bas régime ; le dépôt d'origine `ufx/SaintCoinach` est archivé (2021-06-14) |
| **XIVData Oxidizer** (Rust) | Rust | non lue | non lue | génère les CSV du dépôt datamining |
| **EXDViewer**, Godbert, Alpha | web / C# | — | — | explorateurs de feuilles `[R]` |

La page « logiciels » de XIVAPI recommande, quand on a une installation du jeu, une bibliothèque locale plutôt que l'API : « plus rapide et plus capable » `[O]`.

## Choisir

- Besoin ponctuel, sans installer le jeu : [[api.donnees.xivapi.carrefour]].
- Copie complète, sans compiler : [[api.donnees.datamining.csv-ffxiv-datamining]].
- Application .NET, plugin ou script : Lumina. Application Rust ou service : ironworks.
- Noms de colonnes à jour : toujours lire [[api.donnees.datamining.exdschema]].

SaintCoinach conserve un fichier de définitions `ex.json` par patch ; ffxiv-datamining en archive l'historique (dossier `ex`) `[O]`. Rappel de l'origine : l'algorithme de météo de [[api.donnees.general.meteo-calculee]] vient de SaintCoinach. Conditions d'utilisation : [[api.donnees.datamining.conditions-square-enix]].
