---
id: api.donnees.fflogs.utilite-occasionnels
titre: "FFLogs — utilité pour un public occasionnel"
type: fiche
resume: "Peu utile à un joueur occasionnel : FFLogs mesure la performance en raid ; pour le guide, l'intérêt se limite à des liens et à d'éventuels repères de contenu difficile."
tags: [fflogs, public, occasionnel, raid]
publics: [reprise, niveau-max, tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "?"
sources:
  - sources/api/donnees.md#fflogs
liens: [api.donnees.fflogs.authentification, api.donnees.general.choix-source, api.personnage.collections.carrefour, game.guides.enfants.carrefour, game.roles.entrainement.carrefour]
---
FFLogs sert à analyser des combats (classements, durées, erreurs), surtout en raid difficile et en Ultime. Un joueur qui joue une heure le soir n'y est pas sa cible, et le jeu ne le demande jamais.

## Quand l'API est utile

- Afficher un classement ou une progression pour un joueur qui l'a demandé et a donné son nom de personnage : cas de [[api.personnage.collections.carrefour]] plutôt que de ce lot.
- Indiquer à quel point un combat est réputé difficile (taux de réussite) : non vérifié `[?]`.

## Quand l'éviter

- Il faut un client enregistré et garder un secret côté serveur ([[api.donnees.fflogs.authentification]]).
- Les journaux sont publics pour les joueurs qui les envoient, mais afficher les parses d'un enfant ou d'un débutant peut être mal vécu : privilégier le respect de la vie privée ([[game.guides.enfants.carrefour]]).
- Pour des conseils de jeu, les guides de rôle suffisent : [[game.roles.entrainement.carrefour]].

Décision : ne pas intégrer FFLogs dans la première version du guide ; garder la note comme référence ([[api.donnees.general.choix-source]]).
