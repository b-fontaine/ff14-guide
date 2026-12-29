---
id: game.artisanat.cuisinier.elements-a-debloquer
titre: "Cuisinier — quêtes de classe, livres de maître et livraisons"
type: fiche
resume: "Chaîne de classe de Lyngsath jusqu'à « Identité culturo-culinaire » (niveau 70), puis livraisons de Cristarium, de l'académie de magie et de Wachumeqimeqi."
tags: ["cuisinier", "quetes-de-classe", "livraisons", "maitre"]
publics: ["reprise", "extension"]
patch: "7.58"
maj: 2026-12-29
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/artisanat.md#quetes-de-classe
  - sources/game/artisanat.md#livraisons-de-fonction
  - sources/game/artisanat.md#recettes-de-maitre
  - sources/game/artisanat.md#verification-xivapi-du-2026-12-06
  - sources/game/actions-xivapi/quetes-de-classe.csv
  - sources/game/actions-xivapi/cuisinier.csv
  - sources/game/audit-artisanat.md#metiers
liens: ["game.artisanat.cuisinier.deblocage", "game.artisanat.general.actions-communes", "game.artisanat.general.assignats-artisan", "game.artisanat.general.recettes-de-maitre", "game.artisanat.general.specialisation"]
---
Contexte : tout ce que le Cuisinier peut débloquer au-delà du niveau 1. Noms, PNJ et coordonnées lus dans les données du jeu (XIVAPI v2, 7.58x1, 2026-12-06) [O] ; liste complète des quêtes de classe dans `sources/game/actions-xivapi/quetes-de-classe.csv`.

## Quêtes de classe (niveau 1 à 70)
Vingt et une quêtes après l'entrée en guilde (voir [[game.artisanat.cuisinier.deblocage]]). Enchaînement des PNJ : Lyngsath (1 à 50), puis Melkoko (53 à 60), puis Lyngsath (60), puis Raulf (63 à 70). [O]

| Niv. | Quête | PNJ | Rôle |
|---|---|---|---|
| 1 | *Une recette au poil* (*My First Skillet*) | Lyngsath (Limsa Lominsa - Le Tillac X:10.2 Y:8.2) | première quête (extension A Realm Reborn) |
| 50 | *Mettre du piquant dans sa vie* (*Wait on Me*) | Lyngsath (Limsa Lominsa - Le Tillac X:10.2 Y:8.2) | première quête de l'extension Heavensward |
| 60 | *À la découverte des saveurs orientales* (*Flavors of the Far East*) | Lyngsath (Limsa Lominsa - Le Tillac X:10.2 Y:8.2) | première quête de l'extension Stormblood |
| 63 | *Le pain des Domiens* (*Rice to the Occasion*) | Raulf (Mor Dhona X:22.1 Y:5.0) | débloque le trait Examen des matériaux (*Quality Assurance*) |
| 65 | *Une faim en queue de poisson* (*A Broth from the Brine*) | Raulf (Mor Dhona X:22.1 Y:5.0) | débloque l'action Manipulation |
| 70 | *Identité culturo-culinaire* (*The Way to a Father's Heart*) | Raulf (Mor Dhona X:22.2 Y:5.0) | dernière quête de classe |

- Il n'y a **aucune quête de classe au-dessus du niveau 70** dans le journal du jeu (catégorie « Quêtes de cuisinier », *Culinarian Quests*) [O]. Les « New Game Plus : Culinarian - Part 1, 2, 3 » du wiki ne sont pas des quêtes : ce sont les trois chapitres « Quêtes de cuisinier - 1er chapitre », « 2e chapitre » et « 3e chapitre » du menu Nouvelle partie + (*New Game+*), lus dans la feuille `QuestRedoChapterUI` [O].
- Les actions de synthèse, leurs niveaux et leurs coûts (identiques pour les huit métiers) : [[game.artisanat.general.actions-communes]] ; la liste des actions et traits du Cuisinier est dans `sources/game/actions-xivapi/cuisinier.csv`.

## Livraisons de fonction (Alchimiste, Cuisinier)
Ordre du jeu : une quête d'ouverture par extension, puis des remises de plus en plus difficiles auprès du PNJ du métier.

| Extension | Quête d'ouverture | PNJ du métier | Niveaux |
|---|---|---|---|
| Cristarium (*The Crystarium*) | *La halle du Juste* (*The Crystalline Mean*) (Katliss, Cristarium X:11.1 Y:8.5, niv. 70) | Bethric, X:10.9 Y:8.6 | 70, 73, 75, 78, 80 |
| Académie de magie (*The Studium*, Vieille Sharlayan) | *Les requêtes de l'académie de magie* (*The Faculty*) (Qih Aliapoh, X:4.1 Y:9.4, niv. 80) | Debroye, X:4.3 Y:9.3 | 80, 83, 85, 88, 90 |
| Bazar aux Mille Perles (*Wachumeqimeqi*, Tuliyollal) | *Wachumeqimeqi, le bazar aux Mille Perles* (*Wrought in Wachumeqimeqi*) (Ropli, X:16.2 Y:11.2, niv. 90) | Xeerol Ja (bar à jus de Xeerol Ja, *Xeerol Ja Juicecraft*), X:16.5 Y:11.0 | 90, 93, 95, 98, 100 |

Groupes de métiers : « préparateurs » (*Facet of Nourishing*) à Cristarium, département de médecine (*Faculty of Medicine*) à l'académie de magie (noms lus dans les catégories de quêtes du jeu, feuilles `JournalGenre` et `QuestRedoChapterUI` ; rattachement des métiers à chaque groupe lu dans la classe requise d'une quête du groupe, feuille `Quest`) [O]. Chaque remise est unique ; les paliers à plusieurs objets (collectionnables à l'académie de magie et à Wachumeqimeqi) alternent avec des remises d'un seul objet HQ (Cristarium 75 et 80, académie de magie 85 et 90, Wachumeqimeqi 95 et 100). [R] Niveaux 80, 83, 85, 88, 90 (académie de magie) et 90, 93, 95, 98, 100 (Wachumeqimeqi) confirmés par les quêtes du PNJ ; Cristarium : 70, 75 et 80 vus, les niveaux 73 et 78 restent du wiki [R]. Récompenses : XP, gils, assignats mauves : [[game.artisanat.general.assignats-artisan]].
Prérequis : *La halle du Juste* exige *La résolution de Cristarium* (*The Crystarium's Resolve*, niveau 72) ; *Les requêtes de l'académie de magie* exige *Cours particulier* (*Sound the Bell, School's In*, niveau 82) ; *Wachumeqimeqi, le bazar aux Mille Perles* exige *L'épreuve du pot* (*The Feat of Pots*, niveau 92) [O].

## Livres de maître
Voir [[game.artisanat.general.recettes-de-maitre]] : les tomes se nomment *Cuisine experte* suivi d'un numéro (I à XII) ; les tomes I et II sont chez Talan (Mor Dhona), les suivants en assignats mauves ; XI et XII pour le niveau 100 [R].

## Spécialisation
Cristal d'artisan dès le niveau 55 : [[game.artisanat.general.specialisation]].
