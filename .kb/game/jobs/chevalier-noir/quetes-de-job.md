---
id: game.jobs.chevalier-noir.quetes-de-job
titre: Chevalier noir — quêtes de job et de rôle
type: fiche
resume: Tableau des quêtes de job du Chevalier noir avec niveau, PNJ, lieu et action offerte, puis les chaînes de quêtes de rôle.
tags:
- chevalier-noir
- quetes-de-job
- quetes-de-role
publics:
- tous
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources:
- sources/game/jobs-tanks.md#chevalier-noir
- sources/recherche/2026-12-06-rapport-deep-research.md
- sources/game/jobs-tanks.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/67589
- https://v2.xivapi.com/api/sheet/ClassJob/32
- sources/game/complements.md#actions-offertes
liens:
- game.jobs.chevalier-noir.carrefour
- game.jobs.chevalier-noir.deblocage
---
Contexte : quêtes de job (et de rôle) du Chevalier noir, déplacées hors de [[game.jobs.chevalier-noir.deblocage]] pour garder cette note courte. Données du jeu relues dans XIVAPI v2 le 2026-12-06 `[O]`.

## Quêtes de job

18 quêtes `[O]`, de 30 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 30 | Avant-goût des ténèbres (*Ishgardian Justice*) | Fray | Ishgard - L'Assise X:11.4 Y:12.2 | Déluge de ténèbres (*Flood of Darkness*) |
| 35 | Première Communion (*The Voice in the Abyss*) | Fray | Ishgard - L'Assise X:11.4 Y:12.2 | Arme de sang (*Blood Weapon*) |
| 40 | Le prix du sang (*Heroic Reprise*) | Fray | Ishgard - L'Assise X:11.4 Y:12.2 | Tranchant de ténèbres (*Edge of Darkness*) |
| 45 | Quand le sang monte à la tête (*Declaration of Blood*) | Fray | Ishgard - L'Assise X:11.4 Y:12.2 | — |
| 50 | Un cadavre tout Fray (*Our End*) | citoyen ishgardais (*Ishgardian citizen*) | Ishgard - Les Contreforts X:13.3 Y:8.9 | — |
| 50 | Le côté obscur (*Our Answer*) | Fray | Ishgard - L'Assise X:11.4 Y:12.2 | Mort-vivant (*Living Dead*) |
| 50 | L'autre chevalier noir (*The Wages of Mercy*) | templier déterminé (*unflinching Temple Knight*) | Hautes terres du Coerthas central X:12.9 Y:16.1 | — |
| 52 | Un esprit supérieur (*The Knight and the Maiden Fair*) | Sidurgu | Ishgard - L'Assise X:13.3 Y:12.1 | Terre salée (*Salted Earth*) |
| 54 | Secrets de famille (*Kindred Spirits*) | Sidurgu | Ishgard - L'Assise X:13.3 Y:12.1 | Foulée ténébreuse (*Shadowstride*) |
| 56 | La haine d'une mère (*Original Sins*) | Sidurgu | Ishgard - L'Assise X:13.3 Y:12.1 | Drainage abyssal (*Abyssal Drain*) |
| 58 | La vérité sort de la bouche des Mogs (*The Flame in the Abyss*) | Sidurgu | Ishgard - L'Assise X:13.3 Y:12.1 | — |
| 60 | Le triomphe de la flamme (*Absolution*) | Sidurgu | Ishgard - L'Assise X:13.3 Y:12.1 | Tranchage-habillage (*Carve and Spit*) |
| 60 | De lumière et de ténèbres (*In Memories We Walked*) | Sidurgu | Ishgard - L'Assise X:13.3 Y:12.1 | — |
| 63 | Le juste châtiment (*The Widow and Her Love*) | Sidurgu | Hautes terres du Coerthas occidental X:32.2 Y:36.2 | — |
| 65 | L'aspiration refoulée (*The Orphans and the Broken Blade*) | Sidurgu | Avant-pays dravanien X:31.8 Y:23.4 | — |
| 68 | Le recueillement du désespoir (*We Can Never Go Home*) | Myste | L'Écume des cieux de Dravania X:27.6 Y:35.1 | — |
| 70 | La dernière séparation (*Our Compromise*) | Sidurgu | Ishgard - L'Assise X:13.3 Y:12.1 | Nuit noirissime (*The Blackest Night*) |
| 80 | Lettre au chevalier jamais oublié (*Our Closure*) | Sidurgu | Ishgard - L'Assise X:13.3 Y:12.1 | — |

## Quêtes de rôle (tank)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Granson, Cristarium X:10.5 Y:16.3 (id `68779`). Enchaînement : Le guerrier à la balafre (*The Man with Too Many Scars*) → Le jour où tout a basculé (*Shaped by Tragedy*) → La piste du collier (*Defined by Loss*) → Le guerrier et la princesse (*The Princess and Her Knight*) → Naissance d'un bourreau (*The Hardened Heart*) → Pardon et repentir (*To Have Loved and Lost*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire de Gridania (*Gridanian delegate*), Radz-at-Han X:7.7 Y:9.8 (id `69638`). Enchaînement : Les chaînes de la mort (*Shrouded in Peril*) → Angoisses galopantes (*To Give Voice*) → Les cornes de l'infortune (*A Gift Undone*) → Opération anticorruptions (*A Pact Proven*) → De la dévotion à la haine (*Hearts True*) → Des esprits et des hommes (*A Path Unveiled*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Loazenikwe, Tuliyollal X:13.0 Y:15.1 (id `70354`). Enchaînement : Narvals dans la neige (*The Narwhal Beckons*) → Le guerrier qui ne dort jamais (*Sleepless in Ishgard*) → Entre le sommeil et la mort (*Between Sleep and Death*) → Le philtre des nuits blanches (*Beacon in the Darkness*) → Les limites humaines (*Awakened, Not Stirred*) → Rêves éveillés (*Dreams of a New Day*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

Retour : [[game.jobs.chevalier-noir.deblocage]] ; sujet : [[game.jobs.chevalier-noir.carrefour]].
