---
id: game.roles.soigneur.actions-de-role
titre: Soigneur — actions de rôle (liste complète)
type: reference
resume: 'Six actions de rôle : Sérénité, Guérison, Rêve lucide, Magie prompte, Stoïcisme, Secours.'
tags: [soigneur, actions de rôle]
publics: [tous]
patch: '7.58'
maj: 2026-12-29
fiabilite: R
perime_apres: 2027-02-19
sources: [sources/game/roles.md#soigneur, sources/game/actions-xivapi/role-soigneur.csv, sources/game/audit-guides-roles.md#roles]
liens: [game.roles.soigneur.carrefour, game.roles.dps-magique.actions-de-role]
---

Actions de rôle du soigneur `[O]` (Guide des jobs FR) :

| Nom FR | Nom EN | Niv. | Recharge | Usage |
|---|---|---|---|---|
| Sérénité | *Repose* | 8 | 2,5 s (incantation 2,5 s) | Endort un ennemi `[O]` |
| Guérison | *Esuna* | 10 | 2,5 s | Retire les altérations d'un allié `[R]` |
| Rêve lucide | *Lucid Dreaming* | 14 | 60 s | Restaure des PM dans le temps |
| Magie prompte | *Swiftcast* | 18 | 40 s (60 s avant le niv. 94) | Prochain sort instantané : idéal pour relever ou soigner en mouvement `[R]` |
| Stoïcisme | *Surecast* | 44 | 120 s | Les sorts ne peuvent plus être interrompus ni repoussés `[R]` |
| Secours | *Rescue* | 48 | 120 s | Ramène un allié vers soi `[R]` |

Sérénité et Guérison sont des sorts soumis à la recharge ordinaire des sorts (2,5 s) `[O]`. Magie prompte passe de 60 s à 40 s au niveau 94 par le trait « Magie prompte améliorée » (*Enhanced Swiftcast*) `[O]`. Noms, niveaux et recharges relus dans la feuille `Action` (lignes 16560, 7568, 7562, 7561, 7559, 7571) et `Trait` 644, le 2026-12-29.

Retour : [[game.roles.soigneur.carrefour]]. Comparer avec le DPS magique : [[game.roles.dps-magique.actions-de-role]].
