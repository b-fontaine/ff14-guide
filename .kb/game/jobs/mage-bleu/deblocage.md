---
id: game.jobs.mage-bleu.deblocage
titre: Mage bleu — débloquer le job
type: fiche
resume: 'Mage bleu : quête « Escroc, mais pas trop », niveau 50, donnée par sentinelle incorruptible à Limsa Lominsa - L''Entrepont (X:10.0 Y:11.0) ; le job démarre au niveau 1 ; jouable en essai gratuit.'
tags:
- mage-bleu
- deblocage
publics:
- essai
- reprise
patch: '7.58'
maj: 2026-12-06
fiabilite: O
sources:
- sources/game/jobs-magiques.md#mage-bleu
- https://fr.finalfantasyxiv.com/jobguide/bluemage/
- https://ffxiv.consolegameswiki.com/wiki/Blue_Mage
- sources/game/jobs-magiques.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/68728
- https://v2.xivapi.com/api/sheet/ClassJob/36
- sources/game/complements.md#actions-offertes
liens:
- game.guides.essai-gratuit.carrefour
- game.jobs.mage-bleu.carrefour
- game.jobs.mage-bleu.quetes-de-job
---

Contexte : Le Mage bleu est un job restreint, sans classe de base ; il démarre au niveau 1. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **Escroc, mais pas trop** (*Out of the Blue*), id `68728` | `[O]` |
| Niveau requis | N'importe quelle classe ou job de combat niveau 50 (catégorie « Disciples of War or Magic », sans l'exclusion des jobs restreints) | `[O]` |
| PNJ | sentinelle incorruptible (*zealous Yellowjacket*) | `[O]` |
| Lieu | Limsa Lominsa - L'Entrepont X:10.0 Y:11.0 (Limsa Lominsa) | `[O]` |
| Quêtes préalables directes | L'ultime passe d'armes (*The Ultimate Weapon*), id `70058`, niveau 50, Raubahn Aldynn (*Raubahn*), Thanalan septentrional X:15.6 Y:17.0 | `[O]` |
| Action offerte | Tir d'eau (*Water Cannon*) | `[O]` |
| Niveau de départ du job | 1 (feuille ClassJob, `StartingLevel`) | `[O]` |
| Extension | A Realm Reborn (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Correction d'une erreur de lecture : l'ancienne note faisait de « sentinelle incorruptible » une condition (« être sentinelle incorruptible »). C'est le nom du PNJ donneur de la quête (*zealous Yellowjacket*), à Limsa Lominsa - L'Entrepont X:10.0 Y:11.0 (et non 9.9) `[O]`.
- *Out of the Blue* = « Escroc, mais pas trop » : équivalence confirmée par l'identifiant de quête `[O]`. Prérequis réel : la quête du scénario principal « L'ultime passe d'armes » (*The Ultimate Weapon*, niveau 50) `[O]`.
- Pour passer au Mage bleu, équiper l'arme « Rainmaker » `[R]` ; les quêtes de job sont données à Ul'dah, au Faubourg de Thal, par Martyn, Maudlin Latool Ja et P'yandih `[O]`.

## Quêtes de job et de rôle

Le tableau complet des quêtes de job (niveau, PNJ, lieu, action offerte) et les chaînes de quêtes de rôle sont dans [[game.jobs.mage-bleu.quetes-de-job]] `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.jobs.mage-bleu.carrefour]].
