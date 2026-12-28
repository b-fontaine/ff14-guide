---
id: game.jobs.chevalier-noir.traits-par-niveau
titre: "Chevalier noir — traits par niveau"
type: reference
resume: "Les 15 traits du Chevalier noir triés par niveau, avec ce que chacun change et la valeur des actions touchées aux paliers 50, 60, 70, 80 et 90."
tags: [chevalier-noir, traits, niveaux, paliers, synchronisation]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/traits-xivapi.md#chevalier-noir
  - sources/game/actions-xivapi/chevalier-noir.csv
  - sources/game/actions-xivapi/role-tank.csv
liens: [game.jobs.chevalier-noir.carrefour, game.jobs.chevalier-noir.competences]
---
Un trait est un effet passif appris à un niveau donné : avant ce niveau, l'action qu'il améliore garde sa valeur d'origine. Cette note liste les traits du Chevalier noir, textes officiels lus dans les données du jeu le 2026-12-28 `[O]`. Les actions sont dans [[game.jobs.chevalier-noir.competences]] ; retour au sommaire : [[game.jobs.chevalier-noir.carrefour]].

| Niv. | Trait (nom FR) | *Nom EN* | Ce que le trait change |
|---|---|---|---|
| 1 | Maîtrise du protecteur | *Tank Mastery* | Réduit de 20 % les dégâts subis ; bonus aux PV maximums selon la vitalité et aux dégâts infligés selon la force. |
| 62 | Sang noir | *Blackblood* | Permet à votre Jauge de sang de se remplir lorsque vous utilisez certaines actions avec succès. |
| 66 | Sang noir II | *Enhanced Blackblood* | Permet à votre Jauge de sang de se remplir lorsque vous utilisez une technique d'arme ou un sort avec succès sous l'effet Arme de sang. |
| 68 | Maîtrise d'Arme de sang | *Blood Weapon Mastery* | Remplace Arme de sang par Delirium de sang. |
| 74 | Maîtrise de Ténèbres intérieures | *Darkside Mastery* | Remplace Déluge de ténèbres par Déluge d'ombre, et Tranchant de ténèbres par Tranchant d'ombre. |
| 84 | Détérioration améliorée | *Enhanced Unmend* | Réduit de 5 s le temps de recharge de Foulée ténébreuse lorsque vous utilisez Détérioration sur la plupart des ennemis. |
| 84 | Actions améliorées | *Melee Mastery* | Nouvelles puissances : Taillade violente 180 ; Frappe siphon 120 ; Dévoreur d'âme 140. |
| 88 | Ombre vivante améliorée | *Enhanced Living Shadow* | Augmente la puissance des attaques de votre estime à 420. |
| 90 | Ombre vivante améliorée II | *Enhanced Living Shadow II* | L'estime utilise Porteur d'ombre (puissance 570, réduite de 25 % au-delà du premier ennemi) à la place de Déluge d'ombre. |
| 92 | Maîtrise de Mur d'ombre | *Shadow Wall Mastery* | Remplace Mur d'ombre par Vigile ténébreux. |
| 94 | Rempart amélioré | *Enhanced Rampart* | Ajoute un effet additionnel qui augmente de 15 % les effets curatifs sur vous à Rempart. (trait de rôle tank) |
| 94 | Actions améliorées II | *Melee Mastery II* | Nouvelles puissances : Taillade violente 300 ; Frappe siphon 240 ; Dévoreur d'âme 260 ; Noirceur insoumise 120 ; Tranchage-habillage 540 ; Marée de sang 600 ; Quietus 240. |
| 96 | Delirium de sang amélioré | *Enhanced Delirium* | Remplace Marée de sang par Delirium écarlate et Quietus par Empalement sanglant. Condition : Delirium de sang. |
| 98 | Rétorsion améliorée | *Enhanced Reprisal* | Allonge à 15 s la durée de Rétorsion. (trait de rôle tank) |
| 100 | Ombre vivante améliorée III | *Enhanced Living Shadow III* | Ombre vivante octroie Sillon de morgue préparé (30 s) ; l'estime utilise Sillon de morgue (puissance 620) à la place de Tranchage-habillage. |

## Ce que cela change aux paliers 50, 60, 70, 80, 90

Dans un contenu ramené à un palier, seuls comptent les traits appris à ce niveau ou avant `[M]` (règle de la synchronisation de niveau, non relue dans une source officielle). Les valeurs ci-dessous viennent du texte des traits et de la table Action `[O]` ; « valeur d'avant non donnée par le jeu » veut dire que ni l'un ni l'autre ne l'écrit.

- Ombre vivante (*Living Shadow*), puissance des attaques de l'estime : avant le niveau 88 : valeur d'avant non donnée par le jeu ; à partir du niveau 88 : 420 (paliers 50, 60, 70, 80 : valeur d'avant ; palier 90 : 420).
- Rétorsion (*Reprisal*), durée : avant le niveau 98 : valeur d'avant non donnée par le jeu ; à partir du niveau 98 : 15 s (aux cinq paliers : valeur d'avant).
- Rempart (*Rampart*) : le bonus de 15 % aux soins reçus n'existe qu'à partir du niveau 94 (trait de rôle), donc à aucun des cinq paliers.
- Puissances fixées par les traits (niveau 84 puis niveau 94) : Taillade violente 180 → 300 ; Frappe siphon 120 → 240 ; Dévoreur d'âme 140 → 260. Avant le niveau 84 : valeur d'avant non donnée par le jeu. (paliers 50, 60, 70, 80 : valeur d'avant ; palier 90 : valeur du niveau 84.)
- Puissances citées seulement par le trait du niveau 94 (Noirceur insoumise, Tranchage-habillage, Marée de sang, Quietus) : valeur d'avant non donnée par le jeu ; aux cinq paliers, c'est la valeur d'avant qui s'applique.
- Les traits qui remplacent une action ou ajoutent un effet (« Remplace… », « Permet de… ») s'appliquent tels quels à partir de leur niveau : voir le tableau.
