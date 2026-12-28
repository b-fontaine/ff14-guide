---
id: api.personnage.pages-privees.vol-par-les-hauts-faits
titre: "Savoir où un personnage peut voler : les hauts faits « Aux quatre vents »"
type: reference
resume: "Un haut fait par zone, « Aux quatre vents », atteste que tous les courants éthérés de la zone sont attisés ; sa fiche sur le Lodestone dit si le personnage l'a."
tags: [lodestone, hauts-faits, vol, courants-ethere, achievement]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: O
sources:
  - sources/api/lodestone-pages-privees.md#hauts-faits-vol
  - https://v2.xivapi.com/ (feuille Achievement, 7.58)
liens: [api.personnage.pages-privees.carrefour, api.personnage.pages-privees.sections, api.personnage.pages-privees.quetes-achevees, api.personnage.pages-privees.relier-aux-donnees-du-jeu, api.personnage.pages-privees.acces-par-le-navigateur, game.vol.general.principe, game.vol.general.nombres-par-zone]
---
Le Lodestone n'affiche ni les courants éthérés attisés ni le vol débloqué par zone ([[api.personnage.pages-privees.sections]]). Mais le jeu donne un **haut fait par zone** quand tous ses courants sont attisés, et les hauts faits, eux, se lisent `[O]`.

## Les hauts faits

Nom : « Aux quatre vents : <zone> ». Description : « S'harmoniser avec tous les vents éthérés de <zone>. » `[O]` (feuille `Achievement` de XIVAPI v2 ; « vents éthérés » est le nom que le jeu donne aux courants, voir [[game.vol.general.principe]]).

Il y en a 30, un par zone à courants `[O]` :

| Extension | Identifiants |
|---|---|
| Heavensward | 1157 à 1162 |
| Stormblood | 1870 à 1875 |
| Shadowbringers | 2329 à 2334 |
| Endwalker | 3003 à 3008 |
| Dawntrail | 3540 à 3545 |

Les zones d'*A Realm Reborn* n'ont pas de courants, donc pas de haut fait. La correspondance identifiant → zone est dans la source ; le nombre de courants par zone dans [[game.vol.general.nombres-par-zone]].

## Lire celui d'un personnage

`/lodestone/character/<id>/achievement/detail/<identifiant du haut fait>/` `[O]`. La page répond 200 dans les deux cas ; le haut fait est **obtenu** si le bloc `.entry__achievement__view` porte la classe `entry__achievement__view--complete` `[O]`.

Lu avec la session du propriétaire ([[api.personnage.pages-privees.acces-par-le-navigateur]]). Sans session, la page des hauts faits dépend du réglage de confidentialité du joueur ; la fiche de détail n'a pas été essayée sans session `[?]`.

## Ce qu'on en déduit

- Haut fait obtenu : **tous** les courants de la zone sont attisés, ceux du terrain comme ceux des quêtes. Le personnage y vole `[O]` (recoupé avec ce qu'a dit le joueur observé).
- Haut fait absent : on ne sait pas lesquels manquent. Les courants donnés par des quêtes se retrouvent par la liste des quêtes achevées ([[api.personnage.pages-privees.quetes-achevees]], [[api.personnage.pages-privees.relier-aux-donnees-du-jeu]]) ; ceux du terrain restent inconnus `[O]`.
- Le haut fait est plus sûr que la liste des quêtes : sur le personnage observé, quatre zones au haut fait obtenu avaient une quête à courant introuvable dans la liste `[O]`.

Retour : [[api.personnage.pages-privees.carrefour]].
