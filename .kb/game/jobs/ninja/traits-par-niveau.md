---
id: game.jobs.ninja.traits-par-niveau
titre: "Ninja — traits par niveau"
type: reference
resume: "Les 21 traits du Ninja triés par niveau, avec ce que chacun change et la valeur des actions touchées aux paliers 50, 60, 70, 80 et 90."
tags: [ninja, traits, niveaux, paliers, synchronisation]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/traits-xivapi.md#ninja
  - sources/game/actions-xivapi/ninja.csv
  - sources/game/actions-xivapi/role-dps-melee.csv
liens: [game.jobs.ninja.carrefour, game.jobs.ninja.competences-1-50, game.jobs.ninja.competences-51-100]
---
Un trait est un effet passif appris à un niveau donné : avant ce niveau, l'action qu'il améliore garde sa valeur d'origine. Cette note liste les traits du Ninja, textes officiels lus dans les données du jeu le 2026-12-28 `[O]`. Les actions sont dans [[game.jobs.ninja.competences-1-50]] et [[game.jobs.ninja.competences-51-100]] ; retour au sommaire : [[game.jobs.ninja.carrefour]].

| Niv. | Trait (nom FR) | *Nom EN* | Ce que le trait change |
|---|---|---|---|
| 14 | Sur ses pattes | *All Fours* | Les dégâts reçus en tombant sont réduits. |
| 20 | Vive allure | *Fleet of Foot* | La vitesse de déplacement est augmentée. |
| 45 | Vitesse améliorée | *Increase Attack Speed* | Réduit de 15 % le délai des attaques automatiques et les temps de lancement et de recharge des techniques d'arme et des sorts. |
| 56 | Maîtrise d'Assassinement | *Adept Assassination* | Remplace Assassinement par Rêve dans un rêve. |
| 62 | Shûkihô | *Shukiho* | Permet à votre Jauge de Ninki de se remplir de 5 lorsque vous utilisez une technique d'arme ou un combo avec succès. |
| 64 | Shukuchi amélioré | *Enhanced Shukuchi* | Réinitialise le temps de recharge de Shukuchi lorsque vous utilisez Katon, Raiton ou Hyôton sur la plupart des ennemis. |
| 66 | Maîtrise de Rapine | *Mug Mastery* | Remplace Rapine par Dokumori. |
| 74 | Shukuchi amélioré II | *Enhanced Shukuchi II* | Permet de cumuler plusieurs charges pour Shukuchi. Maximum de charges : 2 |
| 74 | Actions améliorées | *Melee Mastery* | Nouvelles puissances : Tourbillon tailladant 120 ; Lame éolienne 140 ; Perce-armure 140. |
| 76 | Kassatsu amélioré | *Enhanced Kassatsu* | Sous l'effet de Kassatsu, remplace Katon par Gôka Mekkyaku, et Hyôton par Hyôshô Ranryû. |
| 78 | Shûkihô II | *Shukiho II* | Permet à votre Jauge de Ninki de se remplir de 10 lorsque vous réussissez un combo avec Lame éolienne et Perce-armure. |
| 84 | Shûkihô III | *Shukiho III* | Permet à votre Jauge de Ninki de se remplir de 15 lorsque vous réussissez un combo avec Lame éolienne et Perce-armure. |
| 84 | Actions améliorées II | *Melee Mastery II* | Nouvelles puissances : Lame tournoyante 220 ; Tourbillon tailladant 160 ; Dagues de jet 200. |
| 88 | Meisui amélioré | *Enhanced Meisui* | Permet à Meisui de vous octroyer un effet lors de son utilisation. Meisui : augmente à 500 la puissance du prochain Bhavacakra. Durée : 30 s |
| 90 | Raiton amélioré | *Enhanced Raiton* | Permet de recevoir un degré de Technique de Raijû préparée (maximum 3) lorsque vous utilisez Raiton. Durée : 30 s Cet effet disparaît si une technique d'arme de corps-à-corps est utilisée. |
| 92 | Maîtrise d'Attaque sournoise | *Trick Attack Mastery* | Remplace Attaque sournoise par Kunai explosifs. |
| 94 | Second souffle amélioré | *Enhanced Second Wind* | Augmente la puissance de Second souffle à 800. (trait de rôle DPS de mêlée) |
| 94 | Actions améliorées III | *Melee Mastery III* | Nouvelles puissances : Lame tournoyante 300 ; Tourbillon tailladant 240 ; Lame éolienne 220 ; Fûma Shuriken 500 ; Raiton 740 ; Suiton 580 ; Perce-armure 240 ; Bhavacakra 400 ; Bhavacakra avec Meisui 550 ; Griffe de Raijû 700 ; Croc de Raijû 700. |
| 96 | Dokumori amélioré | *Enhanced Dokumori* | Permet de recevoir Technique interdite lorsque vous utilisez Dokumori. Durée : 30 s |
| 98 | Restreinte améliorée | *Enhanced Feint* | Allonge à 15 s la durée de Restreinte. (trait de rôle DPS de mêlée) |
| 100 | Ten Chi Jin amélioré | *Enhanced Ten Chi Jin* | Permet de recevoir Tenri Jindô préparé lorsque vous utilisez Ten Chi Jin. Durée : 30 s Remplace Ten Chi Jin par Tenri Jindô pendant la durée de l'effet. |

