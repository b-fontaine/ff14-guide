# Sources — fiche d'instance : Porta Decumana (Ultima Arma)

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le défi d'épopée date du patch 6.1 (2022) : les guides lus lui sont postérieurs. Les guides de la version extrême datent de 2014 (patch 2.1), quand le niveau maximal était 50 : aucun ne dit avoir été revérifié depuis. Leurs conseils datés (composition d'équipe, sorts de soigneur à garder actifs, niveau d'objet à viser) ne sont pas repris dans la fiche.

Règle « pas de spoiler » : ce fichier et la fiche nomment l'adversaire et ses attaques, rien de l'intrigue. Les pages lues citent des dialogues et racontent les scènes : rien n'en est repris ici.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — The Porta Decumana | https://ffxiv.consolegameswiki.com/wiki/The_Porta_Decumana (lu en texte brut, `action=raw`) | 2026-12-31 | 6.1 (infobox) | Déblocage, Renforts, déroulé des deux parties, seuils de vie |
| CGW — Patch 6.1 | https://ffxiv.consolegameswiki.com/wiki/Patch_6.1 (`action=raw`) | 2026-12-31 | 6.1 | Le combat contre l'arme est sorti du Praetorium pour devenir un défi à 4 joueurs ; Renforts ajoutés aux donjons et défis à 4 de l'épopée 2.0 |
| CGW — The Ultimate Weapon (quête) | https://ffxiv.consolegameswiki.com/wiki/The_Ultimate_Weapon (`action=raw`) | 2026-12-31 | 2.0 (infobox), texte à jour du 6.1 | La quête ouvre le Praetorium et Porta Decumana |
| Thonky — The Porta Decumana, Trial Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-porta-decumana | 2026-12-31 | page non datée (postérieure au 6.1) | Déroulé en quatre phases. Plusieurs phrases sont mot pour mot celles de CGW : compté avec CGW comme une seule source |
| TheGamer — How To Beat The Porta Decumana Trial In Final Fantasy 14 (Patrick Souza) | https://www.thegamer.com/final-fantasy-14-the-porta-decumana-trial-guide/ | 2026-12-31 | publié le 2025-01-11 | Tableaux d'attaques par partie ; texte indépendant de CGW |
| CGW — The Minstrel's Ballad: Ultima's Bane | https://ffxiv.consolegameswiki.com/wiki/The_Minstrel%27s_Ballad:_Ultima%27s_Bane (`action=raw`) | 2026-12-31 | 2.1 (infobox) ; texte non daté, cite un barde de niveau d'objet 80 | Déroulé de l'extrême en neuf phases |
| CGW — The Ultimate Ballad (quête) | https://ffxiv.consolegameswiki.com/wiki/The_Ultimate_Ballad (`action=raw`) | 2026-12-31 | 2.1 (infobox) | La quête ouvre l'extrême ; prérequis *The Ultimate Weapon* |
| Prima Games — Final Fantasy 14: A Realm Reborn – How do I Beat Ultima's Bane? | https://primagames.com/tips/final-fantasy-14-realm-reborn-how-do-i-beat-ultimas-bane | 2026-12-31 | publié le 2014-04-28 | Déroulé de l'extrême en neuf phases ; texte indépendant de CGW |
| GameSkinny — FFXIV Ultima (Hard) Guide – Advanced Tactics | https://www.gameskinny.com/tips/ffxiv-ultima-hard-guide-advanced-tactics/ | 2026-12-31 | publié le 2014-01-27, modifié le 2017-07-20 ; la page se dit elle-même ancienne | Conseils sur quatre passages de l'extrême (malgré « Hard » dans le titre, c'est bien *The Minstrel's Ballad: Ultima's Bane*) |
| Lodestone FR — Base de données d'Éorzéa, les deux défis | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/f369418dbf8/ , `…/0de44d2eccf/` | 2026-12-31 | « Version : mise à jour 7.58 » | Nom français du défi et du boss (« Ultima Arma ») ; ne donne pas la quête de déblocage |
| XIVAPI v2, feuilles Action, Status, BNpcName, Quest, ContentFinderCondition, DawnContent, Map (en, fr) | https://v2.xivapi.com/api/search , `/api/sheet/…` | 2026-12-31 | 7.58 | Noms français officiels, missions, Renforts, cartes, forme et portée des attaques |
| Cache du jeu du dépôt : quetes-jeu.json, missions.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Prérequis des quêtes, niveau, niveau d'objet, nombre de joueurs |

