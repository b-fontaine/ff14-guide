# Sources — fiche d'instance : Les Nuées de Brandons et Les Nuées de Brandons (extrême)

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire et ce qu'il devient dans la deuxième partie du combat. La fiche et la note carrefour n'en reprennent que ce que dit nuees-de-brandons-spoiler.

Deux missions du patch 5.2 : « Les Nuées de Brandons » (premier défi facultatif de la série Complainte de Werlyt) et « Les Nuées de Brandons (extrême) ».

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 5.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/7a5be8934cc1cfb4a34ec7c7cbee5a03ee8d62c2 | 2027-01-01 | 5.2 | Ajout des deux missions, accès, missions aléatoires |
| Lodestone FR — 5.21 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/cff99e159939c5c71db069a1f441f50bdabc79fc | 2027-01-01 | 5.21 | Correction : la barrière de l'arène mettait parfois K.-O. |
| Lodestone FR — 5.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/c7292355899ba4a73a772acc2d349cb618657cfa | 2027-01-01 | 5.3 | Extrême dans l'outil de mission ; Écho dans les deux versions |
| Lodestone FR — 5.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/bc8f4a5330e6081e382f2d9a8d6bbee238ce4769 | 2027-01-01 | 5.4 | Extrême : monture plus fréquente, et contre 99 totems |
| Lodestone FR — 6.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/ec1ebd5869e7f913e1e99a3e4f0db60e00c076c2/ | 2027-01-01 | 6.0 | Coffre d'arme adapté au job |
| Lodestone FR — 5.25 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index) | 2027-01-01 | 5.25 à 7.58 | Recherche du nom de la mission et du boss dans chaque note : rien sur les mécaniques |
| XIVAPI v2 (`language=fr` et `en`) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/n4fe/00` | 2027-01-01 | — | Missions, quêtes, actions, effets, carte |
| CGW — Cinder Drift, Cinder Drift (Extreme), Weapon of Choice, Ruby Doomsday | https://ffxiv.consolegameswiki.com/wiki/Cinder_Drift (`action=raw`) | 2027-01-01 | 5.2, retouché depuis | Les deux combats, le déblocage |
| Gamepur — normal | https://www.gamepur.com/guides/how-to-defeat-ruby-weapon-in-cinder-drift-normal-in-final-fantasy-xiv | 2027-01-01 | 5.2, 2020-02-28 | Normal, court |
| Prima Games | https://primagames.com/gaming/final-fantasy-xiv-shadowbringers-cinder-drift-guide-ruby-weapon | 2027-01-01 | 5.2, 2020-02-24 | Normal |
| Game Ranbu (japonais) | https://gameranbu.jp/ff14/ac33460e0700603f0fa1 (normal) ; https://gameranbu.jp/ff14/e7e6a6b8897fa5044107 (extrême) | 2027-01-01 | 5.2, 2020-02-19 et 2020-02-29 | Les deux combats, avec l'ordre des attaques |
| The Balance — guide de Lyra Rose | https://docs.google.com/document/d/1fdLUErAbjETG27cO18d8yV4cKlMBk82Ne08_a32F4wo/mobilebasic | 2027-01-01 | 5.2 | Extrême, complet |
| Attack of the Fanboy | https://attackofthefanboy.com/guides/final-fantasy-xiv-ruby-weapon-extreme-phase-1-guide/ et `…-phase-2-guide/` | 2027-01-01 | 5.2, 2020-02-20 | Extrême ; remercie Lyra Rose : non compté comme indépendant de The Balance |
| GameSkinny | https://www.gameskinny.com/tips/ffxiv-cinder-drift-extreme-raid-guide/ | 2027-01-01 | 5.2, 2020-02-27 | Extrême ; très proche de The Balance, non compté comme indépendant |
| BossmodReborn (code source) | https://github.com/FFXIV-CombatReborn/BossmodReborn — `T05RubyWeapon.cs`, dossier `Ex4RubyWeapon` | 2027-01-01 | 5.2 | Formes et tailles des attaques |

Non lus : Twinfinite (page bloquée), AkhMorning (page absente), Gamer Escape. Non regardées : les vidéos liées par CGW.

## nuees-de-brandons-spoiler

- Titre : non masqué. C'est un nom de lieu, qui ne dit rien de l'histoire, et la base ne le marque pas `SPOILER` ; même choix que pour Castrum Marinum et le Tillac des Cirrus. Le `slug` est celui du titre.
- SPOILER : le boss s'appelle Arme Rubis (*the Ruby Weapon*), BNpcName 9250 `[O]`. Nom masqué (`revelateur`) dans les deux difficultés, par prudence, comme dans les deux autres fiches de la série. La première réplique de la mission (InstanceContentTextData 24050) le nomme ; le jeu n'a pas d'objectif « Vaincre … » `[O]`.
- SPOILER : dans la deuxième partie, le boss devient Nael van Darnus, et ses deux doubles s'appellent « spectre de Nael » (*Raven's Image*, 9254). La fiche écrit « un autre adversaire » et « deux doubles », et ne dit rien de leur identité.
- Attaques décrites sans être nommées, parce que leur nom évoque le boss ou ce personnage : Rayon rubis, Générateur rubis, Sphère rubis, Griffe rubis, Impact de Dalamud, Bradamante (nom de l'arme de ce personnage `[M]`), Dynamo lunaire, Char de fer. Griffes du rapace et Vol du rapace ne sont donnés qu'en français : les noms anglais (*Ravensclaw*, *Ravensflight*) évoquent ce personnage.
- Le totem, les armes et la monture de l'extrême portent un nom révélateur : non repris dans la fiche.
- Les quêtes 69319 et 69378 sont affichées : leurs PNJ et leurs lieux ne dévoilent rien.

## nuees-de-brandons-acces

Missions `[O]` (ContentFinderCondition) :

- 717 « Les Nuées de Brandons » (*Cinder Drift*) : niveau 80, niveau d'objet 455, 8 joueurs, 60 minutes. Dans la mission aléatoire des défis (données et note 5.2).
- 718 « Les Nuées de Brandons (extrême) » (*Cinder Drift (Extreme)*) : niveau 80, niveau d'objet 470, 8 joueurs, 60 minutes. Dans la mission aléatoire des mentors seulement.
- Plafond d'équipement : `ItemLevelSync` vaut 0 pour les deux missions ; la feuille ParamGrow donne 530 au niveau 80, le niveau auquel elles synchronisent `[O]`.
- Renforts ni Adjuration : aucun `[O]`. La feuille DawnContent ne contient ni 717 ni 718.
- « Sans restriction » : permis pour les deux (`AllowUndersized`) `[O]`. Un groupe déjà formé y joue à son vrai niveau ; c'est alors bien plus facile (voir `.kb/game/systemes/defis/lancer-en-recherche-equipe.md`) `[R]`. En extrême, même à un niveau bien plus élevé, le bord mortel et les doubles de couleur comptent encore `[R]` (CGW).

Accès :

- Normal : pendant la quête 69319 « Une bataille en rouge » (*Ruby Doomsday*), niveau 80, officier mhigois, Les Lacs ; (36.4, 31.8) dans la note 5.2. Son paramètre INSTANCEDUNGEON0 vaut 20068, le contenu de la mission 717 `[O]`. Première quête de la série « Complainte de Werlyt » `[O]`.
- Prérequis : la quête d'épopée 69297 « Une menace inattendue » (*Old Enemies, New Threats*) `[O]` (données et note 5.2). Elle suit 69218, dernière quête du 5.1 : c'est donc la première du 5.2 `[V]` (données ; voir aussi `sources/game/instances-tillac-des-cirrus.md`).
- Extrême : quête 69378 « Un chef-d'œuvre de technologie » (*Weapon of Choice*), maquettiste des Forges, Les Lacs ; (11.5, 22.5) dans la note 5.2. Prérequis : 69319 `[O]`. Elle se termine en parlant au PNJ `[R]` (CGW). Le même PNJ ouvre ensuite les extrêmes des deux autres défis de la série, à condition de lui reparler `[R]` (CGW). La quête est donc partagée par trois extrêmes : aucune entrée au catalogue du site, comme pour Castrum Marinum et le Tillac des Cirrus.
- À la sortie, l'extrême passait par l'outil de raid ; depuis la 5.3, par l'outil de mission `[O]`.
- Écho depuis la 5.3 : après un échec survenu au moins 3 minutes après le début, 10 % de plus par échec, jusqu'à 50 % en normal ; 5 %, jusqu'à 25 % en extrême `[O]`. Les données (InstanceContentBuff) donnent les mêmes pas de 10 et de 5.
- Récompense de l'extrême : un totem par victoire, dix pour une arme, auprès de C'intana, Mor Dhona (22.7, 6.7) `[R]` (The Balance ; Game Ranbu pour le totem). Monture plus fréquente depuis la 5.4, qui l'échange aussi contre 99 totems `[O]`.
- Aucune mécanique changée depuis la sortie dans les notes : les guides de février 2020 restent valables. La 5.21 a seulement corrigé des K.-O. au contact de la barrière de l'arène `[O]`.

Carte : les territoires 897 et 912 n'ont pas de carte dans les données (Map 0) `[O]`. Le fichier `n4fe/00` existe pourtant dans XIVAPI : un cercle centré, d'environ 80 pixels de rayon sur 2048, soit 20 unités du jeu, comme chez CGW et BossmodReborn `[V]`. Le site n'accepte pas une carte que le jeu ne rattache pas à la mission : la fiche n'a donc pas de `salle`, et ses schémas n'ont pas de fond. Échelle des schémas : une unité vaut 2, l'arène est un cercle de rayon 40 et le rouge au-delà est le mur.

Actions `[O]` (rayon, longueur et largeur en unités du jeu ; numéros normal / extrême) :

| Anglais | Français | Numéros | Forme |
|---|---|---|---|
| Stamp | Piétinement sévère | 19143 / 19203 | une cible |
| Optimized Ultima | Ultima magitek | 19112 / 19134 ; fin : 19113 / 19245 (15 s) | toute l'arène |
| Flexiclaw | Flexigriffes | 19090 | |
| Ravensclaw | Griffes du rapace | 19091 / 19148 | cercle, rayon 8 |
| Spike of Flame | Explosion de feu | 19092, 19093 / 19149, 19150 | cercles, rayon 8 et rayon 6 |
| Liquefaction | Sables mouvants | 19094 / 19151 | |
| Undermine | Griffe souterraine | 19095 / 19152 | |
| Helicoclaw | Héliogriffes | 19097 ; explosions 19098, 19714, 19715 / 19155, 19716, 19717 | cercles, rayon 6 |
| Ruby Ray | Rayon rubis | 19142 / 19202 | bande de 40, largeur 17 |
| High-powered Homing Lasers | Lasers autoguidés surpuissants | 19141 / 19160 | cercle, rayon 6 |
| Homing Lasers | Lasers autoguidés | 19139 / 19158 | cercle, rayon 6 |
| Ruby Dynamics | Générateur rubis | 19104 / 19209 | anneau (intérieur 8,5 pour BossmodReborn) |
| Ravensflight | Vol du rapace | 19105, 20073, 20074 / 20075 à 20080 | bande, largeur 20 ; avec griffe, 30 |
| Magitek Bit ; Magitek Ray | Éjection de drones ; Laser magitek | — / 19153 ; 19154 | bande de 45, largeur 2 |
| Ruby Sphere ; Burst | Sphère rubis ; Explosion | — / 19146 ; 19147 | cercle, rayon 4 ; rayon 6 |
| Cut and Run | Ruée de griffes | — / 19205 à 19208 | bande, largeur 15 ; cônes, rayon 15 |
| Magitek Charge | Éthéroplasma magitek | — / 19156 | dégâts selon la distance |
| Meteor Project | Projet Météore | 19114 | |
| Dalamud Impact | Impact de Dalamud | 19118, 19119 / 19211, 19212 | toute l'arène |
| Negative Personae | Ipséité négative | 19133 | |
| Meteor Stream | Rayon météore | 20071 / 20072 | cercle, rayon 4 |
| Ruby Claw | Griffe rubis | 19135, 19136 / 19199, 19200 | une cible, cinq coups |
| Magitek Comet ; Landing | Comète magitek ; Chute de Météore | 19120 ; 20011 | dégâts selon la distance |
| Magitek Meteor | Météore magitek | 19121, 19122 / 19184 | toute l'arène, sauf à l'abri |
| Burst | Éclats cosmique / Explosion | 19124 / 19186 | cercle, rayon 8 ; rayon 6 |
| Mark II Magitek Comet | Comète magitek II | 19126 | |
| Bradamante | Bradamante | 19132 / 19191 | bande de 40, largeur 6 |
| Outrage | Indignation | 19144 / 19204 | toute l'arène |
| Lunar Dynamo ; Iron Chariot | Dynamo lunaire ; Char de fer | — / 20144 ; 20145 | anneau de 5 à 22 ; cercle, rayon 9 |
| Greater Memory | Expansion mémorielle | — / 19197 | |
| Negative Affect | Affect négatif | — / 19192 | |
| Change of Heart | Changement émotionnel | — / 19196 | |
| Negative Aura | Aura négative | — / 19198 | à ne pas regarder |
| Meteor Mine | Météore explosif | — / 20105 | |
| Screech | Éclat de voix | — / 19182 | recul (10 pour CGW et BossmodReborn) |

Effets `[O]` (Status) : Chute encaissée (*Atlas*, 2206), qui met K.-O. quand elle se termine ; Fureur (*Pall of Rage*, 2210) et Angoisse (*Pall of Grief*, 2211), qui annulent les coups portés au double de la même couleur. Actions de rôle `[O]` : Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559).

## nuees-de-brandons-normal

Mission 717. CGW, Gamepur, Prima Games et Game Ranbu concordent sur l'essentiel ; BossmodReborn et les données donnent les formes.

- Arène ronde de 20 unités de rayon, sans vide ni bord mortel dans la première partie `[R]` (CGW).
- Piétinement sévère : gros coup sur le tank ; Ultima magitek : coup sur tous `[V]`.
- Griffes du rapace : huit fissures, longues et courtes en alternance ; un cercle éclate sous le boss et un au bout de chaque fissure `[V]` (CGW, Prima Games). Endroit sûr : contre le mur, derrière une fissure courte `[V]` (CGW et Attack of the Fanboy, pour l'extrême ; mêmes rayons dans les données). Longueurs 18 et 10 unités, positions des fissures dans BossmodReborn `[R]`.
- Ensuite Sables mouvants (monter sur une fissure) ou Griffe souterraine (s'en éloigner) `[V]`. Au hasard pour CGW ; les sables d'abord pour Game Ranbu, le plus souvent pour Prima Games : la fiche dit « l'une ou l'autre ». Rester dans le sable tue `[V]`.
- Rayon : large bande devant le boss, qui se tourne vers un joueur au hasard `[V]`.
- Héliogriffes : trois spirales partent du boss, les explosions les suivent ; attendre au bord, puis rentrer quand elles sont passées `[V]` (CGW, Prima Games). Place exacte : entre deux lignes pour CGW, au bout d'une ligne pour Prima Games `[?]` ; la fiche suit CGW.
- Lasers autoguidés surpuissants : deux marques de partage, sur les soigneurs pour Game Ranbu, au hasard pour CGW `[?]` ; quatre et quatre `[V]`.
- Vol du rapace : plusieurs charges d'un bord à l'autre, dans l'ordre des marques `[V]`. La dernière passe souvent par le milieu `[R]` (Prima Games).
- Anneau : toute l'arène sauf contre le boss, puis Lasers autoguidés sur chacun : s'écarter `[V]`.
- Version longue d'Ultima magitek en fin de partie : tue tout le monde `[V]` (CGW, Game Ranbu).
- Point de reprise au début de la deuxième partie `[V]` (CGW, Gamepur).
- Ipséité négative : deux doubles à tenir loin l'un de l'autre, un par tank ; à tuer vite `[V]`. Rayon météore sur les quatre DPS ; cinq coups de suite sur chaque tank `[V]`. Puis grosse attaque sur tous `[V]`. Le code de BossmodReborn prévoit aussi en normal les effets de couleur de l'extrême ; aucun guide n'en parle : non repris `[?]`.
- Comète magitek : quatre rochers tombent, plus on est près, plus on a mal. Se tenir au centre `[V]` (CGW, Gamepur) ; au bord, entre deux, pour Prima Games. Puis se cacher derrière un rocher quand le météore tombe au centre `[V]`. Les rochers éclatent après coup, rayon 8 : données et BossmodReborn `[R]` ; aucun guide du normal n'en parle.
- Vol du rapace : rester hors des premiers trajets, puis se replacer `[R]` (Prima Games).
- Comète magitek II : quatre repères glissent selon des flèches ; un joueur sous chacun, qui ne peut plus agir ; les autres cassent les comètes `[V]`. Une comète manquée : échec du groupe (CGW), énormes dégâts (Prima Games) ; la fiche dit « énormes dégâts ». Un tank sur deux d'entre elles, et casser d'abord celles des autres `[R]` (CGW).
- Bradamante : deux longues lignes `[V]`.
- Fin : Indignation en boucle `[V]` ; Rayon météore sur les DPS, puis sur les quatre autres `[V]` (Game Ranbu, Gamepur). Limite de temps à la troisième chute `[R]` (CGW).
- Positions des schémas : exemples `[?]`.

## nuees-de-brandons-extreme

Mission 718. Trois sources écrites séparément : CGW, The Balance (Lyra Rose) et Game Ranbu. Attack of the Fanboy et GameSkinny suivent The Balance.

- Piétinement sévère : l'effet laissé (50 secondes pour CGW) impose un échange de tanks `[V]`.
- Éjection de drones : quatre drones au bord, lignes sur des joueurs au hasard `[V]` (cinq pour CGW : la fiche dit « quatre »). Héliogriffes deux fois de suite `[V]`.
- Huit places fixées d'avance, une par direction `[V]`. Longues fissures en + ou en × selon les fois `[V]` (The Balance, Game Ranbu). Joueur dont la direction a une fissure longue : se décaler d'une place (Game Ranbu, pour le +), ou rester au milieu de la fissure (Attack of the Fanboy) `[?]` ; la fiche retient le décalage.
- Sables mouvants : un joueur par fissure, départ de la pointe, trois boules lâchées en avançant vers le centre `[V]`. Griffe souterraine : les fissures restent en feu et coupent l'arène en quatre ; deux joueurs par quart `[V]`. Une boule touchée explose `[V]`. Au second passage, c'est l'attaque qui n'est pas encore venue `[V]`.
- Premier Vol du rapace : centre sûr, sables au bord. Marque de griffe : le boss sort une griffe et frappe bien plus loin de ce côté. Marque de tourbillon : sables et sol sûr s'échangent `[V]`. Ordre : griffe puis tourbillon `[V]`. La griffe suit le sens du boss : il faut lire la dernière flèche d'avance `[V]` (CGW, BossmodReborn). Second : bord sûr d'abord, tourbillon puis griffe `[V]` (CGW, Game Ranbu).
- Anneau et deux marques de partage sur les soigneurs, deux groupes de quatre contre le boss ; puis Ruée de griffes, chacun un cercle, quatre joueurs le long de chaque côté, contre le mur `[V]`. Puis deux charges aux bords gauche et droit, dégâts selon la distance : revenir vers la ligne du milieu `[V]` (CGW, Game Ranbu, Attack of the Fanboy).
- Ultima longue de 15 secondes : tue tout le monde `[V]`. Le boss ne meurt pas avant de la lancer, il la commence sous 5 % `[R]` (The Balance).
- Deuxième partie : point de reprise, le bord de l'arène tue `[V]`.
- Jauge à 100 ; chaque double ou comète détruit en retire 50 ; si elle n'est pas à 0 à la fin du compte à rebours, tout le groupe meurt `[V]` (The Balance, Game Ranbu, CGW pour le principe).
- Ipséité négative : effet orange (Fureur) ou bleu (Angoisse) ; frapper le double de l'autre couleur `[V]`. Les tenir aux deux bords opposés ; trop proches, ils se renforcent `[V]`.
- Anneau de 5 à 22 et cercle de rayon 9 avec recul, au hasard sur chaque double `[V]`. Point sûr pour les deux : bord sud pour The Balance, nord pour Game Ranbu ; les deux conviennent d'après les tailles. Ne pas aller au centre `[V]` (CGW, Game Ranbu).
- Affect négatif : deux têtes reliées à des DPS, à mener dans le double de l'autre couleur ; un joueur touché, explosion sur tous `[V]`. Rayon météore sur les DPS en même temps, puis cinq coups sur chaque tank `[V]`.
- Changement émotionnel : les couleurs s'échangent, tout le monde change de cible `[V]`. Un double mort : les effets disparaissent `[V]` (CGW, The Balance).
- Aura négative : ne pas regarder l'adversaire `[V]`.
- Météore explosif : numéros de 1 à 8, un rocher par direction, dans le sens des aiguilles d'une montre depuis le nord ; le huitième un peu plus près du centre `[V]`. Deux rochers trop proches (10 unités pour CGW) : tout le groupe meurt `[V]`.
- Éclat de voix : se faire pousser derrière le huitième, ou annuler le recul et se placer derrière `[V]` ; départ « à mi-chemin » : calcul d'après une poussée de 10 unités et un rocher à 13 du centre, qu'aucun guide n'écrit `[?]`, signalé dans la fiche (phase étiquetée `R`) ; s'éloigner aussitôt, les rochers éclatent `[V]`.
- Comète magitek II : deux comètes, une par tank ; les DPS les cassent l'une après l'autre ; deux fois Bradamante, à viser loin des tanks `[V]`. Lieux d'arrivée : est et ouest (The Balance), sud-ouest et nord-est (Game Ranbu) `[?]` : la fiche dit « de deux côtés opposés ».
- Fin : Indignation en boucle, Rayon météore, puis la dernière chute tue tout le monde `[V]`.
- Positions des schémas : exemples `[?]`.
