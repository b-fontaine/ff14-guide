---
id: game.artisanat.general.actions-qualite
titre: "Artisanat — actions de qualité"
type: reference
resume: "Actions qui augmentent la qualité HQ, du Ouvrage de base (niveau 5) à la Main divine (niveau 90), avec le Calme intérieur."
tags: ["artisanat", "actions", "qualite", "calme-interieur"]
publics: ["tous"]
patch: "7.58"
maj: 2026-12-29
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/artisanat.md#actions
  - sources/game/artisanat.md#verification-xivapi-du-2026-12-06
  - sources/game/actions-xivapi/menuisier.csv
  - sources/game/audit-artisanat.md#general
liens: ["game.artisanat.general.actions-communes", "game.artisanat.general.rotations-par-palier"]
---
Contexte : actions qui augmentent la qualité (HQ), communes aux huit métiers. Noms, niveaux et coûts lus dans les données du jeu (XIVAPI v2, 7.58x1, 2026-12-06) [O], recoupés avec les descriptions françaises du jeu ; identiques pour les huit métiers.

Mécanique clé : le **Calme intérieur** (*Inner Quiet*, trait niveau 11). Chaque action qui augmente la qualité ajoute un degré (10 au maximum) et chaque degré augmente de 10 % l'efficacité des actions de qualité. Plusieurs actions (Ouvrage précis, Véritable valeur, Ouvrage préparatoire) en ajoutent un degré supplémentaire. [O]

| Action | Niv. | PS | Effet |
|---|---|---|---|
| Ouvrage de base (*Basic Touch*) | 5 | 18 | qualité 100 |
| Ouvrage hâtif (*Hasty Touch*) | 9 | 0 | qualité 100, 60 % de réussite ; si réussi donne Opportunité experte (1 tour) |
| Ouvrage standard (*Standard Touch*) | 18 | 32 | qualité 125 ; 18 PS après Ouvrage de base |
| Grands progrès (*Great Strides*) | 21 | 32 | double la prochaine action de qualité, 3 tours |
| Innovation (*Innovation*) | 26 | 18 | +50 % de qualité, 4 tours |
| Bénédiction de Byregot (*Byregot's Blessing*) | 50 | 24 | gros gain de qualité, consomme le Calme intérieur (jusqu'à 300) |
| Ouvrage précis (*Precise Touch*) | 53 | 18 | qualité 150, +1 degré ; état Bon ou Excellent |
| Ouvrage parcimonieux (*Prudent Touch*) | 66 | 25 | qualité, moitié de solidité ; incompatible avec Parcimonie |
| Ouvrage avancé (*Advanced Touch*) | 68 | 46 | qualité 150 ; 18 PS après Ouvrage standard ou Observation |
| Véritable valeur (*Reflect*) | 69 | 6 | qualité 300, +1 degré ; premier tour seulement |
| Ouvrage préparatoire (*Preparatory Touch*) | 71 | 40 | qualité 200, +1 degré, coûte 20 de solidité |
| Travail minutieux (*Delicate Synthesis*) | 76 | 32 | progression 150 et qualité 100 |
| Main preste (*Trained Eye*) | 80 | 250 | qualité à 100 % ; premier tour ; recette d'au moins 10 niveaux sous soi ; pas pour les recettes avancées (*Expert Recipes*) |
| Main divine (*Trained Finesse*) | 90 | 32 | qualité 100 sans perte de solidité ; exige 10 degrés de Calme intérieur |
| Ouvrage raffiné (*Refined Touch*) | 92 | 24 | qualité 100 ; après Ouvrage de base ajoute 1 degré |
| Ouvrage audacieux (*Daring Touch*) | 96 | 0 | qualité 150, 60 % de réussite ; seulement sous Opportunité experte (après un Ouvrage hâtif réussi, grâce au trait Opportunité experte du niveau 96) ; pas sur la barre de raccourcis |

Les actions de progression et de réparation sont dans [[game.artisanat.general.actions-communes]] ; les enchaînements simples dans [[game.artisanat.general.rotations-par-palier]].
