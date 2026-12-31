# Sources — fiche d'instance : Xelphatol

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 3.4. Le patch 6.3 (janvier 2023) l'a ouvert aux Renforts et a ajusté le déroulement des combats de Nuzal Hueloc et de Dotoli Ciloc (« ajusté » est le mot des notes officielles, sans détail) ; le combat de Tozol Huatotl n'y est pas cité. Aucun guide n'a été revérifié au patch 7.58.
Ce fichier ne raconte ni l'intrigue ni les scènes du donjon, et la fiche non plus. La description officielle de la mission, les introductions de Thonky et de TheGamer, les sections « Lore » et « Dialogue » du Console Games Wiki et les répliques des feuilles de données (InstanceContentTextData 13005 et suivantes) nomment des personnages et racontent l'histoire : lus, non repris.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/effe38bb429b553455582b9091a34d22bce2af9a/ | 2026-12-31 | 6.3 | Officiel : Renforts ajoutés ; combats de Nuzal Hueloc et de Dotoli Ciloc ajustés |
| Lodestone FR — index des notes de mise à jour | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | toutes | Les 136 pages liées ont été cherchées pour « Xelphatol » : le donjon est cité en 3.4, 3.45, 3.5, 6.1 et 6.3 ; les autres pages ne parlent que d'objets de ce nom |
| Lodestone FR — notes 3.4, 3.45, 3.5, 6.1 | `…/topics/detail/90aa009c…`, `…/0fd68103…`, `…/90b258ad…`, `…/eb8d77e9…` | 2026-12-31 | 3.4 à 6.1 | Ajout du donjon (3.4) ; correction d'un comportement anormal de Dotoli Ciloc (3.45) ; missions aléatoires (3.5) ; liste de missions (6.1) |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/1d95a773990/ | 2026-12-31 | « Version : mise à jour 7.58 » | Composition, niveau, niveau d'objet, noms des boss |
| CGW — Xelphatol | https://ffxiv.consolegameswiki.com/wiki/Xelphatol (lu en texte brut, `action=raw`) | 2026-12-31 | page révisée le 2026-12-13 ; vidéo liée « Updated for 6.3 » (non regardée) | Infobox, objectifs, ennemis, attaques, coffres |
| CGW — pages liées | `…/Shadows_of_the_First`, `…/Xelphatol_(Landmark)`, `…/Nuzal_Hueloc`, `…/Tozol_Huatotl` (`action=raw`) | 2026-12-31 | 3.4 (infobox) | Quête (donneur, lieu, « unlocks = dg Xelphatol ») ; les pages des boss ne donnent ni coordonnées ni attaques |
| Thonky — Xelphatol, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/xelphatol | 2026-12-31 | « Page last updated January 15, 2023 » (après 6.3) | Parcours partie par partie, attaques des trois boss |
| TheGamer — Xelphatol Dungeon Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-heavensward-xelphatol-dungeon-guide-walkthrough/ | 2026-12-31 | « Updated January 19, 2023 », mis à jour pour 6.3 | Parcours en bref, attaques des trois boss |
| ffxiv.guide — Xelphatol (Normal) | https://ffxiv.guide/hw/xelphatol | 2026-12-31 | époque Stormblood (avant 6.3) | Ne vaut que pour ce qui n'a pas changé : Tozol Huatotl, principe de l'envol |
| Game乱舞 — ゼルファトル | https://gameranbu.jp/ff14/282a2413cb803a7cbd47 | 2026-12-31 | 25 août 2020 (avant 6.3) | Même réserve ; dit que le chemin est presque d'un seul tenant |
| FFXIV Pocket Guide (Akurosia) | https://ffxivguide.akurosia.org/hw/xelphatol.html | 2026-12-31 | relevé de combats, territoire `r2d3_re` | Rattache chaque numéro d'action à son boss |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, TerritoryType, Map, MapMarker, PlaceName, Quest, Action, Status, BNpcName, EObjName, EventItem (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms officiels, objectifs, Renforts, formes et durées des attaques, repères |
| XIVAPI v2, image de la carte | https://v2.xivapi.com/api/asset/map/r2d3/00 | 2026-12-31 | même version | La seule carte du donjon, 2048 × 2048 |

