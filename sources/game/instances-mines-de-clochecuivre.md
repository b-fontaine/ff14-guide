# Sources — fiche d'instance : les Mines de Clochecuivre (normal et brutal)

Compilé le 2026-12-30, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon normal a été refait après A Realm Reborn : les guides de 2013 (FFXIV Guild, Just Push Start) décrivent d'autres combats (un limon invulnérable qu'on fait sauter avec des bombes, des serviteurs qui brisent des rochers) et ne sont pas repris. Les pages lues qui décrivent la version actuelle (CGW, Thonky, Gamer Escape, Icy Veins d'avril 2022) s'accordent entre elles ; aucune ne dit avoir été revérifiée au patch 7.58. Les numéros de ligne des actions du normal (28461 à 28465, 28543 à 28549, 28760 à 28764) sont récents ; ceux du brutal (1680 à 1693) sont d'origine : rien de lu n'indique que le brutal ait changé depuis le patch 2.1, mais ses guides datent de décembre 2013.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Copperbell Mines | https://ffxiv.consolegameswiki.com/wiki/Copperbell_Mines (lu en texte brut, `action=raw`) | 2026-12-30 | non daté (page actuelle : Renforts, galerie « as of patch 7.5 ») | Parcours, trois boss, coordonnées des coffres |
| CGW — pages des boss du normal | https://ffxiv.consolegameswiki.com/wiki/Kottos , `…/Ichorous_Ire` , `…/Gyges_the_Great` (`action=raw`) | 2026-12-30 | 2.0 (infobox), actions de la version actuelle | Actions, coordonnées des boss |
| CGW — Copperbell Mines (Hard) | https://ffxiv.consolegameswiki.com/wiki/Copperbell_Mines_(Hard) (`action=raw`) | 2026-12-30 | 2.1 (infobox), stratégie non datée | Objectifs, trois boss |
| CGW — pages des boss du brutal | https://ffxiv.consolegameswiki.com/wiki/Hecatoncheir_Mastermind , `…/Gogmagolem` , `…/Ouranos` (`action=raw`) | 2026-12-30 | 2.1 | Fiches sans stratégie ; coordonnées de Gogmagolem et d'Ouranos, pas de l'instigateur |
| Gamer Escape — Copperbell Mines, Copperbell Mines (Hard) | https://ffxiv.gamerescape.com/wiki/Copperbell_Mines , `…_(Hard)` (lu par `w/index.php?title=…&action=raw`) | 2026-12-30 | 2.0 / 2.1 (infobox), texte du normal à jour | Quêtes de déblocage, composition, Renforts, parcours du normal, tableaux d'attaques du brutal |
| Thonky — Copperbell Mines, Dungeon Guide | https://thonky.com/final-fantasy-xiv/duties/copperbell-mines | 2026-12-30 | page non datée (cite les Renforts) | Parcours pas à pas, trois boss ; pas de page brutal (404) |
| Icy Veins — Copperbell Mines Dungeon Guide and Loot List | https://www.icy-veins.com/ffxiv/copperbell-mines-dungeon-guide | 2026-12-30 | publié le 2022-04-21 | Mécanique du donjon, trois boss du normal, entrée |
| GameSkinny — FFXIV: Copperbell Mines Hard, trois pages (First Boss, Second Boss, Final Boss) | https://www.gameskinny.com/7jui8/ffxiv-copperbell-mines-hard-guide-first-boss , https://www.gameskinny.com/tips/ffxiv-copperbell-mines-hard-second-boss/ , https://www.gameskinny.com/1bded/ffxiv-copperbell-mines-hard-guide-final-boss | 2026-12-30 | publiés les 2013-12-19 et 2013-12-26 (patch 2.1) | Un boss du brutal par page, indépendant des wikis |
| Lodestone FR — Base de données d'Éorzéa, les deux donjons | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/619923ac984/ , `…/a780ca9b970/` | 2026-12-30 | « Version : mise à jour 7.58 » | Composition, niveau, IL ; ne donne pas la quête de déblocage |
| XIVAPI v2, feuilles BNpcName, Action, Status, EObjName, PlaceName, Map, Quest (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-30 | version de données a6763f1ad063eb10 (7.58x1) | Noms français ; cartes des étages et leur SizeFactor |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/w1d1/01 à `/03`, `…/w1d6/01` à `/03` | 2026-12-30 | même version | Tracé du trajet et des salles, à l'œil |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-30 | 7.58 | Missions 3 et 18 ; quêtes 66196 et 66752 |

Lus mais non repris, parce qu'ils décrivent l'ancienne version du donjon normal : FFXIV Guild, « FFXIV ARR Copperbell Mines Dungeon Guide » (https://ffxivguild.com/ffxiv-arr-copperbell-mines-dungeon-guide-a-realm-reborn/, publié le 2013-07-24) ; Just Push Start (https://www.justpushstart.com/?p=120547, 2013).

Illisibles ou absents : Final Fantasy Wiki sur Fandom (protection Cloudflare), FFXIV Info (`ffxivinfo.com/copperbell-mines-hard`, pas de réponse), Thonky brutal (404), FFXIV Guild brutal (pas de page), Millenium (recherche fermée, 410), FandomSpot (404).

## clochecuivre-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Copperbell Mines (donjon) | les Mines de Clochecuivre | ContentFinderCondition 3 (cache du jeu) |
| Copperbell Mines (Hard) | les Mines de Clochecuivre (brutal) | ContentFinderCondition 18 (cache du jeu) |
| Kottos | Cottos l'irascible | BNpcName 548 |
| Ichorous Ire | ire ichoreuse | BNpcName 554 |
| Ichorous Drip | goutte ichoreuse | BNpcName 11307 |
| Gyges the Great | Gygès l'invulnérable | BNpcName 101 |
| blasting cap (normal) | grenado explosif | BNpcName 555 (ligne voisine de l'ire ichoreuse ; une autre ligne du même nom anglais, 1303, s'appelle « engin explosif ») |
| hecatoncheir stonehauler | hécatonchire hercheur | BNpcName 97 |
| hecatoncheir stonebreaker | hécatonchire brisepierre | BNpcName 1302 |
| spriggan copper copper | spriggan gratte-cuivre | BNpcName 631 |
| Hecatoncheir Mastermind | hécatonchire instigateur | BNpcName 2282 |
| mining dross | rebut des mines | BNpcName 2283 |
| Flambeau | flambo | BNpcName 983 |
| Gogmagolem | Gogmagolem | BNpcName 2285 |
| Biggy | Biggy | BNpcName 2286 |
| shattering cap | bombo éclateur | BNpcName 2287 |
| kindling sprite | élémentaire incandescent | BNpcName 2288 |
| Ouranos | Ouranos | BNpcName 2289 |
| abyss worm | ver abyssal | BNpcName 2290 |
| waymaker bomb | bombe perforatrice | BNpcName 2295, EObjName 2002871 |
| Grand Slam | Grande claque | Action 28545 (Cottos), 28764 (Gygès) |
| Lumbering Leap | Bond soudain | Action 28543, 28544, 28549 |
| Colossal Slam | Coup colossal | Action 28546 (Cottos), 28763 (Gygès) |
| Catapult | Catapulte | Action 28547 |
| Fluid Spread | Dispersion de liquide | Action 28461 |
| Syrup | Sirop | Action 28462 |
| Divide | Mitose | Action 28463 |
| Burst (gouttes ichoreuses) | Éclatement | Action 28465 (ligne voisine de Mitose ; d'autres « Burst » s'appellent « Explosion ») |
| Gigantic Smash | Fracas gigantesque | Action 28760 |
| Gigantic Swing | Swing gigantesque | Action 28762 |
| Self-destruct | Auto-destruction | Action 1680, 1684, 1693 |
| Rockslide | Éboulement | Action 1681 |
| Plaincracker | Brise-plaine | Action 1682 |
| Earthen Heart | Cœur de pierre | Action 1683 |
| Mercurial Strike | Frappe lunatique | Action 1686 |
| Power Attack | Attaque puissante | Action 1687 |
| Impact Roar | Rugissement de choc | Action 1688 |
| Bottomless Desert | Désert sans fond | Action 1838 (et d'autres lignes du même nom) |
| Esuna | Guérison | Action 126 |
| firesand (six-onze pinch of firesand) | amas de 6 onz de poudre | EObjName 2000169, 2000172, 2000179 |
| powder chamber | chambre de la mine | EObjName 2001536 à 2001538 |
| blasting device | détonateur | EObjName 2000170, 2000180, 2001534 |
| improved blasting device | détonateur amélioré | EObjName 2000184, 2002870 |
| tiny key | petite clef | EObjName 2000152, 2000159, 2000178 |
| lift lever | levier du monte-charge | EObjName 2000162 et suivantes |
| sealed blasting door | porte verrouillée | EObjName 2000160, 2000173 |
| crystallized rock | roche cristallisée | EObjName 2002947, 2003150 à 2003154 |
| Western Thanalan | Thanalan occidental | PlaceName 42 |
| The Screaming Dark | Fosse des Hurlements | PlaceName 679 |
| The Crying Dark | Fosse des Désolés | PlaceName 680 |
| Hugubert | Hugubert | ENpcResident 1005524 |

Non trouvés ou non tranchés, donc non nommés dans la fiche :

- *Darkfire*, le nom que CGW donne au feu de l'hécatonchire instigateur : aucune action de ce nom. Les lignes 1679 et 1685, voisines de celles du donjon, s'appellent *Dark Fire III* (« Méga Feu ténébreux »), sans lien prouvé avec ce combat `[?]`.
- Les petites bombes du combat contre Gogmagolem : Gamer Escape et GameSkinny les appellent *Blasting Cap*, CGW « black bombs » ; deux lignes portent ce nom anglais (« grenado explosif », « engin explosif ») et rien de lu ne dit laquelle sert au brutal `[?]`.
- L'altération posée par Attaque puissante : *Slow* (« Lenteur », Status 9) d'après Gamer Escape, « movement speed debuff » (ce serait « Pesanteur », Status 14) d'après GameSkinny `[?]`.
- Le texte français du message « The abyss worm is searching for fodder » : non lu.

Quêtes `[O]` (XIVAPI Quest et cache du jeu) :

- 66196 « Les révoltés de Clochecuivre » (*Into a Copper Hell*), niveau 17, épopée (genre « Chroniques de la 7e ère ombrale »), donnée par Momodi à Ul'dah. Son champ `missions` est vide dans les données : le lien avec le donjon vient des guides (ci-dessous).
- 66752 « Les profondeurs de Clochecuivre » (*Out of Sight, Out of Mine*), niveau 50, donnée par Hugubert à Mor Dhona, prérequis 70058 « L'ultime passe d'armes » (*The Ultimate Weapon*, épopée) ; ouvre la mission « les Mines de Clochecuivre (brutal) » d'après les données.

Cartes `[O]` (XIVAPI Map) : chaque donjon a trois cartes, une par étage, toutes de SizeFactor 200 : `w1d1/01` « Rez-de-sol », `w1d1/02` « 1er sous-sol », `w1d1/03` « 2e sous-sol » pour le normal ; `w1d6/01` à `w1d6/03`, mêmes noms, pour le brutal. Les données ne rattachent à la mission que la première (`w1d1/01`, `w1d6/01`). La carte du 2e sous-sol montre aussi, en estompé, les deux étages du dessus : c'est elle que la fiche prend pour le trajet. Une coordonnée du jeu *c* tombe à (c − 1) × 200 / 100 / 41 × 100 % de l'image, la formule de `tools/cartes.py`.

## clochecuivre-normal

Les Mines de Clochecuivre (*Copperbell Mines*), mission 3 : niveau 17, synchronisé au 20, 4 joueurs (1 tank, 1 soigneur, 2 DPS) `[O]` (Lodestone, cache du jeu).

- Entrée en Thanalan occidental (*Western Thanalan*), 27, 17 `[V]` (CGW, infobox `entrance` ; Icy Veins : « Western Thanalan (x27, y17) » ; Gamer Escape).
- Déblocage : quête d'épopée *Into a Copper Hell* (« Les révoltés de Clochecuivre ») `[V]` (CGW `req-quest`, Gamer Escape `Unlock Quest`, Thonky « unlocked by the level 17 Main Scenario Quest », Icy Veins).
- Renforts (*Duty Support*) possibles `[V]` (CGW `modes = duty support` et tableau des quatre PNJ ; Gamer Escape `Duty Support = x` ; Thonky).
- Trois boss, dans cet ordre : Kottos (Cottos l'irascible), Ichorous Ire (ire ichoreuse), Gyges the Great (Gygès l'invulnérable), le dernier `[V]` (CGW, Thonky, Gamer Escape, Icy Veins).

Parcours :

- Deux mécanismes font avancer : de petites clefs (*Tiny Key*) lâchées par des ennemis, seules à ouvrir certaines portes, et de la poudre (*Firesand*) à ramasser, à mettre dans une chambre (*Powder Chamber*) puis à faire sauter avec un détonateur (*Blasting Device*) pour dégager le passage `[V]` (CGW, Thonky, Icy Veins). La chambre demande deux amas de poudre : le jeu dit « 12 onzes », chaque amas en vaut six `[R]` (CGW, dialogue du jeu recopié ; Thonky : deux sacs à chaque fois).
- Première salle : battre les ennemis, l'un lâche une petite clef ; elle ouvre la porte verrouillée (*Sealed Blasting Door*) ; plus loin, un levier (*Lift Lever*) fait descendre le monte-charge `[V]` (CGW ; Thonky : trois ennemis ; Gamer Escape). Tous les joueurs doivent être dans le monte-charge avant qu'on actionne le levier ; avec les Renforts, les PNJ n'ont pas besoin d'y être `[R]` (Thonky).
- Étage suivant : un chemin étroit avec deux embranchements sans coffre, que la plupart des groupes ignorent `[V]` (CGW : « two branches… generally ignored » ; Thonky : une salle au sud, puis un chemin vers l'ouest, sans coffre). En route, un hécatonchire (*Hecatoncheir Stonehauler*) sort d'un mur `[V]` (Thonky ; Gamer Escape : en 9, 7).
- Cul-de-sac avant le premier boss : deux amas de poudre dans la salle, l'un entre les torches, l'autre en haut du monticule (CGW) ; Thonky place l'un des deux au nord de la salle ; Gamer Escape en situe un près du monte-charge au bout du chemin, puis deux autres sur la plateforme et en haut du tas de charbon (description divergente, non reprise) ; les mettre dans la chambre, puis actionner le détonateur `[V]` pour les deux amas dans la salle, `[R]` pour leur place exacte.
- Après Kottos : un coffre et une petite clef apparaissent ; la clef ouvre la porte voisine ; au bout du passage, un second monte-charge `[V]` (CGW, Thonky, Gamer Escape). Thonky : un coffre dans une niche au nord du monte-charge `[R]`.
- Dernier étage : un croisement ; les deux *Blasting Caps* (grenados explosifs) des salles de l'ouest et de l'est lâchent chacun un amas de poudre ; remplir la chambre, faire sauter `[V]` (CGW : « left and right rooms » ; Thonky : « west and east rooms » ; Gamer Escape). CGW : il faut les attirer séparément, ils abandonnent le combat s'ils quittent leur salle `[R]`.
- Un amas de poudre se ramasse dans le couloir avant le deuxième boss ; après sa défaite, un second apparaît ; on dégage alors le passage suivant `[V]` (CGW, Thonky, Gamer Escape).
- Dernière zone : un coffre facultatif au sud ; aller vers le nord-ouest, où un hécatonchire (*Hecatoncheir Stonebreaker*) sort d'un mur, puis encore au nord-ouest jusqu'au dernier boss `[V]` (Thonky ; Gamer Escape : en 10, 13). CGW : il n'est pas nécessaire d'attirer tous les ennemis `[R]`.
- Positions `[R]` (CGW, pages des boss) : Kottos 12.1, 9.4 ; Ichorous Ire 11.8, 13.5 ; Gyges 9.2, 11.3. Soit, sur l'image de la carte : Kottos vers 54.1 %, 41.0 % (la salle ronde du 1er sous-sol) ; Ichorous Ire vers 52.7 %, 61.0 % et Gyges vers 40.0 %, 50.2 % (les deux salles rondes du 2e sous-sol). Le départ n'est situé par aucune source : la fiche le place dans la salle du rez-de-sol la plus éloignée du monte-charge, par élimination `[?]`.

Kottos (Cottos l'irascible) :

- Grande claque (*Grand Slam*) : gros coup sur le tank (ce que les joueurs appellent un « tankbuster ») ; le tank utilise une action défensive `[V]` (CGW : « Tankbuster. Tanks should use mitigation » ; Thonky : « high-damage attack on the player highest in the enmity list » ; Icy Veins). Icy Veins : annoncée par un grand cercle rouge autour du tank ; le soigneur remonte la vie du tank avant `[R]`.
- Bond soudain (*Lumbering Leap*) : Kottos saute, trois grandes zones circulaires apparaissent ; il ne reste qu'un petit espace sûr `[V]` (CGW : « jump to 3 areas, causing a massive circle AoE… small safe spot at the edge of the arena » ; Thonky : « three large circle attacks, leaving only a small safe space » ; page du boss sur CGW). L'espace sûr est au bord de l'arène `[R]` (CGW). Icy Veins décrit un saut marqué au sol puis plusieurs zones « in random places » `[R]`.
- Coup colossal (*Colossal Slam*) : grande zone en cône, visant un joueur pris au hasard (CGW, Icy Veins) ; en sortir `[V]` (Thonky : « a long cone attack » ; page du boss : cône de la longueur de l'arène).
- Catapulte (*Catapult*) : un rocher lancé sur un joueur pris au hasard, dégâts modérés, sans marque au sol `[V]` (CGW ; Thonky ; page du boss : « untelegraphed »).

Ichorous Ire (ire ichoreuse) :

- Dispersion de liquide (*Fluid Spread*) : gros coup sur le tank `[V]` (CGW : « Tankbuster » ; Thonky : « high-damage attack » sur le premier de la liste d'inimitié).
- Sirop (*Syrup*) : zone circulaire sous un joueur ; en sortir `[V]`. Sous tous les joueurs d'après la page du donjon sur CGW, sous une seule cible d'après la page du boss sur CGW et Thonky `[?]` ; la fiche écrit « sous un joueur », ce que les deux lectures permettent.
- Mitose (*Divide*) : le boss se divise en gouttes ichoreuses (*Ichorous Drips*) réparties dans la salle ; chacune lance Éclatement (*Burst*), une zone circulaire centrée sur elle ; se placer hors des cercles `[V]` (CGW, Thonky, Icy Veins). À partir de 50 % de vie `[R]` (CGW). Les gouttes ne peuvent pas être ciblées `[R]` (Thonky). Gamer Escape : les zones dessinent un Z carré qui passe toujours par le centre `[R]` (seule source ; le schéma de la fiche s'en inspire, à titre indicatif). Icy Veins : c'est la mécanique que le boss répète jusqu'à sa mort `[R]`.

Gyges the Great (Gygès l'invulnérable) :

- Grande claque (*Grand Slam*) : gros coup sur le tank `[V]` (CGW, Thonky, Gamer Escape, Icy Veins).
- Swing gigantesque (*Gigantic Swing*) : très grande zone en anneau centrée sur le boss ; le seul endroit sûr est tout contre lui, sous lui `[V]` (CGW : « move into the boss' hitbox » ; Thonky : « the only safe spot is under the boss » ; Gamer Escape ; Icy Veins).
- Fracas gigantesque (*Gigantic Smash*) : le boss revient au centre ; un cercle autour de lui, plus cinq autres au bord de l'arène ; se placer entre les cercles `[V]` (CGW : « recenter… circle AoE in the center along with 5 more on the outside… safe spots in between » ; Gamer Escape : même description ; Thonky : cercle centré sur le boss, puis d'autres cercles dans la salle un instant plus tard, s'éloigner du boss puis sortir des marques). Icy Veins : l'inverse du Swing, s'éloigner de lui `[R]`.
- Coup colossal (*Colossal Slam*) : zone en cône visant un joueur pris au hasard `[V]` (CGW, Thonky, Gamer Escape).
- La défaite de Gyges valide l'objectif de la quête d'épopée `[R]` (Thonky).

## clochecuivre-brutal

Les Mines de Clochecuivre (brutal) (*Copperbell Mines (Hard)*), mission 18 : niveau 50, IL moyen 48, IL synchronisé à 110, 4 joueurs (1 tank, 1 soigneur, 2 DPS) `[O]` (Lodestone, cache du jeu). Donjon différent du normal : autres boss, autres cartes (`w1d6/01` à `/03`) `[O]` (cache du jeu, XIVAPI). Même entrée que le normal, en Thanalan occidental, 27, 17 `[R]` (CGW, infobox `entrance`).

- Déblocage : quête *Out of Sight, Out of Mine* (« Les profondeurs de Clochecuivre ») `[V]` (CGW `req-quest`, Gamer Escape `Unlock Quest`) ; donnée par Hugubert à Mor Dhona, après *The Ultimate Weapon* `[O]` (données du jeu, voir clochecuivre-noms).
- Pas de Renforts : CGW `modes = command, explorer`, Gamer Escape sans champ `Duty Support` `[V]`.
- Objectifs du jeu : *Clear the Screaming Dark*, *Clear the Crying Dark*, *Defeat Ouranos* `[V]` (CGW, Gamer Escape). Trois boss, dans cet ordre : Hecatoncheir Mastermind (hécatonchire instigateur), Gogmagolem puis Biggy, Ouranos `[V]` (CGW, Gamer Escape, GameSkinny : premier, deuxième, dernier boss).
- Parcours : aucune source lue ne le décrit ; pas de trajet dans la fiche.
- Positions : Gogmagolem 11, 13 et Ouranos 9, 11 `[R]` (CGW, pages des boss, coordonnées entières) ; rien pour l'instigateur. Sur l'image de la carte du 2e sous-sol (`w1d6/03`), une coordonnée entière couvre 4,9 % : Gogmagolem entre 48.8 et 53.7 % en x, 58.5 et 63.4 % en y, ce qui recouvre la grotte que la carte nomme *The Crying Dark* (centre vers 52.5 %, 61.0 %) ; Ouranos entre 39.0 et 43.9 % en x, 48.8 et 53.7 % en y, dans la grande grotte au sable du nord-ouest (centre vers 39.7 %, 50.6 %). Le deuxième objectif (*Clear the Crying Dark*) recoupe la première lecture `[V]`. Pour l'instigateur, la carte du 1er sous-sol (`w1d6/02`) porte l'inscription *The Screaming Dark* le long d'une passerelle étroite et coudée (vers 57.3 %, 43.8 %), et le premier objectif est *Clear the Screaming Dark* : la fiche y place le combat, lecture à l'œil d'une inscription en alphabet éorzéen `[M]`. Recoupement : sur la carte du normal (`w1d1/02`), la même inscription est au même endroit et nomme la salle ronde de Kottos, que CGW situe (12.1, 9.4). Rien ne dit en revanche quelle portion de la passerelle brûle d'abord ni dans quel sens on avance : pas de schéma. L'intervalle d'une coordonnée entière suppose ici une troncature (11 = 11.0 à 12.0) ; avec un arrondi, celui de Gogmagolem irait de 46.3 à 51.2 % et n'atteindrait pas le centre retenu : c'est l'objectif *Clear the Crying Dark* qui tranche.

Hecatoncheir Mastermind (hécatonchire instigateur) :

- Le combat se passe sur une passerelle de bois (« bridge », « wooden track ») `[V]` (CGW, Gamer Escape, GameSkinny). À intervalles, le boss met le feu à une portion de la passerelle, ce qui force le groupe à avancer plus loin `[V]` (CGW : toutes les 45 à 60 secondes, « forcing players to move further down the bridge » ; Gamer Escape : « set fire to the floor behind him and beneath him at set intervals OR when he moves past a certain point » ; GameSkinny : une zone circulaire qui enflamme ensuite une portion, « moving to the next bend before this attack finishes »). Trois portions brûlent en tout, après la troisième il reste très peu de place `[R]` (GameSkinny).
- À chaque embrasement, un flambo (*Flambeau*, une bombe) apparaît au bout du chemin et avance vers le feu : il faut le tuer tout de suite. S'il atteint le sol en feu, ou si on le laisse faire, il explose (Auto-destruction, *Self-destruct*) et tue tout le groupe `[V]` (CGW ; Gamer Escape : « Must be killed ASAP or it will wipe the group » ; GameSkinny : « one-shot anyone it hits »). On peut l'étourdir `[R]` (CGW).
- Autres ennemis : des rebuts des mines (*Mining Dross*), que le tank prend dès le début et qu'on élimine avec des attaques de zone `[V]` (Gamer Escape : trois groupes de trois sur la passerelle ; GameSkinny) ; des hécatonchires de renfort `[V]` (Gamer Escape : « weak adds » `[R]` ; GameSkinny : deux hécatonchires ordinaires après le deuxième embrasement, puis trois rebuts de plus après le troisième `[R]`). GameSkinny : la seule chose qui demande toute l'attention est le flambo `[R]`.
- Gamer Escape : emmener le boss d'un coup au bout de la passerelle déclenche tout à la suite, et plus on est près du bout, plus vite les flambos explosent `[R]` (non repris : conseil pour groupes rodés).

Gogmagolem, puis Biggy :

- Gogmagolem est un géant de pierre piloté par un spriggan ; les attaques des joueurs ne lui font presque rien `[V]` (CGW : « very high defense » ; Gamer Escape : « extremely low damage from player attacks » ; GameSkinny : « isn't killed or tanked directly »). Il va et vient dans la salle sans suivre le tank `[V]` (CGW, Gamer Escape, GameSkinny).
- Le moyen de le blesser : un joueur actionne le détonateur amélioré (*Improved Blasting Device*), ce qui fait apparaître une bombe perforatrice (*Waymaker Bomb*) ; il la ramasse et la pose sur le trajet du boss pour qu'elle explose à son passage `[V]` (CGW, Gamer Escape, GameSkinny). CGW : la poser quand le jeu annonce l'explosion dans 5 secondes `[R]`. Gamer Escape : elle explose environ 15 secondes après son apparition et retire environ 10 % de la vie du boss ; la poser un peu devant lui, « a few seconds in front of the boss » ; le détonateur réapparaît régulièrement du côté est de la salle `[R]`. Un DPS est désigné pour les bombes `[V]` (CGW, GameSkinny).
- Des élémentaires incandescents (*Kindling Sprite*) apparaissent régulièrement et s'en prennent à un joueur au hasard ; l'autre DPS les élimine `[V]` (CGW : au bord de la salle ; Gamer Escape : à des endroits au hasard ; GameSkinny).
- Des bombes apparaissent par trois, près du détonateur (Gamer Escape, CGW) et au centre de la salle (CGW), au hasard d'après GameSkinny, et s'autodétruisent : s'en éloigner `[V]` (CGW, Gamer Escape, GameSkinny).
- Attaques du boss : Éboulement (*Rockslide*), une longue ligne qui vise le joueur que le boss a pour cible, donc le tank `[V]` (Gamer Escape : « long line AoE aimed at the MT » ; GameSkinny : « only targets the individual who has aggro »). Le tank se tient à l'écart du groupe pour que ces attaques ne touchent personne d'autre `[V]` (Gamer Escape : côté ouest, près de la sortie ; GameSkinny : sur les rails, où personne d'autre ne doit rester ; CGW : ne pas se tenir devant le boss). Vers la fin (20 % d'après Gamer Escape, 30 % d'après GameSkinny), une flaque bleue qui blesse tant qu'on y reste apparaît au sol : en sortir `[V]` ; Gamer Escape la nomme *Earthen Heart* (Cœur de pierre) et précise qu'y entrer avec une bombe la fait exploser `[R]` ; GameSkinny l'appelle *Plaincracker* `[?]`. *Plaincracker* (Brise-plaine) : cône à forts dégâts vers le tank d'après CGW, grande zone centrée sur le boss d'après Gamer Escape `[?]` (divergence, non reprise).
- Quand Gogmagolem meurt, le spriggan Biggy apparaît : le tuer, et s'éloigner des très grosses bombes (*Shattering Cap*, bombo éclateur), qui explosent dans un très large rayon `[V]` (CGW, GameSkinny ; Gamer Escape les liste parmi les ennemis). GameSkinny : Biggy est facile à tuer `[R]`. Gamer Escape : une bombe perforatrice restante achève Biggy d'un coup `[R]`.

Ouranos :

- Un ver abyssal (*Abyss Worm*) rôde dans le sable au centre de la salle. Quand le message « The abyss worm is searching for fodder » s'affiche, un joueur ramasse une roche cristallisée (*Crystallized Rock*) au bord de l'arène et la dépose dans le sable `[V]` (CGW, Gamer Escape, GameSkinny). S'éloigner ensuite de la roche `[R]` (CGW). Sinon le ver lance Désert sans fond (*Bottomless Desert*) : tout le monde est attiré au centre et blessé `[V]` (CGW : « heavy damage… can easily lead to a wipe » ; Gamer Escape : « moderate damage » ; GameSkinny).
- Les roches sont en nombre limité et ne réapparaissent pas : n'en donner une que lorsque le message s'affiche `[V]` (Gamer Escape : « Limited resource » ; GameSkinny : « Crystals don't respawn »). Un joueur désigné s'en charge `[V]` (CGW : « make sure someone is on dedicated rock duty » ; GameSkinny) ; un DPS d'après GameSkinny `[R]`. GameSkinny : le tank déplace le boss le long de l'anneau pour raccourcir le trajet vers la roche suivante, sans coller Ouranos à cette roche (« as long as Ouranos is far enough away from the crystal that is next ») `[R]`.
- Frappe lunatique (*Mercurial Strike*) : grande zone centrée sur le boss, qui repousse ; en sortir `[V]` (Gamer Escape ; GameSkinny : la marque centrée sur Ouranos est celle qui repousse ; CGW : « circular AoE attacks »).
- Attaque puissante (*Power Attack*) : zone visant un joueur au hasard ; qui est touché est ralenti, et le soigneur peut retirer cet effet `[V]` (Gamer Escape : « dispelable Slow debuff » ; GameSkinny : « movement speed debuff… healer needs to remove », en priorité sur le joueur qui porte les roches `[R]`). Nom de l'effet : voir clochecuivre-noms. Aucune source ne nomme l'action du soigneur : la fiche écrit Guérison (*Esuna*), l'action des soigneurs qui retire une altération, comme la fiche de Sastasha.
- Rugissement de choc (*Impact Roar*) fait venir un ou deux hécatonchires, qui s'acharnent sur un joueur au hasard ; les tuer vite `[V]` (CGW : on ne peut pas les forcer à changer de cible `[R]` ; Gamer Escape ; GameSkinny : c'est le DPS qui ne porte pas les roches qui s'en charge `[R]`). Gamer Escape : le Rugissement peut être étourdi `[R]`.
- CGW : les joueurs qui ne sont pas tank ne se tiennent pas devant le boss `[R]`.
