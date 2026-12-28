---
id: game.jobs.mage-noir.traits-par-niveau
titre: "Mage noir — traits par niveau"
type: reference
resume: "Les 25 traits du Mage noir triés par niveau, avec ce que chacun change et la valeur des actions touchées aux paliers 50, 60, 70, 80 et 90."
tags: [mage-noir, traits, niveaux, paliers, synchronisation]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/traits-xivapi.md#mage-noir
  - sources/game/actions-xivapi/mage-noir.csv
  - sources/game/actions-xivapi/role-dps-magique.csv
liens: [game.jobs.mage-noir.carrefour, game.jobs.mage-noir.competences-1-50, game.jobs.mage-noir.competences-51-100]
---
Un trait est un effet passif appris à un niveau donné : avant ce niveau, l'action qu'il améliore garde sa valeur d'origine. Cette note liste les traits du Mage noir, textes officiels lus dans les données du jeu le 2026-12-28 `[O]`. Les actions sont dans [[game.jobs.mage-noir.competences-1-50]] et [[game.jobs.mage-noir.competences-51-100]] ; retour au sommaire : [[game.jobs.mage-noir.carrefour]].

| Niv. | Trait (nom FR) | *Nom EN* | Ce que le trait change |
|---|---|---|---|
| 1 | Maîtrise des polarités | *Aspect Mastery* | Certains sorts octroient Feu astral ou Glace ombrale (1 degré) : Feu astral augmente de 40 % la puissance des sorts de feu, double leur coût et arrête la récupération des PM ; Glace ombrale restaure 2 500 PM par sort de glace ; les sorts de l'autre élément coûtent 0 PM et perdent 10 % de puissance. |
| 20 | Efficacité éthérée augmentée | *Maim and Mend* | Les soins et les dégâts de base des actions sont augmentés de 10 %. |
| 20 | Maîtrise des polarités II | *Aspect Mastery II* | Porte à 2 le degré maximal de Feu astral et de Glace ombrale ; à 2 degrés : sorts de feu +60 % sous Feu astral, 5 000 PM restaurés sous Glace ombrale, sorts de l'autre élément −20 %. |
| 35 | Maîtrise des polarités III | *Aspect Mastery III* | Extra Feu et Extra Glace donnent le degré maximal, porté à 3 ; à 3 degrés : sorts de feu +80 % sous Feu astral, 10 000 PM restaurés sous Glace ombrale, temps de lancement des sorts de l'autre élément divisé par deux. |
| 40 | Efficacité éthérée augmentée II | *Maim and Mend II* | Les soins et les dégâts de base des actions sont augmentés de 30 %. |
| 42 | Pyromane | *Firestarter* | Accorde 40 % de chances lors du lancement de Feu que le prochain Méga Feu soit instantané et qu'il ne consomme aucun PM. |
| 45 | Maîtrise de Foudre | *Thunder Mastery* | Remplace Foudre par Méga Foudre. |
| 56 | Énochien | *Enochian* | Augmente de 5 % vos dégâts magiques infligés. Condition : Feu astral ou Glace ombrale. |
| 58 | Cœur ombral | *Umbral Heart* | Vous octroie des degrés de Cœur ombral lorsque vous utilisez Âme ombrale, Gel ou Vasque de mana. |
| 64 | Maîtrise de Foudre II | *Thunder Mastery II* | Remplace Extra Foudre par Giga Foudre. |
| 70 | Énochien amélioré | *Enhanced Enochian* | Permet de recevoir Polyglotte lorsque l'effet Énochien a été maintenu pendant 30 s. Par ailleurs, augmente l'effet Énochien à 10 %. |
| 78 | Énochien amélioré II | *Enhanced Enochian II* | Augmente l'effet Énochien à 15 %. |
| 80 | Polyglotte amélioré | *Enhanced Polyglot* | Augmente le degré maximal de Polyglotte à 2. |
| 80 | Infect amélioré | *Enhanced Foul* | Infect devient instantané. |
| 82 | Maîtrise des polarités IV | *Aspect Mastery IV* | Remplace Extra Feu par Extra Feu majeur et Extra Glace par Extra Glace majeure. |
| 84 | Vasque de mana améliorée | *Enhanced Manafont* | Réduit à 100 s le temps de recharge de Vasque de mana. |
| 86 | Énochien amélioré III | *Enhanced Enochian III* | Augmente l'effet Énochien à 22 %. |
| 90 | Maîtrise des polarités V | *Aspect Mastery V* | En passant à l'élément opposé avec Feu astral au maximum, ou Glace ombrale et Cœur ombral au maximum, octroie Symbole paradoxal : Feu et Glace deviennent Paradoxe. |
| 92 | Maîtrise de Foudre III | *Thunder Mastery III* | Remplace Méga Foudre par Foudre majeure et Giga Foudre par Extra Foudre majeure. |
| 94 | Magie prompte améliorée | *Enhanced Swiftcast* | Réduit à 40 s le temps de recharge de Magie prompte. (trait de rôle DPS magique) |
| 96 | Manalignements améliorés | *Enhanced Ley Lines* | Permet de replacer les signes magiques. Condition : Manalignements. |
| 96 | Énochien amélioré IV | *Enhanced Enochian IV* | Augmente l'effet Énochien à 27 %. |
| 98 | Polyglotte amélioré II | *Enhanced Polyglot II* | Augmente le degré maximal de Polyglotte à 3. |
| 98 | Embrouillement amélioré | *Enhanced Addle* | Allonge à 15 s la durée d'Embrouillement. (trait de rôle DPS magique) |
| 100 | Feu astral amélioré | *Enhanced Astral Fire* | Permet de recevoir des Âmes astrales (maximum 6) lorsque vous utilisez Giga Feu ou Brasier avec succès, et de lancer instantanément Feu du désespoir. |

