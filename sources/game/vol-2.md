# Sources — vol, seconde partie (Shadowbringers, Endwalker, Dawntrail)

Compilation du lot « vol, seconde partie », consultée le 2026-12-06, état du jeu patch 7.58. Faits reformulés ; les coordonnées sont reprises telles que lues.
Les pages web ont été lues via WebFetch, qui renvoie un **résumé produit par un petit modèle** (descriptions paraphrasées, Z parfois omis) : les coordonnées sont à recouper en jeu. Le numéro d'ordre des courants de terrain suit l'ordre de la source, pas un numéro du jeu.

## Sources lues

| Source | URL | Usage | Patch |
|---|---|---|---|
| Console Games Wiki — Aether Currents | https://ffxiv.consolegameswiki.com/wiki/Aether_Currents | Courants de terrain des 18 zones (page lue en deux morceaux ; la liste d'Urqopacha n'est lisible que dans le premier) ; règle : tous les courants de la zone sont nécessaires, 4 + 5 jusqu'à l'avant-dernière extension | 7.58 |
| CGW — Lakeland, Kholusia, Amh Araeng | https://ffxiv.consolegameswiki.com/wiki/Lakeland (et équivalents) | Courants de terrain, coordonnées de départ des quêtes, prérequis | 7.58 |
| CGW — Main Scenario Quests ShB, EW, DT | https://ffxiv.consolegameswiki.com/wiki/Endwalker_Main_Scenario_Quests (et équivalents) | Rang et niveau des quêtes d'épopée, première visite de chaque zone, retours | 7.58 |
| XIVAPI v2 | https://v2.xivapi.com/api/sheet/AetherCurrentCompFlgSet (feuilles AetherCurrent, Quest, PlaceName, `language=fr`) | Liste exacte des 5 quêtes par zone, noms FR des zones, quêtes, PNJ, prérequis, niveaux, positions de départ (coordonnées carte calculées depuis X, Z, SizeFactor, Offset de la feuille Map, précision ±0,1) | 7.58 |
| Recherche web (extraits de résultats seulement) | Icy Veins, TheGamer, Twinfinite, Destructoid, Escapist, Gamer Guides, TechRaptor, Mithrie, GamesHedge, PCGamesN | Recoupements ponctuels `[V]` ; plusieurs de ces guides datent d'avant l'allègement (10 courants de terrain) | divers |

## Sources illisibles

