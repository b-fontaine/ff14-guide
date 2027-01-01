# Sources — fiche d'instance : Domaine divin - Euphrosyne

Compilé le 2027-01-01, état du jeu : patch 7.58. Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le raid date du patch 6.3 (10 janvier 2023). Aucune note officielle lue n'annonce de retouche de ses mécaniques depuis : les guides de 2023 valent encore. Rien n'a été vérifié en jeu.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — base de données, page de la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/990f420dd6e/ | 2027-01-01 | 7.58 | Officiel : conditions, boss, butin |
| Lodestone FR — notes de la mise à jour 6.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/effe38bb429b553455582b9091a34d22bce2af9a/ | 2027-01-01 | 6.3 | Officiel : ajout du raid, accès, composition, butin |
| Lodestone FR — notes de la mise à jour 6.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a25b89e87ce747f28fc45353fcb26b8e56333a86/ | 2027-01-01 | 6.4 | Officiel : fin des limites, mission aléatoire |
| Lodestone FR — notes 6.5, 7.0, 7.2 | liste : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 6.5 à 7.2 | Officiel : voir `euphrosyne-patchs` |
| Lodestone FR — autres notes de 6.31 à 7.58 | même liste | 2027-01-01 | 6.31 à 7.58 | Officiel : cherchées sur « Euphrosyne », rien sur le raid lui-même (6.38 et 6.58 : échange des pièces) |
| Console Games Wiki (CGW) — Euphrosyne | https://ffxiv.consolegameswiki.com/wiki/Euphrosyne (texte brut, `action=raw`) | 2027-01-01 | page actuelle | Tous les combats, objectifs, récompenses |
| Gamer Escape (GE) — FFXIV Endwalker Guide: Euphrosyne | https://gamerescape.com/2023/01/12/ffxiv-endwalker-guide-euphrosyne/ | 2027-01-01 | 12 janvier 2023 (6.3) | Tous les combats, dans l'ordre |
| いまさら攻略FF14 (Imasara) | https://nowff14.blogspot.com/2022/12/MotR1-Euphrosyne.html | 2027-01-01 | 15 janvier 2023, revu en mars 2023 | En japonais : tous les combats, place des équipes |
| Game8 | https://game8.jp/ff14/493920 | 2027-01-01 | revu le 12 mars 2026 | En japonais : mécaniques principales, place des équipes |
| FF14プレイガイド (Playguide) | https://ff14.playguide2.net/23834/ | 2027-01-01 | revu en juillet 2023 | En japonais : tableau des attaques |
| Skycoach — Sanctum of Euphrosyne Raid Guide | https://skycoach.gg/blog/final-fantasy-xiv/articles/ephrosyne-raid-guide | 2027-01-01 | 6.3, page revue en 2026 | Site marchand : sert d'appui seulement, plusieurs erreurs |
| LepreStore — Euphrosyne Raid Guide | https://leprestore.com/guides/ffxiv/ffxiv-guides/ffxiv-euphrosyne-raid-guide/ | 2027-01-01 | décembre 2026 | Cite le CGW : ne compte pas comme recoupement |
| Pocket Guide, version d'Akurosia | https://ffxivguide.akurosia.org/ew/euphrosyne.html | 2027-01-01 | 6.3, en chantier | Identifiants des attaques et des états ; aucune consigne |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContentTextData, Map, MapMarker, ParamGrow, Quest, BNpcName, Action, Status (fr, en) | https://v2.xivapi.com/api/ | 2027-01-01 | version courante | Noms français, objectifs, cartes, formes et durées des attaques |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/z5r2/01 à `/04` | 2027-01-01 | même version | Quatre cartes, 2048 × 2048 |

Illisibles : GameSpot, Destructoid, The Nerd Stash, wiki Fandom (erreur 403), Gfinity (sans réponse). Aucun guide français trouvé. Les vidéos n'ont pas été regardées.

## euphrosyne-noms

