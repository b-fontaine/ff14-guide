# Sources — fiche d'instance : le Nombril (Titan)

Compilé le 2026-12-30, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Les stratégies lues datent pour la plupart d'A Realm Reborn (patchs 2.0 à 2.1) : aucune ne dit avoir été revérifiée au patch 7.58. Les conseils datés (compositions à un seul tank ou trois soigneurs, points de vie à atteindre, transcendance à garder pour le cœur) ne sont pas repris dans la fiche.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — The Navel | https://ffxiv.consolegameswiki.com/wiki/The_Navel (lu en texte brut, `action=raw`) | 2026-12-30 | non daté (infobox à jour : Renforts, roulette gain de niveaux) | Stratégie du normal par tranches de vie, sans nom d'action |
| CGW — The Navel (Hard) | https://ffxiv.consolegameswiki.com/wiki/The_Navel_(Hard) (`action=raw`) | 2026-12-30 | non daté (combat de 2.0 ; un conseil dit « in the current patch ») | Déblocage, capacités, enchaînements des cinq phases, conseils |
| CGW — The Navel (Extreme) | https://ffxiv.consolegameswiki.com/wiki/The_Navel_(Extreme) (`action=raw`) | 2026-12-30 | non daté (combat de 2.1 ; cite Portée de bras) | Quatre phases et leurs enchaînements |
| Gamer Escape — les trois pages du même nom | https://ffxiv.gamerescape.com/wiki/The_Navel , `…_(Hard)` , `…_(Extreme)` (`action=raw`) | 2026-12-30 | 2.0 / 2.0 / 2.1 (infobox) | Quêtes de déblocage, composition, Renforts, ennemis ; aucune stratégie écrite |
| Thonky — The Navel, Trial Guide | https://thonky.com/final-fantasy-xiv/duties/the-navel | 2026-12-30 | page non datée (cite Portée de bras et Stoïcisme) | Stratégie du normal, avec les noms des actions |
| FFXIV Guild — FFXIV ARR Titan Hard Mode | https://ffxivguild.com/ffxiv-arr-titan-hard-mode-guide-strategy/ | 2026-12-30 | publié le 2013-10-11, modifié le 2018-04-13 | Capacités, conseils par rôle, trois phases du brutal |
| FFXIV Guild — Titan Extreme Mode (FFXIV: ARR) | https://ffxivguild.com/titan-extreme-mode-guide-strategy-ffxiv-arr/ | 2026-12-30 | publié le 2013-11-30, patch 2.1 | Capacités nouvelles et enchaînements de l'extrême |
| Lodestone FR — Base de données d'Éorzéa, les trois défis | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/859d01176cd/ , `…/349d6ca4465/` , `…/589c727302e/` | 2026-12-30 | « Version : mise à jour 7.58 » | Nom français, niveau, composition, boss ; ne donne pas la quête de déblocage |
| XIVAPI v2, feuilles Action, Status, BNpcName, Quest, ContentFinderCondition, Map (en, fr) | https://v2.xivapi.com/api/search | 2026-12-30 | schéma `exdschema@2:rev:e773c41a90aed788cf4c1c48469fa85618ef01fb` | Noms français officiels, missions, carte |
| Cache du jeu du dépôt : quetes-jeu.json, missions.json | data/cache/ (tiré de XIVAPI) | 2026-12-30 | 7.58 | Prérequis des quêtes, missions qu'elles ouvrent |

Non lus : pas de page Thonky pour le brutal ni l'extrême ; les vidéos liées par les wikis ne sont pas des sources lues.

## nombril-noms

