---
id: api.editeur.boutique.pages-et-limites
titre: 'Boutique : pages publiques et limites'
type: fiche
resume: Le site de la boutique est une application Vue rendue côté client ; le Lodestone annonce ses mises à jour ; aucun achat ne doit être automatisé.
tags: [boutique, vue, achat, limites]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#editeur-boutique, sources/api/personnage-editeur.md#editeur-lodestone]
liens: [api.editeur.boutique.api-catalogue, api.editeur.lodestone.flux-atom, api.editeur.station-mog.acces-interdit, api.editeur.boutique.carrefour]
---
- `https://store.finalfantasyxiv.com/ffxivstore/` : 303 vers `/en-us/` ; version française `/fr-fr` (200, ~24 Ko de HTML, contenu chargé par script) ; pages `new`, `hot`, `sale`, `ranking`, `option`, `category/0`, `about`, `license` [O].
- Le HTML ne contient pas les produits : utiliser l'API ([[api.editeur.boutique.api-catalogue]]) plutôt que de simuler un navigateur.
- Les mises à jour sont annoncées sur le Lodestone : « Mise à jour de la Boutique en ligne et de la Station Mog (24 nov.) » ([[api.editeur.lodestone.flux-atom]]).
- `robots.txt` du site : 404 ; l'ancien chemin `/ffxivstore/robots.txt` répond 303 [O].
- Les achats passent par la Station Mog et un compte : **jamais** automatisés ([[api.editeur.station-mog.acces-interdit]]).

Retour : [[api.editeur.boutique.carrefour]].
