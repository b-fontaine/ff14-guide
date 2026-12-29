---
id: game.artisanat.alchimiste.elements-a-debloquer
titre: "Alchimiste — quêtes de classe, livres de maître et livraisons"
type: fiche
resume: "Chaîne de classe de Severian jusqu'à « Par-delà la mort » (niveau 70), puis livraisons de Cristarium, de l'académie de magie et de Wachumeqimeqi."
tags: ["alchimiste", "quetes-de-classe", "livraisons", "maitre"]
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
  - sources/game/actions-xivapi/alchimiste.csv
  - sources/game/audit-artisanat.md#metiers
liens: ["game.artisanat.alchimiste.deblocage", "game.artisanat.general.actions-communes", "game.artisanat.general.assignats-artisan", "game.artisanat.general.recettes-de-maitre", "game.artisanat.general.specialisation"]
---
Contexte : tout ce que l'Alchimiste peut débloquer au-delà du niveau 1. Noms, PNJ et coordonnées lus dans les données du jeu (XIVAPI v2, 7.58x1, 2026-12-06) [O] ; liste complète des quêtes de classe dans `sources/game/actions-xivapi/quetes-de-classe.csv`.

## Quêtes de classe (niveau 1 à 70)
Vingt et une quêtes après l'entrée en guilde (voir [[game.artisanat.alchimiste.deblocage]]). Enchaînement des PNJ : Severian (1 à 50), puis Wiltwaek (53 à 60), puis Severian (60 à 65), puis Greinfarr (68), puis Popokkuli (70). [O]

| Niv. | Quête | PNJ | Rôle |
|---|---|---|---|
| 1 | *L'or liquide* (*My First Alembic*) | Severian (Ul'dah - Faubourg de Thal X:9.3 Y:13.7) | première quête (extension A Realm Reborn) |
| 50 | *Simple mais profond* (*Without a Trace*) | Severian (Ul'dah - Faubourg de Thal X:9.3 Y:13.7) | première quête de l'extension Heavensward |
| 60 | *Un cadavre dans le désert* (*Not Quite Dead Yet*) | Severian (Ul'dah - Faubourg de Thal X:9.3 Y:13.7) | première quête de l'extension Stormblood |
| 63 | *Dépasser les limites de la création* (*The Forbidden Blade*) | Severian (Ul'dah - Faubourg de Thal X:9.3 Y:13.7) | débloque le trait Examen des matériaux (*Quality Assurance*) |
| 65 | *L'orfèvre au bois dormant* (*Do Goldsmiths Dream of Gilded Sheep*) | Severian (Ul'dah - Faubourg de Thal X:9.3 Y:13.7) | débloque l'action Manipulation |
| 70 | *Par-delà la mort* (*A Love Beyond Lifetimes*) | Popokkuli (Ul'dah - Faubourg de Thal X:13.9 Y:10.8) | dernière quête de classe |

- Il n'y a **aucune quête de classe au-dessus du niveau 70** dans le journal du jeu (catégorie « Quêtes d'alchimiste », *Alchemist Quests*) [O]. Les « New Game Plus : Alchemist - Part 1, 2, 3 » du wiki ne sont pas des quêtes : ce sont les trois chapitres « Quêtes d'alchimiste - 1er chapitre », « 2e chapitre » et « 3e chapitre » du menu Nouvelle partie + (*New Game+*), lus dans la feuille `QuestRedoChapterUI` [O].
- Les actions de synthèse, leurs niveaux et leurs coûts (identiques pour les huit métiers) : [[game.artisanat.general.actions-communes]] ; la liste des actions et traits de l'Alchimiste est dans `sources/game/actions-xivapi/alchimiste.csv`.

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
Voir [[game.artisanat.general.recettes-de-maitre]] : les tomes se nomment *Alchimie experte* suivi d'un numéro (I à XII) ; les tomes I et II sont chez Talan (Mor Dhona), les suivants en assignats mauves ; XI et XII pour le niveau 100 [R].

## Spécialisation
Cristal d'artisan dès le niveau 55 : [[game.artisanat.general.specialisation]].
