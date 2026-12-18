---
id: game.jobs.machiniste.quetes-de-job
titre: Machiniste — quêtes de job et de rôle
type: fiche
resume: Tableau des quêtes de job du Machiniste avec niveau, PNJ, lieu et action offerte, puis les chaînes de quêtes de rôle.
tags:
- machiniste
- quetes-de-job
- quetes-de-role
publics:
- tous
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources:
- sources/game/jobs-distance-physique.md#machiniste
- sources/ffxiv-base-de-connaissances.md
- sources/game/jobs-distance-physique.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/67232
- https://v2.xivapi.com/api/sheet/ClassJob/31
- sources/game/complements.md#actions-offertes
liens:
- game.jobs.machiniste.carrefour
- game.jobs.machiniste.deblocage
---
Contexte : quêtes de job (et de rôle) du Machiniste, déplacées hors de [[game.jobs.machiniste.deblocage]] pour garder cette note courte. Données du jeu relues dans XIVAPI v2 le 2026-12-06 `[O]`.

## Quêtes de job

22 quêtes `[O]`, de 30 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 30 | Premières balles (*Master of Marksmanship*) | Rostnsthal | Noscea extérieure X:19.6 Y:18.0 | Hypercharge |
| 35 | Les vieilles pièces font les meilleures armes (*Always the Last Place You Look*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | Pyro-explosion (*Heat Blast*) |
| 40 | La tourelle infernale (*Rook Before You Reap*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | Auto-tourelle Tour (*Rook Autoturret*) |
| 40 | Des rôdeurs intrigants (*Securing the Locks*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | — |
| 45 | Une très courte réunion (*A Suppressive Strategy*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | — |
| 45 | La vieille caisse et les monstres (*Blood on the Sands*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | — |
| 50 | Instructeur introuvable (*Savior of Skysteel*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | — |
| 50 | Des machinations contre les machinistes (*Rage against the Machinists*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | — |
| 50 | Le tournoi de la Tête du dragon (*The Power of a Tourney*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | Ricochet |
| 50 | Une annonce inattendue (*A Joye-less Celebration*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | — |
| 52 | Un chasseur ne sachant plus chasser (*Pushing the Brume*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | Arbalète automatique (*Auto Crossbow*) |
| 54 | Opérations conjointes et unilatérales (*A Joye-ful Reunion*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | Tir scindé chauffé (*Heated Split Shot*) |
| 56 | Mauvaises surprises en cascade (*Wheels of Justice*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | Tacticien (*Tactician*) |
| 58 | Un cœur pur comme le cristal (*Taking the Fall*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | Foreuse (*Drill*) |
| 58 | Le sacrifice de l'instructeur (*Rusted Steel*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | — |
| 60 | Une belle démonstration d'allégeance (*Rise of the Machinists*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | Tir de balle chauffé (*Heated Slug Shot*) |
| 60 | L'instructeur tiraillé (*The Machinists' Choice*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | — |
| 63 | L'épée des templiers (*The Hrunting Heist*) | Hilda | Ishgard - L'Assise X:11.5 Y:12.1 | — |
| 65 | Un coup d'épée dans le contrat (*Release the Hounds*) | Hilda | Ishgard - L'Assise X:11.5 Y:12.1 | — |
| 68 | En immersion (*Snouts Down, Tails Up*) | Hilda | Ishgard - L'Assise X:11.5 Y:12.1 | — |
| 70 | Comme chiens et chats (*The Mongrel and the Knight*) | Hilda | Ishgard - L'Assise X:11.5 Y:12.1 | Lance-flammes (*Flamethrower*) |
| 80 | Prendre la relève (*Machinists for the Morrow*) | Stephanivien | Ishgard - L'Assise X:8.2 Y:10.2 | — |

## Quêtes de rôle (DPS physique à distance)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Lue-Reeq, Cristarium X:10.9 Y:16.0 (id `68809`). Enchaînement : La flèche dorée (*No Greater Sport*) → Le combat de Renda-Rae (*Vengeance in Defeat*) → D'où je viens (*Freedom from Privilege*) → La chasseuse de légende (*The Hunter's Legacy*) → La quête d'Andreia (*Fellowship Restored*) → Le duo reformé (*Courage Born of Fear*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire de Doma (*Doman delegate*), Radz-at-Han X:7.7 Y:9.4 (id `69656`). Enchaînement : Le secret du peuple (*Seeds of Disquiet*) → L'avènement d'Izanami (*When the Kami Answer*) → Le retour de Yugiri (*Home No Longer*) → Une femme nommée Minato (*The Devoted Daughter*) → Âmes et reliques (*A Singular Gift*) → Des adieux domiens (*Laid to Rest*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Raholl Ja, Tuliyollal X:12.6 Y:15.1 (id `70372`). Enchaînement : Quand la caravane trépasse (*To Steal a Steelhog*) → Enquête à Porta Praetoria (*Bandits Abound*) → Pâture en filature (*Take Me to Your Leader*) → Opération séduction (*The Milk of Mamool Ja Kindness*) → Rendez-vous à l'aveugle (*Ally in the Alley*) → Mauvais cru pour Chalteaufite (*The Mightiest Shield*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

Retour : [[game.jobs.machiniste.deblocage]] ; sujet : [[game.jobs.machiniste.carrefour]].
