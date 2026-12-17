---
id: game.jobs.paladin.deblocage
titre: Paladin — débloquer le job
type: fiche
resume: 'Paladin : quête « Le serment du paladin », niveau 30, donnée par Lulutsu à Ul''dah - Faubourg de Thal (X:9.3 Y:11.7) ; le job reprend le niveau de la classe (30 au minimum) ; jouable en essai gratuit.'
tags:
- paladin
- tank
- deblocage
publics:
- tous
patch: '7.58'
maj: 2026-12-06
fiabilite: O
sources:
- sources/game/jobs-tanks.md#paladin
- https://ffxiv.consolegameswiki.com/wiki/Paladin
- sources/ffxiv-base-de-connaissances.md#31-paladin-tank
- sources/game/jobs-tanks.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66591
- https://v2.xivapi.com/api/sheet/ClassJob/19
- https://v2.xivapi.com/api/sheet/Quest/65713
- https://v2.xivapi.com/api/sheet/Quest/65821
- sources/game/complements.md#actions-offertes
liens:
- game.guides.essai-gratuit.carrefour
- game.jobs.paladin.carrefour
- game.jobs.paladin.competences
- game.jobs.paladin.quetes-de-job
---

Contexte : Le Paladin est le job tank de la classe Gladiateur (*Gladiator*), dans le jeu de base *A Realm Reborn*. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **Le serment du paladin** (*Paladin's Pledge*), id `66591` | `[O]` |
| Niveau requis | Gladiateur niveau 30 | `[O]` |
| PNJ | Lulutsu | `[O]` |
| Lieu | Ul'dah - Faubourg de Thal X:9.3 Y:11.7 (Ul'dah) | `[O]` |
| Quêtes préalables directes | Les lames jumelles de Nald'thal (*The Rematch*), id `65801`, niveau 30, Mylla, Ul'dah - Faubourg de Thal X:9.4 Y:12.0; Le danger des Sylphes (*Sylph-management*), id `66049`, niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1 | `[O]` |
| Action offerte | Esprits intérieurs (*Spirits Within*) | `[O]` |
| Niveau de départ du job | Celui de la classe de base, 30 au minimum puisque la quête l'exige `[R]`. La feuille ClassJob affiche `StartingLevel` = 1 pour ce job, valeur sans objet pour un job issu d'une classe `[O]` | `[O]` `[R]` |
| Extension | A Realm Reborn (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Les deux quêtes « préalables selon la source » (*Sylph-management*, *The Rematch*) ne sont pas concurrentes : ce sont les deux prérequis directs de la quête du job. Le formateur des quêtes suivantes est Jenlyns (X:10.8 Y:11.2) ; la quête du niveau 30 est donnée par Lulutsu `[O]`.

## Classe de base : entrer à la guilde des Gladiateurs

- Quête d'entrée (niveau 1) `[O]` : Premiers pas à la guilde des gladiateurs (*So You Want to Be a Gladiator*), id `65713`, Lulutsu, Ul'dah - Faubourg de Thal X:9.3 Y:11.7.
- Suite (niveau 1) `[O]` : La voie de l'épée (*Way of the Gladiator*), id `65821`, qui demande la précédente, même PNJ ; une variante réservée à la classe existe (id `65789`, sans prérequis, même PNJ), probablement la quête de départ de qui commence le jeu dans cette classe `[M]`.
- Quête de classe de niveau 30 qui précède celle du job `[O]` : Les lames jumelles de Nald'thal (*The Rematch*), id `65801`, Mylla, Ul'dah - Faubourg de Thal X:9.4 Y:12.0. L'autre prérequis, Le danger des Sylphes (*Sylph-management*), id `66049`, est une quête du scénario principal (niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1).

## Quêtes de job et de rôle

Le tableau complet des quêtes de job (niveau, PNJ, lieu, action offerte) et les chaînes de quêtes de rôle sont dans [[game.jobs.paladin.quetes-de-job]] `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.jobs.paladin.carrefour]] ; [[game.jobs.paladin.competences]].