Noms officiels lus dans XIVAPI v2 `[O]`. Une même action a plusieurs lignes (une par version du combat) : les lignes 641 à 652 se suivent, d'autres séries (1360 à 1366, 1463 à 1477) reprennent les mêmes noms ; la base ne dit pas quelle série sert à quelle version. Le nom français est le même sur toutes les lignes lues.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Titan | Titan | BNpcName 1801 |
| Titan's heart | cœur de Titan | BNpcName 1802 |
| bomb boulder | bombo rocher | BNpcName 1803 |
| granite gaol | geôle de granite | BNpcName 1804 |
| granite gaoler | geôlier de granite | BNpcName 2325 |
| Rock Buster | Casse-roc | Action 641, 1463 |
| Tumult | Tumulte | Action 642, 1465 |
| Mountain Buster | Casse-montagnes | Action 643, 1464 |
| Weight of the Land | Poids de la terre | Action 644, 1469 |
| Rock Throw | Jeté de rocs | Action 645 |
| Landslide | Glissement de terrain | Action 650, 1467 |
| Geocrush | Broie-terre | Action 651, 1472 |
| Earthen Fury | Fureur tellurique | Action 652, 1473 |
| Upheaval | Bouleversement | Action 1466, 1474 (les lignes 7387, 8484 et 8766, « Révolte », sont une action de joueur) |
| Granite Sepulchre | Sépulture de granite | Action 1477 |
| Damage Down (effet) | Malus de dégâts | Status 62 |
| Arm's Length (action de joueur) | Portée de bras | Action 7548 |
| Surecast (action de joueur) | Stoïcisme | Action 7559 |
| Esuna (action de soigneur) | Guérison | Action 7568 |
| Provoke (action de tank) | Provocation | Action 7533 |

Missions `[O]` (XIVAPI ContentFinderCondition) :

- 57 « le Nombril » (*the Navel*) : niveau 34, synchronisé au 36, 4 joueurs (1 tank).
- 60 « le Nombril (brutal) » (*the Navel (Hard)*) : niveau 50, IL moyen 57, 8 joueurs (2 tanks).
- 64 « le Nombril (extrême) » (*the Navel (Extreme)*) : niveau 50, IL moyen 67, 8 joueurs (2 tanks).

Carte `[O]` (XIVAPI Map, lignes 33 et 403) : `s1fa/00`, « Le Nombril », SizeFactor 400. L'arène est le disque clair au centre de l'image : centre à (50 %, 50 %), diamètre d'environ 10,5 % de l'image (mesuré sur l'image le 2026-12-30). La carte ne montre ni les murs du début ni les rétrécissements successifs.

Quêtes `[O]` (XIVAPI Quest et cache du jeu) :

- 66393 « Titan, l'Ébranleur des terres » (*Lord of Crags*), niveau 34, épopée, Haute-Noscea ; prérequis 66392 « Au lac sifflera trois fois » (*As You Wish*). Son champ `missions` est vide dans les données : le lien avec le défi vient des wikis (ci-dessous).
- 66583 « La résurgence des Primordiaux » (*A Recurring Problem*), niveau 50, Refuge des sables, prérequis 70058 « L'ultime passe d'armes » (*The Ultimate Weapon*, épopée).
- 66584 « Quand la flamme se ravive » (*Ifrit Bleeds, We Can Kill It*), prérequis 66583 ; ouvre « le Cratère des tisons (brutal) ».
- 66693 « Un vent de panique » (*In for Garuda Awakening*), niveau 50, Refuge des sables, prérequis 66584 ; demande la mission « le Cratère des tisons (brutal) » ; ouvre « Hurlœil (brutal) ».
- 66694 « Un retour fracassant » (*In a Titan Spot*), niveau 50, Refuge des sables, prérequis 66693 ; demande la mission « Hurlœil (brutal) » ; ouvre « le Nombril (brutal) ».
- 66730 « Une nouvelle tempête primordiale » (*Primal Nature*), niveau 50, Refuge des sables, prérequis 66694 ; demande la mission « le Nombril (brutal) » : la chaîne des extrêmes ne s'ouvre donc qu'après avoir vaincu Titan en brutal.
- 66731 « La furie de la Souffleuse de rafales » (*Gale-force Warning*), niveau 50, Gridania, prérequis 66730.
- 66732 « La rage de l'Ébranleur des terres » (*Quake Me Up Before You O'Ghomoro*), niveau 50, Refuge des sables, prérequis 66731. Son champ `ouvre_mission` est vide dans les données : le lien avec l'extrême vient des wikis (ci-dessous).

## nombril-normal

Le Nombril (*The Navel*), mission 57 : niveau 34, synchronisé au 36, 4 joueurs (1 tank, 1 soigneur, 2 DPS) `[O]` (Lodestone, XIVAPI).

