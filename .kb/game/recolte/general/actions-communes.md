---
id: game.recolte.general.actions-communes
titre: Actions de récolte communes aux classes
type: reference
resume: Les actions des deux classes terrestres se ressemblent ; voici la table des niveaux (noms français officiels).
tags: [recolte, actions, mineur, botaniste]
publics: [essai, reprise, niveau-max]
patch: '7.58'
maj: '2026-12-29'
fiabilite: O
perime_apres: '2027-02-19'
sources: [sources/game/recolte.md#general, sources/game/recolte.md#verification-xivapi-du-2026-12-06, sources/game/actions-xivapi/mineur.csv, sources/game/actions-xivapi/botaniste.csv, sources/game/audit-recolte.md#recolte]
liens: [game.recolte.botaniste.carrefour, game.recolte.general.carrefour, game.recolte.general.collectionnables-assignats, game.recolte.mineur.specificites, game.recolte.pecheur.comment-pecher]
---
Noms français officiels, niveaux et coûts en PR lus dans les données du jeu (XIVAPI v2, feuille `Action` filtrée par classe, version 7.58x1, le 2026-12-06) [O] ; listes complètes dans `sources/game/actions-xivapi/mineur.csv` et `botaniste.csv`. Les noms sont donnés en français puis en anglais (*en italique*).

| Rôle | Mineur | Botaniste | Niveau | PR |
|---|---|---|---|---|
| Repérage | Prospecteur (*Prospect*) | Forestier (*Triangulate*) | 1 | 0 |
| Repérage éphémères | Géologie (*Lay of the Land*), II au niveau 5 | Dendrologie (*Arbor Call*), II au niveau 5 | 3 | 0 |
| Points intacts (*Unspoiled*) | Science des minéraux (*Truth of Mountains*) | Science des végétaux (*Truth of Forests*) | 46 | 0 (devient automatique au niveau 60) |
| Chance de récolte | Vue perçante I/II/III (*Sharp Vision*) ; Vision claire (*Clear Vision*) | Maîtrise du terrain I/II/III (*Field Mastery*) ; Maîtrise florale (*Flora Mastery*) | 4 / 5 / 10 ; 23 | 50 / 100 / 250 ; 50 |
| Don | Gisements fertiles I / II (*Mountaineer's Gift*) | Sols fertiles I / II (*Pioneer's Gift*) | 15 / 50 | 50 / 100 |
| Rendement | Extraction abondante I / II (*Bountiful Yield*) | Récolte abondante I / II (*Bountiful Harvest*) | 24 / 68 | 100 / 100 |
| Fort rendement | Récolte royale I / II (*King's Yield*) | Récolte bénie I / II (*Blessed Harvest*) | 30 / 40 | 400 / 500 |
| Chance, hauts niveaux | Raison solide (*Solid Reason*) ; Chance du montagnard (*Luck of the Mountaineer*) | Sagesse du fermier (*Ageless Words*) ; Chance du pionnier (*Luck of the Pioneer*) | 25 ; 55 | 300 ; 200 |
| Collectionnable | Récolte (*Collect*), Sélection (*Scour*), Sélection instinctive (*Brazen Prospector*), Sélection méthodique (*Meticulous Prospector*), Inspection rigoureuse (*Scrutiny*) | idem avec *Brazen / Meticulous Woodsman* | 50 | 0 (Inspection rigoureuse : 200) |
| Fin de jeu | Œil du collectionneur (*Collector's Focus*), Étalage des connaissances (*Wise to the World*), Toucher d'amorçage (*Priming Touch*) | idem | 85 / 90 / 95 | 100 / 0 / 100 |

Communes : Discrétion (*Sneak*, niveau 8, 0 PR), Bénédiction des Douze (*The Twelve's Bounty*, 20, 150 PR), Bénédiction de la nature (*The Giving Land*, 74, 200 PR), Étalage des connaissances (*Wise to the World*, 90). Propres à chaque classe : Évangile de Nald'thal (Mineur) et Évangile de Nophica (Botaniste) (*Nald'thal's Tidings*, *Nophica's Tidings*, niveau 81, 200 PR) [O]. Le Pêcheur a ses propres actions : [[game.recolte.pecheur.comment-pecher]].
Récolte, Sélection, etc. exigent la quête *De nouvelles collections* (*Inscrutable Tastes*) ([[game.recolte.general.collectionnables-assignats]]).
Détails par classe : [[game.recolte.mineur.specificites]], [[game.recolte.botaniste.carrefour]]. Retour : [[game.recolte.general.carrefour]].
