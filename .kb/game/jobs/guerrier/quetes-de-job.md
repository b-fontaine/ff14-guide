---
id: game.jobs.guerrier.quetes-de-job
titre: Guerrier — quêtes de job et de rôle
type: fiche
resume: Tableau des quêtes de job du Guerrier avec niveau, PNJ, lieu et action offerte, puis les chaînes de quêtes de rôle.
tags:
- guerrier
- quetes-de-job
- quetes-de-role
publics:
- tous
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources:
- sources/game/jobs-tanks.md#guerrier
- sources/ffxiv-base-de-connaissances.md#34-quêtes-de-rôle-endwalker
- sources/game/jobs-tanks.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66585
- https://v2.xivapi.com/api/sheet/ClassJob/21
- https://v2.xivapi.com/api/sheet/Quest/65715
- https://v2.xivapi.com/api/sheet/Quest/65846
- sources/game/complements.md#actions-offertes
liens:
- game.jobs.guerrier.carrefour
- game.jobs.guerrier.deblocage
---
Contexte : quêtes de job (et de rôle) du Guerrier, déplacées hors de [[game.jobs.guerrier.deblocage]] pour garder cette note courte. Données du jeu relues dans XIVAPI v2 le 2026-12-06 `[O]`.

## Quêtes de job

19 quêtes `[O]`, de 30 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 30 | L'art de la guerre (*Pride and Duty (Will Take You from the Mountain)*) | Wyrnzoen | Limsa Lominsa - Le Tillac X:11.2 Y:6.1 | — |
| 35 | Le ver de trop (*Embracing the Beast*) | Curious Gorge | Noscea orientale X:30.7 Y:23.0 | Bête intérieure (*Inner Beast*) |
| 40 | À la guerre comme à la guerre (*Curious Gorge Goes to Wineport*) | Curious Gorge | Noscea orientale X:30.7 Y:23.0 | Tempête de mithril (*Mythril Tempest*) |
| 45 | Un guerrier bien équipé en vaut deux (*Looking the Part*) | Curious Gorge | Noscea orientale X:30.7 Y:23.0 | — |
| 45 | Le bras de fer (*Proof Is the Pudding*) | Curious Gorge | Noscea orientale X:30.7 Y:23.0 | Cyclone de fer (*Steel Cyclone*) |
| 50 | Un guerrier légendaire (*Better Axe Around*) | Curious Gorge | Noscea orientale X:30.7 Y:23.0 | — |
| 50 | Le Maître de guerre (*How to Quit You*) | Curious Gorge | Noscea orientale X:30.7 Y:23.0 | Cri de guerre (*Infuriate*) |
| 52 | Mise à l'épreuve (*Duty and the Beast*) | Broken Mountain | Haute-Noscea X:30.3 Y:21.9 | — |
| 54 | Comme un ours en cage (*The Bear Necessity*) | Broken Mountain | Haute-Noscea X:30.3 Y:21.9 | Sape-fendeur (*Fell Cleave*) |
| 56 | Chasse aux pillards (*Pirates of Shallow Water*) | Broken Mountain | Haute-Noscea X:30.3 Y:21.9 | Intuition pure (*Raw Intuition*) |
| 56 | Dompter sa bête intérieure (*How to Train Your Warrior*) | capitaine des tempêtes (*storm captain*) | Noscea occidentale X:27.6 Y:28.2 | — |
| 58 | Le sentier de la guerre (*Slap an' Chop*) | Broken Mountain | Haute-Noscea X:30.3 Y:21.9 | Équilibre (*Equilibrium*) |
| 60 | Jusqu'au bout de ses rêves (*And My Axe*) | Broken Mountain | Haute-Noscea X:30.3 Y:21.9 | Décimation (*Decimate*) |
| 60 | L'épreuve de force (*Curious Gorge Meets His Match*) | Curious Gorge | Noscea orientale X:30.7 Y:23.0 | — |
| 63 | Faiblesse et force (*Field Training*) | Broken Mountain | Basse-Noscea X:25.9 Y:35.2 | — |
| 65 | La maladie d'amour (*When Push Comes to Shove*) | Broken Mountain | Basse-Noscea X:25.9 Y:35.2 | — |
| 68 | Qu'est-ce qui m'arrive ? (*Going the Distance*) | Broken Mountain | Basse-Noscea X:25.9 Y:35.2 | — |
| 70 | Passion guerrière (*The Heart of the Problem*) | Curious Gorge | Steppe d'Azim X:32.0 Y:29.6 | Relâchement bestial (*Inner Release*) |
| 80 | Le retour du guerrier (*Once, Twice, Three Times a Warrior*) | Curious Gorge | Noscea orientale X:30.7 Y:23.0 | — |

La quête d'arme de reliques de ce job (Restauration de Bravura / *A Relic Reborn (Bravura)*, niveau 50, Gerolt) appartient aux reliques et n'est pas détaillée ici.

## Quêtes de rôle (tank)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Granson, Cristarium X:10.5 Y:16.3 (id `68779`). Enchaînement : Le guerrier à la balafre (*The Man with Too Many Scars*) → Le jour où tout a basculé (*Shaped by Tragedy*) → La piste du collier (*Defined by Loss*) → Le guerrier et la princesse (*The Princess and Her Knight*) → Naissance d'un bourreau (*The Hardened Heart*) → Pardon et repentir (*To Have Loved and Lost*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire de Gridania (*Gridanian delegate*), Radz-at-Han X:7.7 Y:9.8 (id `69638`). Enchaînement : Les chaînes de la mort (*Shrouded in Peril*) → Angoisses galopantes (*To Give Voice*) → Les cornes de l'infortune (*A Gift Undone*) → Opération anticorruptions (*A Pact Proven*) → De la dévotion à la haine (*Hearts True*) → Des esprits et des hommes (*A Path Unveiled*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Loazenikwe, Tuliyollal X:13.0 Y:15.1 (id `70354`). Enchaînement : Narvals dans la neige (*The Narwhal Beckons*) → Le guerrier qui ne dort jamais (*Sleepless in Ishgard*) → Entre le sommeil et la mort (*Between Sleep and Death*) → Le philtre des nuits blanches (*Beacon in the Darkness*) → Les limites humaines (*Awakened, Not Stirred*) → Rêves éveillés (*Dreams of a New Day*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

Retour : [[game.jobs.guerrier.deblocage]] ; sujet : [[game.jobs.guerrier.carrefour]].