- HTTP 403 : Mithrie (lakeland, raktika, labyrinthos, mare-lamentorum), Icy Veins (ShB, EW), Destructoid, Twinfinite, Dot Esports, Gamer Escape (page ShB essayée). HTTP 410 : si.com. Pas de Gamer Escape lisible : le recoupement a été fait avec les extraits de résultats de recherche.
- Videogames Chronicle (Kozama'uka) : pas de coordonnées dans le texte (carte illustrée).
- Les quêtes ont été recoupées entre CGW et XIVAPI pour Grand-Lac, Kholusia, Amh Araeng seulement ; ailleurs les coordonnées de départ sont `[R]` (données du jeu seules).

## Règles et faits transversaux

- Les courants éthérés sont requis pour voler dans les zones d'Heavensward à Dawntrail ; ils s'ouvrent après la quête *Divine Intervention* (niveau 50, Heavensward) `[R]` CGW.
- Nombres actuels : 4 courants de terrain + 5 de quêtes (ShB, EW) ; 10 + 5 (DT). XIVAPI (AetherCurrentCompFlgSet) donne exactement 5 quêtes et 4 ou 10 courants sans quête par zone `[V]`. Amh Araeng : 9 depuis Endwalker `[R]`.
- Une source ancienne (Icy Veins) dit qu'à Amh Araeng on ne peut pas tout ramasser avant d'être revenu plus loin dans l'épopée `[R]`.
- Le premier courant de quête de chaque zone est la quête d'épopée de la zone ; les quatre autres sont des quêtes annexes ouvertes par des étapes de l'épopée.

## Données par zone

### shadowbringers

Zones : Lakeland, Kholusia, Amh Araeng, Il Mheg, The Rak'tika Greatwood, The Tempest. Rangs d'épopée : CGW Shadowbringers Main Scenario Quests.

#### lakeland

- Grand-Lac (*Lakeland*). Courants de terrain lus (CGW, page Aether Currents) : 9.0/17.5 ; 18.4/19.4 ; 33.7/16.8 ; 32.5/28.5.
- XIVAPI : AetherCurrentCompFlgSet 13, quêtes 68840, 68916, 68920, 68921, 68922 ; 4 courants de terrain sans quête.
- Écarts ou recoupements : 9.0/17.5 : Icy Veins donne 9.4 / 17.7 (liste ancienne).
- Coordonnées de départ des quêtes lues sur CGW (page de la zone) : 68922 : 7.4/14.4, 68921 : 8.0/17.0, 68920 : 6.1/15.4, 68916 : 12.0/16.4, 68840 : 8.5/9.7.

#### kholusia

- Kholusia (*Kholusia*). Courants de terrain lus (CGW, page Aether Currents) : 20.2/21.1 ; 33.9/10.3 ; 8.4/33.2 ; 34.4/32.5.
- XIVAPI : AetherCurrentCompFlgSet 16, quêtes 69179, 68896, 68907, 69073, 69092 ; 4 courants de terrain sans quête.
- Écarts ou recoupements : 20.2/21.1 : 2e source : ne couvre que le n°4 ; 34.4/32.5 : GamesHedge : 34.4 / 32.5 (plage de la Coquille fêlée).
- Coordonnées de départ des quêtes lues sur CGW (page de la zone) : 68896 : 15.3/29.5, 69073 : 18.8/17.9, 68907 : 15.3/28.6, 69092 : 12.4/9.2, 69179 : 18.7/17.6.

#### amh-araeng

- Amh Araeng (*Amh Araeng*). Courants de terrain lus (CGW, page Aether Currents) : 24.6/34.9 ; 14.6/16.7 ; 28.3/32.2 ; 30.3/10.4.
- XIVAPI : AetherCurrentCompFlgSet 14, quêtes 69157, 68911, 69039, 69047, 69061 ; 4 courants de terrain sans quête.
- Écarts ou recoupements : 14.6/16.7 : Partie ouest de la zone.
- Relu le 2026-12-21 (XIVAPI 7.58) : courant 24.6/34.9 = AetherCurrent 2818261, Level 7936878 : 24.68 / 35.01. MapMarker (plage 365 de la carte n4f3/00) : « The Pristine Palace of Amh Malik / Nouveau palais d'Amh Malik » 24.6 / 35.5 ; « Mord Souq » 26.4 / 17.0. CGW (page Amh Araeng) : « On the round platform in the center of The Pristine Palace of Amh Malik ».
- Coordonnées de départ des quêtes lues sur CGW (page de la zone) : 69061 : 11.3/17.5, 69047 : 11.8/17.4, 69039 : 12.9/16.9, 68911 : 26.8/18.5, 69157 : 15.8/29.1.

#### il-mheg

- Il Mheg (*Il Mheg*). Courants de terrain lus (CGW, page Aether Currents) : 21.2/16.5 ; 30.1/6.0 ; 21.8/4.4 ; 16.8/24.6.
- XIVAPI : AetherCurrentCompFlgSet 15, quêtes 68856, 68931, 68934, 68940, 68963 ; 4 courants de terrain sans quête.

#### raktika

- Rak'tika (*The Rak'tika Greatwood*). Courants de terrain lus (CGW, page Aether Currents) : 35.1/16.2 ; 28.2/25.5 ; 18.6/22.4 ; 13.3/31.6.
- XIVAPI : AetherCurrentCompFlgSet 17, quêtes 68876, 68980, 69192, 69003, 69014 ; 4 courants de terrain sans quête.
- Écarts ou recoupements : 35.1/16.2 : Icy Veins : 35.1 / 16.2 ; 28.2/25.5 : Icy Veins : 28.2 / 25.5.

#### tempest

- La Tempête (*The Tempest*). Courants de terrain lus (CGW, page Aether Currents) : 5.3/19.4 ; 28.2/15.9 ; 22.4/11.2 ; 29.1/7.2.
- XIVAPI : AetherCurrentCompFlgSet 18, quêtes 69189, 69124, 69128, 69129, 69130 ; 4 courants de terrain sans quête.
- Écarts ou recoupements : 5.3/19.4 : TheGamer : 5.3 / 19.4 ; 22.4/11.2 : TheGamer : 22.8 / 11.2 ; Twinfinite : 22.7 / 11.3 ; 29.1/7.2 : TheGamer : 29.2 / 7.1.

### endwalker

Zones : Labyrinthos, Thavnair, Garlemald, Mare Lamentorum, Elpis, Ultima Thule. Rangs d'épopée : CGW Endwalker Main Scenario Quests.

#### labyrinthos

- Le Labyrinthos (*Labyrinthos*). Courants de terrain lus (CGW, page Aether Currents) : 18.9/35.0 ; 10.5/34.7 ; 36.4/22.8 ; 28.4/6.1.
- XIVAPI : AetherCurrentCompFlgSet 20, quêtes 69984, 70016, 70020, 69856, 69865 ; 4 courants de terrain sans quête.
- Écarts ou recoupements : 18.9/35.0 : Liste ancienne : 18.8 / 35.0 ; 28.4/6.1 : Liste ancienne : 28.3 / 6.1.

