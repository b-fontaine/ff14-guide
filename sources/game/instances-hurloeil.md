# Sources — fiche d'instance : Hurlœil (Garuda)

Compilé le 2026-12-30, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Les stratégies lues datent pour la plupart d'A Realm Reborn (patchs 2.0 à 2.1) : aucune ne dit avoir été revérifiée au patch 7.58. Les conseils datés (transcendance à garder pour tel moment, équipement à réunir avant d'entrer, actions de joueur disparues comme Virus ou la Ballade du mage) ne sont pas repris dans la fiche.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — The Howling Eye | https://ffxiv.consolegameswiki.com/wiki/The_Howling_Eye (lu en texte brut, `action=raw`) | 2026-12-30 | non daté (infobox à jour : Renforts, roulette gain de niveaux) | Capacités et déroulé du normal, en deux phases |
| CGW — The Howling Eye (Hard) | https://ffxiv.consolegameswiki.com/wiki/The_Howling_Eye_(Hard) (`action=raw`) | 2026-12-30 | non daté (combat de 2.0) | Déblocage, capacités, ennemis annexes, déroulé détaillé |
| CGW — The Howling Eye (Extreme) | https://ffxiv.consolegameswiki.com/wiki/The_Howling_Eye_(Extreme) (`action=raw`) | 2026-12-30 | non daté (combat de 2.1 ; cite le mage bleu) | Quatre phases, courtes |
| CGW — Gale-force Warning | https://ffxiv.consolegameswiki.com/wiki/Gale-force_Warning (`action=raw`) | 2026-12-30 | 2.1 (infobox) | La quête ouvre l'extrême ; quête précédente *Primal Nature* |
| Gamer Escape — les trois pages du même nom | https://ffxiv.gamerescape.com/wiki/The_Howling_Eye , `…_(Hard)` , `…_(Extreme)` (`action=raw`) | 2026-12-30 | 2.0 / 2.0 / 2.1 (infobox) | Quêtes de déblocage, composition, Renforts, ennemis ; aucune stratégie écrite |
| Thonky — The Howling Eye, Trial Guide | https://thonky.com/final-fantasy-xiv/duties/the-howling-eye | 2026-12-30 | page non datée | Stratégie du normal |
| FFXIV Guild — FFXIV ARR Garuda, Lady of the Vortex | https://ffxivguild.com/ff14-garuda-boss-guide-primals/ | 2026-12-30 | publié le 2013-09-05, modifié le 2018-04-12 | Version de l'épopée (normal), en deux phases |
| GameSkinny — FFXIV Garuda Hard Mode Fight Guide | https://www.gameskinny.com/tips/ffxiv-garuda-hard-mode-fight-guide/ | 2026-12-30 | publié le 2013-10-08, modifié le 2017-07-20 ; la page se dit elle-même ancienne | Déroulé du brutal en trois phases |
| FFXIV Guild — Garuda Extreme Mode (FFXIV: ARR) | https://ffxivguild.com/garuda-extreme-mode-guide-strategy-ffxiv-arr/ | 2026-12-30 | publié le 2013-11-28, patch 2.1 | Capacités, ennemis annexes et phases de l'extrême |
| Attack of the Fanboy — Final Fantasy XIV Garuda Extreme Guide | https://attackofthefanboy.com/playstation/final-fantasy-xiv-garuda-extreme-guide/ | 2026-12-30 | publié le 2014-11-17, modifié le 2018-03-08 | Déroulé de l'extrême en trois phases |
| Sportskeeda — Garuda (Extreme) Primal guide | https://www.sportskeeda.com/esports/garuda-extreme-primal-guide-for-final-fantasy-xiv | 2026-12-30 | publié le 2014-11-19 | Même texte, à peu de mots près, qu'Attack of the Fanboy : compté avec lui comme une seule source |
| Lodestone FR — Base de données d'Éorzéa, les trois défis | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/9c8db3d95b6/ , `…/b74b4328a17/` , `…/7c17ae70cc6/` | 2026-12-30 | « Version : mise à jour 7.58 » | Nom français, niveau, composition, niveau d'objet ; ne donne pas la quête de déblocage |
| XIVAPI v2, feuilles Action, Status, BNpcName, Quest, ContentFinderCondition, Map (en, fr) | https://v2.xivapi.com/api/search | 2026-12-30 | 7.58 | Noms français officiels, missions, carte |
| Cache du jeu du dépôt : quetes-jeu.json, missions.json | data/cache/ (tiré de XIVAPI) | 2026-12-30 | 7.58 | Prérequis des quêtes, missions qu'elles demandent et ouvrent |

