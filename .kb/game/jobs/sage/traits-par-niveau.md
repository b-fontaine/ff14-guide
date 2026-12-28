---
id: game.jobs.sage.traits-par-niveau
titre: "Sage — traits par niveau"
type: reference
resume: "Les 17 traits du Sage triés par niveau, avec ce que chacun change et la valeur des actions touchées aux paliers 50, 60, 70, 80 et 90."
tags: [sage, traits, niveaux, paliers, synchronisation]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/traits-xivapi.md#sage
  - sources/game/actions-xivapi/sage.csv
  - sources/game/actions-xivapi/role-soigneur.csv
liens: [game.jobs.sage.carrefour, game.jobs.sage.competences-1-50, game.jobs.sage.competences-51-100]
---
Un trait est un effet passif appris à un niveau donné : avant ce niveau, l'action qu'il améliore garde sa valeur d'origine. Cette note liste les traits du Sage, textes officiels lus dans les données du jeu le 2026-12-28 `[O]`. Les actions sont dans [[game.jobs.sage.competences-1-50]] et [[game.jobs.sage.competences-51-100]] ; retour au sommaire : [[game.jobs.sage.carrefour]].

| Niv. | Trait (nom FR) | *Nom EN* | Ce que le trait change |
|---|---|---|---|
| 20 | Efficacité des actions augmentée | *Maim and Mend* | Les soins et les dégâts de base des actions sont augmentés de 10 %. |
| 40 | Efficacité des actions augmentée II | *Maim and Mend II* | Les soins et les dégâts de base des actions sont augmentés de 30 %. |
| 45 | Bile de vipère | *Addersgall* | Remplit une vésicule de Bile de vipère toutes les 20 secondes, jusqu'à un maximum de 3. Le remplissage a lieu même en étant K.O. |
| 54 | Serment des sages | *Somanoutic Oath* | Nouvelles puissances : Dosis 250 ; Phlegma 330 ; Dosis eucrasique 35. |
| 60 | Maîtrise de Physis | *Physis Mastery* | Remplace Physis par Physis II. |
| 64 | Serment des sages II | *Somanoutic Oath II* | Nouvelles puissances : Dosis 300 ; Phlegma 400 ; Dosis eucrasique 40. |
| 66 | Croc de vipère | *Addersting* | Vous octroie un Croc de vipère lorsque la barrière de Prognosis eucrasique sur vous-même ou Diagnosis eucrasique a absorbé son montant de dégâts. Vous pouvez en cumuler jusqu'à un maximum de trois. |
| 72 | Maîtrise de la magie offensive | *Offensive Magic Mastery* | Remplace Dosis par Dosis II, Phlegma par Phlegma II et Dosis eucrasique par Dosis eucrasique II. Augmente la puissance de Toxikon à 300. |
| 78 | Kerachole amélioré | *Enhanced Kerachole* | Ajoute un effet de restauration périodique de PV à Kerachole. |
| 82 | Maîtrise de la magie offensive II | *Offensive Magic Mastery II* | Remplace Dosis II par Dosis III, Phlegma II par Phlegma III, Dosis eucrasique II par Dosis eucrasique III, Dyskrasia par Dyskrasia II et Toxikon par Toxikon II. |
| 85 | Magie curative améliorée | *Enhanced Healing Magic* | Nouvelles puissances : Diagnosis 450 ; Kardia 170 ; Diagnosis eucrasique (barrière) 180 % ; Prognosis eucrasique (barrière) 320 %. |
| 88 | Zoe amélioré | *Enhanced Zoe* | Réduit à 90 s le temps de recharge de Zoe. |
| 94 | Soteria améliorée | *Enhanced Soteria* | Réduit à 60 s le temps de recharge de Soteria. |
| 94 | Magie prompte améliorée | *Enhanced Swiftcast* | Réduit à 40 s le temps de recharge de Magie prompte. (trait de rôle soigneur) |
| 94 | Actions améliorées | *Magick Mastery* | Nouvelles puissances : Dosis III 380 ; Dosis eucrasique III 90 ; Toxikon II 380 ; Pneuma 380. |
| 96 | Maîtrise de Prognosis eucrasique | *Eukrasian Prognosis Mastery* | Remplace Prognosis eucrasique par Prognosis eucrasique II. |
| 98 | Physis II améliorée | *Enhanced Physis II* | Allonge à 15 s la durée de l'effet d'augmentation de 10 % des effets curatifs reçus. |

## Ce que cela change aux paliers 50, 60, 70, 80, 90

Dans un contenu ramené à un palier, seuls comptent les traits appris à ce niveau ou avant `[M]` (règle de la synchronisation de niveau, non relue dans une source officielle). Les valeurs ci-dessous viennent du texte des traits et de la table Action `[O]` ; « valeur d'avant non donnée par le jeu » veut dire que ni l'un ni l'autre ne l'écrit.

- Toxikon, puissance : avant le niveau 72 : valeur d'avant non donnée par le jeu ; à partir du niveau 72 : 300 (paliers 50, 60, 70 : valeur d'avant ; paliers 80, 90 : 300).
- Zoe, recharge : avant le niveau 88 : 120 s ; à partir du niveau 88 : 90 s (paliers 50, 60, 70, 80 : 120 s ; palier 90 : 90 s).
- Soteria, recharge : avant le niveau 94 : 90 s ; à partir du niveau 94 : 60 s (aux cinq paliers : 90 s).
- Physis II, durée du bonus de 10 % aux soins reçus : avant le niveau 98 : valeur d'avant non donnée par le jeu ; à partir du niveau 98 : 15 s (aux cinq paliers : valeur d'avant).
- Magie prompte (*Swiftcast*), recharge : avant le niveau 94 : 60 s ; à partir du niveau 94 : 40 s (aux cinq paliers : 60 s).
- Puissances fixées par les traits (niveau 54 puis niveau 64) : Dosis 250 → 300 ; Phlegma 330 → 400 ; Dosis eucrasique 35 → 40. Avant le niveau 54 : valeur d'avant non donnée par le jeu. (palier 50 : valeur d'avant ; palier 60 : valeur du niveau 54 ; paliers 70, 80, 90 : valeur du niveau 64.)
- Puissances fixées par les traits (niveau 85) : Diagnosis 450 ; Kardia 170 ; Diagnosis eucrasique (barrière) 180 % ; Prognosis eucrasique (barrière) 320 %. Avant le niveau 85 : valeur d'avant non donnée par le jeu. (paliers 50, 60, 70, 80 : valeur d'avant ; palier 90 : valeur du niveau 85.)
- Puissances citées seulement par le trait du niveau 94 (Dosis III, Dosis eucrasique III, Toxikon II, Pneuma) : valeur d'avant non donnée par le jeu ; aux cinq paliers, c'est la valeur d'avant qui s'applique.
- Les traits qui remplacent une action ou ajoutent un effet (« Remplace… », « Permet de… ») s'appliquent tels quels à partir de leur niveau : voir le tableau.
