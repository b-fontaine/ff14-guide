# Sources — fiche d'instance : quatrième et dernier combat de la Promesse d'Éden

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Dernier des quatre combats du troisième et dernier palier d'Éden, le raid à 8 joueurs de Shadowbringers (niveau 80, patch 5.4). Le normal se joue en un seul combat coupé par un passage sur trois plateformes, le sadique en deux parties.

**`SPOILER`** : ce fichier nomme le combat, le boss, sa seconde forme, des personnages et des quêtes de la série. La fiche et la note les masquent ou les taisent.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Eden's Promise: Eternity | https://ffxiv.consolegameswiki.com/wiki/Eden%27s_Promise:_Eternity (`action=raw`) | 2027-01-01 | combat de 5.4 | Attaques du normal, couleur des cristaux, butin |
| CGW — Eden's Promise: Eternity (Savage) | https://ffxiv.consolegameswiki.com/wiki/Eden%27s_Promise:_Eternity_(Savage) (`action=raw`) | 2027-01-01 | 5.4, Écho de 20 % à jour | Déroulé complet du sadique, deux parties |
| CGW — Patch 5.4, Patch 5.5 | `https://ffxiv.consolegameswiki.com/wiki/Patch_5.4`, `…/Patch_5.5` (`action=raw`) | 2027-01-01 | 5.4 à 5.58 | Adresses des notes officielles |
| Game8 — エデン再生編4層(ノーマル) | https://game8.jp/ff14/363692 | 2027-01-01 | 5.4 | Normal, en japonais, captures et ordre des attaques |
| Game8 — エデン零式再生編4層（前半）,（後半） | https://game8.jp/ff14/364933 , https://game8.jp/ff14/365054 | 2027-01-01 | 5.4 (page revue en 2025-11) | Sadique, en japonais, schémas par étape |
| ゲーム乱舞 — プロミス・オブ・エデン | https://gameranbu.jp/ff14/eb2b764a878546306eb0 | 2027-01-01 | 2020-12-23 (5.4) | Normal, en japonais, ordre des attaques |
| Prima Games — Eden's Promise: Eternity guide (Tim McDonald) | https://primagames.com/gaming/final-fantasy-xiv-edens-promise-eternity-guide | 2027-01-01 | 2020-12-15 (5.4) | Normal |
| Gamepur — How to beat Eden's Promise: Eternity (Normal) (Chanel Ferguson) | https://www.gamepur.com/guides/how-to-beat-edens-promise-eternity-normal-in-final-fantasy-xiv | 2027-01-01 | 2020-12-15 (5.4) | Normal |
| Blue Academy — E12S Phase One, Phase Two | https://blue-academy.pages.dev/savage-guides/eden/e12s-p1/ , `…/e12s-p2/` | 2027-01-01 | à jour de 7.5 (2026-05-16) | Sadique joué par huit mages bleus : mécaniques valables, méthodes et visées propres à ce job |
| Icy Veins — Blue Mage Raid Guide for Eden's Promise | https://www.icy-veins.com/ffxiv/blue-mage-edens-promise-raid-guide | 2027-01-01 | 2024-03-13 | Même remarque, deux parties |
| cactbot, `e12n.txt`, `e12n.ts`, `e12s.txt`, `e12s.ts` | https://github.com/OverlayPlugin/cactbot/tree/main/ui/raidboss/data/05-shb/raid | 2027-01-01 | 5.4 et suivants | Outil tiers, lu pour l'ordre des attaques et les durées |
| Lodestone FR — fiches des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/d53631d5202/ , `…/6a038f0d5ef/` | 2027-01-01 | 7.58 | Conditions, butin en français |
| Lodestone — notes 5.4, 5.41, 5.5, 5.57, 5.58, 6.0 (texte anglais) | `https://na.finalfantasyxiv.com/lodestone/topics/detail/230f6e0af3536f9a40654d783c8c2f1094131070` (5.4), `…/bb3c277326e77817273a0029760223422d86935a` (5.41), `…/6526ce95a595e8a557b55736f85f19687dc11883` (5.5), `…/4f379e06b6471c55ea02f138b6ada581b088ab2e` (5.57), `…/20c842781ec0a2ebd7a2ad2510e8849372cb139e` (5.58), `…/bdd208b52ddababad086dc9679e96a8412962edf` (6.0) | 2027-01-01 | 5.4 à 6.0 | Accès, butin, Écho |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, InstanceContentBuff, DawnContent, Map, Quest, Action, Status, BNpcName, Item, ParamGrow (en, fr) | https://v2.xivapi.com/api/sheet/… , cartes : `/api/asset/map/n4gc/01` à `05` | 2027-01-01 | version de données a6763f1ad063eb10 | Noms français officiels, quêtes, formes et tailles, cartes |

