---
id: api.donnees.universalis.mondes-et-centres
titre: "Universalis — mondes, centres de données et régions"
type: reference
resume: "/data-centers liste les centres avec la région et les identifiants de mondes ; /worlds donne id et nom ; une requête de prix accepte un monde, un centre ou une région."
tags: [universalis, mondes, centres-de-donnees, regions]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "V"
sources:
  - sources/api/donnees.md#universalis
liens: [api.donnees.universalis.carrefour, api.donnees.universalis.exemples]
---
```bash
curl -s https://universalis.app/api/v2/data-centers
# [{"name":"Elemental","region":"Japan","worlds":[90,68,45,58,94,49,72,50]}, …,
#  {"name":"Chaos","region":"Europe","worlds":[80,83,71,39,401,97,400,85]}, {"name":"Light","region":"Europe","worlds":[402,36,66,56,403,…]}]
curl -s https://universalis.app/api/v2/worlds
# [{"id":21,"name":"Ravana"},{"id":22,"name":"Bismarck"}, …]
```
Constats `[V]` du 2026-12-06 :

- `region` : « Japan », « North-America », « Europe » (et d'autres) ; les centres européens vus : Chaos, Light.
- Un monde est désigné par son nom (`Moogle`) ou son identifiant (`71`, dans Chaos) dans les URL ; un centre par son nom (`Chaos`) ; une région par son nom.
- Table de correspondance : `/worlds` (id → nom) puis `/data-centers` (nom → liste d'identifiants). Mettre ces deux listes en cache ; elles changent rarement.
- Pour un joueur francophone, les mondes sont généralement ceux de l'Europe (Chaos, Light) `[R]` : à demander à l'utilisateur plutôt que de le deviner.

Les prix d'un centre englobent tous ses mondes : la liste d'annonces porte `worldName`, utile pour dire « moins cher sur Moogle ». Pour une requête sur plusieurs mondes, utiliser le centre ([[api.donnees.universalis.exemples]]). Retour : [[api.donnees.universalis.carrefour]].