Noms officiels lus dans XIVAPI v2 `[O]`.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Euphrosyne | Domaine divin - Euphrosyne | ContentFinderCondition 911 |
| Return to the Phantom Realm / The Face of an Explorer / A Mission in Mor Dhona | Retour à Omphalos / Explorateur Deryk / Le monde chimérique | Quest 70202, 70075, 70072 |
| Nophica / Althyk / Nymeia / Halone / Menphina | identiques | BNpcName 12065, 12062, 12061, 12064, 12063 |
| euphrosynos gigantoad / werewood / ktenos / behemoth | crapaud géant / arbre-garou / kténos / béhémoth d'Euphrosyne | BNpcName 12252, 12253, 12251, 12250 |
| euphrosynos colossus / dhruva | colosse / dhruva d'Euphrosyne | BNpcName 12255, 12254 |
| glacial spear / ceremonial pillar / ice sprite | lance de glace / pilier de glace / élémentaire de glace | BNpcName 12297, 11295, 11296 |
| Matron's Plenty / The Giving Land / Matron's Harvest | Abondance maternelle / Bénédiction de la nature / Fête des récoltes | Action 31752, 32792, 31773 |
| Spring Flowers / Summer Shade | Épanouissement printanier / Ombrage estival | Action 31760 (rayon 12), 31759 (anneau) |
| Reaper's Gale / Floral Haze / Matron's Breath | Fauche rafale / Fascination florale / Souffle de la Mère | Action 31755, 31758 (lignes larges de 8), 32235, 31775 |
| Landwaker / Sowing Circle | Éveil de la terre divine / Cercles des semences | Action 31769, 31772 (rayon 10), 31761, 31764 (rayon 5) |
| Furrow / Heavens' Earth / Abundance | Sillon sidérant / Terre des cieux / Profusion de pétales | Action 31766, 31779 (cercle de 5), 31780 |
| Roaring Rumble / Rock Throw / Sweeping Gouge | Foudre rugissante / Jeté de rocs / Perforation balayante | Action 32059, 32058, 32057 |
| Localized Maelstrom / Ecliptic Comet / Trounce | Charybde localisé / Comète écliptique / Écrabouillement | Action 32055, 32054, 32056 (éventail de 60°) |
| Spinner's Wheel / Time and Tide / Mythril Greataxe | Rouet du destin / Manipulation temporelle / Grande hache de mythril | Action 31288, 31289, 31302 (éventail de 60°) |
| Axioma / Hydroptosis / Inexorable Pull | Axiome / Hydroptôse / Manipulation gravitationnelle | Action 31303, 31301 (rayon 6), 31298 |
| Hydrorythmos / Hydrostasis / Petrai | Hydrorythme / Hydrostase / Pétra | Action 31296 (ligne large de 10), 31297 (large de 5), 31290, 31304 |
| Arcane Attraction, Attraction Reversed, Arcane Fever, Fever Reversed | Destin amoureux, amoureux opposé, enflammé, enflammé opposé | Status 3385 à 3388 |
| Frozen Perimeter / Inner Bladestorm / Rapid Sever / Aetherial Blizzard | Glaciation externe / Cisaille interne / Tranchage rapide / Glace éthérée | Action 32061, 32062, 32060, 32063 |
| Rain of Spears / Spears Three / Doom Spear | Déluge de lances / Trinité de lances / Lance du destin | Action 32121, 32120 (rayon 5), 32943 à 32945 (rayon 6) |
| Tetrapagos / Tetrapagos Thrust / Thousandfold Thrust | Tetrapagos / Transpercement tetrapagos / Transpercement millénaire | Action 32069, 32078 (rayon 10), 32079 (anneau), 32080 et 32081 (moitiés), 32089, 32087 (demi-cercle) |
| Lochos / Will of the Fury / Wrath of Halone | Lochos / Volonté de Halone / Courroux de la Conquérante | Action 32091 (60 × 30), 32094 à 32098 (anneaux de 30, 24, 18, 12, puis cercle de 6), 32100 |
| Niphas / Cheimon / Fury's Aegis | Niphas / Cheimon / Égide de la Conquérante | Action 32105 (rayon 9), 32108 (lignes larges de 10), 32112 à 32117 |
| Chalaza / Ice Dart / Ice Rondel | Khalaza / Dard glacé / Rondelle glacée | Action 32101, 32102, 32103 (rayon 6) |
| Blue Moon / Love's Light / Full Bright / First Blush | Lune bleue / Brillance de l'amour / Nuit de pleine lune / Scintillement sélénien | Action 31738, 31672, 31675, 31676 (ligne large de 25) |
| Midnight Frost / Waxing Claw / Playful Orbit | Gibbosités givrées / Griffes gardiennes / Commando complice | Action 31693, 31712 et 31713 (demi-cercle), 31714 |
| Lunar Kiss / Silver Mirror / Moonset / Winter Halo | Scintillement glaçant / Reflet glacé / Coucher de lune / Halo hivernal | Action 31737 (ligne large de 6), 31734 (rayon 7), 31690 (rayon 12), 31687 (anneau) |
| Lovers' Bridge / Selenain Mysteria / Ancient Blizzard | Lueur lunaire / Mystères séléniens / Glace ancienne | Action 31677 (6 s) et 31678 (12 s), rayon 19 ; 31420 ; 32870 (éventail de 45°) |
| Rise of the Twin Moons / Keen Moonbeam / Cratering Chill | Lever des lunes jumelles / Sillon sélénite / Frisson cratérisant | Action 32868, 31732 (rayon 6), 31727 |
| Winter Solstice / Moonset Rays | Solstice d'hiver / Rayon crépusculaire | Action 31725, 33018 |
| Interject, Head Graze, Arm's Length, Surecast (actions de joueur) | Interjection, Écorche-tête, Portée de bras, Stoïcisme | Action 7538, 7551, 7548, 7559 |

