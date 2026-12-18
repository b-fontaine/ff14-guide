---
id: game.jobs.moine.quetes-de-job
titre: Moine — quêtes de job et de rôle
type: fiche
resume: Tableau des quêtes de job du Moine avec niveau, PNJ, lieu et action offerte, puis les chaînes de quêtes de rôle.
tags:
- moine
- quetes-de-job
- quetes-de-role
publics:
- tous
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources:
- sources/game/jobs-melee-a.md#moine
- sources/game/jobs-melee-a.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66597
- https://v2.xivapi.com/api/sheet/ClassJob/20
- https://v2.xivapi.com/api/sheet/Quest/65714
- https://v2.xivapi.com/api/sheet/Quest/66068
- sources/game/complements.md#actions-offertes
liens:
- game.jobs.moine.carrefour
- game.jobs.moine.deblocage
---
Contexte : quêtes de job (et de rôle) du Moine, déplacées hors de [[game.jobs.moine.deblocage]] pour garder cette note courte. Données du jeu relues dans XIVAPI v2 le 2026-12-06 `[O]`.

## Quêtes de job

18 quêtes `[O]`, de 30 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 30 | Le moine errant (*Brother from Another Mother*) | Gagaruna | Ul'dah - Faubourg de Nald X:9.5 Y:10.2 | Briseur de rocs (*Rockbreaker*) |
| 35 | Les contes des combats passés (*Insulted Intelligence*) | Erik | Ul'dah - Faubourg de Thal X:10.6 Y:13.2 | Élan fulgurant (*Thunderclap*) |
| 40 | La quête de pouvoir (*A Slave to the Aether*) | Erik | Ul'dah - Faubourg de Thal X:10.6 Y:13.2 | Poing hurlant (*Howling Fist*) |
| 45 | Le septième chakra (*The Pursuit of Power*) | Erik | Ul'dah - Faubourg de Thal X:10.6 Y:13.2 | Furie cardinale (*Four-point Fury*) |
| 45 | Prendre l'habit (*Good Vibrations*) | Erik | Ul'dah - Faubourg de Thal X:10.6 Y:13.2 | — |
| 50 | Le véritable courage (*Five Easy Pieces*) | Erik | Ul'dah - Faubourg de Thal X:10.6 Y:13.2 | Équilibre parfait (*Perfect Balance*) |
| 50 | Tout recommencer (*The Legend Continues*) | Erik | Ul'dah - Faubourg de Thal X:10.6 Y:13.2 | — |
| 52 | Les moines ennemis (*Let's Talk about Sects*) | Widargelt | Mor Dhona X:21.8 Y:7.8 | Glissement de posture (*Form Shift*) |
| 54 | Splendeur et obscurité (*Against the Shadow*) | Widargelt | Mor Dhona X:21.8 Y:7.8 | Chakra interdit (*the Forbidden Chakra*) |
| 56 | Une nouvelle alliée (*Fight the Battle to Win*) | Widargelt | Mor Dhona X:21.8 Y:7.8 | — |
| 58 | Progresser sans s'entre-tuer (*Stop the Senseless Killing*) | Widargelt | Mor Dhona X:21.8 Y:7.8 | — |
| 60 | Plus rien ne sera comme avant (*Appetite for Destruction*) | Widargelt | Mor Dhona X:21.8 Y:7.8 | Blitz magistral (*Masterful Blitz*) |
| 60 | L'embarras du choix (*A Fistful of Resolve*) | Erik | Ul'dah - Faubourg de Thal X:10.6 Y:13.2 | — |
| 63 | Coup sur coup (*Return of the Monk*) | Widargelt | Mor Dhona X:21.8 Y:7.8 | — |
| 65 | Rencontre inamicale (*Cross-fist Training*) | Widargelt | Les Pics X:22.5 Y:5.7 | — |
| 68 | Se sublimer pour triompher (*Choices and Paths*) | Widargelt | Les Pics X:22.5 Y:5.7 | — |
| 70 | Une nouvelle force protectrice (*The Power to Protect*) | Widargelt | Les Pics X:22.5 Y:5.7 | Fraternité (*Brotherhood*) |
| 80 | Le dernier disciple du Poing de Rhalgr (*A Monk's Legacy*) | Erik | Ul'dah - Faubourg de Thal X:10.6 Y:13.2 | — |

La quête d'arme de reliques de ce job (Restauration des Sphairai / *A Relic Reborn (Sphairai)*, niveau 50, Gerolt) appartient aux reliques et n'est pas détaillée ici.

## Quêtes de rôle (DPS de mêlée)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Lue-Reeq, Cristarium X:10.9 Y:16.0 (id `68809`). Enchaînement : La flèche dorée (*No Greater Sport*) → Le combat de Renda-Rae (*Vengeance in Defeat*) → D'où je viens (*Freedom from Privilege*) → La chasseuse de légende (*The Hunter's Legacy*) → La quête d'Andreia (*Fellowship Restored*) → Le duo reformé (*Courage Born of Fear*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire de Limsa Lominsa (*Lominsan delegate*), Radz-at-Han X:7.7 Y:9.6 (id `69650`). Enchaînement : L'appel de la Noscea (*Storm Clouds Brewing*) → Scission sahuagine (*The Crushing Tide*) → Retrouvailles fraternelles (*Old Heroes Never Die*) → La souffrance d'une mère (*A Mother's Suffering*) → Le dernier gabier (*Out of the Shadows*) → Cap sur la paix (*To Calmer Seas*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Shashepya, Tuliyollal X:11.9 Y:15.0 (id `70366`). Enchaînement : Une chasseuse exceptionnelle (*The Hunter and the Hunted*) → Bataille navale (*A Sea of Blood*) → Les deux imposteurs (*Who's Who*) → Les fourberies de Samidare (*Cornered Prey*) → Kuiyki évolue ! (*Impostor Syndrome*) → Chasseuse à lunettes... chasseuse honnête (*A Hunter True*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

Retour : [[game.jobs.moine.deblocage]] ; sujet : [[game.jobs.moine.carrefour]].
