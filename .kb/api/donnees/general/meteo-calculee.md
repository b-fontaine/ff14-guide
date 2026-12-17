---
id: api.donnees.general.meteo-calculee
titre: "Météo d'Eorzea : un calcul local, pas d'API"
type: pas-a-pas
resume: "La météo de chaque zone se déduit de l'heure réelle (un changement toutes les 1400 s) par un petit calcul, puis d'une table de probabilités propre à la zone ; aucune API n'est nécessaire."
tags: [meteo, calcul, eorzea, algorithme, local]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "R"
sources:
  - sources/api/donnees.md#meteo
  - https://github.com/eorzea-weather/node-eorzea-weather
liens: [api.donnees.general.choix-source, api.donnees.teamcraft.depot-et-fichiers, game.systemes.meteo.carrefour]
---
Les météos sont déterministes : même heure réelle, même météo pour tous. Le calcul ci-dessous vient de la bibliothèque `eorzea-weather` (MIT, v3.2.0, dépôt `eorzea-weather/node-eorzea-weather`, fichier `src/utils/calculateForecastTarget.ts`, qui cite SaintCoinach) `[R]`.

## Étape 1 : un nombre de 0 à 99 pour un instant donné

```python
def forecast_target(unix: int) -> int:        # unix = secondes depuis 1970
    bell = unix // 175                        # heure d'Eorzea écoulée
    increment = (bell + 8 - (bell % 8)) % 24  # début de la tranche de 8 h : 0, 8 ou 16
    total_days = unix // 4200                 # jour d'Eorzea
    base = (total_days * 100 + increment) & 0xFFFFFFFF
    s1 = ((base << 11) ^ base) & 0xFFFFFFFF
    s2 = ((s1 >> 8) ^ s1) & 0xFFFFFFFF
    return s2 % 100
```
Exécuté le 2026-12-06 : les six valeurs successives (pas de 1400 s) étaient `[74, 34, 22, 78, 55, 87]`. La réécriture entière n'a pas été comparée au jeu `[?]`.

## Étape 2 : la table de la zone

Chaque zone associe des seuils à des météos, par exemple en Amh Araeng : moins de 45 → ciel dégagé, moins de 60 → nuages, moins de 70 → tempêtes de poussière… (début de `src/chances.ts` ; table complète à lire dans le dépôt). Les tables sont aussi dans les données du jeu (feuilles `WeatherRate`, `Weather`) et dans Teamcraft (`weathers.json` donne les noms en 4 langues ; les taux ne sont pas dans ce fichier) : [[api.donnees.teamcraft.depot-et-fichiers]]. Noms français : `Dégagé`, `Clair`… (Teamcraft). Les feuilles `Weather*` n'ont pas été interrogées ici `[?]`.

Une tranche de météo dure 8 heures d'Eorzea, soit 1400 secondes réelles (23 min 20 s). Utile pour le jeu : [[game.systemes.meteo.carrefour]]. À préférer à toute API de prévision : elle fonctionne hors ligne ([[api.donnees.general.choix-source]]).
