# Sources — fiche d'instance : quatrième et dernier combat des Accords d'Éden

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Dernier des quatre combats du deuxième palier d'Éden, le raid à 8 joueurs de Shadowbringers (niveau 80, patch 5.2).

**`SPOILER`** : ce fichier nomme le combat, le boss, des personnages, des quêtes et des attaques. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Eden's Verse: Refulgence | https://ffxiv.consolegameswiki.com/wiki/Eden%27s_Verse:_Refulgence (`action=raw`) | 2027-01-01 | combat de 5.2 | Normal, déroulé complet |
| CGW — Eden's Verse: Refulgence (Savage) | https://ffxiv.consolegameswiki.com/wiki/Eden%27s_Verse:_Refulgence_(Savage) (`action=raw`) | 2027-01-01 | 5.2, Écho de 20 % à jour | Sadique, déroulé complet |
| Game8 — 共鳴編4層(ノーマル) | https://game8.jp/ff14/321920 | 2027-01-01 | 5.2 | Normal, en japonais, captures |
| Game8 — エデン零式共鳴編4層 | https://game8.jp/ff14/323949 | 2027-01-01 | 5.2 (page revue le 2025-11-20) | Sadique, en japonais, schémas et rôles |
| ゲーム乱舞 — エデン共鳴編【4層】 | https://gameranbu.jp/ff14/16ecd74a12e8f330c2d0 | 2027-01-01 | 2020-02-21 (5.2) | Normal, en japonais |
| ゲーム乱舞 — エデン零式 共鳴編【4層】 | https://gameranbu.jp/ff14/8ed2c45edb92ea2348c3 | 2027-01-01 | mars 2020 (5.2) | Sadique, en japonais, ordre des attaques |
| Prima Games — Eden's Verse: Refulgence guide (Tim McDonald) | https://primagames.com/gaming/final-fantasy-xiv-eden-verse-refulgence-guide | 2027-01-01 | 2020-02-28 (5.2) | Normal |
| cactbot — e8n, e8s (chronologies et alertes) | https://github.com/OverlayPlugin/cactbot/tree/main/ui/raidboss/data/05-shb/raid | 2027-01-01 | branche principale | Ordre et délais des attaques |
| Lodestone — notes des patchs 5.2, 5.21, 5.25, 5.3, 5.31, 5.35, 5.4, 5.41, 5.45, 5.5, 5.55, 5.57, 5.58, 6.0, 6.01, 6.05, 6.08 | adresses données par les pages « Patch 5.x » et « Patch 6.0 » de CGW | 2027-01-01 | 5.2 à 6.08 | État du combat et du butin |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, DawnContent, Map, Quest, Action, Status, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , carte : `/api/asset/map/n4g8/01` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles, carte |

Notes postérieures à 6.08 : non relues. L'état actuel est lu dans les données du jeu, à jour de 7.58.

## accords4-notes

Notes officielles `[O]` :

- 5.2 (2020-02-18) : ajout du palier, niveau 80, niveau d'objet 455 ou plus, 8 joueurs, 90 minutes. Les coffres du normal donnent des jetons, à échanger auprès de Ghul Gul, Amh Araeng (X:26.6 Y:16.4) ou de Yhal Yal, Eulmore (X:10.0 Y:11.5). Ce combat donne en plus, à la victoire, une « Épée antique des Accords » (*Blade of Golden Antiquity*), que les mêmes PNJ échangent contre des « Mémoquartz ultrarésistants » (*Perdurable Tomestone*), qui servent à obtenir des armes (noms français : feuille Item).
- 5.2, sadique : niveau d'objet 480 ou plus pour ce combat, 120 minutes, outil de raid (*Raid Finder*) à l'époque ; il faut parler à Lewrey, Amh Araeng (X:26.8 Y:16.4), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet.
- 5.25 : correction d'un défaut, certaines actions ne pouvaient pas viser des membres du groupe.
- 5.3 : plus de limite par semaine sur les récompenses du normal, sauf l'Épée antique ; il en faut 4 au lieu de 7 pour un Mémoquartz ultrarésistant. Correction sur ce sadique : les chaînes de lumière s'affichaient sans l'état correspondant.
- 5.31 : fin de la limite par semaine sur l'Épée antique. Sadique : deux coffres toujours présents, plus de limite par semaine, ni sur les coffres ni sur l'entrée ; accès direct à n'importe quel combat du palier.
- 5.4 : les quatre combats sadiques du palier passent de l'outil de raid à l'outil de mission (*Duty Finder*).
- 5.41 : Écho de 10 % en sadique. 5.45 : 15 %. Aucune note lue n'annonce les 20 % actuels ; ils se lisent dans les données (InstanceContentBuff 6 : 20 au départ, 0 par défaite) et chez CGW `[V]`.

