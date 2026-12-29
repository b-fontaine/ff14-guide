---
id: game.artisanat.livraisons-personnalisees.deblocage
titre: "Commandes spéciales (livraisons personnalisées) — débloquer le système et les clients"
type: pas-a-pas
resume: "On ouvre le système par Zhloe à Idyllée : « De nouveaux horizons » (niveau 60) puis « Zhloe Aliapoh et ses commandes spéciales » (niveau 60) ; chaque autre client a sa quête, et la plupart exigent « De nouvelles collections »."
tags: ["commandes-speciales", "livraisons-personnalisees", "deblocage", "inscrutable-tastes", "idyllshire"]
publics: ["reprise", "extension"]
patch: "7.58"
maj: 2026-12-29
fiabilite: O
perime_apres: 2027-02-19
sources:
  - sources/game/artisanat.md#livraisons-personnalisees
  - sources/game/artisanat.md#assignats
  - sources/recherche/2026-12-06-rapport-deep-research.md#A07
  - sources/recherche/2026-12-06-rapport-deep-research.md#A08
  - sources/game/artisanat.md#verification-xivapi-du-2026-12-06
  - sources/game/actions-xivapi/quetes-diverses.csv
  - sources/game/audit-artisanat.md#general
liens: ["game.artisanat.livraisons-personnalisees.clients", "game.artisanat.livraisons-personnalisees.fonctionnement"]
---
Contexte : avant la première livraison, il faut ouvrir le système chez Zhloe Aliapoh, puis débloquer les autres clients un par un. [R]

## Prérequis communs
- Un métier de la main ou de la terre au niveau demandé. [R]
- *De nouvelles collections* (*Inscrutable Tastes*, niveau 50, Morgayne, Ishgard - L'Assise X:10.2 Y:10.5, après *Les bas-fonds*, *The Better Half*) : ouvre les objets collectionnables et les assignats ; prérequis direct de huit des douze clients (Kurenai, Ehll Tou, Charlemend, Ameliance, Anden, Margrat, Nitowikwe, Tiisol Ja), indirect pour Zhloe (par *De nouveaux horizons*) et Adkiragh (par *Zhloe Aliapoh et ses commandes spéciales*) ; il n'apparaît pas dans les prérequis directs de M'naago ni de Kai-Shirr, qui s'appuient sur le scénario et sur d'autres quêtes [O].

## Zhloe Aliapoh (point d'entrée)
- Quête *Zhloe Aliapoh et ses commandes spéciales* (*Arms Wide Open*), niveau 60, donnée par Geimlona, Idyllée X:5.8 Y:7.0 [O]. C'est la quête d'ouverture enregistrée pour Zhloe dans la feuille `SatisfactionNpc` du jeu.
- Elle exige d'avoir fait *De nouveaux horizons* (*Go West, Craftsman*, niveau 60, Lydirlona, Mor Dhona X:22.4 Y:6.8) [O], qui exige elle-même *De nouvelles collections* (*Inscrutable Tastes*, niveau 50) et *Les bas-fonds* (*The Better Half*) [O].

**Contradiction tranchée** : les deux quêtes sont vraies, à deux étages. *De nouveaux horizons* (*Go West, Craftsman*) est la porte d'entrée vers Idyllée (échange d'assignats et experte en objets collectionnables, d'après le wiki [R]) et le prérequis direct ; *Zhloe Aliapoh et ses commandes spéciales* (*Arms Wide Open*) est la quête qui ouvre vraiment Zhloe et les commandes spéciales. Le guide de leveling du wiki cite la première parce qu'elle est le point de départ du trajet, la page *Custom Deliveries* du wiki cite la seconde parce qu'elle est la quête d'ouverture : les données du jeu donnent raison aux deux, dans cet ordre [O].

## Les autres clients
Chacun a sa quête et ses prérequis de scénario : voir [[game.artisanat.livraisons-personnalisees.clients]]. Exemples :
- M'naago : *Retour au bercail* (*Return of the Bull*) et *Le sang des affaires* (*Reach Long and Prosper*) (Stormblood) [O].
- Ameliance, Anden : scénario Endwalker (*Arpenteur des finitudes*, *Endwalker*) ; Margrat : *Éther insulaire* (*Going Haam*) [O].
- Nitowikwe (7.15) : *Famille et responsabilités* (*The Warmth of Family*) ; Tiisol Ja (7.51) : *La promesse de demain* (*The Promise of Tomorrow*) [O].
- Kurenai : *Qui est qui ?* (*The Two Princesses of Sui–no–Sato*) ; Adkiragh : *Tempête de sang* (*Stormblood*, scénario) et *Le lot d'un successeur adarkim* (*Purbol Rain*) ; Kai-Shirr : *Eulmoriens ou rien* (*Moving Forward*) et *Retour aux affaires courantes* (*The Boutique Always Wins*) [O].

Fonctionnement après le déblocage : [[game.artisanat.livraisons-personnalisees.fonctionnement]]. Noms français lus dans le jeu ; la liste complète des prérequis directs des douze clients est dans la section « Vérification XIVAPI » de `sources/game/artisanat.md#verification-xivapi-du-2026-12-06`.
