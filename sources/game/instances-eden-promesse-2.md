# Sources — fiche d'instance : deuxième combat de La Promesse d'Éden

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Deuxième des quatre combats du dernier palier d'Éden, le raid à 8 joueurs de Shadowbringers (niveau 80, patch 5.4). Un seul adversaire, dans une arène carrée sans mur.

**`SPOILER`** : ce fichier nomme le combat, le boss, l'arène, des quêtes de la série et leurs PNJ. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Eden's Promise: Litany | https://ffxiv.consolegameswiki.com/wiki/Eden's_Promise:_Litany (`action=raw`) | 2027-01-01 | combat de 5.4 | Attaques du normal, quête, butin |
| CGW — Eden's Promise: Litany (Savage) | https://ffxiv.consolegameswiki.com/wiki/Eden's_Promise:_Litany_(Savage) (`action=raw`, image « E10S Shadow Servant ») | 2027-01-01 | 5.4, Écho de 20 % à jour | Déroulé complet du sadique, un schéma |
| CGW — Eden's Promise, Eden's Promise (Savage) | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | à jour de 5.57 | Déblocage, limites de butin |
| TheGamer — Litany guide, normal (Andrea Shearon) | https://www.thegamer.com/final-fantasy-14-litany-guide-normal/ | 2027-01-01 | 2020-12-12 (5.4) | Normal |
| Digital Trends — E10 raid guide, normal | https://www.digitaltrends.com/gaming/ffxiv-e10-normal-guide-edens-promise-litany-shadowkeeper/ | 2027-01-01 | 5.4 | Normal |
| Game Ranbu — エデン再生編【2層】 | https://gameranbu.jp/ff14/7775f792a6e98d789885 | 2027-01-01 | 2020-12-23 (5.4) | Normal, en japonais, dans l'ordre |
| Game Ranbu — エデン零式 再生編【2層】 | https://gameranbu.jp/ff14/9a88604760549e5050e9 | 2027-01-01 | 2020-12-23 (5.4) | Sadique, en japonais : ordre, placements |
| Wipe Co. — Shadowkeeper (E10S) | https://sites.google.com/view/wipe-co/edens-promise/e10s | 2027-01-01 | 5.4 | Sadique : page de groupe, placements (texte seul, ses images n'ont pas été lues) |
| cactbot, e10n et e10s (chronologies) | https://github.com/quisquous/cactbot/tree/main/ui/raidboss/data/05-shb/raid | 2027-01-01 | 5.4 et suivants | Outil tiers, lu pour l'ordre des attaques |
| ffxiv_bossmod, module E10Shadowkeeper | https://github.com/awgil/ffxiv_bossmod/blob/master/BossMod.Modules/Shadowbringers/Raid/E10Shadowkeeper.cs | 2027-01-01 | 5.4 et suivants | Outil tiers, normal seul : formes, taille de l'arène, recul, tours |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/aafa2130da3/ , `…/efd7884c5da/` | 2027-01-01 | 7.58 | Conditions d'accès, description |
| Lodestone — notes 5.4, 5.5, 5.57, 5.58, 6.0 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/230f6e0af3536f9a40654d783c8c2f1094131070` (5.4), `…/6526ce95a595e8a557b55736f85f19687dc11883` (5.5), `…/4f379e06b6471c55ea02f138b6ada581b088ab2e` (5.57), `…/20c842781ec0a2ebd7a2ad2510e8849372cb139e` (5.58), `…/bdd208b52ddababad086dc9679e96a8412962edf` (6.0) | 2027-01-01 | 5.4 à 6.0 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, DawnContent, Map, Quest, Action, Status, BNpcName, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/n4ga/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Non lu : Prima Games et Gamepur (erreur 403), et les vidéos citées par les guides. Les notes des autres patchs n'ont pas été relues pour ce combat ; l'état actuel est lu dans les données et sur la fiche du Lodestone, à jour de 7.58.

## eden2-notes

Notes officielles `[O]` :

- 5.4 : ajout du palier, niveau 80, niveau d'objet 485 ou plus, 8 joueurs, 90 minutes. Les coffres donnent des jetons à échanger auprès de Ghul Gul, Amh Araeng (X:26.6 Y:16.4), ou de Yhal Yal, Eulmore (X:10.0 Y:11.5) ; un jeton par combat et par semaine à la sortie.
- 5.4, sadique : niveau d'objet 505 ou plus pour ce combat ; outil de raid (*Raid Finder*) seulement ; il faut parler à Lewrey, Amh Araeng (X:26.8 Y:16.4), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet.
- 5.5 : fin de la limite par semaine sur les récompenses du normal (sauf la fin du quatrième combat).
- 5.57, sadique : deux coffres toujours présents, plus de limite par semaine ni sur les coffres ni sur l'entrée, accès direct à n'importe quel combat du palier ; Écho à 10 %. 5.58 : Écho à 15 %. 6.0 : Écho à 20 % (PV, dégâts, soins), sans hausse après une défaite ; l'outil de raid ne liste plus que les contenus de la 6.0 et des fatals ; les missions de 5.x acceptent l'option « Sans restriction » (*Unrestricted Party* ; `AllowUndersized` à vrai pour ce combat).
- Aucune des notes lues ne retouche les mécaniques de ce combat.

État en 7.58 `[O]` : les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `WeekRestriction` à 0 ; en sadique, InstanceContentBuff 6 (20 au départ, 0 par défaite). Le champ `ReqInstance` du sadique vaut encore 30098, le premier combat sadique du palier : la note 5.57 annonce pourtant l'accès direct ; la fiche suit la note, et le rôle actuel de ce champ n'est pas connu `[?]`.

## eden2-noms

Missions `[O]` (ContentFinderCondition) : 747 « La Promesse d'Éden - Litanie » (*Eden's Promise: Litany*), instance 30099, niveau 80, IL 485, dans la mission aléatoire des raids normaux ; 748, la même « (sadique) », instance 30100, IL 505. 8 joueurs, 90 minutes. Ne pas confondre avec 749 et 750 (instances 30097 et 30098), le premier combat du palier, malgré leur numéro plus grand. Pas de Renforts : aucune ligne de DawnContent ne cite ces missions. Plafond d'équipement : `ItemLevelSync` à 0, mais le niveau 80 plafonne à 530 (ParamGrow, `ItemLevelSync`).

Adversaire : « Vaincre le roi de l'Ombre » (*Defeat the Shadowkeeper*, InstanceContentTextData 26400, BNpcName 9769), le même dans les deux versions `[O]`. `SPOILER` : la description officielle raconte d'où vient ce combat et qui l'a voulu.

Ce que la fiche tait ou masque :

- le titre de la mission et le nom du boss, masqués par les champs prévus ;
- la quête « Une ombre du passé » (*Shadows of the Past*, 69513), son PNJ (Gaïa) et son lieu (Le Grand Vide) ;
- le nom de l'arène, « Château de Ganlag » (*Laxan Loft*) ;
- les attaques dont le nom contient un mot du nom du boss. Décrites sans être nommées : « Trône de l'Ombre », « Hurlement de l'Ombre », « Cape de l'Ombre », « Ombre du roi », « Ordre royal », « Serviteur de l'Ombre », « Ombres croissantes », « Immersion abyssale », « Fendoir ombral ». Abrégées entre guillemets, sans l'anglais : « Nova » (de la pleine-ombre), « Fracas », « Taillade », « Déchaînement », « Éruption », « Orbes », « Marais » (tous « ombral » ou « ombrale » en entier). « Implosion ombrale » et « Giga taillade ombrale » deviennent « l'attaque à la tache sombre » ;
- le repère au sol, une ombre, que la fiche appelle « tache sombre » ; les ombres du boss et des joueurs, « doubles » ou « copies ».

Déblocage du normal :

- La série commence par « Le vrai visage du premier reflet » (*In the Middle of Nowhere*, 68791), un soldat zélé, Cristarium, après « Porteurs d'ombre » (69190, la dernière quête d'épopée de la 5.0) `[O]`.
- « Quand nous en aurons fini » (*Empty Promise*, 69511), Yalfort, Amh Araeng, demande « Le temps de l'émancipation » (*Worlds Apart*, 69329, même PNJ, après la fin du deuxième palier) et « Rémanences de cristal » (*Reflections in Crystal*, 69318, fin de l'épopée 5.3) `[O]`.
- 69512 « Nuage à l'horizon » porte la mission 30097 (premier combat), 69513 « Une ombre du passé » la 30099 (celui-ci), 69514 la 30101 puis la 30103 ; chacune demande la précédente `[O]`. CGW nomme la même quête pour ce combat `[V]`. Game Ranbu en nomme une autre en japonais : non vérifié, sans effet sur la fiche.

Déblocage du sadique : aucune de ces quêtes ne porte la mission 30100 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Lewrey `[O]`, après « Le jardin de l'espoir » (*Where I Belong*, 69515), la quête qui suit le quatrième combat normal (CGW ; enchaînement dans les données) `[V]`.

Carte `[O]` : n4ga/00, SizeFactor 400, un carré clair centré de 199 pixels, soit 9,7 % de l'image. CGW et ffxiv_bossmod donnent une arène de 40 unités de côté `[V]`, qui ne ferait que 160 pixels à cette échelle : le dessin est plus grand que l'arène, sans explication connue `[?]`. La fiche cale le dessin sur les schémas par le côté du recadrage ; sortir de l'arène tue (CGW), « bord mortel » (Digital Trends) `[V]`.

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° (normal ; sadique) | Forme |
|---|---|---|---|
| Nova de la pleine-ombre | Deepshadow Nova | 22245, 22247 ; 22334, 22336 | toute l'arène |
| Implosion frontale / dorsale | Forward / Backward Implosion | 22196 / 22199 | demi-cercle de 70, affiché |
| Implosion ombrale frontale / dorsale | Forward / Backward Shadow Implosion | 22197 / 22200 | demi-cercle de 70, affiché |
| Implosion | Implosion | 22255, 22258, 22268 à 22274 (sadique) | demi-cercle de 70, non affiché |
| Ombres croissantes ; Ombre du roi | Spawn Shadow ; Shadow Warrior | 22230, 22242 ; 22311, 22329 | — |
| Entrailles de l'agonie | Barbs of Agony | 22233 ; 22314 | demi-cercle de 70, non affiché |
| Immersion abyssale | Fade to Shadow | 22234 ; 22315 | — |
| Cape de l'Ombre | Cloak of Shadows | 23313 ; 23315, 23316 | cercle, rayon 20 ; en sadique, 7,5 s puis 12,5 s d'incantation |
| Trône de l'Ombre | Throne of Shadow | 22215 ; 22295 | cercle, rayon 16 ; affiché en normal seulement |
| Fracas ombral | Umbra Smash | 23467, 22228 ; 23466, 22308 | un joueur, quatre coups |
| Taillade ombrale | Shadow's Edge | 22229 ; 22309 | ligne de 50, large de 8 |
| Déchaînement ombral | Darkness Unleashed | 22310 (sadique) | cercle, rayon 8, à partager |
| Giga taillade droite / gauche | Right / Left Giga Slash | 22190 / 22193 | demi-cercle de 70, affiché |
| Giga taillade ombrale droite / gauche | Right / Left Shadow Slash | 22191 / 22194 | demi-cercle de 70, affiché |
| Giga taillade | Giga Slash | 22249, 22252, 22260 à 22266, 22281, 22285 (sadique) | demi-cercle de 70, non affiché |
| Porte du néant ; Pulsation du néant | Voidgate ; Void Pulse | 22237, 22238 ; 22324, 22325 | tours |
| Porte du néant amplifiée | Voidgate Amplifier | 23503 (sadique) | tours |
| Hurlement de l'Ombre | Distant Scream | 22214 ; 22294 | recul, toute l'arène ; affiché en normal seulement |
| Éruption ombrale | Shadowy Eruption | 22239 à 22241 ; 22326 à 22328 | cercle, rayon 6, affiché |
| Fendoir ombral | Shadow Cleave | 22296, 22297 (sadique) | un cône par joueur |
| Double sort ; Frappe putréfiante ; Explosion putréfiante | Dualspell ; Blighting Blitz ; Blighting Burst | 22330 à 22333 (sadique) | partage ; cercle, rayon 6 |
| Ordre royal ; Fauchage silencieux | Shadowkeeper ; Swath of Silence | 22304, 22298 (sadique) | cône de 8 |
| Serviteur de l'Ombre | Shadow Servant | 22276 (sadique) | — |
| Orbe ombral ; Feu ombral ; Flamme ombrale | Umbral Orbs ; Shadefire ; Flameshadow | 22320 à 22323 (sadique) | cercles, rayon 6 |
| Marais ombral | Pitch Bog | 22305, 22306 (sadique) | cercle, rayon 6 |
| Chaînes de rupture ; Chaînes d'union | Shackled Apart ; Shackled Together | 23468 ; 22318 (sadique) | liens |
| Arc fatal | Doom Arc | 22337, 22338 (sadique) | toute l'arène, 10 s d'incantation |

États `[O]` : « Double sombre » (*Shadowed*, 2423), « Serviteur de l'Ombre » (*Servant of Shadow*, 2419 à 2422), « Chaînes de rupture » (2424), « Chaînes d'union » (2425), « Résistance au tranchant réduite » (*Slashing Resistance Down*).

Compétences de joueur `[O]` : Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559), Provocation (*Provoke*, 7533).

Butin : normal, 20 mémoquartz poétiques (`FinalBossCurrencyA`) et des jetons d'équipement ; sadique, 30 mémoquartz poétiques `[O]`, un livre et deux coffres d'équipement de niveau d'objet 530 pour la tête, les mains ou les pieds (CGW) `[R]`.

## eden2-normal

CGW = Console Games Wiki, TG = TheGamer, DT = Digital Trends, GR = Game Ranbu, CB = cactbot, BM = ffxiv_bossmod. « Les quatre » : CGW, TG, DT et GR.

- Nova : dégâts sur tous (les quatre) `[V]`.
- Implosion frontale ou dorsale : moitié avant ou arrière (les quatre, BM) `[V]`. Version à l'ombre : le boss tourne le dos à l'ombre (CGW, GR) ; ne pas regarder où il est tourné (TG, GR sadique) `[V]` ; la zone orange s'affiche trop tard (TG) `[R]`.
- Trois ombres du boss, une reliée, puis des sauts ; se mettre derrière elle (CGW, TG, GR, DT qui admet aussi les côtés) `[V]`. Sens des sauts : horaire (CGW), l'un ou l'autre (GR) : la fiche ne donne pas de sens. Seule la reliée frappe (les quatre) `[V]`.
- Deux coins explosent, aller vers un coin libre (TG, DT, GR ; CGW plus court) `[V]`. Aucune source ne dit clairement si les deux coins sont toujours opposés (« coins opposés » pour se mettre à l'abri, TG) : pas de schéma.
- Le boss se lève : cercle autour de lui (les quatre) `[V]`, sans incantation visible (CGW, GR) `[V]`.
- Quatre coups sur le tank, chacun réduit sa résistance, puis une ligne (les quatre) `[V]`, 6 à 7 s après le dernier coup (CB : 11,5 s après le premier) `[R]`. Échange des tanks : conseillé (TG, DT), inutile (CGW) : la fiche dit « pas obligatoire ».
- Giga taillade : moitié du côté nommé (les quatre), celle de la main qui tient l'épée (GR) `[V]` ; tourner la caméra vers l'ombre (GR) `[R]` ; que la droite du boss soit alors celle de l'écran se déduit de sa position, dos à l'ombre, et CGW donne la même méthode pour les copies du sadique.
- Tours : trois, deux joueurs chacune (CGW, TG, GR, BM) `[V]` ; perte de vie dedans (TG, GR) `[V]` ; le tank principal reste dehors (GR) `[R]` ; malus de dégâts si une tour est incomplète, CGW ne dit pas pour qui `[R]`.
- Recul : du centre, sur toute l'arène, après la disparition de l'épée (GR, CGW, DT) ; au milieu (DT), près du boss (TG), ou l'annuler (TG, DT) `[V]` ; dégâts sur tous (CGW) `[R]`. 12 unités (BM) `[R]`, bord à 20 : au contact du boss (rayon 6,3), on sortirait de l'arène, d'où « au centre, sous le boss » (calcul).
- Éruption après les ombres qui sautent : un cercle sous chacun (GR), sous l'équipe (TG), sous quatre joueurs (DT) ; se grouper puis sortir (TG, GR) `[V]`. La fiche dit « les joueurs ».
- Deux ombres dans la même incantation, la seconde vers 70 % (GR), même attaque (DT), 3,1 s entre les deux coups (CB) `[V]`.
- Immersion et Implosion ensemble, les deux à moins d'une seconde d'écart (GR, CB) `[V]`.
- Deuxième série de tours, puis Giga taillade 3,1 s après l'explosion (CB ; DT, GR sans la durée), puis Éruption et deux ombres (GR, CB) `[V]`.
- Après la ligne sur le tank : Éruption sur tous, puis trois cercles de suite sur quatre joueurs (GR), trois fois le même groupe, le dernier posé près du boss à cause du recul (DT) `[V]`. Puis le combat boucle (TG, DT, CB) `[V]`.
- CGW situe les attaques enchaînées à partir de la moitié des PV ; CB montre la première double taillade juste avant le recul `[R]`.

Schémas : la place de l'ombre qui frappe et celle de la tache sont des exemples `[?]`.

## eden2-sadique

CGW, GR, CB comme ci-dessus ; WC = Wipe Co. « Les trois » : CGW, GR et WC.

- Places d'horloge (les trois) `[V]` : tanks au nord et au sud, soigneurs à l'ouest et à l'est, DPS entre eux (macro de GR) `[R]`.
- Implosion : tête (ou gueule qui luit) pour l'avant, queue pour l'arrière ; l'ombre donne le dos (les trois) `[V]`. Giga taillade : côté de l'épée, même règle (les trois) `[V]`. Trône : explosion non affichée (CGW, WC, données) `[V]`.
- Fracas : quatre coups, invulnérabilité possible, échange après le quatrième ; puis ligne ou partage, le premier tank hors du partage (CGW, WC ; GR pour les attaques) `[V]`. Quatre fois dans le combat (CB, CGW) `[V]`.
- Fendoir : un cône de 30° par joueur, une ombre reste à la place de chacun ; les dégâts reçus par l'ombre vont au joueur ; l'ombre frappe son joueur s'il s'approche (CGW ; WC ; GR pour la dispersion) `[V]`.
- Double sort : trois partages sur un soigneur, six ombres numérotées, deux par numéro (les trois) `[V]`.
- Ordre royal : les ombres passent derrière leur joueur et frappent devant elles 3 s après ; grouper au centre, puis sortir (CGW, WC) `[V]`.
- Serviteur : tanks et soigneurs ou DPS, puis les autres ; 9 s, 2 s d'immobilité ; la copie tourne le dos à l'ombre ; le boss lui-même ne frappe pas ; méthode de la caméra (CGW) ; placement vers l'extérieur (GR, CGW ; la page de WC renvoie à une image non lue) `[V]`. Les flèches du schéma suivent l'image de CGW pour l'épée à droite, à cela près que les rôles y sont donnés en exemple.
- Orbes : deux violets pour les tanks, deux groupes orange à partager à trois (les trois) `[V]` ; malus de dégâts de 30 s à moins de trois (CGW) `[R]`. Recul d'environ 15 unités, annulable (CGW, WC) `[V]`.
- Quatre ombres, quatre sauts dans un sens et un cinquième libre (CGW ; GR : deux places sûres possibles dès que le lien apparaît) `[V]` ; derrière la bonne, en face de son orbe (CGW, WC) `[V]`.
- Immersion : traînées droites d'abord, courbes ensuite (les trois), 5 s entre les deux (CB) ; une Implosion condamne une moitié (les trois) ; un quart de tour (CGW, WC) `[V]`. Les traînées de même forme mènent à des coins opposés (CGW) `[R]`.
- Quatre Implosions de suite, même sens, quatre côtés (CGW, WC ; GR plus court), 3,1 s entre les coups (CB) `[V]`.
- Tours et Serviteur : premières tours aux points cardinaux, en même temps que les copies ; secondes en diagonale, 3 s avant (CGW, WC) `[V]`.
- Marais : une mare par joueur, au bord (CGW, GR ; WC : hors du milieu) `[V]` ; la toucher crée une ombre (CGW) `[V]` avec WC. Puis orbes et recul, deux Implosions (les trois) `[V]`.
- Chaînes de rupture : tanks et soigneurs au nord, DPS au sud (GR, WC) `[V]` ; CGW met une paire de chaque côté. Liens retirés après la première explosion (CGW, WC) `[V]`. Orbe : avec le placement nord et sud, celui de sa répartition habituelle (WC) ; CGW dit « le plus proche », ce qui ne vaut que pour son propre placement : écarté.
- Mares puis quatre Giga taillades (les trois) ; huit tours, quatre proches aux points cardinaux et quatre loin en diagonale (CGW) ; toucher sa mare, dos à une tour éloignée, puis une tour proche (CGW, WC) `[V]`. Laisser les ombres dans les tours éloignées est la méthode de WC ; CGW laisse le choix.
- Éruption, quatre tours proches en diagonale, Chaînes d'union : DPS dans la tour suivante, leur partenaire les rejoint (WC ; CGW laisse choisir qui bouge) `[V]`.
- Fin : Fracas, Orbes et recul, trois Nova, Arc fatal de 10 s (les trois, CB) `[V]`. Combat de 11 min 20 s (WC) `[R]`.

Schémas : places des tours, des ombres et des joueurs indicatives `[?]` ; les cercles des coins sont centrés sur les coins de l'arène, rayon des données (20) ; CGW écrit 15.
