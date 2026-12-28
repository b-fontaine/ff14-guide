---
id: game.systemes.meteo.formule-de-calcul
titre: 'Météo : formule de prévision'
type: reference
resume: 'La météo se calcule à partir de l''heure Unix : un nombre de 0 à 99 compare aux taux cumulés de la zone.'
tags: [meteo, formule, algorithme, prevision]
publics: [niveau-max]
patch: '7.58'
maj: '2026-12-29'
fiabilite: R
sources: [sources/game/systemes-d.md#meteo, sources/game/audit-systemes.md]
liens: [game.systemes.meteo.cycles-et-usages, game.systemes.meteo.heure-eorzeenne]
---
L'algorithme, repris de la documentation du dépôt de données xivapi/ffxiv-datamining (page « Weather », qui cite SaintCoinach). `[R]`

## Principe
1. Chaque zone a une table de taux cumulés (par exemple, à Gridania : pluie 20 %, brouillard 10 %...).
2. On calcule un entier « cible » entre 0 et 99 à partir de l'heure Unix, valable pour toute la période de 8 heures d'Éorzéa.
3. La météo est la première de la table dont le taux cumulé dépasse la cible : la pluie tombe si la cible est inférieure à 20, le brouillard si elle est entre 20 et 29, etc. `[R]`

## Calcul (heure Unix `t` en secondes, divisions entières)
- `bell = t / 175` (heures d'Éorzéa écoulées).
- `increment = (bell + 8 - (bell % 8)) % 24` (début de la période : 16 h devient 0, 0 h devient 8, 8 h devient 16).
- `totalDays = t / 4200` (jours d'Éorzéa depuis 1970).
- `calcBase = totalDays * 100 + increment`.
- `step1 = (calcBase << 11) XOR calcBase` ; `step2 = (step1 >> 8) XOR step1` (entiers 32 bits non signés).
- Cible = `step2 % 100`. `[R]`

## Exemple de code (port Python non testé contre le jeu) `[M]`
```python
def cible(t):
    bell = t // 175
    inc = (bell + 8 - (bell % 8)) % 24
    base = (t // 4200) * 100 + inc
    s1 = (((base << 11) & 0xFFFFFFFF) ^ base) & 0xFFFFFFFF
    s2 = ((s1 >> 8) ^ s1) & 0xFFFFFFFF
    return s2 % 100
```
Les tables de taux par zone ne sont pas reprises ici : elles viennent des données du jeu (feuille `WeatherRate`). `[?]`

Pour l'usage courant, préférer le météorologue ([[game.systemes.meteo.cycles-et-usages]]). La période de calcul correspond à l'heure d'Éorzéa décrite dans [[game.systemes.meteo.heure-eorzeenne]].
