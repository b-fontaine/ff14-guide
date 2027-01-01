# Sources — fiche d'instance : La base militaire des Pantins

SPOILER : ce fichier nomme le dernier boss, ses deux formes, la quête qui ouvre le raid et des attaques évocatrices. La fiche masque le boss et laisse les autres noms de côté ; la note ne les écrit pas.

Compilé le 2027-01-01, état du jeu : patch 7.58. Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le raid date du patch 5.3 (août 2020). Aucune note lue ne dit qu'un de ses combats a été retouché depuis. Rien n'a été vérifié en jeu.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — base de données, page de la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/889b8d8cfa4/ | 2027-01-01 | 7.58 | Officiel : boss, butin, conditions |
| Lodestone FR — notes de la mise à jour 5.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/c7292355899ba4a73a772acc2d349cb618657cfa | 2027-01-01 | 5.3 | Officiel : ajout du raid, accès, composition, butin |
| Lodestone FR — notes 5.4, 5.5, 6.5, 7.0, 7.2 | liste : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 5.4 à 7.2 | Officiel : voir `pantins-patchs` |
| Lodestone FR — toutes les autres notes de 5.31 à 7.58 | même liste | 2027-01-01 | 5.31 à 7.58 | Officiel : cherchées sur « Pantins » et « YoRHa » ; rien sur le contenu du raid |
| Console Games Wiki (CGW) — The Puppets' Bunker | https://ffxiv.consolegameswiki.com/wiki/The_Puppets%27_Bunker (texte brut, `action=raw`) | 2027-01-01 | page actuelle | Les quatre boss |
| Digital Trends — Puppets' Bunker raid guide | https://www.digitaltrends.com/gaming/ffxiv-5-3-puppets-bunker-raid-guide-all-strats/ | 2027-01-01 | 13 août 2020 (5.3) | Les quatre boss, en phrases |
| Millenium — Guide de la base militaire des Pantins | https://www.millenium.org/guide/372709.html | 2027-01-01 | 13 octobre 2020 (5.3) | En français ; même texte en anglais : https://us.millenium.gg/guide/19648.html |
| Millenium — Comment débloquer la base militaire des Pantins | https://www.millenium.org/guide/372588.html | 2027-01-01 | 9 octobre 2020 (5.3) | Quêtes de la série |
| FF14予習室 (Rueka) | https://ru-eka.com/archives/6874 | 2027-01-01 | 17 avril 2021 (5.5) | En japonais, avec captures : tous les boss ; les miniplans des captures situent trois combats |
| Tofu Games | https://tofu-games.com/ff14-ar-11/ | 2027-01-01 | non daté | En japonais : tableau de toutes les attaques |
| ゲマジョライフ (Gemajo) | https://gemajolife.net/ff14/ff14kouryaku/4174 | 2027-01-01 | 12 août 2020, revu le 8 juillet 2022 | En japonais : tous les boss et les ennemis entre eux |
| ゲーム乱舞 (Gameranbu) | https://gameranbu.jp/ff14/f50ed75d3c0d36c0e849 | 2027-01-01 | 26 août 2020 (5.3) | En japonais : ordre des attaques de chaque boss |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, Map, MapMarker, ParamGrow, Quest, BNpcName, Action, Status (fr, en) | https://v2.xivapi.com/api/ | 2027-01-01 | version courante | Noms français, objectifs, cartes, formes et durées des attaques |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/n4r2/01 à `/04` | 2027-01-01 | même version | Quatre cartes, 2048 × 2048 |

Non lu : Gamer Escape (contrôle anti-robot), Twinfinite (page bloquée). La page de Game8 trouvée ne parle pas de ce raid. Les vidéos n'ont pas été regardées.

## pantins-noms

