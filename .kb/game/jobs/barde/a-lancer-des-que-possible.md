---
id: game.jobs.barde.a-lancer-des-que-possible
titre: "Barde — actions à lancer dès qu'elles sont prêtes"
type: fiche
resume: "Chants, Flèche empyréenne, Tir crève-cœur et poisons se lancent dès qu'ils sont disponibles, sauf cas précis."
tags: [barde, priorites, oGCD]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: R
perime_apres: 2027-02-19
sources:
  - sources/game/jobs-distance-physique.md#barde
liens: [game.jobs.barde.a-garder]
---
Contexte : actions du Barde qu'on ne retient pas ; celles à réserver sont dans [[game.jobs.barde.a-garder]]. Source principale : The Balance, Bard Basic Guide, patch 7.4 `[R]`.

| Action | Pourquoi | Étiquette |
|---|---|---|
| Un chant, toujours | Un chant actif en permanence maintient les bonus de groupe ; passer au suivant à la fin | `[R]` |
| Flèche empyréenne (54) | Recharge de 15 s ; la viser toutes les 15 s ; elle déclenche l'Inspiration poétique | `[R]` |
| Tir crève-cœur / Hémorragie (92 / 12) | 3 charges ; ne pas laisser les 3 charges pleines, elles ne se rechargent plus | `[R]` `[M]` |
| Ton parfait à 3 degrés | Dépenser à 3 degrés pour le maximum ; vider avant la fin du menuet | `[R]` |
| Poisons : Mâchoires de fer (56) | Relancer quand il reste 4 à 7 s aux poisons | `[R]` |
| Flèche rayonnante (70) | Lancer dès qu'elle est disponible, sans la garder | `[R]` |
| Tir éclatant (76) | Tir de base : environ 90 % des GCD | `[R]` |
| Trait alpha et Flèche explosive (80, 86) | Vers le milieu de la Ballade, ou plus tôt si la jauge atteint 100 | `[R]` |

## Erreurs à éviter

- Laisser une charge de Tir crève-cœur déborder `[R]` `[M]`.
- Attendre trop longtemps un chant : un trou de chant coûte plus qu'un tir manqué `[M]`.
- Les actions de buff de groupe à 120 s suivent la fenêtre de 2 minutes : voir [[game.jobs.barde.a-garder]].
