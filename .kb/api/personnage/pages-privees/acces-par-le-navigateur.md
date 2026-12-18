---
id: api.personnage.pages-privees.acces-par-le-navigateur
titre: "Lire les pages réservées sans toucher aux identifiants du joueur"
type: fiche
resume: "Le joueur se connecte lui-même ; la lecture se fait dans son navigateur, avec sa session, par une extension ou un script, ou par export manuel des pages."
tags: [session, securite, extension, identifiants, conditions]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: M
sources:
  - sources/api/lodestone-pages-privees.md#acces
liens: [api.personnage.pages-privees.carrefour, api.personnage.pages-privees.quetes-achevees, api.personnage.authentification.jamais-identifiants, api.editeur.conditions-utilisation.carrefour, api.synchronisation.general.regle-de-debit]
---
Les pages réservées s'ouvrent avec la session du site, que seul le joueur peut créer en se connectant à son compte Square Enix `[O]`. Il n'existe ni API ni jeton pour une application tierce `[O]`.

Règle inchangée : une application ne demande pas, ne stocke pas et ne saisit pas les identifiants du joueur ([[api.personnage.authentification.jamais-identifiants]]).

Trois voies, de la plus sûre à la moins souhaitable `[M]` :

1. **Export manuel** : le joueur enregistre les pages, l'application les importe. Aucun code ne tourne dans la session.
2. **Lecture dans le navigateur du joueur** : une extension ou un script utilisateur, lancé par le joueur une fois connecté, demande les pages `quest/`, `currency/`, etc. avec la session en cours et transmet le résultat à l'application. Les identifiants et le cookie ne quittent pas le navigateur. C'est ainsi qu'ont été faites les observations de ce dossier `[O]`.
3. **Copie du cookie de session vers un serveur** : à éviter. Le cookie vaut connexion au compte.

Précautions `[M]` : lecture seule (requêtes GET), une requête par seconde ([[api.synchronisation.general.regle-de-debit]]), ne rien envoyer hors de la machine du joueur sans son accord, ne garder que ce qui sert.

Conditions d'utilisation : aucun texte de Square Enix n'a été lu sur la lecture automatisée de ces pages `[?]` ; voir [[api.editeur.conditions-utilisation.carrefour]] pour ce qui a été lu. À faire avant de diffuser un tel outil à d'autres joueurs.

Structure à lire : [[api.personnage.pages-privees.quetes-achevees]]. Retour : [[api.personnage.pages-privees.carrefour]].
