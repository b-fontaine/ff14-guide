---
id: game.jobs.ninja.mudras-ninjutsu
titre: Ninja — mudrâs et ninjutsu
type: reference
resume: Tableau des ninjutsu du Ninja et des mudrâs à enchaîner pour chacun ; seule la dernière mudrâ compte.
tags: [ninja, ninjutsu, mudra]
publics: [reprise, niveau-max, tous]
patch: '7.58'
maj: '2026-12-28'
fiabilite: O
sources: [sources/game/jobs-melee-a.md#ninja, sources/game/actions-xivapi/ninja.csv]
liens: [game.jobs.ninja.competences-1-50, game.jobs.ninja.carrefour, game.jobs.ninja.a-lancer-des-que-possible, game.jobs.ninja.rotation]
---
Contexte : le Ninja (*Ninja*) lance un ninjutsu en pressant une séquence de mudrâs (Ten, Chi, Jin) puis le bouton Ninjutsu ; voir [[game.jobs.ninja.competences-1-50]] pour les charges (2 charges, recharge 20 s ; une charge par ninjutsu, voir « Règles »). Source : Guide des jobs FR [O] ; noms anglais, niveaux, types et recharges `[O]` (données du jeu, XIVAPI v2, patch 7.58). Fiche d'ensemble : [[game.jobs.ninja.carrefour]].

| Niv. | Ninjutsu FR (EN) | Mudrâs | Effet |
|---|---|---|---|
| 30 | Fûma Shuriken (*Fuma Shuriken*) | une seule : Ten, Chi ou Jin | Distance, 500 |
| 35 | Katon (*Katon*) | Chi → Ten ou Jin → Ten | Zone feu, 350 |
| 35 | Raiton (*Raiton*) | Ten → Chi ou Jin → Chi | Foudre, 740 ; donne Technique de Raijû |
| 45 | Hyôton (*Hyoton*) | Ten → Jin ou Chi → Jin | Glace, 350 ; Entrave |
| 45 | Fûton (*Huton*) | Jin → Chi → Ten ou Chi → Jin → Ten | Zone vent, 240 ; Camouflage shinobi |
| 45 | Doton (*Doton*) | Ten → Jin → Chi ou Jin → Ten → Chi | Zone terre (18 s), 80 ; Pesanteur 40 % |
| 45 | Suiton (*Suiton*) | Ten → Chi → Jin ou Chi → Ten → Jin | Eau, 580 ; Camouflage shinobi |
| 76 | Gôka Mekkyaku (*Goka Mekkyaku*) | comme Katon, sous Kassatsu | Zone feu, 850 |
| 76 | Hyôshô Ranryû (*Hyosho Ranryu*) | comme Hyôton, sous Kassatsu | Glace, 1300 |

## Règles [O] [R]
- Seule la **dernière mudrâ** détermine le ninjutsu (The Balance) ; ne pas lancer une autre action entre les mudrâs et le ninjutsu, sinon la séquence échoue.
- **Une charge par ninjutsu, pas par mudrâ** : seule la première mudrâ de la séquence consomme une charge (Ten, Chi, Jin : recharge 20 s, 2 charges). Les mudrâs suivantes sont des versions sans charge (recharge 0,5 s) [O]. Sous Kassatsu, on lance un ninjutsu sans tenir compte de la recharge des mudrâs, pendant 15 s [O].
- Compter environ trois ninjutsu par minute (20 s de recharge), un quatrième avec Kassatsu [R].
- Dissimulation rend les charges de mudrâ hors combat [O].
- Un ninjutsu à une mudrâ (Fûma Shuriken) déclenche aussi les recharges [O].

## À retenir pour un débutant [M]
Commencer par Fûma Shuriken (une mudrâ), puis Raiton (deux mudrâs) ; ajouter Suiton (trois mudrâs) quand c'est confortable.

Voir [[game.jobs.ninja.a-lancer-des-que-possible]] et [[game.jobs.ninja.rotation]].
