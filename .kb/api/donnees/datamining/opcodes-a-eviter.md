---
id: api.donnees.datamining.opcodes-a-eviter
titre: "ffxiv-opcodes et paquets réseau : à ne pas utiliser"
type: fiche
resume: "Les « opcodes » décrivent les paquets réseau du jeu et servent aux outils d'interception ; inutiles pour un guide occasionnel et risqués vis-à-vis du contrat."
tags: [opcodes, reseau, eviter, risque]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "M"
sources:
  - sources/api/donnees.md#datamining
liens: [api.donnees.datamining.conditions-square-enix, api.donnees.datamining.csv-ffxiv-datamining, api.donnees.datamining.outils-etat-2026, api.donnees.fflogs.carrefour, api.donnees.general.autres-sources, api.donnees.xivapi.carrefour]
---
Les dépôts de type « ffxiv-opcodes » listent les identifiants des messages réseau entre le client et les serveurs (par exemple pour des analyseurs de journaux). Ces listes changent à chaque patch et ne donnent pas de données de jeu exploitables par un guide (quêtes, objets, prix) `[M]` : dépôt non lu dans ce lot.

Pourquoi ne pas les utiliser :

1. Ils supposent d'intercepter le trafic ou de lire le jeu en cours d'exécution (plugins), pratique visée par l'interdiction des outils tiers rapportée dans [[api.donnees.datamining.conditions-square-enix]].
2. Les données utiles pour ce projet existent déjà en source autorisée : [[api.donnees.xivapi.carrefour]], [[api.donnees.datamining.csv-ffxiv-datamining]].
3. Elles risqueraient de mettre en danger le compte d'un lecteur qui reproduirait le tutoriel.

Alternatives : fichiers du jeu hors ligne ([[api.donnees.datamining.outils-etat-2026]]) ou journaux de combat officiels via FFLogs ([[api.donnees.fflogs.carrefour]]). Voir aussi [[api.donnees.general.autres-sources]].
