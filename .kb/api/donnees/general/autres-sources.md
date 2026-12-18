---
id: api.donnees.general.autres-sources
titre: "Autres sources de données, et celles à éviter"
type: reference
resume: "Compléments utiles (EXDViewer, Thaliak, bibliothèques client) et pièges (ffxiv-opcodes, endpoints Lodestone de XIVAPI v1, ancien XIVAPI)."
tags: [sources, exdviewer, thaliak, opcodes, eviter]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "R"
sources:
  - sources/api/donnees.md#xivapi
  - sources/api/donnees.md#datamining
  - sources/api/donnees.md#verification-api-2026-12-06
liens: [api.donnees.datamining.conditions-square-enix, api.donnees.datamining.opcodes-a-eviter, api.donnees.general.carrefour, api.donnees.general.versions-patch, api.donnees.xivapi.v1-vers-v2, api.personnage.collections.carrefour]
---
## Utiles

- **EXDViewer** (https://xiviewer.app/ ; l'ancienne adresse `exd.camora.dev` redirige (308) vers celle-ci, revérifié le 2026-12-06 `[V]`) : explorateur de feuilles dans le navigateur, indique aussi la version la plus récente `[R]` (cité par le README d'EXDSchema). Pratique pour trouver le nom d'une colonne avant d'écrire une requête XIVAPI.
- **Thaliak** (`CrystallineTools/Thaliak`, dernier push 2026-10-13) : suit les versions publiées du jeu ; XIVAPI s'en sert pour détecter les nouveaux patchs `[O]` (constat A10). Voir [[api.donnees.general.versions-patch]].
- **Clients XIVAPI** : Swift (`Eisenhuth/xivapi-swift`) et Java (`xiv-gear-planner/xivapi-java`) listés par XIVAPI ; le client Python `xivapi/xivapi-py` (dernier push 2022) vise la v1, **ne pas l'utiliser** `[R]`.
- **Dalamud** (`goatcorp/Dalamud`, AGPL-3.0) : cadre de plugins qui s'exécute dans le jeu ; hors sujet pour un site web.
- **FFXIV Collect**, **Lalachievements** : non vérifiés dans ce lot `[?]` (idée : collections de montures, mascottes, hauts faits d'un personnage ; voir [[api.personnage.collections.carrefour]]).

## À éviter

- **ffxiv-opcodes** et tout ce qui touche aux paquets réseau : voir [[api.donnees.datamining.opcodes-a-eviter]].
- **Endpoints `/character`, `/freecompany` de XIVAPI v1** : cassés depuis fin 2023 ([[api.donnees.xivapi.v1-vers-v2]]).
- **Plugins et outils qui lisent la mémoire du jeu** pour un site web : hors cadre du contrat ([[api.donnees.datamining.conditions-square-enix]]).
Retour : [[api.donnees.general.carrefour]].
