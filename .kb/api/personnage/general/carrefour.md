---
id: api.personnage.general.carrefour
titre: Lire l'état du personnage — vue d'ensemble
type: carrefour
resume: 'Il n''existe pas d''API officielle de personnage : on identifie le personnage par son ID Lodestone et on lit les pages publiques du Lodestone.'
tags: [personnage, lodestone, api, carrefour]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#personnage-general]
liens: [api.personnage.general.strategie, api.personnage.general.donnees-disponibles, api.personnage.general.donnees-absentes, api.personnage.authentification.carrefour, api.personnage.lodestone-scraping.carrefour, api.personnage.collections.carrefour, api.personnage.verification-proprietaire.carrefour, api.editeur.general.carrefour, api.synchronisation.general.carrefour, api.donnees.xivapi.carrefour, api.personnage.pages-privees.carrefour]
---
Pour que le guide connaisse le niveau, les jobs ou les montures d'un joueur, la seule voie réaliste est de lire les pages publiques de son personnage sur le Lodestone (le site officiel des joueurs). Aucune connexion avec le compte Square Enix n'est nécessaire, ni permise.

- [[api.personnage.general.strategie]] : le parcours en 5 étapes, du nom du personnage à la base locale.
- [[api.personnage.general.donnees-disponibles]] : pour chaque donnée, l'URL Lodestone et le réglage de confidentialité qui la masque.
- [[api.personnage.general.donnees-absentes]] : ce que le Lodestone ne donne pas (quêtes, inventaire, monnaies, vol).
- [[api.personnage.authentification.carrefour]] : pourquoi pas de « connexion FF14 », et comment identifier le personnage.
- [[api.personnage.lodestone-scraping.carrefour]] : parseurs, sélecteurs, en-têtes, régions.
- [[api.personnage.collections.carrefour]] : FFXIV Collect et autres services de collections.
- [[api.personnage.verification-proprietaire.carrefour]] : prouver qu'un personnage est bien celui du joueur.
- [[api.editeur.general.carrefour]] : les autres outils de l'éditeur ; [[api.synchronisation.general.carrefour]] : stocker et rafraîchir ; [[api.donnees.xivapi.carrefour]] : XIVAPI (données du jeu, plus de données de personnage).
- [[api.personnage.pages-privees.carrefour]] : ce que le propriétaire voit en plus une fois connecté (quêtes achevées, monnaies, servants).