Aucune note lue ne retouche les mécaniques. État en 7.58 `[O]` : les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `HighEndDuty` est à faux, `WeekRestriction` à 0. Le champ `ReqInstance` du sadique vaut 30089 (le premier combat sadique), alors que la note 5.31 annonce l'accès direct : la fiche suit la note, et l'écart est signalé `[?]`.

## accords4-noms

Missions `[O]` (ContentFinderCondition) : 728 « Les Accords d'Éden - Éclat » (*Eden's Verse: Refulgence*), niveau 80, IL 455, 90 minutes, dans la mission aléatoire des raids normaux ; 729, la même « (sadique) », IL 480, 120 minutes. 8 joueurs. Pas de Renforts : aucune ligne de DawnContent ne cite la mission 728. Plafond d'équipement : `ItemLevelSync` à 0, mais le niveau 80 plafonne à 530 (ParamGrow).

Adversaire, `SPOILER` (InstanceContentTextData 24826) : *Defeat Shiva* en anglais ; le texte français des données s'arrête à « Vaincre », sans nom. Le nom français du boss est aussi « Shiva » (BNpcName 9353) `[O]`.

Ce que la fiche tait ou masque :

- le titre de la mission, masqué par `titre_revelateur` : la note des raids à 8 dit que les noms de combat révèlent des éléments d'intrigue et ne les liste pas ;
- le nom du boss : la fiche écrit « Le boss ». Il n'est pas marqué `revelateur`, parce qu'il sert aussi au défi de l'amphithéâtre d'Akh Afah : le marquer le masquerait sur tout le site. Aucune phrase ne dit qui se trouve derrière ce boss ;
- les quêtes du palier après la première, et leurs PNJ ;
- Zéro absolu (*Absolute Zero*), Frappe céleste (*Heavenly Strike*) et Poussière de diamant (*Diamond Frost*), que la fiche publique de l'amphithéâtre d'Akh Afah donne au même boss ; Monde fracassé (*Shattered World*), le Cristal-mère (*Mothercrystal*), la jauge du Déluge de Lumière et Déluge de Lumière (*Endless Ice Age*), décrits sans être cités ;
- en sadique, tout ce qui annonce l'allié du boss dans la seconde partie : Akh Morn, Morn Afah, Akh Rhai, Armure des dragons (*Drachen Armor*), Rugissement du Dragon divin (*Wyrm's Lament*), Griffes et Crocs du Dragon divin (*Wyrmclaw*, *Wyrmfang*), Chant de Glace et de Lumière (*Icelit Dragonsong*), Frappe draconique (*Draconic Strike*), Aile sacrée (*Hallowed Wings*), la tête de dragon (*Drachen Wanderer*), devenue « la forme lumineuse ».

Déblocage du normal `[O]` (Quest) :