Le chien de Menphina s'appelle *Dalamud* dans les guides (nom français non lu). GE le présente comme une surprise : la fiche dit seulement « son chien ».

## euphrosyne-mission

- ContentFinderCondition 911 : niveau requis 90, synchronisé à 90, niveau d'objet requis 595, pas de plafond propre (`ItemLevelSync` à 0) ; InstanceContent 30125, territoire 1118 (`z5r2`) `[O]` ; 120 minutes (notes 6.3) `[O]`.
- Plafond d'équipement : ParamGrow, ligne 90, `ItemLevelSync` 660 `[O]`. L'équipement du raid est de niveau d'objet 620 `[O]`.
- Trois équipes de 8, chacune d'un tank, deux soigneurs et cinq DPS (page de la mission, notes 6.3) `[O]`. L'option « Sans restriction » est permise, avec trois équipes d'au moins un membre `[O]`. Queues de phénix impossibles `[O]`.
- Objectifs (InstanceContentTextData 35120 à 35125) `[O]` : franchir la terre d'abondance ; les racines de l'Arbre-Monde ; l'Arbre-Monde ; le glacier ciselé ; les quartiers de la Conquérante ; la chambre des lunes jumelles. Ils ne nomment aucun boss ; le français et l'anglais désignent les mêmes lieux.
- Boss d'après la page officielle française, dans l'ordre `[O]` : Nophica ; Althyk et Nymeia ; Halone ; Menphina. La description officielle nomme aussi Nophica. Aucun de ces noms ne dévoile l'histoire : ils ne sont pas masqués.
- Attaques visant les trois tanks, suite des étapes : CGW, GE et Imasara `[V]`.
- Ni Renforts ni Adjuration : la page et les notes n'en parlent pas `[O]`.

## euphrosyne-deblocage

- Notes 6.3 `[O]` : combattants et mages de niveau 90 ; Deryk, Mor Dhona (23.9, 9.1) ; condition : avoir fini « Explorateur Deryk ». Elles appellent la quête d'accès « Domaine divin - Euphrosyne » ; les données actuelles du jeu la nomment « Retour à Omphalos » (*Return to the Phantom Realm*), nom suivi par la fiche `[O]`. Game8 et Playguide donnent les mêmes coordonnées `[V]`.
- XIVAPI, Quest, champ PreviousQuest, en remontant `[O]` : 70202 « Retour à Omphalos » ← 70075 « Explorateur Deryk » ← 70074 « Le paradoxe du panthéon » ← 70073 « Divins démêlés » (premier raid) ← 70072 « Le monde chimérique » (début de la série, à Vieille Sharlayan) ← 70066 « Amour fraternel » (épopée, patch 6.1).
- Journal « Le Mythe éorzéen ».

