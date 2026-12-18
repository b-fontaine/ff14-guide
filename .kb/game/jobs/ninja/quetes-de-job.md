---
id: game.jobs.ninja.quetes-de-job
titre: Ninja — quêtes de job et de rôle
type: fiche
resume: Tableau des quêtes de job du Ninja avec niveau, PNJ, lieu et action offerte, puis les chaînes de quêtes de rôle.
tags:
- ninja
- quetes-de-job
- quetes-de-role
publics:
- tous
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources:
- sources/game/jobs-melee-a.md#ninja
- sources/game/jobs-melee-a.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/65748
- https://v2.xivapi.com/api/sheet/ClassJob/30
- https://v2.xivapi.com/api/sheet/Quest/65637
- https://v2.xivapi.com/api/sheet/Quest/65638
- sources/game/complements.md#actions-offertes
liens:
- game.jobs.ninja.carrefour
- game.jobs.ninja.deblocage
---
Contexte : quêtes de job (et de rôle) du Ninja, déplacées hors de [[game.jobs.ninja.deblocage]] pour garder cette note courte. Données du jeu relues dans XIVAPI v2 le 2026-12-06 `[O]`.

## Quêtes de job

21 quêtes `[O]`, de 30 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 30 | Les visiteurs de l'ombre (*Peasants by Day, Ninjas by Night*) | Jacke | Société de négoce de l'Edelweiss (intérieur) X:6.1 Y:6.1 | Ten |
| 30 | Le cœur et les lames (*My First Mudra*) | Oboro | Entrepôt du quai (intérieur) X:6.0 Y:6.1 | — |
| 35 | Il ne suffira pas d'un signe (*Killer Combinations*) | Tsubame | Noscea orientale X:21.3 Y:26.6 | Chi |
| 35 | L'épreuve de la cascade (*Once Upon a Time in Doma*) | Oboro | Entrepôt du quai (intérieur) X:6.0 Y:6.1 | — |
| 40 | La chasse est ouverte (*Pirates versus Ninjas*) | Oboro | Entrepôt du quai (intérieur) X:6.0 Y:6.1 | Shukuchi |
| 40 | Sur les traces de Karasu (*Ninja Bathin'*) | Oboro | Haute-Noscea X:31.0 Y:22.8 | — |
| 45 | Tenue de ninja exigée (*Tough Guys*) | Oboro | Entrepôt du quai (intérieur) X:6.0 Y:6.1 | Jin |
| 45 | À cœur ouvert (*The Crow Knows*) | Oboro | Noscea centrale X:17.7 Y:7.7 | — |
| 50 | Écouter son cœur (*Master and Student*) | Oboro | Entrepôt du quai (intérieur) X:6.0 Y:6.1 | Kassatsu |
| 50 | De nouveaux visiteurs d'Orient (*Strangers in a Strange Land*) | Oboro | Entrepôt du quai (intérieur) X:6.0 Y:6.1 | — |
| 52 | Une princesse forte tête (*The Impossible Girl*) | Oboro | Entrepôt du quai (intérieur) X:6.0 Y:6.1 | Hakke Mujinsatsu |
| 54 | La dernière ombre (*Ninja Assassin*) | Oboro | Entrepôt du quai (intérieur) X:6.0 Y:6.1 | Perce-armure (*Armor Crush*) |
| 56 | Une promesse, une mission (*Medieval Espionage*) | Oboro | Entrepôt du quai (intérieur) X:6.0 Y:6.1 | Rêve dans un rêve (*Dream Within a Dream*) |
| 58 | Sieste en forêt (*Staying Alive*) | Oboro | Entrepôt du quai (intérieur) X:6.0 Y:6.1 | — |
| 60 | Unis pour Inokuni (*In Her Defense*) | Oboro | Entrepôt du quai (intérieur) X:6.0 Y:6.1 | — |
| 60 | À la poursuite du parchemin perdu (*Search for the Stolen Scroll*) | Oboro | Entrepôt du quai (intérieur) X:6.0 Y:6.1 | — |
| 63 | Un, deux, trois, nous irons aux bains (*Ninja Bathin' Redux*) | Yomei | Entrepôt du quai (intérieur) X:6.0 Y:6.3 | — |
| 65 | La renarde et les oisillons (*A Game of Life and Death*) | Oboro | Kugane X:13.6 Y:10.4 | — |
| 68 | L'histoire secrète de Sasuke (*True Enlightenment*) | Jacke | Yanxia X:29.8 Y:19.5 | — |
| 70 | La bataille des clans (*When Clans Collide*) | Oboro | Yanxia X:29.8 Y:19.6 | Ten Chi Jin |
| 80 | Et pour quelques coupes de plus (*Oboro's Big Idea*) | Oboro | Entrepôt du quai (intérieur) X:6.0 Y:6.1 | — |

La quête d'arme de reliques de ce job (Restauration des Yoshimitsu / *A Relic Reborn (Yoshimitsu)*, niveau 50, Gerolt) appartient aux reliques et n'est pas détaillée ici.

## Quêtes de rôle (DPS de mêlée)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Lue-Reeq, Cristarium X:10.9 Y:16.0 (id `68809`). Enchaînement : La flèche dorée (*No Greater Sport*) → Le combat de Renda-Rae (*Vengeance in Defeat*) → D'où je viens (*Freedom from Privilege*) → La chasseuse de légende (*The Hunter's Legacy*) → La quête d'Andreia (*Fellowship Restored*) → Le duo reformé (*Courage Born of Fear*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire de Limsa Lominsa (*Lominsan delegate*), Radz-at-Han X:7.7 Y:9.6 (id `69650`). Enchaînement : L'appel de la Noscea (*Storm Clouds Brewing*) → Scission sahuagine (*The Crushing Tide*) → Retrouvailles fraternelles (*Old Heroes Never Die*) → La souffrance d'une mère (*A Mother's Suffering*) → Le dernier gabier (*Out of the Shadows*) → Cap sur la paix (*To Calmer Seas*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Shashepya, Tuliyollal X:11.9 Y:15.0 (id `70366`). Enchaînement : Une chasseuse exceptionnelle (*The Hunter and the Hunted*) → Bataille navale (*A Sea of Blood*) → Les deux imposteurs (*Who's Who*) → Les fourberies de Samidare (*Cornered Prey*) → Kuiyki évolue ! (*Impostor Syndrome*) → Chasseuse à lunettes... chasseuse honnête (*A Hunter True*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

Retour : [[game.jobs.ninja.deblocage]] ; sujet : [[game.jobs.ninja.carrefour]].
