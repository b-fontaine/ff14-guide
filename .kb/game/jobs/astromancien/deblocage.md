---
id: game.jobs.astromancien.deblocage
titre: Astromancien — comment le débloquer
type: fiche
resume: 'Astromancien : quête « L''appel des étoiles », niveau 50, donnée par Jannequinard à Ishgard - Les Contreforts (X:15.3 Y:10.1) ; le job démarre au niveau 30 ; jouable en essai gratuit.'
tags:
- astromancien
- déblocage
- quête
- heavensward
publics:
- essai
- reprise
- extension
patch: '7.58'
maj: 2026-12-06
fiabilite: O
sources:
- sources/game/jobs-soigneurs.md#astromancien
- https://fr.finalfantasyxiv.com/jobguide/astrologian/
- https://ffxiv.consolegameswiki.com/wiki/Astrologian
- sources/ffxiv-base-de-connaissances.md#34-quetes-de-role-endwalker
- sources/game/jobs-soigneurs.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/67548
- https://v2.xivapi.com/api/sheet/ClassJob/33
- sources/game/complements.md#actions-offertes
liens:
- game.extensions.endwalker.carrefour
- game.extensions.heavensward.carrefour
- game.guides.essai-gratuit.carrefour
- game.jobs.astromancien.carrefour
- game.jobs.astromancien.quetes-de-job
---

Contexte : L'Astromancien est un job de soigneur de *Heavensward* ; il n'a pas de classe de base. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **L'appel des étoiles** (*Stairway to the Heavens*), id `67548` | `[O]` |
| Niveau requis | N'importe quelle classe ou job de combat niveau 50 | `[O]` |
| PNJ | Jannequinard | `[O]` |
| Lieu | Ishgard - Les Contreforts X:15.3 Y:10.1 (Ishgard) | `[O]` |
| Quêtes préalables directes | Premiers pas à la guilde des astromanciens (*What's Your Sign*), id `67659`, niveau 50, Jannequinard, Ishgard - Les Contreforts X:15.3 Y:10.1 | `[O]` |
| Niveau de départ du job | 30 (feuille ClassJob, `StartingLevel`) | `[O]` |
| Extension | Heavensward (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Niveau de départ « 30 puis 50 » dans la source : ClassJob donne 30 pour le job ; 50 est le niveau demandé dans une autre classe ou un autre job pour recevoir la quête `[O]`.
- Deux quêtes citées en tête de liste : *What's Your Sign* est la quête d'entrée à la guilde (prérequis direct), *Stairway to the Heavens* la quête qui donne le job `[O]`. Coordonnées de Jannequinard : X:15.3 Y:10.1 (la source : X:15.2 Y:10.0).

## Quête d'entrée à la guilde

- Premiers pas à la guilde des astromanciens (*What's Your Sign*), id `67659`, niveau 50, Jannequinard, Ishgard - Les Contreforts X:15.3 Y:10.1 `[O]`. Elle demande elle-même une quête du scénario principal de l'extension de base (id `65964`, niveau 50, Hautes terres du Coerthas central) `[O]`.

## Quêtes de job et de rôle

Le tableau complet des quêtes de job (niveau, PNJ, lieu, action offerte) et les chaînes de quêtes de rôle sont dans [[game.jobs.astromancien.quetes-de-job]] `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.extensions.endwalker.carrefour]] ; [[game.extensions.heavensward.carrefour]] ; [[game.jobs.astromancien.carrefour]].
