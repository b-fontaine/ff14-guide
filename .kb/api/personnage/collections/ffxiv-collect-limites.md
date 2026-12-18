---
id: api.personnage.collections.ffxiv-collect-limites
titre: 'FFXIV Collect : limites et conditions d''usage'
type: fiche
resume: L'API est réservée à un usage non commercial, ne cherche pas un personnage par nom, et ne voit que les collections rendues publiques sur le Lodestone.
tags: [ffxiv-collect, limites, non-commercial, confidentialite]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: R
sources: [sources/api/personnage-editeur.md#personnage-collections]
liens: [api.personnage.authentification.identifier-par-id, api.personnage.lodestone-scraping.carrefour, api.personnage.collections.carrefour, api.personnage.collections.ffxiv-collect-api]
---
Contexte : service communautaire (code `skyborn-industries`), pas un service Square Enix.

- **Non commercial** : la documentation de l'API dit qu'elle est restreinte à un usage non commercial [O]. Le guide, gratuit, est compatible ; vérifier avant toute monétisation.
- **Pas de recherche par nom** : `GET /api/characters/search?name=…` renvoie 404 [O]. Il faut déjà l'ID Lodestone ([[api.personnage.authentification.identifier-par-id]]).
- **Seulement du public** : achievements, mounts, minions, facewear, emotes et certains reliques sont lus depuis le Lodestone s'ils y sont publics ; les hauts faits sont masqués par défaut [R : FAQ].
- **Fraîcheur** : champ `last_parsed` ; la FAQ ne donne pas de fréquence de mise à jour des personnages [R]. Prévoir de l'afficher au joueur. Les classements sont recalculés à 00:00, 06:00, 12:00 et 18:00 (heure de l'Est) [R].
- **Opt-out** : un joueur peut rendre son profil privé chez FFXIV Collect avec le code `ffxivcollect:hidden` dans sa présentation [R].
- **Données manuelles** : le reste (hors Lodestone) se coche à la main sur le site ; ces cases ne sont pas dans l'API sans compte `[?]`.
- **Dépendance** : si le service ferme ou bloque, repli sur la lecture directe ([[api.personnage.lodestone-scraping.carrefour]]).
- Le dépôt GitHub répond « Moved Permanently » : adresse à revérifier `[?]`.

Retour : [[api.personnage.collections.carrefour]] ; endpoints : [[api.personnage.collections.ffxiv-collect-api]].
