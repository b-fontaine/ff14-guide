---
id: game.jobs.chevalier-dragon.quetes-de-job
titre: Chevalier dragon — quêtes de job et de rôle
type: fiche
resume: Tableau des quêtes de job du Chevalier dragon avec niveau, PNJ, lieu et action offerte, puis les chaînes de quêtes de rôle.
tags:
- chevalier-dragon
- quetes-de-job
- quetes-de-role
publics:
- tous
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources:
- sources/game/jobs-melee-a.md#chevalier-dragon
- sources/game/jobs-melee-a.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66603
- https://v2.xivapi.com/api/sheet/ClassJob/22
- https://v2.xivapi.com/api/sheet/Quest/65716
- https://v2.xivapi.com/api/sheet/Quest/65668
- sources/game/complements.md#actions-offertes
liens:
- game.jobs.chevalier-dragon.carrefour
- game.jobs.chevalier-dragon.deblocage
---
Contexte : quêtes de job (et de rôle) du Chevalier dragon, déplacées hors de [[game.jobs.chevalier-dragon.deblocage]] pour garder cette note courte. Données du jeu relues dans XIVAPI v2 le 2026-12-06 `[O]`.

## Quêtes de job

19 quêtes `[O]`, de 30 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 30 | L'Œil du dragon (*Eye of the Dragon*) | Ywain | Vieille Gridania X:14.4 Y:5.8 | Saut (*Jump*) |
| 35 | La lance du destin (*Lance of Fury*) | Alberic | Hautes terres du Coerthas central X:25.9 Y:28.4 | Saut insaisissable (*Elusive Jump*) |
| 40 | Les griffes dans la nuit (*Unfading Skies*) | Alberic | Hautes terres du Coerthas central X:25.9 Y:28.4 | Pointe du destin (*Doom Spike*) |
| 45 | La rencontre des deux dragons (*Double Dragoon*) | Alberic | Hautes terres du Coerthas central X:25.9 Y:28.4 | — |
| 45 | Un pouvoir subjuguant (*Fatal Seduction*) | Alberic | Hautes terres du Coerthas central X:25.9 Y:28.4 | Glissade aérienne (*Winged Glide*) |
| 50 | La fureur d'un dragon (*Into the Dragon's Maw*) | Alberic | Hautes terres du Coerthas central X:25.9 Y:28.4 | Piqué du dragon (*Dragonfire Dive*) |
| 50 | Enseigner, c'est apprendre deux fois (*Sky's the Limit*) | Alberic | Hautes terres du Coerthas central X:25.9 Y:28.4 | — |
| 52 | La première leçon (*Days of Azure*) | Alberic | Hautes terres du Coerthas central X:25.9 Y:28.4 | Litanie combattante (*Battle Litany*) |
| 52 | Destins croisés (*Heart of Justice*) | Heustienne | Hautes terres du Coerthas occidental X:26.6 Y:20.7 | — |
| 54 | Pérégrine et Graoully (*Sworn Upon a Lance*) | Alberic | Hautes terres du Coerthas central X:25.9 Y:28.4 | — |
| 56 | Dans les griffes de l'ennemi (*Dragoon's Errand*) | Alberic | Hautes terres du Coerthas central X:25.9 Y:28.4 | Croc-et-griffe (*Fang and Claw*) |
| 58 | L'amère vérité (*Sanguine Dragoon*) | Alberic | Hautes terres du Coerthas central X:25.9 Y:28.4 | Percée tournante (*Wheeling Thrust*) |
| 60 | Le sang du dragon (*Dragoon's Fate*) | Alberic | Hautes terres du Coerthas central X:25.9 Y:28.4 | Geirskögul (*Geirskogul*) |
| 60 | Les temps changent (*Friends through Eternity*) | Alberic | Hautes terres du Coerthas central X:25.9 Y:28.4 | — |
| 63 | Le Dragon dormant (*Drowsy Dragons*) | Alberic | Hautes terres du Coerthas central X:25.9 Y:28.4 | — |
| 65 | Le Serpent de la Mer de Rubis (*Serpent and the Sea of Rubies*) | Alberic | Hautes terres du Coerthas central X:25.9 Y:28.4 | — |
| 68 | Aussi sombre que la nuit (*Dark as the Night Sky*) | Orn Khai | Kugane X:9.4 Y:7.4 | — |
| 70 | Le Dragon écarlate (*Dragon Sound*) | Orn Khai | Steppe d'Azim X:32.1 Y:27.0 | Naströnd (*Nastrond*) |
| 80 | À la mémoire d'un vieil ennemi (*Gone but Not Forgiven*) | Alberic | Hautes terres du Coerthas central X:25.9 Y:28.4 | — |

La quête d'arme de reliques de ce job (Restauration du Gae bolg / *A Relic Reborn (Gae Bolg)*, niveau 50, Gerolt) appartient aux reliques et n'est pas détaillée ici.

## Quêtes de rôle (DPS de mêlée)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Lue-Reeq, Cristarium X:10.9 Y:16.0 (id `68809`). Enchaînement : La flèche dorée (*No Greater Sport*) → Le combat de Renda-Rae (*Vengeance in Defeat*) → D'où je viens (*Freedom from Privilege*) → La chasseuse de légende (*The Hunter's Legacy*) → La quête d'Andreia (*Fellowship Restored*) → Le duo reformé (*Courage Born of Fear*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire de Limsa Lominsa (*Lominsan delegate*), Radz-at-Han X:7.7 Y:9.6 (id `69650`). Enchaînement : L'appel de la Noscea (*Storm Clouds Brewing*) → Scission sahuagine (*The Crushing Tide*) → Retrouvailles fraternelles (*Old Heroes Never Die*) → La souffrance d'une mère (*A Mother's Suffering*) → Le dernier gabier (*Out of the Shadows*) → Cap sur la paix (*To Calmer Seas*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Shashepya, Tuliyollal X:11.9 Y:15.0 (id `70366`). Enchaînement : Une chasseuse exceptionnelle (*The Hunter and the Hunted*) → Bataille navale (*A Sea of Blood*) → Les deux imposteurs (*Who's Who*) → Les fourberies de Samidare (*Cornered Prey*) → Kuiyki évolue ! (*Impostor Syndrome*) → Chasseuse à lunettes... chasseuse honnête (*A Hunter True*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

Retour : [[game.jobs.chevalier-dragon.deblocage]] ; sujet : [[game.jobs.chevalier-dragon.carrefour]].
