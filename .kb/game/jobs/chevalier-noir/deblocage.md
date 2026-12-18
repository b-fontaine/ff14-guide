---
id: game.jobs.chevalier-noir.deblocage
titre: Chevalier noir — débloquer le job
type: fiche
resume: 'Chevalier noir : quête « Un cadavre tout Fray », niveau 50, donnée par citoyen ishgardais à Ishgard - Les Contreforts (X:13.3 Y:8.9) ; le job démarre au niveau 30 ; jouable en essai gratuit.'
tags:
- chevalier-noir
- tank
- deblocage
publics:
- tous
patch: '7.58'
maj: 2026-12-06
fiabilite: O
sources:
- sources/game/jobs-tanks.md#chevalier-noir
- https://ffxiv.consolegameswiki.com/wiki/Dark_Knight
- sources/recherche/2026-12-06-rapport-deep-research.md
- sources/game/jobs-tanks.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/67589
- https://v2.xivapi.com/api/sheet/ClassJob/32
- sources/game/complements.md#actions-offertes
liens:
- game.extensions.heavensward.carrefour
- game.guides.essai-gratuit.carrefour
- game.jobs.chevalier-noir.carrefour
- game.jobs.chevalier-noir.competences
- game.jobs.chevalier-noir.quetes-de-job
---

Contexte : Le Chevalier noir est le job tank de *Heavensward* ; il n'a pas de classe de base. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **Un cadavre tout Fray** (*Our End*), id `67589` | `[O]` |
| Niveau requis | N'importe quelle classe ou job de combat niveau 50 | `[O]` |
| PNJ | citoyen ishgardais (*Ishgardian citizen*) | `[O]` |
| Lieu | Ishgard - Les Contreforts X:13.3 Y:8.9 (Ishgard) | `[O]` |
| Quêtes préalables directes | Sombre spectacle (*A Dark Spectacle*), id `67646`, niveau 50, citoyen ishgardais (*Ishgardian citizen*), Ishgard - Les Contreforts X:13.3 Y:8.9 | `[O]` |
| Niveau de départ du job | 30 (feuille ClassJob, `StartingLevel`) | `[O]` |
| Extension | Heavensward (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Deux quêtes concurrentes dans la source : la feuille ClassJob désigne *Our End* comme quête de déblocage ; *A Dark Spectacle* est son prérequis direct (quête d'entrée, même niveau 50), à son tour précédée d'une quête du scénario principal de l'extension de base (id 65964) `[O]`. Les deux sont donc à faire, dans cet ordre.
- Niveau de départ : 30 selon ClassJob, alors que les quêtes demandent un niveau 50 dans une autre classe ou un autre job : ce sont deux choses distinctes (on débloque à 50 un job qui démarre à 30) `[O]`.

## Quête d'entrée à la guilde

- Sombre spectacle (*A Dark Spectacle*), id `67646`, niveau 50, citoyen ishgardais (*Ishgardian citizen*), Ishgard - Les Contreforts X:13.3 Y:8.9 `[O]`. Elle demande elle-même une quête du scénario principal de l'extension de base (id `65964`, niveau 50, Hautes terres du Coerthas central) `[O]`.

## Quêtes de job et de rôle

Le tableau complet des quêtes de job (niveau, PNJ, lieu, action offerte) et les chaînes de quêtes de rôle sont dans [[game.jobs.chevalier-noir.quetes-de-job]] `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.extensions.heavensward.carrefour]] ; [[game.jobs.chevalier-noir.carrefour]] ; [[game.jobs.chevalier-noir.competences]].