Absent : guidestrats.com (404). FFXIV Info (`ffxivinfo.com/?p=2693`) ne donne que le butin et dit que le donjon a une seule carte.

Indépendance : CGW, Thonky et TheGamer ont des textes rédigés séparément, avec des mots et des détails différents. Leur accord vaut recoupement.

## xelphatol-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Xelphatol | Xelphatol | ContentFinderCondition 182 ; PlaceName 1792 |
| Shadows of the First | Par monts et vallées | Quest 67878 |
| Coerthas Central Highlands | Hautes terres du Coerthas central | PlaceName 63 |
| The Wishbone | La Fourchette | PlaceName 1786 |
| Tapaxoli | Tapaxoli | PlaceName 1787 |
| The First Mountain | La Montagne première | PlaceName 1788 |
| The Cage | Le Nichoir | PlaceName 1789 |
| The Tlachtli | Tlachtli | PlaceName 1790 |
| The Vortex | Source des rafales | PlaceName 1791 |
| Nuzal Hueloc | Nuzal Hueloc | BNpcName 5265 |
| Ixali stitcher | couturier des airs | BNpcName 5266 |
| airstone (ennemi) | tour du vent | BNpcName 5267 |
| floating turret | tourelle volante | BNpcName 5268 |
| Dotoli Ciloc | Dotoli Ciloc | BNpcName 5269 |
| whirlwind | tourbillon | BNpcName 5270 |
| Tozol Huatotl | Tozol Huatotl | BNpcName 5272 (boss de l'instance : InstanceContent 46, `BNpcBaseBoss`) |
| fallen rock | pierre détachée | BNpcName 5273 |
| warballoon | ballon d'assaut ixal | BNpcName 5274 |
| imposing gate | porte ixale | EObjName 2007373 |
| bone key | clef ixale | EObjName 2007397 ; EventItem 2002008 |
| lift lever | levier du monte-charge | EObjName 2000162 et suivantes |
| airstone (objet) | pierre de vent | EObjName 2007398, 2007399 ; EventItem 2002006, 2002007 |
| tailwind relic | tour du vent porteur | EObjName 2007400, 2007401 |
| Arrive at the Cage | Atteindre Le Nichoir | InstanceContentTextData 13000 (objectif 1) |
| Defeat Nuzal Hueloc | Vaincre Nuzal Hueloc | InstanceContentTextData 13001 (objectif 2) |
| Arrive in the Tlachtli | Atteindre Tlachtli | InstanceContentTextData 13002 (objectif 3) |
| Defeat Dotoli Ciloc | Vaincre Dotoli Ciloc | InstanceContentTextData 13003 (objectif 4) |
| Eliminate impeding enemies | Atteindre le lieu de la cérémonie | InstanceContentTextData 13004 (objectif 5) : le français et l'anglais ne disent pas la même chose |
| Short Burst | Petit éclatement | Action 6598 (une cible, immédiat) et 6603 (une cible, 3 s ; celui de la tourelle) |
| Wind Blast | Coup de vent | Action 6599 (rectangle, longueur 60, largeur 8, 3 s) |
| Long Burst | Gros éclatement | Action 6600 (une cible, 3 s) |
| Lift | Montée | Action 6601 (3 s) |
| Air Raid | Raid aérien | Action 6602 (cercle de rayon 50, immédiat) |
| Hot Blast | Coup de chaleur | Action 6604 (cercle de rayon 25, 6 s ; dessin au sol de projection vers le haut, `nockup`) |
| On Low | Éventement | Action 6606 (cône de rayon 9, 4 s ; dessin au sol `gl_fan120` : 120°) |
| On High | Grand éventement | Action 6607 (rayon 50, 3 s ; dessin au sol de projection, `nockback`) |
| Dark Wings | Ailes sombres | Action 6608 et 32556 (cercle de rayon 6, immédiat) |
| Swiftfeather | Plume vive | Action 6609 (3 s) |
| Terrible Flurry | Tempête de vent | Action 6610 (cercle de rayon 6 ; lancée par le tourbillon) |
| Stormcoming | Ailes du cyclone | Action 32557 (cercle de rayon 6, 4 s) |
| Ixali Aero | Vent ixal | Action 6611 (une cible, immédiat) |
| Ixali Aero II | Extra Vent ixal | Action 6612 (rectangle, longueur 40, largeur 6, 3 s) |
| Ixali Aero III | Méga Vent ixal | Action 6613 (rayon 50, 3 s) |
| Hawk | Fauconnerie | Action 6614 (5 s) |
| Summon Garuda | Invocation de Garuda | Action 6615 (4 s) |
| Ingurgitate | Nourrissage | Action 6616 (5 s) et 6617 (cercle de rayon 5) |
| Bill | Bec solide | Action 6618 (cercle de rayon 5, 5 s) |
| Eye of the Storm | Œil du cyclone | Action 6619 (rayon 20, 6 s ; dessin au sol `gl_sircle_2010`) |
| Mistral Song | Chant du mistral | Action 6620 (cône de rayon 30, 5 s ; dessin au sol `gl_fan120` : 120°) |
| Wicked Wheel | Roue mauvaise | Action 6621 (cercle de rayon 7, 6 s) |
| Aerial Blast | Rafale aérienne | Action 6622 (rayon 50, 4 s) |
| Falling Rock | Chute de pierre | Action 6624 et 6852 (cercle de rayon 4, 5 s) |
| Windburn | Brûlure du vent | Status 269 : « Des dégâts périodiques de vent sont subis. » ; retirable (`CanDispel`) |
| Stab Wound | Perforation | Status 1117 : blessure qui saigne, dégâts périodiques |
| Vulnerability Up | Vulnérabilité augmentée | Status 64 (et d'autres lignes de même nom) : « Les dégâts reçus sont augmentés. » |
| Haste | Hâte | Status 1116 : attaques et sorts plus rapides |
| Arm's Length | Portée de bras | Action 7548 (action de rôle) |
| Surecast | Stoïcisme | Action 7559 (action de rôle) |
| Esuna | Guérison | Action 7568 |

Le dernier boss `[O]` : le sixième objectif n'a pas de ligne de texte dans les feuilles lues. CGW l'écrit « Defeat Tozol Huatotl » `[R]`, et la page officielle française de la mission liste ce boss. Aucun boss n'est masqué par « ??? » : la fiche les nomme tous les trois.

Le relevé d'Akurosia `[R]` attribue à Nuzal Hueloc les actions 6598 à 6602, à la tourelle 6603 à 6605, à Dotoli Ciloc 6606 à 6609, 32556 et 32557, au tourbillon 6610, à Tozol Huatotl 6611 à 6615, aux bucorves qu'il appelle 6616 à 6618, à Garuda 6619 à 6622. Les actions 32556 et 32557 sont des lignes récentes : elles correspondent au combat ajusté en 6.3 (interprétation).

Lecture des feuilles : `CastType` 1 = une cible, 2 = cercle, 3 = cône, 4 = rectangle, 5 = autour du lanceur ; `EffectRange` = rayon ou longueur ; `XAxisModifier` = largeur ; `Cast100ms` ; `Omen.Path` = dessin au sol. Œil du cyclone est rangé comme un cercle (`CastType` 2), mais son dessin au sol s'appelle `gl_sircle_2010` : on y lit un rayon extérieur de 20 et un trou de rayon 10 (interprétation), ce qui s'accorde avec l'anneau que décrivent les guides.

Une seule mission porte ce nom : la recherche de « Xelphatol » dans ContentFinderCondition ne rend que la ligne 182 `[O]`. Il n'existe pas d'autre difficulté. La mission pointe sur le territoire 1113 (`r2d3_re`), le territoire refait `[O]`.

Carte `[O]` (XIVAPI Map 313) : une seule carte, `r2d3/00`, SizeFactor 200, sans étage. Repères (MapMarker 233), en % de l'image : Le Nichoir (28.4, 47.1), Tlachtli (59.5, 54.9), Source des rafales (66.7, 12.7), ces trois-là avec une icône (60442) ; La Fourchette (24.4, 85.4), Tapaxoli (47.6, 40.0), La Montagne première (80.6, 51.3), simples étiquettes. À ce SizeFactor, 1 % de l'image vaut 10,24 unités de distance du jeu.

## xelphatol-normal

Xelphatol, mission 182 : niveau 60, niveau d'objet moyen 210, 4 joueurs (1 tank, 1 soigneur, 2 DPS), limite de 90 minutes `[O]` (XIVAPI ; Lodestone pour la composition, le niveau et le niveau d'objet).

- Donjon des suites de l'épopée de Heavensward (patch 3.4) `[V]` (genre de la quête dans les données : « Après-guerre du chant des dragons » ; CGW ; Thonky : « level 60 Main Scenario Quest » ; notes officielles 3.4).
- Déblocage : quête « Par monts et vallées » (*Shadows of the First*, Quest 67878), niveau 60, donnée au manoir des Fortemps `[V]` (CGW, Thonky, TheGamer ; données du jeu). La page du site prend le PNJ et les coordonnées dans les données du jeu.
- Entrée : Hautes terres du Coerthas central (*Coerthas Central Highlands*), vers 33.5, 15.4 `[R]` (CGW, infobox du donjon ; la page du lieu-dit donne 33.3, 15.4).
- Renforts (*Duty Support*) possibles depuis le patch 6.3 `[O]` (notes officielles ; XIVAPI, DawnContent 222 pointe sur la mission 182).
- Trois boss, dans l'ordre : Nuzal Hueloc, Dotoli Ciloc, Tozol Huatotl `[V]` (Lodestone, CGW, Thonky, TheGamer).

Ce que le patch 6.3 a changé `[O]` (notes officielles) : « Le déroulement du combat contre Nuzal Hueloc a été ajusté. » et « Le déroulement du combat contre Dotoli Ciloc a été ajusté. » Rien sur Tozol Huatotl. D'après les guides, contre Dotoli Ciloc, les tourbillons étaient auparavant laissés par des joueurs marqués ; ils se posent maintenant sur deux barrières `[R]` (ffxiv.guide et Game乱舞 avant 6.3 ; Thonky et TheGamer après).

Parcours (Thonky, TheGamer ; noms du jeu `[O]`) :

- Avant le premier boss : des pierres tombent sur le chemin et dessinent des cercles à esquiver `[V]` (TheGamer ; Game乱舞, qui ajoute qu'elles font subir plus de dégâts ; données : Chute de pierre, cercle de rayon 4, 5 s).
- Entre le premier et le deuxième boss `[R]` (Thonky) : pointes au sol, qui infligent Perforation et Vulnérabilité augmentée, retirées dès qu'on en sort ; une porte ixale barre la route, un ennemi battu laisse une clef ixale, un joueur la ramasse, n'importe qui ouvre ; puis tous montent sur le monte-charge et un joueur actionne le levier.
- Entre le deuxième et le troisième boss : des ballons d'assaut ixals amènent des ennemis sur deux places successives ; tous les ennemis battus, une pierre de vent apparaît, on la ramasse et on active la tour du vent porteur, qui ouvre la suite `[V]` (Thonky, TheGamer). On passe par un tourbillon `[R]` (Thonky). ffxiv.guide (avant 6.3) conseille de viser les ballons avant tout autre ennemi : non repris.
- Plateformes d'après Thonky `[R]` : première place, ballons au nord-ouest, tour du vent porteur au nord-est ; seconde place, ballons à l'ouest et à l'est, tour du vent porteur au nord-ouest. La carte montre bien ces plateformes ; dans la seconde place, celle de la tour y paraît plutôt au nord.
- Tracé sur la carte : la carte n'offre qu'un chemin principal, coupé en quatre morceaux `[R]` (Game乱舞 : presque un seul chemin). Les quatre coffres de CGW (11.0, 10.9 ; 11.9, 10.6 ; 15.0, 8.9 ; 16.3, 6.8) tombent dans les zones traversées. Le tracé fin est lu sur la carte. Supposés `[?]` : le départ, au bout du sud-ouest, et l'emplacement du monte-charge, là où la carte interrompt le chemin entre Le Nichoir et Tlachtli.

Salles des boss : aucune source ne donne de coordonnées. Placement par les repères du jeu : trois repères à icône tombent dans les trois salles rondes, et les objectifs nomment Le Nichoir puis Tlachtli juste avant leur boss. Pour les deux premiers, le placement est donc appuyé par le jeu `[O]` ; pour Tozol Huatotl, il est déduit de l'ordre (dernière salle, au bout du chemin) `[?]`.

- Nuzal Hueloc : Le Nichoir, centre vers 28.3, 46.5, rayon ≈ 2,1 % (≈ 21 unités).
- Dotoli Ciloc : Tlachtli, centre vers 59.5, 54.7, rayon ≈ 2,9 % (≈ 30 unités).
- Tozol Huatotl : Source des rafales, centre vers 66.6, 12.7, rayon ≈ 1,9 % (≈ 19 unités).

Nuzal Hueloc (combat ajusté en 6.3) :

- Petit éclatement (*Short Burst*) : coup régulier sur le tank, faible d'après TheGamer `[V]` (Thonky ; TheGamer : « Deals a small amount of damage to the Tank »).
- Gros éclatement (*Long Burst*) : un joueur au hasard, inévitable `[V]` (CGW : « unavoidable, targets random player » ; TheGamer), et Brûlure du vent `[V]` (Thonky, TheGamer). TheGamer : Guérison la retire, mais des soins suffisent `[R]` (données : statut retirable).
- Coup de vent (*Wind Blast*) : bande `[V]` (CGW, Thonky, TheGamer ; données : largeur 8), vers un joueur pris au hasard `[R]` (TheGamer).
- Montée (*Lift*) : le boss s'envole, inattaquable ; arrivent une tourelle volante et des couturiers des airs (deux d'après Thonky) `[V]` (CGW, Thonky, TheGamer). Pendant ce temps, Raid aérien (*Air Raid*) frappe tout le groupe `[V]`. Désaccord : Brûlure du vent vient de Raid aérien d'après TheGamer, du tir de la tourelle d'après Thonky ; la fiche ne l'attribue pas.
- La tourelle détruite lance Coup de chaleur (*Hot Blast*), qui projette tout le monde en l'air ; se tenir sous le boss, dans le tourbillon, pour le faire tomber `[V]` (CGW, qui nomme l'attaque « Hot Air » ; Thonky, TheGamer ; données : 6 s, projection vers le haut). En cas d'échec, la phase recommence `[R]` (TheGamer).
- Ordre des cibles : les couturiers puis la tourelle `[V]` (Thonky ; ffxiv.guide : la tourelle en dernier). CGW dit de tuer d'abord la tourelle quand elle n'est pas protégée. La fiche suit les deux premiers et signale l'avis contraire.
- Tours du vent (*Airstone*) : reliées par un lien au boss ou à la tourelle, elles les rendent invulnérables ; les détruire d'abord `[V]` (CGW, Thonky, TheGamer). Deux sur le boss après sa chute `[R]` (Thonky) ; à l'envol suivant, elles protègent la tourelle `[V]` (Thonky ; CGW : quatre sur la tourelle).

