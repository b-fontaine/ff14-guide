---
id: game.jobs.mage-blanc.deblocage
titre: Mage blanc — comment le débloquer
type: fiche
resume: 'Mage blanc : quête « L''héritage d''un grand homme », niveau 30, donnée par E-Sumi-Yan à Vieille Gridania (X:6.1 Y:10.7) ; le job reprend le niveau de la classe (30 au minimum) ; jouable en essai gratuit.'
tags:
- mage-blanc
- déblocage
- quête
- élémentaliste
publics:
- essai
- reprise
- extension
patch: '7.58'
maj: 2026-12-06
fiabilite: O
sources:
- sources/game/jobs-soigneurs.md#mage-blanc
- https://fr.finalfantasyxiv.com/jobguide/whitemage/
- https://ffxiv.consolegameswiki.com/wiki/White_Mage
- sources/ffxiv-base-de-connaissances.md#34-quetes-de-role-endwalker
- sources/game/jobs-soigneurs.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66615
- https://v2.xivapi.com/api/sheet/ClassJob/24
- https://v2.xivapi.com/api/sheet/Quest/65718
- https://v2.xivapi.com/api/sheet/Quest/65669
- sources/game/complements.md#actions-offertes
liens:
- game.extensions.endwalker.carrefour
- game.guides.essai-gratuit.carrefour
- game.jobs.mage-blanc.carrefour
- game.jobs.mage-blanc.quetes-de-job
---

Contexte : Le Mage blanc est un job de soigneur issu de la classe Élémentaliste (*Conjurer*). Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **L'héritage d'un grand homme** (*Seer Folly*), id `66615` | `[O]` |
| Niveau requis | Élémentaliste niveau 30 | `[O]` |
| PNJ | E-Sumi-Yan | `[O]` |
| Lieu | Vieille Gridania X:6.1 Y:10.7 (Gridania) | `[O]` |
| Quêtes préalables directes | L'éveil (*In Nature's Embrace*), id `65977`, niveau 30, E-Sumi-Yan, Vieille Gridania X:6.1 Y:10.7; Le danger des Sylphes (*Sylph-management*), id `66049`, niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1 | `[O]` |
| Action offerte | Présence d'esprit (*Presence of Mind*) | `[O]` |
| Niveau de départ du job | Celui de la classe de base, 30 au minimum puisque la quête l'exige `[R]`. La feuille ClassJob affiche `StartingLevel` = 1 pour ce job, valeur sans objet pour un job issu d'une classe `[O]` | `[O]` `[R]` |
| Extension | A Realm Reborn (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Deux lectures dans la source : *Seer Folly* seule, ou *Sylph-management* et *In Nature's Embrace*. Tranché : *Seer Folly* est la quête qui donne le job (feuille ClassJob) ; les deux autres en sont les prérequis directs `[O]`.
- Le PNJ des quêtes de job suivantes, Raya-O-Senna, se tient en forêt du Sud X:18.7 Y:27.1 (la source disait X:18.6) `[O]`.

## Classe de base : entrer à la guilde des Élémentalistes

- Quête d'entrée (niveau 1) `[O]` : Premiers pas à la guilde des élémentalistes (*So You Want to Be a Conjurer*), id `65718`, Madelle, Vieille Gridania X:6.6 Y:11.0.
- Suite (niveau 1) `[O]` : La voie de l'élémentalisme (*Way of the Conjurer*), id `65669`, qui demande la précédente, même PNJ ; une variante réservée à la classe existe (id `65558`, sans prérequis, même PNJ), probablement la quête de départ de qui commence le jeu dans cette classe `[M]`.
- Quête de classe de niveau 30 qui précède celle du job `[O]` : L'éveil (*In Nature's Embrace*), id `65977`, E-Sumi-Yan, Vieille Gridania X:6.1 Y:10.7. L'autre prérequis, Le danger des Sylphes (*Sylph-management*), id `66049`, est une quête du scénario principal (niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1).

## Quêtes de job et de rôle

Le tableau complet des quêtes de job (niveau, PNJ, lieu, action offerte) et les chaînes de quêtes de rôle sont dans [[game.jobs.mage-blanc.quetes-de-job]] `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.extensions.endwalker.carrefour]] ; [[game.jobs.mage-blanc.carrefour]].