Les notes 5.45, 5.55, 6.01, 6.05 et 6.08 ont été parcourues sans rien trouver sur ce combat. Les notes postérieures n'ont pas été relues : l'état actuel est lu dans les données et sur le Lodestone, à jour de 7.58. Aucun module de ffxiv_bossmod ne couvre ce combat.

## promesse4-notes

Notes officielles `[O]` :

- 5.4 (2020-12-08) : ajout du palier, niveau 80, niveau d'objet 485 ou plus, 8 joueurs. Les coffres du normal donnent des jetons, à échanger auprès de Ghul Gul, Amh Araeng (X:26.6 Y:16.4) ou de Yhal Yal, Eulmore (X:10.0 Y:11.5). Ce combat donne en plus, à la victoire, une « Épée antique de la Promesse » (*Blade of Lost Antiquity*), que les mêmes PNJ échangent contre des « Mémoquartz ultrarapides » (*Defragmented Tomestone*), qui servent à obtenir des armes.
- 5.4, sadique : niveau d'objet 510 ou plus pour ce combat, 120 minutes, outil de raid (*Raid Finder*) seulement à l'époque ; il faut parler à Lewrey, Amh Araeng (X:26.8 Y:16.4), après une quête dont la note masque le nom. Le niveau d'objet et les rôles ne sont pas contrôlés pour un groupe déjà complet ; le Lodestone le dit toujours en 7.58.
- 5.41 : correction d'un défaut, la carte de Triple Triade ne tombait pas.
- 5.5 : plus de limite par semaine sur les récompenses du normal, sauf l'Épée antique ; il en faut 4 au lieu de 7 pour un Mémoquartz ultrarapide. Correction : on pouvait invoquer un familier hors du cercle de départ.
- 5.57, sadique : deux coffres toujours présents, plus de limite par semaine, ni sur les coffres ni sur l'entrée ; accès direct à n'importe quel combat du palier ; Écho de 10 %.
- 5.58 : fin de la limite par semaine sur l'Épée antique ; Écho à 15 %. 6.0 : Écho à 20 % (PV, dégâts, soins), dès le début, sans augmenter après une défaite. Les données le confirment (InstanceContentBuff 6 : 20 au départ, 0 par défaite), et le Lodestone indique l'Écho « utilisé par défaut ».

État en 7.58 `[O]` : les deux missions sont dans l'outil de mission (`IsInDutyFinder`), `HighEndDuty` est à faux, `WeekRestriction` à 0. Le champ `ReqInstance` du sadique vaut 30098 (le premier combat sadique), alors que la note 5.57 annonce l'accès direct : la fiche suit la note, et l'écart est signalé `[?]`. Aucune note lue ne retouche les mécaniques.

## promesse4-noms

Missions `[O]` (ContentFinderCondition) : 758 « La Promesse d'Éden - Éternité » (*Eden's Promise: Eternity*), niveau 80, IL 485, 90 minutes, dans la mission aléatoire des raids normaux ; 759, la même « (sadique) », IL 510, 120 minutes. 8 joueurs. Pas de Renforts : aucune ligne de DawnContent ne cite ces missions. Plafond d'équipement : `ItemLevelSync` à 0, mais le niveau 80 plafonne à 530 (ParamGrow).