Lus mais non retenus : une copie du guide de TheGamer sur un site tiers (jovixie.pages.dev, texte identique, tableaux abîmés), qui a servi à retrouver l'original. La page BlueGartr « Ultima Extreme Mode » (https://www.bluegartr.com/faqs/ffxiv/70-ultima-extreme-mode) n'a rendu que son menu. Non lus : Gamer Escape (protégé contre la lecture automatique), les notes de patch 6.1 du Lodestone (adresse non retrouvée : le changement du 6.1 n'est donc appuyé que par CGW et TheGamer), les vidéos liées par les wikis, la page CGW *Ultima's Bane (Unreal)* (version irréelle de niveau 90, hors rotation, hors périmètre).

## porta-decumana-noms

Noms officiels lus dans XIVAPI v2 `[O]`. Deux séries d'actions se suivent dans la feuille Action : 28976 à 29024 (et 29435), ajoutées avec le défi d'épopée du patch 6.1 ; 1503 à 1526, celles du combat de 2.1, que la fiche prend pour l'extrême. La base ne dit pas quelle série sert à quelle mission : l'attribution vient de la proximité des lignes et des noms que citent les guides `[?]`.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Ultima Weapon | Ultima Arma | BNpcName 2137 (et Lodestone, onglet Boss) |
| magitek bit | drone magitek | BNpcName 2142 |
| aetheroplasm (les orbes) | éthéroplasme | BNpcName 2138 |
| Earthen Fury | Fureur tellurique | Action 28977, 28998 |
| Geocrush | Broie-terre | Action 28999 ; 1520 |
| Landslide | Glissement de terrain | Action 28981, 29000 |
| Weight of the Land | Poids de la terre | Action 29001 ; 1522 |
| Granite Interment | Prison de granite | Action 28987 |
| Earthen Eternity | Grande fureur de l'Ébranleur | Action 29435 |
| Aerial Blast | Rafale aérienne | Action 28976, 28996 |
| Eye of the Storm | Œil du cyclone | Action 28979, 28980 ; 1519 |
| Mistral Shriek | Cri du mistral | Action 28997 |
| Mistral Song | Chant du mistral | Action 1517 |
| Vortex Barrier | Mur de la Souffleuse | Action 28984 |
| Headsman's Wind | Grande lame de la Souffleuse | Action 28510 |
| Hellfire | Flammes de l'enfer | Action 28978, 29002 |
| Radiant Plume | Panache radiant | Action 28982, 28983 ; 1521 |
| Vulcan Burst | Explosion volcanique | Action 29003 ; 1518 |
| Radiant Blaze | Grand panache radiant | Action 28990, 28991 |
| Eruption | Éruption | Action 1524 |
| Crimson Cyclone | Cyclone écarlate | Action 1525 |
| Homing Lasers | Lasers autoguidés | Action 29023 ; 1505 |
| Magitek Ray | Rayon magitek | Action 29005 à 29010 ; 1507 à 1509 |
| Homing Ray | Laser auto-guidé | Action 29011, 29012 |
| Laser Focus | Lasers concentriques | Action 29013, 29014 |
| Tank Purge | Vidange de réservoir | Action 29022 ; 1514 |
| Aetheric Boom | Onde d'éther | Action 29015 ; 1511 |
| Aetheroplasm | Éthéroplasma | Action 29016 ; 1510, 1512 |
| Citadel Buster | Casse-citadelle | Action 29020 |
| Assault Cannon | Canon d'assaut | Action 29019 ; 1526 |
| Explosion | Explosion | Action 29021 |
| Diffractive Laser | Laser diffractif | Action 1506 |
| Ultima | Ultima | Action 29024 ; 1516 |
| Viscous Aetheroplasm (effet) | Éthéroplasma | Status 369 (l'action 1503 du même nom anglais se dit « Éthéroplasma poisseux ») |
| Limit Break | Transcendance | Action 209 |
| Arm's Length (action de rôle) | Portée de bras | Action 7548 |
| Surecast (action de rôle) | Stoïcisme | Action 7559 |
| Provoke (action de tank) | Provocation | Action 7533 |

Formes lues dans la feuille Action (série 28976 à 29024) `[O]`, qui recoupent les guides : Œil du cyclone 28980, cercle de portée 25 ; Cri du mistral 28997, cercle de portée 23 ; Glissement de terrain 28981 et 29000, ligne de largeur 6 ; Poids de la terre 29001, cercle de portée 6 ; Panache radiant 28983, cercle de portée 8 ; Explosion volcanique 29003, cercle de portée 20 ; Rayon magitek 29008 à 29010, trois lignes de largeur 6 ; Laser auto-guidé 29012 et Lasers concentriques 29014, cercles de portée 6 ; Canon d'assaut 29019, ligne de largeur 4 ; Casse-citadelle 29020, ligne de largeur 12 ; Explosion 29021 et Broie-terre 28999, portée 40 (toute l'arène, ce qui cadre avec des dégâts qui baissent avec la distance) ; Ultima 29024, incantation de 71 secondes ; Grand panache radiant 28990, incantation de 32 secondes. Le sens exact de ces colonnes n'est pas documenté dans la base : elles servent d'appui, pas de preuve `[?]`.

Effet Éthéroplasma (Status 369), description française du jeu : l'effet inflige d'importants dégâts s'il est accumulé cinq fois `[O]`.

Missions `[O]` (XIVAPI ContentFinderCondition et cache du jeu, recoupé par le Lodestone) :

- 830 « Porta Decumana » (*the Porta Decumana*) : défi, niveau 50, niveau d'objet moyen 42, 4 joueurs (1 tank, 1 soigneur, 2 DPS), dans la mission aléatoire d'épopée (`MSQRoulette`). Une ligne de la feuille DawnContent (212) pointe sur cette mission : les Renforts y sont possibles.
- 68 « le fléau d'Ultima » (*the Minstrel's Ballad: Ultima's Bane*) : défi, niveau 50, niveau d'objet moyen 61, 8 joueurs. C'est une mission distincte, dans un autre territoire (348, contre 1048 pour le défi d'épopée) et avec un autre contenu (20013, contre 20082).

