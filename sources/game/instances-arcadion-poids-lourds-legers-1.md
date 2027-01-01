# Sources — fiche d'instance : Poids lourds-légers CCA - match 1

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Premier des quatre combats du deuxième palier de l'Arcadion, le raid à 8 joueurs de Dawntrail (niveau 100, patch 7.2). Un seul adversaire, sur une piste de danse carrée de 8 × 8 cases, au bord mortel.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — AAC Cruiserweight M1 | https://ffxiv.consolegameswiki.com/wiki/AAC_Cruiserweight_M1 (`action=raw`) | 2027-01-01 | combat de 7.2 | Déroulé complet du normal |
| CGW — AAC Cruiserweight M1 (Savage) | https://ffxiv.consolegameswiki.com/wiki/AAC_Cruiserweight_M1_(Savage) (`action=raw`) | 2027-01-01 | 7.2, Écho de 20 % à jour | Bord, malus, ordre des répliques ; aucune stratégie |
| CGW — AAC Cruiserweight Tier, AAC Cruiserweight Tier (Savage), Souls under Siege | `https://ffxiv.consolegameswiki.com/wiki/…` (`action=raw`) | 2027-01-01 | à jour de 7.38 | Déblocage, limites de butin |
| Icy Veins — AAC Cruiserweight M1 Normal Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-cruiserweight-m1-normal-raid-guide | 2027-01-01 | mis à jour le 2025-03-27 (7.2) | Attaques et stratégie du normal |
| Icy Veins — AAC Cruiserweight M1 Savage Raid Guide (Lyra) | https://www.icy-veins.com/ffxiv/aac-cruiserweight-m1-savage-raid-guide | 2027-01-01 | mis à jour le 2025-04-07 (7.2) | Stratégie complète du sadique, schémas |
| Gamer Escape — FFXIV Dawntrail Guide: AAC Cruiserweight M1 (Michelle Folts) | https://gamerescape.com/2025/03/29/ffxiv-dawntrail-guide-aac-cruiserweight-m1/ | 2027-01-01 | 2025-03-29 (7.2) | Déroulé du normal, vécu et filmé |
| TheGamer — How To Beat Dancing Green (Jacob Whaling) | https://www.thegamer.com/final-fantasy-14-xiv-cruiserweight-m5n-dancing-green-arcadion-raid-guide-walkthrough/ | 2027-01-01 | 2025-03-27 (7.2) | Normal |
| Game8 — クルーザー級1層（ノーマル）の攻略 | https://game8.jp/ff14/668344 | 2027-01-01 | 7.2 | Normal, en japonais |
| Game8 — クルーザー級零式1層の攻略 | https://game8.jp/ff14/680424 | 2027-01-01 | 7.2 | Sadique, en japonais, d'après une vidéo de « Nukemaru » |
| ffxiv_bossmod, modules RM05NDancingGreen et RM05SDancingGreen | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Dawntrail | 2027-01-01 | 7.2 et suivants | Code d'un outil tiers, lu pour les formes, la taille du ring et l'ordre des attaques |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/ab1b1344b17/ , `…/44ba561a03b/` | 2027-01-01 | 7.58 | Boss, conditions, butin en français |
| Lodestone — notes 7.2, 7.21, 7.25, 7.3, 7.31, 7.35, 7.38, 7.4, 7.41, 7.45, 7.5, 7.51, 7.55 à 7.58 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/3c4910f373e497acd3428c37f6358e341e4cc06d` (7.2), `…/c04405c6cbe8519a0b6c8aa5e4d88a5d447419c9` (7.3), `…/85a6675e2d561446784faae5a43fac4af65554f1` (7.38), `…/fa89e48b03a6bf6deac50a23fdfc39f7df64fb2a` (7.41), `…/2e8a10c44121af50ce86e1b605e10608e15f24d6` (7.45), `…/07320affa7e0fcd9685afcbe54fbf55405b6d822` (7.5) | 2027-01-01 | 7.2 à 7.58 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, TerritoryType, Map, PlaceName, Quest, Action, Status, BNpcName, Item, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/x6r5/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles des attaques, carte |

Parcouru mais non retenu : Eorzean Tavern (https://eorzeantavern.com/m5n-dancing-green/ et `…/m5s-dancing-green/`), qui reprend de près CGW et n'est donc pas compté comme indépendant.

## match1-notes

Notes officielles `[O]` :

- 7.2 : ajout du palier, niveau 100, niveau d'objet 715 ou plus, 8 joueurs, 90 minutes ; il faut d'abord finir la quête « Souls under Siege ». Les coffres donnent des jetons à échanger auprès de Hhihwi, Solution Neuf (X:8.7 Y:13.4) ; un jeton par match et par semaine à la sortie.
- 7.2, sadique (ouvert le 2025-04-01) : niveau d'objet 730 ou plus pour ce match ; accès par l'outil de raid (*Raid Finder*) seulement ; pas deux fois le même job ; il faut parler à Gabbro, Solution Neuf (X:22.3 Y:17.1), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet.
- 7.3 : la limite hebdomadaire sur les récompenses du palier normal est supprimée, sauf pour la récompense de fin du match 4.
- 7.38 : celle du match 4 est supprimée aussi. Sadique : plus de limite par semaine sur les coffres ni sur l'entrée, coffres toujours présents et entiers, accès direct à n'importe quel match.
- 7.41, sadique : l'Écho apparaît, à 10 % (PV, dégâts, soins), dès le début du combat, sans augmenter après une défaite. 7.45 : 15 %. 7.5 : 20 %. Les données actuelles le confirment (InstanceContentBuff 6, 20 au départ, 0 par défaite), et la fiche du Lodestone indique l'Écho « utilisé par défaut ».

Aucune note lue ne retouche les mécaniques de ce combat.

## match1-noms

Missions `[O]` (ContentFinderCondition) : 1019 « Poids lourds-légers CCA - match 1 », niveau 100, IL 715, dans la mission aléatoire des raids normaux ; 1020 « Poids lourds-légers CCA - match 1 (sadique) », niveau 100, IL 730. 8 joueurs, 90 minutes. Plafond d'équipement : `ItemLevelSync` à 0, et la valeur de ParamGrow au niveau 100 (690) est inférieure au minimum demandé ; le plafond réel n'est donc pas établi `[?]`, la fiche n'en parle pas.

Adversaire : l'objectif français est « Vaincre Dancing Green » (InstanceContentTextData 42400), le même dans les deux versions, et la fiche officielle du Lodestone le nomme aussi `[O]`. C'est un nom de scène ; la fiche le donne et ne dit rien du personnage.

Déblocage du normal :

- « L'Enchanteresse électrique » (*The Neoteric Witch*), dernière quête du premier palier, précède « Le mal rongeur d'âme » `[O]`, confirmé par CGW ; Icy Veins : il faut avoir fini le quatrième match des poids mi-lourds `[V]`.
- « Le mal rongeur d'âme » (*Souls under Siege*, 70825), niveau 100, Yaana, Solution Neuf : ouvre le palier `[O]`. Elle ne lance pas encore le combat.
- « Sous les éclairs des stroboscopes » (*The Dancing King*, 70826), Yaana, Locaux de la Société de l'Arcadion : c'est elle qui porte la mission (INSTANCEDUNGEON0 = 30145) `[O]`, confirmé par CGW et Gamer Escape `[V]`. Icy Veins écrit « The Dancing Queen » : erreur de nom.

Déblocage du sadique : aucune quête des données ne porte la mission 30146 (recherche sur QuestParams) `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Gabbro à Solution Neuf `[O]` après « Le loup solitaire » (*The Lone Wolf*, 70830), la quête du quatrième match normal (CGW) ; la note officielle masque le nom de la quête, et Icy Veins écrit par erreur « Light-heavyweight ». La condition « les quatre matchs normaux » repose donc sur CGW seul `[R]`. CGW : aucun sadique antérieur n'est exigé `[R]`.