## Ce que cela change aux paliers 50, 60, 70, 80, 90

Dans un contenu ramené à un palier, seuls comptent les traits appris à ce niveau ou avant `[M]` (règle de la synchronisation de niveau, non relue dans une source officielle). Les valeurs ci-dessous viennent du texte des traits et de la table Action `[O]` ; « valeur d'avant non donnée par le jeu » veut dire que ni l'un ni l'autre ne l'écrit.

- Énochien (*Enochian*), bonus aux dégâts magiques : avant le niveau 56 : pas d'effet ; à partir du niveau 56 : 5 % ; à partir du niveau 70 : 10 % ; à partir du niveau 78 : 15 % ; à partir du niveau 86 : 22 % ; à partir du niveau 96 : 27 % (palier 50 : pas d'effet ; palier 60 : 5 % ; palier 70 : 10 % ; palier 80 : 15 % ; palier 90 : 22 %).
- Polyglotte, degré maximal : avant le niveau 80 : valeur d'avant non donnée par le jeu ; à partir du niveau 80 : 2 ; à partir du niveau 98 : 3 (paliers 50, 60, 70 : valeur d'avant ; paliers 80, 90 : 2).
- Vasque de mana (*Manafont*), recharge : avant le niveau 84 : 120 s ; à partir du niveau 84 : 100 s (paliers 50, 60, 70, 80 : 120 s ; palier 90 : 100 s).
- Magie prompte (*Swiftcast*), recharge : avant le niveau 94 : 60 s ; à partir du niveau 94 : 40 s (aux cinq paliers : 60 s).
- Embrouillement (*Addle*), durée : avant le niveau 98 : valeur d'avant non donnée par le jeu ; à partir du niveau 98 : 15 s (aux cinq paliers : valeur d'avant).
- Infect (*Foul*) : sort à temps de lancement avant le niveau 80, instantané ensuite (paliers 50, 60, 70 : non instantané ; paliers 80, 90 : instantané).
- Les traits qui remplacent une action ou ajoutent un effet (« Remplace… », « Permet de… ») s'appliquent tels quels à partir de leur niveau : voir le tableau.