- Déblocage : quête d'épopée *Lord of Crags* (« Titan, l'Ébranleur des terres ») `[V]` (CGW `req-quest`, Gamer Escape `Unlock Quest`, Thonky « unlocked by the level 34 Main Scenario Quest »).
- Renforts (*Duty Support*) possibles `[V]` (CGW `modes = duty support`, Gamer Escape `Duty Support = x`).
- Un seul boss, Titan ; ennemis annexes : cœur de Titan, geôle de granite `[V]` (Gamer Escape `Enemies`, Lodestone pour le boss, CGW et Thonky dans le texte).
- Dès le début : Tumulte (*Tumult*), un piétinement qui blesse tout le groupe, revient régulièrement `[V]` (CGW : « periodically stomps causing damage to the entire party » ; Thonky le nomme). Casse-roc (*Rock Buster*) : Thonky le décrit comme une attaque en cône et demande au tank de tourner Titan dos au groupe `[R]` ; CGW dit seulement que Titan s'en tient à des coups de mêlée sur sa cible principale jusqu'à 80 %, et la page du brutal en fait un coup sur la seule cible `[?]` pour la forme en cône.
- Broie-terre (*Geocrush*) : Titan saute et quitte l'arène, un anneau rouge marque le bord, puis il retombe au centre en faisant de gros dégâts à tous ; la partie marquée s'effondre. Plus on est près de l'anneau (donc loin du centre), moins on prend de dégâts `[V]` (CGW, Thonky). Rester sur l'anneau, c'est tomber avec le bord et mourir `[R]` (Thonky : « you will fall into the lava … and die »). Premier saut à 80 % de la vie de Titan `[R]` (CGW) ; Thonky : « after taking a certain amount of damage ». Thonky compte un deuxième Broie-terre qui rétrécit encore l'arène, le dernier du combat `[R]` ; CGW décrit un deuxième saut vers 50 %, juste avant le cœur.
- Glissement de terrain (*Landslide*), après le premier saut : une onde de choc en ligne droite qui repousse ; un joueur touché près du bord tombe de la plateforme et meurt `[V]` (CGW : « knock players off the platform to their death » ; Thonky : repoussé de presque la moitié de la plateforme). La ligne vise un joueur pris au hasard `[R]` (Thonky). On a largement le temps de sortir de la ligne `[R]` (CGW). Se tenir près du centre, ou utiliser une action qui empêche d'être repoussé comme Portée de bras (*Arm's Length*) ou Stoïcisme (*Surecast*), sauve aussi de la chute `[R]` (Thonky).
- Vers 50 % (CGW) : Titan saute une nouvelle fois et retombe au centre, puis le cœur de Titan (*Titan's Heart*) apparaît sur sa poitrine ; tout le monde attaque le cœur `[V]` (CGW, Thonky). CGW : Titan lui-même n'est plus attaquable, et il faut détruire le cœur au plus vite, sinon l'attaque qui suit met toute l'équipe K.-O. `[R]`.
- Geôle de granite (*Granite Gaol*), à partir du cœur : Titan enferme un joueur pris au hasard dans un rocher ; le joueur ne peut plus rien faire ; les autres frappent la geôle pour le libérer `[V]` (CGW, Thonky). Geôle non détruite à temps : elle disparaît et le joueur prend de gros dégâts, Sépulture de granite (*Granite Sepulchre*) `[R]` (Thonky).
- Poids de la terre (*Weight of the Land*) : un cercle tourbillonnant sous des joueurs pris au hasard ; en sortir `[R]` (Thonky, qui le cite pendant la phase du cœur). CGW décrit, une fois le cœur détruit, une dernière capacité, des rochers qui tombent du plafond et qu'il faut éviter, sans la nommer `[R]` : c'est peut-être la même `[?]`.
- Cœur détruit : Titan saute, retombe, devient un moment invulnérable et lance Fureur tellurique (*Earthen Fury*), de gros dégâts sur tout le groupe ; le soigneur prépare ses soins avant et soigne après `[R]` (Thonky).
- Après le cœur : Titan garde toutes ses capacités, enchaîne deux Tumulte de suite, et enferme un joueur deux coups après chaque Glissement de terrain `[R]` (CGW).

## nombril-brutal

Le Nombril (brutal) (*The Navel (Hard)*), mission 60 : niveau 50, IL moyen 57, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS) `[O]` (Lodestone, XIVAPI ; Gamer Escape pour la composition).

