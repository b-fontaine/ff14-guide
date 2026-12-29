---
id: game.artisanat.livraisons-personnalisees.fonctionnement
titre: "Commandes spéciales (livraisons personnalisées) — comment ça marche"
type: fiche
resume: "12 livraisons par semaine au total, 6 au maximum par client, remise à zéro le mardi à 08:00 UTC ; les rangs montent en quatre semaines minimum."
tags: ["commandes-speciales", "livraisons-personnalisees", "hebdomadaire", "rang", "assignats"]
publics: ["reprise", "niveau-max"]
patch: "7.58"
maj: 2026-12-29
fiabilite: R
perime_apres: 2027-02-19
sources:
  - sources/game/artisanat.md#livraisons-personnalisees
  - sources/recherche/2026-12-06-rapport-deep-research.md#A07
  - sources/game/artisanat.md#verification-xivapi-du-2026-12-06
  - sources/game/audit-artisanat.md#general
liens: ["game.artisanat.general.assignats-artisan", "game.artisanat.livraisons-personnalisees.clients", "game.systemes.mirages.carrefour"]
---
Contexte : les commandes spéciales (*Custom Deliveries*, nom du menu dans le jeu [O]) : on remet à un client des objets fabriqués, récoltés ou des poissons (pêchés avec Gant de collectionneur, *Collect*, actif) et on gagne gils, XP et assignats. [R]

## Règles
- **12 livraisons par semaine** au total [R], **6 au maximum par client** [O] (le jeu donne 6 par semaine pour chacun des douze clients).
- **Remise à zéro** chaque mardi à 08:00 UTC, soit 9 h en France l'hiver et 10 h l'été (la page donne minuit PST). [R]
- Un artisan ou récolteur (Disciple de la main ou de la terre) au niveau du client est requis ; on peut mélanger les types d'objets.
- Système introduit au patch 3.55a (Zhloe).

## Rangs et bonus
- Rang 2 après 3 livraisons, rangs 3 à 5 après 6 chacun : au moins 4 semaines pour le rang 5 d'un client. [R]
- Les récompenses (cinématiques, parfois quêtes) montent à chaque rang.
- Au rang 5, un bonus hebdomadaire x1,5 peut apparaître sur une catégorie d'objets.
- Le client le plus récent donne environ 15 % d'assignats orange de plus que les anciens.
- Au rang maximal, certains clients permettent un mirage (prisme et accès aux mirages) : [[game.systemes.mirages.carrefour]].
Assignats : [[game.artisanat.general.assignats-artisan]].

## Réserve
Source unique (wiki communautaire) et pages non revérifiées pour 7.55 à 7.58 : fiabilité R, pas V. Détail des clients : [[game.artisanat.livraisons-personnalisees.clients]].
