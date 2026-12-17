---
id: game.jobs.sage.deblocage
titre: Sage — comment le débloquer
type: fiche
resume: 'Sage : quête « Le serment du sage », niveau 70, donnée par jeune fille au style nordique à Limsa Lominsa - L''Entrepont (X:9.4 Y:13.0) ; le job démarre au niveau 70 ; non jouable en essai gratuit.'
tags:
- sage
- déblocage
- quête
- endwalker
publics:
- extension
- reprise
- niveau-max
patch: '7.58'
maj: 2026-12-06
fiabilite: O
sources:
- sources/game/jobs-soigneurs.md#sage
- https://fr.finalfantasyxiv.com/jobguide/sage/
- https://ffxiv.consolegameswiki.com/wiki/Sage
- sources/ffxiv-base-de-connaissances.md#34-quetes-de-role-endwalker
- sources/game/jobs-soigneurs.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/69603
- https://v2.xivapi.com/api/sheet/ClassJob/40
- sources/game/complements.md#actions-offertes
liens:
- game.extensions.endwalker.carrefour
- game.guides.essai-gratuit.carrefour
- game.jobs.sage.carrefour
---

Contexte : Le Sage est un job de soigneur introduit par *Endwalker*, sans classe de base. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **Le serment du sage** (*Sage's Path*), id `69603` | `[O]` |
| Niveau requis | N'importe quelle classe ou job de combat niveau 70 | `[O]` |
| PNJ | jeune fille au style nordique (*Sharlayan maiden*) | `[O]` |
| Lieu | Limsa Lominsa - L'Entrepont X:9.4 Y:13.0 (Limsa Lominsa) | `[O]` |
| Quêtes préalables directes | aucun dans la feuille Quest | `[O]` |
| Niveau de départ du job | 70 (feuille ClassJob, `StartingLevel`) | `[O]` |
| Extension | Endwalker (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Non, absent de la liste des 18 jobs ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Coordonnées de la quête : X:9.4 Y:13.0 d'après les données (la source : X:9.4 Y:12.9, écart d'arrondi) `[O]`. Le PNJ s'appelle « jeune fille au style nordique » en français (*Sharlayan maiden*) `[O]`.
- La « quête de Panhaima listée à part dans le Guide des jobs » est en réalité la récompense en action de la dernière quête de job, au niveau 80 `[O]`.
- Condition de scénario principal : la feuille Quest ne liste aucune quête préalable pour ce job ; toute condition de scénario citée par le wiki reste `[R]`, non confirmée `[?]`.

## Quêtes de job

6 quêtes `[O]`, de 70 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 70 | Le serment du sage (*Sage's Path*) | jeune fille au style nordique (*Sharlayan maiden*) | Limsa Lominsa - L'Entrepont X:9.4 Y:13.0 | — |
| 70 | Principes de noologie (*Sage's Focus*) | Lalah Jinjahl | Noscea centrale X:20.9 Y:24.8 | — |
| 73 | Sur la piste du chicotin (*Sands of Despair*) | Lalah Jinjahl | Idyllée X:6.1 Y:5.8 | — |
| 75 | Le vrai visage du bon docteur (*A Poisoned Gift*) | Lalah Jinjahl | Idyllée X:6.1 Y:5.8 | — |
| 78 | Devoir et espoir (*Pledge of Hope*) | Lalah Jinjahl | Idyllée X:6.1 Y:5.8 | — |
| 80 | Existences éphémères et savoir éternel (*Life Ephemeral, Path Eternal*) | Lalah Jinjahl | Idyllée X:6.1 Y:5.8 | Panhaima |

## Quêtes de rôle (soigneur)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Giott, Cristarium X:10.7 Y:15.5 (id `68803`). Enchaînement : Giott l'invincible (*Traditions and Travails*) → Le pouvoir de Sophrosyne (*Affronts and Allies*) → Expérimentations thérapeutiques (*The Scientific Method*) → Magie ancestrale (*The Lost and the Found*) → Le secret des galeries naines (*Never to Return*) → Fière exilée (*The Soul of Temperance*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire d'Ala Mhigo (*Ala Mhigan delegate*), Radz-at-Han X:7.6 Y:9.6 (id `69644`). Enchaînement : Paix à deux vitesses (*Far from Free*) → Le spectre de l'Exécutrice (*The Butcher's Blade*) → Le héros sans arme (*A New Battleground*) → Ressouder les cœurs (*Laying the Past to Rest*) → Une piste mortuaire (*Trail of Skulls*) → Acceptation (*The Gift of Mercy*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Nyipine, Tuliyollal X:12.1 Y:15.0 (id `70360`). Enchaînement : Les fruits du scorpion (*In the Sting of Things*) → Le remède vénéneux (*Causing Problems on Purpose*) → Vivre avec le venin (*Living among the Deadly*) → Une cure de virulence (*Taste of a Toxin Paradise*) → L'empoisonneuse incomprise (*Downed by the River*) → Les deux faces du scorpion (*An Antidote for Anarchy*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

## Essai gratuit

Non jouable `[O]` : le job n'est pas dans la liste des 18 jobs de l'essai ([[game.guides.essai-gratuit.carrefour]]).

Voir aussi : [[game.extensions.endwalker.carrefour]] ; [[game.jobs.sage.carrefour]].
