# Sources — fiche d'instance : Dun Scaith

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le raid date du patch 3.5 (janvier 2017). Les notes officielles, de 3.5 à 7.58, ne signalent aucune refonte des combats ; le combat contre Proto-Ultima a été ajouté au patch 3.55a et des indices visuels ont changé au patch 6.2 (voir `scaith-patchs`). Quatre guides tiers indépendants décrivent les combats : le Console Games Wiki (CGW), Next Stage (en français, janvier 2017), FFXIV Pocket Guide et Raven's Reminders. Aucun n'a été revérifié en jeu au patch 7.58.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 3.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/90b258adbe7c1ef535530f57905a50ded89b58e5/ | 2026-12-31 | 3.5 | Officiel : ajout du raid, niveau, IL, effectif, durée, quête d'accès, PNJ, quête préalable, composition |
| Lodestone FR — notes de la mise à jour 3.55a | https://fr.finalfantasyxiv.com/lodestone/topics/detail/c05f1002763451f7e2a42eec298dfbc3ff43678a/ | 2026-12-31 | 3.55a | Officiel : combat contre Proto-Ultima ajouté au jeu, quête « Objet volant non identifié » |
| Lodestone FR — notes des mises à jour 2.1 à 7.58 (136 pages) | liste : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | 2.1 à 7.58 | Officiel : copies téléchargées le même jour, cherchées sur « Dun Scaith », « Proto-Ultima », « L'armée des ombres » ; voir `scaith-patchs` |
| CGW — Dun Scaith | https://ffxiv.consolegameswiki.com/wiki/Dun_Scaith (texte brut, `action=raw`) | 2026-12-31 | page actuelle | Infobox, objectifs, deux passages, tous les boss |
| CGW — Where Shadows Reign, Unidentified Flying Object, Proto Ultima, pages des boss | `…/Where_Shadows_Reign`, `…/Unidentified_Flying_Object`, `…/Proto_Ultima`, `…/Deathgaze_Hollow`, etc. (`action=raw`) | 2026-12-31 | 3.5 et 3.55a (infobox) | Quêtes : donneur, coordonnées, précédente et suivante ; statut de Proto-Ultima |
| Next Stage — FFXIV : Guide du Raid « Dun Scaith » | https://www.next-stage.fr/2017/01/ffxiv-guide-du-raid-dun-scaith.html | 2026-12-31 | 22 janvier 2017 (3.5) | En français : tous les boss à la sortie du raid, donc avant Proto-Ultima ; le serveur renvoie un code 406 mais la page complète |
| FFXIV Pocket Guide — Dun Scaith (Normal) | https://ffxiv.guide/hw/dun-scaith | 2026-12-31 | site de l'époque Stormblood | Attaque par attaque : mortalis nihil, Ferdiad nihil, Scáthach, Diabolos ; Proto-Ultima et la servante « à venir » |
| Raven's Reminders — Dun Scaith | https://ravensreminders.com/tldrguide/dun-scaith/ | 2026-12-31 | non datée | Aide-mémoire très court ; cite la servante, pas Proto-Ultima ; renvoie à CGW et Gamer Escape |
| GameRant — How to Start Unidentified Flying Object Quest | https://gamerant.com/final-fantasy-14-start-unidentified-flying-object-quest/ | 2026-12-31 | 17 avril 2021 | Condition d'apparition de Proto-Ultima ; presque rien sur le combat |
| Pocket Guide, version d'Akurosia | https://ffxivguide.akurosia.org/hw/dun-scaith.html | 2026-12-31 | « Dawntrail », page en chantier | Liste des attaques et états relevés dans des journaux de combat, par ennemi ; aucune consigne |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, TerritoryType, Map, MapMarker, ParamGrow, Quest, BNpcName, Action, Status (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, objectifs, cartes et repères, formes et durées des attaques |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/z2r3/01 à `/05` | 2026-12-31 | même version | Cinq cartes, 2048 × 2048 |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Mission 220 ; quêtes 67909, 67822, 67016 |

