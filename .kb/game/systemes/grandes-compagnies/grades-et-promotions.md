---
id: game.systemes.grandes-compagnies.grades-et-promotions
titre: "Grades et promotions de grande compagnie (liste complète)"
type: reference
resume: "Une grande compagnie compte 19 grades de soldat 3e classe à général ; seuls les 11 premiers (jusqu'à capitaine) sont atteignables ; les promotions se paient en sceaux et certaines exigent quêtes, carnet de chasse ou escouade."
tags: [grande-compagnie, grade, promotion, sous-lieutenant, sceaux]
publics: [essai, reprise, niveau-max, tous]
patch: "7.58"
maj: 2026-12-29
fiabilite: R
sources:
  - sources/game/systemes-a.md#grandes-compagnies-general
  - sources/game/systemes-a.md
  - sources/game/systemes-a.md#grandes-compagnies-grades
  - https://ffxiv.consolegameswiki.com/wiki/Grand_Company
  - sources/recherche/2026-12-06-verification-faits-de-jeu.md
  - sources/game/audit-systemes.md
liens: [game.systemes.escouades.grades-debloques, game.systemes.grandes-compagnies.logement-et-sous-lieutenant, game.systemes.grandes-compagnies.carnet-de-chasse-de-compagnie, game.systemes.escouades.carrefour, game.systemes.grandes-compagnies.changer-de-compagnie, game.systemes.grandes-compagnies.carrefour]
---
Les noms français sont ceux des données du jeu `[O]` ; ils sont identiques pour les trois compagnies (le nom de la compagnie s'ajoute devant dans l'équivalent anglais, par exemple *Storm Private Third Class* pour soldat 3e classe). On est promu auprès de l'**officier du personnel**, en dépensant des sceaux `[R]`.

| N° | Grade (FR) | Grade (EN) | Sceaux à dépenser pour l'atteindre `[?]` | Plafond de sceaux | Condition pour l'atteindre `[R]` |
|---|---|---|---|---|---|
| 1 | **soldat 3e classe** | Private Third Class | — | 10 000 | grade de départ |
| 2 | **soldat 2e classe** | Private Second Class | 2 000 | 15 000 | — |
| 3 | **soldat 1re classe** | Private First Class | 3 000 | 20 000 | — |
| 4 | **caporal** | Corporal | 4 000 | 25 000 | — |
| 5 | **adjudant** | Sergeant Third Class | 5 000 | 30 000 | carnet de chasse rang 1 ; débloque les mandats de grande compagnie (*Grand Company leves*) de niveau 30 à 40 |
| 6 | **sergent** | Sergeant Second Class | 6 000 | 35 000 | débloque les Prises de guerre (*Expert Delivery*) |
| 7 | **sergent-major** | Sergeant First Class | 7 000 | 40 000 | — |
| 8 | **major** | Chief Sergeant | 8 000 | 45 000 | quête « Opération Dzemael » (*Shadows Uncast*, niveau 44, exige sergent-major) |
| 9 | **sous-lieutenant** | Second Lieutenant | 9 000 | 50 000 | quête « Opération Val d'Aurum » (*Gilding the Bilious*, niveau 47) ; carnet de chasse rang 2 ; débloque logement, Chasse, escouades, changement de compagnie |
| 10 | **lieutenant** | First Lieutenant | 10 000 | 80 000 | mission d'escouade « Subtilisation de cristaux (important) » (*Flagged Mission: Crystal Recovery*, voir [[game.systemes.escouades.grades-debloques]]) ; manuels de recrutement |
| 11 | **capitaine** | Captain | 0 | 90 000 | mission d'escouade « Destruction des forces spéciales impériales (important) » (*Flagged Mission: Sapper Strike*) après 5 missions d'incursion (*Command Missions*) différentes |

Les grades au-dessus de capitaine existent dans le menu mais **ne sont pas atteignables** `[R]` : sous-commandant (Second Commander) ; commandant (First Commander) ; colonel (High Commander) ; sous-maréchal (Rear Marshal) ; vice-maréchal (Vice Marshal) ; maréchal (Marshal) ; grand maréchal (Grand Marshal) ; général (Champion).

## Points clés
- Pour atteindre **sous-lieutenant** (grade 9) : 2 000 + 3 000 + … + 9 000 = **44 000 sceaux** dépensés au total d'après le tableau, plus les deux quêtes de donjon (Dzemael, Val d'Aurum) `[?]` : la colonne des sceaux semble décalée d'un rang par rapport à `GrandCompanyRank.RequiredSeals` (vérification indépendante) ; le total est à contrôler en jeu.
- **Sous-lieutenant** est le grade le plus utile : [[game.systemes.grandes-compagnies.logement-et-sous-lieutenant]].
- Le carnet de chasse aide à les atteindre : [[game.systemes.grandes-compagnies.carnet-de-chasse-de-compagnie]].
- Le **lieutenant** et le **capitaine** passent par l'escouade : [[game.systemes.escouades.carrefour]].
- Après un changement de compagnie, on repart du bas : [[game.systemes.grandes-compagnies.changer-de-compagnie]].

Quêtes de grade : « Opération Dzemael » et « Opération Val d'Aurum » existent en trois versions (Maelstrom, Deux Vipères, Immortels) et envoient dans la Forteresse de Dzemael (*Dzemael Darkhold*) et le Val d'Aurum (*The Aurum Vale*) `[O]`.


Voir aussi : [[game.systemes.grandes-compagnies.carrefour]] pour tout le sujet des grandes compagnies.