- La série commence par « Le vrai visage du premier reflet » (*In the Middle of Nowhere*, 68791), soldat zélé, Cristarium, après la dernière quête d'épopée de la 5.0 (même lecture que `instances-eden-promesse-4.md`).
- « Nouvelles inconnues » (*Away with the Faerie*, 69323), Yalfort, Amh Araeng X:26.8 Y:16.7, ouvre le palier. Elle demande « À la recherche de sa propre voie » (68796), fin du premier palier. La fiche la cite en texte : en étape `quete`, le titre masqué aurait masqué son nom sur tout le site.
- Puis, `SPOILER`, « Tonnerre sur la plaine » (69324, Gaïa, premier combat, INSTANCEDUNGEON0 = 30088), « Tempête ardente » (69325, Urianger, deuxième, 30090), « Perdue dans les Ténèbres » (69326, Thancred, troisième, 30092), « De glace et de Lumière » (*On Thin Ice*, 69327, Gaïa, Cœur d'Éden), qui porte ce combat (30094), confirmé par CGW `[V]`. « Jardin d'espoir » (*Life Finds a Way*, 69328, Ryne) ferme le palier sans combat.

Déblocage du sadique : aucune quête ne porte la mission 30095 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Lewrey `[O]`, après « Jardin d'espoir » (CGW) `[R]`.

Carte `[O]` : n4g8/01, « Grand Glacier », la même pour les deux missions, SizeFactor 400, un disque clair centré de 7,8 % de l'image, soit 40 unités de diamètre ; CGW donne un disque de 20 de rayon, avec des anneaux à 8 et 16 `[V]`. Les deux plateformes du cristal n'ont pas de carte : leurs phases n'ont pas de schéma.

Attaques `[O]` (Action ; taille en unités du jeu ; N = normal, S = sadique) :

| Français | Anglais | N° (N ; S) | Forme |
|---|---|---|---|
| Zéro absolu | Absolute Zero | 19927 ; 19916 | toute l'arène |
| Parure | Redress | 20302, 20303 | changement de tenue, 4 s |
| Armure scintillante | Shining Armor | 19953 ; 19921 | regard, toute l'arène |
| Armure de givre | Frost Armor | 19952 ; 19920 | sol gelé |
| Jambe pourfendeuse | Axe Kick | 19938 ; 19821 | cercle de 16 |
| Jambe faucheuse | Scythe Kick | 19939 ; 19822 | anneau jusqu'à 20, trou de 4 d'après le dessin au sol |
| Taillade de givre | Biting Frost | 19931 ; 19814 | cône de 270° devant |
| Percée de givre | Driving Frost | 19932 ; 19815 | cône de 90° derrière |
| Gifle redoublée | Double Slap | 19930 ; 19813 | tank |
| Poussière de diamant | Diamond Frost | 19937 ; 19820 | toute l'arène |
| Cataracte gelée / Rocher de glace | Frigid Water / Frigid Stone | 19976, 20070 ; 19870, 19867 | dégâts selon la distance / cercle de 5 |
| Impact de stalactite | Icicle Impact | 19978 ; 19872 | cercle de 10 |
| Éruption de glace | Frigid Eruption | 19977 ; 19871 | cercle de 5 |
| Dards de glace | Frigid Needle | — ; 19869 | lignes en étoile, large de 5 |
| Frappe céleste | Heavenly Strike | 19928 ; 19809 | poussée |
| Monde des miroirs | Mirror, Mirror | 19924 ; 19802 | les miroirs répètent à 0, 5 ou 10 s |
| Miracle | Holy | 19948, 19949 ; 19842, 19843 | centre ou bord |
| Débordement de Lumière | Light Rampant | 19944 ; 19827 | toute l'arène |
| Voie de Lumière | the Path of Light | 19929 ; 19811 | cône de portée 40 |
| Lumière dévorante (tour) | Bright Hunger | 19980 ; 19874 | cercle de 4 |
| Entaille de la quiétude | Twin Stillness | 19933 ; 19816 | 270° devant, puis 90° derrière |
| Entaille de la tranquilité (orthographe du jeu) | Twin Silence | 19934 ; 19817 | 90° derrière, puis 270° devant |
| Danse de la froideur | Spiteful Dance | 19940 ; 19823 | cercle, puis anneau |
| Danse de la sévérité | Embittered Dance | 19941 ; 19824 | anneau, puis cercle |
| Cœur déchiré | Heart Asunder | 19986 ; 19884 | dégâts sur tous, près du cristal |
| Méga Bannissement / Bannissement | Banish III / Banish | — ; 19840, 19841 / 19838, 19839 | cercles de 5 |
| Aile sacrée | Hallowed Wings | — ; 19829 à 19832 | demi-arène |
| Raz-de-lumière | the House of Light | — ; 19812 | cônes |

En normal, les attaques et leurs reflets ont un dessin au sol (champ Omen) ; en sadique, aucun pour les coups de pied, les coups d'épée, les ailes et leurs reflets `[O]`.

États `[O]` (Status) : Lumière excédentaire (*Lightsteeped*, 2257), Chaînes de Lumière (*Refulgent Chain*), Lien de Lumière (*Refulgent Fate*), Congélation graduelle (*Freezing*, 2251), Bénédiction de la Lumière (*Grace of Light*, 2262), Résistance à la Lumière réduite (*Light Resistance Down*, 2278).

Compétences de joueur `[O]` : Guérison (*Esuna*, 7568), Interjection (*Interject*, 7538), Écorche-tête (*Head Graze*, 7551), Coup bas (*Low Blow*, 7540), Fauchage de jambe (*Leg Sweep*, 7863), Provocation (*Provoke*, 7533), Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559).

