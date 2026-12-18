---
id: api.editeur.general.panorama
titre: 'Tableau des outils de l''éditeur : flux, API, authentification'
type: reference
resume: Flux Atom (actualités) et RSS (forums) officiels, API de catalogue de la boutique non documentée, tout le reste en pages HTML ; la Station Mog exige une connexion.
tags: [panorama, flux, api, authentification]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
perime_apres: '2027-02-19'
sources: [sources/api/personnage-editeur.md#editeur-general, sources/api/personnage-editeur.md#editeur-lodestone, sources/api/personnage-editeur.md#editeur-forums, sources/api/personnage-editeur.md#editeur-boutique]
liens: [api.editeur.conditions-utilisation.carrefour, api.editeur.general.carrefour]
---
Tests du 2026-12-06 (curl, sans compte, 1 requête/s environ).

| Outil | URL de base | Flux / API | Connexion ? | Synchroniser |
|---|---|---|---|---|
| Lodestone, actualités | `/lodestone/news/` | **Atom** `news.xml`, `topics.xml` | non | oui, flux |
| Notes de patch | `/lodestone/special/patchnote_log/` | HTML, lien vers `topics/detail/…` | non | oui, lire la liste |
| Base de données d'Éorzéa | `/lodestone/playguide/db/` | HTML, infobulles | non | à la demande |
| Recherche de personnages, CL, linkshells | `/lodestone/character/`, `freecompany/`, `linkshell/` | HTML | non | à la demande |
| Guides du jeu / des jobs | `/lodestone/playguide/`, `/jobguide/` | HTML | non | rarement |
| Classements | `/lodestone/ranking/` | HTML | non | peu utile |
| Forums | `forum.square-enix.com/ffxiv/` | **RSS2** (`external.php?type=RSS2`) | non | oui, flux |
| Boutique | `store.finalfantasyxiv.com/ffxivstore/` | API de catalogue non documentée | non | oui, avec prudence |
| Station Mog | `secure.square-enix.com/account/app/svc/mogstation/` | aucune | **oui** | **jamais** |

Étiquettes : tout cela est observé [O]. L'absence d'autre API n'est pas prouvée `[?]`.

Aucun de ces outils n'est une API documentée de Square Enix : les conditions d'usage sont dans [[api.editeur.conditions-utilisation.carrefour]].
Retour : [[api.editeur.general.carrefour]].