Lues mais non retenues : Eorzean Tavern (https://eorzeantavern.com/dun-scaith/, « Current for Patch 7.58 ») suit le texte du CGW point par point : ce n'est pas un recoupement. FFXIV.wtf (https://ffxiv.wtf/allianceraids/dun-scaith/) mélange les guides et se trompe sur plusieurs attaques. FFXIV Info ne donne que la quête et le butin. Aywren (18 janvier 2017) est un récit de partie.
Illisibles : Gamer Escape, Final Fantasy Wiki (Fandom), Siliconera et GameFAQs (403, anti-robot). Thonky n'a pas de page pour ce raid. Les vidéos citées n'ont pas été regardées.

## scaith-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Dun Scaith | Dun Scaith | ContentFinderCondition 220 |
| Where Shadows Reign | L'armée des ombres | Quest 67909 |
| Freedom for Our Skies | Le combat pour la liberté | Quest 67822 |
| Unidentified Flying Object | Objet volant non identifié | Quest 67016 |
| Deathgaze Hollow | mortalis nihil | BNpcName 5507 |
| void sprite | élémentaire du vide | BNpcName 5508 |
| void crystal / unblinking eye | cristal du vide / œil imperturbable | BNpcName 5502, 5505 |
| Dun Scaith parthenope / dragon | parthénope / dragon de Dun Scaith | BNpcName 5503, 5504 |
| Ferdiad Hollow / Ferdiad's fool | Ferdiad nihil / fou de Ferdiad | BNpcName 5509, 5514 |
| wailing Atomos / cursing Atomos | gueule gémissante / gueule maudissante | BNpcName 5510, 5511 |
| aether / aetherial chakram | sphère éthérée / chakram éthéré | BNpcName 5512, 5513 |
| Shadowcourt handmaiden | servante de la Cour des ombres | BNpcName 5506 |
| Proto Ultima / proto bit / aether collector | Proto-Ultima / proto-foret / accumulateur d'éther | BNpcName 3780, 3782, 3781 |
| Allagan dreadnaught | cuirassé Dreadnaught allagois | BNpcName 5276 |
| Scathach / Connla / shadow limb | Scáthach / Connla / main ombrale | BNpcName 5515, 5517, 5516 |
| Shadowcourt jester / hound, chimera poppet | bouffon de la Cour des ombres / familier de la Reine, chimère en peluche | BNpcName 5519, 5521, 5518 |
| Diabolos Hollow | Diabolos nihil | BNpcName 5526 |
| lifegate / deathgate / night hound | porte de vie / porte de mort / molosse nocturne | BNpcName 5522, 5523, 5525 |
| diabolic gate / shadow dahak / shadowsphere | porte d'outre-monde / dahaka ombral / sphère ombrale | BNpcName 2568, 5524, 5520 |
| Void Death / Void Death IV | Mort du néant / Giga Mort du néant | Action 7294 (8,4 s), 7312 (rayon 10) ; 7298 |
| Void Aero II / III / IV | Extra / Méga / Giga Vent du néant | Action 7288, 7290 (3 s) et 7309 (6 s), 7292 et 7311 (ligne longue de 31, large de 60) |
| Void Blizzard III / IV | Méga / Giga Glace du néant | Action 7306 (cône de rayon 40), 7307 (rayon 40, 5 s) |
| Doomsay / Spike of Darkness / Bolt of Darkness | Malédiction funeste / Pointes des ténèbres / Éclair des ténèbres | Action 7300, 7761, 7315 (ligne longue de 31, large de 20, 6,8 s) |
| Dark II | Extra Ténèbres | Action 7318 (cône de rayon 50) |
| Void Call | Appel du néant | Action 7669 (20 s, cristaux), 7188 (9 s, portes) |
| Petrifying Eye / Dark Wave | Œil pétrifiant / Vague de ténèbres | Action 7672, 7779 (5 s) ; 7707 (rayon 11) |
| Jongleur's X / Jester's Reap | Jongleur fou / Bouffon du roi | Action 7320 (5 s), 7745 (cône de rayon 10) |
| Wormhole / Debilitator / Flameflow | Vortex / Débilitant / Flot de flammes | Action 7322 (6,5 s), 7334, 7335 |
| Blackbolt / Blackfire | Éclair noir / Feu noir | Action 7341 (rayon 6, 5 s), 7339 (rayon 7, 9 s) |
| Lucky Pierrot / Icefall / Jester's Reward / Jester's Jig | Pierrot chanceux / Chute de glace / Récompense du bouffon / Gigue du bouffon | Action 7343, 7344, 7331 (cône de rayon 28, 8 s), 7333 |
| Aetherochemical Laser / Aetherochemical Flare | Laser magismologique / Brasier magismologique | Action 7574 à 7576 (lignes longues de 65, larges de 8), 7762 |
| Light Pillar / Eikonizer / Flare Star | Colonne lumineuse / Casse-Primordial / Astre flamboyant | Action 7589, 7597, 7588 (7 s) |
| Aetherial Pool / Citadel Buster / Supernova | Attraction éthéréenne / Casse-citadelle / Démence spatiale | Action 7587, 7595 (ligne longue de 65, large de 10), 7593 (60 s) |
| Rotoswipe / Wrecking Ball | Rotofauche / Boule de démolition | Action 4556, 4557 |
| Blood Rain / Blood Sword / Beguiling Mist | Pluie de sang / Épée sanglante / Brume lugubre | Action 7683, 7682, 7684 |
| Thirty Thorns / Arrows / Souls / Cries / Sickles | Trente épines / flèches / âmes / cris / faucilles | Action 7467 à 7475 (7470 : rayon 8, 1,5 s ; 7472 : ligne longue de 35, large de 8) |
| Shadespin / Shadesmite / Shadethrust | Tourbillon ombral / Frappe ombrale / Transpercement ombral | Action 7454 (4 s) et 7456 (cône de rayon 30), 7453 (rayon 15, 1,5 s), 7459 (ligne longue de 40, large de 5) |
| Pitfall / Nox / Blinding Shadow | Embûche / Nox / Ombre aveuglante | Action 7377 (5 s), 7458 (rayon 10), 7476 |
| Particle Beam | Rayon explosif | Action 7204 à 7207, 7463 à 7466 |
| Nightmare / Ultimate Terror / Ruinous Omen / Night Terror | Cauchemar / Terreur ultime / Mauvais présage / Terreur nocturne | Action 7182 (4 s), 7186 (4 s), 7184 (15 s), 7187 (rayon 10) |
| Noctoshield | Nocto-bouclier | Action 7183 |
| Hollow Camisado / Hollow Night / Hollow Nightmare | Camisado nihil / Nuit nihil / Cauchemar nihil | Action 7193, 7197 (rayon 8), 7200 (4 s) |
| Hollow Terror / Hollow Omen / Pavor Inanis | Terreur nihil / Présage nihil / Pavor inanis | Action 7201 (4 s), 7202 (15 s), 7199 |
| Shadethrust (Diabolos nihil) / Blindside / Earth Shaker | Transpercement ténèbreux / Mystification / Secousse | Action 7194, 7208, 7210 (cône) |
| Critical Gravity / Double Edge / Deep Flow | Gravitation critique / Double tranchant / Flux des ténèbres | Action 7767, 7211, 7189 (28 s) |
| Blessing of the Void | Bénédiction du néant | Status 777 (réduit les dégâts subis, toutes les attaques sont des coups critiques) |
| Shadow Links | Chaînes d'ombre | Status 1147 (ralentit, dégâts périodiques) |
| Doom / Windburn / Frostbite / Flesh Wound / Bleeding | Glas / Brûlure du vent / Gelure / Blessure physique / Saignement | Status 910, 269, 268, 264, 273 : tous marqués « peut être dissipé » |
| Fire / Water Resistance Down II | Résistance au feu / à l'eau réduite+ | Status 1137, 1157 |
| Hysteria / Petrification / Sleep | Hystérie / Pétrification / Sommeil | Status 296, 610, plusieurs lignes |
| Esuna, Arm's Length, Surecast (actions de joueur) | Guérison, Portée de bras, Stoïcisme | Action 7568, 7548, 7559 |

Remarques. Le CGW nomme *Void Blizzard II* le cône rayé et *Void Blizzard III* les dégâts ; les données n'ont que Méga Glace du néant (*Void Blizzard III*). Il nomme *Magitek Ray* les trois lasers de Proto-Ultima ; les données et les relevés d'Akurosia donnent *Aetherochemical Laser*. Le français de *Diffractive Laser* (Action 7594) est « Rayon accélérateur », le même que celui de l'anneau des proto-forets (*Integrated Aetheromodulator*, 7582) : la fiche décrit ces attaques sans leur donner de nom français. « Transpercement ténèbreux » est l'orthographe des données. Une autre ligne de *Diffractive Laser* (Action 7583, cône de rayon 20) s'appelle « Laser diffractif » : c'est sans doute celle des proto-forets `[?]`.

## scaith-mission

- ContentFinderCondition 220 : niveau requis 60, synchronisé à 60, niveau d'objet requis 235, `ItemLevelSync` 0 ; InstanceContent 30047, territoire 627, carte 343 (`z2r3/01`) `[O]`. Sans plafond propre, l'équipement reste plafonné par le niveau : ParamGrow 60 donne 270 `[O]`.
- ContentMemberType 4 et notes 3.5 : trois équipes de 8, chacune d'un tank, deux soigneurs et cinq DPS ; 120 minutes `[O]`.
- Objectifs (InstanceContentTextData 14100 à 14106 et 14140) `[O]` : Vaincre le mortalis nihil ; Atteindre le Rostrum ; Vaincre Ferdiad nihil ; Atteindre les Grâces de la Reine ; Vaincre Proto-Ultima ; Vaincre Scáthach ; Vaincre Diabolos ; Vaincre Diabolos nihil. Aucun nom n'est masqué. Le CGW liste les mêmes sans Proto-Ultima `[R]`.
- La description de la mission (ContentFinderConditionTransient 220) et les répliques (14107 à 14173) racontent l'intrigue : non reprises (SPOILER).
- Aucun guide lu ne donne à une équipe A, B ou C une tâche propre. FFXIV Pocket Guide dit seulement que les trois marques d'Extra Vent visent un joueur par équipe `[R]`.
- Raven's Reminders et FFXIV Pocket Guide : chez Scáthach, les attaques sont très rapides et peu ou pas annoncées au sol ; il faut guetter ses gestes `[V]`. FFXIV Pocket Guide le dit aussi de la ligne de Diabolos nihil `[R]`.

## scaith-deblocage

- Notes 3.5 `[O]` : combattants et mages de niveau 60 ; niveau d'objet 235 ou plus ; inscription de 1 à 8 joueurs dans l'Outil de mission ; quête d'accès « L'armée des ombres », donnée par Stacia dans L'Écume des cieux d'Abalathia (6.2, 5.8) ; condition : avoir fini la quête « Le combat pour la liberté ».
- XIVAPI, Quest 67909 : quête précédente 67822 « Le combat pour la liberté », elle-même précédée de 67821 « Un défi à double enjeu », qui ouvre La Cité défendue de Mhach `[O]`. Il faut donc avoir fini le deuxième raid de la série.
- CGW (quête) : Stacia, mer des nuages X:6.2 Y:5.8 ; étapes : parler à deux personnages au Paddock, puis entrer dans le raid `[R]`.
- Série facultative : aucune quête de l'épopée ne la demande dans les données lues ; elle appartient au journal « Ombre de Mhach » `[O]`.

## scaith-patchs

Recherche dans les 136 pages de notes officielles `[O]` :

- 3.5 : ajout du raid. 3.55a : le combat spécial contre Proto-Ultima, montré aux Fan Festivals 2016/2017, « est désormais disponible dans le jeu » ; quête « Objet volant non identifié » (Slipslix, Idyllée 7.7, 4.2), qui demande d'avoir fini « Le combat pour la liberté » et d'avoir accès à Dun Scaith. 3.57 : fin de la limite hebdomadaire du butin.
- 4.1, 4.5, 6.5, 7.2 : récompenses, inscription, missions aléatoires. 6.4 : correction d'un blocage pendant le combat contre Ferdiad nihil. 7.0 : rangé dans « Raids en alliance (Heavensward) ».
- 6.2 : les indices visuels associés à certains mécanismes ont été modifiés dans plusieurs missions, dont celle-ci. Les notes ne disent pas lesquels : les couleurs de marques données par les guides de 2017 peuvent avoir changé.
- Aucune note ne parle d'une refonte ni de boss retouchés.

## scaith-salles

- Cinq cartes (Map 343 à 347) `[O]` : `z2r3/01` Dame Radlia, `z2r3/02` Ruines de Dun Scaith, `z2r3/03` Donjon délabré, `z2r3/04` Toit du donjon, `z2r3/05` Interstice dimensionnel.
- Repères nommés (MapMarker), en % de l'image `[O]` : Pont principal (46.5, 50.7) sur la première ; Marché lugubre (51.4, 70.4), Passage lugubre (38.4, 70.4), Beffroi (31.2, 70.6), Scène (*The Rostrum*, 25.4, 62.1), Cirque de la Rose noire (25.4, 51.8), Hall de la Rose noire (25.4, 42.0), Fierté de la Reine (25.4, 35.3), Donjon délabré (25.6, 15.1) sur la deuxième ; Grâces de la Reine (50.1, 44.6) sur la troisième ; Théâtre lunaire (49.7, 45.2) sur la quatrième. La salle que les objectifs français appellent « le Rostrum » est la « Scène » de la carte : même nom anglais.
- Ferdiad nihil au Rostrum et Scáthach aux Grâces de la Reine : l'objectif « Atteindre… » qui précède chacun nomme la salle `[O]`. Les deux passages portent chez le CGW le nom de leur salle (*The Mercantile*, *The Thoroughfare*) `[R]`.
- Mortalis nihil sur le Pont principal : seul espace de la première carte, et tous les guides situent le combat sur le pont d'un vaisseau `[V]`.
- Proto-Ultima à la Fierté de la Reine : déduit `[?]` (seule grande salle ronde de la deuxième carte après la Scène, sur le chemin du Donjon délabré ; le CGW place le combat entre Ferdiad et Scáthach). Les deux Diabolos au Théâtre lunaire : déduit `[?]` (seule salle de la carte suivante, après Scáthach). La petite salle ronde de l'Interstice dimensionnel serait celle du dahaka ombral `[?]` : la fiche ne la montre pas.
- Orientation du pont `[?]` : le CGW parle de murs violets aux deux bouts de l'arène et de deux longs côtés ouverts. La carte dessine un vaisseau couché d'ouest en est, large d'environ 30 unités, ce qui correspond à la longueur de Giga Vent (31) : les côtés ouverts seraient le nord et le sud, les murs l'ouest et l'est. La place exacte des murs n'est pas connue.
- Trajet : la carte montre un seul chemin sur la deuxième carte, coupé en plates-formes disjointes. Ordre recoupé par le CGW (Marché, puis Passage, puis Ferdiad) `[R]` ; aucun guide ne décrit comment on passe d'une plate-forme à l'autre : les sauts du tracé (2 → 3, 7 → 8, 8 → 9, 13 → 14, 15 → 16, 16 → 17) sont des segments droits `[?]`.

## scaith-mortalis

Premier boss, le mortalis nihil. Quatre guides.

- Arène : un pont de navire dont on peut tomber (CGW, FFXIV Pocket Guide). CGW : pas de mur sur les deux côtés, le boss passe d'un côté à l'autre ; un mur violet à chaque bout. Next Stage : le boss a une large cible, sans placement particulier pour le corps à corps `[V]` pour la chute.
- Mort du néant (*Void Death*). CGW : grande zone rouge et noire au centre, qui attire plusieurs fois ; fuir sans s'arrêter ; tue ceux qui y sont pris ; Stoïcisme ou Portée de bras annulent l'attraction, de préférence après la première. Next Stage : attire plusieurs fois de suite, rester le plus loin possible, sprint utile. FFXIV Pocket Guide : attire deux fois avant de tuer ; courir vers le bord. Raven : courir loin `[V]`.
- Extra Vent (*Void Aero II*). CGW : trois joueurs marqués en vert posent une tornade, à l'écart ; y entrer donne Brûlure du vent, qu'Esuna enlève. Next Stage, FFXIV Pocket Guide, Raven : même consigne `[V]`.
- Cône rayé (*Void Blizzard*). CGW : éventail de glace ; se mettre sur les côtés ou dans les intervalles ; Gelure sinon. FFXIV Pocket Guide : cône rayé de blanc, se tenir entre les bandes `[V]`.
- Méga Vent (*Void Aero III*). CGW : tornade au centre, dégâts selon la distance et repoussement en ligne droite depuis le centre ; se placer contre un des murs violets, dans l'axe, sinon on tombe. Next Stage : se coller contre un rebord sûr. FFXIV Pocket Guide : être aligné avec les murs. Raven : ne pas être entre la tornade et le vide `[V]`.
- Éclair des ténèbres (*Bolt of Darkness*). CGW : en seconde moitié, aussitôt après Méga Vent, le boss se place près d'un mur et tire une large colonne en travers ; aller au mur où il n'est pas ; donne Saignement. FFXIV Pocket Guide : touche une moitié du navire ; se faire pousser vers la moitié vide `[V]`.
- Giga Glace puis Giga Vent. CGW : deux marques, puis des blocs de glace à leur place ; le boss lance aussitôt Giga Vent, qui jette par-dessus bord ceux qu'un bloc n'arrête pas ; se tenir en face d'un bloc ; une seule marque en seconde moitié ; Stoïcisme ou Portée de bras possibles. Next Stage : s'éloigner des deux marques, puis se coller à un bloc ; le boss change de côté. FFXIV Pocket Guide : deux marques d'un même côté, puis le boss passe de l'autre ; se placer devant un bloc. Raven : entre le boss et le bloc `[V]`.
- Malédiction funeste (*Doomsay*). CGW : Glas sur un ou deux joueurs, que les soigneurs enlèvent avec Esuna, sinon la mort ; plus fréquent en seconde moitié. Raven : l'enlever `[V]`.
- Pointes des ténèbres (*Spike of Darkness*). FFXIV Pocket Guide : coup modéré sur le tank principal `[R]`.
- Carrés gris et Giga Mort (*Void Death IV*). CGW : des carrés gris se posent sur le pont ; pendant Giga Mort, ils tuent ceux qui s'y tiennent. Next Stage : on peut y marcher le reste du temps. FFXIV Pocket Guide : ils finissent par couvrir le pont si le combat dure. Raven : rester hors des carrés sombres `[V]`.
- Élémentaires du vide. CGW : deux, à tuer, cône d'Extra Ténèbres à éviter. Next Stage : à éliminer vite, très large zone `[V]`.

## scaith-passages

- Marché lugubre. CGW : trois cristaux du vide, qui incantent lentement Appel du néant dès qu'on en touche un ; un cristal qui finit devient une parthénope, sans mécanique notable. Next Stage : trois cristaux à éliminer vite avant Appel du néant (il appelle la pièce « Le Rostrum ») `[V]`.
- Passage lugubre. CGW : quatre cristaux et deux yeux imperturbables, immobiles, qui lancent Œil pétrifiant (ne pas les regarder) ; puis un dragon, dont Vague de ténèbres frappe autour de lui. Next Stage : tuer d'abord les yeux, puis les serpents, puis le dragon `[V]` pour l'ordre des priorités. Next Stage attribue aux yeux des vulnérabilités, le CGW et les relevés d'Akurosia une pétrification `[?]`.

## scaith-ferdiad

Deuxième boss, Ferdiad nihil. Quatre guides.

- Placement. Next Stage : boss dos au groupe. CGW et FFXIV Pocket Guide : Bouffon du roi (*Jester's Reap*), cône devant lui `[V]`. Jongleur fou (*Jongleur's X*) : gros coup sur le tank (CGW, FFXIV Pocket Guide, Raven) `[V]`.
- Faux. CGW : trois joueurs marqués ; les faux restent au sol et blessent ceux qui s'approchent (Blessure physique, qu'Esuna enlève) ; s'écarter. Next Stage : trois joueurs, flèche orange, lame tournoyante à leur place. FFXIV Pocket Guide : marques orange `[V]`.
- Vortex (*Wormhole*). CGW : des gueules bleues et jaunes ; l'une est reliée à un anneau jaune ou à une boule bleue, et l'attaque sort de l'autre gueule de la même couleur : sous elle si c'est l'anneau, loin d'elle si c'est la boule ; ensuite deux liens à la fois : deux boules, se mettre à angle droit de la ligne qui joint les deux jumelles, jamais au centre ; un anneau et une boule, sous la jumelle de la gueule liée à l'anneau. Next Stage : même mécanisme (trou de ver entre gueules de même couleur). FFXIV Pocket Guide : courir sous la gueule de même couleur qui n'est pas liée à l'anneau. Raven : résumé par couleur, bleu s'écarter, jaune se rapprocher `[V]`. Données : deux explosions, rayon 20 et rayon 75 `[O]`.
- Débilitant puis Flot de flammes. CGW : tout le monde devient fragile au feu ou à l'eau ; marcher sur une flaque change sa couleur ; fragile à l'eau : toutes rouges ; fragile au feu : toutes bleues ; dégâts sur tous selon le nombre de flaques fausses. Next Stage, FFXIV Pocket Guide, Raven : même règle `[V]`.
- Éclair noir (*Blackbolt*, *Blackblot* chez CGW) : marque de regroupement (CGW, FFXIV Pocket Guide) `[V]`. Feu noir (*Blackfire*) : cercles qui grandissent, trouver un grand espace libre (CGW, FFXIV Pocket Guide) `[V]`.
- Phase des fous. CGW : vers 60 %, le boss devient intouchable au milieu ; des gueules gémissantes crachent des fous de Ferdiad droit devant elles ; tuer les fous ; l'un incante Œil pétrifiant ; puis les fous foncent vers des gueules au bord et ressortent au centre (Pierrot chanceux), Chute de glace sous un joueur, et Récompense du bouffon couvre la moitié de la salle et tue ; recommence tant qu'il reste des fous ; Gigue du bouffon blesse tout le monde à la fin. Next Stage : vers la moitié, ennemis à éliminer vite qui changent de place, se tourner pour Œil pétrifiant. FFXIV Pocket Guide : tuer les renforts, grande zone sur une moitié de l'arène `[V]` ; le seuil diffère (60 % ou la moitié).