- Déblocage : niveau 50, quête d'épopée *The Ultimate Weapon*, puis les quêtes annexes *A Recurring Problem*, *Ifrit Bleeds, We Can Kill It*, *In for Garuda Awakening* et *In a Titan Spot* `[R]` (CGW, section Unlock) ; *In a Titan Spot* confirmée par Gamer Escape `[V]` ; chaîne de prérequis, missions demandées et mission ouverte confirmées par les données du jeu `[O]` (voir nombril-noms).
- La chute : être repoussé hors de la plateforme tue sur le coup `[R]` (CGW, conseil 1 : « You can instant-die if you get pushed off the ledge ») ; FFXIV Guild dit seulement qu'un joueur touché par Glissement de terrain tombe très probablement et que le combat est alors presque perdu. Les deux s'accordent sur le fait qu'on tombe et que la chute met hors combat `[V]`. Un joueur tombé peut aujourd'hui être ranimé, ce qui n'était pas le cas à la sortie du combat `[R]` (CGW, conseil 4).
- Glissement de terrain (*Landslide*), dès le début : une colonne droite partant de Titan, qui blesse et repousse ; touché, on tombe de la plateforme : l'éviter passe avant tout `[V]` (CGW, FFXIV Guild). CGW dit dans ses conseils qu'il vise un joueur pris au hasard, dans ses capacités qu'il part devant Titan ; FFXIV Guild parle d'une poussée frontale `[?]` pour la cible.
- Tumulte (*Tumult*) : piétinements qui blessent tout le groupe, plusieurs de suite `[V]` ; jusqu'à sept selon la vie de Titan (CGW), six puis huit sous 25 % environ après le cœur (FFXIV Guild) `[R]` pour les nombres.
- Broie-terre (*Geocrush*) : Titan saute, un grand cercle rouge marque le pourtour, puis il retombe au centre ; les dégâts sont plus forts près du centre ; le pourtour marqué est détruit, la plateforme rétrécit à chaque saut `[V]` (CGW, FFXIV Guild). Il n'y a pas de poussée à l'atterrissage : rester à l'intérieur du cercle rouge, juste devant la ligne `[R]` (CGW, conseil 2). Se regrouper ensuite pour que les soigneurs soignent tout le monde d'un coup `[R]` (FFXIV Guild).
- Poids de la terre (*Weight of the Land*), à partir de la deuxième phase : des cercles de sable sous quatre joueurs pris au hasard, qui explosent après quelques secondes et font de gros dégâts `[V]` (CGW ; FFXIV Guild : repérer à l'avance où courir). Le tank tient Titan près du bord pour laisser au groupe la place de bouger derrière lui `[R]` (FFXIV Guild).
- Bombo rochers (*Bomb Boulders*), à partir de la troisième phase : de nombreuses bombes tombent dans la salle et explosent dans l'ordre où elles sont tombées, gros dégâts autour d'elles `[V]` (CGW ; FFXIV Guild : « the first bomb to light up is the first bomb to go »). Elles ne peuvent pas être détruites à niveau synchronisé : regarder l'ordre et esquiver `[R]` (CGW, conseil 3). FFXIV Guild décrit trois dispositions : en cercle (explosions à la suite, dans le sens des aiguilles d'une montre), avec un abri à un point cardinal, et, seulement après le cœur, trois rangées parallèles dont celle du milieu explose en premier (attendre du côté de la dernière rangée tombée, puis passer au milieu dès qu'il a explosé) `[R]`.
- Jeté de rocs (*Rock Throw*) : une marque en forme d'horloge sous un joueur pris au hasard, qui se retrouve après quelques secondes enfermé dans une geôle de granite (*Granite Gaol*) ; il ne peut plus bouger ni agir ; les autres frappent la geôle pour le libérer `[V]` (CGW, FFXIV Guild). Libéré, il porte un affaiblissement que les soigneurs peuvent retirer `[V]` (CGW : Malus de dégâts, *Damage Down*, « cleansable » ; FFXIV Guild : « determination down », à retirer par les soigneurs). Titan lance parfois Glissement de terrain sur le joueur enfermé : attendre que le Glissement soit passé avant de le libérer `[R]` (FFXIV Guild).
- Le cœur, vers 50 % de la vie (FFXIV Guild ; CGW ne donne pas de seuil) : le cœur de Titan doit être détruit avant la fin de la phase, sinon Fureur tellurique (*Earthen Fury*) tue tout le groupe ; détruit à temps, elle ne fait que des dégâts modérés à tous `[V]` (CGW, FFXIV Guild). Pendant cette phase : Jeté de rocs, Glissement de terrain, Poids de la terre, Tumulte, deux fois `[V]` (enchaînements de CGW phase 4 et de FFXIV Guild, identiques). À la deuxième geôle, finir d'abord le cœur puis libérer aussitôt le joueur : enfermé au moment de Fureur tellurique, il meurt `[R]` (FFXIV Guild).
- Après le cœur : Casse-montagnes (*Mountain Buster*), un coup frontal très fort sur la cible de Titan `[V]` (CGW : « frontal attack that deals heavy damage to Titan's target » ; FFXIV Guild : « heavy hitting frontal cone attack »). Ne pas rester près du tank ; le tank prépare une protection, les soigneurs le remontent avant le coup puis soignent le groupe pour les Tumulte `[R]` (FFXIV Guild). Enchaînement lu : Casse-montagnes, Tumulte, Poids de la terre, bombes et Glissement de terrain, Casse-montagnes, Poids de la terre, Jeté de rocs, Glissement de terrain, et on recommence `[V]` (CGW phase 5, FFXIV Guild « 3rd Phase », à l'ordre de la geôle près).
- Découpage : cinq phases chez CGW (trois avant le cœur, séparées par les Broie-terre), trois chez FFXIV Guild (avant le cœur, cœur, après le cœur) ; les enchaînements concordent `[V]`.

## nombril-extreme

Le Nombril (extrême) (*The Navel (Extreme)*), mission 64 : niveau 50, IL moyen 67, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS) `[O]` (Lodestone, XIVAPI ; Gamer Escape pour la composition).

