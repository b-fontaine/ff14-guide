---
id: game.jobs.pictomancien.deblocage
titre: Pictomancien — débloquer le job
type: fiche
resume: 'Pictomancien : quête « Entretien d''ébauche », niveau 80, donnée par mage embêté à Vieille Gridania (X:8.1 Y:10.3) ; le job démarre au niveau 80 ; non jouable en essai gratuit.'
tags:
- pictomancien
- deblocage
- dawntrail
publics:
- extension
- reprise
patch: '7.58'
maj: 2026-12-06
fiabilite: O
perime_apres: 2027-02-19
sources:
- sources/game/jobs-magiques.md#pictomancien
- https://fr.finalfantasyxiv.com/jobguide/pictomancer/
- https://ffxiv.consolegameswiki.com/wiki/Pictomancer
- sources/game/jobs-magiques.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/70390
- https://v2.xivapi.com/api/sheet/ClassJob/42
- sources/game/complements.md#actions-offertes
liens:
- game.guides.essai-gratuit.carrefour
- game.jobs.pictomancien.carrefour
---

Contexte : Le Pictomancien est un job de magie à distance de *Dawntrail* ; il n'a pas de classe de base. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **Entretien d'ébauche** (*The Joy of Pictomancy*), id `70390` | `[O]` |
| Niveau requis | N'importe quelle classe ou job de combat niveau 80 | `[O]` |
| PNJ | mage embêté (*cheerless Hearer*) | `[O]` |
| Lieu | Vieille Gridania X:8.1 Y:10.3 (Gridania) | `[O]` |
| Quêtes préalables directes | aucun dans la feuille Quest | `[O]` |
| Niveau de départ du job | 80 (feuille ClassJob, `StartingLevel`) | `[O]` |
| Extension | Dawntrail (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Non, absent de la liste des 18 jobs ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Le PNJ « Cheerless Hearer » s'appelle *mage embêté* en français ; coordonnées X:8.1 Y:10.3 (la source : X:8.0) `[O]`. Les quêtes de job, jusqu'au niveau 90, étaient « non vérifiées » : voir le tableau ci-dessous.
- Condition de scénario principal : la feuille Quest ne liste aucune quête préalable pour ce job ; toute condition de scénario citée par le wiki reste `[R]`, non confirmée `[?]`.

## Quêtes de job

6 quêtes `[O]`, de 80 à 90. Les noms français et anglais viennent des données ; aucune de ces quêtes n'offre d'action : le champ `ActionReward` est vide pour chacune dans les données du jeu (XIVAPI v2, 2026-12-06) `[O]`, les actions du job viennent du niveau. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu |
|---|---|---|---|
| 80 | Entretien d'ébauche (*The Joy of Pictomancy*) | mage embêté (*cheerless Hearer*) | Vieille Gridania X:8.1 Y:10.3 |
| 80 | Tapage nocturne (*Mind over Manor*) | Kupopo | Nouvelle Gridania X:12.3 Y:13.1 |
| 83 | Couleurs froides (*Perspectives in Pursuit*) | Kupopo | Vieille Gridania X:11.8 Y:4.5 |
| 85 | Peinture à l'eau (*The Crate Beyond*) | Kupopo | Hautes terres du Coerthas central X:25.8 Y:16.4 |
| 88 | Le mystère de la chambre mortuaire (*Beruru's Clues*) | Kupopo | Kugane X:13.4 Y:9.7 |
| 90 | L'œuvre de la maturité (*Somewhere Only She Knows*) | Kupopo | Ul'dah - Faubourg de Nald X:8.2 Y:12.2 |

## Quêtes de rôle (DPS magique à distance)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Cerigg, Cristarium X:11.2 Y:15.3 (id `69159`). Enchaînement : Le trou noir du grand pécheur (*Hollow Pursuits*) → Une voix venue du vide (*A Voice from the Void*) → L'éclosion des souvenirs (*Echoes of the Past*) → Une cupidité bien généreuse (*Nyelbert's Lament*) → La valeur n'attend pas le nombre de monstres lapidés (*Taynor's Training Day*) → Un siècle de larmes (*A Tearful Reunion*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire d'Ishgard (*Ishgardian delegate*), Radz-at-Han X:7.9 Y:9.4 (id `69662`). Enchaînement : Ishgard en proie aux tourments (*Our Aching Souls*) → Ni pardon, ni salut (*No Forgiveness, No Deliverance*) → Vengeresse justice (*Only Justice, Only Vengeance*) → Une pieuse résolution (*Wills Unending, Faith Unbending*) → Sous l'égide de Halone (*O Mighty Fury, Guide Us to Victory*) → La voie du renouveau (*Ever March Heavensward*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Tsuuhe, Tuliyollal X:12.8 Y:14.9 (id `70378`). Enchaînement : Un pouvoir insoupçonné (*Power Forgotten*) → Le nouveau justicier au grand cœur (*A Brand of Justice*) → Enquête de popularité (*The Seeds of Popularity*) → Les gens l'appellent l'idole des jeunes (*Floundering Fame*) → Fausses promesses et imposture (*Behind the Helm*) → Le château de cartes s'effondre (*Heroes and Pretenders*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

## Essai gratuit

Non jouable `[O]` : le job n'est pas dans la liste des 18 jobs de l'essai ([[game.guides.essai-gratuit.carrefour]]).

Voir aussi : [[game.jobs.pictomancien.carrefour]].
