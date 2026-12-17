---
id: game.jobs.samourai.deblocage
titre: Samouraï — comment le débloquer
type: pas-a-pas
resume: 'Samouraï : quête « La voie du samouraï », niveau 50, donnée par Uldien surexcité à Ul''dah - Faubourg de Nald (X:9.3 Y:9.1) ; le job démarre au niveau 50 ; jouable en essai gratuit.'
tags:
- samourai
- deblocage
- quete
- ul-dah
publics:
- essai
- reprise
- extension
patch: '7.58'
maj: 2026-12-06
fiabilite: O
perime_apres: 2027-02-19
sources:
- sources/game/jobs-melee-b.md#samourai
- https://ffxiv.consolegameswiki.com/wiki/Samurai
- sources/recherche/2026-12-06-rapport-deep-research.md
- sources/game/jobs-melee-b.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/68095
- https://v2.xivapi.com/api/sheet/ClassJob/34
- sources/game/complements.md#actions-offertes
liens:
- game.extensions.dawntrail.carrefour
- game.extensions.endwalker.carrefour
- game.extensions.shadowbringers.carrefour
- game.extensions.stormblood.carrefour
- game.guides.essai-gratuit.carrefour
- game.jobs.samourai.carrefour
---

Contexte : Le Samouraï est un job de mêlée introduit par *Stormblood*, sans classe de base. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **La voie du samouraï** (*The Way of the Samurai*), id `68095` | `[O]` |
| Niveau requis | N'importe quelle classe ou job de combat niveau 50 | `[O]` |
| PNJ | Uldien surexcité (*Ul'dahn citizen*) | `[O]` |
| Lieu | Ul'dah - Faubourg de Nald X:9.3 Y:9.1 (Ul'dah) | `[O]` |
| Quêtes préalables directes | aucun dans la feuille Quest | `[O]` |
| Niveau de départ du job | 50 (feuille ClassJob, `StartingLevel`) | `[O]` |
| Extension | Stormblood (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- La quête de déblocage n'a aucun prérequis dans XIVAPI : une éventuelle condition de scénario principal (« épopée requise ») n'est pas lisible dans la feuille Quest et reste `[?]`. Coordonnées : X:9.3 Y:9.1 (la source : X:9.2). Evercold (8.0, 2027-02-23) peut modifier prérequis et niveaux `[?]`.
- Condition de scénario principal : la feuille Quest ne liste aucune quête préalable pour ce job ; toute condition de scénario citée par le wiki reste `[R]`, non confirmée `[?]`.

## Quêtes de job

13 quêtes `[O]`, de 50 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 50 | La voie du samouraï (*The Way of the Samurai*) | Uldien surexcité (*Ul'dahn citizen*) | Ul'dah - Faubourg de Nald X:9.3 Y:9.1 | — |
| 50 | Maître Musosai (*Master Musosai*) | Musosai | Ul'dah - Faubourg de Thal X:9.5 Y:12.4 | — |
| 52 | La légende de Musosai : la crapule d'Ul'dah (*The Sands of Debt*) | Musosai | Ul'dah - Faubourg de Nald X:12.0 Y:9.6 | — |
| 54 | La légende de Musosai : l'assassin de Limsa Lominsa (*Blood on the Deck*) | Musosai | Limsa Lominsa - Le Tillac X:11.4 Y:10.9 | — |
| 56 | La légende de Musosai : l'escroc de Gridania (*A Fraudster in the Forest*) | Musosai | Nouvelle Gridania X:12.1 Y:13.2 | — |
| 58 | La légende de Musosai : le bourreau d'Ishgard (*Tears in the Snow*) | Musosai | Ishgard - L'Assise X:13.5 Y:12.5 | — |
| 60 | L'abominable Kogarashi (*The Face of True Evil*) | Momozigo | Ishgard - L'Assise X:13.5 Y:12.5 | Mokusô (*Meditate*) |
| 60 | La visite de la femme samouraï (*A Dignified Visitor*) | Momozigo | Ul'dah - Faubourg de Nald X:12.0 Y:9.6 | — |
| 63 | L'appel à l'aide du Sekiseigumi (*Trials of the Sekiseigumi*) | Momozigo | Ul'dah - Faubourg de Nald X:12.0 Y:9.6 | — |
| 65 | Règlement de compte au square Matsuba (*Matsuba Mayhem*) | Makoto | Kugane X:13.8 Y:8.1 | — |
| 68 | La traque d'Ugetsu (*The Hunt for Ugetsu*) | Makoto | Kugane X:13.8 Y:8.1 | — |
| 70 | L'affrontement de deux justices (*The Battle on Bekko*) | Makoto | Kugane X:13.8 Y:8.1 | Hissatsu : Guren (*Hissatsu: Guren*) |
| 80 | L'héritage de Musosai (*The Legend of Musosai*) | Makoto | Kugane X:13.8 Y:8.1 | — |

## Quêtes de rôle (DPS de mêlée)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Lue-Reeq, Cristarium X:10.9 Y:16.0 (id `68809`). Enchaînement : La flèche dorée (*No Greater Sport*) → Le combat de Renda-Rae (*Vengeance in Defeat*) → D'où je viens (*Freedom from Privilege*) → La chasseuse de légende (*The Hunter's Legacy*) → La quête d'Andreia (*Fellowship Restored*) → Le duo reformé (*Courage Born of Fear*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire de Limsa Lominsa (*Lominsan delegate*), Radz-at-Han X:7.7 Y:9.6 (id `69650`). Enchaînement : L'appel de la Noscea (*Storm Clouds Brewing*) → Scission sahuagine (*The Crushing Tide*) → Retrouvailles fraternelles (*Old Heroes Never Die*) → La souffrance d'une mère (*A Mother's Suffering*) → Le dernier gabier (*Out of the Shadows*) → Cap sur la paix (*To Calmer Seas*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Shashepya, Tuliyollal X:11.9 Y:15.0 (id `70366`). Enchaînement : Une chasseuse exceptionnelle (*The Hunter and the Hunted*) → Bataille navale (*A Sea of Blood*) → Les deux imposteurs (*Who's Who*) → Les fourberies de Samidare (*Cornered Prey*) → Kuiyki évolue ! (*Impostor Syndrome*) → Chasseuse à lunettes... chasseuse honnête (*A Hunter True*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.extensions.dawntrail.carrefour]] ; [[game.extensions.endwalker.carrefour]] ; [[game.extensions.shadowbringers.carrefour]] ; [[game.extensions.stormblood.carrefour]] ; [[game.jobs.samourai.carrefour]].