## Ce que cela change aux paliers 50, 60, 70, 80, 90

Dans un contenu ramené à un palier, seuls comptent les traits appris à ce niveau ou avant `[M]` (règle de la synchronisation de niveau, non relue dans une source officielle). Les valeurs ci-dessous viennent du texte des traits et de la table Action `[O]` ; « valeur d'avant non donnée par le jeu » veut dire que ni l'un ni l'autre ne l'écrit.

- Shukuchi, charges : avant le niveau 74 : 1 ; à partir du niveau 74 : 2 (paliers 50, 60, 70 : 1 ; paliers 80, 90 : 2).
- Ninki gagné par un combo de Lame éolienne (*Aeolian Edge*) ou de Perce-armure (*Armor Crush*) : avant le niveau 78 : valeur d'avant non donnée par le jeu ; à partir du niveau 78 : 10 ; à partir du niveau 84 : 15 (paliers 50, 60, 70 : valeur d'avant ; palier 80 : 10 ; palier 90 : 15).
- Bhavacakra sous l'effet Meisui, puissance : avant le niveau 88 : valeur d'avant non donnée par le jeu ; à partir du niveau 88 : 500 ; à partir du niveau 94 : 550 (paliers 50, 60, 70, 80 : valeur d'avant ; palier 90 : 500).
- Second souffle (*Second Wind*), puissance : avant le niveau 94 : valeur d'avant non donnée par le jeu ; à partir du niveau 94 : 800 (aux cinq paliers : valeur d'avant).
- Restreinte (*Feint*), durée : avant le niveau 98 : valeur d'avant non donnée par le jeu ; à partir du niveau 98 : 15 s (aux cinq paliers : valeur d'avant).
- Puissances fixées par les traits (niveau 74 puis niveau 84 puis niveau 94) : Tourbillon tailladant 120 → 160 → 240. Avant le niveau 74 : valeur d'avant non donnée par le jeu. (paliers 50, 60, 70 : valeur d'avant ; palier 80 : valeur du niveau 74 ; palier 90 : valeur du niveau 84.)
- Puissances fixées par les traits (niveau 74 puis niveau 94) : Lame éolienne 140 → 220 ; Perce-armure 140 → 240. Avant le niveau 74 : valeur d'avant non donnée par le jeu. (paliers 50, 60, 70 : valeur d'avant ; paliers 80, 90 : valeur du niveau 74.)
- Puissances fixées par les traits (niveau 84) : Dagues de jet 200. Avant le niveau 84 : valeur d'avant non donnée par le jeu. (paliers 50, 60, 70, 80 : valeur d'avant ; palier 90 : valeur du niveau 84.)
- Puissances fixées par les traits (niveau 84 puis niveau 94) : Lame tournoyante 220 → 300. Avant le niveau 84 : valeur d'avant non donnée par le jeu. (paliers 50, 60, 70, 80 : valeur d'avant ; palier 90 : valeur du niveau 84.)
- Puissances citées seulement par le trait du niveau 94 (Fûma Shuriken, Raiton, Suiton, Bhavacakra, Bhavacakra avec Meisui, Griffe de Raijû, Croc de Raijû) : valeur d'avant non donnée par le jeu ; aux cinq paliers, c'est la valeur d'avant qui s'applique.
- Les traits qui remplacent une action ou ajoutent un effet (« Remplace… », « Permet de… ») s'appliquent tels quels à partir de leur niveau : voir le tableau.
