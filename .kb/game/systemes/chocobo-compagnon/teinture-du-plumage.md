---
id: game.systemes.chocobo-compagnon.teinture-du-plumage
titre: "Teindre le plumage de son chocobo"
type: pas-a-pas
resume: "On change la couleur du chocobo en lui donnant six fruits à l'écurie : chaque fruit modifie le rouge, le vert et le bleu de 5 points et le résultat s'applique 6 heures plus tard."
tags: [chocobo, compagnon, teinture, couleur, plumage, fruits]
publics: [reprise, niveau-max, tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: R
sources:
  - sources/game/systemes-a.md#chocobo-compagnon-general
  - sources/game/systemes-a.md
  - sources/game/systemes-a.md#chocobo-compagnon-couleurs
  - https://ffxiv.consolegameswiki.com/wiki/Chocobo_Colors
liens: [game.systemes.chocobo-compagnon.ecurie-et-entrainement, game.systemes.chocobo-compagnon.carrefour, game.systemes.montures.premier-chocobo]
---
La couleur du chocobo compagnon change aussi celle du **chocobo destrier** (la monture) : c'est le même oiseau `[R]`. Il faut une **écurie** (voir [[game.systemes.chocobo-compagnon.ecurie-et-entrainement]]).

## Les six fruits `[R]` (noms français `[O]`)
| Fruit (FR) | Effet sur le plumage (R / V / B) |
|---|---|
| pomme de Xelphatol | +5 / −5 / −5 (plus rouge) |
| poire alligator de Mamook | −5 / +5 / −5 (plus vert) |
| grappe de raisin d'O'Ghomoro | −5 / −5 / +5 (plus bleu) |
| prune de Doma | −5 / +5 / +5 |
| groseille sanguine du Val | +5 / −5 / +5 |
| ananas des Cieldalaes | +5 / +5 / −5 |
| citron de Radz-at-Han (*Han Lemon*) | remet le jaune par défaut |

## Pas à pas `[R]`
1. Mettre le chocobo **à l'écurie** ; donner **un premier fruit** : cela démarre une fenêtre de **6 heures**.
2. Donner la **suite de fruits** voulue, dans cet ordre, pendant ces 6 heures. L'ordre compte : si l'une des trois valeurs dépasse 255 ou descend sous 0, le changement échoue. Alterner les fruits évite d'atteindre la limite.
3. Si l'on se trompe : sortir le chocobo de l'écurie efface la séquence ; on le remet et l'on recommence.
4. **Attendre 6 heures** puis cliquer sur l'écurie : une courte scène montre la nouvelle couleur. La couleur obtenue est la **plus proche** du tableau de couleurs.
5. Pour revenir au jaune de départ : un citron de Radz-at-Han.

## Exemples de recettes `[R]`
- **Blanc neige** : 16 prunes de Doma, 13 groseilles, 5 ananas.
- **Noir de suie** : 19 pommes de Xelphatol, 23 poires, 32 raisins d'O'Ghomoro.
- **Rose pâle** (*Rose Pink*) : 1 raisin, 4 prunes, 7 groseilles.

Ces quantités demandent des dizaines de fruits : à acheter sur le tableau des ventes ou à cultiver `[M]`. Un calculateur communautaire existe, mais il n'a pas été lu ici `[?]`.


Voir aussi : [[game.systemes.chocobo-compagnon.carrefour]] pour tout le sujet du chocobo compagnon, [[game.systemes.montures.premier-chocobo]] pour obtenir le chocobo de départ.
