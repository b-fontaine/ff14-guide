---
id: game.jobs.barde.quetes-de-job
titre: Barde — quêtes de job et de rôle
type: fiche
resume: Tableau des quêtes de job du Barde avec niveau, PNJ, lieu et action offerte, puis les chaînes de quêtes de rôle.
tags:
- barde
- quetes-de-job
- quetes-de-role
publics:
- tous
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources:
- sources/game/jobs-distance-physique.md#barde
- sources/game/jobs-distance-physique.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66621
- https://v2.xivapi.com/api/sheet/ClassJob/23
- https://v2.xivapi.com/api/sheet/Quest/65717
- https://v2.xivapi.com/api/sheet/Quest/65667
- sources/game/complements.md#actions-offertes
liens:
- game.jobs.barde.carrefour
- game.jobs.barde.deblocage
---
Contexte : quêtes de job (et de rôle) du Barde, déplacées hors de [[game.jobs.barde.deblocage]] pour garder cette note courte. Données du jeu relues dans XIVAPI v2 le 2026-12-06 `[O]`.

## Quêtes de job

18 quêtes `[O]`, de 30 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 30 | Quand les cordes résonnent à l'unisson (*A Song of Bards and Bowmen*) | Luciane | Nouvelle Gridania X:15.4 Y:12.0 | Ballade du mage (*Mage's Ballad*) |
| 35 | Les partisans du chant (*The Archer's Anthem*) | Jehantel | Forêt du sud X:21.8 Y:21.4 | Péon du Contemplateur (*the Warden's Paean*) |
| 40 | Les desseins du Contemplateur (*Bard's-eye View*) | Jehantel | Forêt du sud X:21.8 Y:21.4 | Péan martial (*Army's Paeon*) |
| 45 | Celui qui pécha par orgueil (*Doing It the Bard Way*) | Jehantel | Forêt du sud X:21.8 Y:21.4 | Pluie mortelle (*Rain of Death*) |
| 45 | En quête d'absolution (*Pieces of the Past*) | Jehantel | Forêt du sud X:21.8 Y:21.4 | — |
| 50 | L'hymne à la vie (*Requiem for the Fallen*) | Jehantel | Forêt du sud X:21.8 Y:21.4 | Voix de combat (*Battle Voice*) |
| 50 | Un chant pour convaincre (*On the Road Again*) | Jehantel | Forêt du sud X:21.8 Y:21.4 | — |
| 52 | Une voix chez les chevaliers (*The Stiff and the Spent*) | Sanson | Ishgard - L'Assise X:10.2 Y:11.9 | Menuet du Vagabond (*the Wanderer's Minuet*) |
| 54 | Dis-moi, Celaine (*Requiem on Ice*) | Sanson | Hautes terres du Coerthas occidental X:31.5 Y:36.6 | Flèche empyréenne (*Empyreal Arrow*) |
| 56 | En territoire défendu (*When Gnaths Cry*) | Sanson | Avant-pays dravanien X:33.5 Y:23.9 | Mâchoires de fer (*Iron Jaws*) |
| 58 | Braver l'interdit (*A Saint of Song*) | Sanson | Avant-pays dravanien X:33.5 Y:23.9 | — |
| 60 | Le voyage en septentrion (*The Ballad of Oblivion*) | Sanson | L'Écume des cieux de Dravania X:30.1 Y:36.5 | Vent venimeux (*Sidewinder*) |
| 60 | Le corbeau des Neuf-Lierres (*Three's a Company*) | Jehantel | Forêt du sud X:21.8 Y:21.4 | — |
| 63 | Les loups des Marges (*Masked Motives*) | Sanson | Les Marges X:8.4 Y:11.0 | — |
| 65 | Secret d'histoire (*One Autumn's Secret*) | Sanson | Les Marges X:8.4 Y:11.0 | — |
| 68 | Déchiffrer des lettres (*Sleeping Truths Lie*) | Sanson | Les Marges X:8.4 Y:11.0 | — |
| 70 | Chanter pour eux (*Sweet Dreams Are Made of Peace*) | Guydelot | Nouvelle Gridania X:10.2 Y:11.7 | Flèche rayonnante (*Refulgent Arrow*) |
| 80 | Trouver l'inspiration (*A Harmony from the Heavens*) | Jehantel | Forêt du sud X:21.8 Y:21.4 | — |

La quête d'arme de reliques de ce job (Restauration de l'Arc d'Artémis / *A Relic Reborn (Artemis Bow)*, niveau 50, Gerolt) appartient aux reliques et n'est pas détaillée ici.

## Quêtes de rôle (DPS physique à distance)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Lue-Reeq, Cristarium X:10.9 Y:16.0 (id `68809`). Enchaînement : La flèche dorée (*No Greater Sport*) → Le combat de Renda-Rae (*Vengeance in Defeat*) → D'où je viens (*Freedom from Privilege*) → La chasseuse de légende (*The Hunter's Legacy*) → La quête d'Andreia (*Fellowship Restored*) → Le duo reformé (*Courage Born of Fear*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire de Doma (*Doman delegate*), Radz-at-Han X:7.7 Y:9.4 (id `69656`). Enchaînement : Le secret du peuple (*Seeds of Disquiet*) → L'avènement d'Izanami (*When the Kami Answer*) → Le retour de Yugiri (*Home No Longer*) → Une femme nommée Minato (*The Devoted Daughter*) → Âmes et reliques (*A Singular Gift*) → Des adieux domiens (*Laid to Rest*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Raholl Ja, Tuliyollal X:12.6 Y:15.1 (id `70372`). Enchaînement : Quand la caravane trépasse (*To Steal a Steelhog*) → Enquête à Porta Praetoria (*Bandits Abound*) → Pâture en filature (*Take Me to Your Leader*) → Opération séduction (*The Milk of Mamool Ja Kindness*) → Rendez-vous à l'aveugle (*Ally in the Alley*) → Mauvais cru pour Chalteaufite (*The Mightiest Shield*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

Retour : [[game.jobs.barde.deblocage]] ; sujet : [[game.jobs.barde.carrefour]].
