---
id: api.editeur.recherche-aventuriers.recherche-personnage
titre: 'Recherche de personnages : paramètres'
type: reference
resume: '`character/?q=&worldname=&classjob=&race_tribe=&gcid=&blog_lang=&order=` ; résultats en `a.entry__link`, pagination `.btn__pager`.'
tags: [recherche, personnage, parametres]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: V
sources: [sources/api/personnage-editeur.md#editeur-recherche-aventuriers, sources/api/personnage-editeur.md#personnage-authentification]
liens: [api.editeur.recherche-aventuriers.carrefour]
---
Testé le 2026-12-06 : `https://fr.finalfantasyxiv.com/lodestone/character/?q=<nom>&worldname=<monde>` → 200 `[V]`.

| Paramètre | Valeur |
|---|---|
| `q` | nom du personnage `[V]` (recherche partielle acceptée `[M]`) |
| `worldname` | monde `[V]`, `_dc_<Centre>` ou `_region_1..4` (1 Japon, 2 Amérique du Nord, 3 Europe, 4 Océanie) `[M]` |
| `classjob` | numéro de job ou `_job_TANK` etc. (Paladin = 19, Guerrier = 21, Chevalier noir = 32) `[V]` |
| `race_tribe` | `race_<n>` ou `tribe_<n>` `[M]` |
| `gcid` | grande compagnie (1 = Maelstrom) `[M]` |
| `blog_lang`, `order` | langue des articles, tri `[M]` |

Résultat : un `div.entry` par personnage avec nom, monde `[Centre]`, niveau, langue (`JA`/`EN`…), compagnie libre ; compteur `.parts__total` `[V]`. Pagination `.btn__pager` `[V]` (`?page=n` `[M]`).

Les résultats n'affichent pas toujours tous les mondes d'un centre : restreindre au monde du joueur.

Retour : [[api.editeur.recherche-aventuriers.carrefour]].
