---
id: game.systemes.chasse.contrats-et-rangs
titre: "Contrats quotidiens et hebdomadaires, rangs B, A, S, SS"
type: fiche
resume: "Des contrats quotidiens (monstres ordinaires) et un contrat d'élite hebdomadaire (rang B) ; les rangs A, S et SS sont des chasses libres, sans contrat."
tags: ["chasse", "contrats", "rangs", "marques-elite", "hebdomadaire"]
publics: ["reprise", "extension", "niveau-max"]
patch: "7.58"
maj: 2026-12-29
fiabilite: R
perime_apres: 2027-02-19
sources:
  - sources/game/systemes-c.md#chasse
  - sources/game/audit-systemes.md
liens: ["game.systemes.chasse.deblocage", "game.systemes.chasse.trains-de-chasse", "game.systemes.chasse.monnaies-et-recompenses", "game.systemes.chasse.carrefour"]
---

La chasse a deux sources de récompenses : les contrats (à prendre sur un tableau) et les cibles d'élite (qui apparaissent d'elles-mêmes) `[R]`. Le contrat d'élite s'appelle « Contrat d'élite » (*Elite Mark Bill*) dans l'interface `[O]`.

## Les contrats
- Contrats quotidiens : 5 par niveau de difficulté (1 à 3), à tuer des monstres ordinaires de la zone ; remise à zéro à 15:00 UTC `[R]`.
- Contrat d'élite hebdomadaire : tuer une cible de rang B ; récompense 100 insignes de l'extension et 5 000 gils ; renouvelé le mardi à 08:00 UTC `[R]`.
- Les cibles diffèrent d'un joueur à l'autre `[R]`. Les contrats acceptés se retrouvent dans les objets clés `[R]`.
- Par jour, un joueur HW à DT gagne 15, 20 et 75 insignes pour les niveaux 1, 2 et 3 `[R]`.

## Les rangs
| Rang | Comment | Récompense (mémoquartz + insignes) |
|---|---|---|
| B | Marques de l'extension, tuées pour le contrat hebdomadaire | Aucune hors contrat `[R]` |
| A | Apparaissent seules toutes les 3,5 à 6 heures ; 1 par zone en ARR, 2 en HW et suivantes ; agressives | 40 insignes, 30 poétiques, 10 à 20 mathématiques selon l'extension `[R]` |
| S | Conditions spéciales à remplir (météo, heure, tuer d'autres monstres) ; à plusieurs | 100 insignes, 100 poétiques, plus mémoquartz `[R]` |
| SS | Après un S de ShB ou plus récent, des sbires peuvent apparaître aux 4 coins de la carte ; les tuer en 5 minutes | 400 insignes, 200 poétiques, plus mémoquartz `[R]` |

- Les cibles A et S portent un nom spécial et une couleur différente ; elles sont de niveau maximum de l'extension `[R]`.
- Les récompenses suivent l'inimitié du groupe, pas les dégâts : à plusieurs (8) c'est mieux `[R]`.
- Pour recevoir les mémoquartz autres que poétiques, il faut tuer la cible avec un job de niveau maximum `[R]`.

## Piège
- Les cibles A et S sont libres ; n'importe quel joueur peut les attaquer, c'est normal `[R]`.
- Pour ne pas gaspiller une heure : prendre les contrats du jour en une fois, avant d'aller dans les zones.

Voir aussi : [[game.systemes.chasse.deblocage]], [[game.systemes.chasse.trains-de-chasse]], [[game.systemes.chasse.monnaies-et-recompenses]], [[game.systemes.chasse.carrefour]].
