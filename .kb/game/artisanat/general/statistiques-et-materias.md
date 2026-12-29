---
id: game.artisanat.general.statistiques-et-materias
titre: "Artisanat — Habileté, Contrôle, PS et matéria d'artisan"
type: reference
resume: "Trois statistiques comptent : Habileté (progression), Contrôle (qualité), PS ; les matéria d'artisan les augmentent, au tier XI ou XII au niveau 100."
tags: ["artisanat", "statistiques", "materia", "savoir-faire", "controle", "PS"]
publics: ["reprise", "niveau-max"]
patch: "7.58"
maj: 2026-12-29
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/artisanat.md#fonctionnement
  - sources/game/artisanat.md#materias
  - sources/game/artisanat.md#verification-xivapi-du-2026-12-06
  - sources/game/audit-artisanat.md#general
liens: ["game.artisanat.general.assignats-artisan", "game.artisanat.general.synthese-rapide-et-recyclage", "game.systemes.materias.carrefour"]
---
Contexte : un artisan lit trois statistiques sur son équipement. Noms français officiels lus dans la feuille `BaseParam` du jeu [O] : *Craftsmanship* = Habileté, *Control* = Contrôle, *CP* = PS.

| Statistique | Sert à |
|---|---|
| Habileté (*Craftsmanship*) | la progression (Travail de base, Travail prudent…) |
| Contrôle (*Control*) | la qualité (Ouvrage de base, standard, avancé…) |
| PS (*CP*) | payer les actions |

L'Habileté recommandée d'une recette est le seuil au-dessous duquel une synthèse rapide peut échouer : voir [[game.artisanat.general.synthese-rapide-et-recyclage]].

## Matéria d'artisan
Trois matéria, jusqu'au niveau (*tier*) XII. Noms français et valeurs lus dans les données du jeu (feuilles `Item` et `Materia`) [O] :

| Matéria | Stat | Niveau XI | Niveau XII |
|---|---|---|---|
| Matéria de l'art physique (*Craftsman's Competence*) | Habileté | +22 | +33 |
| Matéria de l'art magique (*Craftsman's Cunning*) | PS | +9 | +11 |
| Matéria du contrôle (*Craftsman's Command*) | Contrôle | +15 | +23 |

Les niveaux VI, VIII, X et XII ne vont que dans le premier emplacement de sertissage avancé (*Advanced Materia Melding*, « surfusion » ou *overmeld* en jargon ; terme français lu dans le dictionnaire de saisie du jeu, pas dans un menu) ; les niveaux VII, IX et XI sont prévus pour les emplacements suivants. Au niveau 100, les niveaux actuels sont XI (sertissage avancé libre) et XII (premier emplacement seulement) [R] (règle d'emplacement : Console Games Wiki, non relue dans les données). Les matéria s'achètent aussi contre assignats : [[game.artisanat.general.assignats-artisan]].

## Que viser ?
Pour un joueur occasionnel, des valeurs de départ « moyennes » suffisent : la synthèse rapide et les recettes courantes sont tolérantes. Les seuils précis de chaque rotation sont donnés par Teamcraft [R]. Pose et retrait des matéria : [[game.systemes.materias.carrefour]].
