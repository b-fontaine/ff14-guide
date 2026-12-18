---
id: game.jobs.mage-noir.quetes-de-job
titre: Mage noir — quêtes de job et de rôle
type: fiche
resume: Tableau des quêtes de job du Mage noir avec niveau, PNJ, lieu et action offerte, puis les chaînes de quêtes de rôle.
tags:
- mage-noir
- quetes-de-job
- quetes-de-role
publics:
- tous
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources:
- sources/game/jobs-magiques.md#mage-noir
- https://fr.finalfantasyxiv.com/jobguide/blackmage/
- sources/game/jobs-magiques.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66609
- https://v2.xivapi.com/api/sheet/ClassJob/25
- https://v2.xivapi.com/api/sheet/Quest/65719
- https://v2.xivapi.com/api/sheet/Quest/65880
- sources/game/complements.md#actions-offertes
liens:
- game.jobs.mage-noir.carrefour
- game.jobs.mage-noir.deblocage
---
Contexte : quêtes de job (et de rôle) du Mage noir, déplacées hors de [[game.jobs.mage-noir.deblocage]] pour garder cette note courte. Données du jeu relues dans XIVAPI v2 le 2026-12-06 `[O]`.

## Quêtes de job

18 quêtes `[O]`, de 30 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 30 | La voix des Marchands (*Taking the Black*) | Yayake | Ul'dah - Faubourg de Nald X:7.3 Y:12.5 | Vasque de mana (*Manafont*) |
| 35 | L'appel du sang (*You'll Never Go Back*) | Lalai | Ul'dah - Faubourg de Thal X:13.0 Y:13.5 | Méga Glace (*Blizzard III*) |
| 40 | Des amis étrangers (*International Relations*) | Lalai | Ul'dah - Faubourg de Thal X:13.0 Y:13.5 | Gel (*Freeze*) |
| 45 | La corruption du néant (*The Voidgate Breathes Gloomy*) | Kazagg Chah | Thanalan oriental X:28.0 Y:21.4 | Méga Foudre (*Thunder III*) |
| 45 | Les habits du pouvoir (*The Blood Must Flow*) | Kazagg Chah | Thanalan oriental X:28.0 Y:21.4 | — |
| 50 | La voie de la magie noire (*Always Bet on Black*) | Kazagg Chah | Thanalan oriental X:28.0 Y:21.4 | Brasier (*Flare*) |
| 50 | L'héritage de Ququruka (*Black Books*) | Lalai | Ul'dah - Faubourg de Thal X:13.0 Y:13.5 | — |
| 52 | Qui veut du mal à l'Amalj'aa ? (*An Unexpected Journey*) | Lalai | Ul'dah - Faubourg de Thal X:13.0 Y:13.5 | Manalignements (*Ley Lines*) |
| 54 | Le Kobold a eu moins de bol (*A Cunning Plan*) | Lalai | Ul'dah - Faubourg de Thal X:13.0 Y:13.5 | — |
| 56 | L'Ixal exilé pris en chasse (*Black Squawk Down*) | Lalai | Ul'dah - Faubourg de Thal X:13.0 Y:13.5 | — |
| 58 | Un allié un peu trop zélé (*Destruction in the Name of Justice*) | Lalai | Ul'dah - Faubourg de Thal X:13.0 Y:13.5 | Giga Glace (*Blizzard IV*) |
| 60 | Un mariage explosif (*The Defiant Ones*) | Lalai | Ul'dah - Faubourg de Thal X:13.0 Y:13.5 | Giga Feu (*Fire IV*) |
| 60 | Souvenirs d'outre-tombe (*Shades of Shatotto*) | Lalai | Ul'dah - Faubourg de Thal X:13.0 Y:13.5 | — |
| 63 | Cavale minérale (*Golems Gone Wild*) | Lalai | Ul'dah - Faubourg de Thal X:13.0 Y:13.5 | — |
| 65 | Roc indépendant (*When the Golems Get Tough*) | Lalai | Ul'dah - Faubourg de Thal X:13.0 Y:13.5 | — |
| 68 | Des golems et des gemmes (*Unnatural Selection*) | Lalai | Ul'dah - Faubourg de Thal X:13.0 Y:13.5 | — |
| 70 | Il n'en restera qu'un (*One Golem to Rule Them All*) | Lalai | Ul'dah - Faubourg de Thal X:13.0 Y:13.5 | Infect (*Foul*) |
| 80 | Lalai, censurée ! (*A Home for a Tome*) | Lalai | Ul'dah - Faubourg de Thal X:13.0 Y:13.5 | — |

La quête d'arme de reliques de ce job (Restauration du Sceptre étoilé / *A Relic Reborn (Stardust Rod)*, niveau 50, Gerolt) appartient aux reliques et n'est pas détaillée ici.

## Quêtes de rôle (DPS magique à distance)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Cerigg, Cristarium X:11.2 Y:15.3 (id `69159`). Enchaînement : Le trou noir du grand pécheur (*Hollow Pursuits*) → Une voix venue du vide (*A Voice from the Void*) → L'éclosion des souvenirs (*Echoes of the Past*) → Une cupidité bien généreuse (*Nyelbert's Lament*) → La valeur n'attend pas le nombre de monstres lapidés (*Taynor's Training Day*) → Un siècle de larmes (*A Tearful Reunion*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire d'Ishgard (*Ishgardian delegate*), Radz-at-Han X:7.9 Y:9.4 (id `69662`). Enchaînement : Ishgard en proie aux tourments (*Our Aching Souls*) → Ni pardon, ni salut (*No Forgiveness, No Deliverance*) → Vengeresse justice (*Only Justice, Only Vengeance*) → Une pieuse résolution (*Wills Unending, Faith Unbending*) → Sous l'égide de Halone (*O Mighty Fury, Guide Us to Victory*) → La voie du renouveau (*Ever March Heavensward*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Tsuuhe, Tuliyollal X:12.8 Y:14.9 (id `70378`). Enchaînement : Un pouvoir insoupçonné (*Power Forgotten*) → Le nouveau justicier au grand cœur (*A Brand of Justice*) → Enquête de popularité (*The Seeds of Popularity*) → Les gens l'appellent l'idole des jeunes (*Floundering Fame*) → Fausses promesses et imposture (*Behind the Helm*) → Le château de cartes s'effondre (*Heroes and Pretenders*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

Retour : [[game.jobs.mage-noir.deblocage]] ; sujet : [[game.jobs.mage-noir.carrefour]].