## accords4-normal

CGW = Console Games Wiki, G8 = Game8, GR = ゲーム乱舞, PG = Prima Games, CB = cactbot.

- Zéro absolu : dégâts sur tous (les cinq). On peut tomber (CGW, G8, GR, PG) `[V]`.
- Parure : regard quand le boss prend la tenue de lumière, sol gelé quand il prend la tenue de glace (les cinq) ; marque placée haut, au-dessus du boss (G8, GR) ; l'étourdissement part après l'incantation (PG, CB) `[V]`.
- Jambes, Taillade, Percée : zones sûres (les cinq) `[V]`. Le premier de chaque paire est au hasard (GR, CB) `[V]`.
- Glace : on glisse loin dans la direction prise (CGW : environ le rayon de l'arène) ; GR et PG confirment le sol glissant `[V]`.
- Gifle redoublée : tank (CGW, GR, PG, CB) `[V]`.
- Poussière de diamant : quatre grands cercles au bord, quatre joueurs avec un petit cercle au milieu, quatre avec une marque à distance au bord (CGW, G8, GR) `[V]`. PG décrit trois joueurs qui tirent des lignes : non suivi.
- Éruption de glace : trois cercles qui suivent ; quatre joueurs (G8, GR), nombre non précisé par CGW : la fiche écrit « plusieurs ». On a le temps (G8, GR) `[V]`.
- Frappe céleste : près du boss ; annulable (CGW, GR) `[V]`.
- Deux miroirs : Taillade, derrière puis loin des miroirs ; Percée, devant puis entre les miroirs (CGW, G8, GR, CB) `[V]`. Un commentaire de lecteur sur Game8 conteste la place de la Taillade ; la géométrie (cône de 270° de portée 30, arène de 40) et CGW, GR, CB la confirment.
- Le cristal : quatre par plateforme, ennemis à tuer, traits à prendre, jauge (CGW, G8, GR, PG) ; jauge pleine, défaite (CGW) ; bonus de dégâts sans raté (CGW, PG) `[V]`. Le trait au tank : PG `[R]`.
- Miracle : centre ou bord ; une ou quatre boules (CGW) ; attendre au bord puis courir au centre (CGW, PG) ; GR et CB confirment les deux cas `[V]`.
- Tours : 4 × 1, 2 × 2, 1 × 4 joueurs, deux cônes à chaque série, marqués hors des tours (CGW, PG, G8, CB) `[V]`.
- Quatre miroirs : pourfendeuse, loin puis centre ; faucheuse, dessous puis pied d'un miroir (CGW, GR, CB ; G8 pour la pourfendeuse) `[V]`.
- Entailles et Danses : ordre (CGW, CB, données ; PG pour l'une) `[V]`.
- Fin : Zéro absolu en boucle quand la vie est basse (CGW, GR, PG), puis un bloc à détruire sans autre dégât (G8, PG, CGW) `[V]`. Relever les morts à ce moment : PG `[R]`.
- Ordre : CB. Après le cristal, Miracle, tours, miroirs, Entaille, Gifle, miroirs, Zéro absolu, Parure, Danse, Miracle, puis boucle.

Schémas : tours placées en diagonale à 8 du centre, d'après le sadique (CGW) et la capture de Game8, qui montre bien quatre tours autour du boss `[?]` ; miroirs à 90° l'un de l'autre, au bord, d'après les captures de Game8 et les consignes nord et sud de cactbot `[?]`. L'orientation affichée est un exemple.

## accords4-sadique-1

- Miroirs : sans couleur, vert (5 s), rouge (10 s) (CGW, G8, GR, CB, données) `[V]`. Deux verts et un rouge ; trajets (CGW, G8) `[V]`.
- Poussière de diamant : deux premiers grands cercles opposés, gel sur un tank et un soigneur, à retirer ; cercles sur l'autre tank, l'autre soigneur et deux DPS, étoiles de lignes ; poussée vers l'axe des deux premiers cercles ; marques à distance opposées ; trois cercles sur les deux DPS restants (CGW, G8, GR) `[V]`. Cercles posés sur l'anneau intérieur (CGW, et une des deux méthodes de G8 ; l'autre est à l'extérieur). Rayon des premiers cercles : 12 chez CGW, 10 dans la feuille Action ; la fiche suit les données.
- Gifle redoublée, échange (CGW, GR) ; regard sans incantation, annoncé par une phrase (CGW, G8, GR) `[V]`.
- Débordement de Lumière : chaînes sur un tank, un soigneur et deux DPS, orbes sur les autres ; cinq charges tuent ; chacun finit à quatre ; tours 4 × 1, 2 × 2, 1 × 4 (CGW, G8, GR) `[V]`. Distance des liens : environ 5 à 20 (CGW) ; 10 s `[R]`. Trois méthodes pour la première Voie de Lumière et deux pour les tours doubles (CGW) ; Place des joueurs à orbe : à l'opposé de leur orbe (CGW) ou de son côté (G8), écart dit dans la fiche `[?]`. G8 et GR font prendre les cônes aux joueurs à orbe et les tours doubles aux joueurs à chaînes.
- Quatre miroirs puis Méga Bannissement : une boule, par deux ; quatre, écartés ; fausse marque possible (CGW, G8, GR) `[V]`.
- Cristal : composition des vagues par côté (CGW, G8, GR, identiques) ; 25 par raté, perdu à 100 (CGW, G8) ; un trait par joueur (CGW, G8, GR) ; interruption et étourdissement (les trois) ; bonus de 60 s (CGW, G8), de 2 % selon G8 `[V]`.

Schéma des premiers cercles : axe nord-sud, à titre d'exemple ; distance au centre indicative `[?]`.

## accords4-sadique-2

- Akh Morn et Morn Afah : deux groupes de quatre, 3 coups puis un de plus à chaque fois (3, 4, 5, 6, 7) ; l'autre groupe tue ; pas d'échange d'hostilité (CGW) ; Morn Afah à huit ou avec une invulnérabilité (CGW, G8, GR) `[V]`.
- Aile et trois miroirs : vert au nord, sans couleur à l'est ou à l'ouest, rouge en face ; seconde aile opposée ; sens de rotation (CGW, G8) `[V]`. Premier abri derrière ou devant le boss : CGW, cohérent avec le schéma de G8 pour le cas dessiné (sans couleur à l'ouest, aile gauche).
- Tête de dragon : rouge sur tanks et soigneurs, bleu sur DPS ; durées 14, 22, 30, 38 s et 20, 28, 36, 44 s (CGW ; G8 et GR à une ou deux secondes près, GR donne 33 au lieu de 30) ; quatre explosions, par l'avant, une aile entre chaque (CGW, G8, GR) `[V]`.
- Sol gelé puis Entaille : 6 s, dégel 1,5 s avant la fin de l'incantation, attendre à la limite du dos et du flanc (CGW) ; G8 conseille aussi les petits pas entre flanc et dos `[V]`.
- Armure des dragons : groupés dans le dos, partir quand les ailes apparaissent (CGW, G8, GR) `[V]`. Coups ordinaires sur les deux premiers de la liste (CGW) `[R]`.
- Deux ailes : derrière le boss, puis vert, puis rouge ; premier et cinquième de la file ; quatre premiers affaiblis ; échange des groupes (CGW, G8) `[V]`. Une variante annule la poussée avec Portée de bras ou Stoïcisme (CGW, G8) : omise.
- Huit miroirs : deux sans couleur face à face, quatre verts en diagonale, deux rouges face à face ; regarder un rouge, puis la place d'un miroir sans couleur (CGW, G8) ; Miracle entre verts et rouges ; Danse (CGW, G8, GR) `[V]`.
- Armure des dragons avec un miroir rouge, puis Akh Morn ×4 (CGW, G8, GR) `[V]`.
- Chant de Glace et de Lumière : places, gel gardé par les tanks, Guérison sur deux DPS, poussée, tours (4 × 1 ; est, ouest et centre à deux ; centre à quatre), Bannissement sur les tanks, deux charges au centre, cônes sur chacun (CGW, G8, GR) `[V]`.
- Miroir rouge et double gel : immobile, puis glisser à l'opposé (CGW, G8, GR) `[V]`.
- Invulnérabilités sur les Morn Afah de la fin : deuxième et troisième (CGW), premier et deuxième (G8, GR) ; la fiche ne tranche pas.
- Fin : deux têtes, tanks, soigneurs, DPS rouges, DPS bleus, Akh Morn ×5, ×6, ×7 (CGW, G8, GR) `[V]` ; limite vers 14 minutes (CGW ; CB : 840 s) `[V]`.

Aucune source lue ne parle de reprise directe à la seconde partie après une défaite : la fiche n'en dit rien.