Noms officiels lus dans XIVAPI v2 `[O]`.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| The Puppets' Bunker | La base militaire des Pantins | ContentFinderCondition 736 |
| Word about Komra / We Can Rebuild Her | Rencontre en noir et blanc / Les Gogg en goguette | Quest 69207, 69488 |
| Everything You Know Is Wrong (SPOILER) | Le réveil de 2P | Quest 69489 |
| 813P-operated aegis unit | 813P : avec unité rempart | BNpcName 9642 |
| 724P / 767P / 772P-operated superior flight unit (A-lpha / B-eta / C-hi) | 724P / 767P / 772P : avec module de vol renforcé [A-lpha / B-êta / C-hi] | BNpcName 9364, 9617, 9618 |
| 905P-operated heavy artillery unit | 905P : avec unité terrestre lourde | BNpcName 9650 |
| the Compound / Compound 2P (SPOILER) | agglomérat de pantins / 2P : amalgame | BNpcName 9646, 9644 |
| Firing Order: Anti-personnel Laser | Ordre de tir : lasers antipersonnels | Action 20621 ; 20624 (rayon 3) |
| Maneuver: Beam Cannons | Attaque : canons à particules chargés | Action 20595 (12 s) ; 20596 à 20598 (éventails) |
| Maneuver: Collider Cannons | Attaque : canons à particules rotatifs | Action 20603 à 20605 ; 20606 (éventail) |
| Firing Order: Surface Laser | Ordre de tir : lasers terrestres | Action 20622 ; 20626 (rayon 4) |
| Aerial Support: Swoop / Flight Path | Soutien aérien : assaut / Manœuvre d'assaut | Action 20690 / 20620 (60 sur 10) |
| Maneuver: Refraction Cannons | Attaque : canons à particules défléchissants | Action 20607, 20608 ; 20609 (éventail) |
| Maneuver: Diffusion Cannon | Attaque : canons à particules diffractifs | Action 20633 |
| Aerial Support: Bombardment / Maneuver: Saturation Bombing | Soutien aérien : pilonnage / Attaque : tir de missiles multidirectionnel | Action 20691 / 20631 (25 s) |
| Firing Order: High-powered Laser / High-powered Laser (marque à partager) | Ordre de tir : laser surpuissant / Laser surpuissant | Action 20623 / 20627 (rayon 6) |
| Life's Last Song | Cantate funeste | Action 21427 (éventail, 7,5 s) |
| Apply Shield Protocol / Shield Protocol A, B, C | Activation du programme défensif / Programme défensif A, B, C | Action 20390 à 20392 / Status 2288 à 2290 |
| Maneuver: Missile Command / Barrage Impact | Attaque : tirs de missiles en chaîne / Tirs de missiles en chaîne | Action 20413 / 20414 |
| Maneuver: Incendiary Bombing / Incendiary Bombing | Attaque : missiles incendiaires / Missiles incendiaires | Action 20419 / 20409 (rayon 8) |
| Maneuver: High-powered Laser | Attaque : laser surpuissant | Action 20404, 20405 (80 sur 14) ; troisième boss : 20481, 20482 (60 sur 8) |
| Maneuver: Precision Guided Missile / Guided Missile | Attaque : missiles à tête chercheuse ultraprécise / Missile à tête chercheuse | Action 20420 / 20408 (rayon 4) |
| Formation: Sharp Turn / Sharp Turn | Combo : taillade en triangle / Taillade en triangle | Action 20395 / 20393, 20394, 21777 à 21780 ; 20589, 20590 (110 sur 30) |
| Formation: Air Raid / Lethal Revolution / Standard Surface Missile | Combo : ruée explosive féroce / Taillade circulaire / Missile terrestre moyen | Action 20400 / 20403 (rayon 15) / 20401, 20402 (rayon 10) |
| Formation: Sliding Swipe / Incendiary Barrage / Sliding Swipe | Combo : taillade propulsée / Gros missiles incendiaires / Taillade propulsée | Action 20398 / 20399 (rayon 27) / 20591, 20592 (130 sur 30) |
| Maneuver: Area Bombardment | Attaque : déluge de missiles | Action 20407 |
| Maneuver: High-order Explosive Blast | Attaque : ogive déflagrante | Action 20415 ; 20416 (rayon 6), 20417 (lignes de 20 sur 5) |
| Maneuver: Volt Array | Attaque : arcs divergents | Action 20486 (troisième boss), 21009 (5 s) |
| Operation: Activate Laser Turret / Lower Laser / Upper Laser | Déploiement : tourelle laser / Laser inférieur / Laser supérieur | Action 20461 / 20614 (60°, 30 m) / 20615 à 20617 (60°, 0-16, 14-23, 21-30 m) |
| Maneuver: Unconventional Voltage / Energy Bombardment | Attaque : arcs convergents / Tirs courbes | Action 20483, 20484 / 20475, 20476 (rayon 4) |
| Maneuver: Impact Crusher / Maneuver: Revolving Laser | Attaque : marteau-piqueur / Attaque : laser rotatif | Action 20477 à 20479 (rayon 8) / 20480 |
| Operation: Access Self-consciousness Data (SPOILER) | Déploiement : données de conscience de 21O | Action 20463 |
| Operation: Activate Suppressive Unit | Déploiement : unité de tir annulaire | Action 20462 |
| Support: Pod / Operation: Pod Program / R010: Laser / R030: Hammer | Déploiement : pods / Déploiement : programme de pod / R010 : Laser / R030 : Marteau | Action 20457 / 20458 / 20464 (60 sur 12) / 20465 (rayon 18) |
| Operation: Synthesize Compound | Déploiement : composés explosifs | Action 20460 ; 20468 (rayon 3), 20469 (tout le raid) |
| Mechanical Laceration / Dissection / Decapitation / Contusion | Rayons multidirectionnels / découpants / tailladants / fracassants | Action 20920, 21461 / 20915 (85 sur 11) / 20916 / 20917 à 20919 (rayon 6) |
| Incongruous Spin | Rotation calcinante | Action 20913, 20914 |
| Centrifugal Slice | Brise-machine étendu | Action 20912 (tout le raid) |
| Prime Blade | Brise-machine : coup chargé | Action 20888 et 21535 (rond, rayon 20), 20889 et 21536 (85 sur 20), 20890 et 21537 (anneau) |
| Relentless Spiral | Spirale rémanente | Action 20905, 20906 (rayon 8), 20939 |
| Forced Transfer | Téléportation forcée | Action 20898, 21562 |
| Three Parts Disdain | Triple impact tailladant | Action 20891 à 20893 (rayon 6) |
| Four Parts Resolve | Grand impact tailladant / Quadruple enchaînement de grands coups | Action 20894, 20895 (rayon 6) / 20896 (85 sur 12) |
| Reproduce / Energy Compression | Clonage / Condensation énergétique | Action 20897 / 20902 ; 20903, 20904 |
| Compound Pod: R011 / R012 (SPOILER) | Pods amalgames : R011 / R012 | Action 20900 ; 21531 (70 sur 15) / 20907 ; 20909 à 20911 (rayon 6) |
| Interject / Head Graze / Arm's Length / Surecast (actions de joueur) | Interjection / Écorche-tête / Portée de bras / Stoïcisme | Action 7538, 7551, 7548, 7559 |

