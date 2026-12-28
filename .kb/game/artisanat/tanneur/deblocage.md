---
id: game.artisanat.tanneur.deblocage
titre: "Tanneur — comment le débloquer"
type: pas-a-pas
resume: "Parler à Randall à Vieille Gridania (X:12.6 Y:8.3) : deux quêtes de niveau 1 ouvrent le Tanneur, sans condition de quête dans les données du jeu."
tags: ["tanneur", "deblocage", "guilde", "artisanat"]
publics: ["essai", "reprise", "enfants"]
patch: "7.58"
maj: 2026-12-29
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/artisanat.md#deblocage
  - sources/game/artisanat.md#verification-xivapi-du-2026-12-06
  - sources/game/actions-xivapi/quetes-de-classe.csv
  - sources/game/audit-artisanat.md#metiers
liens: ["game.artisanat.general.carrefour", "game.artisanat.general.fonctionnement", "game.artisanat.tanneur.elements-a-debloquer"]
---
Contexte : se faire accepter à la guilde des tanneurs pour devenir Tanneur (*Leatherworker*). Noms de quêtes, PNJ, lieux et coordonnées lus dans les données du jeu (XIVAPI v2, feuille `Quest`, version 7.58x1, 2026-12-06) [O].

## Condition
Le PNJ de la guilde propose la première quête à tout joueur : la quête a le niveau 1 et aucune quête préalable dans les données [O]. Les pages du Console Games Wiki exigent en plus d'avoir fini la quête de niveau 10 d'une classe de départ (« Disciple de la guerre ou de la magie ») [R] ; cette condition n'apparaît pas dans la feuille des quêtes, elle est donc `[?]` (probablement imposée par ailleurs).

## Étapes
1. Aller à Vieille Gridania, parler à **Randall** (X:12.6 Y:8.3). [O]
2. Quête *Premiers pas à la guilde des tanneurs* (*So You Want to Be a Leatherworker*) (niveau 1) : accepter ; elle s'achève en parlant au PNJ. [O]
3. Quête *La voie de la tannerie* (*Way of the Leatherworker*) (niveau 1, même PNJ) : débloque le Tanneur ; récompenses lues dans le jeu (feuille `Quest`) : un Couteau à pied usé (*Weathered Head Knife*) et 115 gils [O] ; 100 XP d'après le wiki [R].
4. La chaîne de classe continue avec Geva (Vieille Gridania X:12.7 Y:7.9), première quête *Jouer du couteau* (*My First Head Knife*) : [[game.artisanat.tanneur.elements-a-debloquer]].

## Repères
- Guilde : guilde des tanneurs, Vieille Gridania ; le PNJ ci-dessus est dans le bâtiment de la guilde, ses coordonnées sont celles de la carte de la ville [O].
- Plusieurs métiers sont réunis dans la même ville : voir [[game.artisanat.general.fonctionnement]] pour comprendre ce qu'on y fait.
- Il n'y a pas de limite à un seul métier : un personnage peut tous les prendre. Vue d'ensemble : [[game.artisanat.general.carrefour]].
