# Sources — fiche d'instance : Le Val d'Aurum

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon a été retouché au patch 7.4 (16 décembre 2025), qui lui a aussi ouvert les Renforts : mécanismes en chemin, placement de monstres, et les trois combats. Un seul guide lu décrit la version d'après 7.4 (Console Games Wiki, page encore corrigée le 26 décembre 2026) ; l'autre guide (TheGamer, 2022) décrit la version d'avant et ne sert ici qu'à ce que 7.4 n'a pas changé. Aucun n'a été revérifié en jeu au patch 7.58.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2026-12-31 | 7.4 | Officiel : Renforts ajoutés, mécanismes en route, placement de monstres et trois combats « ajustés », sans détail |
| CGW — The Aurum Vale | https://ffxiv.consolegameswiki.com/wiki/The_Aurum_Vale (lu en texte brut, `action=raw`) | 2026-12-31 | page actuelle, section « History » sur le patch 7.4 ; d'après l'historique des révisions (API MediaWiki, `prop=revisions`), dernières corrections le 2026-12-26, résumées par leur auteur « Fruits don't disappear anymore » et « The DoT aspect was removed with the recent changes to Aurum Vale » | Infobox, objectifs, ennemis, boss et attaques, coffres, liste de ce que 7.4 a changé |
| CGW — pages des boss, des ennemis et de la quête | `…/Locksmith`, `…/Coincounter`, `…/Miser's_Mistress`, `…/Goldvine`, `…/Morbol_Fruit`, `…/Nether_Nix`, `…/Going_for_Gold` (`action=raw`) | 2026-12-31 | 2.0 (infobox) | Coordonnées du Goldvine (10.4, 9.3) ; aucune coordonnée pour les trois boss ; quête : donneur, lieu, « unlocks » |
| CGW — Patch 7.4 | https://ffxiv.consolegameswiki.com/wiki/Patch_7.4 (`action=raw`) | 2026-12-31 | 7.4 | Renforts ajoutés à Dzemael Darkhold et The Aurum Vale |
| Gamer Escape — The Aurum Vale, Locksmith, Coincounter, Miser's Mistress | https://ffxiv.gamerescape.com/wiki/The_Aurum_Vale , `…/Locksmith`, `…/Coincounter`, `…/Miser's_Mistress` (`action=raw`) | 2026-12-31 | 2.0 (fiches non datées, d'avant 7.4) | Case de carte du Serrurier (« 11-11 »), lieu de la maîtresse du Grigou (« The Miser's Take »), entrée du donjon (14-35), coffres ; courtes notes de boss d'avant 7.4 |
| TheGamer — FFXIV: The Aurum Vale Dungeon Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-the-aurum-vale-dungeon-guide-walkthrough/ | 2026-12-31 | publié le 21 mai 2022 (avant 7.4) | Déblocage, parcours et combats d'avant 7.4 |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/f507633618c/ | 2026-12-31 | « mise à jour 7.58 » | Composition, niveau, synchronisation, temps limite, description, noms français des trois boss ; ne donne pas la quête |
| XIVAPI v2, feuilles ContentFinderCondition, DawnContent, TerritoryType, Quest, Action, Status, BNpcName, EObjName, ENpcResident, PlaceName, InstanceContentTextData, Map, MapMarker (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, formes et tailles des attaques, carte, repères, objectifs |
| XIVAPI v2, image de la carte | https://v2.xivapi.com/api/asset/map/r1r2/00 | 2026-12-31 | même version | La carte du donjon, 2048 × 2048 |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Mission 5 ; quête 66550 et son champ `ouvre_mission` |

Illisibles ou non trouvés : Icy Veins (aucune page sur ce donjon : les adresses essayées rendent 404 et la page des donjons de A Realm Reborn n'en lie aucune). Aucun second guide décrivant la version d'après 7.4 n'a été lu.

## aurum-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Aurum Vale | le Val d'Aurum | ContentFinderCondition 5 |
| Locksmith | Serrurier | BNpcName 1534 |
| Coincounter | Trésorier | BNpcName 1533 |
| Miser's Mistress | maîtresse du Grigou | BNpcName 1532 |
| morbol fruit | fruit de morbol | BNpcName 1536 ; EObjName 2000778 et 2002647 à 2002663 (l'objet avec lequel on interagit) |
| swollen morbol fruit | gros fruit de morbol | BNpcName 1537 |
| morbol seedling | pousse de morbol | BNpcName 1535 |
| goldvine | morbol vigne d'or | BNpcName 1538 |
| nether nix | nix des profondeurs | BNpcName 1543 |
| Vale wasp | guêpe du Val | BNpcName 1540 |
| Gold Rush | Déferlement doré | Action 45214 (toute la salle, immédiat) |
| Gold Dust | Poussière dorée | Action 45741 (cercle de rayon 8, 3,5 s) |
| Hundred Lashings | Cent coups de fouet | Action 45742 (une cible, 5 s) |
| Glower | Regard noir | Action 45743 (ligne longue de 17, large de 7, 3 s) |
| 100-tonze Swipe | Fauche de 100 tonz | Action 45744 (cône de rayon 6, 3 s) |
| 10-tonze Swipe | Fauche de 10 tonz | Action 45745 (cône de rayon 6, 5 s) |
| 100-tonze Swing | Swing de 100 tonz | Action 45746 (cercle de rayon 8 autour du lanceur, 4 s) |
| Eye of the Beholder | Œil de l'observateur | Action 45747 (portée 15, 2,5 s) |
| Bad Breath | Mauvaise haleine | Action 45996 (cône de rayon 12, 4 s) |
| Vine Probe | Sarment empalant | Action 45997 (une cible, 5 s) |
| Burr Burrow | Explosion de bardanes | Action 45998 (portée 60, 3 s) |
| Hooked Burrs | Décharge de bardanes | Action 45999 (une cible, immédiat) |
| Sow | Semence | Action 46000 (3 s) |
| Germinate | Germination | Action 46001 (15 s) |
| Esuna | Guérison | Action 7568 |
| Gold Lung | Poumons bilieux | Status 302 (« Les effluves bilieux se sont amassés dans les poumons. » ; 5 degrés au plus ; non dissipable) |
| Burrs | Bardanes | Status 303 (« Des bardanes sont accrochées à la chair. » ; 9 degrés au plus ; non dissipable) |
| Morbid Meal | Fruit de morbol | Status 4722 (« A mangé un fruit de morbol. Ne peut pas en manger pendant la durée de l'effet. ») |
| Goldbile | Eau bilieuse | Status 295 (« De la boue sulfureuse colle à votre peau, causant une perte progressive de PV. ») |
| Electrocution | Électrocution | Status 271 et autres lignes de même nom (« Des dégâts périodiques de foudre sont subis. ») |
| Paralysis | Paralysie | Status 17 et autres lignes de même nom (« Une paralysie empêche parfois d'effectuer des actions. ») |
| Coerthas Central Highlands | Hautes terres du Coerthas central | PlaceName 63 |
| Western Thanalan | Thanalan occidental | PlaceName 42 |
| Golden Pools | Les Mares dorées | PlaceName 796 |
| The Empty Pocket | La Poche vide | PlaceName 797 |
| Bile Lake | Lac bilieux | PlaceName 798 |
| The Trap | Le Piège | PlaceName 799 |
| The Lock | La Serrure | PlaceName 800 |
| The Banded Lid | Le Couvercle fermé | PlaceName 801 |
| Coincounter's Chest | Coffre-fort du Trésorier | PlaceName 802 |
| The Miser's Hold | Foyer du Grigou | PlaceName 803 |
| The Miser's Take | Réserve du Grigou | PlaceName 804 |
| Breach the Lock | Franchir La Serrure | InstanceContentTextData 2900 |
| Defeat the morbol bed keeper | Détruire les plants de morbols | InstanceContentTextData 2901 |
| Clear the Coincounter's Chest | Franchir le Coffre-fort du Trésorier | InstanceContentTextData 2902 |
| Defeat the morbol bed keepers | Détruire les plants de morbols | InstanceContentTextData 2903 |

Les deux blocs d'actions `[O]` : les lignes 45741 à 45747 se suivent dans la feuille Action et portent les noms des attaques que les guides attribuent au Serrurier (45741, 45742) et au Trésorier (45743 à 45747) ; les lignes 45996 à 46001 portent celles de la maîtresse du Grigou ; Déferlement doré est à part (45214). Elles sont dans la même plage que le bloc de la Forteresse de Dzemael (45567 à 45583), l'autre donjon retouché en 7.4. Rien dans les données lues ne rattache une action à un boss : c'est la suite continue, la plage et la concordance des noms qui font penser que ce sont les actions de la version d'après 7.4 (interprétation). Beaucoup de ces noms existent aussi sur d'autres lignes, plus anciennes (par exemple Cent coups de fouet 1031, immédiat ; Sarment empalant 1037, ligne large de 8) : ce sont celles de l'ancienne version ou d'autres ennemis. Les formes et tailles ci-dessus viennent des blocs récents (`CastType` : 1 = une cible, 2 = cercle, 3 = cône, 4 = ligne, 5 = cercle autour du lanceur ; `EffectRange`, `XAxisModifier`, `Cast100ms`).

Le statut Fruit de morbol (*Morbid Meal*, 4722) `[O]` : sa ligne est très récente (les statuts d'origine du donjon sont aux lignes 295 à 303) et son texte dit exactement ce que CGW rapporte de 7.4. Sa durée n'est pas dans la feuille.

Une seule mission porte ce nom : la recherche de « Aurum » dans ContentFinderCondition ne rend que la ligne 5. Il n'existe pas d'autre difficulté `[O]`. Deux territoires y renvoient, 172 (`r1r2`) et 1331 (`r1r2_re`) ; la mission pointe sur 1331, le territoire refait `[O]`. La feuille DawnContent (les missions jouables avec des Renforts) a une ligne pour cette mission (236, juste après celle de la Forteresse de Dzemael, 235) `[O]`.

Quêtes `[O]` (XIVAPI et cache du jeu) :

- 66550 « Bienvenue au Val » (*Going for Gold*), quête annexe (genre « Thanalan »), donnée par Nedrick Ironheart dans le Thanalan occidental, sans quête préalable, rendue à Willielmus. Niveau 44 dans les données du jeu (`ClassJobLevel`) ; CGW (infobox) et TheGamer écrivent 47 : désaccord non tranché, la page du site affiche le niveau du jeu. Le cache du jeu donne `ouvre_mission: 5` : c'est bien elle qui ouvre le donjon `[O]`.
- 66667, 66668, 66669 « Opération Val d'Aurum » (*Gilding the Bilious*), une par grande compagnie (Maelstrom, Deux Vipères, Immortels), niveau 47. TheGamer les présente comme une seconde façon d'ouvrir le donjon, après « Opération Dzemael » `[R]` ; CGW dit seulement qu'on peut faire les deux quêtes dans le même passage. Non reprises dans la fiche.

Description officielle de la mission `[O]` (Lodestone FR) : le Val d'Aurum doit son nom à la brume dorée qui l'enveloppe, née d'une réaction du soufre et du mithril du sol avec les eaux souterraines ; elle est nocive pour les humains.

Carte `[O]` (XIVAPI Map 38) : `r1r2/00`, une seule carte, SizeFactor 200, sans décalage. Une coordonnée du jeu *c* tombe à (c − 1) × 200 / 100 / 41 × 100 % de l'image, la formule de `tools/cartes.py`.

Repères `[O]` (XIVAPI MapMarker 106, neuf repères, en pixels de l'image puis en %) : Le Piège 1334 × 1181 (65.1 %, 57.7 %) ; La Serrure 1097 × 1031 (53.6 %, 50.3 %) ; Les Mares dorées 1106 × 788 (54.0 %, 38.5 %) ; Le Couvercle fermé 953 × 833 (46.5 %, 40.7 %) ; Coffre-fort du Trésorier 725 × 743 (35.4 %, 36.3 %) ; La Poche vide 683 × 974 (33.3 %, 47.6 %) ; Foyer du Grigou 350 × 758 (17.1 %, 37.0 %) ; Réserve du Grigou 206 × 773 (10.1 %, 37.7 %) ; Lac bilieux 134 × 548 (6.5 %, 26.8 %). Ce sont les places des étiquettes, pas forcément le centre des salles : Les Mares dorées, La Poche vide et Lac bilieux sont écrits à côté de la grotte, hors de toute salle dessinée.

## aurum-normal

Le Val d'Aurum, mission 5 : niveau 47, synchronisé au 49, 4 joueurs `[O]` (XIVAPI ; Lodestone : « 1 à 4 joueurs (1 tank, 1 soigneur, 2 DPS) », « Niveau 47 », « Synchronisation au niveau 49 », « Temps limite : 90 minutes »).

- Donjon optionnel, hors épopée `[V]` (la quête est du genre « Thanalan », quête annexe ; CGW : « the optional level 47 dungeon » ; TheGamer : « optional dungeon »).
- Entrée dans les Hautes terres du Coerthas central (*Coerthas Central Highlands*), 14, 35 `[V]` (CGW, infobox ; Gamer Escape : « 14-35 »).
- Déblocage : quête *Going for Gold* (« Bienvenue au Val ») `[V]` (cache du jeu `ouvre_mission` ; CGW « unlocks » ; TheGamer). Nedrick Ironheart est en 12.0, 14.3 `[V]` (CGW, TheGamer ; les données du jeu donnent 12.0, 14.4) ; la page du site prend ses coordonnées dans les données du jeu.
- Renforts (*Duty Support*) possibles depuis le patch 7.4 `[O]` (notes officielles : « Des missions ont été ajoutées au système de renforts. A Realm Reborn : La Forteresse de Dzemael, Le Val d'Aurum » ; feuille DawnContent, ligne 236). CGW donne les quatre PNJ (maraudeur, élémentaliste, occultiste, maître d'hast) `[R]`.
- Roulette « gain de niveaux » `[R]` (CGW, `roulette = leveling`).
- Trois boss : *Locksmith* (Serrurier), *Coincounter* (Trésorier), *Miser's Mistress* (maîtresse du Grigou), la dernière `[V]` (CGW, TheGamer, Lodestone).

Ce que le patch 7.4 a changé :

- Officiel `[O]` (notes de 7.4) : « Une partie des mécanismes rencontrés en cours de route a été modifiée », « Le positionnement d'une partie des monstres a été modifié », et le déroulement des combats contre le Serrurier, le Trésorier et la maîtresse du Grigou « a été ajusté ». Les notes ne disent pas en quoi.
- Détail, CGW seul `[R]` (section « History ») :
  - bien moins de flaques jaunes : au lieu de couvrir de grandes parts du sol, elles ne bordent plus que le pourtour des salles ;
  - les geysers de vapeur jaune ne blessent plus, même si l'animation joue encore ;
  - les nix des profondeurs (*Nether Nix*) ne lancent plus *Sticky Tongue*, qui tirait à eux le premier joueur vu en ramenant d'autres ennemis ; l'ancienne ruse (longer le mur de gauche et se battre dans la salle du boss) répondait à cela ;
  - Cent coups de fouet du Serrurier se prépare au lieu d'être immédiat ;
  - les fruits de morbol ne mettent plus de temps à repousser : en manger un donne le statut *Morbid Meal*, qui empêche d'en manger un autre pendant 20 secondes ; le fruit reste utilisable quel que soit le nombre de joueurs qui s'en servent, on ne peut donc plus se le « voler » ; les PNJ des Renforts ne reçoivent pas ce statut ;
  - les degrés de Poumons bilieux ne restent plus après la mort du Serrurier, et les fruits près de la sortie de sa salle ont été retirés ;
  - la salle d'avant le Trésorier a moins d'ennemis et n'a plus de guêpes du Val (*Vale Wasp*) en patrouille ;
  - le Trésorier ne se tourne plus vers un joueur au hasard, sans geste ni message, quand il lance Œil de l'observateur ;
  - les deux *Goldvine* d'après le Trésorier sont plus proches l'un de l'autre, et leur salle a bien moins de fruits et de pousses de morbol.
- Les fruits qui retirent un malus restent donc la mécanique centrale des combats du premier et du dernier boss `[V]` (CGW, à jour ; TheGamer ; statut 4722 dans les données du jeu). Ce qui a changé est leur usage : plus de repousse ni de fruit « pris » par un autre, mais 20 secondes d'attente par joueur `[R]`.
- En conséquence, ce que TheGamer dit de la langue collante des nix, de l'étendue des flaques et de la repousse lente des fruits (« they don't regrow fast enough ») décrit l'ancienne version : non repris.

Parcours :

- Les flaques de liquide jaune donnent Eau bilieuse (*Goldbile*) à qui s'y tient : des dégâts continus `[V]` (CGW : « damage-over-time to players standing in them » ; TheGamer ; statut 295 `[O]`).
- La première salle a plusieurs groupes d'ennemis et des patrouilles ; trop en attirer à la fois déborde vite une équipe peu expérimentée `[R]` (CGW, texte courant de la page). TheGamer (avant 7.4) conseille de la contourner par la gauche `[R]` ; le placement des monstres a changé en 7.4 `[O]`, donc ce conseil n'est pas garanti `[?]`.
- Plus loin, une salle avec un grand morbol, le *Goldvine* (morbol vigne d'or), qui lance Mauvaise haleine (*Bad Breath*) en large cône devant lui, avec plusieurs malus dangereux : à éviter à tout prix `[R]` (TheGamer, avant 7.4). Dans cette salle, des fruits de morbol lancent Germination (*Germinate*) quand on approche ; s'ils finissent, ils deviennent des pousses de morbol qui attaquent : les détruire avant `[R]` (TheGamer, avant 7.4). Depuis 7.4, la salle des deux *Goldvine* d'après le Trésorier a « bien moins » de ces fruits `[R]` (CGW).
- Ordre des zones `[V]` (objectifs du jeu, dans l'ordre : « Franchir La Serrure », « Détruire les plants de morbols », « Franchir le Coffre-fort du Trésorier », « Détruire les plants de morbols » ; CGW et Gamer Escape : mêmes objectifs). Le deuxième objectif, au singulier en anglais (« the morbol bed keeper »), tombe entre le Serrurier et le Trésorier. Le quatrième, au pluriel, vient après le Trésorier ; CGW le lie à la page de la maîtresse du Grigou (`[[Miser's Mistress|morbol bed keepers]]`) : il désignerait donc le combat final plutôt que les deux *Goldvine* du chemin `[R]`. Ce que le jeu compte exactement sous cet objectif n'est pas établi `[?]`. CGW place un *Goldvine* en 10.4, 9.3 `[R]`, soit 45.9 %, 40.5 % : dans la salle allongée à côté de laquelle la carte écrit *The Banded Lid* (Le Couvercle fermé), entre la Serrure et le Coffre-fort, ce qui concorde.
- Coffres `[V]` (CGW et Gamer Escape, mêmes coordonnées ; le Lodestone les liste sans coordonnées) : 10.3, 8.6 ; 8.9, 9.0 ; 7.0, 7.0 ; 4.5, 8.9. Soit, sur l'image : 45.4 %, 37.1 % (haut du Couvercle fermé, sur le chemin) ; 38.5 %, 39.0 % (bas du Coffre-fort du Trésorier, entre ses deux salles) ; 29.3 %, 29.3 % (salle du nord, à l'écart du couloir, après le Coffre-fort) ; 17.1 %, 38.5 % (fond du Foyer du Grigou, au sud).
- Tracé (interprétation de la carte, aucun guide ne le décrit en mots) : la grotte est un seul boyau, sans embranchement autre que des culs-de-sac, de l'est (Le Piège) à l'ouest (Réserve du Grigou). L'ordre des objectifs et le lieu du dernier boss (voir plus bas) font du Piège le point de départ `[?]` : aucune source ne le dit en toutes lettres.
  - Du Piège (65.6 %, 57.8 %), un couloir monte vers une grande salle (la première salle des guides). Le tracé de la fiche la traverse en longeant sa paroi sud-ouest, la « gauche » de TheGamer `[?]`, jusqu'à un étranglement (56.2 %, 50.5 %) qui ouvre sur la salle de la Serrure.
  - De la Serrure, sortie par le nord, puis un couloir vers l'ouest et la salle allongée du Couvercle fermé, qui remonte vers le nord (premier coffre en haut) et tourne à l'ouest.
  - Le Coffre-fort du Trésorier : deux salles côte à côte, reliées par un passage au milieu (38.2 %, 36.9 %). Sortie par le nord-ouest de la seconde.
  - Un couloir vers l'ouest longe une salle au nord (troisième coffre), descend, repart à l'ouest jusqu'au Foyer du Grigou (quatrième coffre au fond), franchit une porte étroite au nord (17.3 %, 34.2 %), contourne par le nord-ouest et descend dans la Réserve du Grigou, la dernière salle.
- Salles des boss :
  - Serrurier : Gamer Escape donne la case « 11-11 » `[R]`, soit entre 48.8 % et 53.7 % de l'image sur les deux axes : la partie basse de la salle de l'ouest du premier ensemble, celle où la carte écrit *The Lock* (La Serrure), que nomme aussi le premier objectif du jeu `[O]`. La fiche le place en 53.6 %, 51.2 %, au milieu de cette partie ; le point exact n'est pas sourcé `[?]`.
  - Trésorier : aucune coordonnée. Le troisième objectif du jeu nomme le Coffre-fort du Trésorier `[O]`, qui tient en deux salles. CGW parle d'une « salle d'avant le Trésorier » : la fiche lit la salle de l'est comme cette salle d'avant et place le boss au milieu de la salle de l'ouest (35.5 %, 36.3 %), côté sortie `[?]`. À confirmer en jeu.
  - Maîtresse du Grigou : Gamer Escape donne pour lieu « The Miser's Take » `[R]` (Réserve du Grigou), la dernière salle de la grotte, à l'ouest ; c'est le dernier boss `[V]`. La fiche la place au milieu de cette salle (10.6 %, 38.0 %) ; le point exact n'est pas sourcé `[?]`.

Serrurier (*Locksmith*) :

- Déferlement doré (*Gold Rush*) : immédiat, touche tous les joueurs et pose sur chacun Poumons bilieux (*Gold Lung*), qui se cumule `[V]` (CGW ; TheGamer ; XIVAPI : toute la salle, immédiat ; statut à 5 degrés au plus). Poumons bilieux fait des dégâts continus `[V]` (CGW : « a damage over time debuff » ; TheGamer : « dealing damage over time ») et, d'après CGW, augmente aussi les dégâts subis `[R]`.
- Guérison (*Esuna*) ne retire pas Poumons bilieux `[V]` (CGW, TheGamer ; statut non dissipable dans XIVAPI). Pour le retirer, interagir avec un fruit de morbol (*Morbol Fruit*) ; ils poussent sur les côtés de l'arène `[V]` (CGW : « along the sides of the arena » ; TheGamer : « scattered around the arena »).
- Ne pas dépasser 2 degrés `[V]` (CGW : « avoid having more than 2 stacks » ; TheGamer : manger le fruit à deux degrés).
- Après un fruit, le statut Fruit de morbol (*Morbid Meal*) empêche d'en manger un autre pendant 20 secondes `[R]` (CGW ; le statut existe dans les données du jeu `[O]`, sans durée lisible). Le fruit ne disparaît plus : plusieurs joueurs peuvent manger le même `[R]` (CGW, « History » : « The fruit remains interactable regardless of how many players try to eat it » ; résumé de la révision du 26 décembre 2026). Gamer Escape (avant 7.4) conseillait un fruit tous les 2 degrés pour lui laisser le temps de repousser : même seuil, raison périmée.
- Cent coups de fouet (*Hundred Lashings*) : gros dégâts sur le tank `[V]` (CGW : « a melee attack that deals moderate to high amount of damage », sans dire sur qui ; TheGamer : « high damage to the Tank » ; XIVAPI : une cible). Se prépare depuis 7.4 `[V]` (CGW « now has a cast time » ; XIVAPI : 5 s).
- Poussière dorée (*Gold Dust*) : cercle sous un joueur au hasard, à quitter `[V]` (CGW, TheGamer ; XIVAPI : cercle de rayon 8, 3,5 s).
- Le combat pèse surtout sur le soigneur `[V]` (CGW : « will test the capabilities of the parties' healers » ; TheGamer).
- CGW ajoute que le tank doit parfois étourdir le boss pour manger un fruit sans être interrompu `[R]` : phrase ancienne, peut-être sans objet depuis que Cent coups de fouet se prépare `[?]`. Non repris. TheGamer conseille aux joueurs à distance de se tenir près du fruit qu'ils comptent manger `[R]` : repris comme conseil.

Trésorier (*Coincounter*) :

- Toutes ses attaques de zone s'annoncent au sol depuis le patch 5.3 `[R]` (CGW) ; TheGamer conseille de regarder les marques plutôt que les noms, qui se ressemblent `[R]`.
- Fauche de 10 tonz (*10-tonze Swipe*) : cône devant lui, dégâts moyens `[V]` (CGW : « frontal AoE » ; TheGamer : « a cone to its front » ; XIVAPI : cône de rayon 6). CGW la dit immédiate ; XIVAPI lui donne 5 s de préparation dans le bloc récent (ligne 45745, relue), plus que les 3 s de la Fauche de 100 tonz (45744), ce qui surprend : soit la liste d'attaques de CGW n'a pas été reprise après 7.4, soit le rattachement de ces lignes est faux `[?]`. La fiche ne donne aucune durée.
- Fauche de 100 tonz (*100-tonze Swipe*) : cône devant lui, gros dégâts `[V]` (CGW, TheGamer ; XIVAPI : cône de rayon 6, 3 s) ; repousse les joueurs touchés d'après TheGamer seul `[R]` (non repris). Il tient sa masse d'une main `[V]` (CGW ; Gamer Escape : « Raises one arm »).
- Swing de 100 tonz (*100-tonze Swing*) : cercle autour de lui, dégâts énormes `[V]` (CGW : « extremely large amount of damage to all targets close » ; TheGamer : « high damage … point-blank AoE » ; XIVAPI : cercle de rayon 8 autour du lanceur, 4 s). Il tient sa masse à deux mains `[V]` (CGW ; Gamer Escape : « Raises both arms and hits for fatal damage in a full circle around him »). TheGamer ajoute qu'il repousse `[R]` (non repris).
- Seul le tank reste devant le boss `[V]` (CGW : « All non-tank players should stay away from the front of the boss at all times » ; TheGamer : le tank tourne le boss dos au groupe).
- Regard noir (*Glower*) : rayon en ligne droite vers un joueur au hasard, dégâts moyens et Paralysie `[V]` (CGW : « rectangular laser … onto a random player » ; TheGamer : « long line AoE … inflicts Paralysis » ; XIVAPI : ligne large de 7, 3 s).
- Œil de l'observateur (*Eye of the Beholder*) : anneau incomplet (270 degrés), sûr derrière le boss et tout contre lui ; dégâts moyens et Électrocution, des dégâts continus `[V]` (CGW : « partial donut … C-shaped … safe spots behind the boss and close in » ; TheGamer : « large 270 degree ring AoE, with safe spots behind the boss and immediately around it »). Depuis 7.4, il ne se tourne plus vers un joueur au hasard avant de le lancer `[R]` (CGW). Gamer Escape (avant 7.4) le décrit autrement : « a wide cone at medium distance. Run far away if ranged, stay close if melee » ; « tout contre lui » est sûr dans les trois descriptions. Gamer Escape note aussi que l'inimitié était remise à zéro quand « Coincounter takes a moment to reconsider » : ancienne version, ce message a disparu d'après CGW.
- CGW : Fauche de 100 tonz, Swing de 100 tonz et Œil de l'observateur peuvent être interrompus par un étourdissement `[R]` ; non revérifié après 7.4 `[?]`. Non repris.

Maîtresse du Grigou (*Miser's Mistress*) :

- Mauvaise haleine (*Bad Breath*) : cône devant elle, qui pose une série de malus (Paralysie, Silence, Poison, Cécité, Lenteur, Pesanteur, PV maximum réduits) `[V]` (CGW ; TheGamer : « several debuffs in a wide cone to its front » ; XIVAPI : cône de rayon 12, 4 s). Le tank la tient dos au groupe `[R]` (CGW). Guérison ne retire qu'un malus à la fois, et un soigneur touché est réduit au silence ; manger un fruit de morbol les retire tous d'un coup `[R]` (CGW). Les noms français de ces malus n'ont pas été lus dans XIVAPI : la fiche ne les énumère pas.
- Sarment empalant (*Vine Probe*) : les sources divergent. CGW : colonne devant elle, dégâts moyens sur tous ceux qui s'y trouvent `[R]`. TheGamer (avant 7.4) : dégâts dans une zone autour de sa cible principale, le tank devant se tenir à l'écart du groupe `[R]`. XIVAPI, bloc récent : une seule cible, 5 s de préparation `[O]` ; l'ancienne ligne (1037) était une ligne large de 8. La fiche dit seulement qu'elle vise le tank après un temps de préparation et que les autres restent hors du devant du boss et à distance du tank `[?]` pour la forme exacte.
- Décharge de bardanes (*Hooked Burrs*) : peu de dégâts et un degré de Bardanes (*Burrs*) sur un joueur au hasard `[V]` (CGW, TheGamer ; XIVAPI : une cible, immédiat).
- Explosion de bardanes (*Burr Burrow*) : pose Bardanes et fait des dégâts d'autant plus forts qu'on en porte de degrés `[R]` (CGW : « inflicts the player with the debuff Burrs and deals small amount of damage per stack of Burrs already on the player ») ; touche tous les joueurs `[V]` (TheGamer : « inflict the Burrs debuff on all players » ; XIVAPI : portée 60, 3 s). Aucune source ne dit combien de degrés elle ajoute. TheGamer (avant 7.4) parle de dégâts continus ; le texte actuel de CGW n'en parle pas, et le résumé de sa révision du 26 décembre 2026 dit « The DoT aspect was removed with the recent changes to Aurum Vale » `[R]` : non repris.
- Guérison ne retire pas Bardanes ; manger un fruit de morbol, autour de la salle, retire tous les degrés `[V]` (CGW : « Use the Morbol Fruit that grow on the outside of the arena … cannot be cleansed with Esuna » ; TheGamer). À 2 ou 3 degrés d'après CGW, à 3 d'après TheGamer, à 3 ou 4 d'après Gamer Escape (avant 7.4) `[R]` ; la fiche garde le chiffre du guide à jour. Que l'attente de 20 secondes (statut Fruit de morbol) vaille aussi dans cette salle n'est écrit que de façon générale par CGW (« Morbol fruits no longer have a respawn timer ») `[R]`.
- Semence (*Sow*) : elle fait apparaître cinq fruits qui lancent Germination (*Germinate*) ; ceux qui finissent deviennent des pousses de morbol (*Morbol Seedling*), dont chaque attaque ajoute un degré de Bardanes ; il faut les détruire aussitôt `[V]` (CGW : « 5 strange Morbol Fruits that must be destroyed immediately … Any fruits that hatch will turn into Morbol Seedlings that will add Burr debuff stacks with every attack » ; TheGamer ; XIVAPI : Semence et Germination dans le bloc récent, Germination 15 s). À la moitié de sa vie `[V]` (CGW : « At half HP » ; Gamer Escape : « At 50%, she'll start spawning Morbol Fruit in set locations ») ; TheGamer la range parmi les attaques répétées, sans seuil, et dit qu'elle se déplace vers une partie de l'arène pour les poser. Si des pousses éclosent, le groupe peut y passer ; une transcendance (*limit break*) à distance aide à détruire les fruits `[R]` (CGW). Les consignes de la fiche sur qui frappe les fruits (le tank garde la maîtresse tournée à l'opposé, le soigneur aide s'il le peut, les DPS lâchent la maîtresse) sont des conseils de la fiche, déduits de « must be destroyed immediately », pas des faits tirés d'un guide. Le nom français exact de ces fruits ennemis n'est pas établi : les données du jeu ont « fruit de morbol » (1536) et « gros fruit de morbol » (1537), sans dire lequel c'est `[?]`.
