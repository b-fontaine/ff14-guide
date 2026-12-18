---
id: game.jobs.rodeur-vipere.deblocage
titre: Rôdeur vipère — comment le débloquer
type: pas-a-pas
resume: 'Rôdeur vipère : quête « Une vipère rôde », niveau 80, donnée par couturier embarrassé à Ul''dah - Faubourg de Nald (X:9.4 Y:9.3) ; le job démarre au niveau 80 ; non jouable en essai gratuit.'
tags:
- rodeur-vipere
- deblocage
- quete
- ul-dah
- dawntrail
publics:
- reprise
- extension
patch: '7.58'
maj: 2026-12-06
fiabilite: O
perime_apres: 2027-02-19
sources:
- sources/game/jobs-melee-b.md#rodeur-vipere
- sources/recherche/2026-12-06-rapport-deep-research.md#A06
- https://ffxiv.consolegameswiki.com/wiki/Viper
- sources/game/jobs-melee-b.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/70384
- https://v2.xivapi.com/api/sheet/ClassJob/41
- sources/game/complements.md#actions-offertes
liens:
- game.extensions.dawntrail.carrefour
- game.guides.essai-gratuit.carrefour
- game.jobs.rodeur-vipere.carrefour
- game.jobs.samourai.deblocage
---

Contexte : Le Rôdeur vipère est un job de mêlée introduit par *Dawntrail*, sans classe de base. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **Une vipère rôde** (*Enter the Viper*), id `70384` | `[O]` |
| Niveau requis | N'importe quelle classe ou job de combat niveau 80 | `[O]` |
| PNJ | couturier embarrassé (*worried weaver*) | `[O]` |
| Lieu | Ul'dah - Faubourg de Nald X:9.4 Y:9.3 (Ul'dah) | `[O]` |
| Quêtes préalables directes | aucun dans la feuille Quest | `[O]` |
| Niveau de départ du job | 80 (feuille ClassJob, `StartingLevel`) | `[O]` |
| Extension | Dawntrail (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Non, absent de la liste des 18 jobs ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Coordonnées : X:9.4 Y:9.3 d'après les données (la source : X:9.3 Y:9.2). Le PNJ s'appelle « couturier embarrassé » (*worried weaver*). Épopée requise : non lisible dans XIVAPI `[?]`.
- La liste de la source (six quêtes de 80 à 90) est confirmée `[O]`. Evercold (8.0, 2027-02-23) peut modifier niveaux et prérequis `[?]`.
- Condition de scénario principal : la feuille Quest ne liste aucune quête préalable pour ce job ; toute condition de scénario citée par le wiki reste `[R]`, non confirmée `[?]`.

## Quêtes de job

6 quêtes `[O]`, de 80 à 90. Les noms français et anglais viennent des données ; aucune de ces quêtes n'offre d'action : le champ `ActionReward` est vide pour chacune dans les données du jeu (XIVAPI v2, 2026-12-06) `[O]`, les actions du job viennent du niveau. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu |
|---|---|---|---|
| 80 | Une vipère rôde (*Enter the Viper*) | couturier embarrassé (*worried weaver*) | Ul'dah - Faubourg de Nald X:9.4 Y:9.3 |
| 80 | Le devoir des rôdeurs vipère (*Fangs of the Viper*) | Keshkwa | Ul'dah - Faubourg de Thal X:13.0 Y:12.2 |
| 83 | Des traqueurs sachant traquer (*Viper in the Vidraal's Shadow*) | Keshkwa | Ul'dah - Faubourg de Nald X:8.2 Y:11.5 |
| 85 | De mal en pis (*Vipers on the Hunt*) | Keshkwa | Forêt du sud X:25.6 Y:20.1 |
| 88 | Un plan qui sent l'entourloupe (*Into the Viper Pit*) | Keshkwa | Forêt du sud X:25.6 Y:20.1 |
| 90 | Le fléau des Tural vidraal (*Vengeance of the Viper*) | Keshkwa | Forêt du sud X:25.6 Y:20.1 |

## Quêtes de rôle (DPS de mêlée)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Lue-Reeq, Cristarium X:10.9 Y:16.0 (id `68809`). Enchaînement : La flèche dorée (*No Greater Sport*) → Le combat de Renda-Rae (*Vengeance in Defeat*) → D'où je viens (*Freedom from Privilege*) → La chasseuse de légende (*The Hunter's Legacy*) → La quête d'Andreia (*Fellowship Restored*) → Le duo reformé (*Courage Born of Fear*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire de Limsa Lominsa (*Lominsan delegate*), Radz-at-Han X:7.7 Y:9.6 (id `69650`). Enchaînement : L'appel de la Noscea (*Storm Clouds Brewing*) → Scission sahuagine (*The Crushing Tide*) → Retrouvailles fraternelles (*Old Heroes Never Die*) → La souffrance d'une mère (*A Mother's Suffering*) → Le dernier gabier (*Out of the Shadows*) → Cap sur la paix (*To Calmer Seas*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Shashepya, Tuliyollal X:11.9 Y:15.0 (id `70366`). Enchaînement : Une chasseuse exceptionnelle (*The Hunter and the Hunted*) → Bataille navale (*A Sea of Blood*) → Les deux imposteurs (*Who's Who*) → Les fourberies de Samidare (*Cornered Prey*) → Kuiyki évolue ! (*Impostor Syndrome*) → Chasseuse à lunettes... chasseuse honnête (*A Hunter True*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

## Essai gratuit

Non jouable `[O]` : le job n'est pas dans la liste des 18 jobs de l'essai ([[game.guides.essai-gratuit.carrefour]]).

Voir aussi : [[game.extensions.dawntrail.carrefour]] ; [[game.jobs.rodeur-vipere.carrefour]] ; [[game.jobs.samourai.deblocage]].