Dotoli Ciloc (combat ajusté en 6.3) :

- Pointes sur tout le bord de la salle : Perforation et Vulnérabilité augmentée `[V]` (Thonky, TheGamer) ; en sortir retire ces effets `[R]` (Thonky).
- Éventement (*On Low*) : cône devant elle `[V]` (CGW, Thonky, TheGamer ; données : 120°, rayon 9). CGW le dit dirigé vers le tank.
- Plume vive (*Swiftfeather*) : Hâte ; l'Éventement suivant est presque immédiat `[V]` (CGW, Thonky, TheGamer). Désaccord : CGW dit qu'elle court vers le tank et qu'on ne peut pas l'éviter, donc à traiter comme un gros coup ; Thonky dit de ne pas être devant elle. La fiche donne le premier conseil au tank et le second aux autres.
- Ailes sombres (*Dark Wings*) : cercles qui suivent des joueurs ; s'écarter `[V]` (CGW, Thonky, TheGamer ; données : rayon 6). Désaccord sur le nombre : un joueur au hasard puis un autre (Thonky, CGW au singulier), chaque joueur (TheGamer).
- Grand éventement (*On High*) : dégâts et projection de tout le groupe ; se placer dos à une barrière `[V]` (CGW, Thonky, TheGamer ; données : dessin de projection). Portée de bras ou Stoïcisme conviennent aussi `[R]` (Thonky).
- Ailes du cyclone (*Stormcoming*) : vise deux barrières et y laisse un tourbillon `[V]` (Thonky : l'une puis l'autre ; TheGamer : « two of the four available barriers » ; CGW). Juste avant Grand éventement `[V]` (TheGamer ; Thonky dit la même suite). La place des quatre barrières n'est donnée par aucune source.