Lus mais non retenus : la page MmoGah « The Howling Eye (Extreme Garuda) Written Text Guide » (https://www.mmogah.com/news/ffxiv/the-howling-eye-extreme-garuda-written-text-guide) ne contient que des commentaires de forum. Non lus : les wikis Fandom (protégés contre la lecture automatique), les vidéos liées par les wikis, les pages CGW des ennemis annexes (*Razor Plume*, *Satin Plume*, *Spiny Plume*, *Chirada*, *Suparna* : fiches vides de toute description).

## hurloeil-noms

Noms officiels lus dans XIVAPI v2 `[O]`. Une même action a plusieurs lignes : les lignes 656 à 665 se suivent, les séries 1379 à 1390 et 1548 à 1557 reprennent les mêmes noms ; la base ne dit pas quelle série sert à quelle version du combat. Le nom français est le même sur toutes les lignes lues, sauf mention.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Garuda | Garuda | BNpcName 1644 |
| Suparna | Suparna | BNpcName 1645 |
| Chirada | Chirada | BNpcName 1646 |
| razor plume | plume lacérante | BNpcName 1647 |
| satin plume | plume soyeuse | BNpcName 1648 |
| monolith | monolithe | BNpcName 1649 |
| spiny plume | plume perforante | BNpcName 2091 |
| Friction | Lame de vent | Action 656, 1379, 1548 |
| Downburst | Rafale descendante | Action 657, 1380, 1553 |
| Wicked Wheel | Roue mauvaise | Action 658, 1381, 1552 |
| Slipstream | Sillage | Action 659, 1382 |
| Mistral Song | Chant du mistral | Action 660, 1383 |
| Mistral Shriek | Cri du mistral | Action 661, 1384 |
| Aerial Blast | Rafale aérienne | Action 662, 1385, 1554 |
| Great Whirlwind | Grand tourbillon | Action 663, 1386 (d'autres lignes, bien plus récentes, portent « Grande tornade ») |
| Eye of the Storm | Œil du cyclone | Action 664, 1387 |
| Feather Rain | Pluie de plumes | Action 1550 |
| Cyclone | Cyclone | Action 1556 |
| Super Cyclone | Super cyclone | Action 1557 |
| Thermal Low (effet) | Basse pression | Status 379 |
| Thermal High (effet) | Haute pression | Status 380 |
| Windburn (effet) | Brûlure du vent | Status 235 et suivantes |
| Sleep (effet) | Sommeil | Status 3 |
| Stun (effet) | Étourdissement | Status 2 |
| Esuna (action de soigneur) | Guérison | Action 7568 |
| Provoke (action de tank) | Provocation | Action 7533 |

- Les piliers de pierre : la ligne BNpcName 1649, « monolithe » (*monolith*), suit immédiatement Garuda, Suparna, Chirada et les deux plumes ; c'est probablement le nom des piliers dans le jeu `[?]` (aucune source lue ne le dit). La fiche écrit « piliers de pierre », qui décrit ce qu'on voit.
- « Reckoning » : CGW et FFXIV Guild appellent ainsi, dans l'extrême, la grande attaque de Garuda sur tout le groupe. Aucune action de ce nom n'existe dans les données du jeu (recherche `Name@en="Reckoning"` vide) ; c'est une réplique de Garuda (« THE RECKONING COMES!!! », dialogues cités par CGW). Attack of the Fanboy nomme cette attaque *Aerial Blast* (et une fois « Aerial Wind », à la fin de sa phase 2) `[R]`, et la série d'actions 1548 à 1557 contient bien une Rafale aérienne (1554) : la fiche écrit Rafale aérienne (*Aerial Blast*).

Missions `[O]` (XIVAPI ContentFinderCondition, recoupé par le Lodestone) :

- 58 « Hurlœil » (*the Howling Eye*) : niveau 44, synchronisé au 46, 4 joueurs (1 tank, 1 soigneur, 2 DPS).
- 61 « Hurlœil (brutal) » (*the Howling Eye (Hard)*) : niveau 50, niveau d'objet moyen 52, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS).
- 65 « Hurlœil (extrême) » (*the Howling Eye (Extreme)*) : niveau 50, niveau d'objet moyen 65, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS).

Carte `[O]` (XIVAPI Map, lignes 39 et 402) : `r1fa/01`, « Hurlœil », SizeFactor 400. L'arène est le disque clair au centre de l'image : centre à (50 %, 50 %), diamètre d'environ 8,6 % de l'image. La carte dessine les quatre piliers, en carré légèrement tourné autour du centre, à (48,7 % ; 48,7 %), (51,1 % ; 48,9 %), (49,0 % ; 50,9 %) et (51,5 % ; 51,2 %) de l'image (mesuré sur l'image le 2026-12-30). Elle ne montre ni l'anneau de vent ni les tornades, et dessine toujours les piliers, même quand le combat les a détruits.

Quêtes `[O]` (XIVAPI Quest et cache du jeu) :

- 66055 « L'épreuve des bourrasques » (*Lady of the Vortex*), niveau 44, épopée, donnée par Cid à Gridania ; prérequis 66511 « Le nouvel Entreprise » (*Better Late than Never*). Son champ `missions` est vide dans les données : le lien avec le défi vient des wikis (ci-dessous).
- 66583 « La résurgence des Primordiaux » (*A Recurring Problem*), niveau 50, Refuge des sables, prérequis 70058 « L'ultime passe d'armes » (*The Ultimate Weapon*, épopée).
- 66584 « Quand la flamme se ravive » (*Ifrit Bleeds, We Can Kill It*), prérequis 66583 ; ouvre « le Cratère des tisons (brutal) ».
- 66693 « Un vent de panique » (*In for Garuda Awakening*), niveau 50, Refuge des sables, prérequis 66584 ; demande la mission « le Cratère des tisons (brutal) » ; ouvre « Hurlœil (brutal) ».
- 66694 « Un retour fracassant » (*In a Titan Spot*), prérequis 66693 ; demande la mission « Hurlœil (brutal) » ; ouvre « le Nombril (brutal) ».
- 66730 « Une nouvelle tempête primordiale » (*Primal Nature*), niveau 50, Refuge des sables, donnée par Urianger, prérequis 66694 ; demande la mission « le Nombril (brutal) » : la chaîne des extrêmes ne s'ouvre donc qu'après avoir vaincu Titan en brutal.
- 66731 « La furie de la Souffleuse de rafales » (*Gale-force Warning*), niveau 50, Gridania, donnée par Vorsaile Heuloix, prérequis 66730. Son champ `ouvre_mission` est vide dans les données : le lien avec l'extrême vient des wikis (ci-dessous).

## hurloeil-normal

Hurlœil (*The Howling Eye*), mission 58 : niveau 44, synchronisé au 46, 4 joueurs (1 tank, 1 soigneur, 2 DPS) `[O]` (Lodestone, XIVAPI).

- Déblocage : quête d'épopée *Lady of the Vortex* (« L'épreuve des bourrasques ») `[V]` (CGW `req-quest`, Gamer Escape `Unlock Quest`, Thonky « unlocked by the level 44 Main Scenario Quest »).
- Renforts (*Duty Support*) possibles `[V]` (CGW `modes = duty support`, Gamer Escape `Duty Support = x`).
- Un seul boss, Garuda ; ennemis annexes : plumes lacérantes (*Razor Plumes*) `[V]` (Gamer Escape `Enemies`, CGW, Thonky, FFXIV Guild).
- Les piliers : quatre piliers de pierre au milieu de l'arène servent d'abri contre certaines attaques, et il faut les protéger : les attaques de Garuda les abîment `[V]` (CGW, Thonky, FFXIV Guild : « you have one goal: Protecting the stone pillars »). Le tank emmène Garuda au bord de l'arène, loin des piliers, et personne ne reste près d'eux tant qu'ils ne servent pas d'abri `[V]` (CGW : « pull Garuda to the far edge of the boss room, away from the stone pillars » ; Thonky). Thonky fait tourner Garuda vers le nord `[R]`.
- Lame de vent (*Friction*) : vise un joueur pris au hasard et blesse aussi ce qui est près de lui, piliers compris ; les joueurs à distance et le soigneur s'écartent les uns des autres `[V]` (CGW, Thonky).
- Rafale descendante (*Downburst*) : un cône devant Garuda `[V]` (CGW : « instant frontal cleave » ; Thonky : « a large cone »). FFXIV Guild la décrit comme une zone posée sur un joueur pris au hasard `[?]` (divergence, non reprise).
- Roue mauvaise (*Wicked Wheel*) : un cercle autour de Garuda, qui abîme aussi les piliers `[V]` (CGW, Thonky, FFXIV Guild).
- Sillage (*Slipstream*) : une attaque en ligne droite devant Garuda, qui fait de gros dégâts et étourdit ; aucune marque au sol, mais on l'évite en faisant un pas de côté pendant l'incantation `[V]` (CGW : « frontal column… does not show up with a ground indicator, it can still be dodged » ; Thonky : « hits in a straight line, so players can sidestep »). L'incantation peut être interrompue `[V]` (Thonky : « an interruptable cast » ; FFXIV Guild : « Interrupt-able »).
- Chant du mistral (*Mistral Song*) : Garuda disparaît, reparaît sur un côté de la salle et souffle à travers l'arène ; de très gros dégâts sur tous ceux qu'elle a en vue ; on l'évite en se cachant derrière un pilier `[V]` (CGW, Thonky ; FFXIV Guild : « hide behind a rock opposite to her to prevent getting KO'd »). Première fois vers les trois quarts de sa vie, seconde vers la moitié, de l'autre côté de l'arène `[R]` (CGW) ; FFXIV Guild compte trois ou quatre cycles `[R]`.
- Plumes lacérantes (*Razor Plumes*) : après chaque Chant du mistral, Garuda en fait apparaître un groupe ; laissées en vie, elles abîment ou détruisent les piliers ; les DPS quittent Garuda pour les tuer tout de suite `[V]` (CGW, Thonky : « fly to the rocks… self destruct, damaging the rocks » ; FFXIV Guild). Le second groupe arrive dispersé sur les côtés de la salle : les tuer une par une `[R]` (CGW).
- Rafale aérienne (*Aerial Blast*), vers la moitié de la vie : Garuda se place au centre et frappe tout le groupe ; les dégâts dépendent de l'état des piliers, plus ils sont abîmés plus on en prend `[V]` (CGW ; FFXIV Guild : « absolutely brutal »). Se cacher derrière les piliers ne change rien `[R]` (CGW) ; FFXIV Guild parle au contraire du pilier « derrière lequel on se cache » `[?]` (divergence : la fiche du normal dit seulement que c'est l'état des piliers qui compte). Thonky : la Rafale aérienne détruit les piliers `[R]`.
- Œil du cyclone (*Eye of the Storm*), juste après : un anneau de vent occupe le pourtour de l'arène jusqu'à la fin ; il blesse lourdement quiconque y entre, il faut rester au centre `[V]` (CGW ; Thonky : « a purple swirl will surround the area » ; FFXIV Guild : « the arena becomes much smaller »).
- Seconde partie, Cri du mistral (*Mistral Shriek*) : quand Garuda se téléporte sur un côté, elle frappe en cercle autour d'elle ; s'éloigner d'elle aussitôt `[R]` (CGW seul).
- Seconde partie, Chant du mistral : Garuda le lance depuis le centre ; plus de piliers pour s'abriter, on l'évite en passant derrière elle ou sur ses côtés `[V]` (CGW : « get behind her » ; Thonky : « move to her sides or behind her » ; FFXIV Guild : à traiter comme Sillage).
- Seconde partie, plumes lacérantes : vers le quart de sa vie, elles s'en prennent aux joueurs ; les tuer vite `[V]` (CGW ; FFXIV Guild : « now explode on you »).
- Le tank garde Garuda immobile ; dans l'anneau il reste peu de place pour esquiver Sillage `[R]` (FFXIV Guild).

