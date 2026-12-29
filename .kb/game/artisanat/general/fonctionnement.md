---
id: game.artisanat.general.fonctionnement
titre: "Artisanat — comment fonctionne une synthèse"
type: fiche
resume: "Une synthèse consiste à remplir la jauge de progression avant que la solidité tombe à zéro, en soignant la qualité avec les PS."
tags: ["artisanat", "synthese", "qualite", "solidite", "PS"]
publics: ["tous"]
patch: "7.58"
maj: 2026-12-29
fiabilite: R
perime_apres: 2027-02-19
sources:
  - sources/game/artisanat.md#fonctionnement
  - sources/game/artisanat.md#verification-xivapi-du-2026-12-06
  - sources/game/audit-artisanat.md#general
liens: ["game.artisanat.general.actions-communes", "game.artisanat.general.rotations-par-palier", "game.artisanat.general.statistiques-et-materias"]
---
Contexte : on fabrique un objet depuis le carnet d'artisanat (*Crafting Log*) d'un métier de la main ; la synthèse se joue au tour par tour. [R]

## Les quatre jauges
- **Progression** : à remplir à 100 %. Elle dépend de l'**Habileté** (*Craftsmanship*, nom français officiel lu dans les données du jeu [O] ; ne pas confondre avec le « Savoir-faire » du récolteur, qui est la *Perception*). Si elle n'est pas complète quand la solidité est épuisée, la synthèse échoue et des matériaux peuvent être perdus. [R]
- **Qualité** : donne la chance d'obtenir un objet de haute qualité (HQ). Elle dépend du **Contrôle** (*Control*) et des ingrédients HQ. Une qualité élevée rapporte aussi plus d'XP. [R]
- **Solidité** (*Durability*) : le nombre d'étapes disponibles. La plupart des actions en coûtent 10 ; la valeur de départ dépend de la recette. [R]
- **PS** (*CP*, Points d'artisanat) : monnaie des actions. Ils remplacent les PM quand un métier de la main est équipé et se rechargent après chaque synthèse. [R]

## État du matériau
L'état (*Condition*) change à chaque tour et module les gains de qualité. [R] Noms français des états lus dans le jeu (feuille `Addon`) [O].

| État | Effet sur la qualité |
|---|---|
| Normal | gain normal |
| Bon (*Good*) | x1,5 |
| Excellent | x4 |
| Mauvais (*Poor*) | x0,5 |

Depuis Normal : 25 % vers Bon, 4 % vers Excellent. Excellent mène toujours à Mauvais puis Normal ; Bon mène toujours à Normal. Certaines actions (Ficelles du métier, Ouvrage précis, Travail vigilant) n'ont de sens qu'en état Bon ou Excellent : voir [[game.artisanat.general.actions-communes]].

## Pour un joueur occasionnel
Pour un objet courant, ne pas viser le HQ : remplir la progression suffit. Les actions sont détaillées dans [[game.artisanat.general.actions-communes]], les enchaînements dans [[game.artisanat.general.rotations-par-palier]] et les statistiques dans [[game.artisanat.general.statistiques-et-materias]].