## pantins-mission

- ContentFinderCondition 736 : niveau requis 80, synchronisé à 80, niveau d'objet requis 465, pas de plafond propre ; InstanceContent 30096, territoire 917 (`n4r2`), carte 608 ; 120 minutes `[O]`.
- Plafond d'équipement : ParamGrow, ligne 80, `ItemLevelSync` 530 `[O]`. L'équipement du raid est de niveau d'objet 490 (page officielle).
- Trois équipes de 8, chacune d'un tank, deux soigneurs et cinq DPS (page officielle, notes 5.3) `[O]`. Queues de phénix inutilisables (page officielle) `[O]`.
- Objectifs (InstanceContentTextData 25500 à 25505) `[O]` : franchir la plate-forme A, la plate-forme B, l'aire de lancement, la salle de commandement n°2, le couloir, la passerelle. Ils ne nomment aucun boss. L'anglais dit « elevated detritus » et « sunken detritus » pour les deux plates-formes, et « Core Command » pour la salle : la fiche suit le français.
- Boss d'après la page officielle française, dans l'ordre `[O]` : 813P ; 724P, 767P et 772P ; 905P ; Agglomérat de pantins (SPOILER). Le nom commun du deuxième combat vient du texte du jeu « modules de vol renforcés » (InstanceContentTextData 25511) et de « superior flight units ».
- SPOILER : la description officielle de la mission résume l'histoire de la série ; la fiche ne la reprend pas.
- Ni Renforts ni Adjuration : la page et les notes n'en parlent pas `[O]`.