## euphrosyne-patchs

- 6.3 : ajout du raid ; une pièce d'équipement par semaine ; récompenses de fin limitées `[O]`.
- 6.4 : plus de limite hebdomadaire sur l'équipement des coffres ni sur les pièces d'Euphrosyne rouillées ; raid ajouté à la mission aléatoire « raids en alliance » `[O]`.
- 6.5 : plus d'agrégats pétaloïdes inactifs en récompense de fin ; mémoquartz ajustés `[O]`.
- 7.0 : les pièces d'Euphrosyne ne sont plus données, d'après le CGW `[R]`.
- 7.2 : moins de points d'expérience `[O]`.
- Écho : non annoncé pour ce raid dans les notes lues.

## euphrosyne-salles

- Quatre cartes `[O]` : `z5r2/01` Voûte de la terre, `/02` Voûte de la glace, `/03` Sanctuaire de l'Azur, `/04` Toits du sanctuaire de l'Azur. Facteur 200 : 1 % de l'image = 10,24 m.
- Repères (MapMarker) en % `[O]` : terre d'abondance (50.0, 73.6), racines de l'Arbre-Monde (55.5, 41.6) et Arbre-Monde (54.9, 23.6) sur la première ; glacier ciselé (40.1, 54.8) et quartiers de la Conquérante (50.0, 35.3) sur la deuxième ; chambre des lunes jumelles (50.1, 49.9) sur la quatrième.
- Salles vues sur l'image : disque d'environ 68 m (terre d'abondance) ; carré d'environ 50 m (Arbre-Monde) ; deux grandes plateformes vers (49.9, 49.0) et (59.8, 37.5) pour les racines ; disque d'environ 38 m (glacier) ; disques d'environ 60 m (Halone, Menphina).
- Le lieu vient des objectifs `[O]` ; le centre et le cadre choisis sont déduits `[?]`. Appui : le rayon des attaques qui couvrent l'arène (30 m pour Halone) correspond à la taille des disques.
- Racines : le cadre montre les deux plateformes ; l'ordre (la plus proche du premier boss d'abord) est déduit du chemin `[?]`.

## euphrosyne-nophica

Recoupé par CGW, GE et Imasara au moins `[V]`, sauf mention contraire.

- Sol rose : cercle autour du boss ; sol vert : anneau, sûr dessous (toutes les sources). Prévention très courte (CGW, GE, Imasara). Ronces au bord qui blessent (CGW, Imasara) ; Skycoach écrit qu'elles tuent d'un coup : écarté.
- Fauche rafale : deux grilles l'une après l'autre ; passer en diagonale (Imasara).
- Fascination florale : quatre directions possibles (CGW, Imasara, Skycoach) ; GE ne cite que « reculer ». Première fois : 15 secondes, avec la seconde Bénédiction (GE, Imasara, Game8). Ensuite : 18 ou 35 secondes selon les joueurs (Imasara, Game8 ; durées variables : CGW).
- Souffle de la Mère : trois colonnes, puis six (CGW, GE, Skycoach) ; Imasara en compte sept au second passage : écarté.
- Éveil de la terre divine : cercles lents, qui éclatent avec la seconde grille (Imasara ; GE et CGW pour la combinaison).
- Cercles des semences : deux séries de quatre files (GE, Imasara, CGW, Playguide). Croix droite d'abord (GE) ou en X (Imasara) : la fiche ne tranche pas.
- Sillon sidérant : partage. Terre des cieux : trois tanks ; cercle (CGW, feuille Action), ligne d'après Playguide : écarté.

## euphrosyne-racines

CGW, GE et Imasara `[V]`.

