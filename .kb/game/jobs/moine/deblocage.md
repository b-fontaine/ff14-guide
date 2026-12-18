---
id: game.jobs.moine.deblocage
titre: Moine — comment le débloquer
type: pas-a-pas
resume: 'Moine : quête « Le moine errant », niveau 30, donnée par Gagaruna à Ul''dah - Faubourg de Nald (X:9.5 Y:10.2) ; le job reprend le niveau de la classe (30 au minimum) ; jouable en essai gratuit.'
tags:
- moine
- deblocage
- pugiliste
- quete
publics:
- reprise
- niveau-max
- tous
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources:
- sources/game/jobs-melee-a.md#moine
- https://ffxiv.consolegameswiki.com/wiki/Monk
- sources/game/jobs-melee-a.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66597
- https://v2.xivapi.com/api/sheet/ClassJob/20
- https://v2.xivapi.com/api/sheet/Quest/65714
- https://v2.xivapi.com/api/sheet/Quest/66068
- sources/game/complements.md#actions-offertes
liens:
- game.guides.essai-gratuit.carrefour
- game.jobs.moine.carrefour
- game.jobs.moine.competences-1-50
- game.jobs.moine.quetes-de-job
---

Contexte : Le Moine est le job de mêlée issu de la classe Pugiliste (*Pugilist*). Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **Le moine errant** (*Brother from Another Mother*), id `66597` | `[O]` |
| Niveau requis | Pugiliste niveau 30 | `[O]` |
| PNJ | Gagaruna | `[O]` |
| Lieu | Ul'dah - Faubourg de Nald X:9.5 Y:10.2 (Ul'dah) | `[O]` |
| Quêtes préalables directes | Le retour des Poings divins (*Return of the Holyfist*), id `66103`, niveau 30, Hamon, Ul'dah - Faubourg de Nald X:9.8 Y:10.4; Le danger des Sylphes (*Sylph-management*), id `66049`, niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1 | `[O]` |
| Action offerte | Briseur de rocs (*Rockbreaker*) | `[O]` |
| Niveau de départ du job | Celui de la classe de base, 30 au minimum puisque la quête l'exige `[R]`. La feuille ClassJob affiche `StartingLevel` = 1 pour ce job, valeur sans objet pour un job issu d'une classe `[O]` | `[O]` `[R]` |
| Extension | A Realm Reborn (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Le « maître du job » Widargelt (quêtes de 52 à 70) se tient en Mor Dhona X:21.8 Y:7.8, puis aux Pics X:22.5 Y:5.7 ; Erik, à Ul'dah - Faubourg de Thal X:10.6 Y:13.2, donne les quêtes des niveaux 35 à 50, 60 et 80 `[O]`.

## Classe de base : entrer à la guilde des Pugilistes

- Quête d'entrée (niveau 1) `[O]` : Premiers pas à la guilde des pugilistes (*So You Want to Be a Pugilist*), id `65714`, Gagaruna, Ul'dah - Faubourg de Nald X:9.5 Y:10.2.
- Suite (niveau 1) `[O]` : La voie du pugilat (*Way of the Pugilist*), id `66068`, qui demande la précédente, même PNJ ; une variante réservée à la classe existe (id `66069`, sans prérequis, même PNJ), probablement la quête de départ de qui commence le jeu dans cette classe `[M]`.
- Quête de classe de niveau 30 qui précède celle du job `[O]` : Le retour des Poings divins (*Return of the Holyfist*), id `66103`, Hamon, Ul'dah - Faubourg de Nald X:9.8 Y:10.4. L'autre prérequis, Le danger des Sylphes (*Sylph-management*), id `66049`, est une quête du scénario principal (niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1).

## Quêtes de job et de rôle

Le tableau complet des quêtes de job (niveau, PNJ, lieu, action offerte) et les chaînes de quêtes de rôle sont dans [[game.jobs.moine.quetes-de-job]] `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.jobs.moine.carrefour]] ; [[game.jobs.moine.competences-1-50]].
