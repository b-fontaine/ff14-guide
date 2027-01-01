# Sources — fiche d'instance : troisième combat de La Promesse d'Éden

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Troisième des quatre combats du dernier palier d'Éden, le raid à 8 joueurs de Shadowbringers (niveau 80, patch 5.4). Un seul adversaire, dans une arène ronde sans mur.

**`SPOILER`** : ce fichier nomme le combat, le boss, sa créature et des quêtes de la série. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Eden's Promise: Anamorphosis | https://ffxiv.consolegameswiki.com/wiki/Eden's_Promise:_Anamorphosis (`action=raw`) | 2027-01-01 | combat de 5.4 | Attaques du normal, quête, butin |
| CGW — Eden's Promise: Anamorphosis (Savage) | https://ffxiv.consolegameswiki.com/wiki/Eden's_Promise:_Anamorphosis_(Savage) (`action=raw`, images) | 2027-01-01 | 5.4, Écho de 20 % à jour | Déroulé complet du sadique, trois schémas |
| CGW — Eden's Promise, Eden's Promise (Savage), Patch 5.4, Patch 5.5 | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | à jour de 5.58 | Déblocage, limites de butin |
| Prima Games — Eden's Promise: Anamorphosis guide (Tim McDonald) | https://primagames.com/gaming/final-fantasy-xiv-edens-promise-anamorphosis-guide | 2027-01-01 | 5.4 | Normal |
| Gamepur — How to beat Eden's Promise: Anamorphosis (Normal) (Chanel Ferguson) | https://www.gamepur.com/guides/how-to-beat-edens-promise-anamorphosis-normal-in-final-fantasy-xiv | 2027-01-01 | 2020-12-15 (5.4) | Normal |
| Game Ranbu — エデン再生編【3層】 | https://gameranbu.jp/ff14/e9b05c0d9bb950d768bf | 2027-01-01 | 2020-12-23 (5.4) | Normal, en japonais, dans l'ordre |
| Game Ranbu — エデン零式 再生編【3層】 | https://gameranbu.jp/ff14/301376a800e951300a3a | 2027-01-01 | 2020-12-23 (5.4) | Sadique, en japonais : ordre, placements |
| Wipe Co. — Fatebreaker (E11S) | https://sites.google.com/view/wipe-co/edens-promise/e11s | 2027-01-01 | 5.4 | Sadique : page de groupe, placements |
| cactbot, e11n et e11s (chronologies et alertes) | https://github.com/quisquous/cactbot/tree/main/ui/raidboss/data/05-shb/raid | 2027-01-01 | 5.4 et suivants | Outil tiers, lu pour l'ordre des attaques |
| ffxiv_bossmod, module E11Fatebreaker | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Shadowbringers/Raid | 2027-01-01 | 5.4 et suivants | Outil tiers, normal seul : formes, taille de l'arène, distance des reculs |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/ada07e3d029/ , `…/b890b8c68d5/` | 2027-01-01 | 7.58 | Boss, butin en français |
| Lodestone — notes 5.4, 5.41, 5.5, 5.55, 5.57, 5.58, 6.0, 6.01, 6.1, 6.2 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/230f6e0af3536f9a40654d783c8c2f1094131070` (5.4), `…/6526ce95a595e8a557b55736f85f19687dc11883` (5.5), `…/4f379e06b6471c55ea02f138b6ada581b088ab2e` (5.57), `…/20c842781ec0a2ebd7a2ad2510e8849372cb139e` (5.58), `…/bdd208b52ddababad086dc9679e96a8412962edf` (6.0) | 2027-01-01 | 5.4 à 6.2 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, DawnContent, Map, Quest, Action, Status, BNpcName, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/n4gb/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Non lu : la page de Tuufless sur ce combat (erreur 404), Digital Trends (pas de réponse) et les vidéos citées par les guides. Les notes 5.45 et postérieures à 6.2 n'ont pas été relues pour ce combat ; l'état actuel est lu dans les données et sur la fiche du Lodestone, à jour de 7.58.

## eden3-notes

Notes officielles `[O]` :

- 5.4 : ajout du palier, niveau 80, niveau d'objet 485 ou plus, 8 joueurs, 90 minutes, inscription seul possible par l'outil de mission. Quête demandée : « Empty Promise ». Les coffres donnent des jetons à échanger auprès de Ghul Gul, Amh Araeng (X:26.6 Y:16.4), ou de Yhal Yal, Eulmore (X:10.0 Y:11.5) ; un jeton par combat et par semaine à la sortie.
- 5.4, sadique : niveau d'objet 510 ou plus pour ce combat ; outil de raid (*Raid Finder*) seulement ; il faut parler à Lewrey, Amh Araeng (X:26.8 Y:16.4), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet.
- 5.5 : fin de la limite par semaine sur les récompenses du normal (sauf la fin du quatrième combat). Correction d'affichage sur ce combat : l'icône de l'état « Prey » restait après la fin de l'effet.
- 5.57, sadique : deux coffres toujours présents, plus de limite par semaine ni sur les coffres ni sur l'entrée, accès direct à n'importe quel combat du palier ; Écho à 10 %. 5.58 : Écho à 15 %. 6.0 : Écho à 20 % (PV, dégâts, soins), sans hausse après une défaite ; l'outil de raid ne liste plus que les contenus de la 6.0 et des fatals ; les missions de 5.x acceptent l'option « Sans restriction » (*Unrestricted Party*, Addon 10008 ; `AllowUndersized` à vrai pour ce combat).
- Aucune des notes lues ne retouche les mécaniques de ce combat.

État en 7.58 `[O]` : les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `HighEndDuty` à faux, `WeekRestriction` à 0 ; en sadique, InstanceContentBuff 6 (20 au départ, 0 par défaite). Le champ `ReqInstance` du sadique vaut encore 30098, le premier combat sadique du palier : la note 5.57 annonce pourtant l'accès direct ; la fiche suit la note, et le rôle actuel de ce champ n'est pas connu `[?]`.

## eden3-noms

Missions `[O]` (ContentFinderCondition) : 751 « La Promesse d'Éden - Anamorphose » (*Eden's Promise: Anamorphosis*), niveau 80, IL 485, dans la mission aléatoire des raids normaux ; 752, la même « (sadique) », IL 510. 8 joueurs, 90 minutes. Pas de Renforts : aucune ligne de DawnContent ne cite ces missions. Plafond d'équipement : `ItemLevelSync` à 0, mais le niveau 80 plafonne à 530 (ParamGrow, `ItemLevelSync`).

Adversaire : « Vaincre le Sabreur de destins » (*Defeat the Fatebreaker*, InstanceContentTextData 26013, BNpcName 9707), le même dans les deux versions, et la fiche du Lodestone le nomme aussi `[O]`. `SPOILER` : la description officielle raconte d'où il vient, et les guides disent à qui il ressemble.

Ce que la fiche tait ou masque :

- le titre de la mission et le nom du boss, masqués par les champs prévus ;
- la quête « Une promesse pour l'éternité » (*Voice of the Soul*, 69514), son PNJ (Ryne) et son lieu (Cœur d'Éden) ; les PNJ des deux quêtes précédentes (Gaïa) ;
- le nom de l'arène, « Prison d'Eulmore » (*Bygone Gaol*) ;
- la créature, « demi-Gukumatz » (*Demi-Gukumatz*), et son attaque « Serpent éternel » (*Ageless Serpent*) : la fiche dit « une créature » ;
- « Zone de destruction » (*Blasting Zone*), « Arc de choc » (*Bow Shock*) et « Charge perçante » (*Solemn Charge*), qui rappellent à qui il ressemble : décrits sans être nommés. L'arme du boss n'est pas précisée.

Déblocage du normal :

- La série commence par « Le vrai visage du premier reflet » (*In the Middle of Nowhere*, 68791), un soldat zélé, Cristarium, après « Porteurs d'ombre » (69190, la dernière quête d'épopée de la 5.0) `[O]`, confirmé par la base (`game.extensions.shadowbringers.deblocages`) `[V]`.
- « Quand nous en aurons fini » (*Empty Promise*, 69511), Yalfort, Amh Araeng, demande « Le temps de l'émancipation » (*Worlds Apart*, 69329, même PNJ, après la fin du deuxième palier) et « Rémanences de cristal » (*Reflections in Crystal*, 69318, fin de l'épopée 5.3) `[O]`, confirmé par CGW `[V]`.
- 69512 « Nuage à l'horizon » ouvre la mission 30097 (premier combat), 69513 « Une ombre du passé » la 30099 (deuxième), 69514 la 30101 (celui-ci) puis la 30103 (quatrième) ; chacune demande la précédente `[O]`. CGW nomme la même quête pour ce combat `[V]`.

Déblocage du sadique : aucune de ces quêtes ne porte la mission 30102 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Lewrey `[O]`, après « Le jardin de l'espoir » (*Where I Belong*, 69515), la quête qui suit le quatrième combat normal (CGW ; enchaînement dans les données) `[V]`.

Carte `[O]` : n4gb/00, SizeFactor 400, un disque clair centré, de rayon 3,9 % de l'image, soit 20 unités. CGW et ffxiv_bossmod donnent la même taille `[V]` ; aucun mur, tomber tue (CGW) `[R]`.

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Halo luminescent | Burnished Glory | 22096, 22180 ; 21801 (fin) | toute l'arène ; 10 s d'incantation pour la dernière |
| Frappe brûlante | Burnt Strike | 22060, 22062, 22064, 22083, 22085, 22098, 22100, 22102, 22137, 22139, 22141 | ligne de 80, large de 10 ; affichée au sol en normal seulement |
| Explosion brûlante | Blastburn | 22061, 22084, 22099, 22138 | recul (feu) |
| Combustion totale | Burnout | 22063, 22086, 22101, 22140 | même ligne, large de 20 (foudre) |
| Lame étincelante | Shining Blade | 22065, 22103, 22142 | cercle, rayon 6 (lumière) |
| Percée illuminée | Bound of Faith | 19224, 19225, 19227, 22104, 22107, 22111, 22143, 22146 | un joueur |
| Flammes du péché / Éclair du péché / Lumière du péché | Sinsmoke / Sinsmite / Sinsight | 22067, 22069, 22071 et suivants | cercle de 6 (feu) / un joueur, ou cercle de 6 après Rupture élémentaire / cercle de 6, ou cône |
| Marque de conflagration | Mortal Burn Mark | 22072, 22114, 23496 | toute l'arène |
| Marquage fatal | Powder Mark | 22094, 22178 | un joueur |
| Marque explosive | Burn Mark | 22095, 22179 | cercle, rayon 10 |
| Cercles rituels | Turn of the Heavens | 22073, 22074, 22122, 22123 | — |
| Flammes de Lumière | Brightfire | 22075, 22076, 22124, 22125 | cercle, rayon 5 ou 10 |
| Percée céleste ultime | Shifting Sky | 22079 à 22082, 22133, 22134 | — |
| Turbulence magique | Resounding Crack | 22093, 22152 | cône de 270° |
| Tourbillon magique | Resonant Winds | 22153 | anneau (sadique) |
| Invisibilité prismatique | Prismatic Deception | 22077, 22130 | — |
| Zone de destruction | Blasting Zone | 22078, 22132 | ligne de 50, large de 16 |
| Rupture élémentaire | Elemental Break | 22115, 22116, 22118, 22120 | un cône par joueur |
| Quatre portails | Right of the Heavens | 22126, 22127 | — |
| Éclat | Bright Pulse | 22128, 22129 | ligne de 50, large de 10 ou de 22 |
| Percée infernale ultime | Sundered Sky | 22135, 22136 | — |
| Multi-taillade magique | Cycle of Faith | 22154, 22162, 22170 | — |

États `[O]` : « Marque explosive » (*Powder Mark*, 2451), « Marque de conflagration » (*Mortal Powder Mark*), « Entraves flottantes » (*Floating Fetters*, « tout déplacement est impossible »).

Compétences de joueur `[O]` : Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559), Provocation (*Provoke*, 7533), Sprint (*Sprint*, 3). D'après ClassJobCategory, Portée de bras va aux tanks et aux DPS physiques, Stoïcisme aux soigneurs et aux DPS magiques.

Butin (Lodestone) `[O]` : normal, 20 mémoquartz poétiques et des jetons « … antique de la Promesse » ; sadique, 30 mémoquartz poétiques, un « Codex de la Promesse - Tome 3 » et deux coffres avec l'équipement « des lendemains édéniques », niveau d'objet 530 (jambes dans le premier ; tête, mains ou pieds dans le second).

## eden3-normal

CGW = Console Games Wiki, PG = Prima Games, GP = Gamepur, GR = Game Ranbu, CB = cactbot, BM = ffxiv_bossmod. « Les quatre » : CGW, PG, GP et GR.

- Couleur du boss : rouge pour le feu, bleu pour la foudre (CGW, GP, PG, GR) `[V]`. Halo luminescent : dégâts sur tous (les quatre) `[V]`.
- Frappe brûlante : feu, recul après la ligne, se coller à la ligne (CGW, PG, GP) ou revenir au centre dès le coup (GR) ; foudre, second coup plus large, se tenir loin dès le début (CGW, PG, GP, GR) ; l'ordre des deux premières est aléatoire (CB) `[V]`. Recul de 12 unités (BM), annulable (GP) `[R]` : depuis le bord de la ligne, on finit à 17 unités du milieu, l'arène en fait 20.
- Percée illuminée : feu, à partager ; foudre, forts dégâts répétés sur le joueur relié (CGW, GP, GR) `[V]`. GR dit que la foudre vise un soigneur ; les autres, un joueur : la fiche dit « un joueur ».
- Marquage fatal : coup lourd, puis explosion de rayon 10 (les quatre, données) `[V]`, au bout de 12 s (CGW), 14 s (CB) ou 15 s (PG). L'autre tank reprend le boss avec Provocation (GP) `[R]`.
- Cercles rituels : neuf cercles ; ceux de la couleur du boss explosent plus large, aller du côté de l'autre couleur (CGW, PG, GR) `[V]`. GP écrit l'inverse : isolé et contraire aux alertes de CB pour le sadique, écarté. Aucune source lue ne donne la place exacte des cercles en normal : pas de schéma.
- Percée céleste ultime : recul depuis le centre (les quatre), annulable (GP, GR) `[V]` ; puis cône de 270° de la créature, se mettre derrière (les quatre, données) `[V]` ; puis deux doubles, foudre puis feu (GR, CB ; les autres sans l'ordre) `[V]`.
- Lumière : ligne, puis un cercle sous chacun (les quatre) `[V]` ; lien, cercle autour du joueur relié puis dégâts sur tous (GP, GR, BM) `[V]`. CGW situe la lumière après la moitié des PV du boss ; GR et CB la placent après la première grande attaque combinée.
- Invisibilité prismatique : trois doubles invisibles de loin (les quatre) ; se mettre du côté extérieur du premier ou du dernier (CGW, GR), à côté de l'un d'eux (GP) `[V]`. Sprint conseillé (GR) `[R]`. Mort immédiate selon PG, qui n'en est pas sûr : omis.
- Suite : Halo, Marquage fatal avec Cercles rituels, deux lignes, Halo, puis la même chose avec une ligne et un lien ; le combat boucle (CB) ; GR donne le même début `[V]`. La marque explose avant les cercles (CB, GR) `[V]`.

Schémas : la place des doubles dans le brouillard est un exemple `[?]`, vérifié par le calcul : avec trois lignes larges de 16, les deux places dessinées restent libres. La direction de la créature est un exemple.

## eden3-sadique

CGW, GR, CB comme ci-dessus ; WC = Wipe Co. « Les trois » : CGW, GR et WC.

- Places d'horloge (les trois) `[V]` : tanks au nord et au sud, soigneurs à l'est et à l'ouest, DPS entre eux (CGW, GR) `[V]`. Les attaques ne sont pas affichées (CGW ; aucune zone au sol dans les données) `[V]`.
- Rupture élémentaire : un cône par joueur, puis feu, à deux ; foudre, écartés ; lumière, trois groupes sur les soigneurs et le tank principal (les trois) `[V]`. CGW et WC prennent les DPS d'un même côté avec le soigneur de ce côté ; les tanks ensemble, au nord (GR, WC) `[V]`.
- Frappe brûlante : feu, recul de 15 unités, annulable ; foudre, largeur du disque sombre du centre (CGW, WC) ; lumière, cercles invisibles 3 s plus tard (CGW ; GR, WC sans la durée) `[V]`. Un quart de tour autour du boss (CGW) `[R]`.
- Percée illuminée : feu, tous sur lui ; foudre, deux cônes de 120° sur les deux joueurs les plus proches, tanks de chaque côté, au nord (GR, WC) ; lumière, le joueur relié seul, puis une explosion sur tous par joueur touché (les trois) `[V]`. Dégâts répétés pendant 8 s (CGW) `[R]`. Cible : un soigneur ou un DPS (CGW) `[R]`.
- Halo luminescent : saignement de 15 s, réduit par les protections posées pendant l'incantation (CGW) `[R]` ; saignement aussi chez GR et WC `[V]`. Marquage fatal : échange des tanks (les trois, CB) ; explosion au bout de 18 s (CGW), 19 s (CB) `[V]`.
- Cercles rituels, première fois : toujours en feu, cercles bleus à l'est, trois places sûres (CGW, WC ; GR et CB pour la couleur) `[V]`. WC met le second tank dans la troisième place, CGW avec le groupe : la fiche donne les deux.
- Percée céleste ultime : bleus à l'est, rouges à l'ouest, aller à l'opposé de la couleur du boss ; pied de la créature mortel, anneau qui laisse libre un disque de rayon 10 ; foudre et tanks au nord, feu et groupe au sud (les trois) `[V]` ; puis foudre et feu (les trois, CB) `[V]`.
- Quatre portails : lignes larges de 10 ou de 22 (données) ; trois places sûres, dont une au centre pour le groupe, le tank marqué au bord (CGW, WC ; GR plus court) `[V]`.
- Percée infernale ultime : se faire pousser entre les portails de la couleur du boss, puis courir à l'opposé ; lien rouge partagé, lien de lumière seul (les trois, CB) `[V]`. Place des deux liens : le rouge au centre dans le schéma de CGW, le lien de lumière au centre chez GR : la fiche dit de convenir. WC et GR tournent dans le sens inverse des aiguilles d'une montre : flèches du schéma.
- Pied de la créature : rayon 5 mesuré sur le plan de CGW ; il couvre presque toute la place du centre, dont il reste un petit morceau (CGW) `[R]`.
- Trois doubles : lumière, foudre, feu (les trois, CB), la lumière en face du feu (CGW) `[V]`. Place de départ à mi-chemin entre deux directions, au bord (CGW) `[R]` ; WC attend plus près du centre.
- Cercles rituels, deuxième fois, avec Rupture élémentaire : places au bord près des cercles sûrs, quatre places près du centre si le boss est rouge (CGW) ; placements (WC, GR) `[V]`. Les centres des cercles du schéma sont mesurés sur l'image de CGW : 15 unités du milieu, un bleu au centre `[R]`.
- Quatre portails avec un lien, feu ou lumière : tank marqué et joueur relié chacun à une place du bord (CGW, WC ; GR) `[V]`.
- Invisibilité prismatique : huit doubles, trois lèvent leur arme, jamais deux face à face ; courir au centre en sautant, celui d'en face suit, deux joueurs restent (les trois) ; deux fois (CGW, WC, CB) `[V]`.
- Multi-taillade magique : trois séries, une par élément, ordre variable (les trois, CB) ; ligne vers la place du tank principal (CGW ; WC : toujours nord-sud) ; garder les protections pour les deuxième et troisième Halo (CGW) `[V]`.
- Fin : Halo, puis un Halo de 10 s d'incantation qui tue le groupe (les trois, CB) `[V]`. Combat de 11 min 30 s (WC) `[R]`.

Schémas : la place des doubles et celles des joueurs sont indicatives `[?]` ; les portails suivent l'image de CGW, les largeurs viennent des données.
