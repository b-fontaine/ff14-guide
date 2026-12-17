---
id: game.jobs.mage-noir.deblocage
titre: Mage noir — débloquer le job
type: fiche
resume: 'Mage noir : quête « La voix des Marchands », niveau 30, donnée par Yayake à Ul''dah - Faubourg de Nald (X:7.3 Y:12.5) ; le job reprend le niveau de la classe (30 au minimum) ; jouable en essai gratuit.'
tags:
- mage-noir
- deblocage
- occultiste
publics:
- essai
- reprise
patch: '7.58'
maj: 2026-12-06
fiabilite: O
sources:
- sources/game/jobs-magiques.md#mage-noir
- https://fr.finalfantasyxiv.com/jobguide/blackmage/
- https://ffxiv.consolegameswiki.com/wiki/Black_Mage
- sources/game/jobs-magiques.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66609
- https://v2.xivapi.com/api/sheet/ClassJob/25
- https://v2.xivapi.com/api/sheet/Quest/65719
- https://v2.xivapi.com/api/sheet/Quest/65880
- sources/game/complements.md#actions-offertes
liens:
- game.guides.essai-gratuit.carrefour
- game.jobs.mage-noir.carrefour
- game.jobs.mage-noir.competences-1-50
- game.jobs.mage-noir.quetes-de-job
- game.roles.dps-magique.carrefour
---

Contexte : Le Mage noir est un job de magie à distance issu de la classe Occultiste (*Thaumaturge*). Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **La voix des Marchands** (*Taking the Black*), id `66609` | `[O]` |
| Niveau requis | Occultiste niveau 30 | `[O]` |
| PNJ | Yayake | `[O]` |
| Lieu | Ul'dah - Faubourg de Nald X:7.3 Y:12.5 (Ul'dah) | `[O]` |
| Quêtes préalables directes | L'occulte courage (*Facing Your Demons*), id `65889`, niveau 30, Cocobuki, Ul'dah - Faubourg de Nald X:6.2 Y:12.9; Le danger des Sylphes (*Sylph-management*), id `66049`, niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1 | `[O]` |
| Action offerte | Vasque de mana (*Manafont*) | `[O]` |
| Niveau de départ du job | Celui de la classe de base, 30 au minimum puisque la quête l'exige `[R]`. La feuille ClassJob affiche `StartingLevel` = 1 pour ce job, valeur sans objet pour un job issu d'une classe `[O]` | `[O]` `[R]` |
| Extension | A Realm Reborn (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Dans la source, « Lalai » était le formateur du job et *Taking the Black* une quête donnée par Yayake. Tranché : la quête de déblocage est bien donnée par Yayake (X:7.3 Y:12.5, Faubourg de Nald) ; Lalai (Faubourg de Thal X:13.0 Y:13.5, la source : X:12.9) donne les quêtes suivantes `[O]`.
- Les quêtes *Sylph-management* puis *Facing Your Demons* sont les deux prérequis directs `[O]`.

## Classe de base : entrer à la guilde des Occultistes

- Quête d'entrée (niveau 1) `[O]` : Premiers pas à la guilde des occultistes (*So You Want to Be a Thaumaturge*), id `65719`, Yayake, Ul'dah - Faubourg de Nald X:7.3 Y:12.5.
- Suite (niveau 1) `[O]` : La voie de l'occultisme (*Way of the Thaumaturge*), id `65880`, qui demande la précédente, même PNJ ; une variante réservée à la classe existe (id `65881`, sans prérequis, même PNJ), probablement la quête de départ de qui commence le jeu dans cette classe `[M]`.
- Quête de classe de niveau 30 qui précède celle du job `[O]` : L'occulte courage (*Facing Your Demons*), id `65889`, Cocobuki, Ul'dah - Faubourg de Nald X:6.2 Y:12.9. L'autre prérequis, Le danger des Sylphes (*Sylph-management*), id `66049`, est une quête du scénario principal (niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1).

## Quêtes de job et de rôle

Le tableau complet des quêtes de job (niveau, PNJ, lieu, action offerte) et les chaînes de quêtes de rôle sont dans [[game.jobs.mage-noir.quetes-de-job]] `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.jobs.mage-noir.carrefour]] ; [[game.jobs.mage-noir.competences-1-50]] ; [[game.roles.dps-magique.carrefour]].
