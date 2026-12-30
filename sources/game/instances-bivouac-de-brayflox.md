# Sources — fiche d'instance : le Bivouac de Brayflox (normal et brutal)

Compilé le 2026-12-30, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon normal a été refait au patch 6.1 (CGW : « Progression was overhauled in patch 6.1 as part of the implementation of Duty Support » ; Icy Veins parle du « leveling dungeon overhaul ») : les guides écrits avant (FFXIV Guild, Gamer Escape, et la page Thonky pour le boss final) décrivent un ancien combat contre Aiatar. Le brutal date du patch 2.2 ; CGW note qu'il a été mis à jour au patch 6.1 « to use more modern visual indicators » ; aucune source lue ne dit l'avoir revérifié au patch 7.58, et les guides de 2014 peuvent donc se tromper sur ce qui est signalé au sol ou non.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Brayflox's Longstop | https://ffxiv.consolegameswiki.com/wiki/Brayflox%27s_Longstop (lu en texte brut, `action=raw`) | 2026-12-30 | non daté (page actuelle : Renforts, refonte du 6.1) | Objectifs, quatre boss, coffres et leurs coordonnées |
| CGW — pages Great Yellow Pelican, Inferno Drake, Hellbender, Aiatar | https://ffxiv.consolegameswiki.com/wiki/Aiatar (et les trois autres, `action=raw`) | 2026-12-30 | 2.0 (infobox) | Seule la page d'Aiatar donne des coordonnées (10, 6) |
| CGW — The Things We Do for Cheese ; Curds and Slay | https://ffxiv.consolegameswiki.com/wiki/The_Things_We_Do_for_Cheese , `…/Curds_and_Slay` (`action=raw`) | 2026-12-30 | 2.0 ; 2.2 | Quêtes de déblocage, étapes, donneurs |
| CGW — Brayflox's Longstop (Hard) | https://ffxiv.consolegameswiki.com/wiki/Brayflox%27s_Longstop_(Hard) (`action=raw`) | 2026-12-30 | 2.2 (infobox), stratégie non datée | Objectifs, trois boss |
| CGW — pages Illuminati Commander, Magitek Vangob G-III, Gobmachine G-VI | https://ffxiv.consolegameswiki.com/wiki/Gobmachine_G-VI (et les deux autres, `action=raw`) | 2026-12-30 | 2.2 | Fiches sans stratégie ni coordonnées |
| Gamer Escape — Brayflox's Longstop | https://ffxiv.gamerescape.com/wiki/Brayflox%27s_Longstop (`action=raw`) | 2026-12-30 | 2.0 (infobox) ; texte d'avant le 6.1 pour Aiatar | Déblocage, Renforts, parcours, coffres des gobelins |
| Gamer Escape — Brayflox's Longstop (Hard) | https://ffxiv.gamerescape.com/wiki/Brayflox%27s_Longstop_(Hard) (`action=raw`) | 2026-12-30 | 2.2 (infobox) | Tableaux d'attaques des trois boss, conseils, coffres |
| Thonky — Brayflox's Longstop, Dungeon Guide | https://thonky.com/final-fantasy-xiv/duties/brayfloxs-longstop | 2026-12-30 | page non datée | Parcours pas à pas, quatre boss ; boss final décrit comme avant le 6.1 ; pas de page brutal (404) |
| Icy Veins — Brayflox's Longstop Dungeon Guide and Loot List | https://www.icy-veins.com/ffxiv/brayfloxs-longstop-dungeon-guide | 2026-12-30 | « Last Updated: Jul 5, 2023 » (après le 6.1) | Quatre boss, indépendant de CGW ; pas de page brutal (404) |
| FFXIV Guild — FFXIV ARR Brayflox's Longstop Dungeon Guide | https://ffxivguild.com/ff14-brayfloxs-longstop-dungeon-a-realm-reborn/ | 2026-12-30 | publié le 2013-08-28, modifié le 2018-04-12 (avant le 6.1) | Stratégie d'origine ; utile pour le draconide et la mousse, périmé pour Aiatar |
| FFXIV Info — Brayflox's Longstop (Hard) Dungeon | https://www.ffxivinfo.com/dungeons/brayfloxs-longstop-hard | 2026-12-30 | modifié le 2021-03-28 (écrit pour 2.2) | Déblocage, trois boss |
| GameSkinny — FFXIV: Brayflox's Longstep Hard Gobmachine G-VI Guide | https://www.gameskinny.com/tips/ffxiv-brayfloxs-longstep-hard-gobmachine-g-vi-guide/ | 2026-12-30 | publié le 2014-03-27 (2.2) | Dernier boss du brutal seulement |
| Lodestone FR — Base de données d'Éorzéa, les deux donjons | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/e371c7ab919/ , `…/40681f6c94a/` | 2026-12-30 | « Version : mise à jour 7.58 » | Noms français, niveau, boss ; ne donne pas la quête de déblocage |
| XIVAPI v2, feuilles BNpcName, Action, Status, EObjName, EventItem, PlaceName, Map (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-30 | version de données a6763f1ad063eb10 | Noms français officiels ; SizeFactor des cartes |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/s1d2/00 , `…/s1d6/00` | 2026-12-30 | même version | Dessin des salles et des passages |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-30 | 7.58 | Missions 8 et 20 ; quêtes 66368 et 66947 |

Illisibles ou non lus : Final Fantasy Wiki sur Fandom (403), Millenium (recherche en 410, pas de guide trouvé), Thonky et Icy Veins pour le brutal (404), SegmentNext et guildwork.com (non lus : écrits en 2013, avant la refonte).

Erreur relevée : Icy Veins donne « Skeletons in Her Closet » comme quête requise ; CGW, Gamer Escape et Thonky donnent tous *The Things We Do for Cheese*, retenue ici.

## bivouac-de-brayflox-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Brayflox's Longstop | le Bivouac de Brayflox | ContentFinderCondition 8 ; PlaceName 36 |
| Brayflox's Longstop (Hard) | le Bivouac de Brayflox (brutal) | ContentFinderCondition 20 ; PlaceName 1351 |
| Eastern La Noscea | Noscea orientale | PlaceName 32 |
| Raincatcher Gully | Ravine des Cueillepluies | PlaceName 168 |
| great yellow pelican | grand pélican jaune | BNpcName 1280 |
| violet back | dronte échine-pourpre | BNpcName 1282, 1296 |
| sable back | dronte échine-brune | BNpcName 1283 |
| inferno drake | draconide des brasiers | BNpcName 1284 |
| tempest biast | biast des tempêtes | BNpcName 1285 |
| hellbender | ménopome | BNpcName 1286 |
| queer bubble | mousse suspecte | BNpcName 1383 |
| Aiatar | Aiatar | BNpcName 1279 |
| deep jungle coeurl | coeurl des jungles profondes | BNpcName 1297 |
| goblin pathfinder | fureteur gobelin | BNpcName 1298, 1299 |
| Brayflox Alltalks | Brayflox mains-propres | BNpcName 1300 |
| Runstop Headgate | entrée de l'Arrêt | EObjName 2001462 |
| Runstop Headgate Key | Clef de la porte de l'Arrêt | EventItem 2000521 |
| Runstop Gutgate | porte secondaire de l'Arrêt | EObjName 2001463 |
| Longstop Gutgate | porte secondaire du Bivouac | EObjName 2001466 |
| Hammer Beak | Bec marteau | Action 504 |
| Numbing Breath | Haleine engourdissante | Action 506 |
| Poison Breath | Haleine empoisonnée | Action 507 |
| Slumber Breath | Haleine soporifique | Action 508 |
| Burning Cyclone | Cyclone brûlant | Action 517 |
| Levinshower | Électrocution terrestre | Action 518 |
| Bang Toss | Bombe sonore | Action 990 |
| Bog Bomb | Bombe bourbeuse | Action 978 |
| Effluvium | Effluves | Action 979 |
| Bog Bubble | Bulle bourbeuse | Action 980 |
| Stagnant Spray | Eau stagnante | Action 981 |
| Peculiar Light | Lumière sinistre | Action 982 |
| Touchdown | Atterrissage | Action 564 |
| Toxic Vomit | Vomi toxique | Action 563, 28656, 28657 |
| Burst | Éclatement | Action 28658 |
| Salivous Snap | Claquement baveux | Action 558, 28659 |
| Dragon Breath | Souffle de dragon | Action 559, 28660 |
| Esuna | Guérison | Action 126 |
| Poison | Poison | Status 18 (« Des dégâts périodiques de poison sont subis ») |
| Paralysis | Paralysie | Status 17 (« empêche parfois d'effectuer des actions ») |
| Sleep | Sommeil | Status 3 (« Le sommeil empêche toute action ») |
| Magic Vulnerability Up | Vulnérabilité magique augmentée | Status 60 (« Les dégâts magiques reçus sont augmentés ») |
| Blaze Spikes | Pointes de feu | Status 197 (« Une barrière protectrice de feu blesse les attaquants ») |
| Bind | Entrave | Status 13 (« Tout déplacement est impossible ») |
| Stun | Étourdissement | Status 2 |
| Illuminati commander | commandant de la Main indigo | BNpcName 2548 |
| Illuminati sniper | sniper de la Main indigo | BNpcName 2654 |
| Illuminati glider | voltigeur de la Main indigo | BNpcName 2656 |
| Illuminati soldier | soldat de la Main indigo | BNpcName 2660 |
| magitek vangob G-III | gobavant-garde magitek G-III | BNpcName 2549 |
| gobmachine G-VI | gobtank G-VI | BNpcName 2547 |
| giant bomb | bombe géante | BNpcName 2650 |
| bomb | bombe | BNpcName 2667 |
| Career | Affolement | Action 1918 |
| Goblin Rush | Charge gobeline | Action 1920, 2181 |
| Bomb Toss | Lancer de bombe | Action 1921, 2182 |
| Needle Burst | Rafale d'épines | Action 1924 |
| Flame Thrower | Crache-flammes | Action 1931 |
| Oversurge | Surtension | Action 2177 |
| Drill Cannons | Canon-foreur | Action 1940 |
| Swiftmake Checkgate | barrière improvisée | EObjName 2002184 |

Les lignes 28656 à 28660 de la feuille Action se suivent (Vomi toxique deux fois, Éclatement, Claquement baveux, Souffle de dragon) : ce sont des actions ajoutées bien après les lignes 558 à 564 d'origine, ce qui concorde avec un combat d'Aiatar refait `[O]` pour l'existence des lignes ; le lien avec la refonte du 6.1 est une déduction.

Non tranchés, donc non nommés en français dans la fiche :

- *Bombardment*, le cercle au sol du gobtank G-VI : deux noms français existent, « Détonation » (Action 1932, voisine de Crache-flammes 1931) et « Bombardement » (Action 2140 et suivantes) ; la ligne 1932 est la plus probable, sans preuve.
- L'attaque en cercle du ménopome sur un joueur : *Bog Bubble* (Bulle bourbeuse) pour CGW et Thonky, *Bog Bomb* (Bombe bourbeuse) pour Icy Veins ; les deux actions existent aux lignes voisines.
- *Effluvium* (Effluves) : Icy Veins écrit « Effluviation », nom absent des données.

Quêtes `[O]` (cache du jeu) :

- 66368 « La troisième Merveille » (*The Things We Do for Cheese*), niveau 32, épopée (genre 1), Noscea orientale, prérequis 66367. Son champ `missions` est vide ; le lien avec le donjon vient des guides (ci-dessous). Pas de copie homonyme dans les données.
- 66947 « Une recette bien gardée » (*Curds and Slay*), niveau 50, Mor Dhona, prérequis 70058 « L'ultime passe d'armes » (*The Ultimate Weapon*, épopée). Les données disent qu'elle ouvre la mission 20, « le Bivouac de Brayflox (brutal) ».

Cartes `[O]` (XIVAPI Map) : `s1d2/00` (normal, ligne 45) et `s1d6/00` (brutal, ligne 146), SizeFactor 200 toutes deux, sans décalage. Une coordonnée du jeu *c* tombe à (c − 1) × 200 / 100 / 41 × 100 % de l'image, la formule de `tools/cartes.py`.

## bivouac-de-brayflox-normal

Le Bivouac de Brayflox (*Brayflox's Longstop*), mission 8 : niveau 32, synchronisé au 34, 4 joueurs `[O]` (cache du jeu, Lodestone).

- Entrée en Noscea orientale (*Eastern La Noscea*), 14, 24 `[V]` (CGW, infobox `entrance-coordinates` ; Icy Veins « x14, y24 »). Description du donjon (texte du jeu cité par CGW et Gamer Escape) : un campement gobelin fondé par Brayflox dans la jungle de la ravine des Cueillepluies `[V]`. La quête fait prendre un bac jusqu'au quai de la ravine des Cueillepluies, puis marcher vers l'ouest `[R]` (CGW, journal de la quête).
- Déblocage : quête d'épopée *The Things We Do for Cheese* (« La troisième Merveille »), niveau 32 `[V]` (CGW `req-quest` et `unlocks`, Gamer Escape `Unlock Quest`, Thonky « unlocked by the level 32 Main Scenario Quest »).
- Renforts (*Duty Support*) possibles `[V]` (CGW `modes = … duty support` et tableau des quatre PNJ ; Gamer Escape `Duty Support = x`).
- Quatre boss, dans cet ordre : Great Yellow Pelican (grand pélican jaune), Inferno Drake (draconide des brasiers), Hellbender (ménopome), Aiatar, le dernier `[V]` (CGW, Thonky, Icy Veins, Lodestone pour le premier).
- Objectifs affichés `[V]` (CGW, Gamer Escape) : rejoindre un allié, entrer dans l'Arrêt de Brayflox, atteindre *Mudstop Watergush*, arriver au cœur du Bivouac, vaincre Aiatar.

Parcours :

- Au départ, un fureteur gobelin (*Goblin Pathfinder*) donne la clef de la première porte, l'entrée de l'Arrêt (*Runstop Headgate*) `[V]` (Thonky : « Go northwest to find a Goblin Pathfinder… Go east to the Runstop Headgate » ; Icy Veins : « Straight ahead, on the eastern side of the first area » ; Gamer Escape : « locate a nearby Goblin Pathfinder who will give you a key »). Sa place exacte diffère d'un guide à l'autre (nord-ouest pour Thonky, côté est pour Icy Veins) `[?]`.
- Le premier boss est juste derrière cette porte `[V]` (Thonky : « Beyond the gate, you are attacked by a Great Yellow Pelican » ; Gamer Escape : « Inside you will face the Great Yellow Pelican »).
- Entre le premier et le deuxième boss, des fureteurs gobelins sont attaqués quand on approche ; en sauver un avant qu'il meure donne un coffre de plus ; c'est facultatif `[V]` (CGW, Gamer Escape, Thonky, Icy Veins). Quatre coffres `[V]` (CGW, Icy Veins), aux coordonnées 12.8, 9.6 ; 12.5, 10.0 ; 12.0, 8.3 ; 11.5, 9.9 `[V]` (CGW, Gamer Escape). Thonky : un gobelin suit le groupe vers le nord, puis trois zones à l'écart (au nord, au sud, en haut d'une rampe au sud-ouest), que la plupart des joueurs sautent `[R]`.
- Le deuxième boss est à l'ouest de cette zone `[R]` (Thonky : « Go to the area to the west ») ; le coffre de 11.5, 9.9 est « on top of the hill overlooking the boss » `[R]` (Gamer Escape).
- Après le deuxième boss, une porte s'ouvre ; un tunnel mène à une grande zone ouverte pleine d'ennemis (un lac, d'après Gamer Escape) ; longer la paroi de gauche évite la plupart des ennemis `[V]` (Thonky : « stay along the left wall » ; Gamer Escape : « hug the left wall once you have reached the lake »).
- Après le troisième boss, attendre un instant : la porte suivante s'ouvre ; au bout du tunnel, toucher la porte secondaire du Bivouac (*Longstop Gutgate*) pour l'ouvrir `[R]` (Thonky).
- Le boss final est dans la zone la plus au nord de la carte ; la zone d'avant a des culs-de-sac sans coffre, à ignorer `[R]` (Thonky). Un coeurl des jungles profondes (*Deep Jungle Coeurl*), à l'écart du chemin, est facultatif et ne donne plus de récompense : la plupart des groupes l'ignorent `[V]` (CGW, Icy Veins : « used to give bonus loot, but no longer does since the leveling dungeon overhaul »). Gamer Escape promet encore un coffre pour le coeurl et un autre en longeant la paroi de gauche du lac : écrit avant la refonte, non repris.
- Positions. Aiatar : 10, 6 `[R]` (CGW, page du boss, coordonnées arrondies à l'unité), soit vers 43.9 %, 24.4 % de l'image, à côté de la salle ronde tout au nord (centre vers 47.6 %, 26.6 %), ce qui concorde avec Thonky (« northernmost area ») `[V]` pour la salle. Coffres des gobelins : 57.6 %, 42.0 % ; 56.1 %, 43.9 % ; 53.7 %, 35.6 % ; 51.2 %, 43.4 %, tous dans la zone que la carte nomme *Brayflox's Runstop*. Aucune source ne donne de coordonnées pour les trois premiers boss.
- Lecture de la carte `s1d2/00` (interprétation, pas une source) : un sentier quitte la carte par l'est au niveau de la première zone (vers 64 %, 56 %), ce qui concorde avec une arrivée par l'est depuis le quai ; cette zone a une alcôve au nord (vers 56.6 %, 50 %) et une porte au nord-est (vers 60.6 %, 51.3 %) qui donne sur une salle ronde (centre vers 61.2 %, 48.6 %), prise pour la salle du grand pélican jaune ; un couloir monte au nord-ouest vers *Brayflox's Runstop* ; à l'ouest, une salle (centre vers 49.5 %, 41.5 %) est dominée par une butte où tombe le coffre de 11.5, 9.9, prise pour la salle du draconide des brasiers ; un passage descend au sud-ouest vers le lac, dont on sort au nord-ouest (vers 39.1 %, 44.3 %) par un tunnel jusqu'à la porte secondaire (vers 40.7 %, 40.5 %), puis le campement et, au nord, la salle ronde d'Aiatar. Le ménopome n'est situé par aucune source : Thonky dit seulement qu'après lui une porte s'ouvre sur le tunnel de la porte secondaire.

Great Yellow Pelican (grand pélican jaune) :

- Le combat commence avec trois drontes échine-pourpre (*Violet Back*) ; les tuer d'abord `[V]` (Thonky : « three Violet Backs. Kill the Violet Backs first » ; Icy Veins : « starts with three Violet Back adds. Focus these monsters » ; CGW : des drontes au début et pendant le combat). D'autres drontes arrivent ensuite `[V]` (CGW « periodically », Thonky, Icy Veins, Gamer Escape). Icy Veins : la vague suivante compte deux drontes échine-pourpre et un dronte échine-brune (*Sable Back*) `[R]`.
- Les drontes échine-pourpre empoisonnent (Haleine empoisonnée, *Poison Breath*) ; ce Poison se retire `[V]` (CGW « cleansable Poison », Icy Veins « Healers can use Esuna »). Icy Veins : c'est un souffle devant eux, le tank les tourne dos au groupe `[R]`.
- Le dronte échine-brune lance Haleine soporifique (*Slumber Breath*), un cône qu'on peut esquiver et qui endort (Sommeil) `[V]` (Thonky, Icy Veins).
- Haleine engourdissante (*Numbing Breath*) : cône parti du boss, qui inflige Paralysie `[V]` (CGW, Thonky, Icy Veins) ; Paralysie qui se retire `[R]` (CGW « cleansable »). Icy Veins : visée sur le tank, à lancement visible ; tourner le boss dos au groupe et esquiver `[R]`.
- Bec marteau (*Hammer Beak*) : coup sans lancement, modéré `[V]` (CGW ; Icy Veins : sur le tank).
- Thonky cite un troisième dronte, *Blue Back* (*Petribreath*), que Gamer Escape liste parmi les ennemis ; ni CGW ni Icy Veins n'en parlent `[?]`, non repris.
- Gamer Escape et FFXIV Guild (avant le 6.1) décrivent des renforts à tenir loin du soigneur : non repris.

Inferno Drake (draconide des brasiers) :

- Cyclone brûlant (*Burning Cyclone*) : attaque qui touche tout ce qui est devant lui ; le tank le tourne dos au groupe `[V]` (Icy Veins : « a simple cleave on the tank. Make sure to face the boss away from the party » ; Thonky : « will hit everyone in front of it » ; FFXIV Guild : « cone attack… position the drake away from the other party members »).
- Vers 75 % de sa vie, un biast des tempêtes (*Tempest Biast*) apparaît `[V]` pour le seuil (CGW « At 75% health », Gamer Escape « At about 75% ») ; il poursuit Brayflox dans la salle `[V]` (Thonky, Icy Veins, FFXIV Guild). Le tuer en priorité `[V]` (Thonky : « Focus your attacks on the Tempest Biast until it dies » ; Gamer Escape : « should be dealt with first » ; FFXIV Guild). CGW : c'est le tank qui le prend `[R]`. Son attaque Électrocution terrestre (*Levinshower*) est un cône léger `[R]` (CGW) ; Icy Veins : il vise Brayflox, ne pas rester près d'elle `[R]`.
- Brayflox attire régulièrement le draconide sur elle (Bombe sonore, *Bang Toss*, d'après CGW ; « Provoke » d'après Gamer Escape), puis court vers un joueur pris au hasard ; le draconide lance alors Cyclone brûlant de ce côté ; s'écarter de Brayflox `[V]` (CGW, Gamer Escape : « wait a few moments after Brayflox comes to a stop and then move to dodge » ; Icy Veins : « Keep avoiding Brayflox »). Icy Veins : cela commence après la mort du biast, et une réplique de Brayflox l'annonce `[R]`.
- Pointes de feu (*Blaze Spikes*) sur le draconide : légers dégâts en retour à qui le frappe (au corps à corps d'après CGW) ; négligeable `[V]` (CGW « very light damage », Icy Veins « negligible… can just be healed through »).
- Un étourdissement annule Cyclone brûlant `[R]` (CGW).
- La mort des deux ouvre la porte suivante `[R]` (Thonky).

Hellbender (ménopome) :

- Une attaque en cercle autour d'un joueur pris au hasard, sans lancement (CGW : *Bog Bubble*, dégâts modérés ; Thonky : *Bog Bubble* ; Icy Veins : *Bog Bomb*, sur un joueur autre que le tank, inévitable) `[V]` pour l'attaque, nom non tranché (voir bivouac-de-brayflox-noms).
- Eau stagnante (*Stagnant Spray*) : cône à lancement visible, vers la cible principale (le tank) ; s'en écarter `[V]` (CGW, Thonky, Icy Veins).
- Lumière sinistre (*Peculiar Light*) : zone en cercle autour du boss, qui inflige Vulnérabilité magique augmentée ; s'éloigner `[V]` (CGW, Thonky, Icy Veins). CGW : l'effet se retire `[R]`. Icy Veins : + 5 % de dégâts magiques subis `[R]`.
- Effluves (*Effluvium*) : le boss enferme un joueur pris au hasard dans une mousse suspecte (*Queer Bubble*) ; les autres frappent la mousse pour le libérer `[V]` (CGW, Thonky, Icy Veins, Gamer Escape, FFXIV Guild). Thonky : après un certain montant de dégâts `[R]` ; Icy Veins : sur un joueur autre que le tank, qui subit des dégâts continus `[R]`. Ce que peut faire le joueur enfermé : immobilisé avec des malus (CGW : Entrave, dégâts physiques et magiques réduits, Œdème), « can still use combat actions » (Thonky), « cannot perform any actions » (Icy Veins) `[?]`, non repris.
- Quand la vie du ménopome est basse, Aiatar atterrit dans l'arène et le tue : vers 15 % (CGW), 20 % (Icy Veins), 25 % (Gamer Escape) `[V]` pour l'évènement, `[?]` pour le seuil. Atterrissage (*Touchdown*) : dégâts très légers et repoussement à partir du point où il se pose `[V]` (CGW, Icy Veins).
- Aiatar reste ensuite : Souffle de dragon (*Dragon Breath*), ligne vers un joueur pris au hasard, à esquiver `[V]` (CGW, Icy Veins) ; Poison si on est touché `[R]` (CGW). Claquement baveux (*Salivous Snap*) sur le tank, avec Poison `[R]` (CGW). Il s'envole quand sa vie atteint 70 % (CGW) ou 75 % (Gamer Escape), ce qui termine le combat `[V]` pour le départ, `[?]` pour le seuil exact.
- Thonky dit qu'Aiatar tue le ménopome « before flying away », sans combat : écrit avant la refonte, non repris.

Aiatar :

- Claquement baveux (*Salivous Snap*) : gros coup sur le tank (ce que les joueurs appellent un « tankbuster »), qui lui pose un Poison ; le Poison se retire `[V]` (CGW : « magical tankbuster that inflicts a cleansable Poison » ; Icy Veins : « Low damage tank buster… Healers can cleanse this poison with Esuna » ; Thonky : sur le tank, Poison).
- Souffle de dragon (*Dragon Breath*) : ligne vers un joueur pris au hasard, signalée `[V]` (CGW, Icy Veins) ; Poison pour qui est touché `[R]` (CGW ; Thonky le dit aussi, mais pour l'ancien combat).
- Vomi toxique (*Toxic Vomit*) : des zones en cercle apparaissent dans l'arène (quatre petites d'après CGW ; « random telegraphed ground AoEs » d'après Icy Veins) ; à leur place pousse une boule de poison (« poisonous pods », « poison blob ») qui grossit puis explose en une zone bien plus large ; Poison pour qui est touché ; s'en éloigner franchement `[V]` (CGW, Icy Veins).
- À partir du deuxième Vomi toxique, deux séries de boules : la seconde explose après la première ; une fois la première explosée, aller là où elle était `[V]` (CGW : « Dodge into where the first poisonous pods were after they explode » ; Icy Veins : « move again into the previous danger zones »). CGW dit « après le premier lancement », Icy Veins « au deuxième lancement » : même chose.
- Le soigneur retire le Poison avec Guérison (*Esuna*) `[V]` (CGW, Icy Veins, Thonky).
- Ancien combat (Thonky, Gamer Escape, FFXIV Guild) : flaque de poison qui rend de la vie à Aiatar (Recouvrement, *Rehabilitation*), tank qui le sort de la flaque, Pluie de granite (*Granite Rain*) `[?]` : contredit par CGW et Icy Veins, tous deux postérieurs au 6.1 ; non repris.

## bivouac-de-brayflox-brutal

Le Bivouac de Brayflox (brutal) (*Brayflox's Longstop (Hard)*), mission 20 : niveau 50, IL 55, 4 joueurs `[O]` (cache du jeu, Lodestone). Donjon différent du normal : autres boss, autre carte (`s1d6/00`) `[O]` (cache du jeu, CGW). Même entrée que le normal, en Noscea orientale, 14, 24 `[R]` (CGW, infobox `entrance-coordinates`). IL ramené à 110 `[V]` (CGW `ilvl-sync`, Gamer Escape).

- Déblocage : quête *Curds and Slay* (« Une recette bien gardée »), donnée par Bloezoeng à Mor Dhona `[V]` (CGW `req-quest` et page de la quête, 22.1, 8.7 ; Gamer Escape `Unlock Quest` ; FFXIV Info « given by Bloezoeng – Mor Dhona (X:22, Y:8) ») ; les données du jeu disent qu'elle ouvre la mission `[O]`. Prérequis : *The Ultimate Weapon* `[V]` (CGW `req-quest` de la quête, FFXIV Info) et `[O]` (cache du jeu, 70058). FFXIV Info ajoute le Bivouac normal `[R]`. Étapes de la quête : parler à Wheiskaet à Costa del Sol, puis à Brayflox à son bivouac `[R]` (CGW).
- Pas de Renforts : CGW `modes = command, explorer`, sans « duty support » `[R]`.
- Trois boss, dans cet ordre : Illuminati Commander (commandant de la Main indigo), Magitek Vangob G-III (gobavant-garde magitek G-III), Gobmachine G-VI (gobtank G-VI) `[V]` (CGW, Gamer Escape, FFXIV Info ; Lodestone pour le premier).
- Objectifs affichés `[V]` (CGW, Gamer Escape) : nettoyer *Runstop Frontblock*, libérer trois gobelins capturés, nettoyer *Brayflox's Drossdump*, ouvrir deux barrières improvisées (*Swiftmake Checkgates*), vaincre le gobtank G-VI.
- Emplacement des boss : aucune source lue ne donne de coordonnées ni ne situe les boss sur la carte. Les seuls points situés sont quatre coffres (Gamer Escape : 12.5, 11.0 ; 12.5, 10.1 ; 12.5, 9.5 ; 10.3, 8.8), rattachés à aucun boss. Pas de parcours écrit dans les sources lues.
- CGW (Trivia) : « This dungeon was updated in Patch 6.1 to use more modern visual indicators » `[R]`.
- CGW (page de la quête) : malgré son nom, le donjon n'est pas plus dur qu'un donjon d'épopée `[R]`.

Illuminati Commander (commandant de la Main indigo) :

- Des snipers de la Main indigo (*Illuminati Sniper*) apparaissent régulièrement ; chacun se relie à un joueur par un lien (ce que les joueurs appellent un « tether ») et lui tire dessus en continu `[V]` (CGW, Gamer Escape ; FFXIV Info : des snipers tout au long du combat). Un joueur qui traverse le lien devient la cible à la place `[V]` (CGW : « The tether can be intercepted by a player » ; Gamer Escape : « Walking through the tether will cause it to change targets, allowing the tank to pick up the adds »). Ils ont peu de vie, les tuer vite `[R]` (FFXIV Info). Il en vient de plus en plus `[R]` (Gamer Escape).
- Des bombes à pointes tombent au sol et explosent en croix, deux longues lignes fines vers les quatre points cardinaux `[V]` (CGW : « line AoEs pointed in each cardinal direction » ; Gamer Escape : « a cross shape with 2 long thin line AoEs » ; FFXIV Info : « a + shaped line bomb »). Plusieurs à la fois, de plus en plus avec le temps `[V]` (Gamer Escape, FFXIV Info). FFXIV Info : la bombe part de l'endroit où se tient un joueur visé `[R]` ; Gamer Escape : veiller à ne pas se laisser enfermer entre les lignes `[R]` ; FFXIV Info : il faut quatre ou cinq explosions pour tuer un joueur `[R]`.
- Lancer de bombe (*Bomb Toss*) : cercle à lancement visible autour d'un joueur `[R]` (CGW).
- Charge gobeline (*Goblin Rush*) : gros coup sur le tank `[R]` (Gamer Escape : « Tankbuster »).

Magitek Vangob G-III (gobavant-garde magitek G-III) :

- Du céruleum se répand en flaques bleues rondes qui couvrent peu à peu l'arène `[V]` (CGW, Gamer Escape, FFXIV Info). Surtension (*Oversurge*), petite zone à lancement visible autour du boss, fait exploser les flaques : gros dégâts pour qui se tient dedans `[V]` (CGW, Gamer Escape ; FFXIV Info : « the boss will set off a bomb that will cause all of the pools… to explode and disappear »). Gamer Escape : l'explosion part des flaques où se tient le boss et se propage aux flaques qui se touchent `[R]`. Le tank sort le boss des flaques `[V]` (CGW : « The tank should bring the boss out of the puddles » ; FFXIV Info : « making the tank have to move the boss »). FFXIV Info : les flaques visent des joueurs, qui se tiennent vers les bords de l'arène pour ne pas couvrir trop de terrain ; rester dans une flaque fait aussi des dégâts `[R]`.
- Des voltigeurs de la Main indigo (*Illuminati Glider*) arrivent pendant tout le combat (deux au plus à la fois d'après CGW) ; peu de vie, à tuer `[V]` (CGW, Gamer Escape, FFXIV Info). Rafale d'épines (*Needle Burst*) frappe tout le groupe, et ses dégâts dépendent de la vie qui reste aux voltigeurs `[V]` (Gamer Escape, FFXIV Info ; CGW : attaque légère sur tout le groupe, sans lancement). Les voltigeurs lancent Lancer de bombe, un cercle sur un joueur pris au hasard `[R]` (CGW).
- Canon-foreur (*Drill Cannons*) : attaque en ligne `[V]` (CGW : vers un joueur pris au hasard ; Gamer Escape : devant le boss) ; direction `[?]`.
- Affolement (*Career*) : le boss marque un joueur d'un réticule puis lui fonce dessus, dégâts modérés `[R]` (CGW).

Gobmachine G-VI (gobtank G-VI) :

- GameSkinny : le tank amène le boss au milieu de la salle `[R]`.
- Crache-flammes (*Flame Thrower*) : attaque en cône sur le tank, sans lancement ; ne pas se tenir près du tank `[V]` (CGW : « uncasted cleave to the main target » ; GameSkinny : « AoE cone attacks, so don't stand near the tank »).
- *Bombardment* : cercle au sol sous un joueur pris au hasard, à lancement visible `[V]` (CGW, GameSkinny) ; nom français non tranché (voir bivouac-de-brayflox-noms).
- Vers 75 %, 50 % et 25 % de sa vie (CGW, FFXIV Info ; GameSkinny : 75 %, 50 % et 10 %) `[V]` pour trois fois, `[?]` pour le dernier seuil, le boss devient impossible à cibler et fait le tour de la salle par le bord, en blessant et en repoussant ceux qui sont sur sa route ; rester au milieu `[V]` (CGW, Gamer Escape, FFXIV Info, GameSkinny).
- Pendant ses tours, deux ennemis arrivent (CGW : un sniper et un voltigeur ; Gamer Escape : un sniper et un soldat ; FFXIV Info et GameSkinny : deux ; GameSkinny : trois la dernière fois) ; les tuer `[V]`. Le sniper se relie à un joueur comme au premier boss `[R]` (Gamer Escape).
- Le boss largue une grande quantité de bombes sur toute la salle : pendant ses tours, quelques secondes après l'arrivée des ennemis (CGW ; Gamer Escape : « Spawn during Laps »), ou après la mort des ennemis (FFXIV Info, GameSkinny) `[?]` pour le moment exact. Les frapper les repousse ; se regrouper au milieu et utiliser des attaques de zone pour les chasser vers les bords avant qu'elles explosent `[V]` (CGW, Gamer Escape, FFXIV Info, GameSkinny). GameSkinny : mal repoussées, elles peuvent mettre tout le groupe K.-O. `[R]`. Puis le boss s'arrête et redevient ciblable `[R]` (CGW).
- Après la troisième fois, une bombe géante (*Giant Bomb*) apparaît : il faut la détruire vite, sinon elle met tout le groupe K.-O. `[V]` (CGW « must be killed quickly » ; Gamer Escape, FFXIV Info, GameSkinny : sinon l'équipe est vaincue). Pendant ce temps, le boss fonce à travers le milieu de la salle, blesse et repousse ceux qu'il touche `[V]` (CGW, Gamer Escape, FFXIV Info, GameSkinny) ; le surveiller pour voir venir la charge `[R]` (Gamer Escape).
