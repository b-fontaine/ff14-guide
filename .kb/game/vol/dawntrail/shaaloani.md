---
id: game.vol.dawntrail.shaaloani
titre: "Shaaloani — vents éthérés et vol"
type: fiche
resume: "Shaaloani : 10 vents éthérés sur le terrain et 5 quêtes, tous à avoir pour voler ; positions exactes, quêtes et pièges."
tags: [vol, vents-etheres, courants-etheres, aether-currents, dawntrail, shaaloani]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: V
perime_apres: 2027-02-19
sources:
  - sources/game/vol-2.md#shaaloani
  - sources/game/audit-vol.md#lieux
  - https://ffxiv.consolegameswiki.com/wiki/Aether_Currents
  - https://v2.xivapi.com/api/sheet/AetherCurrentCompFlgSet
  - https://v2.xivapi.com/api/sheet/MapMarker
  - sources/recherche/2026-12-06-verification-faits-de-jeu.md
liens: [game.vol.dawntrail.carrefour, game.vol.general.carrefour, game.extensions.dawntrail.carrefour]
---
**Shaaloani** (*Shaaloani*), zone de l'extension Dawntrail : pour voler ici avec une monture volante, il faut s'être harmonisé avec **15 vents éthérés** (*Aether Currents*) : 10 sur le terrain et 5 par des quêtes `[R]`. Voir aussi [[game.vol.dawntrail.carrefour]] pour l'ordre des zones et [[game.vol.general.carrefour]] pour la règle générale.

## Vents sur le terrain

Numérotation dans l'ordre de la source (Console Games Wiki), sans signification dans le jeu. Valeurs arrondies au dixième le plus proche, alignées sur les données du jeu (XIVAPI) `[O]`. `[V]` : Console Games Wiki et données du jeu concordent à ±0,1 ; `[O]` : valeur du jeu, le wiki divergeait ; `[?]` : sources en désaccord.

| N° | X / Y | Accès | Fiab. |
|---|---|---|---|
| 1 | X:27.4 Y:31.6 | Deuxième étage, au fond du premier bâtiment de la ville, côté est. | `[V]` |
| 2 | X:7.3 Y:19.9 | Sur une montagne tout à l'ouest de la carte, près de Tonatenyawi. | `[V]` |
| 3 | X:9.4 Y:14.5 | Petit plateau au nord-ouest du cimetière. | `[V]` |
| 4 | X:17.7 Y:20.4 | Sur un rocher au nord de la vieille ville minière. | `[V]` |
| 5 | X:9.1 Y:28.0 | Au bout du canyon de Yowekwa (*Yowekwa Canyon*), au sud-ouest de la carte, derrière un pilier de pierre. | `[V]` |
| 6 | X:20.2 Y:18.0 | Au sud de l'aiguillage de la gare de Shaaloani. | `[V]` |
| 7 | X:29.1 Y:11.3 | Sur un petit ponton du lac Toari, au sud-est de l'éthérite. | `[V]` |
| 8 | X:34.4 Y:13.1 | Rive est du lac Toari (*Lake Toari*), à l'Écore d'Otsekarri (*Otsekarri Shore*). | `[V]` |
| 9 | X:25.2 Y:20.3 | En terrain découvert, au sud-ouest du lac Toari (*Lake Toari*), sur une hauteur. | `[V]` |
| 10 | X:34.7 Y:23.2 | Côté est de la carte. | `[V]` |

Textes d'accès revus le 2026-12-21 : la colonne « Accès » traduit Console Games Wiki `[R]`, mais quatre de ses indications contredisent la position du jeu, lue dans XIVAPI (vent → feuille `Level`, noms de lieux de la carte → feuille `MapMarker`) `[O]`. Les coordonnées, elles, sont confirmées par les deux sources et restent `[V]`.

- **2** : le wiki dit « montagne à l'est de la ville ». Le point est au bord ouest de la carte ; le lieu nommé le plus proche est Tonatenyawi (X:8.1 Y:21.2), et les Sources de Sheshenewezi (*Sheshenewezi Springs*, X:15.7 Y:19.2) sont 8 unités plus à l'est `[O]`. De quelle ville parle le wiki : `[?]`.
- **5** : le wiki dit « extrémité est du canyon ». Le point est au nord-ouest du nom « Canyon de Yowekwa » (X:9.8 Y:29.0), près du bord ouest de la carte `[O]`. De quel côté on arrive au pilier : `[?]`, à voir en jeu.
- **8 et 9** : le wiki dit « sommet d'un plateau au milieu de nulle part » pour le 8 et « côté est du lac Toari, dans un petit massif » pour le 9. Or le 8 est sur la rive est du lac (Écore d'Otsekarri, X:34.0 Y:13.1) et le 9 à 6 unités au sud-ouest du nom « Lac Toari » (X:31.5 Y:15.3), sans lieu nommé autour, 24 unités de hauteur au-dessus du 8 `[O]`. Les deux descriptions du wiki sont probablement interverties `[?]` ; le texte du tableau suit la position du jeu.

## Quêtes qui donnent un vent

Coordonnées de départ : `[V]` = lues sur Console Games Wiki et concordantes avec les données du jeu ; `[R]` = calculées depuis les données du jeu (XIVAPI) ; valeurs arrondies au dixième le plus proche.

| Quête (FR / EN) | PNJ | Départ | Niv. | Prérequis | Fiab. |
|---|---|---|---|---|---|
| **Par amour pour le Tuliyollal** (*A Hot Commodity*) — épopée | Iyaate | Shaaloani X:15.2 Y:17.9 | 96 | après Mettre la stratégie sur les rails (*Putting Plans into Locomotion*) | `[R]` |
| Bougies et prières (*Meeting of the Spirits*) | Pawmepya | Shaaloani X:19.3 Y:27.9 | 90 | après La loi des plaines (*Law of the Land*) | `[R]` |
| Petit rroneek perdu (*Rroneek Seeker*) | berger hhetsarro | Shaaloani X:27.3 Y:11.9 | 90 | après Un peuple en harmonie avec la nature (*One with Nature*) | `[R]` |
| Zitekkwa, l'usurier au grand cœur (*When the Bill Comes Due*) | Toanzohe | Shaaloani X:29.0 Y:30.3 | 90 | après La loi des plaines (*Law of the Land*) | `[R]` |
| Le bleu du désert (*A Bad Case of the Blue Devils*) | Wesanpe | Shaaloani X:13.9 Y:19.2 | 90 | après Ombres sinistres sur les plaines (*In Yyasulani's Shadow*) | `[R]` |

## Ordre conseillé

Épopée jusqu'à *Par amour pour le Tuliyollal* (n°66, niveau 96, Iyaate, X:15.2 Y:17.9). Les quêtes : X:13.9-19.3 Y:19-28, X:27.3 Y:11.9 et X:29.0 Y:30.3.

## Pièges

- Quêtes à prérequis variés : « La loi des plaines » (*Law of the Land*) (n°57) pour deux d'entre elles, « Un peuple en harmonie avec la nature » (*One with Nature*) (n°59), « Ombres sinistres sur les plaines » (*In Yyasulani's Shadow*) (n°64) : la dernière arrive juste avant l'épopée (n°66).
- Quête d'épopée qui donne le vent : n°66 sur 100 dans la liste de Console Games Wiki `[R]`.

Retour : [[game.vol.dawntrail.carrefour]].
