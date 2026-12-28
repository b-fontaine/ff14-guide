---
id: game.systemes.chocobo-compagnon.invoquer-et-legumes-de-gysahl
titre: "Invoquer son chocobo compagnon : légumes de Gysahl et durée"
type: fiche
resume: "Une botte de légumes de Gysahl invoque le compagnon pour 30 minutes ; chaque légume ajoute 30 minutes, 1 heure au plus ; il ne vient pas en instance mais peut rester pendant la file d'attente."
tags: [chocobo, compagnon, gysahl, invocation, duree]
publics: [reprise, niveau-max, tous]
patch: "7.58"
maj: 2026-12-29
fiabilite: R
perime_apres: 2027-02-19
sources:
  - sources/game/systemes-a.md#chocobo-compagnon-general
  - https://ffxiv.consolegameswiki.com/wiki/Chocobo_Companion
  - sources/game/audit-systemes.md
liens: [game.systemes.chocobo-compagnon.postures-et-ordres, game.systemes.chocobo-compagnon.rangs-et-xp, game.systemes.chocobo-compagnon.carrefour, game.systemes.montures.premier-chocobo]
---
Pour que le compagnon soit à vos côtés, il faut **une botte de légumes de Gysahl** (*Gysahl Greens*, `[O]`), vendue à **36 gils** chez de nombreux marchands `[R]`.

## Règles
- Le chocobo est affiché comme **membre du groupe** et reste **30 minutes** ; chaque légume supplémentaire ajoute 30 minutes, **1 heure au maximum** `[R]`.
- Le minuteur est **suspendu** quand le compagnon est indisponible : en ville, en instance ou quand vous êtes à dos de monture `[R]`.
- Après une mort ou un renvoi (ordre « Renvoyer » : [[game.systemes.chocobo-compagnon.postures-et-ordres]]), il faut un **nouveau légume** pour le rappeler `[R]`. Un légume redonne vie à un chocobo mort, mais perd son bonus d'aliment `[R]`.
- Le compagnon ne peut pas être utilisé en **instance** (donjons, missions d'exploration (*Field Operations*), etc.). Il peut rester invoqué **pendant l'attente de la recherche de groupe** `[R]`, ce qui répond à la question « puis-je l'invoquer en file d'attente ? » : oui, pour l'attente seulement.
- Le compagnon suit votre niveau mais commence au rang 1 : [[game.systemes.chocobo-compagnon.rangs-et-xp]].

## Pas à pas
1. Acheter des légumes chez un marchand (quelques-uns suffisent).
2. Utiliser l'objet depuis l'inventaire (ou la barre d'actions) pour l'invoquer `[M]`.
3. Pour prolonger : redonner un légume tant que le minuteur n'a pas atteint 1 heure `[R]`.
4. Avant d'entrer en instance : le renvoyer ou le laisser disparaître `[M]`.

## À savoir
- Annonce de Console Games Wiki : au patch 8.1, les compagnons seraient entièrement refondus et utilisables comme soutien de donjon `[?]`.


Voir aussi : [[game.systemes.chocobo-compagnon.carrefour]] pour tout le sujet du chocobo compagnon, [[game.systemes.montures.premier-chocobo]] pour obtenir le chocobo de départ.
