---
id: game.artisanat.menuisier.deblocage
titre: "Menuisier — comment le débloquer"
type: pas-a-pas
resume: "Parler à Corgg à Nouvelle Gridania (X:10.8 Y:12.2) : deux quêtes de niveau 1 ouvrent le Menuisier, sans condition de quête dans les données du jeu."
tags: ["menuisier", "deblocage", "guilde", "artisanat"]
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
liens: ["game.artisanat.general.carrefour", "game.artisanat.general.fonctionnement", "game.artisanat.menuisier.elements-a-debloquer"]
---
Contexte : se faire accepter à la guilde des menuisiers pour devenir Menuisier (*Carpenter*). Noms de quêtes, PNJ, lieux et coordonnées lus dans les données du jeu (XIVAPI v2, feuille `Quest`, version 7.58x1, 2026-12-06) [O].

## Condition
Le PNJ de la guilde propose la première quête à tout joueur : la quête a le niveau 1 et aucune quête préalable dans les données [O]. Les pages du Console Games Wiki exigent en plus d'avoir fini la quête de niveau 10 d'une classe de départ (« Disciple de la guerre ou de la magie ») [R] ; cette condition n'apparaît pas dans la feuille des quêtes, elle est donc `[?]` (probablement imposée par ailleurs).

## Étapes
1. Aller à Nouvelle Gridania, parler à **Corgg** (X:10.8 Y:12.2). [O]
2. Quête *Premiers pas à la guilde des menuisiers* (*So You Want to Be a Carpenter*) (niveau 1) : accepter ; elle s'achève en parlant au PNJ. [O]
3. Quête *La voie de la menuiserie* (*Way of the Carpenter*) (niveau 1, même PNJ) : débloque le Menuisier ; récompenses lues dans le jeu (feuille `Quest`) : une Scie usée (*Weathered Saw*) et 115 gils [O] ; 100 XP d'après le wiki [R].
4. La chaîne de classe continue avec Beatin (Nouvelle Gridania X:10.4 Y:12.4), première quête *Connaître le bois* (*My First Saw*) : [[game.artisanat.menuisier.elements-a-debloquer]].

## Repères
- Guilde : guilde des menuisiers, Nouvelle Gridania ; le PNJ ci-dessus est dans le bâtiment de la guilde, ses coordonnées sont celles de la carte de la ville [O].
- Menuisier : guilde X:10.6 Y:12.3 (wiki) [R] ; Beatin porte le titre « Maître de guilde » (*Guildmaster* ; le wiki dit *Timbermaster*) et Ferreol celui de « Produits de guilde » (*Guild Supplier*) [O] (feuille `ENpcResident`) ; Beatin donne la suite de la chaîne de classe.
- Plusieurs métiers sont réunis dans la même ville : voir [[game.artisanat.general.fonctionnement]] pour comprendre ce qu'on y fait.
- Il n'y a pas de limite à un seul métier : un personnage peut tous les prendre. Vue d'ensemble : [[game.artisanat.general.carrefour]].
