---
id: game.artisanat.armurier.deblocage
titre: "Armurier — comment le débloquer"
type: pas-a-pas
resume: "Parler à G'wahnako à Limsa Lominsa - Le Tillac (X:10.2 Y:15.1) : deux quêtes de niveau 1 ouvrent l'Armurier, sans condition de quête dans les données du jeu."
tags: ["armurier", "deblocage", "guilde", "artisanat"]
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
liens: ["game.artisanat.armurier.elements-a-debloquer", "game.artisanat.general.carrefour", "game.artisanat.general.fonctionnement"]
---
Contexte : se faire accepter à la guilde des armuriers pour devenir Armurier (*Armorer*). Noms de quêtes, PNJ, lieux et coordonnées lus dans les données du jeu (XIVAPI v2, feuille `Quest`, version 7.58x1, 2026-12-06) [O].

## Condition
Le PNJ de la guilde propose la première quête à tout joueur : la quête a le niveau 1 et aucune quête préalable dans les données [O]. Les pages du Console Games Wiki exigent en plus d'avoir fini la quête de niveau 10 d'une classe de départ (« Disciple de la guerre ou de la magie ») [R] ; cette condition n'apparaît pas dans la feuille des quêtes, elle est donc `[?]` (probablement imposée par ailleurs).

## Étapes
1. Aller à Limsa Lominsa - Le Tillac, parler à **G'wahnako** (X:10.2 Y:15.1). [O]
2. Quête *Premiers pas à la guilde des armuriers* (*So You Want to Be an Armorer*) (niveau 1) : accepter ; elle s'achève en parlant au PNJ. [O]
3. Quête *La voie des plaques de métal* (*Way of the Armorer*) (niveau 1, même PNJ) : débloque l'Armurier ; récompenses lues dans le jeu (feuille `Quest`) : un Marteau à emboutir usé (*Weathered Doming Hammer*) et 115 gils [O] ; 100 XP d'après le wiki [R].
4. La chaîne de classe continue avec H'naanza (Limsa Lominsa - Le Tillac X:10.6 Y:15.4), première quête *Se forger un caractère de bronze* (*My First Doming Hammer*) : [[game.artisanat.armurier.elements-a-debloquer]].

## Repères
- Guilde : guilde des armuriers, Limsa Lominsa - Le Tillac ; le PNJ ci-dessus est dans le bâtiment de la guilde, ses coordonnées sont celles de la carte de la ville [O].
- Plusieurs métiers sont réunis dans la même ville : voir [[game.artisanat.general.fonctionnement]] pour comprendre ce qu'on y fait.
- Il n'y a pas de limite à un seul métier : un personnage peut tous les prendre. Vue d'ensemble : [[game.artisanat.general.carrefour]].
