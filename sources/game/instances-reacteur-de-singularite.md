# Sources — fiche d'instance : Le Réacteur de singularité et Le règne de Thordan

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire et les chevaliers du combat final de l'épopée de Heavensward (3.0). La fiche et la note carrefour n'en reprennent que ce que dit reacteur-spoiler.

Deux missions distinctes : « le Réacteur de singularité » (défi d'épopée, patch 3.0) et « le règne de Thordan » (sa version extrême, patch 3.1). Une version irréelle a existé (6.5 à 7.05) ; elle n'est plus proposée.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — toutes les notes de mise à jour de l'index officiel (136 pages, 2.1 à 7.58) | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ ; la 6.1 : `…/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/` | 2026-12-31 | 2.1 à 7.58 | Recherche de « Réacteur de singularité » et « règne de Thordan » : douze pages, aucune ne modifie les combats (voir reacteur-refonte) |
| CGW — The Singularity Reactor | https://ffxiv.consolegameswiki.com/wiki/The_Singularity_Reactor (lu en texte brut, `action=raw`) | 2026-12-31 | non daté | Trois phases, chevalier par chevalier |
| Gamer Escape — The Singularity Reactor | https://ffxiv.gamerescape.com/wiki/The_Singularity_Reactor (`action=raw`) | 2026-12-31 | non daté | Trois phases, six étapes de la deuxième |
| Guide Strats — The Singularity Reactor: How To Unlock + Trial Guide | https://guidestrats.com/ffxiv-the-singularity-reactor/ (page disparue, lue dans la copie de la Wayback Machine de 2023) | 2026-12-31 | vers 2022-2023 | Ordre des attaques, effets infligés, déblocage |
| Thonky — The Singularity Reactor, Trial Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-singularity-reactor | 2026-12-31 | page non datée | Déroulé court |
| GameSkinny — The Singularity Reactor Primal Fight | https://www.gameskinny.com/7gob8/ffxiv-heavensward-the-singularity-reactor-primal-fight | 2026-12-31 | 2015-07-03 | Liste des attaques, brève |
| CGW — The Minstrel's Ballad: Thordan's Reign | https://ffxiv.consolegameswiki.com/wiki/The_Minstrel%27s_Ballad:_Thordan%27s_Reign (`action=raw`) | 2026-12-31 | non daté ; repris tel quel par la page de l'irréel (6.5) | Déroulé complet de l'extrême, tableaux de rotation |
| Guide Strats — The Minstrel's Ballad: Thordan's Reign, Unlock + Trial Guide | https://guidestrats.com/ffxiv-minstrels-ballad-thordans-reign/ (page disparue, copie de la Wayback Machine de 2023) | 2026-12-31 | vers 2022-2023 | Neuf phases, ordre des attaques |
| Tuufless — FFXIV Elemental Raid Macros, Thordan EX | https://ffxiv.tuufless.com/3.0_heavensward/extreme_trials/thordan (page disparue, copie de la Wayback Machine de 2024) | 2026-12-31 | vers 2023-2024, valable aussi pour l'irréel | Aide-mémoire des places (serveurs japonais) |
| CGW — Thordan's Reign (quête), Heavensward (quête) | https://ffxiv.consolegameswiki.com/wiki/Thordan%27s_Reign , `…/Heavensward_(Quest)` (`action=raw`) | 2026-12-31 | 3.1, 3.0 | Déblocages |
| Siliconera — How to Unlock The Minstrel's Ballad: Thordan's Reign | https://www.siliconera.com/how-to-unlock-the-minstrels-ballad-thordans-reign-in-ffxiv/ | 2026-12-31 | 2023-09-06 | Déblocage de l'extrême |
| XIVAPI v2 : ContentFinderCondition, ContentFinderConditionTransient, InstanceContentTextData, DawnContent, Quest, Action, Status, BNpcName, Map (en, fr) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/a2fb/00` | 2026-12-31 | 7.58 | Noms officiels, missions, descriptions, Renforts, formes des attaques |

Illisibles ou vides : Dot Esports (403), Icy Veins (404 pour ces deux combats), GuideScroll (404). Gamer Escape n'a pas de stratégie pour l'extrême. Non lues : les vidéos liées par les wikis, le guide de Nukemaru cité par Tuufless.

## reacteur-spoiler

- Aucun nom n'est masqué par « ??? » dans les textes lus `[O]`. Les lignes InstanceContentTextData de la mission (8800 à 8808) ne contiennent pas d'objectif « Vaincre … » : seulement « Transcendance » et des répliques, qui racontent l'histoire (non reprises).
- La description française de la mission 90 nomme « Thordan VII », « Thordan » et « ses chevaliers de la Table ronde » `[O]` ; celle de la mission 91 « Thordan et ses chevaliers de la Table ronde » `[O]`. La fiche écrit donc « Thordan » et « ses chevaliers », et rien d'autre de ces descriptions.
- SPOILER : le nom affiché de l'adversaire est « roi Thordan » (*King Thordan*), BNpcName 3632 `[O]`. La fiche ne reprend pas le titre.
- SPOILER : les douze chevaliers ont chacun un nom (BNpcName 3633 à 3644). La fiche ne les nomme pas : la description ne donne que leur titre collectif, et les objectifs français de la Voûte taisent les noms de trois d'entre eux (« Vaincre le chevalier de l'Azur »), voir `sources/game/instances-la-voute.md`.
- Ce que le jeu montre de lui-même et que le site ne peut pas taire : le nom de la mission extrême (« le règne de Thordan ») et celui de sa quête (« La ballade du dieu autoproclamé »).
- L'œil géant de l'extrême a un nom propre chez CGW, qui touche à l'histoire : la fiche écrit « un œil géant ».

## reacteur-refonte

- Combats non refaits `[O]` : dans les notes officielles, le défi d'épopée n'est cité que pour l'accès et l'entraînement (3.2, 3.1) ; l'extrême, pour son ajout (3.1), l'inscription (3.2, 3.4), des hauts faits et des récompenses (3.3, 3.57, 4.36, 6.0, 6.1, 6.11). La version irréelle est ajoutée à la 6.5 et retirée à la 7.1 (« Avant : Le Réacteur de singularité (irréel) »).
- Les territoires 437 (`a2fb`) et 448 (`a2fb_2`) ne portent pas le suffixe `_re` des combats refaits `[O]`. Trois séries d'actions : 4191 à 4237 (épopée), 5246 à 5301 (extrême), 35261 à 35316 (irréel) `[O]`.
- Ce défi n'est pas dans la liste de la 6.1 où une chute permet d'être ranimé `[O]`.
- Renforts : aucun `[O]`. La feuille DawnContent (les missions proposées avec des Renforts ou l'Adjuration) ne contient ni la mission 90 ni la 91 ; Gamer Escape laisse le champ « Duty Support » vide.

## reacteur-noms

Missions `[O]` :

- 90 « le Réacteur de singularité » (*the Singularity Reactor*) : niveau 60, niveau d'objet 142, pas de plafond d'équipement propre à la mission (ItemLevelSync 0), mais le niveau 60 en impose un, 270 (ParamGrow 60, ItemLevelSync, relu le 2026-12-31), 8 joueurs (2 tanks, 2 soigneurs, 4 DPS), 60 minutes. Dans la mission aléatoire des défis.
- 91 « le règne de Thordan » (*the Minstrel's Ballad: Thordan's Reign*) : niveau 60, niveau d'objet 190, 8 joueurs, 60 minutes. Pas dans la mission aléatoire des défis.

Carte `[O]` : `a2fb/00` pour les deux, SizeFactor 400. L'arène y est un disque centré (50 %, 50 %), de rayon 4,65 % de l'image, soit environ 24 unités du jeu (mesuré sur l'image `[?]`).

Quêtes `[O]` :

- 67205 « Les yeux rivés au ciel » (*Heavensward*), niveau 60, Azys Lla, donnée par la sphère de guidage, genre « Chroniques ishgardaises », prérequis 67204. Dernière quête de l'épopée 3.0.
- 67739 « La ballade du dieu autoproclamé » (*Thordan's Reign*), niveau 60, Mor Dhona, donnée par Alys, prérequis 67205.

Ennemis `[O]` : sceau de la comète (*Comet circle*, 4387), sceau du météore (*Meteor circle*, 4386), sphère incandescente (*brightsphere*, 4385).

Actions `[O]` (rayon et largeur en unités du jeu ; lignes épopée / extrême) :

| Anglais | Français | Lignes | Forme |
|---|---|---|---|
| Ascalon's Might | Puissance d'Ascalon | 4191 / 5246 | cône, rayon 8, sans incantation |
| Ascalon's Mercy | Grâce d'Ascalon | 4192, 4193 / 5247, 5248 | cônes, portée 31 et 34, 3 s |
| Lightning Storm | Pluie d'éclairs | 4194, 4195 / 5249, 5250 | cercle, rayon 5 |
| Meteorain | Pluie de météorites | 4196, 4197 / 5251, 5252 | cercle, rayon 6 |
| Ancient Quaga | Méga Séisme ancien | 4198 / 5253, 5254 | toute l'arène ; 5254 : 10 s |
| Knights of the Round | Chevaliers de la Table ronde | 4199 / 5260 | |
| the Dragon's Eye | Œil du dragon | 4200 / 5256 | |
| the Dragon's Gaze | Regard du dragon | 4201 / 5257 | 5 s ; 3 s en extrême |
| the Dragon's Glory | Gloire du dragon | — / 5258 | 3 s |
| the Dragon's Rage | Colère du dragon | — / 5259 | cercle, rayon 6, 5 s |
| Heavenly Heel | Estoc céleste | — / 5255 | 4 s |
| Ultimate End | Fin ultime | 4202 / 5262 | toute l'arène |
| the Light of Ascalon | Lumière d'Ascalon | 4203 / 5263 | toute l'arène |
| Sacred Cross | Croix sacrée | 4205 / 5264, 5265 | 15 s ; 20 s puis 25 s |
| Heavenly Slash | Lacération céleste | 4206 / 5268 | cône, rayon 8 |
| Holiest of Holy | Saint des saints | 4207 / 5269 | toute l'arène |
| Holy Bladedance | Danse de la lame céleste | 4208 / 5270 | 4 s |
| Divine Right | Droit divin | — / 5267 | |
| Holy Shield Bash | Coup de bouclier saint | — / 5271 | 4 s |
| Spear of the Fury | Lance de la Conquérante | — / 5266 | largeur 6, 6 s |
| Dimensional Collapse | Effondrement dimensionnel | 4213 / 5274 | cercle, 6 s |
| Faith Unmoving | Foi immuable | — / 5275 | toute l'arène |
| Conviction | Conviction | 4215 / 5277 | cercle, rayon 2 ; 3 en extrême |
| Heavy Impact | Impact violent | 4218-4221 / 5280-5283 | rayons 6, 12, 18, 27 |
| Spiral Thrust | Transpercement tournoyant | 4222 / 5286 | bande, largeur 12 |
| Spiral Pierce | Empalement tournoyant | 4223 / 5287 | bande, largeur 12 |
| Skyward Leap | Bond céleste | 4224, 4226 / 5288, 5289 | toute l'arène |
| Heavensward Leap | Bond divin | — / 5290 | toute l'arène |
| Heavensflame | Flamme céleste | 4228-4231 / 5292 | cercles, rayons 3 à 6 ; 6 |
| Holy Chain | Chaîne sacrée | 4232 / 5293 | |
| Hiemal Storm | Tempête hiémale | 4233, 4234 / 5294, 5295 | cercle, rayon 6 |
| Holy Meteor | Météore sacré | 4235 / 5296 | |

Effets `[O]` : Terreur (*Terror*), Hystérie (*Hysteria*), Saignement (*Bleeding*), Paralysie (*Paralysis*), Pesanteur (*Heavy*), Gelure (*Frostbite*), Infirmité (*Infirmity*, « l'effet des sorts de restauration des PV est réduit »), Égide d'Ascalon (*Light of Ascalon*, 943), Épée de l'Azur (*Sword of the Heavens*, 944) et Bouclier de l'Azur (*Shield of the Heavens*, 945, « le même effet est conféré aux alliés alentour »), Chaînes brûlantes (*Burning Chains*, 769). Guérison (*Esuna*) est l'action des soigneurs qui retire un effet néfaste.

- La forme (cône, cercle, bande) se déduit du champ `CastType`, dont le sens n'est documenté par aucune source lue `[?]` : la fiche ne s'en sert que là où les guides décrivent la même forme.

## reacteur-normal

Le Réacteur de singularité, mission 90.

- Déblocage `[V]` (CGW page de la quête ; Guide Strats ; Thonky) : pendant « Les yeux rivés au ciel », après le donjon le Laboratoire de magismologie, que la même quête ouvre.
- Avec un équipement au plafond du niveau 60 (270) `[O]`, le défi est devenu très facile et ses attaques ne menacent presque plus `[R]` (CGW).
- Puissance d'Ascalon : devant lui, sur le tank ; dos au groupe `[V]` (CGW, Gamer Escape « Cleave », Guide Strats, GameSkinny).
- Grâce d'Ascalon : plusieurs cônes ou lignes étroits, avec des espaces sûrs entre eux ou de chaque côté `[V]` (CGW, Gamer Escape). Guide Strats ajoute une brûlure de 30 s qu'on peut retirer `[R]`. Nombre de cônes non donné `[?]`.
- Méga Séisme ancien : tout le groupe, dégâts légers à modérés `[V]` (CGW, Gamer Escape, Guide Strats, Thonky).
- Pluie d'éclairs : plusieurs joueurs marqués (quatre pour CGW, trois pour GameSkinny `[?]`), s'écarter `[V]` ; en même temps, des cercles sous les autres `[R]` (CGW). Pluie de météorites : cercles sous des joueurs `[V]` (Gamer Escape, Guide Strats, GameSkinny).
- Chevaliers de la Table ronde : à 80 % (CGW, Thonky ; 85 % pour Guide Strats `[?]`), des chevaliers qu'on ne peut pas attaquer viennent agir `[V]`.
  - Deux chevaliers traversent l'arène et laissent des boules de lumière blanche, qui explosent et font saigner ; Saignement peut être retiré `[V]` (CGW, Thonky, Gamer Escape, Guide Strats).
  - Un chevalier hors de l'arène prépare une large ligne qui la traverse par le milieu `[V]` (CGW, Gamer Escape, Guide Strats, Thonky).
  - Trois cercles à occuper, un joueur dans chacun, sinon Paralysie pour tous `[V]` (CGW, Thonky, Gamer Escape, Guide Strats). Avant 55 % pour CGW, après pour Thonky et Guide Strats `[?]` : la fiche écrit « autour de 50 % ».
  - Marques de glace à poser au bord ; les flaques ralentissent (Pesanteur) et blessent `[V]` (Thonky, Guide Strats, Gamer Escape). Tous les joueurs pour Thonky, plusieurs pour les autres `[?]`.
- Œil du dragon puis Regard du dragon : à 55 % (CGW, Thonky ; 49 % pour Guide Strats `[?]`), se détourner, sinon terreur et dégâts subis augmentés `[V]` (CGW, Thonky, Guide Strats, Gamer Escape, GameSkinny).
- Départ de Thordan : entre 15 % et 10 % (CGW), 15 % (Thonky), 10 % (Guide Strats), 5 % (Gamer Escape) `[?]`. Les chevaliers se relaient `[V]` :
  1. Flamme céleste, des cercles de feu qui partent du centre, puis trois cercles à occuper `[V]` (CGW, Gamer Escape, Guide Strats). Deux joueurs enchaînés, à éloigner jusqu'à la rupture `[R]` (Gamer Escape seul ; l'action Chaîne sacrée existe dans la série de l'épopée `[O]`).
  2. Croix sacrée, au centre, 15 s `[O]` : dégâts selon la vie qui reste au chevalier `[V]` (CGW, Gamer Escape, Guide Strats ; Thonky : « kill »). Ne peut pas être interrompue `[R]` (CGW). Puis une charge en ligne par le milieu `[V]` (CGW, Gamer Escape, Guide Strats).
  3. Deux chevaliers attaquables, à vaincre `[V]` (CGW, GameSkinny, Guide Strats) ; un par tank, dos au groupe `[R]` (Gamer Escape) ; séparés, sinon ils se renforcent `[R]` (Thonky ; description des effets 944 et 945 `[O]`). Saint des saints (groupe), Danse de la lame céleste (tank) `[V]` (Gamer Escape, Guide Strats). Un autre saute sur un point du bord, à fuir `[V]` (CGW, Gamer Escape, Guide Strats).
  4. Tempête hiémale (au bord) et Empalement tournoyant, une bande qui suit un joueur `[V]` (CGW, Gamer Escape, Guide Strats) ; plus la cible est près du chevalier, moins elle est blessée `[V]` (CGW, Guide Strats). Puis des cercles noirs qui grandissent `[V]` (CGW, Thonky, Gamer Escape, Guide Strats).
  5. Quatre sceaux de la comète puis celui du météore au centre `[V]` (CGW, Gamer Escape, Guide Strats, GameSkinny, Thonky) ; le météore vainc probablement le groupe `[V]` (Gamer Escape, Guide Strats). En même temps, Impact violent : anneaux sur 270° `[V]` (Gamer Escape, Guide Strats) ; l'arrière est sûr `[R]` (Thonky) ; ou bien entrer dans l'anneau qui vient d'exploser `[V]` (CGW, Gamer Escape, Guide Strats).
- Retour de Thordan : Lumière d'Ascalon répétée (sept fois, Guide Strats `[R]`), Fin ultime, plus forte selon les joueurs tombés `[V]` (CGW, Guide Strats). Boucliers et soins sur la durée avant qu'il lève son épée `[R]` (Thonky). Puis il est affaibli et ne donne plus que des coups simples `[V]` (CGW, Thonky, Guide Strats, GameSkinny), sur des joueurs au hasard `[V]` (Thonky, Gamer Escape) ; Transcendance à ce moment `[R]` (Gamer Escape).
- Positions : aucune source ne place les chevaliers, les cercles ni les boules ; seuls repères lus, le centre et le bord. Les quatre comètes sont à égale distance autour de l'arène `[R]` (Gamer Escape). Tout le reste est placé en exemple `[?]`.

## reacteur-extreme

Le règne de Thordan, mission 91. Le texte de CGW, celui de Guide Strats et l'aide-mémoire de Tuufless sont rédigés séparément et concordent.

- Déblocage `[O]` `[V]` (CGW, Siliconera, Guide Strats) : « La ballade du dieu autoproclamé », Alys, Mor Dhona, après « Les yeux rivés au ciel ». Parler au ménestrel errant suffit ; réussir le défi n'est pas demandé `[V]` (CGW : « Completion of this extreme trial is not required to complete the quest » ; Guide Strats).
- Sans synchronisation, un joueur de niveau bien supérieur peut le finir seul `[R]` (Guide Strats), mais la partie des chevaliers ne se saute pas `[R]` (CGW) : non repris dans la fiche, qui décrit le combat joué au niveau 60.
- Places convenues autour de l'arène (*clock spots*) `[V]` (CGW, Tuufless ; Guide Strats : « assign specific cardinal and intercardinal directions »).
- Thordan seul, jusqu'à 70 % de sa vie ou un temps fixe (80 s pour CGW ; après Estoc céleste) `[V]` (CGW, Guide Strats). Au centre, dos au groupe. Ordre `[V]` : Puissance d'Ascalon, Pluie de météorites, Grâce d'Ascalon (sept cônes sur 180° devant lui, qui projettent), Œil du dragon, Regard du dragon (Hystérie), Pluie d'éclairs (tous marqués, s'écarter), Colère du dragon (se partager), Méga Séisme ancien, Estoc céleste, Puissance d'Ascalon. Œil du dragon ajoute un cumul qui augmente ses dégâts `[V]`.
- Départ de Thordan, qui plante son épée au nord `[V]` pour l'épée (CGW ; Tuufless pour le nord) ; toucher le bord inflige 9 999 points `[V]` (CGW, Guide Strats). Aucune source ne dit si cela cesse au retour de Thordan `[?]` : la fiche conseille de rester loin du bord jusqu'à la fin.
  1. Chaînes et Flamme céleste `[V]` : se serrer au centre, casser les chaînes en priorité (CGW). Quatre cercles à quatre des huit places `[V]` (CGW ; Tuufless : chacun au plus proche) ; vide : dégâts et Paralysie. Guide Strats dit que les cercles de feu suivent les joueurs, CGW qu'ils sont fixes `[?]`.
  2. Croix sacrée, 20 s `[O]`, dégâts selon la vie restante `[V]` ; sous 50 % pour survivre `[R]` (CGW). Puis trois charges par le centre, avec projection `[V]` ; se tenir entre les lignes, les motifs du sol servant de repère `[V]` (CGW, Guide Strats).
  3. Deux chevaliers : l'un à l'ouest, l'autre à l'est `[V]` (CGW, Tuufless) ; au nord et au sud est l'autre possibilité de Guide Strats `[?]`. Trop proches, ils partagent leurs effets `[V]`. Droit divin : épée (dégâts) et bouclier (résistance), échangés ; attaquer celui à l'épée `[V]`. Six coups sur chaque tank `[V]`. Saint des saints `[V]`. L'un vaincu, l'autre perd son effet `[R]` (CGW).
  4. Bond céleste : trois DPS marqués l'un après l'autre `[V]` ; nord, sud, nord `[V]` (CGW, Tuufless) ; est ou ouest si les chevaliers sont tenus au nord et au sud `[R]` (Guide Strats).
  5. Effondrement dimensionnel sous tous (serrés au centre), puis cinq marques de glace et trois liens `[V]` ; puis Foi immuable, une projection depuis le centre `[V]`. Gelure peut être retirée `[R]` (CGW).
  6. Huit sceaux de la comète et un du météore au centre `[V]`. Le météore vainc le groupe `[V]` (CGW ; Guide Strats). Une comète manquée se supporte `[V]` (CGW, Tuufless), deux non `[R]` (CGW) ; celle du nord est la plus facile à ignorer `[R]` (Tuufless). Météore sacré : quatre joueurs, quatre fois `[R]` (CGW). Impact violent : anneaux sur environ 270°, étourdissement `[V]`.
  7. Lumière d'Ascalon sept fois, puis Fin ultime, plus forte selon les morts `[V]`.
- Thordan et ses chevaliers. Chaque séquence commence par Œil du dragon ; un œil géant apparaît hors de l'arène (au nord d'abord, puis au hasard) et lance Gloire du dragon en même temps que le Regard ; mener Thordan devant `[V]` (CGW, Guide Strats).
  1. Coup de bouclier saint sur un soigneur, puis Lance de la Conquérante depuis le centre `[V]`. File : second tank au plus près du centre, les DPS et l'autre soigneur derrière lui, le soigneur marqué au bord ; le tank principal à l'écart, il prend Estoc céleste en même temps `[V]` (CGW, Guide Strats). Soigneur marqué à 1 heure `[V]` (Tuufless ; CGW : groupe à 1 heure, tank à 11 heures). Infirmité 15 s ; un mort et le groupe est perdu `[V]`. Puis le double regard, puis Méga Séisme ancien.
  2. Quatre cercles en ligne, perpendiculaire au chevalier posté vers le bord `[V]` (CGW, Tuufless), avec le double regard et les anneaux d'Impact violent `[V]`. La limite d'un anneau passe au milieu du cercle `[R]` (CGW). Répartition : ouest à est, DPS à distance, soigneur, soigneur, DPS à distance `[R]` (Tuufless) ; mêlée aux deux du milieu `[R]` (CGW), donc `[?]`. Puis Effondrement dimensionnel, se serrer au milieu, Foi immuable et Colère du dragon `[V]`.
  3. Pas de regard `[V]`. Pluie d'éclairs, puis une charge par le centre, un joueur relié, un joueur marqué de bleu et Colère du dragon `[V]`. Places, le chevalier de la charge étant au nord : groupe au nord-ouest, lien au sud-ouest, bleu à l'est `[R]` (Tuufless) ; CGW : Thordan à 45° du chevalier, bleu à l'opposé, lien à 90° du groupe (compatible). Guide Strats envoie lien et bleu de l'autre côté du chevalier `[?]`. Puis Estoc céleste.
  4. Tous derrière Thordan, puis à sa place, le tank valant nord `[V]` (CGW, Tuufless). Chaînes, regard double, Flamme céleste, quatre marques de glace et quatre météores, Grâce d'Ascalon `[V]`. Puis Méga Séisme ancien, Estoc céleste, Méga Séisme ancien `[V]`.
  5. Saint des saints, trois Bond divin, Croix sacrée (le chevalier est d'abord invulnérable pour CGW, qui conseille pourtant la Transcendance sur lui ; à tuer pour Guide Strats `[?]`), avec Pureté d'âme (*Pure of Soul*, action 5297 `[O]`), forte attaque de groupe pendant l'incantation `[R]` (Guide Strats), puis regard double, Méga Séisme ancien, Estoc céleste, six Puissance d'Ascalon, puis un Méga Séisme ancien lent (10 s `[O]`) qui met tout le groupe K.-O. `[V]` (CGW, Guide Strats). Phases sautées si le groupe frappe fort `[R]` (Guide Strats).
- Positions des schémas : l'ouest et l'est des deux chevaliers, le nord et le sud des bonds, les huit places, la ligne des quatre cercles et les places à 1 heure, au nord-ouest, au sud-ouest et à l'est viennent des sources ci-dessus. Les cercles, glaces et charges sont placés en exemple `[?]`.