- Déblocage : quête *Quake Me Up Before You O'Ghomoro* (« La rage de l'Ébranleur des terres ») `[V]` (CGW `req-quest`, Gamer Escape `Unlock Quest`). Elle demande d'avoir fini « La furie de la Souffleuse de rafales » (*Gale-force Warning*) `[O]` (voir nombril-noms).
- Placement : tous ceux qui ne tiennent pas Titan, soigneurs et joueurs à distance compris, se regroupent juste derrière lui ; le tank le tient au bord de l'arène, tourné vers l'extérieur `[R]` (CGW).
- Glissement de terrain (*Landslide*) : une attaque devant Titan en première phase (CGW la dit « en cône »), puis trois directions à la fois en deuxième phase, puis cinq à partir du cœur `[V]` (CGW : « now goes in three directions », « now goes in five directions » ; FFXIV Guild : « 5 Direction Landslide – an upgrade from the 3 direction »). À cinq directions, le tank doit esquiver lui aussi `[R]` (FFXIV Guild). Le `[V]` vaut pour l'existence des trois puis cinq directions, pas pour le moment exact : CGW place les cinq directions pendant la phase du cœur, FFXIV Guild les range sous « Post-Heart ». Aucune source ne dit dans quel sens partent les couloirs par rapport à Titan.
- Casse-montagnes (*Mountain Buster*) : pose sur le tank un effet cumulable qui augmente les dégâts qu'il subit `[R]` (FFXIV Guild) ; les tanks s'échangent Titan tous les deux ou trois cumuls `[R]` (CGW). Les deux sources lues s'accordent sur l'existence des cumuls `[V]`.
- Poids de la terre (*Weight of the Land*) : une zone sous chaque joueur ; le groupe reste serré pour que les zones tiennent peu de place, puis en sort ensemble `[R]` (CGW). Après le cœur, il part deux fois de suite : esquiver vers l'extérieur, puis revenir vers l'intérieur `[R]` (FFXIV Guild ; CGW note deux Poids de la terre de suite dans l'enchaînement de la phase 4 `[V]` pour le doublé).
- Fin de la première phase : Titan saute et fait tomber le bord de l'arène, marqué en rouge (Broie-terre, *Geocrush*) `[V]` (CGW ; FFXIV Guild : à 85 % de sa vie `[R]`). Un second Broie-terre ouvre la phase du cœur `[V]` (CGW : l'enchaînement de la phase 3 commence par « Geocrush » ; FFXIV Guild : « Geocrush (If life at 55% or lower) »).
- Geôles de granite, à partir de la deuxième phase : deux joueurs visés à la fois, de préférence un DPS et un soigneur `[V]` (CGW : « preferentially » ; FFXIV Guild : « ALWAYS targets a healer + dps »). Une geôle non détruite à temps écrase le joueur `[R]` (FFXIV Guild). Placement lu : le DPS visé se met juste sous Titan, le soigneur visé court au bord opposé ; on libère le DPS d'abord, puis le soigneur `[V]` (CGW ; c'est la stratégie « B » de FFXIV Guild, qui cite aussi l'inverse, soigneur sous Titan, comme plus prudente). CGW : un trait jaune entre les deux joueurs signale qu'ils sont trop près l'un de l'autre ; FFXIV Guild dit au contraire que deux geôles proches divisent les dégâts par deux `[?]` (divergence, non reprise).
- Bouleversement (*Upheaval*), après les geôles : repousse tout le monde à partir de Titan et peut faire tomber de la plateforme `[V]` (CGW, FFXIV Guild). Titan est tenu près du bord et tout le monde, tank compris s'il n'utilise pas Portée de bras (*Arm's Length*), se regroupe derrière lui avant la fin de l'incantation, pour être repoussé vers l'intérieur `[R]` (CGW).
- Bombo rochers (*Bomb Boulders*) : la première disposition couvre les deux tiers de l'arène, tous vont dans la partie libre `[V]` (CGW ; FFXIV Guild : « One-side bombs »). Les suivantes sont en cercle : attendre que les premières bombes explosent, puis se placer là où elles viennent d'exploser `[R]` (CGW ; FFXIV Guild les appelle « Clock Bombs »). Après le cœur, d'autres dispositions tombent en plusieurs endroits à la fois `[R]` (CGW) : FFXIV Guild décrit une disposition en astérisque (les bombes en croix explosent d'abord, puis celles en X, puis celle du centre), trois rangées, et des « superbombes » sans aucun abri, où il faut détruire une bombe du bord pour s'y abriter `[R]`.
- Le cœur, à 55 % de la vie de Titan `[V]` (CGW : « starts when Titan reaches 55% health » ; FFXIV Guild : Broie-terre « if life at 55% or lower »). Tout le groupe attaque le cœur de Titan, en continuant d'esquiver Glissement de terrain, Poids de la terre, bombes en cercle et de libérer les geôles `[V]`. Le cœur doit tomber avant le troisième Poids de la terre de la phase, sinon Fureur tellurique (*Earthen Fury*) met l'équipe K.-O. `[R]` (CGW ; FFXIV Guild situe la limite au même endroit de l'enchaînement).
- Après le cœur : des geôliers de granite (*Granite Gaolers*) entrent dans le combat `[V]` (CGW, FFXIV Guild, Gamer Escape `Enemies`). Trop près de Titan, ils le renforcent ; ils ont leur propre Glissement de terrain et une attaque de zone ; vaincus, ils laissent au sol une flaque qui ralentit et blesse quiconque y marche `[R]` (FFXIV Guild).
- Limite de temps : dix minutes après le début du combat, Titan enchaîne de longs Bouleversement qui repoussent plus loin que la largeur de la plateforme ; les actions qui empêchent d'être repoussé ne font que retarder la défaite. Les joueurs appellent cela un « soft enrage » `[R]` (CGW).
- Enchaînements complets : CGW et FFXIV Guild en donnent chacun une liste par phase ; elles concordent dans les grandes lignes mais pas action par action `[R]` chacune. La fiche ne les recopie pas.
