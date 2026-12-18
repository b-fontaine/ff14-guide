---
id: game.jobs.barde.deblocage
titre: Barde — débloquer le job et quêtes
type: pas-a-pas
resume: 'Barde : quête « Quand les cordes résonnent à l''unisson », niveau 30, donnée par Luciane à Nouvelle Gridania (X:15.4 Y:12.0) ; le job reprend le niveau de la classe (30 au minimum) ; jouable en essai gratuit.'
tags:
- barde
- deblocage
- archer
- quetes
publics:
- essai
- reprise
- tous
patch: '7.58'
maj: 2026-12-06
fiabilite: O
sources:
- sources/game/jobs-distance-physique.md#barde
- https://ffxiv.consolegameswiki.com/wiki/Bard
- sources/game/jobs-distance-physique.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66621
- https://v2.xivapi.com/api/sheet/ClassJob/23
- https://v2.xivapi.com/api/sheet/Quest/65717
- https://v2.xivapi.com/api/sheet/Quest/65667
- sources/game/complements.md#actions-offertes
liens:
- game.guides.essai-gratuit.carrefour
- game.jobs.barde.competences-1-50
- game.jobs.barde.competences-51-100
- game.jobs.barde.quetes-de-job
- game.roles.dps-distance-physique.carrefour
---

Contexte : Le Barde est le job à distance physique issu de la classe Archer (*Archer*). Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **Quand les cordes résonnent à l'unisson** (*A Song of Bards and Bowmen*), id `66621` | `[O]` |
| Niveau requis | Archer niveau 30 | `[O]` |
| PNJ | Luciane | `[O]` |
| Lieu | Nouvelle Gridania X:15.4 Y:12.0 (Gridania) | `[O]` |
| Quêtes préalables directes | Droit comme une flèche (*The One That Got Away*), id `65612`, niveau 30, Luciane, Nouvelle Gridania X:15.4 Y:12.0; Le danger des Sylphes (*Sylph-management*), id `66049`, niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1 | `[O]` |
| Action offerte | Ballade du mage (*Mage's Ballad*) | `[O]` |
| Niveau de départ du job | Celui de la classe de base, 30 au minimum puisque la quête l'exige `[R]`. La feuille ClassJob affiche `StartingLevel` = 1 pour ce job, valeur sans objet pour un job issu d'une classe `[O]` | `[O]` `[R]` |
| Extension | A Realm Reborn (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- L'ancien résumé disait « auprès de Jehantel » : c'est inexact pour la quête de déblocage, donnée par Luciane à Nouvelle Gridania (X:15.4 Y:12.0). Jehantel (forêt du Sud X:21.8 Y:21.4, la source : X:21.3) donne les quêtes suivantes `[O]`.
- Les deux prérequis (*Sylph-management*, *The One That Got Away*) sont précisés : niveaux 20 et 30 `[O]`.

## Classe de base : entrer à la guilde des Archers

- Quête d'entrée (niveau 1) `[O]` : Premiers pas à la guilde des archers (*So You Want to Be an Archer*), id `65717`, Athelyna, Nouvelle Gridania X:15.3 Y:12.1.
- Suite (niveau 1) `[O]` : La voie de l'archerie (*Way of the Archer*), id `65667`, qui demande la précédente, même PNJ ; une variante réservée à la classe existe (id `65557`, sans prérequis, même PNJ), probablement la quête de départ de qui commence le jeu dans cette classe `[M]`.
- Quête de classe de niveau 30 qui précède celle du job `[O]` : Droit comme une flèche (*The One That Got Away*), id `65612`, Luciane, Nouvelle Gridania X:15.4 Y:12.0. L'autre prérequis, Le danger des Sylphes (*Sylph-management*), id `66049`, est une quête du scénario principal (niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1).

## Quêtes de job et de rôle

Le tableau complet des quêtes de job (niveau, PNJ, lieu, action offerte) et les chaînes de quêtes de rôle sont dans [[game.jobs.barde.quetes-de-job]] `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.jobs.barde.competences-1-50]] ; [[game.jobs.barde.competences-51-100]] ; [[game.roles.dps-distance-physique.carrefour]].
