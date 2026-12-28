---
id: game.jobs.mage-blanc.traits-par-niveau
titre: "Mage blanc — traits par niveau"
type: reference
resume: "Les 22 traits du Mage blanc triés par niveau, avec ce que chacun change et la valeur des actions touchées aux paliers 50, 60, 70, 80 et 90."
tags: [mage-blanc, traits, niveaux, paliers, synchronisation]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/traits-xivapi.md#mage-blanc
  - sources/game/actions-xivapi/mage-blanc.csv
  - sources/game/actions-xivapi/role-soigneur.csv
liens: [game.jobs.mage-blanc.carrefour, game.jobs.mage-blanc.competences-1-50, game.jobs.mage-blanc.competences-51-100]
---
Un trait est un effet passif appris à un niveau donné : avant ce niveau, l'action qu'il améliore garde sa valeur d'origine. Cette note liste les traits du Mage blanc, textes officiels lus dans les données du jeu le 2026-12-28 `[O]`. Les actions sont dans [[game.jobs.mage-blanc.competences-1-50]] et [[game.jobs.mage-blanc.competences-51-100]] ; retour au sommaire : [[game.jobs.mage-blanc.carrefour]].

| Niv. | Trait (nom FR) | *Nom EN* | Ce que le trait change |
|---|---|---|---|
| 18 | Maîtrise de Terre | *Stone Mastery* | Remplace Terre par Extra Terre. |
| 20 | Efficacité des actions augmentée | *Maim and Mend* | Les soins et les dégâts de base des actions sont augmentés de 10 %. |
| 32 | Soin amélioré | *Freecure* | Accorde 15 % de chances lors du lancement de Soin que le prochain Extra Soin ne consomme pas de PM. Durée : 15 s |
| 40 | Efficacité des actions augmentée II | *Maim and Mend II* | Les soins et les dégâts de base des actions sont augmentés de 30 %. |
| 46 | Maîtrise de Vent | *Aero Mastery* | Remplace Vent par Extra Vent. |
| 52 | Secret des Lys | *Secret of the Lily* | Fait fleurir un Lys (maximum 3) sur votre Canne des soins toutes les 20 secondes lorsque vous êtes en combat. |
| 54 | Maîtrise de Terre II | *Stone Mastery II* | Remplace Extra Terre par Méga Terre. |
| 64 | Maîtrise de Terre III | *Stone Mastery III* | Remplace Méga Terre par Giga Terre. |
| 72 | Maîtrise de Vent II | *Aero Mastery II* | Remplace Extra Vent par Lumen. |
| 72 | Maîtrise de Terre IV | *Stone Mastery IV* | Remplace Giga Terre par Chatoiement. |
| 74 | Offrande de réconfort améliorée | *Transcendent Afflatus* | Permet de nourrir votre Lys de sang lorsque vous utilisez Offrande de réconfort. |
| 78 | Asile amélioré | *Enhanced Asylum* | Octroie à Asile un effet augmentant de 10 % les effets curatifs reçus par vous et les équipiers dans l'aire d'effet. |
| 82 | Maîtrise de Chatoiement | *Glare Mastery* | Remplace Chatoiement par Méga Chatoiement. |
| 82 | Maîtrise de Miracle | *Holy Mastery* | Remplace Miracle par Méga Miracle. |
| 85 | Magie curative améliorée | *Enhanced Healing Magic* | Nouvelles puissances : Soin 500 ; Médica 400 ; Extra Soin 800 ; Récup (périodique) 250 ; Méga Soin 600 ; Extra Médica 250 ; Extra Médica (périodique) 150 ; Offrande de réconfort 800 ; Offrande de ravissement 400. |
| 88 | Faveur divine améliorée | *Enhanced Divine Benison* | Permet de cumuler plusieurs charges pour Faveur divine. Maximum de charges : 2 |
| 92 | Présence d'esprit améliorée | *Enhanced Presence of Mind* | Permet de recevoir 3 degrés de Giga Chatoiement préparé lorsque vous utilisez Présence d'esprit. Durée : 30 s |
| 94 | Magie prompte améliorée | *Enhanced Swiftcast* | Réduit à 40 s le temps de recharge de Magie prompte. (trait de rôle soigneur) |
| 94 | Actions améliorées | *White Magic Mastery* | Nouvelles puissances : Lumen 85 ; dégâts périodiques de Lumen 85 ; Offrande de misère 1400 ; Méga Chatoiement 350. |
| 96 | Maîtrise d'Extra Médica | *Medica Mastery* | Remplace Extra Médica par Méga Médica. |
| 98 | Tétragramme amélioré | *Enhanced Tetragrammaton* | Permet de cumuler plusieurs charges pour Tétragramme. Maximum de charges : 2 |
| 100 | Tempérance améliorée | *Enhanced Temperance* | Permet de recevoir Caresse divine préparée lorsque vous utilisez Tempérance. Durée : 30 s |

## Ce que cela change aux paliers 50, 60, 70, 80, 90

Dans un contenu ramené à un palier, seuls comptent les traits appris à ce niveau ou avant `[M]` (règle de la synchronisation de niveau, non relue dans une source officielle). Les valeurs ci-dessous viennent du texte des traits et de la table Action `[O]` ; « valeur d'avant non donnée par le jeu » veut dire que ni l'un ni l'autre ne l'écrit.

- Faveur divine (*Divine Benison*), charges : avant le niveau 88 : 1 ; à partir du niveau 88 : 2 (paliers 50, 60, 70, 80 : 1 ; palier 90 : 2).
- Tétragramme (*Tetragrammaton*), charges : avant le niveau 98 : 1 ; à partir du niveau 98 : 2 (aux cinq paliers : 1).
- Magie prompte (*Swiftcast*), recharge : avant le niveau 94 : 60 s ; à partir du niveau 94 : 40 s (aux cinq paliers : 60 s).
- Puissances fixées par les traits (niveau 85) : Soin 500 ; Médica 400 ; Extra Soin 800 ; Récup (périodique) 250 ; Méga Soin 600 ; Extra Médica 250 ; Extra Médica (périodique) 150 ; Offrande de réconfort 800 ; Offrande de ravissement 400. Avant le niveau 85 : valeur d'avant non donnée par le jeu. (paliers 50, 60, 70, 80 : valeur d'avant ; palier 90 : valeur du niveau 85.)
- Puissances citées seulement par le trait du niveau 94 (Lumen, dégâts périodiques de Lumen, Offrande de misère, Méga Chatoiement) : valeur d'avant non donnée par le jeu ; aux cinq paliers, c'est la valeur d'avant qui s'applique.
- Les traits qui remplacent une action ou ajoutent un effet (« Remplace… », « Permet de… ») s'appliquent tels quels à partir de leur niveau : voir le tableau.