Carte `[O]` : x6r5/00, « Ring des Chorégraphies endiablées » (*Groovy Ring*), SizeFactor 400. Le carré clair va de 45,1 % à 54,9 % de l'image, soit 50 unités de côté. ffxiv_bossmod donne un ring praticable de 40 unités ; CGW et Icy Veins disent 8 × 8 cases, et les schémas d'Icy Veins montrent ces 64 cases entourées d'une rangée de cases mortelles `[V]`. Une case mesure donc 5 unités.

Ennemis `[O]` (BNpcName) : Dancing Green (13778), danceur batracien (*Frogtourage*, 13779), spot (*spotlight*, 13780).

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Danse le Mia ! | Do the Hustle | 42697, 42698, 42788, 42789, 42869, 42870 | demi-cercle, portée 50 |
| Double pointé & pose | 2-snap Twist | 42197, 42198, 42699 à 42705 | demi-ring, 20 × 40 |
| Quadruple pointé & pose | 4-snap Twist | 42201 et suivants | demi-ring, 20 × 40 |
| Entaille profonde | Deep Cut | 42694, 42695, 42785, 42786 | cône, portée 60 ; ouverture de 45° en normal, 60° en sadique d'après ffxiv_bossmod `[R]` |
| Lève les bras, balance-toi ! | Celebrate Good Times | 42696, 42787 | tout le ring |
| Terrain de danse | Funky Floor | 42741, 42742 | cases |
| Tempo simple | Full Beat | 42750, 42751 | cercle à partager, rayon 6 |
| Tempo quadruple | Quarter Beats | 42843, 42844 | cercle, rayon 4 |
| Tempo octuple | Eighth Beats | 42754, 42755, 42845, 42846 | cercle, rayon 5 |
| Enfer du disco | Disco Infernal | 42745 | tout le ring |
| Roulement de vagues | Ride the Waves | 42743, 42744 | cases |
| Rassemblement des danseurs | Ensemble Assemble | 39472 | — |
| Fièvre de l'Arcadion | Arcady Night Fever | 42757, 42848 | — |
| Alors on danse ! | Let's Dance! | 42772, 39900, 42858 | demi-ring |
| Prends la pose ! | Let's Pose! | 42777, 42778, 42863, 42864 | tout le ring |
| En avant les grenouilles ! | Frogtourage | 42756, 42847 | — |
| Flambée lunaire | Moonburn | 42783, 42784, 42867, 42868 | bande de 40 × 15, soit 8 × 3 cases |
| Programmation : face A / face B | Flip to A-side / B-side | 42880, 42881 | — |
| Doublé / Triple / Quadruple pointé, pose & NUIT DE FOLIE ! | 2, 3, 4-snap Twist & Drop the Needle | 42792 à 42799, 42203 à 42208 | demi-ring |
| Jingle fracassant A / B | Play A-side / B-side | 42883, 42884 | cône / ligne de 50 × 8 |
| Pas extérieur | Inside Out | 42876 | cercle de rayon 7, puis anneau (ordre : IV, ffxiv_bossmod) |
| Pas intérieur | Outside In | 42878 | anneau, puis cercle |
| Bouge de là ! | Get Down! | 42850 à 42853 | cercle de rayon 7, anneau, cône |
| Vague dansante | Back-up Dance | 42871, 42872 | cône, portée 60 |
| Fièvre de l'Arcadion : rappel | Arcady Night Encore | 41840 | — |
| Alors on danse, danse, danse ! | Let's Dance! Remix | 41872 | — |
| Rassemblement final | Frogtourage Finale | 42209 | — |
| Fièvre de la nuit survoltée | Hi-NRG Fever | 42873 | tout le ring, 12 s d'incantation |

