---
id: game.jobs.pistosabreur.deblocage
titre: Pistosabreur — débloquer le job
type: fiche
resume: 'Pistosabreur : quête « Le dernier des pistosabreurs », niveau 60, donnée par soldat hardi des flèches divines à Nouvelle Gridania (X:11.6 Y:12.0) ; le job démarre au niveau 60 ; jouable en essai gratuit.'
tags:
- pistosabreur
- tank
- deblocage
publics:
- tous
patch: '7.58'
maj: 2026-12-06
fiabilite: O
sources:
- sources/game/jobs-tanks.md#pistosabreur
- https://ffxiv.consolegameswiki.com/wiki/Gunbreaker
- sources/recherche/2026-12-06-rapport-deep-research.md
- sources/game/jobs-tanks.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/68797
- https://v2.xivapi.com/api/sheet/ClassJob/37
- sources/game/complements.md#actions-offertes
liens:
- game.extensions.shadowbringers.carrefour
- game.guides.essai-gratuit.carrefour
- game.jobs.pistosabreur.carrefour
- game.jobs.pistosabreur.competences
---

Contexte : Le Pistosabreur est le job tank de *Shadowbringers* ; il n'a pas de classe de base. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **Le dernier des pistosabreurs** (*The Makings of a Gunbreaker*), id `68797` | `[O]` |
| Niveau requis | N'importe quelle classe ou job de combat niveau 60 | `[O]` |
| PNJ | soldat hardi des flèches divines (*Gods' Quiver bow*) | `[O]` |
| Lieu | Nouvelle Gridania X:11.6 Y:12.0 (Gridania) | `[O]` |
| Quêtes préalables directes | aucun dans la feuille Quest | `[O]` |
| Niveau de départ du job | 60 (feuille ClassJob, `StartingLevel`) | `[O]` |
| Extension | Shadowbringers (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Le niveau de départ 60, « déduit » dans l'ancienne note, est confirmé par ClassJob `[O]`. Le PNJ « Gods' Quiver Bow » est un nom d'objet interactif ; son nom français est *soldat hardi des flèches divines* `[O]`. Coordonnées : X:11.6 Y:12.0 (la source donnait X:11.5 Y:11.9, écart d'arrondi).
- Condition de scénario principal : la feuille Quest ne liste aucune quête préalable pour ce job ; toute condition de scénario citée par le wiki reste `[R]`, non confirmée `[?]`.

## Quêtes de job

7 quêtes `[O]`, de 60 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 60 | Le dernier des pistosabreurs (*The Makings of a Gunbreaker*) | soldat hardi des flèches divines (*Gods' Quiver bow*) | Nouvelle Gridania X:11.6 Y:12.0 | — |
| 60 | Une claveciniste menacée (*Hired Gunblades*) | Radovan | Forêt de l'est X:17.2 Y:22.0 | — |
| 63 | Une triste histoire de famille (*For Better or Worse*) | Radovan | Ul'dah - Faubourg de Nald X:11.6 Y:8.9 | — |
| 65 | L'escorte d'un pirate repenti (*Confessions of a Flaming Mongrel*) | Radovan | Limsa Lominsa - Le Tillac X:10.9 Y:11.2 | — |
| 68 | Le transfert d'un transfuge (*Of Defectors and Defenders*) | Radovan | Ishgard - L'Assise X:12.3 Y:11.4 | — |
| 70 | L'esprit des vrais pistosabreurs (*Steel against Steel*) | Sophie | Ishgard - L'Assise X:12.3 Y:11.4 | Consécution (*Continuation*) |
| 80 | À la poursuite d'un autre pistosabreur (*Gunblades of the Patriots*) | Radovan | Mor Dhona X:21.9 Y:8.3 | — |

## Quêtes de rôle (tank)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Granson, Cristarium X:10.5 Y:16.3 (id `68779`). Enchaînement : Le guerrier à la balafre (*The Man with Too Many Scars*) → Le jour où tout a basculé (*Shaped by Tragedy*) → La piste du collier (*Defined by Loss*) → Le guerrier et la princesse (*The Princess and Her Knight*) → Naissance d'un bourreau (*The Hardened Heart*) → Pardon et repentir (*To Have Loved and Lost*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire de Gridania (*Gridanian delegate*), Radz-at-Han X:7.7 Y:9.8 (id `69638`). Enchaînement : Les chaînes de la mort (*Shrouded in Peril*) → Angoisses galopantes (*To Give Voice*) → Les cornes de l'infortune (*A Gift Undone*) → Opération anticorruptions (*A Pact Proven*) → De la dévotion à la haine (*Hearts True*) → Des esprits et des hommes (*A Path Unveiled*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Loazenikwe, Tuliyollal X:13.0 Y:15.1 (id `70354`). Enchaînement : Narvals dans la neige (*The Narwhal Beckons*) → Le guerrier qui ne dort jamais (*Sleepless in Ishgard*) → Entre le sommeil et la mort (*Between Sleep and Death*) → Le philtre des nuits blanches (*Beacon in the Darkness*) → Les limites humaines (*Awakened, Not Stirred*) → Rêves éveillés (*Dreams of a New Day*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.extensions.shadowbringers.carrefour]] ; [[game.jobs.pistosabreur.carrefour]] ; [[game.jobs.pistosabreur.competences]].
