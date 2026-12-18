---
id: game.artisanat.general.actions-communes
titre: "Artisanat — actions de progression et de solidité"
type: reference
resume: "Actions de synthèse qui font avancer la progression, protègent ou réparent la solidité, avec leur niveau et leur coût en PS."
tags: ["artisanat", "actions", "progression", "solidite"]
publics: ["tous"]
patch: "7.58"
maj: 2026-12-06
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/artisanat.md#actions
  - sources/game/artisanat.md#verification-xivapi-du-2026-12-06
  - sources/game/actions-xivapi/menuisier.csv
liens: ["game.artisanat.general.actions-qualite", "game.artisanat.general.fonctionnement", "game.artisanat.general.specialisation"]
---
Contexte : liste des actions communes aux huit métiers de la main. Noms français officiels, niveaux et coûts en PS **lus dans les données du jeu** (XIVAPI v2, feuilles `CraftAction` et `Action`, version 7.58x1, le 2026-12-06) [O] ; les huit métiers ont exactement les mêmes actions, mêmes niveaux et mêmes coûts (vérifié, un CSV par métier dans `sources/game/actions-xivapi/`). Les effets sont ceux des descriptions du jeu en français [O]. La 8.0 peut changer les niveaux.

Les actions de progression montent en efficacité avec leur trait de maîtrise : Travail de base 120 (trait au niveau 31), Travail rapide 500 (63), Travail prudent 180 (82), Travail préparatoire 360 (86), Travail minutieux 150 en progression (94) [O]. Les chiffres du tableau sont ceux atteints avec ces traits ; avant, l'efficacité est plus faible (valeurs non lues [?]).

## Progression et solidité
| Action | Niv. | PS | Effet |
|---|---|---|---|
| Travail de base (*Basic Synthesis*) | 1 | 0 | progression, efficacité 120 |
| Réparation de maître (*Master's Mend*) | 7 | 88 | rend 30 de solidité |
| Travail rapide (*Rapid Synthesis*) | 9 | 0 | progression, efficacité 500, 50 % de réussite |
| Parcimonie (*Waste Not*) | 15 | 56 | moitié de perte de solidité, 4 tours |
| Vénération (*Veneration*) | 15 | 18 | +50 % de progression, 4 tours |
| Dernières vérifications (*Final Appraisal*) | 42 | 1 | la prochaine action de progression ne termine pas la synthèse (laisse 1), 5 tours, sans coût en tour |
| Parcimonie pérenne (*Waste Not II*) | 47 | 98 | moitié de perte de solidité, 8 tours |
| Mémoire musculaire (*Muscle Memory*) | 54 | 6 | progression 300 et double la suivante (5 tours) ; premier tour seulement |
| Travail prudent (*Careful Synthesis*) | 62 | 7 | progression 180 |
| Manipulation (*Manipulation*) | 65 | 96 | rend 5 de solidité par tour, 8 tours (quête de classe) |
| Travail préparatoire (*Groundwork*) | 72 | 18 | progression 360, coûte 20 de solidité |
| Travail vigilant (*Intensive Synthesis*) | 78 | 6 | progression 400 ; état Bon ou Excellent |
| Travail économe (*Prudent Synthesis*) | 88 | 18 | progression 180, moitié de solidité ; incompatible avec Parcimonie |
| Réparation totale (*Immaculate Mend*) | 98 | 112 | restaure toute la solidité |
| Main suprême (*Trained Perfection*) | 100 | 0 | le prochain coût en solidité est ramené à 0 ; 1 fois par synthèse |

## Divers
| Action | Niv. | PS | Effet |
|---|---|---|---|
| Observation (*Observe*) | 13 | 7 | passe un tour |
| Ficelles du métier (*Tricks of the Trade*) | 13 | 0 | rend 20 PS ; état Bon ou Excellent |

Le trait **Examen des matériaux** (*Quality Assurance*, niveau 63, débloqué par une quête de classe, voir la note de chaque métier) augmente légèrement les chances d'obtenir l'état Bon [O].

La suite (actions de qualité) est dans [[game.artisanat.general.actions-qualite]]. Les actions de spécialiste sont dans [[game.artisanat.general.specialisation]]. Principe général : [[game.artisanat.general.fonctionnement]].
