---
id: game.jobs.invocateur.quetes-de-job
titre: Invocateur — quêtes de job et de rôle
type: fiche
resume: Tableau des quêtes de job du Invocateur avec niveau, PNJ, lieu et action offerte, puis les chaînes de quêtes de rôle.
tags:
- invocateur
- quetes-de-job
- quetes-de-role
publics:
- tous
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources:
- sources/game/jobs-magiques.md#invocateur
- https://fr.finalfantasyxiv.com/jobguide/summoner/
- sources/game/jobs-magiques.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66627
- https://v2.xivapi.com/api/sheet/ClassJob/27
- https://v2.xivapi.com/api/sheet/Quest/65987
- https://v2.xivapi.com/api/sheet/Quest/65988
- sources/game/complements.md#actions-offertes
liens:
- game.jobs.invocateur.carrefour
- game.jobs.invocateur.deblocage
---
Contexte : quêtes de job (et de rôle) du Invocateur, déplacées hors de [[game.jobs.invocateur.deblocage]] pour garder cette note courte. Données du jeu relues dans XIVAPI v2 le 2026-12-06 `[O]`.

## Quêtes de job

18 quêtes `[O]`, de 30 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 30 | Le baptême du feu (*Austerities of Flame*) | Thubyrgeim | Limsa Lominsa - L'Entrepont X:4.7 Y:11.5 | Invocation Ifrit (*Summon Ifrit*) |
| 35 | L'appel de la terre (*Austerities of Earth*) | Y'mhitra | Vieille Gridania X:10.9 Y:6.3 | Invocation Titan (*Summon Titan*) |
| 40 | À la poursuite d'une ombre (*Shadowing the Summoner*) | Y'mhitra | Vieille Gridania X:10.9 Y:6.3 | Brasier de peine (*Painflare*) |
| 45 | Vestiges de la mode allagoise (*Allagan Attire*) | Y'mhitra | Vieille Gridania X:10.9 Y:6.3 | — |
| 45 | Libre comme le vent (*Austerities of Wind*) | Y'mhitra | Vieille Gridania X:10.9 Y:6.3 | Invocation Garuda (*Summon Garuda*) |
| 50 | La fin ne justifie pas toujours les moyens (*Primal Burdens*) | Y'mhitra | Vieille Gridania X:10.9 Y:6.3 | — |
| 50 | Un pouvoir fulgurant ? (*A Fitting Tomestone*) | Y'mhitra | Vieille Gridania X:10.9 Y:6.3 | — |
| 52 | Le retour d'une ombre (*A Matter of Fact*) | Y'mhitra | Vieille Gridania X:10.9 Y:6.3 | Siphon d'énergie (*Energy Siphon*) |
| 54 | Les leçons de l'Histoire (*A Miner Negotiation*) | Dancing Wolf | Ul'dah - Faubourg de Nald X:8.7 Y:9.3 | Méga Ruine (*Ruin III*) |
| 56 | Invocateur de marionnettes (*Mad, Bad, and Ebon-clad*) | Dancing Wolf | Ul'dah - Faubourg de Nald X:8.7 Y:9.3 | — |
| 58 | Une transe ancestrale (*I Could Have Tranced All Night*) | Dancing Wolf | Ul'dah - Faubourg de Nald X:8.7 Y:9.3 | Transe-Bahamut (*Dreadwyrm Trance*) |
| 60 | Du brasier naît la paix (*A Flare for the Dramatic*) | Dancing Wolf | Ul'dah - Faubourg de Nald X:8.7 Y:9.3 | Flux astral (*Astral Flow*) |
| 60 | Un livre pour le moins savant (*A Book with Bite*) | Y'mhitra | Vieille Gridania X:10.9 Y:6.3 | — |
| 63 | Duels d'invocateurs (*Performing for Prin*) | Y'mhitra | Vieille Gridania X:10.9 Y:6.3 | — |
| 65 | Une menace invisible (*An Egi-stential Crisis*) | Y'mhitra | Vieille Gridania X:10.9 Y:6.3 | — |
| 68 | En quête de savoirs perdus (*Off the Record*) | Y'mhitra | Vieille Gridania X:10.9 Y:6.3 | — |
| 70 | L'invocateur invoqué (*An Art for the Living*) | Y'mhitra | Vieille Gridania X:10.9 Y:6.3 | Invocation Bahamut (*Summon Bahamut*) |
| 80 | La dubitation d'un invocateur (*To Be Second Best*) | Y'mhitra | Vieille Gridania X:10.9 Y:6.3 | — |

La quête d'arme de reliques de ce job (Restauration de l'Œilvert / *A Relic Reborn (The Veil of Wiyu)*, niveau 50, Gerolt) appartient aux reliques et n'est pas détaillée ici.

## Quêtes de rôle (DPS magique à distance)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Cerigg, Cristarium X:11.2 Y:15.3 (id `69159`). Enchaînement : Le trou noir du grand pécheur (*Hollow Pursuits*) → Une voix venue du vide (*A Voice from the Void*) → L'éclosion des souvenirs (*Echoes of the Past*) → Une cupidité bien généreuse (*Nyelbert's Lament*) → La valeur n'attend pas le nombre de monstres lapidés (*Taynor's Training Day*) → Un siècle de larmes (*A Tearful Reunion*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire d'Ishgard (*Ishgardian delegate*), Radz-at-Han X:7.9 Y:9.4 (id `69662`). Enchaînement : Ishgard en proie aux tourments (*Our Aching Souls*) → Ni pardon, ni salut (*No Forgiveness, No Deliverance*) → Vengeresse justice (*Only Justice, Only Vengeance*) → Une pieuse résolution (*Wills Unending, Faith Unbending*) → Sous l'égide de Halone (*O Mighty Fury, Guide Us to Victory*) → La voie du renouveau (*Ever March Heavensward*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Tsuuhe, Tuliyollal X:12.8 Y:14.9 (id `70378`). Enchaînement : Un pouvoir insoupçonné (*Power Forgotten*) → Le nouveau justicier au grand cœur (*A Brand of Justice*) → Enquête de popularité (*The Seeds of Popularity*) → Les gens l'appellent l'idole des jeunes (*Floundering Fame*) → Fausses promesses et imposture (*Behind the Helm*) → Le château de cartes s'effondre (*Heroes and Pretenders*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

Retour : [[game.jobs.invocateur.deblocage]] ; sujet : [[game.jobs.invocateur.carrefour]].