## scaith-proto

Proto-Ultima. Une seule description complète, celle du CGW : `[R]`.

- Présence. CGW : depuis 3.55a, Proto-Ultima remplace la servante de la Cour des ombres. GameRant (2021) : Proto-Ultima n'apparaît, en troisième boss, que si un joueur du raid a accepté la quête « Objet volant non identifié » ; l'article ne dit pas qui on affronte sinon. Raven's Reminders cite toujours la servante et pas Proto-Ultima. Divergent `[?]`. L'objectif « Vaincre Proto-Ultima » existe dans les données ; aucun objectif ne nomme la servante `[O]`.
- Servante de la Cour des ombres. Next Stage : Appel du néant fait venir des gluants à tuer vite, qui laissent une flaque de poison ; Pluie de sang, dégâts sur tous ; Brume lugubre charme les joueurs, qu'un étourdissement peut empêcher. Raven : Épée sanglante, gros coup sur le tank ; Pluie de sang ; ne pas avoir de flaque entre soi et le boss, car un joueur séduit marche vers lui `[V]`.
- Lasers. CGW : trois lignes annoncées, la première dans une direction au hasard, puis deux à 45° de part et d'autre ; cône non annoncé devant le boss, gros coup pour le tank ; cercles de Colonne lumineuse qui poursuivent des joueurs ; Brasier magismologique, dégâts sur tous `[R]`. Données : lignes longues de 65, larges de 8 `[O]`.
- Orbe. CGW : le boss devient intouchable, une orbe avec une marque de regroupement apparaît au milieu (Casse-Primordial) : tout le monde dessus, puis vers les murs, car un Astre flamboyant fait d'autant plus mal qu'on en est près ; le pourtour devient dangereux et repousse ; puis deux Astres opposés, à fuir tous les deux ; puis Casse-citadelle, une ligne à travers le milieu `[R]`.
- Renforts. CGW : deux cuirassés à prendre par les tanks (Rotofauche, cône ; Boule de démolition, cercle) ; puis des proto-forets immobiles à détruire vite, qui font un anneau étroit puis un grand cône ; le boss redevient attaquable `[R]`.
- Fin. CGW : trois accumulateurs d'éther, immobiles, à détruire pour que le boss redevienne vulnérable, puis le vaincre avant la fin de Démence spatiale, qui tue tout le monde ; le délai est large `[R]`. Données : incantation de 60 secondes, compte à rebours affiché à partir de 50 secondes `[O]`.
- GameRant : il faut finir le boss avant son autodestruction `[R]`, ce qui recoupe Démence spatiale.