## pantins-deblocage

- Notes 5.3 `[O]` : « Les Gogg en goguette », Porion nain, Kholusia (34.7, 18.2), après « Le plan d'Anogg ». Le raid demande la quête suivante, que les notes écrivent « ??? », après « Les Gogg en goguette ».
- SPOILER : cette quête est « Le réveil de 2P » (69489), donnée par Anogg à l'Entrée des ruines mécaniques (5.9, 4.7) ; elle ouvre le raid (Rueka, CGW, Gemajo) `[V]`. Son nom n'est pas dans la fiche. Son lieu (champ PlaceName de Quest `[O]`) y est écrit, sans coordonnées ni PNJ.
- Millenium écrit que « Les Gogg en goguette » ouvre le raid et demande le niveau 70 ; les notes officielles le démentent sur les deux points : écarté.
- XIVAPI, Quest, champ PreviousQuest, en remontant `[O]` : 69489 ← 69488 « Les Gogg en goguette » ← 69321 « Le plan d'Anogg » ← 69320 « Batterie faible » ← 69256 ou 69257 (premier raid) ← 69255 ← 69254 ← 69253, qui demande aussi 69190, dernière quête de l'épopée de base (5.0), et 69207 « Rencontre en noir et blanc », Kholusia.

## pantins-patchs

- 5.3 : ajout du raid ; une pièce d'équipement par semaine ; récompenses de fin limitées `[O]`.
- 5.4 : plus de limite hebdomadaire sur les coffres ni sur les pièces rouillées des Pantins ; ajouté à la mission aléatoire « raids en alliance » `[O]`.
- 5.5 : les mascottes, la carte et les rouleaux du dernier coffre passent dans des coffres propres à chaque équipe ; plus d'agrégats stellaires inactifs en récompense ; un état qui empêchait parfois de se relever est corrigé `[O]`.
- 6.5, 7.0 et 7.2 : changements de mémoquartz et de points d'expérience seulement `[O]`.
- Écho, attaques retouchées : non annoncés pour ce raid dans les notes lues.

## pantins-salles

- Quatre cartes `[O]` : `n4r2/01` Lisière des montagnes des Duergars, `/02` La Base, `/03` Ascenseur, `/04` Vaisseau extraterrestre. Facteur 200 : 1 % de l'image = 10,24 m. Le nom de la quatrième est évocateur : la fiche ne l'écrit pas.
- Repères (MapMarker) en % `[O]` : (55.8, 50.2) et (55.8, 30.0) sur la première carte, (55.7, 52.3) sur la deuxième, (49.9, 50.0) sur la troisième, (50.0, 62.1) et (50.0, 26.7) sur la quatrième : six repères pour six objectifs, dans l'ordre.
- Salles mesurées sur l'image : arène à trois avancées autour d'un trou (premier repère), carré de 50 m, triangle arrondi de 78 m, disque de 59 m à centre creux, couloir de 370 m, carré de 79 m.
- Quel combat dans quelle salle `[V]` : les miniplans des captures de Rueka montrent le premier boss dans l'arène à trois avancées, le deuxième dans le triangle, le troisième dans le disque et le dernier dans le carré ; Digital Trends parle des trois coins du deuxième. Les ennemis sur la plate-forme B et dans le couloir : déduit de l'ordre des objectifs et de Gemajo `[?]`.

## pantins-rempart

Recoupé par CGW, Digital Trends, Rueka, Tofu, Gemajo, Gameranbu et Millenium, sauf mention contraire `[V]`.

