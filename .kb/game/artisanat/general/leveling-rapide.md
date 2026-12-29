---
id: game.artisanat.general.leveling-rapide
titre: "Artisanat — monter un métier de 1 à 100"
type: pas-a-pas
resume: "Combiner mandats, Exploration cosmique (10-100), Reconstruction d'Ishgard (20-80), objets collectionnables (50+), peuples alliés et livraisons."
tags: ["artisanat", "leveling", "xp", "1-100"]
publics: ["essai", "reprise", "extension"]
patch: "7.58"
maj: 2026-12-29
fiabilite: R
perime_apres: 2027-02-19
sources:
  - sources/game/artisanat.md#leveling
  - sources/game/artisanat.md#livraisons-de-fonction
  - sources/recherche/2026-12-06-rapport-deep-research.md#A09
  - sources/game/artisanat.md#verification-xivapi-du-2026-12-06
  - sources/game/audit-artisanat.md#general
liens: ["game.artisanat.general.assignats-artisan", "game.artisanat.general.manuels-xp-et-nourriture", "game.artisanat.livraisons-personnalisees.carrefour", "game.artisanat.menuisier.elements-a-debloquer", "game.recolte.general.carrefour", "game.systemes.carnets-hebdomadaires.carrefour", "game.systemes.exploration-cosmique.carrefour", "game.systemes.grandes-compagnies.carrefour", "game.systemes.mandats.carrefour", "game.systemes.quetes-tribales.carrefour", "game.systemes.restauration-ishgard.carrefour"]
---
Contexte : méthodes pour monter un métier de la main, par palier. Source principale : Console Games Wiki [R], guide de leveling lu le 2026-12-06 ; Icy Veins (guide 7.4) était illisible.

| Palier | Méthode | À savoir |
|---|---|---|
| dès 1 | quêtes de classe | XP facile, ne pas prendre de retard : [[game.artisanat.menuisier.elements-a-debloquer]] (même logique pour les autres métiers) |
| dès le début | mandats | aléatoire sous 60 : [[game.systemes.mandats.carrefour]] |
| 10-100 | Exploration cosmique | quête d'entrée *Un projet d'envergure cosmique* (*A Cosmic Homecoming*, niveau 10, Namingway, Vieille Sharlayan X:12.7 Y:13.6, prérequis : le scénario Endwalker) [O] ; matériaux fournis, 10 à 50 en moins d'une heure, plus lent après 50 puis 90 : [[game.systemes.exploration-cosmique.carrefour]] |
| 15+ | Carnet d'objectifs (*Challenge Log*) | quête *Un carnet oublié* (*Rising to the Challenge*, niveau 15, I'tolwann, Limsa Lominsa - Le Tillac X:11.5 Y:11.0 [O]) : [[game.systemes.carnets-hebdomadaires.carrefour]] |
| 20-80 | Reconstruction d'Ishgard (*Ishgardian Restoration*) | quête d'entrée de niveau 60 (voir plus bas) ; recettes dès le niveau 20 ; rapide mais cher ; objets collectionnables ; XP plafonnée à 1 000 par objet au-delà de 80 : [[game.systemes.restauration-ishgard.carrefour]] |
| 41+ | peuples alliés | jusqu'à 12 par jour, 3 par PNJ : [[game.systemes.quetes-tribales.carrefour]] |
| 50+ | objets collectionnables | quête *De nouvelles collections* (*Inscrutable Tastes*) : [[game.artisanat.general.assignats-artisan]] |
| 55+ | commandes spéciales (*Custom Deliveries*) | 12 par semaine ; niveau de déblocage du premier client : 55 dans le jeu `[O]` (le wiki disait 57) ; quête d'ouverture de niveau 60 : [[game.artisanat.livraisons-personnalisees.carrefour]] |
| 70-100 | livraisons de fonction | Livraisons de Cristarium (*Crystarium Deliveries*, 70-80), Livraisons de l'académie (*Studium Deliveries*, 80-90), Bazar aux Mille Perles (*Wachumeqimeqi*, 90-100) : un PNJ par groupe de métiers |
| tous | grande compagnie | une mission d'approvisionnement par jour et par métier : [[game.systemes.grandes-compagnies.carrefour]] |

## Reconstruction d'Ishgard : niveau 60 ou niveau 20 ?
Les deux chiffres sont justes et ne mesurent pas la même chose. La quête d'entrée *Un avenir couleur azur* (*Towards the Firmament*, annonce de recrutement, Ishgard - L'Assise X:9.8 Y:11.6) est une quête de **niveau 60**, ouverte à toutes les classes, qui exige *Un chant pour l'avenir* (*Litany of Peace*, Aymeric, niveau 60) [O]. Une fois la quête faite, les recettes de la Reconstruction commencent au niveau **20** du métier [R] (palier de recettes : wiki). Il faut donc un personnage ayant avancé dans le scénario de Heavensward ; le métier peut être de niveau 20.

## Livraisons de fonction (par groupe de métiers)
- **Cristarium** : quête *La halle du Juste* (*The Crystalline Mean*, Katliss, X:11.1 Y:8.5), niveau 70, prérequis *La résolution de Cristarium* (*The Crystarium's Resolve*, niveau 72) [O] ; le wiki ajoute *De nouvelles collections* (*Inscrutable Tastes*) [R]. Cinq groupes ; pour les artisans : « métallurgistes » (*Facet of Forging* : Forgeron, Armurier, Orfèvre), « façonniers » (*Facet of Crafting* : Menuisier, Tanneur, Couturier), « préparateurs » (*Facet of Nourishing* : Alchimiste, Cuisinier) ; noms des groupes lus dans les catégories de quêtes du jeu, répartition des métiers lue dans la classe requise d'une quête de chaque groupe [O]. Niveaux 70, 73, 75, 78, 80. [R]
- **Académie de magie** (*The Studium*) : quête *Les requêtes de l'académie de magie* (*The Faculty*, Qih Aliapoh, Vieille Sharlayan X:4.1 Y:9.4), niveau 80, prérequis *Cours particulier* (*Sound the Bell, School's In*, Krile, niveau 82) [O]. Pour les artisans : départements d'archéologie (Forgeron, Armurier, Orfèvre), d'astronomie (Menuisier, Tanneur, Couturier) et de médecine (Alchimiste, Cuisinier) (*Faculty of Archaeology*, *Astronomy*, *Medicine*) [O]. Niveaux 80, 83, 85, 88, 90. [R]
- **Bazar aux Mille Perles** (*Wachumeqimeqi*) : quête *Wachumeqimeqi, le bazar aux Mille Perles* (*Wrought in Wachumeqimeqi*, Ropli, Tuliyollal X:16.2 Y:11.2), niveau 90, prérequis *L'épreuve du pot* (*The Feat of Pots*, Koana, Kozama'uka, niveau 92) [O]. Niveaux 90, 93, 95, 98, 100. [R]
Les remises sont à usage unique, en objets collectionnables ou en objet HQ ; l'artisan fabrique lui-même. Détail par métier dans chaque note `elements-a-debloquer`.

## Ordre conseillé pour un joueur occasionnel
1. Quêtes de classe en continu. 2. Exploration cosmique pour 10-50 si on a Dawntrail et la quête de scénario Endwalker [R] (voir [[game.systemes.exploration-cosmique.carrefour]]). 3. Objets collectionnables dès 50. 4. Commandes spéciales chaque semaine. Avant : [[game.artisanat.general.manuels-xp-et-nourriture]]. Les matières premières viennent de [[game.recolte.general.carrefour]].