Une seule mission par version : le défi d'épopée est un seul combat, contre un seul boss, coupé en deux parties par une scène `[V]` (une ligne de mission dans les données ; CGW et TheGamer décrivent deux parties d'un même combat).

Cartes `[O]` (XIVAPI Map, lignes 763 et 143) : `w1d5/08` pour le défi d'épopée, `w1fb/00` pour l'extrême, toutes deux « Porta Decumana », SizeFactor 400. Sur les deux images, l'arène est le disque clair au centre : centre à (50 %, 50 %), diamètre d'environ 7,8 % de l'image (mesuré sur les images le 2026-12-31). Les cartes ne dessinent rien d'autre de l'arène.

Quêtes `[O]` (XIVAPI Quest et cache du jeu) :

- 70058 « L'ultime passe d'armes » (*The Ultimate Weapon*), niveau 50, épopée, Thanalan septentrional ; prérequis 69409 « Assaut sur Castrum Meridianum » (*Rock the Castrum*). Ses champs `missions` et `ouvre_mission` sont vides dans les données : le lien avec le défi vient des guides (ci-dessous).
- 66844 « La ballade du fléau d'Ultima » (*The Ultimate Ballad*), niveau 50, Mor Dhona ; prérequis 70058. Son champ `ouvre_mission` est vide dans les données : le lien avec l'extrême vient de CGW (ci-dessous).

## porta-decumana-normal

Porta Decumana (*the Porta Decumana*), mission 830 : niveau 50, niveau d'objet moyen 42, 4 joueurs `[O]` (Lodestone, XIVAPI).