## scaith-scathach

Scáthach. Quatre guides.

- Trente épines (*Thirty Thorns*). CGW : trois coups sur le tank, non annoncés, puis une zone autour d'elle, très courte : sortir du corps à corps. FFXIV Pocket Guide : guetter son saut. Raven : trois coups, puis la zone `[V]`. Next Stage ne cite que la zone, trop rapide pour le corps à corps. Données : rayon 8, 1,5 s `[O]`.
- Tourbillon ombral (*Shadespin*). Ses ailes s'agrandissent et frappent de part et d'autre. FFXIV Pocket Guide, Raven, Next Stage : se tenir devant ou derrière. CGW : les ailes frappent deux quarts opposés, en diagonale (avant gauche et arrière droit, ou l'inverse) ; se mettre dans un quart sans aile `[V]` pour « pas sous une aile », `[?]` pour la forme exacte. Next Stage réserve l'avant au tank.
- Bond. CGW : pendant qu'elle a ses ailes, elle fonce ailleurs et frappe autour d'elle bien plus large que Trente épines. Next Stage : se téléporte et lance une lourde zone autour d'elle. FFXIV Pocket Guide (*Thirty Sickles*) : repoussement, puis saut au hasard avec une zone `[V]`. Données : Frappe ombrale, rayon 15, 1,5 s `[O]`.
- Ombres au sol (*Shadow Links*). CGW : un message, la salle s'assombrit : ne plus bouger, sinon des mains ralentissent et font saigner. FFXIV Pocket Guide : ni bouger, ni utiliser une attaque qui déplace. Raven : ne plus bouger ni attaquer. Next Stage : bouger le moins possible (la phrase suivante de son texte dit l'inverse, sans doute par erreur), mais fuir si elle bondit sur vous `[V]`.
- Transpercement ombral (*Shadethrust*). Elle se tourne vers le groupe et frappe en ligne : s'écarter (quatre guides) ; un cercle sombre apparaît dans son dos (FFXIV Pocket Guide, Raven) `[V]`.
- Trente flèches (*Thirty Arrows*). CGW : une flaque bleue, puis des lignes qui en partent, en étoile ou l'une après l'autre. FFXIV Pocket Guide : colonnes bleues, s'éloigner de la flaque. Next Stage : zone à distance à éviter `[V]`.
- Connla. CGW : Embûche (*Pitfall*) : une marque de proximité, puis Connla en sort ; un autre tank le prend et on le tue loin d'elle ; proche, il la renforce ; vivant trop longtemps, il fait échouer le raid. FFXIV Pocket Guide, Next Stage : le tenir loin d'elle, le tuer vite ; Raven : le tenir loin d'elle `[V]`.
- Nox. CGW : marque rouge et noire : les orbes suivent le joueur, qui s'éloigne sans s'arrêter. FFXIV Pocket Guide : courir le long du bord. Next Stage : rester en mouvement, à l'écart `[V]`.
- Trente âmes : dégâts sur tous (FFXIV Pocket Guide, Raven, Next Stage) `[V]`. Trente cris : marque de regroupement sur le tank principal (FFXIV Pocket Guide) `[R]`.
- Mains ombrales. CGW : liées à un joueur, elles le tuent en l'atteignant ; les regarder les arrête ; il faut les tuer ; le lien peut changer de joueur. FFXIV Pocket Guide, Raven : les regarder. Next Stage : les autres les tuent `[V]`.
- Renforts. CGW : à 50 %, elle s'enferme dans un cocon ; bouffons, chimères en peluche et familier de la Reine (attaques de chimère, à interrompre) ; les tuer tous avant qu'elle n'en sorte, sinon échec ; des tours à occuper, un joueur chacune. Next Stage : les éliminer vite ; Voix du bélier, s'éloigner, Voix du dragon, se rapprocher ; il place les cercles avec Connla, avant cette phase, et demande plus de monde au centre. FFXIV Pocket Guide : tuer les chimères en occupant les cercles. Raven : un joueur au moins par cercle `[V]` ; le moment et le nombre au centre diffèrent `[?]`. Données : Ombre aveuglante, rayon 60, 5 s `[O]`.

