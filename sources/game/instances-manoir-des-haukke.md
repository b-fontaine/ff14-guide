# Sources — fiche d'instance : le Manoir des Haukke (normal et brutal)

Compilé le 2026-12-30, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon normal a été refait au patch 6.1 (arrivée des Renforts) : le dernier combat a changé. Les pages qui décrivent encore les lampes à éteindre (Gamer Escape, fawnleaper) datent d'avant et ne sont pas reprises pour ce combat. Aucune page lue ne dit avoir été revérifiée au patch 7.58.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Haukke Manor | https://ffxiv.consolegameswiki.com/wiki/Haukke_Manor (lu en texte brut, `action=raw`) | 2026-12-30 | page actuelle : « Progression was overhauled in patch 6.1 », Renforts, mode exploration | Parcours en 16 étapes, trois combats, coffres avec coordonnées et étage |
| CGW — pages des monstres | https://ffxiv.consolegameswiki.com/wiki/Manor_Claviger , `…/Manor_Jester` , `…/Manor_Steward` , `…/Lady_Amandine` , `…/Manor_Sentry` (`action=raw`) | 2026-12-30 | 2.0 (infobox) | Fiches sans stratégie ; une coordonnée pour Manor Sentry (10.6, 11.3) |
| CGW — Skeletons in Her Closet, Maniac Manor | https://ffxiv.consolegameswiki.com/wiki/Skeletons_in_Her_Closet , `…/Maniac_Manor` (`action=raw`) | 2026-12-30 | 2.0 et 2.1 (infobox) | Quêtes de déblocage : donneur, lieu, prérequis |
| CGW — Haukke Manor (Hard) | https://ffxiv.consolegameswiki.com/wiki/Haukke_Manor_(Hard) (`action=raw`) | 2026-12-30 | 2.1 (infobox) ; texte récent (parle de la synchronisation d'objet) | Objectifs, trois boss |
| CGW — Ash, Halicarnassus | https://ffxiv.consolegameswiki.com/wiki/Ash , `…/Halicarnassus` (`action=raw`) | 2026-12-30 | 2.1 | Fiches sans stratégie ni coordonnées |
| Thonky — Haukke Manor, Dungeon Guide | https://thonky.com/final-fantasy-xiv/duties/haukke-manor | 2026-12-30 | page non datée (décrit le combat d'après 6.1 et cite Interjection et Écorche-tête) | Parcours pas à pas avec points cardinaux, trois combats ; pas de page brutal (404) |
| Icy Veins — Haukke Manor Dungeon Guide and Loot List | https://www.icy-veins.com/ffxiv/haukke-manor-dungeon-guide | 2026-12-30 | publié le 2023-06-28 (6.x) | Parcours, trois combats ; pas de page brutal (404) |
| Gamer Escape — Haukke Manor, Haukke Manor (Hard) | https://ffxiv.gamerescape.com/wiki/Haukke_Manor , `…_(Hard)` (`action=raw`) | 2026-12-30 | 2.0 / 2.1 (infobox) ; notes du normal d'avant 6.1 pour le dernier boss | Composition, quêtes, objectifs ; tableau des attaques des trois boss du brutal |
| Prima Games — Haukke Manor (Hard Mode) Tips | https://primagames.com/tips/final-fantasy-14-realm-reborn-haukke-manor-hard-mode-tips | 2026-12-30 | publié le 2014-01-30 (2.1) | Stratégie des trois boss du brutal |
| IGGM — The Complete Guide to Haukke Manor (Hard) Dungeon | https://www.iggm.com/news/ffxiv-haukke-manor-hard-dungeon-guide | 2026-12-30 | publié le 2023-07-24, modifié le 2026-04-14 | Parcours et trois boss du brutal ; site marchand, texte approximatif : sert seulement à recouper |
| fawnleaper — Haukke Manor | https://fawnleaper.github.io/arr/haukke | 2026-12-30 | non daté, d'avant 6.1 (lampes) | Aide-mémoire du normal ; repris seulement pour l'ordre bouffon puis intendant |
| Lodestone FR — Base de données d'Éorzéa, les deux donjons | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/e9740dde26c/ , `…/61c74c68e00/` | 2026-12-30 | « Version : mise à jour 7.58 » | Niveau, IL moyen 48 et IL synchronisé 110 du brutal |
| XIVAPI v2, feuilles BNpcName, Action, Status, EObjName, EventItem, PlaceName, Map (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… , https://v2.xivapi.com/api/asset/map/… | 2026-12-30 | version de données a6763f1ad063eb10 | Noms français ; cartes des trois étages |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-30 | 7.58 | Missions 6 et 19 ; quêtes 66337 et 66751 |

Illisibles ou sans page : GuideStrats (404 pour les deux versions), FFXIV Guild (404), FFXIV Info (délai dépassé), GameSkinny (page chargée, sans le texte du guide), Thonky et Icy Veins pour le brutal (404). Aucun guide en français trouvé pour le brutal.

## haukke-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Manor Claviger | clavière du manoir | BNpcName 423 (et 2334, monstre ordinaire du brutal) |
| Manor Jester | bouffon du manoir | BNpcName 426 |
| Manor Steward | intendant du manoir | BNpcName 427 |
| Lady Amandine | dame Amandine | BNpcName 422 (et 2917) |
| Manor Sentry | sentinelle du manoir | BNpcName 428 |
| Manor Sentry (second monstre du même nom anglais) | vigile du manoir | BNpcName 2335 |
| Lady's Handmaiden | servante de la Dame | BNpcName 424 |
| Manor Maidservant | soubrette du manoir | BNpcName 633 |
| Manor Butler | majordome du manoir | BNpcName 2340 |
| Ash | Astaroth | BNpcName 2341 |
| Halicarnassus | Halicarnasse | BNpcName 2346 |
| Tiny Key | petite clef | EventItem 2000260 |
| Green Key | clef du Gui | EventItem 2000263 |
| Yellow Key | clef de l'Œillet | EventItem 2000264 |
| Bloody Parchment | parchemin ensanglanté | EventItem 2000259 |
| Ivy Door | porte du Gui | EObjName 2000355 |
| Carnation Door | porte de l'Œillet | EObjName 2000356 |
| Locked Door | porte verrouillée | EObjName 2000328 |
| Sealed Barrier | barrière magique | EObjName 2000058 |
| Aetherial Flow | décharge éthérée | EObjName 2000500 |
| Crystal Ball | orbe lugubre | EObjName 2000362 |
| Central Shroud | Forêt centrale | PlaceName 54 |
| Ground Floor | Rez-de-chaussée | PlaceName 599 |
| Second Floor | 1er étage | PlaceName 600 |
| Cellarage | Sous-sol | PlaceName 601 |
| Foyer | Entrée | PlaceName 602 |
| Red Hall | Hall de la Rose | PlaceName 604 |
| White Hall | Hall du Lys | PlaceName 608 |
| Yellow Hall | Hall de l'Œillet | PlaceName 609 |
| Sweet Steel | Douceur du fer | Action 489 |
| Void Fire II | Extra Feu du néant | Action 855 |
| Void Fire III | Méga Feu du néant | Action 854 |
| Void Fire IV | Giga Feu du néant | Action 1717 |
| Void Thunder III | Méga Foudre du néant | Action 856 |
| Void Thunder IV | Giga Foudre du néant | Action 1718 |
| Void Blizzard III | Méga Glace du néant | Action 1696 |
| Icefall | Chute de glace | Action 1698 |
| Dark Mist | Brume funèbre | Action 705, 1716 |
| Ice Spikes | Pointes de glace | Action 859 ; Status 198 (« Une barrière protectrice de glace blesse les attaquants. Ils subissent parfois l'effet Lenteur. ») |
| Soul Drain | Aspiration d'âme | Action 860 |
| Void Call | Appel du néant | Action 867 |
| Petrifying Eye | Œil pétrifiant | Action 2683 |
| Stoneskin | Cuirasse | Action 1008 ; Status 151 (« Insensible à un certain montant de dégâts. ») |
| Beguiling Mist | Brume lugubre | Action 1719 |
| Abyssal Swing | Fauchage abyssal | Action 1701 |
| Abyssal Transfixion | Transfixion abyssale | Action 1702 |
| Prime Guillotine | Appel de la guillotine | Action 1705 |
| Tenebrous Missile | Missile ténébreux | Action 1704 |
| Abyssal Charge | Décharge abyssale | Action 1703, 1706 |
| Fatal Allure | Attraction fatale | Action 1762 |
| Blood Rain | Pluie de sang | Action 1720 à 1722 |
| Interject (action de tank) | Interjection | Action 7538 |
| Head Graze (action de DPS à distance physique) | Écorche-tête | Action 7551 |
| Limit Break | Transcendance | GeneralAction 3 |
| Heavy | Pesanteur | Status 14 (« La vitesse de déplacement est réduite. ») |
| Old Gridania | Vieille Gridania | PlaceName 53 |
| Esuna | Guérison | Action 126 |
| Hell Slash | Taillade infernale | Action 341 |
| Demonize | Démonisation | Action 1760 |
| Terror | Terreur | Status 66 (« La peur empêche tout mouvement. ») |
| Seduced | Séduction | Status 227 (« Toute volonté est perdue, et les mouvements deviennent erratiques. ») |
| Petrification | Pétrification | Status 1 (« Une rigidité semblable à celle de la pierre empêche toute action. ») |
| Slow | Lenteur | Status 9 (« La vitesse des attaques automatiques est réduite, et les temps de lancement et de recharge […] sont allongés ») |
| Paralysis | Paralysie | Status 17 (« Une paralysie empêche parfois d'effectuer des actions. ») |

Plusieurs lignes portent le même nom d'action (monstres différents) : les numéros donnés sont ceux de la première ligne trouvée, le nom français est le même sur toutes les lignes lues.

Non tranchés :

- *Manor Sentry* a deux noms français, « sentinelle du manoir » (428, lignes du donjon normal) et « vigile du manoir » (2335, lignes du brutal). CGW liste deux *Manor Sentry* dans le brutal, une gargouille et un ahriman, sans dire laquelle Halicarnasse invoque : la fiche ne donne que le nom anglais pour ce renfort `[?]`.
- *Ghostly Spears* (Gamer Escape, combat d'Astaroth) : aucune action de ce nom dans les données ; non nommée dans la fiche.
- Les lignes bleues d'Astaroth : Gamer Escape les appelle *Prime Guillotine*, IGGM *Abyssal Charge* (et donne à *Prime Guillotine* un autre effet) ; la fiche les décrit sans les nommer `[?]` pour le nom.

Quêtes `[O]` (cache du jeu, XIVAPI Quest) :

- 66337 « Beauté volée » (*Skeletons in Her Closet*), niveau 28, épopée, Gridania, prérequis 66336. Son champ `missions` est vide ; le lien avec le donjon vient des guides (ci-dessous). Pas de copie du même nom dans le cache.
- 66751 « Le manoir dont on ne revient pas » (*Maniac Manor*), niveau 50, Mor Dhona, prérequis 70058 « L'ultime passe d'armes » (*The Ultimate Weapon*, épopée) ; `ouvre_mission` = mission 19 « le Manoir des Haukke (brutal) ».

Cartes `[O]` (XIVAPI Map) : le donjon normal a trois cartes, `f1d2/01` Rez-de-chaussée, `f1d2/02` 1er étage, `f1d2/03` Sous-sol ; le brutal de même, `f1d4/01`, `f1d4/02`, `f1d4/03`. SizeFactor 200 pour toutes. La mission ne désigne que la carte du rez-de-chaussée (`f1d2/01`, `f1d4/01` dans le cache). Une coordonnée du jeu *c* tombe à (c − 1) × 200 / 100 / 41 × 100 % de l'image, la formule de `tools/cartes.py`.

Libellés lus sur les images des cartes (alphabet éorzéen, lu à l'œil) : rez-de-chaussée, « Foyer » à l'est, « Second Floor » deux fois près du Foyer (deux escaliers), « Red Hall » au centre nord, « Ivy Door » et « Cellarage » à l'ouest ; sous-sol, « Ground Floor » à l'ouest, « Yellow Hall » au centre, « Bottlery » au sud ; 1er étage, « White Hall » au centre, « Ground Floor » deux fois à l'est.

## haukke-normal

Le Manoir des Haukke (*Haukke Manor*), mission 6 : niveau 28, synchronisé au 31, 4 joueurs `[O]` (cache du jeu, Lodestone). 1 tank, 1 soigneur, 2 DPS `[R]` (Gamer Escape).

- Entrée en Forêt centrale (*Central Shroud*), 9, 22 `[V]` (CGW infobox `entrance-coordinates`, Icy Veins « x9, y22 », Gamer Escape).
- Déblocage : quête d'épopée *Skeletons in Her Closet* (« Beauté volée »), niveau 28 `[V]` (CGW `req-quest` et page de la quête, `unlocks = dg Haukke Manor` ; Thonky ; Icy Veins ; Gamer Escape). Donnée par Ursandel, Vieille Gridania (CGW : *Old Gridania*, 11.9, 4.5) `[R]`.
- Renforts (*Duty Support*) possibles `[V]` (CGW `modes = duty support` et tableau des quatre PNJ ; Gamer Escape `Duty Support = x` ; journal de la quête sur CGW).
- Objectifs affichés par le jeu : trouver la clef verte, trouver la clef jaune, trouver le parchemin ensanglanté, vaincre Lady Amandine `[V]` (CGW, Gamer Escape).
- Trois combats de boss : Manor Claviger (clavière du manoir) ; Manor Jester et Manor Steward ensemble (bouffon et intendant du manoir) ; Lady Amandine (dame Amandine), la dernière `[V]` (CGW, Thonky, Icy Veins).
- Les soubrettes du manoir (*Manor Maidservant*), dans tout le donjon, lancent Brume funèbre (*Dark Mist*), un cercle autour d'elles qui inflige Terreur à qui reste dedans `[V]` (Thonky, Gamer Escape) ; les tuer en premier et sortir du cercle (Thonky) `[R]` ; le tank peut l'interrompre avec Interjection (*Interject*), un DPS à distance avec Écorche-tête (*Head Graze*) (Thonky) `[R]` ; Gamer Escape parle d'un étourdissement `[R]`.

Parcours :

- Le donjon n'est pas linéaire : des salles sur le côté ne servent qu'à des coffres, beaucoup de groupes les sautent ; des portes verrouillées demandent des petites clefs (*Tiny Key*) qu'on ramasse en route `[V]` (CGW, Icy Veins, Thonky). Le nombre de clefs en main s'affiche dans les informations de la mission `[R]` (Icy Veins).
- On arrive devant un escalier fermé par une barrière magique (*Sealed Barrier*) ; on le laisse et on prend le couloir de gauche `[V]` (Icy Veins ; CGW « head left, into the hall » ; Thonky « Go south »). L'escalier mène au dernier boss et s'ouvre avec ce que lâche le deuxième combat `[V]` (CGW, Thonky, Icy Veins, fawnleaper).
- Première salle à gauche du couloir (à l'est, Thonky) : vaincre les ennemis, ramasser une petite clef `[V]` (CGW, Thonky, Icy Veins).
- Suivre le couloir jusqu'à l'angle ; la salle de droite (au nord du couloir sud, Thonky) contient une porte verrouillée : l'ouvrir avec la clef, ramasser une autre petite clef dans la salle suivante `[V]` (CGW étapes 3 à 5, Thonky). Icy Veins présente cette seconde clef comme facultative `[?]` (divergence : CGW et Thonky la ramassent ; elle sert au sous-sol).
- Ressortir dans le couloir et le suivre, dans le sens des aiguilles d'une montre (Thonky), sans s'occuper des autres portes, jusqu'à la porte du Gui (*Ivy Door*) ; la salle du premier boss est à droite, sa porte a une lueur violette (Thonky) `[V]` (CGW étapes 5 et 6, Thonky). Icy Veins nomme cette salle : *Red Hall* (Hall de la Rose) `[R]`.
- Après le boss, ramasser la clef verte ; une porte s'ouvre derrière le boss, vers l'entrée : ne pas la prendre, ressortir par où l'on est entré et ouvrir la porte du Gui, à l'ouest (Thonky) `[V]` (CGW, Thonky, Icy Veins, Gamer Escape, fawnleaper).
- Descendre au sous-sol (*Cellarage*). En bas, une petite clef au pied de l'escalier (Thonky, Icy Veins : la prendre ; CGW : « Ignore the key ») `[?]` pour l'utilité. En face, la porte de l'Œillet (*Carnation Door*), verrouillée, et un couloir qui part à gauche et à droite `[V]` (Icy Veins, Thonky).
- Prendre à gauche et faire le tour dans le sens des aiguilles d'une montre, sans entrer dans les salles, jusqu'à la salle du sud, juste avant une pente de gravats ; l'ouvrir avec une petite clef, vaincre les ennemis, ramasser la clef jaune `[V]` (CGW étapes 10 et 11, Thonky, Icy Veins). Thonky : sans petite clef, la salle du milieu au nord en contient deux `[R]`.
- Monter la pente (à sens unique, Thonky), revenir à la porte de l'Œillet et l'ouvrir avec la clef jaune : deuxième combat `[V]` (CGW, Thonky, Icy Veins).
- Après le combat, ramasser le parchemin ensanglanté et toucher la décharge éthérée (*Aetherial Flow*) : elle ramène à l'entrée (depuis le patch 6.1, CGW) `[V]` (CGW, Thonky, Icy Veins).
- À l'entrée, monter l'escalier et toucher la barrière magique : le parchemin l'ouvre `[V]` (CGW, Thonky, Icy Veins). À l'étage, une salle facultative au sud (Thonky) ou à gauche (Icy Veins) ne contient qu'un coffre `[V]`.
- En haut de l'escalier, une sentinelle du manoir (*Manor Sentry*) : la frapper jusqu'à ce qu'elle s'enfuie, vers la moitié de sa vie ; la porte du dernier boss s'ouvre `[V]` (Thonky, Icy Veins « to 50% health », Gamer Escape « flee at 50% »).
- Positions `[R]` (CGW) : coffres du rez-de-chaussée en 11.0, 13.3 et 9.9, 10.2 ; du sous-sol en 10.3, 10.1 et 12.1, 11.9 ; de l'étage en 11.2, 13.3. *Manor Sentry* en 10.6, 11.3, soit vers 46.8 %, 50.2 % de l'image : CGW précise qu'une sentinelle qu'on peut tuer se trouve devant la salle du premier boss. Sur la carte du rez-de-chaussée, ce point tombe dans le couloir ouest, à côté du libellé « Ivy Door », juste à l'ouest de la salle marquée « Red Hall ». Aucune coordonnée n'est donnée pour les boss eux-mêmes.
- Étages `[V]` : premier boss au rez-de-chaussée (Icy Veins : *Red Hall*, libellé de la carte `f1d2/01`) ; deuxième combat au sous-sol (CGW « Jump down to the basement », Thonky, Icy Veins : *Cellarage*) ; dernier boss à l'étage (CGW « Go up the stairs », Thonky « Second Floor », Icy Veins). Les salles précises du sous-sol et de l'étage ne sont nommées par aucune source lue ; les cartes y montrent une grande salle centrale (« Yellow Hall », « White Hall ») `[?]` pour le rattachement.

Manor Claviger (clavière du manoir) :

- Douceur du fer (*Sweet Steel*) : coup en cône devant elle, sans marque au sol ; le tank la tourne dos au groupe `[V]` (CGW, Thonky, Icy Veins). Dégâts lourds sur les joueurs peu protégés `[R]` (CGW).
- Extra Feu du néant (*Void Fire II*) : zone circulaire posée sur un joueur, au hasard (Thonky) ou plutôt un joueur à distance (CGW) ; sortir de la marque `[V]` (CGW, Thonky, Icy Veins, Gamer Escape « randomly-targeted fireballs »). Sort interruptible `[V]` (CGW, Icy Veins).
- Brume funèbre (*Dark Mist*) : grand cercle autour d'elle `[V]` (CGW, Thonky, Icy Veins) ; inflige Terreur, qui empêche d'agir `[R]` (Thonky). À partir de 50 % de sa vie `[R]` (Icy Veins, seule source). Un étourdissement l'annule `[V]` (CGW, Icy Veins) ; sinon s'écarter d'elle `[V]` (Icy Veins, Thonky). Thonky la dit « uninterruptable » (interruption, pas étourdissement).
- Thonky conseille aux DPS d'utiliser la Transcendance (*Limit Break*) sur elle au plus tôt `[R]`.

Manor Jester et Manor Steward (bouffon et intendant du manoir) :

- Deux ennemis dans la même salle : le bouffon lance des sorts, l'intendant frappe au corps à corps `[V]` (CGW, Icy Veins, fawnleaper).
- Ordre : le bouffon d'abord, il fait plus de dégâts et a moins de vie `[V]` (CGW, Icy Veins, fawnleaper). Thonky dit l'inverse (l'intendant d'abord) `[?]` : divergence signalée, la fiche suit les trois autres.
- Aspiration d'âme (*Soul Drain*), intendant : grand cercle autour de lui `[V]` (CGW, Thonky, Icy Veins) ; vole de la vie à ceux qu'elle touche `[R]` (Icy Veins) ; un étourdissement l'annule `[V]` (CGW, Icy Veins, Gamer Escape). Taillade infernale (*Hell Slash*), un coup plus fort de temps en temps `[R]` (Icy Veins).
- Pointes de glace (*Ice Spikes*), bouffon : sort interruptible `[V]` (CGW, Icy Veins) ; une fois lancé, ceux qui le frappent prennent des dégâts de glace `[V]` (Icy Veins, Gamer Escape) et peuvent subir Lenteur `[V]` (Icy Veins ; description du Status 198 `[O]`).
- L'intendant lâche le parchemin ensanglanté `[R]` (CGW).

Lady Amandine (dame Amandine), combat refait au patch 6.1 (CGW) :

- Appel du néant (*Void Call*) invoque une sentinelle du manoir qu'on ne peut pas cibler ; elle lance Œil pétrifiant (*Petrifying Eye*), une attaque de regard signalée par un grand œil violet : tourner son personnage dos à la sentinelle avant la fin de l'incantation `[V]` (CGW, Thonky, Icy Veins). Sinon, Pétrification `[R]` (Icy Veins). La sentinelle disparaît ensuite `[R]` (Icy Veins). CGW : on peut aussi se placer entre le boss et la sentinelle pour continuer à frapper `[R]`.
- Plus tard, Appel du néant invoque une servante de la Dame (*Lady's Handmaiden*), ciblable : la tuer avant tout, elle lance Cuirasse (*Stoneskin*) sur Amandine `[V]` (CGW, Thonky, Icy Veins). Cuirasse : une protection qui absorbe des dégâts (Icy Veins ; Status 151 `[O]`).
- Brume lugubre (*Beguiling Mist*) : Amandine se téléporte d'un côté de la salle (CGW, Icy Veins) et inflige Séduction, inévitable (Thonky) : on marche lentement vers elle sans pouvoir rien faire, pendant qu'une sentinelle prépare Œil pétrifiant ; dès que Séduction s'arrête, se retourner `[V]` (CGW, Thonky, Icy Veins). Icy Veins : au troisième Appel du néant, puis de temps en temps ; on a « a couple seconds » pour se retourner `[R]`.
- Méga Foudre du néant (*Void Thunder III*) : gros dégâts sur le joueur qui a le plus d'inimitié, le tank ; interruptible `[V]` (CGW, Thonky, Icy Veins) ; Thonky : Interjection (tank) ou Écorche-tête (DPS à distance) `[R]`.
- Méga Feu du néant (*Void Fire III*) : sort interruptible `[R]` (CGW, seule source lue d'après 6.1).
- Brume funèbre (*Dark Mist*) : grand cercle autour d'elle, à esquiver ; un étourdissement l'annule `[V]` (CGW, Icy Veins).
- Ordre des invocations `[V]` : d'abord une sentinelle, ensuite une servante, ensuite sentinelle et Brume lugubre (CGW, Icy Veins ; Thonky : « Later »).

## haukke-brutal

Le Manoir des Haukke (brutal) (*Haukke Manor (Hard)*), mission 19 : niveau 50, IL moyen 48, IL synchronisé 110, 4 joueurs `[O]` (cache du jeu, Lodestone). Donjon différent du normal : autres boss, autres cartes (`f1d4/01` à `03`) `[O]` (cache du jeu, XIVAPI Map). Même entrée, Forêt centrale 9, 22 `[R]` (CGW infobox). Pas de Renforts `[R]` (CGW `modes = explorer` seul ; Gamer Escape sans ligne *Duty Support*).

- Déblocage : quête *Maniac Manor* (« Le manoir dont on ne revient pas ») `[V]` (CGW `req-quest`, Gamer Escape `Unlock Quest`) ; confirmée par les données du jeu `[O]` (voir haukke-noms). Donnée par Lauriane à Mor Dhona, 22.1, 8.6 ; prérequis *The Ultimate Weapon* `[R]` (CGW, page de la quête) ; prérequis confirmé par les données `[O]`.
- Objectifs : nettoyer le *White Hall*, nettoyer le *Red Hall*, vaincre Halicarnassus `[V]` (CGW, Gamer Escape).
- Trois boss, dans cet ordre : Manor Jester (bouffon du manoir), Ash (Astaroth), Halicarnassus (Halicarnasse) `[V]` (CGW, Gamer Escape, Prima, IGGM).
- Emplacement : aucune source lue ne situe les boss sur la carte ni ne donne de coordonnées. Les objectifs suggèrent le Hall du Lys (1er étage) pour le premier et le Hall de la Rose (rez-de-chaussée) pour le deuxième, sans que rien ne le dise `[?]`. IGGM : en entrant, monter l'escalier et tourner à droite ; après le premier boss, un orbe (*Crystal Ball*) dans la salle suivante téléporte vers la suite `[R]`. Seul coffre situé : 10.4, 11.5 (CGW), rattaché à aucun boss.
- En chemin : des salles de trois ennemis dont une clavière du manoir (*Manor Claviger*), à tuer la première ; son sort *Demonize* (Démonisation, Action 1760) fait apparaître un quatrième ennemi s'il aboutit, le tank l'étourdit `[R]` (Prima, 2014).
- Prima (2014) : le donjon met le groupe à l'épreuve sur les dégâts au premier et au dernier boss `[R]`. CGW : beaucoup de joueurs y sont aujourd'hui bien plus forts que prévu grâce à la synchronisation d'objet, ce qui pose un problème au dernier boss (ci-dessous) `[R]`.

Manor Jester (bouffon du manoir) :

- Deux squelettes, des majordomes du manoir (*Manor Butler*), sont là au début ; d'autres arrivent pendant le combat `[V]` (Gamer Escape, Prima : depuis les cages des deux côtés de la salle ; CGW : tuer les renforts).
- Méga Glace du néant (*Void Blizzard III*) : gros dégâts sur un joueur `[V]` (Prima : 1 500 à 3 000 points en 2014 ; IGGM « tank killer » ; CGW « Void Blizzard »). Le sort inflige aussi Lenteur (CGW) ou le bouffon pose Lenteur sur un joueur au hasard (Prima) : le soigneur la retire avec Guérison (*Esuna*) `[V]` (CGW, Prima). Sort qu'on peut interrompre ou étourdir `[V]` (Prima « silenced or stunned », IGGM « Every spell cast made by Manor Jester can be interrupted »). Gamer Escape décrit sous ce nom une flaque de glace `[?]` (divergence sur le nom, pas sur les effets).
- Flaques de glace au sol : en sortir aussitôt `[V]` (CGW, Gamer Escape, Prima, IGGM qui l'appelle *Icefall*, Chute de glace). Gamer Escape cite aussi une flaque de feu, *Void Fire III* `[R]`.
- Un grand cercle d'invocation violet : il ne blesse pas, mais relève les squelettes morts à l'intérieur `[V]` (Gamer Escape, Prima, IGGM). Si plusieurs squelettes (quatre ou plus d'après Prima) y sont relevés ensemble, ils forment un intendant du manoir (*Manor Steward*), avec une attaque de zone dangereuse `[V]` (Gamer Escape, Prima). Pour l'éviter : tuer les squelettes loin les uns des autres `[V]` (Gamer Escape, Prima). S'il apparaît : le tank le prend ; le tuer, sauf si le bouffon est presque mort `[R]` (Gamer Escape ; Prima : pas toujours nécessaire).

Ash (Astaroth) :

- Fauchage abyssal (*Abyssal Swing*) : coup large devant lui, sur le tank ; les autres ne se tiennent pas devant `[V]` (CGW, Gamer Escape, IGGM).
- Transfixion abyssale (*Abyssal Transfixion*) : frappe un joueur au hasard et inflige Paralysie ; le soigneur la retire au plus vite `[V]` (CGW, Prima, IGGM).
- Des lignes bleues au sol, nombreuses, en motifs variés : s'en écarter avant qu'elles partent `[V]` (CGW « glowing blue spirit cutters », Gamer Escape, Prima « laser-like attacks », IGGM). Gamer Escape : rester près du centre de la salle pour esquiver plus facilement, le tank y tient le boss `[R]`. Prima : les lignes suivent un ordre fixe `[R]` ; son enchaînement de placements (fond de salle, entrée) date de 2014 et n'est pas repris. Gamer Escape : le boss va au centre et des lignes partent de ses côtés `[R]`.
- Missile ténébreux (*Tenebrous Missile*) : pose sur un joueur au hasard une arme fantôme qui tourne sur place ; s'en éloigner, ne pas rester dedans `[V]` (Gamer Escape « spinning, ghostly axe », IGGM « Death Scythe », CGW « swirling swords »). IGGM : elle repousse et inflige Pesanteur `[R]`.
- À 50 % de sa vie (Gamer Escape) ou vers la moitié du combat (Prima) : un portail apparaît au fond de la salle, tire sur des joueurs au hasard et fait venir des renforts (Gamer Escape) ; Prima : un renfort, puis un deuxième et un troisième, chacun avec un nuage qui frappe un joueur au hasard et disparaît quand le renfort meurt `[V]` pour l'arrivée de renforts. Tuer le renfort au plus vite `[V]` (CGW, Prima).

Halicarnassus (Halicarnasse) :

- Le combat est une suite de courses aux dégâts `[V]` (CGW « a series of DPS races », Prima).
- Elle invoque trois vagues de renforts : un *Manor Sentry*, puis deux *Manor Maidservants* (soubrettes du manoir ; Prima les appelle *Handmaidens*), puis Lady Amandine (dame Amandine), le boss du donjon normal `[V]` (CGW, Gamer Escape, Prima). Seuils : 80 %, 60 % et 40 % de la vie de Halicarnasse `[V]` (Gamer Escape ; CGW pour 40 % ; IGGM pour 80 % et 60 %).
- Au bout d'un moment, elle absorbe le renfort (Attraction fatale, *Fatal Allure*, d'après Gamer Escape) puis lance Pluie de sang (*Blood Rain*), inévitable, sur tout le groupe : plus le renfort avait de vie quand il est absorbé, plus elle fait mal ; un renfort absorbé avec trop de vie tue le groupe `[V]` (CGW, Gamer Escape, Prima). Les renforts ne meurent pas vraiment : arrivés à zéro, on les laisse (CGW) ; elle les absorbe dès qu'ils sont à 0,1 % (Gamer Escape) `[V]`.
- *Manor Sentry* : lance Cuirasse (*Stoneskin*) sur Halicarnasse, à étourdir si possible `[V]` (Gamer Escape, Prima). Une fois absorbé, Halicarnasse ne peut plus être étourdie ni réduite au silence `[V]` (CGW, Gamer Escape). Avant cela, elle peut l'être `[R]` (Gamer Escape).
- Les deux soubrettes : une à la fois ; en amener une à zéro avant l'absorption. Elle absorbe aussitôt celle qui arrive à zéro ; sinon elle en prend une au hasard, et si c'est une soubrette en pleine forme le groupe meurt `[V]` (CGW ; Prima et IGGM pour « une à la fois »). Absorbées, elles augmentent ses dégâts `[R]` (CGW).
- Dame Amandine arrive à 40 % `[V]` (CGW, Gamer Escape). Transcendance (*Limit Break*) d'un DPS sur elle `[V]` (CGW, Gamer Escape, Prima). Piège des groupes très forts : si Halicarnasse descend trop vite (sous 30 % d'après CGW, 25 % d'après Gamer Escape et IGGM), elle absorbe Amandine aussitôt, presque intacte, et la Pluie de sang tue le groupe `[V]`. Parade : cesser de frapper Halicarnasse quand elle arrive à 40 % (Gamer Escape) ou la garder vers 35 % (CGW, IGGM), et ne reprendre qu'une fois Amandine à zéro `[V]`.
- Ses sorts : Brume funèbre (*Dark Mist*), grand cercle autour d'elle, à éviter, qui empêche d'agir `[V]` (CGW, Gamer Escape : Terreur, IGGM : « Fear », quelques secondes) ; Terreur de 10 secondes qu'on ne peut pas retirer `[R]` (Gamer Escape seul) ; un sort de feu en zone marquée sous un joueur au hasard `[V]` pour l'effet (Gamer Escape et IGGM : *Void Fire IV* ; CGW : *Void Fire III*, et *Void Fire IV* seulement à la fin ; IGGM cite aussi un *Void Fire II* interruptible) `[?]` pour le nom, non nommé dans la fiche hors de la fin du combat ; un sort de foudre très fort sur le tank, *Void Thunder IV* (Gamer Escape) ou *III* (IGGM) `[V]` pour l'effet, `[?]` pour le nom. CGW : ces sorts ne peuvent pas être étourdis `[R]` (cohérent avec l'immunité après le premier renfort).
- Fin du combat, après le troisième renfort (Gamer Escape, Prima) ou vers 15 % (CGW) : Brume lugubre (*Beguiling Mist*) couvre la salle et charme tout le monde, qui marche vers elle (5 secondes, Gamer Escape) ; elle vise ensuite un joueur avec Giga Feu du néant `[V]` (CGW, Gamer Escape, Prima, IGGM). S'éloigner d'elle et s'écarter les uns des autres quand elle commence à lancer Brume lugubre, pour qu'un seul joueur soit touché et qu'on puisse sortir de la zone `[V]` (Gamer Escape, Prima, IGGM). CGW : le tank ramène le boss au centre de la salle `[R]` ; si elle est encore en vie après la troisième Brume lugubre, elle absorbe un joueur et la Pluie de sang tue le groupe : la vaincre avant `[R]` (CGW, seule source ; Prima dit seulement qu'elle répète cette phase jusqu'à sa défaite).
