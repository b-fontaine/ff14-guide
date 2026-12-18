---
id: game.jobs.beastmaster.deblocage
titre: Dresseur (Beastmaster) — débloquer le job
type: fiche
resume: 'Dresseur : quête « Un drôle d''animal », niveau 50, donnée par aventurier fébrile à Nouvelle Gridania (X:11.8 Y:13.7) ; le job démarre au niveau 1 ; non jouable en essai gratuit.'
tags:
- beastmaster
- dresseur
- deblocage
publics:
- extension
- reprise
patch: '7.58'
maj: 2026-12-06
fiabilite: O
sources:
- sources/game/jobs-magiques.md#beastmaster
- https://fr.finalfantasyxiv.com/jobguide/beastmaster/
- https://ffxiv.consolegameswiki.com/wiki/Beastmaster
- sources/game/jobs-magiques.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/71026
- https://v2.xivapi.com/api/sheet/ClassJob/43
- sources/game/complements.md#actions-offertes
liens:
- game.guides.essai-gratuit.carrefour
- game.jobs.beastmaster.carrefour
---

Contexte : Le Dresseur (*Beastmaster*) est un job restreint sorti au patch 7.56, sans classe de base. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **Un drôle d'animal** (*Strangers in the Wood*), id `71026` | `[O]` |
| Niveau requis | N'importe quelle classe ou job de combat niveau 50 | `[O]` |
| PNJ | aventurier fébrile (*excited adventurer*) | `[O]` |
| Lieu | Nouvelle Gridania X:11.8 Y:13.7 (Gridania) | `[O]` |
| Quêtes préalables directes | L'ultime passe d'armes (*The Ultimate Weapon*), id `70058`, niveau 50, Raubahn Aldynn (*Raubahn*), Thanalan septentrional X:15.6 Y:17.0 | `[O]` |
| Niveau de départ du job | 1 (feuille ClassJob, `StartingLevel`) | `[O]` |
| Extension | Dawntrail (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Non, absent de la liste des 18 jobs ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Coordonnées : X:11.8 Y:13.7 d'après les données (la note disait X:11.8 Y:13.6). Le prérequis « L'ultime passe d'armes » (*The Ultimate Weapon*) est confirmé `[O]`. La liste des quêtes de job, « non lue », est donnée ci-dessous : dix quêtes, aux niveaux 1 à 50 `[O]`.
- Prérequis officiels (Guide des jobs) : Dawntrail enregistré, niveau maximum du job 50, pas de classe de base `[O]`.

## Quêtes de job

10 quêtes `[O]`, de 1 à 50. Les noms français et anglais viennent des données ; aucune de ces quêtes n'offre d'action : le champ `ActionReward` est vide pour chacune dans les données du jeu (XIVAPI v2, 2026-12-06) `[O]`, les actions du job viennent du niveau. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu |
|---|---|---|---|
| 1 | Mon premier compagnon (*The Wilds Call*) | J'yhuh Tia | Forêt centrale X:15.4 Y:16.4 |
| 8 | La leçon de dressage (*Hearts Aligned*) | J'yhuh Tia | Forêt centrale X:23.9 Y:19.7 |
| 18 | La bête humaine (*Master of the Lhu*) | J'yhuh Tia | Forêt centrale X:23.9 Y:19.7 |
| 30 | Un voyage d'apprentissage (*Into the Crucible*) | J'yhuh Tia | Forêt centrale X:22.9 Y:19.2 |
| 30 | La fierté de l'aînée (*Wit as Weaponry*) | J'yhuh Tia | Forêt centrale X:22.0 Y:22.8 |
| 40 | Double rivalité (*Gobsmacked*) | J'yhuh Tia | Forêt centrale X:22.9 Y:19.2 |
| 40 | La repentance d'une dresseuse (*Sin of Blood*) | Lauda | Forêt centrale X:22.0 Y:22.9 |
| 50 | Un drôle d'animal (*Strangers in the Wood*) | aventurier fébrile (*excited adventurer*) | Nouvelle Gridania X:11.8 Y:13.7 |
| 50 | La gardienne affamée (*A Beastmaster's Path*) | J'yhuh Tia | Forêt centrale X:22.9 Y:19.2 |
| 50 | Des liens incassables (*Bonds Unbroken*) | Lauda | Forêt centrale X:22.0 Y:22.9 |

## Quêtes de rôle

Aucune : les quêtes de rôle excluent les jobs restreints (catégories « excluding limited jobs ») `[O]`.

## Essai gratuit

Non jouable `[O]` : le job n'est pas dans la liste des 18 jobs de l'essai ([[game.guides.essai-gratuit.carrefour]]).

Voir aussi : [[game.jobs.beastmaster.carrefour]].