#### thavnair

- Thavnair (*Thavnair*). Courants de terrain lus (CGW, page Aether Currents) : 17.9/32.2 ; 20.4/7.2 ; 23.8/14.6 ; 32.4/18.2.
- XIVAPI : AetherCurrentCompFlgSet 21, quêtes 69952, 69739, 70025, 69795, 70030 ; 4 courants de terrain sans quête.
- Écarts ou recoupements : 17.9/32.2 : Gamer Guides : 17.9 / 32.2 ; 23.8/14.6 : Mithrie : 23.8 / 14.5.

#### garlemald

- Garlemald (*Garlemald*). Courants de terrain lus (CGW, page Aether Currents) : 17.7/29.9 ; 25.3/34.3 ; 29.1/11.8 ; 9.4/14.9.
- XIVAPI : AetherCurrentCompFlgSet 22, quêtes 69931, 69752, 70034, 69768, 70038 ; 4 courants de terrain sans quête.
- Écarts ou recoupements : 25.3/34.3 : TechRaptor : 25.4 / 34.3 ; 29.1/11.8 : Deux guides : 29.1 / 11.8.

#### mare-lamentorum

- Mare Lamentorum (*Mare Lamentorum*). Courants de terrain lus (CGW, page Aether Currents) : 22.3/18.1 ; 11.8/9.5 ; 27.8/9.5 ; 22.0/10.4.
- XIVAPI : AetherCurrentCompFlgSet 23, quêtes 69943, 69776, 69777, 69789, 70052 ; 4 courants de terrain sans quête.
- Écarts ou recoupements : 22.3/18.1 : Icy Veins : 22.3 / 18.1.

#### elpis

- Elpis (*Elpis*). Courants de terrain lus (CGW, page Aether Currents) : 34.0/23.6 ; 6.3/29.7 ; 13.4/7.6 ; 10.3/24.9.
- XIVAPI : AetherCurrentCompFlgSet 24, quêtes 69973, 69824, 69849, 70043, 70047 ; 4 courants de terrain sans quête.
- Écarts ou recoupements : 34.0/23.6 : Icy Veins : 34.0 / 23.6.

#### ultima-thule

- Ultima Thulé (*Ultima Thule*). Courants de terrain lus (CGW, page Aether Currents) : 32.2/26.2 ; 34.7/29.7 ; 21.7/6.3 ; 14.8/14.2.
- XIVAPI : AetherCurrentCompFlgSet 25, quêtes 69999, 69878, 69882, 69891, 69890 ; 4 courants de terrain sans quête.
- Écarts ou recoupements : 21.7/6.3 : PCGamesN : 21.8 / 6.5 ; 14.8/14.2 : Icy Veins : 14.8 / 14.2.

### dawntrail

Zones : Urqopacha, Kozama'uka, Yak T'el, Shaaloani, Heritage Found, Living Memory. Rangs d'épopée : CGW Dawntrail Main Scenario Quests.

#### urqopacha

- Urqopacha (*Urqopacha*). Courants de terrain lus (CGW, page Aether Currents) : 28.5/16.7 ; 12.3/11.6 ; 17.4/17.4 ; 29.7/7.8 ; 18.7/9.8 ; 17.5/20.3 ; 5.2/23.5 ; 22.8/36.4 ; 28.8/21.2 ; 29.4/26.7.
- XIVAPI : AetherCurrentCompFlgSet 26, quêtes 70431, 70575, 70587, 70583, 70591 ; 10 courants de terrain sans quête.
- Écarts ou recoupements : 12.3/11.6 : Escapist : 12.3 / 11.6 ; 29.7/7.8 : Escapist : 29.8 / 7.8 ; 17.5/20.3 : Escapist : 17.5 / 20.3 ; 5.2/23.5 : Escapist : 5.2 / 23.5 ; 28.8/21.2 : Escapist : 28.8 / 21.2 ; 29.4/26.7 : Escapist : 29.4 / 26.6 ; Worlar's Echo s'ouvre avec n°20 [?].

#### kozamauka

- Kozama'uka (*Kozama'uka*). Courants de terrain lus (CGW, page Aether Currents) : 27.4/7.7 ; 9.4/17.8 ; 8.7/11.7 ; 39.8/13.4 ; 31.8/14.5 ; 15.6/34.3 ; 22.4/27.2 ; 6.4/23.9 ; 24.0/31.9 ; 31.1/38.1.
- XIVAPI : AetherCurrentCompFlgSet 27, quêtes 70424, 70600, 70617, 70610, 70621 ; 10 courants de terrain sans quête.
- Écarts ou recoupements : 27.4/7.7 : Twinfinite : 27.4 / 7.7 ; 8.7/11.7 : Un autre guide : 8.7 / 11.5 ; 22.4/27.2 : Many Fires s'ouvre avec n°20 [?] ; 6.4/23.9 : Destructoid : 6.4 / 23.9.

