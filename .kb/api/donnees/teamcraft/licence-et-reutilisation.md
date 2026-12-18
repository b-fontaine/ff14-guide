---
id: api.donnees.teamcraft.licence-et-reutilisation
titre: "Teamcraft — licence et réutilisation"
type: fiche
resume: "Le code et les fichiers du dépôt sont sous licence MIT, ce qui autorise la réutilisation avec mention du copyright, mais les contenus de jeu restent à Square Enix."
tags: [teamcraft, licence, mit, reutilisation]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "?"
sources:
  - sources/api/donnees.md#teamcraft
liens: [api.donnees.general.licences-conditions, api.donnees.teamcraft.api-et-limites, api.synchronisation.general.carrefour]
---
- Le fichier `LICENSE` du dépôt est la licence MIT, « Copyright (c) 2017 Flavien Normand » (lu le 2026-12-06) `[O]`. L'API GitHub confirme `MIT`.
- La licence MIT autorise copie, modification et redistribution à condition de conserver la mention de copyright et le texte de licence. Si l'on redistribue une copie de fichiers `json/`, joindre cette mention et indiquer l'origine.
- Elle ne couvre pas ce que le texte ne peut pas céder : noms, images et textes du jeu appartiennent à Square Enix ([[api.donnees.general.licences-conditions]]). Une partie des fichiers vient d'extractions du jeu et de la base de données communautaire ; aucune déclaration du dépôt sur l'origine de chaque fichier n'a été lue `[?]`.
- Les données sont produites par l'équipe Teamcraft : la citer (« données : FFXIV Teamcraft ») est la politesse minimale.

Pratique recommandée : ne pas dépendre de l'URL `raw.githubusercontent.com` en production ; en prendre une copie versionnée, avec le hash de commit, à chaque synchronisation ([[api.synchronisation.general.carrefour]]).
Autre point : [[api.donnees.teamcraft.api-et-limites]].
