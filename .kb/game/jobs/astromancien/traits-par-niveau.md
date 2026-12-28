---
id: game.jobs.astromancien.traits-par-niveau
titre: "Astromancien — traits par niveau"
type: reference
resume: "Les 21 traits du Astromancien triés par niveau, avec ce que chacun change et la valeur des actions touchées aux paliers 50, 60, 70, 80 et 90."
tags: [astromancien, traits, niveaux, paliers, synchronisation]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/traits-xivapi.md#astromancien
  - sources/game/actions-xivapi/astromancien.csv
  - sources/game/actions-xivapi/role-soigneur.csv
liens: [game.jobs.astromancien.carrefour, game.jobs.astromancien.competences-1-50, game.jobs.astromancien.competences-51-100]
---
Un trait est un effet passif appris à un niveau donné : avant ce niveau, l'action qu'il améliore garde sa valeur d'origine. Cette note liste les traits du Astromancien, textes officiels lus dans les données du jeu le 2026-12-28 `[O]`. Les actions sont dans [[game.jobs.astromancien.competences-1-50]] et [[game.jobs.astromancien.competences-51-100]] ; retour au sommaire : [[game.jobs.astromancien.carrefour]].

| Niv. | Trait (nom FR) | *Nom EN* | Ce que le trait change |
|---|---|---|---|
| 20 | Efficacité des actions augmentée | *Maim and Mend* | Les soins et les dégâts de base des actions sont augmentés de 10 %. |
| 36 | Bienfaisance améliorée | *Enhanced Benefic* | Accorde 15 % de chances lors du lancement de Bienfaisance que la prochaine Bienfaisance II soit critique. Durée : 15 s |
| 40 | Efficacité des actions augmentée II | *Maim and Mend II* | Les soins et les dégâts de base des actions sont augmentés de 30 %. |
| 46 | Maîtrise de Conjonction supérieure | *Combust Mastery* | Remplace Conjonction supérieure par Conjonction supérieure II. |
| 54 | Maîtrise de Malfaisance | *Malefic Mastery* | Remplace Malfaisance par Malfaisance II. |
| 64 | Maîtrise de Malfaisance II | *Malefic Mastery II* | Remplace Malfaisance II par Malfaisance III. |
| 68 | Vitesse de la lumière accélérée | *Hyper Lightspeed* | Réduit à 60 s le temps de recharge de Vitesse de la lumière. |
| 70 | Maîtrise d'Arcane mineur | *Minor Arcana Mastery* | Permet d'utiliser Roi des couronnes après Tirage astral et Reine des couronnes après Tirage ombral. |
| 72 | Maîtrise de Conjonction supérieure II | *Combust Mastery II* | Remplace Conjonction supérieure II par Conjonction supérieure III. |
| 72 | Maîtrise de Malfaisance III | *Malefic Mastery III* | Remplace Malfaisance III par Malfaisance IV. |
| 78 | Dignité essentielle améliorée | *Enhanced Essential Dignity* | Permet de cumuler plusieurs charges pour Dignité essentielle. Maximum de charges : 2 |
| 82 | Maîtrise de Malfaisance IV | *Malefic Mastery IV* | Remplace Malfaisance IV par Malfaisance en chute. |
| 82 | Maîtrise de Gravité | *Gravity Mastery* | Remplace Gravité par Extra Gravité. |
| 85 | Magie curative améliorée | *Enhanced Healing Magic* | Nouvelles puissances : Bienfaisance 500 ; Hélios 400 ; Bienfaisance II 800 ; Bienfaisance aspectée 250 ; Bienfaisance aspectée (périodique) 250 ; Hélios aspecté 250 ; Hélios aspecté (périodique) 150. |
| 88 | Rencontre céleste améliorée | *Enhanced Celestial Intersection* | Permet de cumuler plusieurs charges pour Rencontre céleste. Maximum de charges : 2 |
| 92 | Divination améliorée | *Enhanced Divination* | Permet de recevoir Oracle préparé lorsque vous utilisez Divination. Durée : 30 s |
| 94 | Magie prompte améliorée | *Enhanced Swiftcast* | Réduit à 40 s le temps de recharge de Magie prompte. (trait de rôle soigneur) |
| 94 | Actions améliorées | *Magick Mastery* | Nouvelles puissances : Conjonction supérieure III 70 ; Malfaisance en chute 270 ; Extra Gravité 140 ; Macrocosme 270. |
| 96 | Maîtrise d'Hélios aspecté | *Aspected Helios Mastery* | Remplace Hélios aspecté par Hélios combiné. |
| 98 | Dignité essentielle améliorée II | *Enhanced Essential Dignity II* | Augmente à 3 le maximum de charges de Dignité essentielle. |
| 100 | Adepte de la neutralité amélioré | *Enhanced Neutral Sect* | Permet de recevoir Signe solaire préparé lorsque vous utilisez Adepte de la neutralité. Durée : 30 s |

## Ce que cela change aux paliers 50, 60, 70, 80, 90

Dans un contenu ramené à un palier, seuls comptent les traits appris à ce niveau ou avant `[M]` (règle de la synchronisation de niveau, non relue dans une source officielle). Les valeurs ci-dessous viennent du texte des traits et de la table Action `[O]` ; « valeur d'avant non donnée par le jeu » veut dire que ni l'un ni l'autre ne l'écrit.

- Vitesse de la lumière (*Lightspeed*), recharge : avant le niveau 68 : 90 s ; à partir du niveau 68 : 60 s (paliers 50, 60 : 90 s ; paliers 70, 80, 90 : 60 s).
- Dignité essentielle (*Essential Dignity*), charges : avant le niveau 78 : 1 ; à partir du niveau 78 : 2 ; à partir du niveau 98 : 3 (paliers 50, 60, 70 : 1 ; paliers 80, 90 : 2).
- Rencontre céleste (*Celestial Intersection*), charges : avant le niveau 88 : 1 ; à partir du niveau 88 : 2 (paliers 50, 60, 70, 80 : 1 ; palier 90 : 2).
- Magie prompte (*Swiftcast*), recharge : avant le niveau 94 : 60 s ; à partir du niveau 94 : 40 s (aux cinq paliers : 60 s).
- Recharge de Vitesse de la lumière avant le trait : 90 s, lue dans la table Action (le trait ne cite que la valeur d'arrivée).
- Puissances fixées par les traits (niveau 85) : Bienfaisance 500 ; Hélios 400 ; Bienfaisance II 800 ; Bienfaisance aspectée 250 ; Bienfaisance aspectée (périodique) 250 ; Hélios aspecté 250 ; Hélios aspecté (périodique) 150. Avant le niveau 85 : valeur d'avant non donnée par le jeu. (paliers 50, 60, 70, 80 : valeur d'avant ; palier 90 : valeur du niveau 85.)
- Puissances citées seulement par le trait du niveau 94 (Conjonction supérieure III, Malfaisance en chute, Extra Gravité, Macrocosme) : valeur d'avant non donnée par le jeu ; aux cinq paliers, c'est la valeur d'avant qui s'applique.
- Les traits qui remplacent une action ou ajoutent un effet (« Remplace… », « Permet de… ») s'appliquent tels quels à partir de leur niveau : voir le tableau.
