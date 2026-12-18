---
id: api.editeur.forums.structure-forum
titre: 'Forums officiels : sections et accès'
type: fiche
resume: Le forum est public en lecture, organisé par langue ; `robots.txt` redirige vers une page « notfound ».
tags: [forums, vbulletin, langues]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#editeur-forums, sources/api/personnage-editeur.md#editeur-conditions-utilisation]
liens: [api.editeur.forums.carrefour, api.editeur.forums.flux-rss]
---
- Racine `https://forum.square-enix.com/ffxiv/` (302 vers `forum.php`) ; sections principales : English (12), Français (13, `forums/13-Forums-fran%C3%A7ais`), Deutsch (14), Japonais (512) [O]. Annonces de l'équipe de développement dans les fils épinglés (exemple lu : message de Naoki Yoshida du 2025-01-24, fil 515102).
- Lecture sans compte ; poster exige un compte : non concerné.
- `robots.txt` : 302 vers `notfound.php` [O]. Les « Règles d'utilisation du forum » existent dans les règles et politiques de l'éditeur (`tag=forum`) mais n'ont pas été lues `[?]`.
- Pages lourdes (forum.php ~210 Ko, forums/ ~375 Ko) : n'utiliser que le flux RSS pour la synchronisation.

Retour : [[api.editeur.forums.carrefour]] ; flux : [[api.editeur.forums.flux-rss]].
