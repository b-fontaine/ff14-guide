---
id: game.jobs.guerrier.deblocage
titre: Guerrier — débloquer le job
type: fiche
resume: 'Guerrier : quête « L''art de la guerre », niveau 30, donnée par Wyrnzoen à Limsa Lominsa - Le Tillac (X:11.2 Y:6.1) ; le job reprend le niveau de la classe (30 au minimum) ; jouable en essai gratuit.'
tags:
- guerrier
- tank
- deblocage
publics:
- tous
patch: '7.58'
maj: 2026-12-06
fiabilite: O
sources:
- sources/game/jobs-tanks.md#guerrier
- https://ffxiv.consolegameswiki.com/wiki/Warrior
- sources/ffxiv-base-de-connaissances.md#34-quêtes-de-rôle-endwalker
- sources/game/jobs-tanks.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66585
- https://v2.xivapi.com/api/sheet/ClassJob/21
- https://v2.xivapi.com/api/sheet/Quest/65715
- https://v2.xivapi.com/api/sheet/Quest/65846
- sources/game/complements.md#actions-offertes
liens:
- game.guides.essai-gratuit.carrefour
- game.jobs.guerrier.carrefour
- game.jobs.guerrier.competences
- game.jobs.guerrier.quetes-de-job
---

Contexte : Le Guerrier est le job tank de la classe Maraudeur (*Marauder*), dans le jeu de base. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **L'art de la guerre** (*Pride and Duty (Will Take You from the Mountain)*), id `66585` | `[O]` |
| Niveau requis | Maraudeur niveau 30 | `[O]` |
| PNJ | Wyrnzoen | `[O]` |
| Lieu | Limsa Lominsa - Le Tillac X:11.2 Y:6.1 (Limsa Lominsa) | `[O]` |
| Quêtes préalables directes | À l'assaut de la Montagne vivante (*Bringing Down the Mountain*), id `65855`, niveau 30, Wyrnzoen, Limsa Lominsa - Le Tillac X:11.2 Y:6.1; Le danger des Sylphes (*Sylph-management*), id `66049`, niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1 | `[O]` |
| Niveau de départ du job | Celui de la classe de base, 30 au minimum puisque la quête l'exige `[R]`. La feuille ClassJob affiche `StartingLevel` = 1 pour ce job, valeur sans objet pour un job issu d'une classe `[O]` | `[O]` `[R]` |
| Extension | A Realm Reborn (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- L'ancienne note attribuait le lieu « Curious Gorge, La Noscea orientale X:30.6 Y:22.9 » à la quête de déblocage : c'est le PNJ des quêtes suivantes (Noscea orientale X:30.7 Y:23.0). La quête du niveau 30 est donnée par Wyrnzoen au Tillac de Limsa Lominsa `[O]`.
- Les deux « préalables selon la source » (*Sylph-management* et *Bringing Down the Mountain*) sont les deux prérequis directs `[O]`.

## Classe de base : entrer à la guilde des Maraudeurs

- Quête d'entrée (niveau 1) `[O]` : Premiers pas à la guilde des maraudeurs (*So You Want to Be a Marauder*), id `65715`, Blauthota, Limsa Lominsa - Le Tillac X:11.0 Y:6.3.
- Suite (niveau 1) `[O]` : La voie de la hache (*Way of the Marauder*), id `65846`, qui demande la précédente, même PNJ ; une variante réservée à la classe existe (id `65847`, sans prérequis, même PNJ), probablement la quête de départ de qui commence le jeu dans cette classe `[M]`.
- Quête de classe de niveau 30 qui précède celle du job `[O]` : À l'assaut de la Montagne vivante (*Bringing Down the Mountain*), id `65855`, Wyrnzoen, Limsa Lominsa - Le Tillac X:11.2 Y:6.1. L'autre prérequis, Le danger des Sylphes (*Sylph-management*), id `66049`, est une quête du scénario principal (niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1).

## Quêtes de job et de rôle

Le tableau complet des quêtes de job (niveau, PNJ, lieu, action offerte) et les chaînes de quêtes de rôle sont dans [[game.jobs.guerrier.quetes-de-job]] `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.jobs.guerrier.carrefour]] ; [[game.jobs.guerrier.competences]].