- Origine : le patch 6.1 a sorti du Praetorium le combat contre l'arme et en a fait ce défi à 4 joueurs `[V]` (CGW, pages du défi et du patch 6.1 ; TheGamer). Les notes officielles du patch n'ont pas été lues.
- Déblocage : quête d'épopée *The Ultimate Weapon* (« L'ultime passe d'armes »), la même qui ouvre le Praetorium ; le défi se fait après le Praetorium, pendant cette quête `[V]` (CGW `req-quest` et page de la quête ; Thonky ; TheGamer).
- Renforts (*Duty Support*) possibles `[V]` (CGW `modes = duty support` ; feuille DawnContent du jeu).
- Scènes impossibles à passer pendant le défi, qui le rendent plus long qu'un autre `[V]` (CGW, Thonky, TheGamer).
- Le boss : Ultima Arma (*the Ultima Weapon*), seul adversaire `[O]` (Lodestone, onglet Boss). Dans la première partie, il se sert tour à tour des attaques de Titan, de Garuda puis d'Ifrit, qui apparaissent dans l'arène `[V]` (CGW, TheGamer).
- TheGamer : la première partie est « semi-automatique », les dégâts ne comptent vraiment que dans la seconde `[R]`.

Première partie, Titan (de 100 % à 80 % de la vie) `[V]` pour l'essentiel (CGW et Thonky d'un côté, TheGamer de l'autre) :

- Le tank garde le boss contre le bord de l'arène `[R]` (CGW seul).
- Fureur tellurique (*Earthen Fury*) : dégâts sur tout le groupe, à soigner aussitôt `[V]`.
- Broie-terre (*Geocrush*) : une marque de proximité indique où Titan va tomber ; plus on en est loin, moins on prend de dégâts `[V]`.
- Glissement de terrain (*Landslide*) : juste après, Titan frappe en ligne droite, puis le boss lance la même attaque à son tour `[V]` (CGW ; TheGamer).
- Poids de la terre (*Weight of the Land*) : des cercles couvrent une grande partie du sol `[V]` (CGW ; TheGamer) ; ils alternent, par vagues `[R]` (CGW et Thonky).
- À 80 % : Prison de granite (*Granite Interment*) enferme tous les joueurs dans la pierre ; le boss prépare une attaque censée tuer tout le groupe (*Earthen Eternity*), mais elle échoue, les joueurs sont libérés sans rien avoir à faire, et le boss perd les attaques de Titan `[V]` (CGW ; Thonky ; TheGamer).

Première partie, Garuda (de 80 % à 55 %) `[V]` :

- Rafale aérienne (*Aerial Blast*) : dégâts sur tout le groupe, presque tout de suite `[V]`.
- Œil du cyclone (*Eye of the Storm*) : un anneau sur le pourtour de l'arène ; il faut aller au milieu `[V]` (CGW ; TheGamer).
- Cri du mistral (*Mistral Shriek*) : quelques secondes après, Garuda va se placer à un bord et frappe en grand cercle autour d'elle ; regarder où elle va, et s'éloigner d'elle le plus possible en restant dans la zone sûre du milieu `[V]` (CGW ; TheGamer).
- À 55 % : Mur de la Souffleuse (*Vortex Barrier*) rend le boss insensible aux coups ; il prépare une attaque censée tuer tout le groupe (*Headsman's Wind*), qui échoue elle aussi ; la barrière tombe toute seule et le boss perd les attaques de Garuda `[V]`.

Première partie, Ifrit (de 55 % à la scène) `[V]` pour l'essentiel :

- Flammes de l'enfer (*Hellfire*) : dégâts sur tout le groupe, tout de suite `[V]`.
- Panache radiant (*Radiant Plume*) : des cercles un peu partout dans l'arène, à esquiver `[V]`.
- Explosion volcanique (*Vulcan Burst*) : Ifrit repousse tous les joueurs depuis le centre `[V]`. Aussitôt après, des Panaches radiants couvrent le bord, là où l'on a été repoussé : revenir vite au centre `[R]` (CGW et Thonky ; TheGamer dit seulement de rester près d'Ifrit, au centre). Une action qui empêche d'être repoussé, comme Portée de bras (*Arm's Length*) ou Stoïcisme (*Surecast*), lancée avant la fin de l'incantation, évite le recul `[R]` (Thonky).
- Grand panache radiant (*Radiant Blaze*) : le boss prépare une attaque qui couvre toute l'arène ; d'après CGW et Thonky elle est interrompue, d'après TheGamer elle part mais les joueurs en sont protégés `[?]` (divergence : dans les deux cas, rien à esquiver). Cette fois les joueurs restent libres et le boss reste vulnérable : continuer d'attaquer pendant l'incantation `[V]` (CGW ; TheGamer). Seuil : 35 % d'après CGW, « autour de 30 % » d'après TheGamer `[?]` (divergence : la fiche ne donne pas de chiffre).
- Ensuite le boss n'a plus que ses coups ordinaires, jusqu'à 20 % de sa vie, où commence une scène impossible à passer `[R]` (CGW seul pour le chiffre ; Thonky et TheGamer).

