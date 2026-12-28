---
id: game.jobs.guerrier.traits-par-niveau
titre: "Guerrier — traits par niveau"
type: reference
resume: "Les 21 traits du Guerrier triés par niveau, avec ce que chacun change et la valeur des actions touchées aux paliers 50, 60, 70, 80 et 90."
tags: [guerrier, traits, niveaux, paliers, synchronisation]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/traits-xivapi.md#guerrier
  - sources/game/actions-xivapi/guerrier.csv
  - sources/game/actions-xivapi/role-tank.csv
liens: [game.jobs.guerrier.carrefour, game.jobs.guerrier.competences]
---
Un trait est un effet passif appris à un niveau donné : avant ce niveau, l'action qu'il améliore garde sa valeur d'origine. Cette note liste les traits du Guerrier, textes officiels lus dans les données du jeu le 2026-12-28 `[O]`. Les actions sont dans [[game.jobs.guerrier.competences]] ; retour au sommaire : [[game.jobs.guerrier.carrefour]].

| Niv. | Trait (nom FR) | *Nom EN* | Ce que le trait change |
|---|---|---|---|
| 1 | Maîtrise du protecteur | *Tank Mastery* | Réduit de 20 % les dégâts subis ; bonus aux PV maximums selon la vitalité et aux dégâts infligés selon la force. |
| 35 | Jauge de la bête | *The Beast Within* | Permet à votre Jauge de la bête de se remplir lorsque vous utilisez les combos de Mutilation et Couperet de justice avec succès. |
| 54 | Maîtrise de Bête intérieure | *Inner Beast Mastery* | Remplace Bête intérieure par Sape-fendeur. |
| 60 | Maîtrise de Cyclone de fer | *Steel Cyclone Mastery* | Remplace Cyclone de fer par Décimation. |
| 66 | Cri de guerre amélioré | *Enhanced Infuriate* | Réduit de 5 s le temps de recharge de Cri de guerre lorsque vous utilisez Sape-fendeur ou Décimation avec succès sur la plupart des ennemis. |
| 70 | Maîtrise de Berserk | *Berserk Mastery* | Remplace Berserk par Relâchement bestial. |
| 72 | Chaos naissant | *Nascent Chaos* | Cri de guerre octroie Chaos naissant (30 s) : avec 50 de jauge ou plus, Décimation devient Cyclone chaotique et, à partir du niveau 80, Sape-fendeur devient Chaos intérieur. |
| 74 | Maîtrise de la Jauge de la bête | *Mastering the Beast* | Permet de remplir votre Jauge de la bête lorsque vous utilisez le combo de Tempête de mithril avec succès. |
| 76 | Débarrassage amélioré | *Enhanced Shake It Off* | Débarrassage restaure vos PV et ceux des équipiers alentour. Puissance : 300 |
| 78 | Frisson de la bataille amélioré | *Enhanced Thrill of Battle* | Octroie à Frisson de la bataille un effet augmentant de 20 % les effets curatifs que vous recevez. |
| 82 | Maîtrise d'Intuition pure | *Raw Intuition Mastery* | Remplace Intuition pure par Intuition fougueuse. |
| 82 | Exaltation naissante améliorée | *Enhanced Nascent Flash* | Allonge à 8 s la durée d'Exaltation naissante et d'Exaltation communicative ; cette dernière octroie en plus Barrage au sang (−10 % de dégâts subis, 4 s) et Digue au sang (barrière de puissance 400, 20 s). |
| 84 | Équilibre amélioré | *Enhanced Equilibrium* | Équilibre restaure périodiquement vos PV. Puissance : 200 Durée : 15 s |
| 84 | Actions améliorées | *Melee Mastery* | Nouvelles puissances : Coup puissant 200 ; Mutilation 150 ; Couperet de justice 160 ; Œil de la tempête 160. |
| 88 | Assaut violent amélioré | *Enhanced Onslaught* | Augmente à 3 le nombre maximum de charges d'Assaut violent. |
| 92 | Maîtrise de Représailles | *Vengeance Mastery* | Remplace Représailles par Damnation. |
| 94 | Rempart amélioré | *Enhanced Rampart* | Ajoute un effet additionnel qui augmente de 15 % les effets curatifs sur vous à Rempart. (trait de rôle tank) |
| 94 | Actions améliorées II | *Melee Mastery II* | Nouvelles puissances : Coup puissant 240 ; Mutilation 190 ; Couperet de justice 220 ; Œil de la tempête 220 ; Sape-fendeur 580 ; Révolte 420. |
| 96 | Relâchement bestial amélioré | *Enhanced Inner Release* | Sous Relâchement bestial, chaque Sape-fendeur ou Décimation donne un degré de Palpitations bestiales (maximum 3, 30 s) ; à 3 degrés, Relâchement bestial devient Trépidation bestiale. |
| 98 | Rétorsion améliorée | *Enhanced Reprisal* | Allonge à 15 s la durée de Rétorsion. (trait de rôle tank) |
| 100 | Griffade primitive améliorée | *Enhanced Primal Rend* | Permet de recevoir Dévastateur préparé lorsque vous utilisez Griffade primitive. Durée : 20 s |

## Ce que cela change aux paliers 50, 60, 70, 80, 90

Dans un contenu ramené à un palier, seuls comptent les traits appris à ce niveau ou avant `[M]` (règle de la synchronisation de niveau, non relue dans une source officielle). Les valeurs ci-dessous viennent du texte des traits et de la table Action `[O]` ; « valeur d'avant non donnée par le jeu » veut dire que ni l'un ni l'autre ne l'écrit.

- Exaltation naissante (*Nascent Flash*), durée : avant le niveau 82 : valeur d'avant non donnée par le jeu ; à partir du niveau 82 : 8 s (paliers 50, 60, 70, 80 : valeur d'avant ; palier 90 : 8 s).
- Assaut violent (*Onslaught*), charges : avant le niveau 88 : 2 ; à partir du niveau 88 : 3 (paliers 50, 60, 70, 80 : 2 ; palier 90 : 3).
- Rétorsion (*Reprisal*), durée : avant le niveau 98 : valeur d'avant non donnée par le jeu ; à partir du niveau 98 : 15 s (aux cinq paliers : valeur d'avant).
- Rempart (*Rampart*) : le bonus de 15 % aux soins reçus n'existe qu'à partir du niveau 94 (trait de rôle), donc à aucun des cinq paliers.
- Puissances fixées par les traits (niveau 84 puis niveau 94) : Coup puissant 200 → 240 ; Mutilation 150 → 190 ; Couperet de justice 160 → 220 ; Œil de la tempête 160 → 220. Avant le niveau 84 : valeur d'avant non donnée par le jeu. (paliers 50, 60, 70, 80 : valeur d'avant ; palier 90 : valeur du niveau 84.)
- Puissances citées seulement par le trait du niveau 94 (Sape-fendeur, Révolte) : valeur d'avant non donnée par le jeu ; aux cinq paliers, c'est la valeur d'avant qui s'applique.
- Les traits qui remplacent une action ou ajoutent un effet (« Remplace… », « Permet de… ») s'appliquent tels quels à partir de leur niveau : voir le tableau.
