---
id: game.jobs.erudit.competences-51-100
titre: "Érudit — actions des niveaux 51 à 100, traits, jauges et fée"
type: reference
resume: "Table des actions de l'Érudit de 52 à 100, traits clés, jauge d'éther féerique et actions de la fée."
tags: [érudit, actions, niveau-51-100, traits, jauge, fée]
publics: [reprise, niveau-max]
patch: "7.58"
maj: 2026-12-28
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/jobs-soigneurs.md#erudit
  - https://fr.finalfantasyxiv.com/jobguide/scholar/
  - https://www.thebalanceffxiv.com/jobs/healers/scholar/basic-guide/
  - https://www.thebalanceffxiv.com/jobs/healers/scholar/leveling-guide/
  - sources/game/actions-xivapi/erudit.csv
liens: [game.jobs.erudit.competences-1-50, game.jobs.erudit.rotation]
---

Contexte : actions de l'Érudit (soigneur) à partir du niveau 52. Début : [[game.jobs.erudit.competences-1-50]].

Niveaux, noms français, recharges : `[O]` (Guide des jobs FR, lu le 2026-12-06). Noms anglais, niveaux, types et recharges `[O]` (données du jeu, XIVAPI v2, patch 7.58). Effets résumés, valeurs du niveau 100.

| Niv. | Nom FR | Nom EN | Type | Recharge | Effet |
|---|---|---|---|---|---|
| 52 | Traité de la persévérance | Indomitability | Aptitude | 30 s | Soin de zone (400), consomme un éther |
| 54 | Loi de l'ébullition | Broil | Sort | 2,5 s | Attaque (220) ; remplace Ruine |
| 56 | Stratagème du déploiement | Deployment Tactics | Aptitude | 90 s (120 s avant le niv. 88) | Partage le bouclier Réconfort avec les alliés proches |
| 58 | Stratagème de l'urgence | Emergency Tactics | Aptitude | 15 s | Le bouclier du prochain soin devient du soin. Au niveau 100, Séraphisme réinitialise sa recharge et la réduit à 1 s : c'est la seconde version de l'action (recharge 1 s) que montrent les données du jeu `[O]` |
| 60 | Dissipation | Dissipation | Aptitude | 180 s | Renvoie la fée : charges d'éther complètes, +20 % de soins (30 s) |
| 62 | Traité de l'excogitation | Excogitation | Aptitude | 45 s | Soin automatique de 800 quand la cible passe sous un seuil |
| 64 | Loi de l'ébullition II | Broil II | Sort | 2,5 s | Attaque (240) |
| 66 | Stratagèmes entrelacés | Chain Stratagem | Aptitude | 120 s | Cible : +10 % de critique 20 s ; donne Impaction venimeuse (dès 92) |
| 70 | Pacte d'éther | Aetherpact | Aptitude | 3 s | La fée soigne une cible en continu (Union féerique), coûte 10 d'éther féerique |
| 70 | Défait union | Dissolve Union | Aptitude | 1 s | Met fin à l'Union féerique |
| 72 | Loi de l'infection | Biolysis | Sort | 2,5 s | Dégâts sur la durée (85, 30 s) |
| 72 | Loi de l'ébullition III | Broil III | Sort | 2,5 s | Attaque (255) |
| 74 | Récitation | Recitation | Aptitude | 60 s (90 s avant le niv. 98) | Prochain Traité : critique garanti, sans coût |
| 76 | Bénédiction féérique | Fey Blessing | Aptitude | 60 s | La fée soigne le groupe (320) |
| 80 | Invocation Séraphin | Summon Seraph | Aptitude | 120 s | Renvoie la fée, appelle Séraphin 22 s |
| 80 | Dictame | Consolation | Aptitude | 30 s | Séraphin soigne (250) + bouclier ; 2 charges |
| 82 | Loi de l'ébullition IV | Broil IV | Sort | 2,5 s | Attaque (320), remplissage |
| 82 | Loi de la guerre II | Art of War II | Sort | 2,5 s | Dégâts de zone (180) |
| 86 | Loi de la protraction | Protraction | Aptitude | 60 s | +10 % de PV max et de soins reçus (10 s) + soin de 10 % |
| 90 | Thèse fluidique | Expedient | Aptitude | 120 s | Groupe : vitesse accrue 10 s, −10 % de dégâts 20 s |
| 92 | Impaction venimeuse | Baneful Impaction | Aptitude | 1 s | Dégâts sur la durée de zone (140, 15 s), via Stratagèmes entrelacés |
| 96 | Traité de l'exultation | Concitation | Sort | 2,5 s | Soin de zone + bouclier de 180 % ; remplace Traité du soulagement |
| 100 | Séraphisme | Seraphism | Aptitude | 180 s | Soins sur la durée (20 s) ; Traité du réconfort devient Manifestation, Traité de l'exultation devient Accession (instantanés) |
| 100 | Manifestation | Manifestation | Sort | 2,5 s | Soin (360) + bouclier ; avec Séraphisme |
| 100 | Accession | Accession | Sort | 2,5 s | Soin de zone (240) + bouclier ; avec Séraphisme |

## Traits importants `[O]`
- 54, 64, 72, 82 : maîtrises de Loi de l'ébullition (Ruine devient Loi de l'ébullition I à IV). 26 et 72 : Bactérie devient Loi de l'infection. 82 : Loi de la guerre II.
- 78 Dogme de survie amélioré : soigne aussi sur la durée. 85 Magie curative améliorée. 88 Stratagème du déploiement amélioré (90 s).
- 92 Stratagèmes entrelacés améliorés : donne Impaction venimeuse. 94 Actions améliorées + Magie prompte améliorée (rôle, 40 s). 96 Traité de l'exultation. 98 Récitation améliorée (60 s).

## Jauges
- **Flux d'éther** : charges d'éther (3), voir [[game.jobs.erudit.competences-1-50]].
- **Éther féerique** : se remplit quand un soin d'éther est utilisé avec la fée présente ; Pacte d'éther et Union féerique le vident (10 par tick). Séraphin ajoute un compte à rebours. `[O]` `[R]`

## La fée `[O]`
| Niv. | Action de la fée (FR / EN `[O]`) | Effet |
|---|---|---|
| 1 | Embrassement (*Embrace*) | Soin automatique (180) en mode Défendre |
| 20 | Murmure de l'aurore (*Whispering Dawn*) | Soin de groupe sur la durée |
| 40 | Illumination féérique (*Fey Illumination*) | +10 % de soins reçus |
| 70 | Union féerique (*Fey Union*) | Soin continu sur une cible, consomme l'éther féerique |
| 76 | Bénédiction féérique (*Fey Blessing*) | Soin de zone (320) |
| 80 | Voile séraphique (*Seraphic Veil*), Murmure des anges (*Angel's Whisper*), Illumination séraphique (*Seraphic Illumination*), Dictame (*Consolation*) | Versions de Séraphin ; bouclier de 100 % |

Ordres de la fée : Renvoyer, Suivre, Se placer, Attendre, Défendre, Passif. `[O]`
Voir [[game.jobs.erudit.rotation]] pour son emploi.