- Trois crapauds géants et six arbres-garous ; puis trois kténos ; puis un béhémoth, annoncé par un grand cercle au milieu (CGW, GE).
- Charybde localisé : partagé par les trois tanks (GE, Imasara ; CGW sans le nombre).
- Comète : dégâts selon la distance. Écrabouillement : cône juste après, vers un joueur (Imasara), devant lui (CGW, GE).

## euphrosyne-duo

Recoupé par CGW, GE et Imasara au moins `[V]`, sauf mention contraire.

- Les deux dieux trop proches se lient et se renforcent (CGW, Game8, Playguide, Skycoach).
- Points de vie partagés (CGW, GE, Imasara, Playguide).
- Limite de temps : environ 8 minutes (CGW), 9 (Playguide) ; puis attaque qui tue tout le raid (CGW, Playguide, Skycoach). Le compte à rebours s'arrête dès qu'un des deux est vaincu : CGW `[R]`.
- Quelle équipe prend quel dieu : B pour Althyk et C pour Nymeia (Game8), A et C (Imasara) : désaccord `[?]`, la fiche n'attribue rien.
- Cartes : sens et couleurs d'après GE, Game8, Playguide et CGW ; états recoupés avec la feuille Status. Cœurs ou soleils, jamais les deux dans un combat : CGW `[R]`, non repris ; Playguide et Imasara disent « l'un ou l'autre ». Cartes différentes selon les joueurs après les premières (CGW, GE). Cartes à l'envers après les premières : CGW, GE, Playguide. Se préparer 2 à 3 secondes avant : Imasara.
- Accélération quand il reste environ 8 secondes (GE, Imasara) ; message du jeu « Accélération du temps dans 3 secondes… » (InstanceContentTextData 35167 à 35170) `[O]`.
- Grande hache : cône de 60° vers un joueur, après une carte non accélérée (ordre de GE et d'Imasara) ; tue presque à coup sûr (CGW) `[R]`, non repris. Cône « pas trop large » (GE), « large » (Skycoach).
- Bandes sombres permanentes (CGW, Skycoach) ; à éviter, sauf pour Manipulation gravitationnelle (toutes les sources). Douze joueurs pour Hydroptôse (Imasara) `[R]` : la fiche dit « plusieurs ».
- Hydrorythme : ligne au milieu, puis vers l'est et l'ouest (Playguide) `[R]` ; poussée annulable (Game8) `[R]`.
- Hydrostase : ordre par losanges ; deux poussées annulables sur trois (CGW, Game8).
- Flaques accélérées : la flaque reliée passe première (CGW, GE, Imasara, Playguide, Game8). Le CGW et Game8 disent que c'est la troisième ; Playguide la deuxième ou la troisième : la fiche ne donne pas de numéro fixe.
- Pétra : deux tanks, celui d'Althyk et le tank libre (Imasara, Playguide, Game8). Skycoach dit les trois : écarté.
- Vague avec carte accélérée : entrer dans la première ligne puis obéir à la carte (CGW). L'accélération touche la vague d'après le CGW, la carte d'après GE : la consigne convient aux deux.

## euphrosyne-glacier

CGW, GE et Imasara `[V]`.

- Trois colosses, six dhruvas. Cisaille interne et Glaciation externe s'interrompent (CGW, Imasara).
- Imasara cite Interjection ; qu'Écorche-tête convienne aussi vient de sa description (il interrompt) `[R]`.

## euphrosyne-halone

Recoupé par CGW, GE et Imasara au moins `[V]`, sauf mention contraire.

- Tetrapagos : quatre zones montrées, puis frappées dans le même ordre. À l'abri des deux premières, puis à l'opposé : CGW, pour la plupart des ordres seulement. Ordre tiré au sort (CGW, GE, Imasara) ; Playguide pense que le premier est fixe, sans certitude. Retenir la première et la troisième : Imasara. Deux coups reçus tuent : Skycoach `[R]`, non repris.
- Lance du destin : A au nord-ouest, B au sud, C au nord-est (Game8) ; A à l'ouest, B au sud, C à l'est (Imasara) : même répartition `[V]`. GE dit d'aller selon la lettre de son équipe et conseille des marques au nord-est, au nord-ouest et au sud. C'est une habitude de joueurs, pas une règle du jeu.
- Une tour vide blesse gravement le raid : CGW `[R]`.
- Transpercement millénaire : les cercles se rassemblent du côté frappé (CGW, GE, Game8, Playguide, Imasara).
- Lochos : deux moitiés, un quart libre (toutes les sources).
- Volonté de Halone : anneaux du bord vers le centre ; entrer dans le premier, puis rester au bord (toutes les sources). Gel (CGW, GE, Imasara).
- Lances de glace : trois, une par équipe, même répartition que les tours (Game8, Imasara) `[V]` ; une quatrième au centre. Murs de glace (CGW, Game8, GE, Imasara) ; les soins ne passent pas (GE) `[R]`. Hors des zones libres : Gelure (CGW). Lance détruite : mur levé, centre attaquable (CGW, GE, Imasara). Cheimon tourne (toutes) ; aller du côté non balayé (CGW, GE, Playguide, Imasara), Skycoach conseille de suivre la rotation : écarté ; il cesse quand une première lance tombe (GE, Playguide) `[V]`, non repris.
- Jauge : 100 = défaite (CGW, Playguide, Skycoach). Égide : plusieurs coups puis un plus fort (GE, Playguide) ; plus forte selon la jauge (Imasara, Skycoach).
- Lochos avec Transpercement : un huitième libre (CGW, Imasara).
- Khalaza : huit cercles et un partage (Imasara) ; GE ne cite que les cercles, CGW les deux. Sans incantation d'après GE ; avec, d'après Imasara et la feuille Action (3 s).
- Transpercement tetrapagos : les cercles rouges apparaissent pendant les coups (Game8) ou les annonces (CGW). Garder Sprint : Game8 `[R]`.

## euphrosyne-menphina

Recoupé par CGW, GE et Imasara au moins `[V]`, sauf mention contraire.

- Bord qui blesse après la première Lune bleue (CGW, Imasara, Skycoach).
- Grande lune : large ligne par le milieu (toutes), du nord au sud (GE) ; lune placée « quelque part au bord » (Imasara) : la fiche ne donne pas de direction.
- Gibbosités givrées : moitié avant ou arrière ; marcher sur le dessin est sans danger (Game8) `[R]`.
- Coucher de lune puis Halo hivernal : le boss finit au troisième cercle (toutes les sources).
- Quatre lunes : demi-lunes d'abord, noires ensuite (CGW, GE, Imasara, Game8) ; feuille Action : 6 puis 12 secondes.
- Quatre piliers avant 100, sinon défaite (CGW ; Skycoach, Imasara, Playguide, Game8 pour l'urgence). Élémentaires non attaquables et cônes : CGW ; cônes : GE.
- Griffe levée du chien : moitié gauche ou droite (toutes les sources). Le chien n'est pas attaquable (Imasara) `[R]`. Il va au nord d'après Playguide `[R]`, « à un bord » d'après les autres.
- Impacts : deux, à l'opposé l'un de l'autre (CGW, GE). Se placer au bord (Imasara) ; « à mi-chemin des deux » est déduit de leur place.
- Verglas : glissade courte (GE) `[R]` ; priorité au dessous de Menphina (Game8) `[R]`.
- Grande lune avec le chien au bord : la ligne d'abord, les moitiés ensuite (CGW, GE).

## euphrosyne-limites

- Schémas indicatifs, en % du recadrage (1 m ≈ 1,2 %). Tailles tirées de la feuille Action ; côtés, sens et places sont des exemples `[?]`. Distance des tours et des lances au centre : supposée, seule leur direction est sourcée `[?]`. Creux du Halo hivernal : supposé `[?]`.
- Sans schéma, faute de position sûre ou de forme adaptée : les grilles, les ronds bleu et jaune, les bandes violettes, les flaques, les trois sauts, les quatre lunes, les piliers, les deux impacts.
- Jauge de Transcendance remise à zéro au début des combats 2, 3 et 4 : Playguide seul `[R]`, non repris dans la fiche.
