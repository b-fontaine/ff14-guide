---
id: game.jobs.danseur.deblocage
titre: Danseur — débloquer le job et quêtes
type: pas-a-pas
resume: 'Danseur : quête « Entrez dans la danse ! », niveau 60, donnée par Marin exalté à Limsa Lominsa - L''Entrepont (X:9.8 Y:12.1) ; le job démarre au niveau 60 ; jouable en essai gratuit.'
tags:
- danseur
- deblocage
- quetes
- limsa
publics:
- essai
- reprise
- tous
patch: '7.58'
maj: 2026-12-06
fiabilite: O
sources:
- sources/game/jobs-distance-physique.md#danseur
- https://ffxiv.consolegameswiki.com/wiki/Dancer
- sources/game/jobs-distance-physique.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/68785
- https://v2.xivapi.com/api/sheet/ClassJob/38
- sources/game/complements.md#actions-offertes
liens:
- game.guides.essai-gratuit.carrefour
- game.guides.reprise.carrefour
- game.roles.dps-distance-physique.carrefour
---

Contexte : Le Danseur est un job à distance physique de *Shadowbringers* ; il n'a pas de classe de base. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **Entrez dans la danse !** (*Shall We Dance*), id `68785` | `[O]` |
| Niveau requis | N'importe quelle classe ou job de combat niveau 60 | `[O]` |
| PNJ | Marin exalté (*eager Lominsan*) | `[O]` |
| Lieu | Limsa Lominsa - L'Entrepont X:9.8 Y:12.1 (Limsa Lominsa) | `[O]` |
| Quêtes préalables directes | aucun dans la feuille Quest | `[O]` |
| Niveau de départ du job | 60 (feuille ClassJob, `StartingLevel`) | `[O]` |
| Extension | Shadowbringers (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Le PNJ « Eager Lominsan » s'appelle *Marin exalté* en français ; coordonnées X:9.8 Y:12.1 (la source : X:9.8 Y:12.0) `[O]`.
- La quête de job « de Pas technique », dont le nom manquait, est *Quand l'élève dépasse le maître* (*Save the Last Dance for Me*), niveau 70 `[O]`.
- Condition de scénario principal : la feuille Quest ne liste aucune quête préalable pour ce job ; toute condition de scénario citée par le wiki reste `[R]`, non confirmée `[?]`.

## Quêtes de job

7 quêtes `[O]`, de 60 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 60 | Entrez dans la danse ! (*Shall We Dance*) | Marin exalté (*eager Lominsan*) | Limsa Lominsa - L'Entrepont X:9.8 Y:12.1 | — |
| 60 | Quand la danse a le premier rôle (*Gamboling for Gil*) | Nashmeira | Limsa Lominsa - L'Entrepont X:9.2 Y:15.2 | — |
| 63 | Soirée dansante au sultanat (*A Soirée in the Sultanate*) | Nashmeira | Noscea orientale X:31.1 Y:30.5 | — |
| 65 | Une danse contre l'angoisse (*Dances with Duskwights*) | Nashmeira | Ul'dah - Faubourg de Nald X:12.2 Y:8.9 | — |
| 68 | Une danse contre le froid (*High-steppin' in the Holy See*) | Nashmeira | Nouvelle Gridania X:10.1 Y:11.8 | — |
| 70 | Quand l'élève dépasse le maître (*Save the Last Dance for Me*) | Ranaa Mihgo | Nouvelle Gridania X:10.1 Y:11.8 | Pas technique (*Technical Step*) |
| 80 | Le successeur de Nashmeira (*Rising to the Occasion*) | Nashmeira | Limsa Lominsa - L'Entrepont X:9.2 Y:15.2 | — |

## Quêtes de rôle (DPS physique à distance)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Lue-Reeq, Cristarium X:10.9 Y:16.0 (id `68809`). Enchaînement : La flèche dorée (*No Greater Sport*) → Le combat de Renda-Rae (*Vengeance in Defeat*) → D'où je viens (*Freedom from Privilege*) → La chasseuse de légende (*The Hunter's Legacy*) → La quête d'Andreia (*Fellowship Restored*) → Le duo reformé (*Courage Born of Fear*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire de Doma (*Doman delegate*), Radz-at-Han X:7.7 Y:9.4 (id `69656`). Enchaînement : Le secret du peuple (*Seeds of Disquiet*) → L'avènement d'Izanami (*When the Kami Answer*) → Le retour de Yugiri (*Home No Longer*) → Une femme nommée Minato (*The Devoted Daughter*) → Âmes et reliques (*A Singular Gift*) → Des adieux domiens (*Laid to Rest*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Raholl Ja, Tuliyollal X:12.6 Y:15.1 (id `70372`). Enchaînement : Quand la caravane trépasse (*To Steal a Steelhog*) → Enquête à Porta Praetoria (*Bandits Abound*) → Pâture en filature (*Take Me to Your Leader*) → Opération séduction (*The Milk of Mamool Ja Kindness*) → Rendez-vous à l'aveugle (*Ally in the Alley*) → Mauvais cru pour Chalteaufite (*The Mightiest Shield*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.guides.reprise.carrefour]] ; [[game.roles.dps-distance-physique.carrefour]].