Adversaires, `SPOILER` (InstanceContentTextData 25600 et 25601) : « Vaincre la Promesse d'Éden » (*Defeat Eden's Promise*), puis, en sadique, « Vaincre la prêtresse des Ténèbres » (*Defeat the Oracle of Darkness*) `[O]`. Le jeu ne masque pas ces noms. Le sadique a bien deux parties : deux adversaires, deux jauges, un point de reprise (CGW, Game8, Blue Academy) `[V]`.

Ce que la fiche tait ou masque :

- le titre de la mission, masqué par `titre_revelateur` : c'est la conclusion de la série et la base ne liste pas les noms de combat ;
- le nom du boss : la fiche écrit « Le boss ». Il n'est pas marqué `revelateur`, parce qu'il est aussi le nom du palier : le marquer ferait disparaître « La Promesse d'Éden » de toutes les pages du site. La seconde forme dévoile l'identité d'un personnage ;
- les quêtes du palier après la première, et leurs PNJ ;
- les anciens boss de la série dessinés sur les cristaux : Léviathan (bleu), Garuda (vert), Ramuh (violet), Ifrit, appelé Raktapaksa par Prima et ゲーム乱舞 (rouge), Shiva (blanc), Titan (brun). La fiche ne donne que la couleur et l'élément ; donc pas « Associer : Shiva / Titan » (*Junction Shiva / Titan*) non plus ;
- le « souvenir précieux » (*treasured memory*), la « jauge de souvenirs » et le « Gardien d'Éden » (*Guardian of Eden*) : « un cristal à protéger », « une jauge », « une statue géante » ;
- les attaques Remembrances (*Initialize Recall*), Oubli éternel (*Eternal Oblivion*), Paradis perdu (*Paradise Lost*), Mort des souvenirs (*Memory's End*), décrites sans être citées.

Déblocage du normal `[O]` (Quest) :

- La série commence par « Le vrai visage du premier reflet » (*In the Middle of Nowhere*, 68791), soldat zélé, Cristarium, après « Porteurs d'ombre » (*Shadowbringers*, 69190), dernière quête d'épopée de la 5.0.
- « Quand nous en aurons fini » (*Empty Promise*, 69511), Yalfort, Amh Araeng X:26.8 Y:16.7, ouvre le palier. Elle demande deux quêtes : « Le temps de l'émancipation » (*Worlds Apart*, 69329), fin du palier précédent, et « Rémanences de cristal » (*Reflections in Crystal*, 69318), dernière quête d'épopée du patch 5.3. La fiche la cite en texte : en étape `quete`, le titre masqué aurait masqué son nom sur tout le site.
- Puis, `SPOILER`, « Nuage à l'horizon » (69512, Gaïa, premier combat, INSTANCEDUNGEON0 = 30097), « Une ombre du passé » (69513, Gaïa, deuxième combat, 30099), « Une promesse pour l'éternité » (*Voice of the Soul*, 69514, Ryne), qui porte à la fois le troisième combat (30101) et celui-ci (30103), confirmé par CGW `[V]`. « Le jardin de l'espoir » (*Where I Belong*, 69515) ferme le palier sans combat.

Déblocage du sadique : aucune quête ne porte la mission 30104 `[O]`, donc pas d'entrée au catalogue du site. Il faut parler à Lewrey `[O]`, après « Le jardin de l'espoir » (CGW) ; aucun sadique antérieur n'est cité `[R]`.

Cartes `[O]`, toutes nommées « Jardin du désespoir » (*The Garden of Nowhere*), SizeFactor 400 : n4gc/01 (la carte que le jeu donne au normal) et n4gc/05 (celle du sadique) montrent un disque clair centré de 7,8 % de l'image, soit 40 unités de diamètre ; CGW donne un disque de 20 de rayon, avec des anneaux à 5, 10 et 14 `[V]`. n4gc/02, 03 et 04 montrent un disque d'environ 29 unités de diamètre : ce sont les trois plateformes `[?]` (déduit de la taille et du nombre). Le sol de la seconde partie est le même, avec un nouveau dessin (CGW, Game8) `[V]`.

Attaques `[O]` (Action ; taille en unités du jeu) :

| Français | Anglais | N° | Forme |
|---|---|---|---|
| Maleficium | Maleficium | 22642, 22696 | toute l'arène |
| Lancer | Cast | 22619, 20012, 20035 | annonce, 7 s |
| Courant évanescent (bleu) | Temporary Current | 22620, 20013, 20036 | bandes de 40 ; couloir sûr large de 10 (CGW) |
| Ekpurosis (rouge) | Conflag Strike | 22621, 20014, 20037 | deux cônes de 150° |
| Tempête déchaînée (vert) | Ferostorm | 22622, 20015, 20038 | quatre cônes de 45° |
| Front orageux du jugement (violet) | Judgment Jolt | 22623, 20016, 20039 | cercle de 10 |
| Onde du châtiment | Formless Judgment | 22643, 22697 | deux tanks ; deux coups en sadique |
| Stocker / Relâcher | Stock / Release | 22624, 22625, 22674, 22675 | — |
| Main voluptueuse | Rapturous Reach | 22647, 22648, 22701, 22702 | cône de 210° |
| Poussière de diamant | Diamond Dust | 22628, 22678 | toute l'arène |
| Rocher de glace | Frigid Stone | 22631, 22633, 22686 | cercle de 5 |
| Flux glacé | Ice Floe | 22632, 22681 | cercle de 6, à partager |
| Fureur tellurique | Earthen Fury | 22634, 22687 | toute l'arène |
| Explosion (méga bombo rocher / bombo rocher) | Explosion | 22639, 22637 | cercle de 22 ; cercle de 10 |
| Pression tellurique | Under the Weight | 22640 | cercle de 6, à partager |
| Oblitération | Obliteration | 22660, 20022 | ligne large de 6, à partager |
| Secousse | Earth Shaker | 22661 | cône de 30° |
| Serviteur colossal | Classical Sculpture | 22662, 22706 | cercle de 6, à partager |
| Paume de tempérance | Palm of Temperance (*Rapturous Reach* dans la feuille pour 22665) | 22665, 22710 | poussée en bande : 30 × 30 ; 40 × 40 |
| Faisceau maser | Laser Eye | 22667, 22711 | poussée depuis le centre, zone de 15 |
| Impact de stalactite | Icicle Impact | 20058 | cercle de 10 |
| Pilier de glace / Frappe puissante | Ice Pillar / Pillar Pierce | 22682, 22683 | cercle de 6 ; ligne large de 4 |
| Chute de glace | Plunging Ice | 22685 | poussée depuis le centre |
| Vibration / Grondement tellurique, Poids du monde | Pulse / Force of the Land, Weight of the World | 22691 à 22693 | cercles de 10 (jaune, orange, bleu) |
| Flammes de Lumière colossales | Blade of Flame | 22707 | ligne large de 6 |
| Feu léonin / Feu léonin royal | Lionsblaze / Kingsblaze | 22713, 20382 | cônes de portée 60 |
| Jugement dernier | Hell's Judgment | 22767 | toute l'arène |
| Pulsar à onde de choc | Shockwave Pulsar | 22741, 22768 | toute l'arène |
| Déphasage incantatoire | Spell-in-Waiting | 22728 | — |
| Danse de la nuit profonde | Darkest Dance | 22718, 20019, 22721 | cercle de 8, puis poussée |
| Danse du crépuscule | Somber Dance | 22717, 22719, 22720 | deux cercles de 8 |
| Relativité basique / intermédiaire / avancée / terminale | Basic / Intermediate / Advanced / Terminal Relativity | 22752 à 22755 | toute l'arène, 10 s |
| Flux sombre | Dark Current | 22744 | ligne large de 6 (sablier rouge) |
| Vaine cruauté / Vaine malice | Empty Rage / Empty Hate | 22747, 22748 | cercle de 20 ; poussée (sablier jaune) |
| Maelström | Maelstrom | 22746 | cercle de 12 (sablier bleu) |
| Apocalypse simple / double / triple | Singular / Dual / Triple Apocalypse | 22757, 20508, 20509 ; 22758 | explosions de 10 |
| Cataclysme | Cataclysm | 22722 | cercle de 25 (CGW écrit environ 30) |
| Halo de noirceur | Black Halo | 22727 | cône de portée 40 |
| Broyeur de carapace | Shell Crusher | 22723 | à partager |
| Arracheur d'esprit | Spirit Taker | 22724, 22726 | cercle de 6 |
| Quietus | Quietus | 20510 | toute l'arène |

États `[O]` (Status) : Sort déphasé : Retour (*Spell-in-Waiting: Return*, 2464), Giga Retour (*Return IV*, 1679), Méga Eau ténébreuse (*Dark Water III*, 2461), Éruption ténébreuse (*Dark Eruption*, 2460), Méga Feu ténébreux (*Dark Fire III*, 1810), Méga Glace ténébreuse (*Dark Blizzard III*, 2462), Méga Vent ténébreux (*Dark Aero III*, 2463), Œil de l'ombre (*Shadoweye*, 1812), Brasier (*Flare*, 1680), Miracle ténébreux (*Unholy Darkness*, 1809), Quietus (2531) ; Marque de ruine II (*Twice-come Ruin*, 2483) ; Glas (*Doom*, 210). Sabliers de joie (rouge), de colère (jaune), de chagrin (bleu) (*Joy's, Anger's, Sorrow's Hourglass*).

