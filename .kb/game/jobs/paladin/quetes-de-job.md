---
id: game.jobs.paladin.quetes-de-job
titre: Paladin — quêtes de job et de rôle
type: fiche
resume: Tableau des quêtes de job du Paladin avec niveau, PNJ, lieu et action offerte, puis les chaînes de quêtes de rôle.
tags:
- paladin
- quetes-de-job
- quetes-de-role
publics:
- tous
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources:
- sources/game/jobs-tanks.md#paladin
- sources/ffxiv-base-de-connaissances.md#31-paladin-tank
- sources/game/jobs-tanks.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66591
- https://v2.xivapi.com/api/sheet/ClassJob/19
- https://v2.xivapi.com/api/sheet/Quest/65713
- https://v2.xivapi.com/api/sheet/Quest/65821
- sources/game/complements.md#actions-offertes
liens:
- game.jobs.paladin.carrefour
- game.jobs.paladin.deblocage
---
Contexte : quêtes de job (et de rôle) du Paladin, déplacées hors de [[game.jobs.paladin.deblocage]] pour garder cette note courte. Données du jeu relues dans XIVAPI v2 le 2026-12-06 `[O]`.

## Quêtes de job

18 quêtes `[O]`, de 30 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 30 | Le serment du paladin (*Paladin's Pledge*) | Lulutsu | Ul'dah - Faubourg de Thal X:9.3 Y:11.7 | Esprits intérieurs (*Spirits Within*) |
| 35 | Un rêve d'enfant (*Honor Lost*) | Jenlyns | Ul'dah - Faubourg de Thal X:10.8 Y:11.2 | Schiltron (*Sheltron*) |
| 40 | Luttes de pouvoir (*Power Struggles*) | Jenlyns | Ul'dah - Faubourg de Thal X:10.8 Y:11.2 | Évidence (*Prominence*) |
| 45 | Un poison nommé Solkzagyl (*Poisoned Hearts*) | Jenlyns | Ul'dah - Faubourg de Thal X:10.8 Y:11.2 | — |
| 45 | Des négociations à haut risque (*Parley in the Sagolii*) | Jenlyns | Ul'dah - Faubourg de Thal X:10.8 Y:11.2 | Couverture (*Cover*) |
| 50 | À chacun son chemin (*Keeping the Oath*) | Jenlyns | Ul'dah - Faubourg de Thal X:10.8 Y:11.2 | Invincible (*Hallowed Ground*) |
| 50 | Sur la piste de l'Épée sacrée (*An Exemplary Example*) | Jenlyns | Ul'dah - Faubourg de Thal X:10.8 Y:11.2 | — |
| 52 | Un nouvel espoir (*The Paladin Who Cried Wolf*) | Papashan | Thanalan central X:23.0 Y:27.8 | — |
| 54 | La détermination du chagrin (*Big Sollerets to Fill*) | Constaint | Hautes terres du Coerthas occidental X:32.8 Y:36.5 | Lame étripante (*Goring Blade*) |
| 56 | La volonté du cristal (*Hey Soul Crystal*) | Constaint | Hautes terres du Coerthas occidental X:32.8 Y:36.5 | Voile divin (*Divine Veil*) |
| 58 | Le mal à la racine (*All According to Plan*) | Constaint | Hautes terres du Coerthas occidental X:23.6 Y:26.2 | Clémence (*Clemency*) |
| 60 | Un vrai paladin (*This Little Sword of Mine*) | Constaint | Hautes terres du Coerthas occidental X:32.8 Y:36.5 | Autorité royale (*Royal Authority*) |
| 60 | Invitation au Colisée (*Tournament of the Century*) | Jenlyns | Ul'dah - Faubourg de Thal X:10.8 Y:11.2 | — |
| 63 | Le tournoi commémoratif du sultanat (*In Thal's Name*) | Mylla | Ul'dah - Faubourg de Thal X:9.4 Y:12.0 | — |
| 65 | Le gladiateur masqué (*In Nald's Name*) | Mylla | Ul'dah - Faubourg de Thal X:9.4 Y:12.0 | — |
| 68 | Un chantage odieux (*Fade to Black Lotus*) | Mylla | Ul'dah - Faubourg de Thal X:9.4 Y:12.0 | — |
| 70 | La finale des champions (*Raising the Sword*) | Mylla | Ul'dah - Faubourg de Thal X:9.4 Y:12.0 | Passe d'armes (*Passage of Arms*) |
| 80 | Protection rapprochée (*Worth Fighting For*) | Jenlyns | Ul'dah - Faubourg de Thal X:10.8 Y:11.2 | — |

La quête d'arme de reliques de ce job (Restauration de Curtana / *A Relic Reborn (Curtana)*, niveau 50, Gerolt) appartient aux reliques et n'est pas détaillée ici.

## Quêtes de rôle (tank)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Granson, Cristarium X:10.5 Y:16.3 (id `68779`). Enchaînement : Le guerrier à la balafre (*The Man with Too Many Scars*) → Le jour où tout a basculé (*Shaped by Tragedy*) → La piste du collier (*Defined by Loss*) → Le guerrier et la princesse (*The Princess and Her Knight*) → Naissance d'un bourreau (*The Hardened Heart*) → Pardon et repentir (*To Have Loved and Lost*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire de Gridania (*Gridanian delegate*), Radz-at-Han X:7.7 Y:9.8 (id `69638`). Enchaînement : Les chaînes de la mort (*Shrouded in Peril*) → Angoisses galopantes (*To Give Voice*) → Les cornes de l'infortune (*A Gift Undone*) → Opération anticorruptions (*A Pact Proven*) → De la dévotion à la haine (*Hearts True*) → Des esprits et des hommes (*A Path Unveiled*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Loazenikwe, Tuliyollal X:13.0 Y:15.1 (id `70354`). Enchaînement : Narvals dans la neige (*The Narwhal Beckons*) → Le guerrier qui ne dort jamais (*Sleepless in Ishgard*) → Entre le sommeil et la mort (*Between Sleep and Death*) → Le philtre des nuits blanches (*Beacon in the Darkness*) → Les limites humaines (*Awakened, Not Stirred*) → Rêves éveillés (*Dreams of a New Day*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

Retour : [[game.jobs.paladin.deblocage]] ; sujet : [[game.jobs.paladin.carrefour]].
