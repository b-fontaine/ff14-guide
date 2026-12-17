---
id: api.donnees.datamining.conditions-square-enix
titre: "Datamining et conditions d'utilisation de Square Enix"
type: fiche
resume: "Le Contrat d'utilisateur (clause 2.5) interdit d'extraire des informations du jeu avec des logiciels tiers non autorisés ; la presse confirme l'interdiction des outils tiers, donc rester sur des données publiques déjà extraites."
tags: [datamining, conditions, square-enix, contrat, risque]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "O"
sources:
  - sources/api/donnees.md#datamining
  - sources/api/personnage-editeur.md#conditions-utilisation
liens: [api.editeur.conditions-utilisation.contrat-utilisateur, api.donnees.datamining.opcodes-a-eviter, api.donnees.datamining.outils-etat-2026, api.donnees.general.licences-conditions, api.editeur.conditions-utilisation.carrefour, api.personnage.general.carrefour]
---
Cette note signale un risque, sans valeur de conseil juridique.

## Ce qui est établi

- La licence officielle pour les contenus (https://support.na.square-enix.com/rule.php?id=5382&tag=authc) encadre l'usage non commercial de textes et d'images ; elle ne parle ni d'extraction ni d'outils tiers `[O]` : voir [[api.donnees.general.licences-conditions]].
- Une recherche presse (2026-12-06) rapporte que, selon le producteur Naoki Yoshida, le **contrat d'utilisation de FFXIV interdit les outils tiers** (formulation volontairement large), avec suspension ou bannissement pour les joueurs qui en utilisent `[R]`.
- Le **Contrat d'utilisateur FR** (https://support.eu.square-enix.com/rule.php?id=5384&la=3&tag=users) a été lu en texte intégral le 2026-12-06 : la clause 2.5 « Exploration de données » interdit d'intercepter, d'extraire ou de recueillir des informations du Jeu à l'aide de logiciels tiers non autorisés `[O]`. Détail des clauses : [[api.editeur.conditions-utilisation.contrat-utilisateur]].
- Une mise à jour du contrat était annoncée pour le 26 septembre 2024 ; la version lue est celle en ligne le 2026-12-06 `[O]`.

## Lecture prudente

- Lire des **fichiers** du jeu hors ligne (Lumina, ironworks, SaintCoinach) est la pratique courante de la communauté et celle de XIVAPI ; ce n'est pas la même chose que lire la **mémoire du jeu en cours d'exécution** ou intercepter le **réseau** ([[api.donnees.datamining.opcodes-a-eviter]]), qui visent la clause sur les outils tiers.
- Pour un site grand public : n'utiliser que des API et dépôts publics (XIVAPI, CSV, Teamcraft), ne rien publier du contenu non encore annoncé (« données de patch à venir ») et ne pas encourager les joueurs à installer des outils tiers.
- Aucun outil de ce lot ne demande les identifiants du compte Square Enix ; ne jamais en saisir ([[api.personnage.general.carrefour]]).

Éditeur et contrat : [[api.editeur.conditions-utilisation.carrefour]]. Outils : [[api.donnees.datamining.outils-etat-2026]].
