---
id: game.jobs.mage-rouge.traits-par-niveau
titre: "Mage rouge — traits par niveau"
type: reference
resume: "Les 17 traits du Mage rouge triés par niveau, avec ce que chacun change et la valeur des actions touchées aux paliers 50, 60, 70, 80 et 90."
tags: [mage-rouge, traits, niveaux, paliers, synchronisation]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/traits-xivapi.md#mage-rouge
  - sources/game/actions-xivapi/mage-rouge.csv
  - sources/game/actions-xivapi/role-dps-magique.csv
liens: [game.jobs.mage-rouge.carrefour, game.jobs.mage-rouge.competences-1-50, game.jobs.mage-rouge.competences-51-100]
---
Un trait est un effet passif appris à un niveau donné : avant ce niveau, l'action qu'il améliore garde sa valeur d'origine. Cette note liste les traits du Mage rouge, textes officiels lus dans les données du jeu le 2026-12-28 `[O]`. Les actions sont dans [[game.jobs.mage-rouge.competences-1-50]] et [[game.jobs.mage-rouge.competences-51-100]] ; retour au sommaire : [[game.jobs.mage-rouge.carrefour]].

| Niv. | Trait (nom FR) | *Nom EN* | Ce que le trait change |
|---|---|---|---|
| 1 | Chaîne de sorts | *Dualcast* | Lancer un sort qui a un temps de lancement octroie Chaîne de sorts (15 s) : le sort suivant est instantané. |
| 20 | Efficacité des actions augmentée | *Maim and Mend* | Les soins et les dégâts de base des actions sont augmentés de 10 %. |
| 40 | Efficacité des actions augmentée II | *Maim and Mend II* | Les soins et les dégâts de base des actions sont augmentés de 30 %. |
| 62 | À-coup amélioré | *Enhanced Jolt* | Remplace À-coup par Extra À-coup. Augmente la puissance de VerFoudre et VerVent à 360. Augmente la puissance de VerFeu et VerTerre à 300. |
| 66 | Maîtrise d'Éparpillement | *Scatter Mastery* | Remplace Éparpillement par Impact. |
| 68 | Magilame améliorée | *Mana Stack* | Les coups enchantés (Riposte, Zwerchhau, Redoublement, Moulinet et ses deux suites) donnent un Cristal de mana (maximum 3) ; à 3 cristaux, VerFoudre devient VerBrasier et VerVent devient VerMiracle (s'il est appris). |
| 72 | Déplacement amélioré | *Enhanced Displacement* | Augmente la puissance de Déplacement et d'Engagement à 180. |
| 74 | Maîtrise de la magie rouge | *Red Magic Mastery* | Réduit le temps de recharge de Contre de sixte à 35 s et augmente la puissance d'Extra VerFoudre et d'Extra VerVent à 120. |
| 82 | Maîtrise de la magie rouge II | *Red Magic Mastery II* | Remplace VerFoudre par Méga VerFoudre et VerVent par Méga VerVent. À trois cristaux, Méga VerFoudre et Méga VerVent deviennent respectivement VerBrasier et VerMiracle. |
| 84 | Maîtrise de la magie rouge III | *Red Magic Mastery III* | Remplace Extra À-coup par Méga À-coup. Nouvelles puissances : Riposte enchantée 280 ; Extra VerFoudre 140 ; Extra VerVent 140 ; VerFeu 340 ; VerTerre 340 ; Zwerchhau enchanté 150 ; Redoublement enchanté 130 ; Impact 210 ; Reprise enchantée 340. |
| 88 | Accélération améliorée | *Enhanced Acceleration* | Permet de cumuler plusieurs charges pour Accélération. Maximum de charges : 2 |
| 92 | Enhardissement amélioré | *Enhanced Embolden* | Permet de recevoir Épine croisée préparée lorsque vous utilisez Enhardissement. Durée : 30 s |
| 94 | Magie prompte améliorée | *Enhanced Swiftcast* | Réduit à 40 s le temps de recharge de Magie prompte. (trait de rôle DPS magique) |
| 94 | Actions améliorées | *Enchanted Blade Mastery* | Nouvelles puissances : Riposte enchantée 340 ; VerFeu 380 ; VerTerre 380 ; Zwerchhau enchanté 190 ; Flèche 480 ; Redoublement enchanté 190 ; Contre de sixte 420 ; VerBrasier 650 ; VerMiracle 650 ; Reprise enchantée 420 ; Calcination 750 ; Méga VerVent 440 ; Méga VerFoudre 440 ; Résolution 850. |
| 96 | Accélération améliorée II | *Enhanced Acceleration II* | Permet de recevoir Impact majestueux préparé lorsque vous utilisez Accélération. Durée : 30 s Remplace Méga À-coup et Impact par Impact majestueux pendant la durée de l'effet. |
| 98 | Embrouillement amélioré | *Enhanced Addle* | Allonge à 15 s la durée d'Embrouillement. (trait de rôle DPS magique) |
| 100 | Manafication améliorée | *Enhanced Manafication* | Permet de recevoir Syncristallisation préparée. Durée : 30 s Remplace Manafication par Syncristallisation pendant la durée de l'effet. |

## Ce que cela change aux paliers 50, 60, 70, 80, 90

Dans un contenu ramené à un palier, seuls comptent les traits appris à ce niveau ou avant `[M]` (règle de la synchronisation de niveau, non relue dans une source officielle). Les valeurs ci-dessous viennent du texte des traits et de la table Action `[O]` ; « valeur d'avant non donnée par le jeu » veut dire que ni l'un ni l'autre ne l'écrit.

- VerFoudre (*Verthunder*) et VerVent (*Veraero*), puissance : avant le niveau 62 : valeur d'avant non donnée par le jeu ; à partir du niveau 62 : 360 (paliers 50, 60 : valeur d'avant ; paliers 70, 80, 90 : 360).
- Déplacement (*Displacement*) et Engagement (*Engagement*), puissance : avant le niveau 72 : valeur d'avant non donnée par le jeu ; à partir du niveau 72 : 180 (paliers 50, 60, 70 : valeur d'avant ; paliers 80, 90 : 180).
- Contre de sixte (*Contre Sixte*), recharge : avant le niveau 74 : 45 s ; à partir du niveau 74 : 35 s (paliers 50, 60, 70 : 45 s ; paliers 80, 90 : 35 s).
- Accélération (*Acceleration*), charges : avant le niveau 88 : 1 ; à partir du niveau 88 : 2 (paliers 50, 60, 70, 80 : 1 ; palier 90 : 2).
- Magie prompte (*Swiftcast*), recharge : avant le niveau 94 : 60 s ; à partir du niveau 94 : 40 s (aux cinq paliers : 60 s).
- Embrouillement (*Addle*), durée : avant le niveau 98 : valeur d'avant non donnée par le jeu ; à partir du niveau 98 : 15 s (aux cinq paliers : valeur d'avant).
- Puissances fixées par les traits (niveau 62 puis niveau 84 puis niveau 94) : VerFeu 300 → 340 → 380 ; VerTerre 300 → 340 → 380. Avant le niveau 62 : valeur d'avant non donnée par le jeu. (paliers 50, 60 : valeur d'avant ; paliers 70, 80 : valeur du niveau 62 ; palier 90 : valeur du niveau 84.)
- Puissances fixées par les traits (niveau 74 puis niveau 84) : Extra VerFoudre 120 → 140 ; Extra VerVent 120 → 140. Avant le niveau 74 : valeur d'avant non donnée par le jeu. (paliers 50, 60, 70 : valeur d'avant ; palier 80 : valeur du niveau 74 ; palier 90 : valeur du niveau 84.)
- Puissances fixées par les traits (niveau 84) : Impact 210. Avant le niveau 84 : valeur d'avant non donnée par le jeu. (paliers 50, 60, 70, 80 : valeur d'avant ; palier 90 : valeur du niveau 84.)
- Puissances fixées par les traits (niveau 84 puis niveau 94) : Riposte enchantée 280 → 340 ; Zwerchhau enchanté 150 → 190 ; Redoublement enchanté 130 → 190 ; Reprise enchantée 340 → 420. Avant le niveau 84 : valeur d'avant non donnée par le jeu. (paliers 50, 60, 70, 80 : valeur d'avant ; palier 90 : valeur du niveau 84.)
- Puissances citées seulement par le trait du niveau 94 (Flèche, Contre de sixte, VerBrasier, VerMiracle, Calcination, Méga VerVent, Méga VerFoudre, Résolution) : valeur d'avant non donnée par le jeu ; aux cinq paliers, c'est la valeur d'avant qui s'applique.
- Les traits qui remplacent une action ou ajoutent un effet (« Remplace… », « Permet de… ») s'appliquent tels quels à partir de leur niveau : voir le tableau.
