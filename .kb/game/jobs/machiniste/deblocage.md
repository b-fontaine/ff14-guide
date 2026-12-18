---
id: game.jobs.machiniste.deblocage
titre: Machiniste — débloquer le job et quêtes
type: pas-a-pas
resume: 'Machiniste : quête « Instructeur introuvable », niveau 50, donnée par Stephanivien à Ishgard - L''Assise (X:8.2 Y:10.2) ; le job démarre au niveau 30 ; jouable en essai gratuit.'
tags:
- machiniste
- deblocage
- quetes
- ishgard
publics:
- essai
- reprise
- tous
patch: '7.58'
maj: 2026-12-06
fiabilite: O
sources:
- sources/game/jobs-distance-physique.md#machiniste
- sources/ffxiv-base-de-connaissances.md
- https://ffxiv.consolegameswiki.com/wiki/Machinist
- sources/game/jobs-distance-physique.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/67232
- https://v2.xivapi.com/api/sheet/ClassJob/31
- sources/game/complements.md#actions-offertes
liens:
- game.guides.essai-gratuit.carrefour
- game.jobs.machiniste.competences-1-50
- game.jobs.machiniste.quetes-de-job
- game.roles.dps-distance-physique.carrefour
---

Contexte : Le Machiniste est un job à distance physique de *Heavensward* ; il n'a pas de classe de base. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **Instructeur introuvable** (*Savior of Skysteel*), id `67232` | `[O]` |
| Niveau requis | N'importe quelle classe ou job de combat niveau 50 | `[O]` |
| PNJ | Stephanivien | `[O]` |
| Lieu | Ishgard - L'Assise X:8.2 Y:10.2 (Ishgard) | `[O]` |
| Quêtes préalables directes | Premiers pas à la guilde des machinistes (*So You Want to Be a Machinist*), id `67645`, niveau 50, Stephanivien, Ishgard - L'Assise X:8.2 Y:10.2 | `[O]` |
| Niveau de départ du job | 30 (feuille ClassJob, `StartingLevel`) | `[O]` |
| Extension | Heavensward (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Deux quêtes concurrentes dans la source : *So You Want to Be a Machinist* est la quête d'entrée (prérequis direct) ; la quête qui donne le job est *Savior of Skysteel*, désignée par ClassJob `[O]`.
- Niveau de départ 30 contre niveau de quête 50 : les deux sont exacts. Le job démarre au niveau 30 ; il faut un niveau 50 dans une autre classe ou un autre job pour recevoir les quêtes `[O]`. Coordonnées de Stephanivien : X:8.2 Y:10.2 (« X:8 Y:10 » dans la source) ; les deux valeurs de la source désignent bien le même PNJ.

## Quête d'entrée à la guilde

- Premiers pas à la guilde des machinistes (*So You Want to Be a Machinist*), id `67645`, niveau 50, Stephanivien, Ishgard - L'Assise X:8.2 Y:10.2 `[O]`. Elle demande elle-même une quête du scénario principal de l'extension de base (id `65964`, niveau 50, Hautes terres du Coerthas central) `[O]`.

## Quêtes de job et de rôle

Le tableau complet des quêtes de job (niveau, PNJ, lieu, action offerte) et les chaînes de quêtes de rôle sont dans [[game.jobs.machiniste.quetes-de-job]] `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.jobs.machiniste.competences-1-50]] ; [[game.roles.dps-distance-physique.carrefour]].