États `[O]` (Status) : Enfer du disco (*Burn Baby Burn*, 4460 en normal : il suffit d'être dans la lumière ; 4461 en sadique : il faut y être seul), Pose ratée (*Spotlightless*, 4472), Pose réussie (*In the Spotlight*, 4471), Groove parfait (*Perfect Groove*, 4464), Bombe sonore α et β (*Wavelength*, 4462 et 4463 : deux sons opposés s'atténuent, deux sons identiques ou plus de deux sons font une grande explosion), Libération directionnelle (*Directional Disregard*, 3808), Résistance à Vague dansante réduite (*Frogtourage Fan*, 3998).

Butin (Lodestone) `[O]` : normal, 10 mémoquartz mathématiques et 5 mnémoniques, jetons « Holo-… des poids lourds-légers », parfois le rouleau d'orchestrion « Ride the Rhythm » ; sadique, 15 mémoquartz mnémoniques, un « Registre des poids lourds-légers - tome 1 » et des coffres d'accessoires de niveau d'objet 760.

## match1-normal

CGW = Console Games Wiki, IV = Icy Veins, GE = Gamer Escape, TG = TheGamer, G8 = Game8, BM = ffxiv_bossmod.

- Bord du ring : tue d'un coup (CGW, TG) ; fait saigner (IV). Deux sources contre une ; la fiche dit qu'il « peut tuer » `[V]`, avec cette réserve.
- Lève les bras, balance-toi ! : dégâts sur tout le groupe (les cinq) `[V]`.
- Danse le Mia ! : moitié du ring du côté illuminé (les cinq), celui du bras levé (G8, IV) `[V]` ; rien au sol (CGW) `[R]`.
- Double et Quadruple pointé & pose : deux ou quatre coups, puis un de l'autre côté (les cinq) `[V]` ; les quatre coups sont plus rapprochés (GE, TG, BM) `[V]`.
- Entaille profonde : cône sur chaque tank (les cinq) `[V]`.
- Terrain de danse : damier, cinq coups alternés (CGW, GE, G8 ; IV et TG sans le nombre) `[V]`, cases rouges dangereuses et noires sûres (GE, G8) `[V]`. Tempo simple pendant le damier, à partager (les cinq) `[V]` ; au troisième (CGW) ou au quatrième coup (GE, G8) ; sur un soigneur (IV, GE), sur un joueur au hasard (CGW, TG) : sources divergentes `[?]`, la fiche dit « un joueur », souvent un soigneur.
- Enfer du disco : deux comptes à rebours, quatre lumières, être dans une lumière à la fin (les cinq) `[V]` ; durées de 17 et 35 s (CGW) `[R]` ; les lumières repartent pendant les cinq dernières secondes et finissent entre leurs positions précédentes, dans la version à quatre lumières seulement (GE) `[R]` ; Danse le Mia ! entre les deux (CGW, GE) `[V]`. Échec : dégâts (les cinq), cumul de vulnérabilité (IV, GE), étourdissement (CGW) `[V]`. À plusieurs dans une lumière : permis, d'après le texte de l'état 4460 `[O]`.
- Roulement de vagues : sept colonnes sur huit, vagues de trois rangées, une seconde vague avec une autre colonne sûre (CGW, IV, GE, TG, G8) `[V]` ; espace d'une rangée entre les deux (CGW) `[R]` ; le nord se libère pendant que les vagues descendent encore (G8) `[R]`. Pointé & pose pendant la seconde vague (CGW, GE, G8) `[V]`.
- Fièvre de l'Arcadion : le boss saute au nord (CGW, IV, TG) ; huit grenouilles, dans l'ordre de gauche à droite (CGW, G8) ; le côté désigné est celui qui est frappé (les cinq) `[V]`. Prends la pose ! blesse selon la jauge de groupe *Grooviness* (CGW, TG) ; sans-faute : Groove parfait 20 s (CGW, IV), et de la jauge de transcendance si tout le groupe réussit (CGW, IV) `[V]`. Libération directionnelle pendant ce passage (CGW, IV) `[V]`. Le nom français de la jauge *Grooviness* n'a pas été trouvé : la fiche ne la nomme pas.
- En avant les grenouilles ! : deux grenouilles tracent chacune un rectangle de 8 × 3 cases (GE, CGW, TG, G8, IV) ; la première fois, les deux colonnes du milieu sont sûres (CGW, GE) `[V]`. Tempo octuple : un cercle par joueur, à étaler (IV, GE, TG, G8, BM) `[V]` ; CGW parle d'un marqueur à partager, contre toutes les autres : écarté.
- Damier avec pointé & pose : rester près de la ligne du milieu, traverser d'une case (IV, GE) `[V]`.
- Deuxième Enfer du disco : trois lumières, rectangles et deux pointés (CGW, GE ; IV, TG et G8 sans le détail) `[V]` ; 10 et 44 s (CGW ; GE confirme 10 s) ; viser une lumière hors des rectangles (IV, G8, CGW), mais GE dit qu'on a le temps de sortir la première fois `[R]` ; une ou deux lumières sûres la seconde fois (CGW) `[R]`.
- Ensuite, répétition depuis les huit grenouilles (IV, GE ; CGW sans le détail) `[V]`.

