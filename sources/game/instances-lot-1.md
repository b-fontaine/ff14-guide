# Sources — fiches d'instance, lot 1 (le Cratère des tisons)

Compilé le 2026-12-30, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Les stratégies lues datent pour la plupart d'A Realm Reborn (patchs 2.0 à 2.1) : le combat n'a pas été refait depuis d'après ces pages, mais aucune ne dit avoir été revérifiée au patch 7.58. Les conseils datés (étourdir Ifrit, Transcendance d'un mage noir sur les pals) ne sont pas repris dans la fiche.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — The Bowl of Embers | https://ffxiv.consolegameswiki.com/wiki/The_Bowl_of_Embers (lu en texte brut, `action=raw`) | 2026-12-30 | non daté (page actuelle du wiki ; infobox à jour : Renforts, roulette gain de niveaux) | Stratégie par tranches de vie |
| CGW — The Bowl of Embers (Hard) | https://ffxiv.consolegameswiki.com/wiki/The_Bowl_of_Embers_(Hard) (`action=raw`) | 2026-12-30 | stratégie écrite « as of patch 2.1 » | Déblocage, quatre phases |
| CGW — The Bowl of Embers (Extreme) | https://ffxiv.consolegameswiki.com/wiki/The_Bowl_of_Embers_(Extreme) (`action=raw`) | 2026-12-30 | non daté (combat de 2.1) | Capacités et quatre phases |
| Gamer Escape — les trois pages du même nom | https://ffxiv.gamerescape.com/wiki/The_Bowl_of_Embers , `…_(Hard)` , `…_(Extreme)` (`action=raw`) | 2026-12-30 | 2.0 / 2.0 / 2.1 (infobox) | Quêtes de déblocage, composition, Renforts ; aucune stratégie écrite |
| Thonky — The Bowl of Embers, Trial Guide | https://thonky.com/final-fantasy-xiv/duties/the-bowl-of-embers | 2026-12-30 | page non datée | Stratégie du normal ; pas de page brutal ni extrême (404) |
| FFXIV Guild — FFXIV ARR Ifrit Hard Mode | https://ffxivguild.com/ffxiv-arr-ifrit-hard-mode-guide-strategy/ | 2026-12-30 | publié le 2013-09-21, modifié le 2018-04-13 | Stratégie du brutal (avant 2.1 pour l'étourdissement) |
| FFXIV Guild — Ifrit Extreme Mode (FFXIV: ARR) | https://ffxivguild.com/ifrit-extreme-mode-guide-strategy-ffxiv-arr/ | 2026-12-30 | publié le 2013-11-30, patch 2.1 | Capacités et trois cycles de pals |
| Lodestone FR — Base de données d'Éorzéa, les trois défis | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/c3e6020e9e6/ , `…/2640986aff3/` , `…/6af1a94ccca/` | 2026-12-30 | « Version : mise à jour 7.58 » | Composition, niveau, IL ; ne donne pas la quête de déblocage |
| XIVAPI v2, feuilles Action, Status, BNpcName, Quest (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/Quest | 2026-12-30 | version de données a6763f1ad063eb10 | Noms français officiels |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-30 | 7.58 | Missions 56, 59, 63 ; prérequis des quêtes |

Illisibles ou non lus : GuideStrats (pages brutal et extrême en 404), Prima Games et GameSkinny (403), guildwork.com (page vide), Icy Veins (pas de page sur ces versions).

## tisons-noms

Noms officiels lus dans XIVAPI v2 `[O]` (les numéros de ligne voisins 452 à 458 et 1530 à 1535 sont ceux d'Ifrit) :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Ifrit | Ifrit | BNpcName 1185 |
| infernal nail | pal infernal | BNpcName 1186 |
| Sear | Carbonisation | Action 452 |
| Incinerate | Incinération | Action 453 |
| Vulcan Burst | Explosion volcanique | Action 454 |
| Eruption | Éruption | Action 455 |
| Radiant Plume | Panache radiant | Action 456 |
| Crimson Cyclone | Cyclone écarlate | Action 457 |
| Hellfire | Flammes de l'enfer | Action 458 |
| Infernal Fetters | Chaînes infernales | Action 1534, Status 377 |
| Infernal Surge | Brasier infernal | Action 1535 |
| Searing Wind (effet sur le soigneur) | Fournaise | Status 376 (l'action 1530 du même nom anglais s'appelle « Carbonisation ») |
| Suppuration | Morsure du feu | Status 375 |
| Provoke (action de tank) | Provocation | Action 7533 |
| Shirk (action de tank) | Dérobade | Action 7537 |

Quêtes `[O]` (XIVAPI Quest et cache du jeu) :

- 65879 « L'épreuve des flammes » (*Lord of the Inferno*), niveau 20, épopée, Refuge des sables. Son champ `missions` est vide dans les données : le lien avec le défi vient des wikis (ci-dessous).
- 66583 « La résurgence des Primordiaux » (*A Recurring Problem*), niveau 50, prérequis 70058 « L'ultime passe d'armes » (*The Ultimate Weapon*, épopée).
- 66584 « Quand la flamme se ravive » (*Ifrit Bleeds, We Can Kill It*), prérequis 66583 ; ouvre la mission « le Cratère des tisons (brutal) » d'après les données.
- 66733 « Le brasier du Seigneur des flammes » (*Ifrit Ain't Broke*), niveau 50, Refuge des sables, prérequis 66732 « La rage de l'Ébranleur des terres » (*Quake Me Up Before You O'Ghomoro*).

## tisons-normal

Le Cratère des tisons (*The Bowl of Embers*), mission 56 : niveau 20, synchronisé au 22, 4 joueurs (1 tank, 1 soigneur, 2 DPS) `[O]` (Lodestone, cache du jeu).

- Déblocage : quête d'épopée *Lord of the Inferno* (« L'épreuve des flammes ») `[V]` (CGW `req-quest`, Gamer Escape `Unlock Quest`, Thonky « unlocked by the level 20 Main Scenario Quest »).
- Renforts (*Duty Support*) possibles `[V]` (CGW `modes = duty support`, Gamer Escape `Duty Support = x`).
- Un seul boss, Ifrit `[V]`.
- 100 % à 76 % de vie : Incinération (*Incinerate*), souffle de feu en cône devant Ifrit ; le tank tourne Ifrit dos au groupe `[V]` (CGW, Thonky). Explosion volcanique (*Vulcan Burst*) : CGW dit qu'elle part d'Ifrit, repousse et qu'on est à l'abri au bord de l'arène ; Thonky dit qu'elle touche tous les joueurs `[?]` (divergence, non reprise).
- 75 % à 51 % : Éruption (*Eruption*), zone sous un joueur pris au hasard, signalée par des fissures rougeoyantes (CGW) ou un marqueur de feu (Thonky) ; s'en écarter `[V]`.
- 50 % : un pal infernal (*Infernal Nail*) apparaît ; Thonky le place au milieu de l'arène. Tout le monde doit le détruire avant qu'Ifrit lance Flammes de l'enfer (*Hellfire*), sinon l'équipe est vaincue `[V]` (CGW, Thonky). Pal détruit à temps : Flammes de l'enfer fait seulement des dégâts modérés à tout le groupe `[R]` (CGW).
- 25 % à 0 % (CGW) ou « à ce moment » après le pal (Thonky) : Panache radiant (*Radiant Plume*), grandes zones qui explosent au bout de quelques secondes, au centre (quatre, d'après CGW) ou au bord (huit, d'après CGW) ; sortir des marques `[V]` pour les deux emplacements, `[R]` pour les nombres. Thonky les décrit au centre puis au bord.
- CGW, après chaque tranche : « All previous abilities will remain », les capacités déjà vues continuent ensuite `[R]`. Thonky ne donne pas de seuil pour Incinération ni pour Éruption.

## tisons-brutal

Le Cratère des tisons (brutal) (*The Bowl of Embers (Hard)*), mission 59 : niveau 50, IL moyen 49, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS) `[O]` (Lodestone, cache du jeu).

- Déblocage : niveau 50, quête d'épopée *The Ultimate Weapon*, puis les quêtes annexes *A Recurring Problem* et *Ifrit Bleeds, We Can Kill It* `[R]` (CGW, section Unlock) ; *Ifrit Bleeds, We Can Kill It* confirmée par Gamer Escape `[V]` ; chaîne de prérequis confirmée par les données du jeu `[O]` (voir tisons-noms).
- Phase 1, dès le début : Incinération, souffle frontal ; seul le tank se tient devant Ifrit et le tourne dos au groupe `[V]` (CGW, FFXIV Guild). Explosion volcanique, coup autour d'Ifrit qui repousse `[V]` ; CGW conseille de tenir Ifrit au bord de l'arène pour que les DPS à distance ne la prennent pas, FFXIV Guild conseille aux soigneurs de rester à portée maximale du tank `[R]` chacun.
- Éruption : lueur rouge crépitante sous un joueur pris au hasard, puis explosion qui fait de gros dégâts à qui reste dedans `[V]` (CGW, FFXIV Guild). Les conseils d'étourdir ou d'interrompre Éruption datent de 2.0-2.1 (CGW signale un changement en 2.1) : non repris.
- Cyclone écarlate (*Crimson Cyclone*) : Ifrit se place au bord de l'arène, prend la pose quelques secondes, puis charge tout droit jusqu'à l'autre bord, gros dégâts à tous ceux sur sa route `[V]` (CGW, FFXIV Guild). Plus tard plusieurs Ifrit chargent : CGW dit « 3 Ifrits » et que celui de gauche charge toujours le premier ; FFXIV Guild dit jusqu'à trois clones `[R]` pour le détail.
- Phase 2, vers les trois quarts de la vie (CGW) : Panache radiant, cercles rouges au sol qui explosent ; d'abord au bord, puis au centre (CGW) ; « au bord ou au centre » (FFXIV Guild) `[V]`. Carbonisation (*Sear*), petit coup autour d'Ifrit `[R]` (CGW).
- Phase 3, vers 50 % (CGW) : quatre pals infernaux, à détruire en priorité ; un pal encore debout quand Flammes de l'enfer part tue tout le groupe `[V]` (CGW, FFXIV Guild). Tous détruits : Flammes de l'enfer fait de gros dégâts à tous ; se regrouper pour être soigné, mais pas sur le tank principal `[R]` (CGW). Emplacement des pals : non donné.
- Phase 4, après Flammes de l'enfer : bord, centre, Éruption, puis Panache radiant sur toute l'arène, avec un abri derrière Ifrit, puis les charges `[R]` (CGW). FFXIV Guild : troisième forme du panache, abris sûrs juste derrière et juste devant Ifrit ; les joueurs à distance ne doivent pas rester trop loin d'Ifrit pour l'atteindre à temps `[V]` pour l'abri derrière Ifrit.
- Moments (relu le 2026-12-30) : Éruption de la phase 1 à la fin (FFXIV Guild : « from Phase 1 to end » ; CGW la cite en phases 1, 2 et 4) `[V]`. Cyclone écarlate dès la phase 1 puis dans les suivantes (CGW : capacité de la phase 1, « followed by Eruption then Cyclone » en phase 2, « Dashes » en phase 4 ; FFXIV Guild : capacité de la phase 1, deux clones « after a while », trois au plus en phase 2) `[V]`.

## tisons-extreme

Le Cratère des tisons (extrême) (*The Bowl of Embers (Extreme)*), mission 63 : niveau 50, IL moyen 70, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS) `[O]` (Lodestone, cache du jeu).

- Déblocage : quête *Ifrit Ain't Broke* (« Le brasier du Seigneur des flammes ») `[V]` (CGW `req-quest`, Gamer Escape `Unlock Quest`).
- Ifrit reprend ses capacités des autres versions, en plus fort `[V]` (CGW, FFXIV Guild).
- Incinération pose un effet cumulable, Morsure du feu (*Suppuration*), qui réduit la vie maximale ; les deux tanks s'échangent Ifrit de temps en temps (Provocation, puis Dérobade chez CGW) pour effacer les cumuls, toujours en gardant le souffle loin du groupe `[V]` (CGW nomme l'effet ; FFXIV Guild : « stacking debuff », réduction de la vie maximale, changer quand l'autre tank est propre).
- Éruption ne s'interrompt plus `[V]`. Deux formes : CGW décrit trois Éruptions de suite sur des DPS (les DPS restent groupés et bougent ensemble) et une Éruption sur le tank secondaire, qui garde ses distances avec les DPS ; FFXIV Guild décrit une Éruption simple et une qui suit deux joueurs `[R]` pour le détail (nombres divergents).
- Fournaise (*Searing Wind*) : toujours sur un soigneur ; il émet à intervalles une explosion qui repousse et fait des dégâts massifs aux autres (pas à lui) ; les autres l'évitent `[V]` (CGW, FFXIV Guild). Les deux soigneurs s'organisent pour se placer `[R]` (CGW).
- Flammes de l'enfer trois fois, chaque fois précédée d'une vague de pals ; un pal encore debout à ce moment met l'équipe K.-O. `[V]` (CGW, FFXIV Guild). CGW situe les trois Flammes de l'enfer à 50 %, 30 % et 10 % de la vie d'Ifrit `[R]` (seule source lue).
- Détruire un pal déclenche Brasier infernal (*Infernal Surge*) : dégâts sur toute l'arène et vulnérabilité temporaire `[V]` (CGW, FFXIV Guild) ; d'où pals un par un plutôt qu'en zone `[R]` (CGW).
- Nombre de pals : 4 la première fois `[V]` (FFXIV Guild : « 1 on each edge of the map »), 7 la deuxième `[R]` (CGW ; FFXIV Guild : « tout autour de l'anneau » sans nombre), 13 la troisième dont un grand pal au centre `[V]`. FFXIV Guild conseille de garder le grand pal pour la fin `[R]`.
- Après chaque Flammes de l'enfer, Panache radiant couvre l'arène sauf de petits abris, qui changent de place à chaque fois `[V]` (CGW : deux abris qui tournent dans le sens des aiguilles d'une montre ; FFXIV Guild : un abri et son « miroir » de l'autre côté). Emplacements exacts : FFXIV Guild les donne en heures de cadran sans repère clair `[?]`, non repris.
- Cyclone écarlate après chaque Panache radiant : quatre Ifrit, charges plus larges `[V]` (CGW, FFXIV Guild) ; l'Ifrit le plus à gauche charge toujours le premier, se placer à côté de lui `[R]` (CGW).
- Chaînes infernales (*Infernal Fetters*) à partir de la deuxième phase : relie deux joueurs, d'ordinaire le tank secondaire et un DPS ; plus ils sont loin l'un de l'autre, plus l'effet est fort (dégâts sur la durée, dégâts subis accrus, dégâts infligés réduits) ; rester proches `[V]` (CGW, FFXIV Guild).
- Après les troisièmes Flammes de l'enfer, plus de pals : il faut vaincre Ifrit avant la quatrième, qui tue tout le monde (ce que les joueurs appellent un « enrage ») `[R]` (CGW) ; FFXIV Guild : « Ifrit should be defeated shortly after » la dernière Flammes de l'enfer `[R]`.
- Découpage (relu le 2026-12-30) : chaque phase dure jusqu'à Flammes de l'enfer (CGW : « Each phase lasts until Ifrit casts Hellfire » ; « Phase 2 : After Hellfire ») ; FFXIV Guild place les Chaînes infernales dans la « 2nd Nail Phase », après les premières Flammes de l'enfer `[V]`.
- Fournaise dès la première phase : CGW (« Phase 1 : … multiple Eruptions and Searing Wind ») ; FFXIV Guild la cite pendant la première vague de pals `[V]`.
- Éruption sur le tank secondaire : il garde ses distances avec les DPS, « but close enough to perform a tank-swap if needed » `[R]` (CGW).
- Cyclone écarlate : se placer près de l'Ifrit le plus à gauche, puis « move into the newly opened spaces » pour éviter les autres `[R]` (CGW, phase 2).
- Qui détruit les pals : FFXIV Guild, « All dps should focus on the nail opposite from Ifrit », puis mêlée et distance se répartissent les pals proches des soigneurs `[R]` ; CGW parle de chaque vague de pals comme d'un « DPS check » (une course aux dégâts) `[R]`.
