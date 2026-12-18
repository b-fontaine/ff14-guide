---
id: game.jobs.invocateur.deblocage
titre: Invocateur — débloquer le job
type: fiche
resume: 'Invocateur : quête « Le baptême du feu », niveau 30, donnée par Thubyrgeim à Limsa Lominsa - L''Entrepont (X:4.7 Y:11.5) ; le job reprend le niveau de la classe (30 au minimum) ; jouable en essai gratuit.'
tags:
- invocateur
- deblocage
- arcaniste
publics:
- essai
- reprise
patch: '7.58'
maj: 2026-12-06
fiabilite: O
sources:
- sources/game/jobs-magiques.md#invocateur
- https://fr.finalfantasyxiv.com/jobguide/summoner/
- https://ffxiv.consolegameswiki.com/wiki/Summoner
- sources/game/jobs-magiques.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66627
- https://v2.xivapi.com/api/sheet/ClassJob/27
- https://v2.xivapi.com/api/sheet/Quest/65987
- https://v2.xivapi.com/api/sheet/Quest/65988
- sources/game/complements.md#actions-offertes
liens:
- game.guides.essai-gratuit.carrefour
- game.jobs.erudit.carrefour
- game.jobs.invocateur.carrefour
- game.jobs.invocateur.competences-1-50
- game.jobs.invocateur.quetes-de-job
---

Contexte : L'Invocateur est un job de magie à distance issu de la classe Arcaniste (*Arcanist*), classe qui donne aussi l'Érudit. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **Le baptême du feu** (*Austerities of Flame*), id `66627` | `[O]` |
| Niveau requis | Arcaniste niveau 30 | `[O]` |
| PNJ | Thubyrgeim | `[O]` |
| Lieu | Limsa Lominsa - L'Entrepont X:4.7 Y:11.5 (Limsa Lominsa) | `[O]` |
| Quêtes préalables directes | Démonstration stratégico-réaliste (*Sinking Doesmaga*), id `65997`, niveau 30, Thubyrgeim, Limsa Lominsa - L'Entrepont X:4.7 Y:11.5; Le danger des Sylphes (*Sylph-management*), id `66049`, niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1 | `[O]` |
| Action offerte | Invocation Ifrit (*Summon Ifrit*) | `[O]` |
| Niveau de départ du job | Celui de la classe de base, 30 au minimum puisque la quête l'exige `[R]`. La feuille ClassJob affiche `StartingLevel` = 1 pour ce job, valeur sans objet pour un job issu d'une classe `[O]` | `[O]` `[R]` |
| Extension | A Realm Reborn (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Y'mhitra (Vieille Gridania X:10.9 Y:6.3), donné comme « formateur » dans la source, donne les quêtes de job suivantes ; la quête de déblocage est donnée par Thubyrgeim à Limsa Lominsa - L'Entrepont (X:4.7 Y:11.5) `[O]`.
- Pour l'Érudit (autre branche de l'Arcaniste), voir la note sœur. « Retirer la Soul of the Scholar avant l'Invocateur » reste `[R]`.

## Classe de base : entrer à la guilde des Arcanistes

- Quête d'entrée (niveau 1) `[O]` : Premiers pas à la guilde des arcanistes (*So You Want to Be an Arcanist*), id `65987`, Murie, Limsa Lominsa - L'Entrepont X:4.5 Y:11.3.
- Suite (niveau 1) `[O]` : La voie de l'arcanisme (*Way of the Arcanist*), id `65988`, qui demande la précédente, même PNJ ; une variante réservée à la classe existe (id `65989`, sans prérequis, même PNJ), probablement la quête de départ de qui commence le jeu dans cette classe `[M]`.
- Quête de classe de niveau 30 qui précède celle du job `[O]` : Démonstration stratégico-réaliste (*Sinking Doesmaga*), id `65997`, Thubyrgeim, Limsa Lominsa - L'Entrepont X:4.7 Y:11.5. L'autre prérequis, Le danger des Sylphes (*Sylph-management*), id `66049`, est une quête du scénario principal (niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1).

## Quêtes de job et de rôle

Le tableau complet des quêtes de job (niveau, PNJ, lieu, action offerte) et les chaînes de quêtes de rôle sont dans [[game.jobs.invocateur.quetes-de-job]] `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.jobs.erudit.carrefour]] ; [[game.jobs.invocateur.carrefour]] ; [[game.jobs.invocateur.competences-1-50]].