## match1-sadique

IV, G8, CGW, BM comme ci-dessus.

- Bord mortel (CGW, IV) `[V]` ; une zone évitable réduit les dégâts infligés de 25 % pendant 30 s (CGW) `[R]`. Deux équipes de quatre et des paires (IV, G8) `[V]`.
- Entaille profonde : les deux premiers en inimitié, avec saignement (IV, G8) `[V]` ; 12 s (IV) `[R]` ; cônes à ne pas superposer (G8). IV conseille de se tenir ensemble jusqu'au ciblage. CGW (normal) parle de dégâts magiques, IV (sadique) de dégâts physiques : la fiche n'en parle pas.
- Programmation : face A, un cône par rôle ; face B, une ligne à partager sur chaque soigneur (IV, G8, BM) `[V]`. Une autre méthode garde des places fixes valables dans les deux cas (G8) `[R]` : omise.
- Pointés double, triple et quadruple (IV, G8, données) `[V]`.
- Premier Enfer du disco : 23 et 31 s, par groupe de rôles (IV, G8) ; une personne par lumière (G8, IV, état 4461) ; équipes à l'ouest et à l'est, corps à corps près du boss, distance plus loin (IV, G8) ; damier continu et Pas extérieur ou intérieur (IV, G8, BM) `[V]`. L'échec tue (IV) `[R]`. Les places sûres se lisent sur la couleur des quatre cases sous le boss (G8) ou sur la lumière posée sur une case rouge, de son côté (IV) : deux lectures du même damier. La fiche renvoie au groupe pour le détail.
- Une face A ou B est annoncée pendant chacun des deux Enfer du disco, avant le pointé (IV, BM) `[V]`.
- Fièvre de l'Arcadion : cercle puis anneau, huit fois, en commençant dehors (IV, BM) ; un cône par joueur, en alternant DPS et tanks ou soigneurs, répété une fois au même endroit (IV, G8, BM), d'où un neuvième coup de cône (IV) ; tanks et soigneurs au nord, DPS au sud (IV, G8) ; chacun reçoit une bombe (IV, G8) `[V]`. Le rôle visé en premier n'est pas documenté : omis.
- Alors on danse ! avec les bombes : alignement par durée, paires de même durée (IV, G8) `[V]` ; la plus courte au nord (G8) `[R]` ; après une paire réussie, dégâts magiques subis augmentés (G8) `[R]`.
- Roulement de vagues : deux colonnes sûres à trois colonnes d'écart, puis décalage (IV, G8, BM) ; Tempo quadruple et octuple l'un après l'autre (IV, BM) `[V]`. Schéma : colonnes 2 et 5, l'un des motifs de BM ; quatre rangées (G8) `[R]`.
- En avant les grenouilles ! : quatre rectangles, zones sûres nord et sud ou est et ouest (IV, G8, BM) `[V]`. Lecture par les grenouilles du milieu (G8) ou par les deux grenouilles qui s'écartent (IV). Répartition : équipe 1 au nord ou à l'est (IV), au nord ou à l'ouest (G8) ; la fiche dit « convenu ».
- Deuxième Enfer du disco : 9 et 19 s (IV), lumières mobiles (IV, G8), rôles échangés entre lumières et cônes (IV, G8, BM) `[V]`. Une seconde Vague dansante met à terre (G8) `[R]`, cohérent avec l'état 3998. Places du schéma : image d'Icy Veins `[R]`.
- Rappel : sans bombe, quatre directions (IV, G8) ; plus rapide (G8, BM) `[V]`.
- Dernières grenouilles : deux fois deux demi-cercles, puis le boss ; deux fois rectangles et quatre cônes, tanks et soigneurs d'abord ; enfin le boss et deux grenouilles ensemble (IV, G8, BM) `[V]`. Chaque paire laisse sûr un seul des quatre côtés (IV) `[R]`. Ordre de lecture du dernier coup : les grenouilles puis le boss (IV), l'inverse (G8) ; la fiche suit IV.
- Dernier damier : un Tempo, Pas extérieur ou intérieur, l'autre Tempo (IV, G8, BM) `[V]`.
- Fin : deux Lève les bras (IV, BM), puis Fièvre de la nuit survoltée (IV, G8, CGW), vers 10 min 06 s (IV) `[R]`.