- Équipes : A au nord-ouest, B au sud, C au nord-est, placement « habituel » (Rueka) `[R]` ; la carte montre une avancée à chacun de ces endroits. Millenium parle aussi d'une équipe par plate-forme.
- Chute possible : CGW, Rueka, Gameranbu, Millenium.
- Éventails jaunes : bande étroite, trou ; bande large, pas de trou (tous). Attendre entre deux bandes : Rueka, Tofu. Poussée : CGW, Tofu ; près du boss, on ne tombe pas : CGW `[R]`.
- Roulette : six éventails (CGW) ou cinq (Tofu) : la fiche ne donne pas de nombre. Cinq passages : Rueka `[R]`.
- Trois appareils qui traversent : CGW, Tofu, Gameranbu, Digital Trends.
- Canons : rien au sol (CGW, Rueka, Gameranbu) ; côté lisse de l'aile : Digital Trends.
- Trois appareils à abattre : un par équipe, CGW. Un de trop se supporte : Gemajo `[R]`.
- Anneaux : avertissement, puis coup là où l'anneau est passé (Rueka, Tofu, Digital Trends, CGW, Gemajo). Regarder le plus loin : Rueka. Trois anneaux, puis six (CGW) `[R]`, non repris.

## pantins-plateforme-b

- Le tank de chaque équipe prend un groupe ; marque puis sol en feu, à poser à l'écart (Gemajo) `[R]`.
- Un gros ennemi lance une attaque qui paralyse les 24 joueurs ; l'interrompre avec l'action de tank ou de DPS physique à distance (Rueka) `[R]`. Nom : Action 21009 `[O]`.
- Rueka écrit « sur le chemin » après le premier boss : ce gros ennemi peut être avant ou sur la plate-forme B `[?]`.

## pantins-modules

Recoupé par CGW, Digital Trends, Rueka, Tofu, Gemajo, Gameranbu et Millenium, sauf mention contraire `[V]`.

- A, B, C : A-lpha, B-êta, C-hi (CGW, Millenium ; Status 2409 à 2411 `[O]`). Une fois le sien vaincu, on peut frapper les autres : CGW, Gameranbu.
- Boss tourné vers l'intérieur : Rueka `[R]`.
- Rayon à partager : chaque équipe le sien ; deux rayons tuent (CGW, Gameranbu). Vers le bord : Gemajo.
- Triangle : le côté sûr dépend de la lame et du sens de marche (Rueka, Tofu, Gameranbu, Gemajo). Le CGW écrit « main droite : milieu, main gauche : bord », Millenium l'inverse : les deux règles se contredisent, la fiche les écarte. Digital Trends ne décrit que le cas « milieu ».
- Bord qui explose : suivre les explosions (Tofu, Gameranbu) ; puis centre libre (Gemajo). Digital Trends conseille de courir dans un des trois coins `[R]`, non repris. Le CGW attribue le tour du bord au nom « Lethal Revolution » ; la feuille Action le donne aux grands ronds (rayon 15).
- Trois lames : deux ronds géants, puis trois coups dans l'ordre où les lames sortent (tous). Gauche et droite ne s'alternent pas toujours : Rueka. Digital Trends parle du coin nord : un cas parmi d'autres.
- Étoiles : huit directions (Gemajo, Gameranbu, CGW, Digital Trends, Tofu). Déluge de missiles : Tofu, Gemajo, Gameranbu.

## pantins-terrestre

Recoupé par CGW, Digital Trends, Rueka, Tofu, Gemajo, Gameranbu et Millenium, sauf mention contraire `[V]`.

- Tourelle : au bord face aux lumières hautes, puis dans la place du laser bas (CGW, Digital Trends, Rueka, Tofu, Gameranbu, Millenium). Secteurs de 60° `[O]` ; une capture de Rueka montre les groupes de lumières en alternance.
- Rayon des tanks : deux tanks (CGW, Digital Trends, Rueka, Tofu) ; Gameranbu dit un par équipe. Mortel pour les autres, et deux fois pour un tank : Rueka `[R]`.
- Éventails : quatre joueurs (CGW, Digital Trends), jusqu'à six (Tofu). Ne plus bouger : Tofu.
- Trois sauts puis anneau : tous, sauf Millenium qui ne décrit que l'anneau.
- Billes : plus fragile (Digital Trends, Gameranbu). Choc général à la fin : Digital Trends `[R]`.
- Robots volants : R010 lignes, R030 ronds (CGW, Digital Trends, Gameranbu, Millenium, captures de Rueka). Au bord, entre deux : tous. Huit lignes ou quatre ronds : Gemajo `[R]`, repris dans le schéma seulement. Mélange : entre deux R010 voisins (tous). Décalage : Rueka, Digital Trends, CGW, Gameranbu.
- Cercles : trois joueurs (Rueka, CGW) ; jaune puis bleu (Rueka, CGW, Gemajo).
- SPOILER : une attaque sans effet sur les joueurs porte un nom évocateur : non citée.

