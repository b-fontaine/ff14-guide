---
id: game.recolte.pecheur.comment-pecher
titre: 'Comment pêcher : appâts, ferrage, pêche au vif, météo'
type: fiche
resume: On choisit un appât, on lance (Pêche), on attend la touche, on ferre avec le bon coup ; la Pêche au vif utilise un poisson comme appât ; la météo et l'heure comptent.
tags: [pecheur, appat, ferrage, mooch, meteo]
publics: [essai, reprise]
patch: '7.58'
maj: '2026-12-29'
fiabilite: O
perime_apres: '2027-02-19'
sources: [sources/game/recolte.md#pecheur, sources/game/recolte.md#verification-xivapi-du-2026-12-06, sources/game/actions-xivapi/pecheur.csv, sources/game/audit-recolte.md#recolte]
liens: [game.recolte.pecheur.carrefour, game.recolte.pecheur.gros-poissons, game.systemes.meteo.carrefour]
---
Noms français officiels, niveaux et coûts lus dans les données du jeu (XIVAPI v2, feuille `Action`, 7.58x1) `[O]` ; liste complète dans `sources/game/actions-xivapi/pecheur.csv`.

- **Appât** (*Bait*), **Pêche** (*Cast*, lancer) et **Ferrage** (*Hook*) : niveau 1, sans coût. `[O]`
- **Amorçage** (*Chum*, niveau 5, 100 PR) : réduit le temps d'attente avant la touche. `[O]`
- **Patience** (*Patience*, 15, 200 PR) : +50 % de chances d'attraper un poisson énorme, ferrage plus difficile ; **Patience II** (60, 560 PR) : +80 %. `[O]`
- **Ferrage** : touche faible (!) : Ferrage précis (*Precision Hookset*) ; forte (!!) : Ferrage puissant (*Powerful Hookset*) ; féroce (!!!) : dépend du poisson. Ces ferrages sont au niveau 15 et coûtent 50 PR. `[R]` (niveaux et coût `[O]`)
- **Pêche au vif** (*Mooch*, 25) : un poisson énorme attrapé devient appât pour une proie plus large ; **Pêche au vif II** (*Mooch II*, 63, 100 PR) : même chose avec un poisson de taille normale. `[O]`
- **Remise à l'eau** (*Release*, 22) relâche la prise ; **Pêche au gros** (*Prize Catch*, 81, 200 PR) : le prochain poisson pêché est énorme. `[O]`
- Autres actions de la pêche à la canne : Éclairage (*Cast Light*), Émersion (*Rest*), Casaquage (*Snagging*, 36), Yeux de poisson (*Fish Eyes*, 57, 550 PR), Ferrage double (65, 400 PR) et triple (90, 700 PR), Pêche variée (*Surface Slap*, 71), Pêche ciblée (*Identical Cast*, 79), Pêche au vif énorme (*Spareful Hand*, 91), Connaissance des grosses proies (*Big-game Fishing*, 95), Leurre ambitieux / modeste (100). `[O]`
- **Météo** : change à 0 h, 8 h et 16 h (heure d'Éorzéa) ; certains poissons exigent une météo ou une transition. Les heures et la météo se vérifient avec un outil. `[R]` Voir [[game.systemes.meteo.carrefour]].

Pour les poissons à conditions : [[game.recolte.pecheur.gros-poissons]]. Retour : [[game.recolte.pecheur.carrefour]].
