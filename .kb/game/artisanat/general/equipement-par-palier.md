---
id: game.artisanat.general.equipement-par-palier
titre: "Artisanat — équipement d'artisan par palier"
type: fiche
resume: "Comment s'équiper en artisan : leveling via Exploration cosmique et Reconstruction d'Ishgard, assignats mauves jusqu'à 90, assignats orange à 100."
tags: ["artisanat", "equipement", "assignats", "palier"]
publics: ["reprise", "niveau-max"]
patch: "7.58"
maj: 2026-12-29
fiabilite: R
perime_apres: 2027-02-19
sources:
  - sources/game/artisanat.md#leveling
  - sources/game/artisanat.md#assignats
  - sources/game/artisanat.md#verification-xivapi-du-2026-12-06
  - sources/game/audit-artisanat.md#general
liens: ["game.artisanat.general.assignats-artisan", "game.artisanat.general.leveling-rapide", "game.artisanat.general.recettes-de-maitre", "game.artisanat.general.statistiques-et-materias", "game.reliques.outils.carrefour", "game.systemes.exploration-cosmique.carrefour"]
---
Contexte : un artisan équipe une main principale, une secondaire, six pièces d'armure et des accessoires, comme les autres rôles. Les pages « Level 90 Gear Guide » et « Level 100 Gear Guide » du Console Games Wiki, illisibles par l'outil de lecture, ont été récupérées en entier par `curl` le 2026-12-06 [R] ; les ensembles n'ont pas de nom à eux dans le jeu : cette note donne le qualificatif français commun aux objets de chaque ensemble, lu dans la feuille `Item` le 2026-12-29 [O], suivi du nom anglais employé par le wiki. Les niveaux d'objet cités ont été relus dans la même feuille [O] ; les coûts et les modes d'obtention restent ceux du wiki [R]. Les niveaux d'objet changent avec Evercold (8.0).

## Où obtenir quoi
- **Leveling** : le PNJ Godgyth (« Équipements et réparations », *Merchant & Mender* [O]) vend de l'équipement de leveling pour l'Exploration cosmique [R] ; voir [[game.systemes.exploration-cosmique.carrefour]].
- **Équipement acheté en assignats** : à tout échange d'assignats, équipement mauve du niveau 58 au niveau 90 et équipement **orange** de niveau 100 [R] : [[game.artisanat.general.assignats-artisan]].
- **Outils spéciaux** : les outils « des merveilles » (*Splendorous*, artisan ou récolteur niveau 90) passent par la quête *L'inspiration venue du for intérieur* (*An Original Improvement*, niveau 90, Chora-Zoi, Cristarium X:7.9 Y:11.5 [O]) [R] (d'après la base générale `sources/ffxiv-base-de-connaissances.md`) ; voir [[game.reliques.outils.carrefour]].
- **Équipement fabriqué par un autre artisan** : possible, mais les recettes d'équipement de haut niveau de joueur dépendent des livres de maître [M] : [[game.artisanat.general.recettes-de-maitre]].
- **Matéria** : [[game.artisanat.general.statistiques-et-materias]].

## Repère par palier (hors assignats)
| Palier | Piste |
|---|---|
| 1-49 | équipement de tenue trouvé ou fabriqué, ou acheté d'un PNJ [M] |
| 50-80 | assignats mauves dès les objets collectionnables (niveau 50, [[game.artisanat.general.leveling-rapide]]) |
| 80-90 | assignats mauves, équipement niveau 90 |
| 100 | assignats orange, matéria XI/XII |

## Niveau 90 (objets de niveau 590 à 620) `[R]`
- Premier achat conseillé : l'ensemble « de l'inspiration manuelle » (*Afflatus*, niveau d'objet 620), contre des assignats mauves (350 par outil ; 225 pour les ensembles « de sapiens » (*-soph's*, par exemple *Millsoph's Saw*, 570) et « de perfectionniste » (*Perfectionist's*, 590)).
- Fabriqué : « des associés » (*Pactmaker's*, 590, recettes de niveau 90 ★★, tome de maître IX), « d'indagator » (*Indagator's*, 620, ★★★, tome de maître X).
- Outils spéciaux : « des merveilles » (*Splendorous*, 570 puis 590), « cristallins » (*Crystalline*, 620), jusqu'à « superstellaires » (*Lodestar*, 640) ; la page donne leurs quêtes en anglais seulement.
- Armure sans accessoires pour ces ensembles ; l'équipement niveau 90 des échanges s'ouvre après *Le marché insulaire* (*Expanding House of Splendors*, Ofpilona, Radz-at-Han X:11.7 Y:9.6, niveau 80) `[O]` et le scénario de niveau 81.

## Niveau 100 (patch 7.58) `[R]`
| Ensemble | Niv. obj. | Obtention |
|---|---|---|
| outils « de Ra'Kaznar » (*Ra'Kaznar*) / armure « des Prés fulgurants » (*Thunderyards*) | 690 | fabriqué, recettes de niveau 100 |
| « d'éclairé » (*-rise*, par exemple *Millrise Saw*) | 700 | assignats orange |
| « de bourlingueur invétéré » (*Everseeker's*) | 720 | fabriqué, recettes ★★ (tome de maître XI) |
| « d'innovateur » (*Innovator's*) | 720 | assignats orange |
| « du paon bleu » (*Crested*), outils « de la main dorée » (*Gold Thumb's*) | 750 | fabriqué, recettes ★★★ (tome de maître XII) ; cinq matérias possibles par sertissage avancé (*pentameld* en jargon) |
| « de technologie interstellaire » (*Star Tech*) | 750 | assignats orange ; pas de sertissage avancé |
Le wiki conseille le 750 fabriqué en HQ pour un usage intensif, et l'ensemble d'assignats pour qui joue peu (moins cher). L'outil final de relique d'Exploration cosmique (outils « des constellations », par exemple la Scie des constellations, *Saw of Stars*, niveau d'objet 780 [O] ; *Tools of the Stars* sur le wiki) vaut à peu près un outil 750 serti de cinq matérias ; il n'existe pas de relique secondaire.

## À retenir
Pas besoin de l'équipement le plus fort pour les objets courants. Le niveau 100 exige d'abord de débloquer les recettes de maître : [[game.artisanat.general.recettes-de-maitre]].
