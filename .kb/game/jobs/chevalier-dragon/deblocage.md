---
id: game.jobs.chevalier-dragon.deblocage
titre: Chevalier dragon — comment le débloquer
type: pas-a-pas
resume: 'Chevalier dragon : quête « L''Œil du dragon », niveau 30, donnée par Ywain à Vieille Gridania (X:14.4 Y:5.8) ; le job reprend le niveau de la classe (30 au minimum) ; jouable en essai gratuit.'
tags:
- chevalier-dragon
- deblocage
- maitre-d-hast
- quete
publics:
- reprise
- niveau-max
- tous
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources:
- sources/game/jobs-melee-a.md#chevalier-dragon
- https://ffxiv.consolegameswiki.com/wiki/Dragoon
- sources/game/jobs-melee-a.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66603
- https://v2.xivapi.com/api/sheet/ClassJob/22
- https://v2.xivapi.com/api/sheet/Quest/65716
- https://v2.xivapi.com/api/sheet/Quest/65668
- sources/game/complements.md#actions-offertes
liens:
- game.guides.essai-gratuit.carrefour
- game.jobs.chevalier-dragon.carrefour
- game.jobs.chevalier-dragon.competences
- game.jobs.chevalier-dragon.quetes-de-job
---

Contexte : Le Chevalier dragon est le job de mêlée issu de la classe Maître d'hast (*Lancer*). Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **L'Œil du dragon** (*Eye of the Dragon*), id `66603` | `[O]` |
| Niveau requis | Maître d'hast niveau 30 | `[O]` |
| PNJ | Ywain | `[O]` |
| Lieu | Vieille Gridania X:14.4 Y:5.8 (Gridania) | `[O]` |
| Quêtes préalables directes | Courage contre témérité (*Proof of Might*), id `65975`, niveau 30, Ywain, Vieille Gridania X:14.4 Y:5.8; Le danger des Sylphes (*Sylph-management*), id `66049`, niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1 | `[O]` |
| Action offerte | Saut (*Jump*) | `[O]` |
| Niveau de départ du job | Celui de la classe de base, 30 au minimum puisque la quête l'exige `[R]`. La feuille ClassJob affiche `StartingLevel` = 1 pour ce job, valeur sans objet pour un job issu d'une classe `[O]` | `[O]` `[R]` |
| Extension | A Realm Reborn (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Le « maître du job » Alberic se tient dans les Hautes terres du Coerthas central X:25.9 Y:28.4 (la source : X:25.8 Y:28.3) `[O]`. La récompense « Âme de Chevalier dragon » (*Soul of the Dragoon*) reste `[R]`.

## Classe de base : entrer à la guilde des Maître d'hasts

- Quête d'entrée (niveau 1) `[O]` : Premiers pas à la guilde des maîtres d'hast (*So You Want to Be a Lancer*), id `65716`, Jillian, Vieille Gridania X:14.2 Y:5.9.
- Suite (niveau 1) `[O]` : La voie de l'hast (*Way of the Lancer*), id `65668`, qui demande la précédente, même PNJ ; une variante réservée à la classe existe (id `65559`, sans prérequis, même PNJ), probablement la quête de départ de qui commence le jeu dans cette classe `[M]`.
- Quête de classe de niveau 30 qui précède celle du job `[O]` : Courage contre témérité (*Proof of Might*), id `65975`, Ywain, Vieille Gridania X:14.4 Y:5.8. L'autre prérequis, Le danger des Sylphes (*Sylph-management*), id `66049`, est une quête du scénario principal (niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1).

## Quêtes de job et de rôle

Le tableau complet des quêtes de job (niveau, PNJ, lieu, action offerte) et les chaînes de quêtes de rôle sont dans [[game.jobs.chevalier-dragon.quetes-de-job]] `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.jobs.chevalier-dragon.carrefour]] ; [[game.jobs.chevalier-dragon.competences]].