Tozol Huatotl (combat non cité par les notes de 6.3) :

- Vent ixal (*Ixali Aero*) : coup régulier sur le tank `[V]` (Thonky, TheGamer).
- Méga Vent ixal (*Ixali Aero III*) : tout le groupe `[V]` (CGW, Thonky, TheGamer).
- Extra Vent ixal (*Ixali Aero II*) : bande vers un joueur au hasard `[V]` (Thonky, TheGamer ; données : largeur 6).
- Fauconnerie (*Hawk*) : soit des marques vertes sur les joueurs, et on s'écarte ; soit une marque de regroupement, et on se regroupe `[V]` (CGW, Thonky, TheGamer, ffxiv.guide). Nourrissage est le nom de l'attaque à partager `[V]` (Thonky ; données). Bec solide comme nom de l'attaque des marques vertes est une déduction des données `[?]` : la fiche ne l'emploie que dans un commentaire.
- Invocation de Garuda (*Summon Garuda*) : le boss se place au bord `[V]` (Thonky : à l'ouest ; ffxiv.guide), Garuda apparaît au centre `[V]` (ffxiv.guide, Game乱舞), inattaquable `[V]` (CGW, Thonky).
  - Première version : anneau sur le bord et cercles qui suivent les joueurs `[V]` (Thonky ; CGW : attaque sur toute la salle avec des zones sûres, cercles sur tout le monde, s'écarter ; ffxiv.guide : attaque qui couvre la salle à distance, venir au plus près du centre ; données). Puis Chant du mistral (*Mistral Song*), large cône vers un joueur au hasard, après les cercles `[R]` (Thonky seul pour la cible et le moment ; données : cône de 120°).
  - Deuxième version : anneau, cercle au centre, et une couronne sûre étroite entre les deux, avec les cercles sur les joueurs `[V]` (Thonky ; ffxiv.guide : rester dans la piste non marquée ; données : Roue mauvaise, rayon 7). Thonky dit cet anneau plus grand que le premier ; les données ne montrent qu'un anneau, de trou 10. Aucune source ne dit quelle action pose les cercles des joueurs : leur taille dans la fiche est supposée `[?]`. Puis Rafale aérienne (*Aerial Blast*) sur tout le groupe `[R]` (Thonky seul pour le moment).
  - Les deux versions alternent `[R]` (Thonky).

Consignes par rôle : les guides distinguent peu les rôles. « Soignez » et « protégez-vous » ne font qu'expliquer ce que les guides disent des dégâts ; « dos au groupe » pour Dotoli Ciloc est la conséquence habituelle d'un cône dirigé vers le tank. Le reste répète la consigne commune.

Limites :

- Aucune source ne donne l'ordre exact des attaques, la durée des phases, ni la place des tourelles, des couturiers, des tours du vent ou des barrières.
- Les schémas sont indicatifs : la taille des cercles, des cônes et la largeur des bandes suivent les données du jeu à l'échelle de la carte (1 unité ≈ 1,22 % d'un recadrage de côté 8) ; leur place et leur orientation ne viennent d'aucune source, sauf mention.
