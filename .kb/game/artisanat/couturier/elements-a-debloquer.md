---
id: game.artisanat.couturier.elements-a-debloquer
titre: "Couturier — quêtes de classe, livres de maître et livraisons"
type: fiche
resume: "Chaîne de classe de Redolent Rose jusqu'à « Elle veut juste une dernière danse » (niveau 70), puis livraisons Crystarium, Studium et Wachumeqimeqi."
tags: ["couturier", "quetes-de-classe", "livraisons", "maitre"]
publics: ["reprise", "extension"]
patch: "7.58"
maj: 2026-12-06
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/artisanat.md#quetes-de-classe
  - sources/game/artisanat.md#livraisons-de-fonction
  - sources/game/artisanat.md#recettes-de-maitre
  - sources/game/artisanat.md#verification-xivapi-du-2026-12-06
  - sources/game/actions-xivapi/quetes-de-classe.csv
  - sources/game/actions-xivapi/couturier.csv
liens: ["game.artisanat.couturier.deblocage", "game.artisanat.general.actions-communes", "game.artisanat.general.assignats-artisan", "game.artisanat.general.recettes-de-maitre", "game.artisanat.general.specialisation"]
---
Contexte : tout ce que le Couturier peut débloquer au-delà du niveau 1. Noms, PNJ et coordonnées lus dans les données du jeu (XIVAPI v2, 7.58x1, 2026-12-06) [O] ; liste complète des quêtes de classe dans `sources/game/actions-xivapi/quetes-de-classe.csv`.

## Quêtes de classe (niveau 1 à 70)
Vingt et une quêtes après l'entrée en guilde (voir [[game.artisanat.couturier.deblocage]]). Enchaînement des PNJ : Redolent Rose (1 à 50), puis Averil (53 à 60), puis Redolent Rose (60 à 63), puis Keimei (65 à 70). [O]

| Niv. | Quête | PNJ | Rôle |
|---|---|---|---|
| 1 | *De fil en aiguille* (*My First Needle*) | Redolent Rose (Ul'dah - Faubourg de Thal X:14.4 Y:13.2) | première quête (extension A Realm Reborn) |
| 50 | *Tendances ishgardaises* (*The Social Knitwork*) | Redolent Rose (Ul'dah - Faubourg de Thal X:14.4 Y:13.2) | première quête de l'extension Heavensward |
| 60 | *Invités de la marque* (*When East Meets West*) | Redolent Rose (Ul'dah - Faubourg de Thal X:14.4 Y:13.2) | première quête de l'extension Stormblood |
| 63 | *L'effet Kotocho* (*The Butterfly Effect*) | Redolent Rose (Ul'dah - Faubourg de Thal X:14.4 Y:13.2) | débloque le trait Examen des matériaux (*Quality Assurance*) |
| 65 | *Kotocho de lumière* (*The Crane's Caveat*) | Keimei (Kugane X:11.1 Y:8.3) | débloque l'action Manipulation |
| 70 | *Elle veut juste une dernière danse* (*Send Me an Angel*) | Keimei (Kugane X:11.1 Y:8.3) | dernière quête de classe |

- Il n'y a **aucune quête de classe au-dessus du niveau 70** dans le journal du jeu (catégorie « Weaver Quests ») [O]. Les trois quêtes « New Game Plus : Couturier - Part 1, 2, 3 » citées par le wiki n'ont pas été retrouvées sous ce nom dans la feuille des quêtes [?].
- Les actions de synthèse, leurs niveaux et leurs coûts (identiques pour les huit métiers) : [[game.artisanat.general.actions-communes]] ; la liste des actions et traits du Couturier est dans `sources/game/actions-xivapi/couturier.csv`.

## Livraisons de fonction (Menuisier, Tanneur, Couturier)
Ordre du jeu : une quête d'ouverture par extension, puis des remises de plus en plus difficiles auprès du PNJ du métier.

| Extension | Quête d'ouverture | PNJ du métier | Niveaux |
|---|---|---|---|
| Crystarium | *La halle du Juste* (*The Crystalline Mean*) (Katliss, Cristarium X:11.1 Y:8.5, niv. 70) | Thiuna, X:11.5 Y:8.5 | 70, 73, 75, 78, 80 |
| Studium (Vieille Sharlayan) | *Les requêtes de l'académie de magie* (*The Faculty*) (Qih Aliapoh, X:4.1 Y:9.4, niv. 80) | Jude, X:4.2 Y:9.2 | 80, 83, 85, 88, 90 |
| Wachumeqimeqi (Tuliyollal) | *Wachumeqimeqi, le bazar aux Mille Perles* (*Wrought in Wachumeqimeqi*) (Ropli, X:16.2 Y:11.2, niv. 90) | Pameka (*Epistles by Pameka*), X:16.7 Y:11.4 | 90, 93, 95, 98, 100 |

Facettes : Crafting (Crystarium), Astronomy (Studium) [R] (noms des facettes : wiki, non traduits). Chaque remise est unique ; les paliers à plusieurs objets (collectionnables à Studium et Wachumeqimeqi) alternent avec des remises d'un seul objet HQ (Crystarium 75 et 80, Studium 85 et 90, Wachumeqimeqi 95 et 100). [R] Niveaux 80, 83, 85, 88, 90 (Studium) et 90, 93, 95, 98, 100 (Wachumeqimeqi) confirmés par les quêtes du PNJ ; Crystarium : 70, 75 et 80 vus, les niveaux 73 et 78 restent du wiki [R]. Récompenses : XP, gils, assignats mauves : [[game.artisanat.general.assignats-artisan]].
Prérequis : *La halle du Juste* exige *La résolution de Cristarium* (*The Crystarium's Resolve*, niveau 72) ; *Les requêtes de l'académie de magie* exige *Cours particulier* (*Sound the Bell, School's In*, niveau 82) ; *Wachumeqimeqi, le bazar aux Mille Perles* exige *L'épreuve du pot* (*The Feat of Pots*, niveau 92) [O].

## Livres de maître
Voir [[game.artisanat.general.recettes-de-maitre]] : les tomes se nomment *Couture experte* suivi d'un numéro (I à XII) ; les tomes I et II sont chez Talan (Mor Dhona), les suivants en assignats mauves ; XI et XII pour le niveau 100 [R].

## Spécialisation
Cristal d'artisan dès le niveau 55 : [[game.artisanat.general.specialisation]].