## scaith-diabolos

Diabolos, premier combat. Quatre guides.

- Cauchemar (*Nightmare*) : tourner le dos, sinon Sommeil (CGW, Next Stage, FFXIV Pocket Guide) `[V]`.
- Terreur ultime (*Ultimate Terror*) : anneau ; tout près ou très loin (CGW, Next Stage, FFXIV Pocket Guide) `[V]`.
- Mauvais présage (*Ruinous Omen*) : gros dégâts sur tous (quatre guides) `[V]`. Terreur nocturne (*Night Terror*) : regroupement sur un joueur (CGW, Next Stage, FFXIV Pocket Guide) `[V]`.
- CGW : la plupart de ses incantations s'arrêtent si on l'étourdit `[R]` ; les données lui donnent un Nocto-bouclier, qui résiste à l'étourdissement `[O]`.
- Le CGW cite aussi une ligne devant lui (*Shadethrust*) ; les relevés d'Akurosia ne la donnent qu'à Diabolos nihil : non retenue ici `[?]`.
- Porte de vie et portes de mort. CGW : tuer la porte de vie cinq fois ; elle se remplit à chaque fois, avec plus de vie ; tuer les portes de mort dès qu'elles apparaissent, sinon des chiens en sortent. FFXIV Pocket Guide et Raven : quatre fois. Next Stage : plusieurs fois, vers 50 % de la vie du boss ; portes de mort à éliminer vite dès avant `[V]` ; le nombre diffère (quatre ou cinq).