Compétences de joueur `[O]` : Provocation (*Provoke*, 7533), Portée de bras (*Arm's Length*, 7548), Stoïcisme (*Surecast*, 7559).

Butin (Lodestone) `[O]` : normal, 20 mémoquartz poétiques, des jetons « … antique de la Promesse », et au hasard une mascotte, une carte et un rouleau d'orchestrion ; sadique, 30 mémoquartz poétiques, un « Codex de la Promesse - Tome 4 », deux coffres avec des armes des lendemains édéniques de niveau d'objet 535, une monture (« Cristal d'Éden »), la mascotte et un rouleau.

## promesse4-normal

CGW = Console Games Wiki, G8 = Game8, GR = ゲーム乱舞, PG = Prima Games, GP = Gamepur, CB = cactbot.

- Maleficium : dégâts sur tous (les cinq guides) `[V]`. On peut tomber de l'arène (CGW, G8) `[V]`.
- Cristaux : bleu, couloir devant et derrière le boss ; vert, quatre cônes, diagonales sûres ; violet, cercle autour du boss, sûr dès l'anneau décoré de croix et de ronds ; rouge, deux cônes, flancs sûrs (les cinq) `[V]`. Couleurs : CGW, vérifiées sur les captures de G8 `[V]`. Zone dessinée au dernier moment (CGW, GP) `[V]`.
- Ordre : violet, bleu, violet, bleu, coup sur les tanks, rouge, vert, rouge, vert (GR, CB) ; GP dit « au hasard ». La fiche suit GR et CB `[V]`.
- Onde du châtiment : les deux tanks (les cinq) ; s'écarter de l'autre tank et du groupe : PG (« line AoE »), alors que CGW dit sans zone. S'écarter convient aux deux `[R]`.
- Passage vers les plateformes : vers 67 % des PV (CGW), cercle lumineux au bord (CGW, GR, GP) `[V]`. Cristal central qu'on ne peut pas soigner (GR, PG) `[V]`. Jauge à zéro : sans conséquence d'après CGW ; GR conseille de l'éviter sans dire ce qui arrive `[R]`.
- Première plateforme : quatre ennemis, ligne à partager vers le centre, deux cônes sur deux joueurs (CGW, G8, GR) ; marqués à l'écart puis retour dans la ligne (CGW, G8) ; superposition presque mortelle (G8) `[V]`.
- Deuxième : deux coups à partager sur les soigneurs, deux statues (CGW, G8, GR, PG) ; CGW dit qu'on peut tout superposer ; poussée depuis un côté, se mettre contre le bord d'où elle part (CGW, PG) ; annulable (CGW) `[V]`.
- Troisième : six lions, poussée depuis le centre, rester près du cristal (CGW, PG, G8, GR) `[V]`. Puis très grosse attaque sur tous (G8, GR, GP, PG) `[V]`.
- Deux cristaux : combinaisons (CGW, G8 : quatre d'entre elles) `[V]`. Règle « violet dehors, sinon dedans » (G8, page du sadique). Jamais vert et rouge ensemble (CGW, page du sadique) `[R]`.
- Stocker / Relâcher : même effet, plus tard, sans nouveau lien (G8, PG, GP, GR) `[V]`.
- Glace : dégâts, sol gelé, quatre cercles, puis un coup à partager une fois la glace fondue, puis Main voluptueuse avec un cercle sur chacun (CGW, G8, GR) `[V]`. Entrer dans la partie frappée après le coup (G8) `[R]`.
- Rochers : deux énormes d'un même côté, deux séries de petits ; attendre près de la seconde, à l'opposé des énormes, puis aller à la place de la première (CGW, G8, GR, GP, PG) `[V]`. 3 s entre les deux explosions (CB). Main voluptueuse avec un coup à partager (CGW, G8, GR) `[V]`.
- Ordre après le retour : Stocker, tanks, Relâcher, Stocker, terre ou glace, Main, Relâcher, deux Lancer, Maleficium, Stocker, l'autre des deux, Main, Relâcher, puis boucle (G8, CB) `[V]`.

Schémas : places des rochers d'après la capture de Game8, à titre d'exemple `[?]` ; cactbot confirme que les deux énormes tombent du même côté.

## promesse4-sadique-1

BA = Blue Academy, IV = Icy Veins ; ces deux guides valent pour un groupe de mages bleus, sans rôles : ils ne servent pas à recouper la cible d'une attaque.

- On peut tomber, et être relevé (CGW). Deux groupes de quatre, places fixes (CGW, G8) `[V]`. Esquive ratée : malus de dégâts (CGW) `[R]`.
- Cristal blanc ou brun au hasard, effet après Main voluptueuse puis après Lancer : huit cercles, ou deux coups à partager sur les soigneurs (CGW, G8) `[V]`.
- Onde du châtiment : deux coups, échange ou invulnérabilité ; le second tank doit être deuxième (CGW, G8) ; affaiblir le boss (G8) `[V]`.
- Poussière de diamant : groupés au centre ; deux places libres opposées et deux coups à partager ; huit cercles qui laissent des piliers ; deux places libres ; poussée depuis le centre ; lignes des piliers (CGW, G8) `[V]`. Poussée annulable (G8, BA, IV) `[V]`.
- Fureur tellurique : neuf cercles, neuf rochers, trois séries. Orange à deux ou plus, jaune seul, bleu avec ses voisins (CGW, G8, BA, IV) `[V]`. Compte par série : 4 orange, 3 jaunes, 1 bleu ; 6 et 2 ; 4, 2 et 2 (les quatre ; le premier tableau de CGW oublie le bleu de la première série, sa page détaillée le donne) `[V]`. Places : Game8 ; CGW met plutôt les bleus au nord et au sud à la deuxième série : simple convention.
- Ligne à partager de la statue géante pendant Lancer (CGW, G8, BA) `[V]`.
- Statues : boss au sud, un coup au bord sud, l'autre vers le centre, numéros 1 à 4 par statue, deux lignes tuent, main de la statue géante visible au deuxième tir, poussée de 30 après le quatrième (CGW, G8, BA) ; ni Portée de bras ni Stoïcisme (CGW, G8) `[V]`. Un tank ou un DPS de mêlée peut la couper avec un bond (CGW, G8) : omis de la fiche.
- Lions : petits liés aux DPS ou aux tanks et soigneurs, grands sur le plus proche, flaque mortelle, trois salves (CGW, G8, BA) `[V]`. Méthode « en croix » (CGW, G8) ; l'autre, « au centre » (CGW), n'est pas décrite. Poussée annulable (CGW, G8, BA) `[V]`.
- Fin : Stocker, lien, Lancer, Maleficium, autre lien, Relâcher, tanks, deux Maleficium (CGW, BA, CB) `[V]`. Limite vers 8 min 32 s (CB ; CGW : 8 minutes) `[V]`. Reprise à la seconde partie (CGW ; Game8 n'en parle pas) `[R]`.

Schémas : places d'après Game8, à titre d'exemple `[?]`.

## promesse4-sadique-2

- Jugement dernier, puis Pulsar (CGW, G8) `[V]`. Même arène (CGW, G8) `[V]`.
- Déphasage incantatoire : Éruption et Méga Eau dans un ordre au hasard, le premier avant la Danse, le second après la poussée (CGW, G8, BA) ; tank au bord, les autres sous le boss (les trois) `[V]`.
- Relativité basique : sept sabliers, toujours dans la même disposition, tournée au hasard ; rouges sur le plus proche ; jaunes d'abord, sans lien ensuite, bleus (CGW, BA) ou violets (G8) en dernier ; feu et glace à 15 ou 29 s, Œil et Retour à 22 s, Méga Eau à 36 s ; les joueurs de feu ne survivent pas à une ligne ; devant le sablier jaune, tanks le plus près ; grand cercle ; retour ; poussée ; deux groupes (CGW, G8, BA) `[V]`. Qui prend quelle paire : trois méthodes différentes ; la fiche renvoie au groupe.
- Apocalypse simple : la lumière va du centre vers le bord que le boss regarde, puis tourne ; explosions dans le même ordre ; Cataclysme, fuir à l'opposé ; Halo sur les tanks ; coup à partager au centre après son explosion ; puis un cercle sur un joueur, s'écarter (CGW, G8, BA) `[V]`.
- Relativité intermédiaire : icônes à placer de la plus longue à la plus courte ; Éruption, Vent, Brasier au bord ; Glace, Œil, Miracle au centre ; direction du regard gardée (CGW, G8, BA) `[V]`. CGW précise que l'orientation suivie est la dernière avant le retour (G8 aussi).
- Apocalypse double : deux lumières opposées, demi-tour ; centre dès son explosion ; Danse du crépuscule, le plus loin puis le plus proche ; coup à partager, puis s'écarter (les trois) `[V]`.
- Relativité avancée : groupes derrière les deux sabliers à lien jaune ; ordre Œil, feux, deux vents (CGW, G8) ; BA place l'Œil autrement mais garde les deux vents au bord. Deuxième place : sur place (CGW) ou décalée (G8, BA), la fiche renvoie au groupe. Places finales : Œil et vents aux coins, feux sur la perpendiculaire, un dedans et un dehors, regard dehors (les trois). Dernier vent, puis Méga Eau à quatre (les trois) `[V]`.
- Apocalypse triple : suivre la lumière du centre, revenir au centre, tank au bord entre les deux lumières qui se rejoignent, poussée (CGW, G8, BA) `[V]`. Halo avec une invulnérabilité (CGW) `[R]`.
- Relativité terminale : neuf vagues de dégâts et trois Pulsars qui renforcent le boss, environ 40 s, puis dernière incantation de 10 s (CGW, BA, CB) `[V]`.

Schémas : sabliers d'après Game8 (rayon 12 pour la Relativité avancée, bord pour la basique), à titre d'exemple `[?]`.