## hurloeil-brutal

Hurlœil (brutal) (*The Howling Eye (Hard)*), mission 61 : niveau 50, niveau d'objet moyen 52, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS) `[O]` (Lodestone, XIVAPI).

- Déblocage : niveau 50, quête d'épopée *The Ultimate Weapon*, puis les quêtes annexes *A Recurring Problem*, *Ifrit Bleeds, We Can Kill It* et *In for Garuda Awakening* `[R]` (CGW, section Unlock) ; *In for Garuda Awakening* confirmée par Gamer Escape `[V]` ; chaîne de prérequis, mission demandée (le Cratère des tisons en brutal) et mission ouverte confirmées par les données du jeu `[O]` (voir hurloeil-noms).
- Début : le tank principal tient Garuda au bord nord de l'arène ; les autres s'écartent les uns des autres et des piliers, pour que Lame de vent (*Friction*) et Roue mauvaise (*Wicked Wheel*) n'abîment pas les piliers `[V]` (CGW : « far north edge of the arena » ; GameSkinny : « the main tank will tank Garuda here [north] », « stand away from each other and away from the rocks »).
- Sillage (*Slipstream*) : attaque frontale qui étourdit ; elle ne doit toucher que le tank, qui peut lui-même l'éviter `[V]` (CGW : « tanks should avoid Slipstream by running out of her line of sight » ; GameSkinny : en traversant Garuda puis en revenant). Rafale descendante (*Downburst*) : cône devant Garuda `[R]` (CGW).
- Garuda disparaît puis reparaît à peu près toutes les 60 secondes, et souffle à travers l'arène : il faut alors qu'un pilier soit entre elle et soi `[V]` (CGW, GameSkinny). GameSkinny : touché, un joueur qui n'est pas tank est mis K.-O. d'un coup `[R]` ; CGW : « very heavy damage ».
- Première disparition : Garuda reparaît au bord nord ; se placer au sud des piliers `[V]` (CGW ; GameSkinny : « make sure you are on the south side of the rocks… it will come from the north »). GameSkinny la situe vers 90 à 95 % de la vie de Garuda `[R]`.
- Deuxième disparition : Garuda reparaît au centre, entre les piliers, et le souffle part dans toutes les directions ; mettre un pilier entre elle et soi `[V]` (CGW ; GameSkinny : « goes in all directions, so position the rocks between yourself and Garuda »).
- Noms : CGW appelle le souffle du nord Chant du mistral (*Mistral Song*) et celui du centre Cri du mistral (*Mistral Shriek*) ; GameSkinny les appelle tous deux *Mistral Shriek* `[?]` pour le nom (la fiche suit CGW).
- Troisième souffle possible, depuis l'est, si Garuda n'est pas tombée sous la moitié de sa vie ; le tank la garde alors à l'est `[R]` (GameSkinny seul).
- Plumes lacérantes (*Razor Plumes*) : après chaque souffle, un groupe apparaît et attaque les piliers ; les tuer tout de suite, avec des attaques de zone `[V]` (CGW, GameSkinny). Juste après chaque souffle, Garuda lance Lame de vent : s'écarter des piliers dès que le souffle est passé, et le tank ramène Garuda au nord `[R]` (GameSkinny). GameSkinny : juste avant la Rafale aérienne, d'autres apparaissent sur le pourtour, à tuer aussi `[R]`.
- Rafale aérienne (*Aerial Blast*), vers la moitié de la vie : Garuda va au centre ; de très gros dégâts sur tout le groupe, d'autant plus faibles qu'il reste de piliers debout `[V]` (CGW, GameSkinny). Inutile de se cacher : GameSkinny conseille de se placer d'avance au nord-nord-ouest, le tank plutôt au nord, les autres plutôt à l'ouest `[R]`, ce qui rejoint le placement de CGW pour la suite (tank au nord-ouest, joueurs à distance contre le mur ouest). GameSkinny : les quatre piliers comptent douze tronçons, il en faut six debout pour survivre `[R]`.
- Grand tourbillon (*Great Whirlwind*), seconde partie : trois tornades apparaissent dans la salle ; s'y trouver, c'est subir des dégâts énormes `[V]` (CGW : « 3 tornadoes » ; GameSkinny : des cercles verts contenant des tornades, « massive damage and knockback »). Aucune source ne situe les trois tornades sur la carte.
- Suparna et Chirada : Garuda disparaît et reparaît au sud avec deux ennemies qui ont des attaques semblables aux siennes. L'une est reliée à Garuda par un trait vert et la soigne, l'autre par un trait rouge et augmente ses dégâts. Tuer d'abord celle au trait vert, puis celle au trait rouge ; le second tank prend celle au trait rouge et la tourne dos au groupe `[V]` (CGW, GameSkinny). C'est la couleur du trait qui compte, pas le nom : traits et noms sont répartis au hasard `[R]` (GameSkinny). Laissées en vie trop longtemps, elles lancent Cri du mistral `[V]` (CGW ; GameSkinny : « before it shrieks in the center »). C'est le moment où le groupe subit le plus de dégâts : un soigneur sur le tank principal, l'autre sur le groupe `[R]` (CGW).
- Les tornades tournent : une fois les deux ennemies vaincues, les tornades se déplacent et tout le monde avance le long du bord, dans le sens des aiguilles d'une montre, le tank emmenant Garuda `[V]` (CGW, GameSkinny).
- Plume soyeuse (*Satin Plume*) : pendant ce déplacement, des plumes lacérantes et une seule plume soyeuse apparaissent ; tuer la plume soyeuse au plus vite, sinon elle endort tout le groupe (Sommeil, *Sleep*) ; laisser les plumes lacérantes, peu dangereuses à ce moment `[V]` (CGW ; GameSkinny : « only kill the Satin Plume; it is the only purple plume »).
- Œil du cyclone (*Eye of the Storm*) : quand les tornades s'effacent, tout le monde court au milieu de la salle ; l'anneau de vent couvre le pourtour `[V]` (CGW ; GameSkinny : « run to the middle immediately once the area clears »). Garuda disparaît de nouveau et revient au sud, Suparna et Chirada à l'est et à l'ouest ; même consigne, trait vert d'abord `[R]` (CGW pour les positions ; GameSkinny décrit la même reprise sans les situer).
- Ensuite l'anneau s'efface, les tornades reviennent, puis la plume soyeuse, puis les deux ennemies : le combat alterne ainsi jusqu'à la mort de Garuda `[V]` (CGW, GameSkinny : « the fight just repeats until Garuda dies »).
- Découpage : deux phases chez CGW (avant et après la Rafale aérienne), trois chez GameSkinny (qui sépare les tornades et l'anneau) ; les déroulés concordent `[V]`.

## hurloeil-extreme

Hurlœil (extrême) (*The Howling Eye (Extreme)*), mission 65 : niveau 50, niveau d'objet moyen 65, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS) `[O]` (Lodestone, XIVAPI).

- Déblocage : quête *Gale-force Warning* (« La furie de la Souffleuse de rafales ») `[V]` (CGW `req-quest` et page de la quête, « unlocks : The Howling Eye (Extreme) » ; Gamer Escape `Unlock Quest`). Elle demande d'avoir fini « Une nouvelle tempête primordiale » (*Primal Nature*), qui demande elle-même d'avoir vaincu Titan en brutal `[O]` (voir hurloeil-noms).
- Début : comme dans les autres versions, il faut protéger les piliers `[V]` (CGW : « very similar to the other versions » ; FFXIV Guild : « preserving the stones are your goal »). FFXIV Guild : tous ceux qui ne se battent pas au corps à corps se regroupent au centre exact, entre les quatre piliers, pour que Lame de vent (*Friction*) ne touche pas les pierres `[R]`. Attack of the Fanboy : le tank tient Garuda entre les deux piliers du haut `[R]`.
- Sillage (*Slipstream*) : attaque frontale évitable, qui étourdit et fait de très gros dégâts `[R]` (FFXIV Guild).
- Pluie de plumes (*Feather Rain*) : chaque fois que Garuda disparaît ou s'envole, des zones circulaires apparaissent au sol ; elles frappent vite et posent Brûlure du vent (*Windburn*), des dégâts qui durent `[V]` (CGW : « any time Garuda disappears, random AoEs will spawn » ; FFXIV Guild : à l'endroit où elle se trouvait ; Attack of the Fanboy : s'éloigner d'elle dès qu'elle saute). L'effet se cumule, et les soigneurs peuvent le retirer avec Guérison (*Esuna*) `[R]` (Attack of the Fanboy).
- Chant du mistral (*Mistral Song*) : Garuda reparaît et souffle ; s'abriter derrière un pilier, hors de sa vue `[V]` (CGW, FFXIV Guild, Attack of the Fanboy). Elle reparaît entre deux piliers `[R]` (CGW) ; elle se pose chaque fois à un autre endroit du pourtour, en tournant dans le sens des aiguilles d'une montre `[R]` (Attack of the Fanboy).
- Plumes : avec les plumes lacérantes (*Razor Plumes*) vient une plume soyeuse (*Satin Plume*) ; tuer d'abord la plume soyeuse, sinon elle endort tout le groupe `[V]` (CGW, Attack of the Fanboy). Tuer ensuite toutes les plumes lacérantes, qui s'en prennent aux piliers `[V]` (FFXIV Guild, Attack of the Fanboy : « no stone pillars equals a wipe »).
- Suparna et Chirada, vers les trois quarts de la vie de Garuda (Attack of the Fanboy `[R]` pour le seuil) : les éloigner l'une de l'autre, car proches elles deviennent bien plus résistantes `[V]` (FFXIV Guild : « they gain immense defense » ; Attack of the Fanboy : défenses magique et physique augmentées, effet cumulable). Le tank principal garde Garuda et Suparna, le second tank emmène Chirada à l'autre bout de l'arène `[V]` (FFXIV Guild, Attack of the Fanboy ; CGW : « the off-tank should hold Chirada while the main tank should hold Suparna »). Les tuer l'une après l'autre `[V]`. Ordre : Chirada d'abord pour CGW (« generally ») et Attack of the Fanboy, Suparna d'abord pour FFXIV Guild `[?]` (divergence : la fiche dit « l'une après l'autre », et cite l'ordre le plus souvent lu comme tel).
- Tant que l'une des deux est en vie, Garuda ne peut pas être blessée `[R]` (FFXIV Guild).
- Roue mauvaise (*Wicked Wheel*) : Garuda s'en sert tant que les deux ennemies sont en vie `[V]` (FFXIV Guild, Attack of the Fanboy). Celle de Suparna est assez forte pour mettre K.-O. un joueur qui n'est pas tank ; elle s'évite en s'écartant `[R]` (FFXIV Guild). Rafale descendante (*Downburst*) de Chirada : un cône très puissant, dont la cible est marquée d'un viseur `[R]` (FFXIV Guild).
- Rafale aérienne (*Aerial Blast* ; « Reckoning » chez CGW et FFXIV Guild, voir hurloeil-noms) : à la fin de cette partie, Garuda va au centre et frappe tout le groupe ; on ne peut pas l'esquiver, et on n'y survit que s'il reste assez de piliers `[V]` (CGW : « this will wipe if too many stones are destroyed » ; FFXIV Guild : « if you have enough rocks alive, Reckoning shouldn't kill you »). Se regrouper au centre `[R]` (CGW). Si Suparna et Chirada sont encore en vie à ce moment, l'équipe est mise K.-O. `[R]` (Attack of the Fanboy).
- Ensuite : Garuda détruit les piliers `[R]` (CGW) et un anneau de vent occupe le pourtour : rester au milieu, sinon on est repoussé et lourdement blessé `[V]` (FFXIV Guild, Attack of the Fanboy). Attack of the Fanboy décrit aussi cet anneau dès le début du combat `[?]` (aucune autre source ne le dit ; non repris).
- Plume perforante (*Spiny Plume*) : elle arrive avec des plumes lacérantes. Tuer les plumes lacérantes, mais pas la plume perforante `[V]` (CGW, FFXIV Guild, Attack of the Fanboy). Elle pose sur sa cible un effet qui se cumule, Basse pression (*Thermal Low*), des dégâts de vent qui durent (CGW cite la description de l'effet) ; à trois cumuls, elle déclenche Super cyclone (*Super Cyclone*), qui met toute l'équipe K.-O. ou presque `[V]` (CGW : « at 3 stacks… the party will wipe » ; FFXIV Guild ; Attack of the Fanboy). Les tanks se la reprennent à deux cumuls, avec Provocation (*Provoke*) `[V]` (CGW : « tanks must swap enmity on the spiny plume at 2 stacks » ; FFXIV Guild : « provoking the Spiny Plume before its target reaches 3 stacks »). FFXIV Guild : l'amener à peu de vie en attendant `[R]`.
- La bulle : quand Garuda disparaît, tuer la plume perforante. En mourant elle explose (s'écarter), puis laisse au sol une zone protégée où tout le groupe se réfugie : dedans, l'attaque de Garuda qui suit fait beaucoup moins mal ; dehors, l'équipe est mise K.-O. `[V]` (CGW : « dodge the Spiny Plume's AoE when it dies and hide under its shield » ; FFXIV Guild : « Safe Zone » ; Attack of the Fanboy : « Sacred Bubble »). La bulle donne l'effet Haute pression (*Thermal High*) `[R]` (Attack of the Fanboy). Ne tuer la plume ni trop tôt ni trop tard `[R]` (FFXIV Guild).
- Les tornades : Garuda fait apparaître une plume perforante, Chirada, Suparna et de grandes tornades qui restent en place ; il reste quatre zones sûres, au nord-ouest, au nord-est, au sud-ouest et au sud-est `[V]` (CGW : « safe spots in the northwest, northeast, southwest, and southeast » ; FFXIV Guild : cinq tornades en croix, « four safe pockets », près de l'emplacement des anciens piliers ; Attack of the Fanboy : cinq tourbillons fixes, quelques endroits sûrs). Aucune source ne situe précisément les tornades. Pour les zones sûres, FFXIV Guild est le seul à donner un repère (l'emplacement des anciens piliers) `[R]` : le schéma de la fiche le suit ; Attack of the Fanboy parle de zones sûres « on the edge of the map » `[?]` (divergence).
- Pendant les tornades : mêmes consignes pour Suparna et Chirada (séparées, l'une après l'autre) et pour la plume perforante (échange à deux cumuls, ne la tuer que lorsque Garuda disparaît) `[V]` (CGW, FFXIV Guild, Attack of the Fanboy). Le groupe peut se répartir sur deux zones sûres, un soigneur dans chacune, les deux tanks face à face de part et d'autre de l'arène `[R]` (Attack of the Fanboy). Il y a un peu plus d'une minute pour tuer les deux ennemies avant la Rafale aérienne suivante `[R]` (Attack of the Fanboy).
- Le combat alterne ensuite anneau de vent et tornades jusqu'à la mort de Garuda `[V]` (CGW : « you'll cycle between Phase 3 and Phase 4 until Garuda dies » ; FFXIV Guild).
- Découpage : quatre phases chez CGW, trois chez FFXIV Guild et chez Attack of the Fanboy ; les déroulés concordent, sauf sur les points signalés `[?]` ci-dessus.