## scaith-nihil

Diabolos nihil, second combat. Quatre guides.

- Reprise. CGW, FFXIV Pocket Guide : après un échec ici, on ne refait pas le premier combat `[V]`.
- Bouclier. CGW : il commence avec un bouclier qui absorbe les dégâts et rend critiques tous ses coups ; Camisado nihil peut alors tuer le tank : actions défensives, soins rapides. Raven : gros dégâts sur le tank au début, à cause des critiques. Next Stage : barrière à détruire, Camisado nihil demande des défenses fortes. FFXIV Pocket Guide : coup lourd sur le tank `[V]`.
- Transpercement ténèbreux : ligne devant lui (CGW, Next Stage, FFXIV Pocket Guide, qui ajoute qu'il se tourne vers un joueur au hasard) `[V]`.
- Porte d'outre-monde (*Diabolic Gate*). CGW : grande porte au centre, cercle lumineux ; une partie du raid y entre et tue le dahaka ombral ; hors de l'arène, à l'intérieur, on meurt ; qui entre se décide d'ordinaire sur le moment ; l'échec fait perdre tout le raid. Next Stage : quelques attaquants entrent, les autres détruisent les deux portes de gauche et de droite ; à l'intérieur, des zones rouges détruisent le sol, rester collé à l'ennemi. FFXIV Pocket Guide : des joueurs désignés. Raven : quelques joueurs `[V]`. Données : Flux des ténèbres, incantation de 28 secondes `[O]`.
- Nuit nihil (*Hollow Night*). CGW : marque de regroupement et regard partant du joueur marqué ; il s'écarte un peu du boss, les autres se mettent entre les deux en lui tournant le dos. FFXIV Pocket Guide : se regrouper en tournant le dos au joueur marqué. Next Stage : marque violette et œil, partager ; il dit de ne pas regarder le boss ; Hystérie sinon `[V]` pour partager sans regarder le joueur marqué, retenu contre Next Stage.
- Nox : deux joueurs poursuivis, courir loin du groupe (CGW, FFXIV Pocket Guide) `[V]`. Secousse (*Earth Shaker*) : CGW, trois joueurs marqués, un cône part du boss vers chacun, s'écarter ; Next Stage, deux marques ; FFXIV Pocket Guide, marques bleues `[V]`.
- Cauchemar nihil : tourner le dos (CGW, Next Stage), sinon Glas, qu'un soigneur enlève (CGW, FFXIV Pocket Guide) `[V]`. Terreur nihil : anneau, tout près ou très loin (CGW, FFXIV Pocket Guide) ; Next Stage dit de s'éloigner ; inflige Chaînes d'ombre (FFXIV Pocket Guide) `[V]`.
- Présage nihil : gros dégâts sur tous (CGW, FFXIV Pocket Guide, Raven) ; Pavor inanis : de même (Next Stage). Mystification (*Blindside*) : regroupement sur le tank principal (CGW, FFXIV Pocket Guide) `[V]`.
- Rayon explosif (*Particle Beam*). Cercles à occuper. FFXIV Pocket Guide : un joueur au moins dans chacun, davantage au centre. Next Stage : pareil, à partir de 50 % environ. Raven : plusieurs joueurs au centre. CGW : le centre est réservé aux tanks `[V]` pour occuper tous les cercles ; pour le centre, tanks ou groupe `[?]`.
- Gravitation critique. CGW : aller toucher les orbes rouges au bord, loin du groupe. Next Stage : un seul joueur les détruit, pas trop vite, chacune fait mal. FFXIV Pocket Guide : les tanks libres s'en chargent, à l'écart `[V]`.
- Double tranchant. CGW : le boss frappe plus fort mais perd de la vie peu à peu `[R]`, comme le dit l'état des données `[O]`.

## scaith-limites

- Proto-Ultima : une seule source pour le combat, et sa présence reste incertaine.
- Schémas indicatifs, en % du recadrage de la salle. Places des gueules, des cercles, des blocs de glace, des flaques et orientation du pont : `[?]`.
- Tourbillon ombral n'a pas de schéma : les guides ne décrivent pas la même forme.
- Les couleurs des marques viennent de guides antérieurs au patch 6.2 (indices visuels modifiés).