## pantins-couloir

Gemajo seul `[R]` : lignes rouges puis rayons dans le même ordre ; rayons sur des joueurs marqués ; billes roses plus loin. « Long couloir » : carte `[O]`.

## pantins-dernier-1

SPOILER. Recoupé par CGW, Digital Trends, Rueka, Tofu, Gemajo, Gameranbu et Millenium, sauf mention contraire `[V]`.

- Anneau : sûr contre le boss (tous). Peut tuer : Digital Trends.
- Trait rouge : ligne devant et derrière (Digital Trends, Rueka, Tofu, CGW).
- Deux moitiés : au croisement des deux bandes (tous). Bords nord et est : Rueka. Moitié des points de vie, coup mortel : Digital Trends `[R]`.

## pantins-dernier-2

SPOILER. Recoupé par CGW, Digital Trends, Rueka, Tofu, Gemajo, Gameranbu et Millenium, sauf mention contraire `[V]`.

- Choc de passage : met à terre (CGW, Digital Trends) ; tue un joueur qui a peu de vie : Digital Trends `[R]`.
- Reprise à la seconde forme en cas d'échec : Millenium (FR et EN, même auteur) `[R]`.
- Trois poses : tous. L'épée levée frappe une ligne large (Tofu, Gameranbu, feuille Action `[O]`) ; le CGW parle d'un cône. Ordre des trois premières : Rueka `[R]` ; Digital Trends les cite dans le même ordre.
- Liens à étincelles : vrai cercle (tous) ; les autres explosent (Digital Trends, CGW). Première fois, épée au sol : Rueka, Digital Trends.
- Partage en trois coups : bord loin derrière soi (Rueka, Gemajo) ; Gameranbu conseille le centre, ce qui revient au même. Bord nocif : Rueka, Gemajo, Gameranbu. Ne pas annuler la poussée : Digital Trends `[R]`.
- R012 : trois tanks, cercles et ronds (CGW, Rueka, Tofu, Gameranbu, Millenium) ; Gemajo et Digital Trends ne parlent pas des tanks. Marque rouge sans dessin au sol, mortelle pour les autres : Rueka `[R]`. Deux coups de suite plus graves : CGW.
- Numéros : 1 et 3 saut, 2 et 4 ligne (CGW, Rueka, Tofu, Gameranbu, Gemajo). Rueka juge la chose peu dangereuse `[R]`, non repris.
- Copies : même coup juste après (tous). La première fois, épée au sol : Rueka `[R]`. Moins de copies ensuite, déplacées par les liens : CGW.
- Cercles à un joueur : CGW, Gemajo, Tofu, Millenium. Déplacement : tous sauf Digital Trends qui le date de la deuxième série.
- R011 : lignes depuis les bords, avec déplacement (tous). Six robots : CGW `[R]`, non repris. Deux tirs à la fois tuent, un seul non : Rueka `[R]`.
- Spirale rémanente : ronds sous des joueurs, en plusieurs vagues (CGW, Digital Trends, Tofu, Gemajo, Gameranbu, Millenium).
- Brise-machine étendu touche tout le raid (Action 20912 `[O]`) ; Millenium conseille de s'éloigner : écarté.

## pantins-limites

- Schémas indicatifs, en % du recadrage. Tailles tirées de la feuille Action ; côtés, sens, place des boss, des lumières, des robots et des copies sont des exemples `[?]`. La bande sûre entre les deux moitiés et celle aux pieds du boss sont dessinées à l'œil `[?]`.
- Sans schéma, faute de position sûre ou de forme adaptée : les éventails, la roulette et les anneaux du premier boss, le bord qui explose, les étoiles, les écrans mêlés, les cercles reliés et les tirs des bords.
- Le chemin entre les salles (vol, chutes, ascenseur) n'est décrit par aucune source : omis.