Seconde partie, après la scène `[V]` pour l'essentiel :

- Le boss a de nouveau toute sa vie et de nouvelles attaques `[R]` (CGW). Un point de reprise est créé au début de cette partie : si tout le groupe tombe, le combat reprend là `[R]` (CGW ; TheGamer dit qu'on recommence « from the Ultima phase », sans préciser davantage).
- Lasers autoguidés (*Homing Lasers*) : une attaque à gros dégâts sur le joueur qui a le plus d'inimitié, donc le tank ; à encaisser avec une action défensive `[V]` (CGW, Thonky ; TheGamer).
- Rayon magitek (*Magitek Ray*) : trois attaques en ligne à la suite, une droit devant le boss, les deux autres en biais `[R]` (CGW et Thonky, même phrase ; non cité par TheGamer ; les données du jeu portent bien trois lignes, 29008 à 29010).
- Laser auto-guidé (*Homing Ray*) : un cercle sur chaque joueur ; s'écarter les uns des autres pour que les cercles ne se recouvrent pas `[V]` (CGW ; TheGamer).
- Lasers concentriques (*Laser Focus*) : des dégâts à partager, sur le soigneur ; tout le groupe se serre contre lui `[R]` (TheGamer seul ; CGW et Thonky ne citent pas cette attaque ; l'action existe dans la série du défi, 29013 et 29014, avec la même portée que Laser auto-guidé).
- Vidange de réservoir (*Tank Purge*) : gros dégâts sur tout le groupe, impossibles à éviter `[V]`.
- Onde d'éther (*Aetheric Boom*) : repousse tous les joueurs ; une action qui empêche d'être repoussé l'évite `[R]` (CGW, Thonky). Puis deux paires d'orbes reliées par un trait apparaissent ; les orbes d'une paire avancent l'une vers l'autre ; un joueur qui touche une orbe l'absorbe, ce qui les empêche de se heurter `[V]` (CGW ; TheGamer). CGW parle de « limiter les dégâts » : aucune source ne dit ce qui arrive dans cette version si deux orbes se touchent `[?]`.
- Casse-citadelle (*Citadel Buster*) : une attaque en ligne droite devant le boss, annoncée par une lueur verte, sans marque orange au sol ; ne pas rester devant le boss pendant l'incantation `[V]` (CGW ; TheGamer).
- Drones magitek (*Magitek Bits*) : impossibles à cibler ici, ils disparaissent d'eux-mêmes ; chacun se tourne dans une direction puis tire en ligne droite devant lui ; regarder vers où ils sont tournés et sortir de leur ligne `[V]` (CGW ; TheGamer).
- Explosion : quatre marques de proximité apparaissent, aux quatre coins de l'arène d'après TheGamer ; aller au centre de l'arène pour prendre le moins de dégâts possible `[V]` (CGW ; TheGamer). TheGamer : le boss enchaîne avec un Casse-citadelle `[R]` ; il en lance un aussi juste après Lasers concentriques `[R]`.
- TheGamer : après Explosion, le boss répète ses attaques, parfois deux à la fois `[R]`.
- Ultima, à 30 % de la vie : le boss se téléporte au centre et commence une longue incantation ; si elle aboutit, tout le groupe est mis K.-O. `[V]` (CGW ; TheGamer). Pendant l'incantation, la jauge de Transcendance (*Limit Break*) se remplit toute seule : un DPS lance sa Transcendance dès qu'elle est pleine, et tout le monde frappe le boss pour le vaincre avant la fin de l'incantation `[V]` (CGW, Thonky, TheGamer). TheGamer : de préférence un DPS de mêlée, et inutile de soigner à ce moment `[R]`. CGW et Thonky : lancer aussi une Transcendance dès le début de l'incantation, la jauge accumulée jusque-là étant perdue sinon `[R]`.

Schémas de la fiche (indicatifs) : l'arène est le disque de la carte ; avec un recadrage de côté 9,6 % de l'image, c'est un disque centré en (50, 50), de rayon d'environ 41. Les positions des marques, des cercles et du boss traduisent le texte des sources ; aucune source lue ne donne de position précise. Quand une attaque vient « d'un bord » ou « des coins », le schéma en prend un en exemple.

## porta-decumana-extreme

Le fléau d'Ultima (*the Minstrel's Ballad: Ultima's Bane*), mission 68 : niveau 50, niveau d'objet moyen 61, 8 joueurs `[O]` (Lodestone, XIVAPI). Ajouté au patch 2.1 `[R]` (CGW).

- Déblocage : quête *The Ultimate Ballad* (« La ballade du fléau d'Ultima »), à Mor Dhona `[R]` (CGW, page du défi et page de la quête ; le prérequis, « L'ultime passe d'armes », vient des données du jeu `[O]`).
- Se lance en général par la Recherche d'équipe, souvent sans synchronisation de niveau `[R]` (CGW, page de la quête). Dans les données du jeu, la mission n'est dans aucune mission aléatoire hormis celle des mentors `[O]`.
- Tous les guides lus datent de 2014 et décrivent le combat à son niveau, à huit joueurs de niveau 50 `[R]`.

Tout le combat :

- Éthéroplasma (*Viscous Aetheroplasm*) : le boss pose sur sa cible un effet qui se cumule, à peu près toutes les vingt secondes ; à cinq cumuls, de très gros dégâts (CGW : le joueur meurt). Les deux tanks s'échangent le boss à trois cumuls `[V]` (CGW ; Prima ; description de l'effet dans le jeu). L'échange se fait avec Provocation (*Provoke*) `[R]` (Prima).
- Personne d'autre que le tank du moment ne reste devant le boss `[V]` (CGW, Prima).
- Limite de temps : au bout de dix minutes, le boss se téléporte au centre et lance Ultima, qui met tout le groupe K.-O. si l'incantation aboutit `[V]` (CGW, Prima). GameSkinny parle d'« environ 15 minutes au plus » `[?]` (divergence : la fiche retient dix minutes, donné par deux sources).
- Où tenir le boss : au centre jusqu'à la fin de la partie Garuda, puis au bord nord-ouest ou nord-est, jamais plein nord `[R]` (CGW) ; Prima `[R]`. Les deux s'accordent sur « au nord, un peu décalé ».
- Les changements de partie dépendent de la vie du boss : plus le groupe frappe fort, moins chaque partie se répète `[V]` (CGW, Prima, GameSkinny).

Garuda `[V]` (CGW, Prima) :

- Garuda apparaît au centre et prépare une très large attaque dans la direction où elle regarde ; se placer derrière elle, près du bord `[V]` (CGW ; Prima). Le nom de cette attaque n'est pas sûr : CGW écrit *Mistral Shriek*, mais la série d'actions du combat ne contient que Chant du mistral (*Mistral Song*, 1517) `[?]` ; la fiche ne la nomme pas.
- Cette suite se répète en général une fois d'après Prima ; CGW ne décrit d'ordinaire qu'un seul anneau, et GameSkinny voit dans une seconde attaque de Garuda le signe de dégâts insuffisants `[?]` (divergence, dite dans la fiche).
- Juste avant, le boss repousse les joueurs : se placer de façon à ne pas être poussé dans l'attaque de Garuda `[V]`.
- Œil du cyclone (*Eye of the Storm*) : un anneau sur le pourtour. Se tenir à l'intérieur, tout contre l'anneau et non au centre ; dès que l'anneau s'efface, courir au bord : Titan tombe au centre `[V]` (CGW ; Prima).

Titan `[V]` (CGW, Prima) :

- Des panaches de feu couvrent le pourtour, puis des cercles de Titan couvrent le centre ; ensuite l'inverse, panaches au centre puis cercles sur le pourtour `[V]`. Prima : entre les quatre cercles du centre il reste un petit endroit sûr, au centre exact ; sinon repartir vers le bord dès que les cercles paraissent `[R]`.
- Vidange de réservoir (*Tank Purge*) : dégâts sur tout le groupe, à partir de cette partie et jusqu'à la fin `[V]`. CGW : se regrouper au centre pour être soignés ensemble `[R]`.

Ifrit `[V]` (CGW, Prima ; GameSkinny) :

- Éruption (*Eruption*) : des fissures s'ouvrent sous deux joueurs pris au hasard, cinq fois de suite (GameSkinny parle de quatre) ; ils courent le long du bord, tous deux dans le même sens, sans passer près des tanks `[V]` (CGW, Prima). GameSkinny conseille plutôt de tourner en petits cercles, chacun de son côté `[R]` (autre méthode, non reprise).
- Quatre panaches apparaissent, puis une ligne de panaches ; Ifrit se pose au bord et traverse l'arène en ligne droite (Cyclone écarlate, *Crimson Cyclone*, d'après Prima). Sa charge passe toujours par le centre : repérer où il se pose, rester au bord, hors de sa ligne `[V]` (CGW ; Prima). Prima décrit une seconde charge, avec une ligne de panaches orientée autrement ; CGW fait revenir les fissures, et une seconde charge seulement si le groupe frappe trop peu `[R]`.

Après les Primordiaux `[V]` pour l'essentiel (CGW, Prima) :

- Rayon magitek (*Magitek Ray*) : le boss se tourne et des lignes vertes apparaissent au sol ; en sortir `[V]`.
- Une orbe suit un joueur marqué d'un symbole au-dessus de la tête : il s'éloigne du groupe `[V]` (CGW ; Prima).
- Laser diffractif (*Diffractive Laser*) : sans barre d'incantation, de gros dégâts sur tous ceux qui sont devant le boss ; seul le tank du moment reste devant `[V]`.
- Onde d'éther (*Aetheric Boom*), trois fois dans le combat : le boss repousse tout le monde, puis des orbes reliées deux à deux par un trait avancent l'une vers l'autre. Si deux orbes se touchent, tout le groupe est mis K.-O. (CGW ; Prima) ; un joueur qui entre dans une orbe la fait éclater et prend des dégâts `[V]`.
  - Première fois : quatre orbes en croix, une paire nord-sud et une paire est-ouest. Le groupe (tanks exceptés, d'après Prima) se rassemble sur un joueur désigné d'avance et entre dans une orbe de chaque paire `[V]`.
  - Deuxième fois : six orbes ; une paire nord-sud au trait court, à traiter en premier, et deux paires est-ouest au trait long `[V]`.
  - Troisième fois : quatre paires au trait très court, en losange autour du centre. Un tank (le second, à la fin de l'incantation, d'après Prima) lance la Transcendance de niveau 3 pendant l'incantation de l'Onde d'éther, pour protéger tout le groupe, puis chacun court sur l'orbe la plus proche `[V]` (CGW ; Prima ; GameSkinny, qui demande de se répartir autour de l'arène avant). GameSkinny : les DPS ne dépensent donc pas la Transcendance avant `[R]`.
- Drones magitek (*Magitek Bits*), première fois : des drones au centre (cinq d'après CGW), qui tirent des lasers ; les détruire vite `[V]`. Peu après, deux vaisseaux s'écrasent, à l'est et à l'ouest : les tanks au nord, les autres au bord sud `[V]` (CGW, Prima).
- Drones magitek, seconde fois : des drones tout autour du bord ; les DPS les détruisent un par un en tournant dans un seul sens, à partir de l'endroit où le boss est tenu `[V]` (CGW ; GameSkinny). Puis quatre vaisseaux s'écrasent, au nord-est, au sud-est, au sud-ouest et au nord-ouest : l'endroit sûr est le centre exact, sauf pour le tank qui tient le boss. Ne pas y aller trop tôt : les drones visent le centre `[V]` (CGW, Prima, GameSkinny). Le tank qui tient le boss prend alors de gros dégâts `[V]` (CGW, Prima).
- Fin : il ne reste qu'à vaincre le boss avant la limite de temps `[V]`.

Schémas de la fiche (indicatifs) : même disque que pour le défi d'épopée, sur la carte `w1fb/00`. Les sources donnent des directions (nord, est, centre, bord) : les positions les traduisent, sans mesure. Aucune source lue ne dit que l'arène de l'extrême a la même taille que celle du défi d'épopée ; les deux cartes dessinent le même disque `[O]`.
