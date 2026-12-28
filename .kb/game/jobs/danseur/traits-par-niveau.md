---
id: game.jobs.danseur.traits-par-niveau
titre: "Danseur — traits par niveau"
type: reference
resume: "Les 17 traits du Danseur triés par niveau, avec ce que chacun change et la valeur des actions touchées aux paliers 50, 60, 70, 80 et 90."
tags: [danseur, traits, niveaux, paliers, synchronisation]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/traits-xivapi.md#danseur
  - sources/game/actions-xivapi/danseur.csv
  - sources/game/actions-xivapi/role-dps-distance-physique.csv
liens: [game.jobs.danseur.carrefour, game.jobs.danseur.competences-1-50, game.jobs.danseur.competences-51-100]
---
Un trait est un effet passif appris à un niveau donné : avant ce niveau, l'action qu'il améliore garde sa valeur d'origine. Cette note liste les traits du Danseur, textes officiels lus dans les données du jeu le 2026-12-28 `[O]`. Les actions sont dans [[game.jobs.danseur.competences-1-50]] et [[game.jobs.danseur.competences-51-100]] ; retour au sommaire : [[game.jobs.danseur.carrefour]].

| Niv. | Trait (nom FR) | *Nom EN* | Ce que le trait change |
|---|---|---|---|
| 30 | Éventail onirique | *Fourfold Fantasy* | Permet de recevoir des Plumes oniriques (maximum 4) lorsque vous utilisez certaines actions avec succès. |
| 50 | Dégâts des actions augmentés | *Increased Action Damage* | Les dégâts de base des actions sont augmentés de 10 %. |
| 60 | Dégâts des actions augmentés II | *Increased Action Damage II* | Les dégâts de base des actions sont augmentés de 20 %. |
| 68 | En avant amélioré | *Enhanced En Avant* | Permet de cumuler plusieurs charges pour En avant. Maximum de charges : 2 |
| 76 | Fascination | *Esprit* | Final classique et Final technique octroient Fascination à vous et aux équipiers : vos techniques d'arme citées remplissent la Jauge de fascination de 5, celles des alliés de 10 (avec une chance qui varie selon le job). |
| 78 | En avant amélioré II | *Enhanced En Avant II* | Augmente à 3 le maximum de charges d'En avant. |
| 82 | Final technique amélioré | *Enhanced Technical Finish* | Vous permet d'obtenir l'effet Tillana préparé lorsque vous utilisez Final technique. Remplace Final technique par Tillana pendant la durée de l'effet. Durée : 30 s |
| 84 | Fascination croissante | *Enhanced Esprit* | Permet à votre Jauge de fascination de se remplir de 10 lorsque vous utilisez avec succès Cascade inversée, Fontaine en cascade, Moulin à vent ascendant ou Averse de sang. |
| 86 | Apothéose améliorée | *Enhanced Flourish* | Vous permet d'obtenir l'effet Danse de l'éventail IV préparée lorsque vous utilisez Apothéose. Durée : 30 s |
| 88 | Samba protectrice améliorée | *Enhanced Shield Samba* | Réduit à 90 s le temps de recharge de Samba protectrice. |
| 90 | Tango endiablé amélioré | *Enhanced Devilment* | Vous permet d'obtenir l'effet Danse de la pluie étoilée préparée lorsque vous utilisez Tango endiablé. Durée : 20 s |
| 92 | Final classique amélioré | *Enhanced Standard Finish* | Permet de recevoir Ultime danse préparée lorsque vous exécutez Final classique avec succès. Durée : 30 s |
| 94 | Second souffle amélioré | *Enhanced Second Wind* | Augmente la puissance de Second souffle à 800. (trait de rôle DPS physique à distance) |
| 94 | Actions améliorées | *Dynamic Dancer* | Nouvelles puissances : Cascade 220 ; Fontaine 120 ; Final classique doublé 850 ; Cascade inversée 280 ; Danse de l'éventail I 180 ; Fontaine en cascade 340 ; Danse de l'éventail III 220 ; Final technique quadruplé 1300 ; Danse du sabre 540 ; Danse de l'éventail IV 460. |
| 96 | Apothéose améliorée II | *Enhanced Flourish II* | Permet de recevoir Mouvement final préparé lorsque vous exécutez Apothéose avec succès. Durée : 30 s Remplace Pas classique par Mouvement final pendant la durée de l'effet. |
| 98 | Samba protectrice améliorée II | *Enhanced Shield Samba II* | Augmente l'effet Samba protectrice à 15 %. |
| 100 | Final technique amélioré II | *Enhanced Technical Finish II* | Final technique octroie Danse de l'aurore préparée (30 s) : Danse du sabre devient Danse de l'aurore si la Jauge de fascination est à 50 ou plus. |

## Ce que cela change aux paliers 50, 60, 70, 80, 90

Dans un contenu ramené à un palier, seuls comptent les traits appris à ce niveau ou avant `[M]` (règle de la synchronisation de niveau, non relue dans une source officielle). Les valeurs ci-dessous viennent du texte des traits et de la table Action `[O]` ; « valeur d'avant non donnée par le jeu » veut dire que ni l'un ni l'autre ne l'écrit.

- Dégâts de base des actions, bonus : à partir du niveau 50 : 10 % ; à partir du niveau 60 : 20 % (palier 50 : 10 % ; paliers 60, 70, 80, 90 : 20 %).
- En avant (*En Avant*), charges : avant le niveau 68 : 1 ; à partir du niveau 68 : 2 ; à partir du niveau 78 : 3 (paliers 50, 60 : 1 ; palier 70 : 2 ; paliers 80, 90 : 3).
- Samba protectrice (*Shield Samba*), recharge : avant le niveau 88 : 120 s ; à partir du niveau 88 : 90 s (paliers 50, 60, 70, 80 : 120 s ; palier 90 : 90 s).
- Samba protectrice (*Shield Samba*), réduction des dégâts : avant le niveau 98 : valeur d'avant non donnée par le jeu ; à partir du niveau 98 : 15 % (aux cinq paliers : valeur d'avant).
- Second souffle (*Second Wind*), puissance : avant le niveau 94 : valeur d'avant non donnée par le jeu ; à partir du niveau 94 : 800 (aux cinq paliers : valeur d'avant).
- Puissances citées seulement par le trait du niveau 94 (Cascade, Fontaine, Final classique doublé, Cascade inversée, Danse de l'éventail I, Fontaine en cascade, Danse de l'éventail III, Final technique quadruplé, Danse du sabre, Danse de l'éventail IV) : valeur d'avant non donnée par le jeu ; aux cinq paliers, c'est la valeur d'avant qui s'applique.
- Les traits qui remplacent une action ou ajoutent un effet (« Remplace… », « Permet de… ») s'appliquent tels quels à partir de leur niveau : voir le tableau.
