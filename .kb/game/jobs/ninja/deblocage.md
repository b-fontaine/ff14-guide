---
id: game.jobs.ninja.deblocage
titre: Ninja — comment le débloquer
type: pas-a-pas
resume: 'Ninja : quête « Les visiteurs de l''ombre », niveau 30, donnée par Jacke à Société de négoce de l''Edelweiss (intérieur) (X:6.1 Y:6.1) ; le job reprend le niveau de la classe (30 au minimum) ; jouable en essai gratuit.'
tags:
- ninja
- deblocage
- surineur
- quete
publics:
- reprise
- niveau-max
- tous
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources:
- sources/game/jobs-melee-a.md#ninja
- https://ffxiv.consolegameswiki.com/wiki/Ninja
- sources/game/jobs-melee-a.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/65748
- https://v2.xivapi.com/api/sheet/ClassJob/30
- https://v2.xivapi.com/api/sheet/Quest/65637
- https://v2.xivapi.com/api/sheet/Quest/65638
- sources/game/complements.md#actions-offertes
liens:
- game.guides.essai-gratuit.carrefour
- game.jobs.ninja.carrefour
- game.jobs.ninja.quetes-de-job
---

Contexte : Le Ninja est le job de mêlée issu de la classe Surineur (*Rogue*), ajouté au jeu au patch 2.4 `[R]`. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **Les visiteurs de l'ombre** (*Peasants by Day, Ninjas by Night*), id `65748` | `[O]` |
| Niveau requis | Surineur niveau 30 | `[O]` |
| PNJ | Jacke | `[O]` |
| Lieu | Société de négoce de l'Edelweiss (intérieur) X:6.1 Y:6.1 (Limsa Lominsa) | `[O]` |
| Quêtes préalables directes | La victoire au bout du surin (*Cloying Victory*), id `65691`, niveau 30, Jacke, Société de négoce de l'Edelweiss (intérieur) X:6.1 Y:6.1; Le danger des Sylphes (*Sylph-management*), id `66049`, niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1 | `[O]` |
| Action offerte | Ten | `[O]` |
| Niveau de départ du job | Celui de la classe de base, 30 au minimum puisque la quête l'exige `[R]`. La feuille ClassJob affiche `StartingLevel` = 1 pour ce job, valeur sans objet pour un job issu d'une classe `[O]` | `[O]` `[R]` |
| Extension | A Realm Reborn (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Le « maître du job » Oboro se tient au Dock Storehouse (carte intérieure X:6.0 Y:6.1), accessible depuis la Noscea orientale `[O]` ; le repère « Noscea orientale X:21.2 Y:26.6 » de la source (entrée du Dock Storehouse) n'est pas dans les données `[R]`.
- Le Surineur lui-même demande une autre classe de niveau 10 `[M]` : non lisible dans XIVAPI (la quête d'entrée n'a pas de prérequis listé).

## Classe de base : entrer à la guilde des Surineurs

- Quête d'entrée (niveau 1) `[O]` : Premiers pas à la guilde des surineurs (*So You Want to Be a Rogue*), id `65637`, Lonwoerd, Limsa Lominsa - L'Entrepont X:8.2 Y:16.1.
- Suite : Les guerriers de l'ombre (*My First Daggers*), id `65638`, Lonwoerd (même lieu), puis Jamais sans mes lames (*Stabbers in Yer Fambles*), id `65640`, Jacke, Société de négoce de l'Edelweiss (intérieur) X:6.1 Y:6.1 `[O]`. Le Surineur n'a pas de quête « La voie de… » ; la chaîne de classe monte ensuite au niveau 30.
- Quête de classe de niveau 30 qui précède celle du job `[O]` : La victoire au bout du surin (*Cloying Victory*), id `65691`, Jacke, Société de négoce de l'Edelweiss (intérieur) X:6.1 Y:6.1. L'autre prérequis, Le danger des Sylphes (*Sylph-management*), id `66049`, est une quête du scénario principal (niveau 20, Minfilia, Refuge des sables X:6.9 Y:6.1).

## Quêtes de job et de rôle

Le tableau complet des quêtes de job (niveau, PNJ, lieu, action offerte) et les chaînes de quêtes de rôle sont dans [[game.jobs.ninja.quetes-de-job]] `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.jobs.ninja.carrefour]].
