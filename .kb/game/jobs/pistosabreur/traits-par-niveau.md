---
id: game.jobs.pistosabreur.traits-par-niveau
titre: "Pistosabreur — traits par niveau"
type: reference
resume: "Les 16 traits du Pistosabreur triés par niveau, avec ce que chacun change et la valeur des actions touchées aux paliers 50, 60, 70, 80 et 90."
tags: [pistosabreur, traits, niveaux, paliers, synchronisation]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/traits-xivapi.md#pistosabreur
  - sources/game/actions-xivapi/pistosabreur.csv
  - sources/game/actions-xivapi/role-tank.csv
liens: [game.jobs.pistosabreur.carrefour, game.jobs.pistosabreur.competences]
---
Un trait est un effet passif appris à un niveau donné : avant ce niveau, l'action qu'il améliore garde sa valeur d'origine. Cette note liste les traits du Pistosabreur, textes officiels lus dans les données du jeu le 2026-12-28 `[O]`. Les actions sont dans [[game.jobs.pistosabreur.competences]] ; retour au sommaire : [[game.jobs.pistosabreur.carrefour]].

| Niv. | Trait (nom FR) | *Nom EN* | Ce que le trait change |
|---|---|---|---|
| 1 | Maîtrise du protecteur | *Tank Mastery* | Réduit de 20 % les dégâts subis ; bonus aux PV maximums selon la vitalité et aux dégâts infligés selon la force. |
| 30 | Chargement de cartouches | *Cartridge Charge* | Permet de recevoir une Cartouche d'éther (maximum 2) lorsque vous réussissez le combo avec Salve tranchante. |
| 52 | Impact brutal amélioré | *Enhanced Brutal Shell* | Permet de recevoir Impact brutal, une barrière absorbant les dégâts subis pour un certain montant, lorsque vous réussissez le combo avec Impact brutal. Durée : 30 s |
| 54 | Sans pitié amélioré | *Enhanced No Mercy* | Permet de recevoir Rupture sonique préparée lorsque vous utilisez Sans pitié. Durée : 30 s |
| 80 | Maîtrise de Zone de danger | *Danger Zone Mastery* | Remplace Zone de danger par Zone de destruction. |
| 82 | Maîtrise de Cœur de pierre | *Heart of Stone Mastery* | Remplace Cœur de pierre par Cœur de corindon. |
| 84 | Aurore améliorée | *Enhanced Aurora* | Permet de cumuler plusieurs charges pour Aurore. Maximum de charges : 2 |
| 84 | Actions améliorées | *Melee Mastery* | Nouvelles puissances : Tranchant acéré 200 ; Impact brutal 160 ; Salve tranchante 140. |
| 86 | Consécution améliorée | *Enhanced Continuation* | Permet de recevoir Hypervitesse préparée lorsque vous utilisez Frappe explosive. Durée : 10 s Remplace Consécution par Hypervitesse pendant la durée de l'effet. |
| 88 | Chargement de cartouches amélioré | *Cartridge Charge II* | Augmente à 3 le nombre maximum de Cartouches d'éther, ou 6 sous l'effet de Cartouche de sang. Par ailleurs, Cartouche de sang octroie 3 Cartouches d'éther lors de son utilisation. |
| 92 | Maîtrise de Nébuleuse | *Nebula Mastery* | Remplace Nébuleuse par Grande nébuleuse. |
| 94 | Rempart amélioré | *Enhanced Rampart* | Ajoute un effet additionnel qui augmente de 15 % les effets curatifs sur vous à Rempart. (trait de rôle tank) |
| 94 | Actions améliorées II | *Melee Mastery II* | Nouvelles puissances : Tranchant acéré 300 ; Impact brutal 240 ; Salve tranchante 240 ; Frappe explosive 420 ; Croc pugnace 440 ; Griffe sauvage 500 ; Serre vicieuse 560 ; Arrachage de la jugulaire 220 ; Lacération de l'abdomen 260 ; Perforation des yeux 300 ; Zone de destruction 800 ; Hypervitesse 180. |
| 96 | Consécution améliorée II | *Enhanced Continuation II* | Permet de recevoir Insigne fatidique préparé lorsque vous utilisez Tourbillon fatidique. Durée : 10 s Remplace Consécution par Insigne fatidique pendant la durée de l'effet. |
| 98 | Rétorsion améliorée | *Enhanced Reprisal* | Allonge à 15 s la durée de Rétorsion. (trait de rôle tank) |
| 100 | Cartouche de sang améliorée | *Enhanced Bloodfest* | Permet de recevoir Combo du cœur préparé lorsque vous utilisez Cartouche de sang. Durée : 30 s |

## Ce que cela change aux paliers 50, 60, 70, 80, 90

Dans un contenu ramené à un palier, seuls comptent les traits appris à ce niveau ou avant `[M]` (règle de la synchronisation de niveau, non relue dans une source officielle). Les valeurs ci-dessous viennent du texte des traits et de la table Action `[O]` ; « valeur d'avant non donnée par le jeu » veut dire que ni l'un ni l'autre ne l'écrit.

- Cartouches d'éther, maximum : à partir du niveau 30 : 2 ; à partir du niveau 88 : 3 (paliers 50, 60, 70, 80 : 2 ; palier 90 : 3).
- Aurore (*Aurora*), charges : avant le niveau 84 : 1 ; à partir du niveau 84 : 2 (paliers 50, 60, 70, 80 : 1 ; palier 90 : 2).
- Rétorsion (*Reprisal*), durée : avant le niveau 98 : valeur d'avant non donnée par le jeu ; à partir du niveau 98 : 15 s (aux cinq paliers : valeur d'avant).
- Cartouche de sang (*Bloodfest*, niveau 76) : le trait du niveau 88 lui fait donner 3 Cartouches d'éther et porter le maximum à 6 pendant son effet ; ce qu'elle donne du niveau 76 au niveau 87 (donc au palier 80) : valeur d'avant non donnée par le jeu.
- Puissances fixées par les traits (niveau 84 puis niveau 94) : Tranchant acéré 200 → 300 ; Impact brutal 160 → 240 ; Salve tranchante 140 → 240. Avant le niveau 84 : valeur d'avant non donnée par le jeu. (paliers 50, 60, 70, 80 : valeur d'avant ; palier 90 : valeur du niveau 84.)
- Puissances citées seulement par le trait du niveau 94 (Frappe explosive, Croc pugnace, Griffe sauvage, Serre vicieuse, Arrachage de la jugulaire, Lacération de l'abdomen, Perforation des yeux, Zone de destruction, Hypervitesse) : valeur d'avant non donnée par le jeu ; aux cinq paliers, c'est la valeur d'avant qui s'applique.
- Les traits qui remplacent une action ou ajoutent un effet (« Remplace… », « Permet de… ») s'appliquent tels quels à partir de leur niveau : voir le tableau.
