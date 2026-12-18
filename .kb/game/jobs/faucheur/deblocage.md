---
id: game.jobs.faucheur.deblocage
titre: Faucheur — comment le débloquer
type: pas-a-pas
resume: 'Faucheur : quête « La Faucheuse », niveau 70, donnée par serviteur inquiet à Ul''dah - Faubourg de Nald (X:12.9 Y:8.6) ; le job démarre au niveau 70 ; non jouable en essai gratuit.'
tags:
- faucheur
- deblocage
- quete
- ul-dah
- endwalker
publics:
- reprise
- extension
patch: '7.58'
maj: 2026-12-06
fiabilite: O
perime_apres: 2027-02-19
sources:
- sources/game/jobs-melee-b.md#faucheur
- https://ffxiv.consolegameswiki.com/wiki/Reaper
- sources/ffxiv-base-de-connaissances.md
- sources/game/jobs-melee-b.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/69609
- https://v2.xivapi.com/api/sheet/ClassJob/39
- sources/game/complements.md#actions-offertes
liens:
- game.extensions.dawntrail.carrefour
- game.extensions.endwalker.carrefour
- game.guides.essai-gratuit.carrefour
- game.jobs.faucheur.carrefour
- game.jobs.samourai.deblocage
---

Contexte : Le Faucheur est un job de mêlée introduit par *Endwalker*, sans classe de base. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **La Faucheuse** (*The Killer Instinct*), id `69609` | `[O]` |
| Niveau requis | N'importe quelle classe ou job de combat niveau 70 | `[O]` |
| PNJ | serviteur inquiet (*flustered attendant*) | `[O]` |
| Lieu | Ul'dah - Faubourg de Nald X:12.9 Y:8.6 (Ul'dah) | `[O]` |
| Quêtes préalables directes | aucun dans la feuille Quest | `[O]` |
| Niveau de départ du job | 70 (feuille ClassJob, `StartingLevel`) | `[O]` |
| Extension | Endwalker (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Non, absent de la liste des 18 jobs ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Divergence tranchée sur les coordonnées : X:12.9 Y:8.6 d'après les données ; la source donnait X:12.8 Y:8.6 et la base de connaissances X:13 Y:9 `[O]`. Le PNJ s'appelle « serviteur inquiet » (*flustered attendant*). Épopée requise : non lisible dans XIVAPI `[?]`. Evercold (8.0, 2027-02-23) peut modifier niveaux et prérequis `[?]`.
- Condition de scénario principal : la feuille Quest ne liste aucune quête préalable pour ce job ; toute condition de scénario citée par le wiki reste `[R]`, non confirmée `[?]`.

## Quêtes de job

6 quêtes `[O]`, de 70 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 70 | La Faucheuse (*The Killer Instinct*) | serviteur inquiet (*flustered attendant*) | Ul'dah - Faubourg de Nald X:12.9 Y:8.6 | — |
| 70 | La vraie puissance de la faux (*The Harvest Begins*) | Drusilla | Repaire des Lémures X:6.1 Y:6.0 | — |
| 73 | Tête-à-tête aux chandelles (*On the Hunt*) | Drusilla | Repaire des Lémures X:6.1 Y:6.1 | — |
| 75 | Dur, dur pour les Lémures (*Dark Days*) | Drusilla | Repaire des Lémures X:6.1 Y:6.1 | — |
| 78 | Une histoire de famille (*Thicker than Blood*) | Drusilla | Repaire des Lémures X:6.1 Y:6.1 | — |
| 80 | La voie du néant (*The Killing Art*) | Hermin | Repaire des Lémures X:6.2 Y:6.1 | Linceul du lémure (*Enshroud*) |

## Quêtes de rôle (DPS de mêlée)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Lue-Reeq, Cristarium X:10.9 Y:16.0 (id `68809`). Enchaînement : La flèche dorée (*No Greater Sport*) → Le combat de Renda-Rae (*Vengeance in Defeat*) → D'où je viens (*Freedom from Privilege*) → La chasseuse de légende (*The Hunter's Legacy*) → La quête d'Andreia (*Fellowship Restored*) → Le duo reformé (*Courage Born of Fear*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire de Limsa Lominsa (*Lominsan delegate*), Radz-at-Han X:7.7 Y:9.6 (id `69650`). Enchaînement : L'appel de la Noscea (*Storm Clouds Brewing*) → Scission sahuagine (*The Crushing Tide*) → Retrouvailles fraternelles (*Old Heroes Never Die*) → La souffrance d'une mère (*A Mother's Suffering*) → Le dernier gabier (*Out of the Shadows*) → Cap sur la paix (*To Calmer Seas*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Shashepya, Tuliyollal X:11.9 Y:15.0 (id `70366`). Enchaînement : Une chasseuse exceptionnelle (*The Hunter and the Hunted*) → Bataille navale (*A Sea of Blood*) → Les deux imposteurs (*Who's Who*) → Les fourberies de Samidare (*Cornered Prey*) → Kuiyki évolue ! (*Impostor Syndrome*) → Chasseuse à lunettes... chasseuse honnête (*A Hunter True*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

## Essai gratuit

Non jouable `[O]` : le job n'est pas dans la liste des 18 jobs de l'essai ([[game.guides.essai-gratuit.carrefour]]).

Voir aussi : [[game.extensions.dawntrail.carrefour]] ; [[game.extensions.endwalker.carrefour]] ; [[game.jobs.faucheur.carrefour]] ; [[game.jobs.samourai.deblocage]].
