---
id: game.jobs.mage-blanc.competences-51-100
titre: "Mage blanc — actions des niveaux 51 à 100, traits et jauge"
type: reference
resume: "Table des actions du Mage blanc des niveaux 52 à 100, traits clés et jauge des Lys."
tags: [mage-blanc, actions, niveau-51-100, traits, jauge, lys]
publics: [reprise, niveau-max]
patch: "7.58"
maj: 2026-12-06
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/jobs-soigneurs.md#mage-blanc
  - https://fr.finalfantasyxiv.com/jobguide/whitemage/
  - sources/game/actions-xivapi/mage-blanc.csv
liens: [game.jobs.mage-blanc.competences-1-50, game.jobs.mage-blanc.rotation]
---

Contexte : actions du Mage blanc (soigneur) à partir du niveau 52. Début : [[game.jobs.mage-blanc.competences-1-50]].

Niveaux, noms français, recharges : `[O]` (Guide des jobs FR, lu le 2026-12-06). Noms anglais, niveaux, types et recharges `[O]` (données du jeu, XIVAPI v2, patch 7.58). Effets résumés, valeurs du niveau 100.

| Niv. | Nom FR | Nom EN | Type | Recharge | Effet |
|---|---|---|---|---|---|
| 52 | Offrande de réconfort | Afflatus Solace | Sort | 2,5 s | Soin mono-cible (800), 0 PM, consomme un Lys |
| 52 | Asile | Asylum | Aptitude | 90 s | Zone au sol : soin sur la durée (100, 24 s) et +10 % de soins reçus |
| 54 | Méga Terre | Stone III | Sort | 2,5 s | Attaque (220) |
| 56 | Assises | Assize | Aptitude | 40 s | Dégâts de zone (400) + soin de groupe (400) + 5 % de PM |
| 58 | Sponte | Thin Air | Aptitude | 60 s | Prochaine action sans PM (2 charges) |
| 60 | Tétragramme | Tetragrammaton | Aptitude | 60 s | Soin mono-cible (700), 2 charges dès 98 |
| 64 | Giga Terre | Stone IV | Sort | 2,5 s | Attaque (260) |
| 66 | Faveur divine | Divine Benison | Aptitude | 30 s | Barrière (500, 15 s) sur un allié ; 2 charges dès 88 |
| 70 | Indulgence plénière | Plenary Indulgence | Aptitude | 60 s | Alliés proches −10 % de dégâts 10 s ; soins de zone GCD soignent un peu plus |
| 72 | Lumen | Dia | Sort | 2,5 s | Attaque (85) + dégâts sur la durée (85, 30 s) |
| 72 | Chatoiement | Glare | Sort | 2,5 s | Attaque (290) |
| 74 | Offrande de misère | Afflatus Misery | Sort | 2,5 s | Attaque de zone (1400, réduite après la 1re cible) ; demande un Lys de sang prêt |
| 76 | Offrande de ravissement | Afflatus Rapture | Sort | 2,5 s | Soin de zone (400), 0 PM, consomme un Lys |
| 80 | Tempérance | Temperance | Aptitude | 120 s | +20 % de soins, −10 % de dégâts subis pour le groupe (20 s) |
| 82 | Méga Chatoiement | Glare III | Sort | 2,5 s | Attaque (350), sort de remplissage |
| 82 | Méga Miracle | Holy III | Sort | 2,5 s | Dégâts de zone (150) + étourdissement |
| 86 | Aquavoile | Aquaveil | Aptitude | 60 s | −15 % de dégâts subis sur une cible (8 s) |
| 90 | Tintinnabule | Liturgy of the Bell | Aptitude | 180 s | Cloche de 20 s qui soigne le groupe quand vous êtes touché |
| 92 | Giga Chatoiement | Glare IV | Sort | 2,5 s | Attaque de zone (640), 0 PM, via Présence d'esprit |
| 96 | Méga Médica | Medica III | Sort | 2,5 s | Soin de zone (250) + soin sur la durée (175) |
| 100 | Caresse divine | Divine Caress | Aptitude | 1 s | Barrière de groupe (400) puis soin sur la durée ; vient de Tempérance |

## Traits importants
- 20 Efficacité des actions augmentée : +10 % de soins et dégâts de base ; 40 : +30 % `[O]`
- 52 **Secret des Lys** : un Lys toutes les 20 s en combat, 3 au maximum `[O]`
- 74 Offrande de réconfort améliorée : nourrit les Lys de sang `[O]`
- 78 Asile amélioré : Asile donne aussi +10 % de soins reçus `[O]`
- 82 Maîtrises de Chatoiement et de Miracle (remplacements par les versions III) `[O]`
- 85 Magie curative améliorée : soins plus puissants `[O]`
- 88 Faveur divine améliorée : deuxième charge `[O]`
- 92 Présence d'esprit améliorée : 3 Giga Chatoiement `[O]`
- 94 Actions améliorées + Magie prompte améliorée (rôle, recharge 40 s) `[O]`
- 98 Tétragramme amélioré : deuxième charge `[O]`
- 100 Tempérance améliorée : donne Caresse divine `[O]`

## Jauge : la Canne des soins `[O]`
- **Lys** : un toutes les 20 s en combat (3 maximum). Offrande de réconfort et Offrande de ravissement en consomment un.
- **Lys de sang** : chaque Lys dépensé en fait avancer un ; à 3, Offrande de misère devient disponible.
- Conséquence : les soins à Lys sont gratuits en PM et fabriquent une attaque. Voir [[game.jobs.mage-blanc.rotation]].