#### yak-tel

- Yak T'el (*Yak T'el*). Courants de terrain lus (CGW, page Aether Currents) : 19.1/10.9 ; 29.7/10.5 ; 10.4/18.7 ; 17.5/6.7 ; 33.6/26.1 ; 19.1/33.9 ; 22.2/21.4 ; 7.9/26.2 ; 25.5/24.6 ; 36.4/35.7.
- XIVAPI : AetherCurrentCompFlgSet 28, quêtes 70445, 70630, 70646, 70639, 70650 ; 10 courants de terrain sans quête.
- Écarts ou recoupements : 36.4/35.7 : Mamook s'ouvre avec n°44.
- Relu le 2026-12-21 (XIVAPI 7.58), courants 4 et 10 : Level 10509548 : 17.80 / 6.45 ; Level 10509555 : 36.46 / 35.77. MapMarker (plage 624, carte y6f3/00) : « Yak Awak Tsoly » 18.6 / 8.0 ; « Mamook » 35.9 / 32.0. Les textes CGW (« Just north of Yak Awak Tsoly », « Down the path southeast of the Mamook aetheryte ») ne contredisent pas ces positions.

#### shaaloani

- Shaaloani (*Shaaloani*). Courants de terrain lus (CGW, page Aether Currents) : 27.3/31.5 ; 7.2/19.8 ; 9.4/14.4 ; 17.6/20.4 ; 9.0/27.9 ; 20.2/17.9 ; 29.0/11.3 ; 34.4/13.1 ; 25.1/20.2 ; 34.6/23.1.
- XIVAPI : AetherCurrentCompFlgSet 29, quêtes 70461, 70666, 70674, 70676, 70680 ; 10 courants de terrain sans quête.
- Relu le 2026-12-21 (XIVAPI 7.58), positions carte et altitude monde : n°2 Level 10509567 : 7.30 / 19.89 (alt. 33) ; n°5 Level 10509570 : 9.08 / 27.97 (alt. -9) ; n°7 Level 10509573 : 29.11 / 11.33 (alt. -17) ; n°8 Level 10509574 : 34.42 / 13.14 (alt. -12) ; n°9 Level 10509575 : 25.18 / 20.31 (alt. 12).
- MapMarker (plage 625, carte x6f1/00), EN / FR : Lake Toari / Lac Toari 31.5 / 15.3 ; Otsekarri Shore / Écore d'Otsekarri 34.0 / 13.1 ; Mehwahhetsoan 27.7 / 10.1 ; Sheshenewezi Springs / Sources de Sheshenewezi 15.7 / 19.2 ; Tonatenyawi 8.1 / 21.2 ; Yowekwa Canyon / Canyon de Yowekwa 9.8 / 29.0 ; Shaaloani Station / Gare de Shaaloani 19.6 / 15.2 ; Yoweya-hwitto Cemetery / Cimetière de Yoweya-hwitto 10.9 / 17.8.
- Textes CGW (page Shaaloani) en désaccord avec ces positions : n°2 « Mountain on the East side of town » ; n°5 « East end of the canyon, behind a stone pillar » ; n°8 « On top of a plateau, in the middle of nowhere » ; n°9 « East side of the lake Toari, in a small set of mountains » (8 et 9 probablement intervertis [?]).

#### heritage-found

- L'Hoirie recouvrée (*Heritage Found*). Courants de terrain lus (CGW, page Aether Currents) : 29.4/25.9 ; 25.5/7.8 ; 23.0/18.5 ; 33.6/17.6 ; 35.1/11.1 ; 9.7/12.1 ; 9.4/26.8 ; 15.7/16.1 ; 20.8/28.1 ; 12.3/35.3.
- XIVAPI : AetherCurrentCompFlgSet 30, quêtes 70480, 70689, 70692, 70695, 70696 ; 10 courants de terrain sans quête.
- Écarts ou recoupements : 9.7/12.1 : Mithrie : 9.7 / 12.0 ; 9.4/26.8 : Mithrie : 9.4 / 26.8 ; 15.7/16.1 : Mithrie : 15.7 / 16.2.

#### living-memory

- La Mémoire vivante (*Living Memory*). Courants de terrain lus (CGW, page Aether Currents) : 7.5/30.9 ; 36.5/28.4 ; 11.1/35.1 ; 26.1/32.3 ; 33.9/34.2 ; 31.6/8.4 ; 10.2/11.3 ; 37.7/10.7 ; 24.8/15.3 ; 11.8/20.4.
- XIVAPI : AetherCurrentCompFlgSet 31, quêtes 70494, 70710, 70712, 70714, 70715 ; 10 courants de terrain sans quête.

