# Sources — fiche d'instance : Le temple doré d'Araya

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire et des quêtes de la fin des aventures de Hildibrand (Endwalker). La fiche et la note carrefour n'en reprennent que ce que dit araya-spoiler.

Une seule mission, ajoutée au patch 6.55 : « Le temple doré d'Araya » (*the Gilded Araya*), sans version extrême.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 6.55 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/88eefe20e22d5dc194c530bce4968b70d77eb50e/ | 2027-01-01 | 6.55 | Ajout du défi, conditions, missions aléatoires, deux dernières quêtes |
| Lodestone FR — 7.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/dfacdc73285bfbeca1d9abf632440e46d1c9a99d/ | 2027-01-01 | 7.0 | Écho |
| Lodestone FR — 6.57 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index) | 2027-01-01 | 6.57 à 7.58 | Recherche du nom de la mission dans chaque note : seule la 7.0 la cite |
| XIVAPI v2 (`language=fr` et `en`) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/m5fb/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Mission, 48 quêtes, actions, répliques, carte |
| CGW — The Gilded Araya ; Gentlemen at Heart ; Hildibrand Adventures | https://ffxiv.consolegameswiki.com/wiki/The_Gilded_Araya (`action=raw`) | 2027-01-01 | 6.55 | Le combat, la quête, l'ordre des séries |
| Ima sara kōryaku FF14 (japonais) | https://nowff14.blogspot.com/2024/01/FF14-Asura.html | 2027-01-01 | 6.55, publié le 2024-01-17 | Le combat, avec des schémas à l'échelle |
| Game8 (japonais) | https://game8.jp/ff14/587417 | 2027-01-01 | mis à jour le 2026-09-28 | Le combat ; seul, au niveau 100 |
| BEAR GAME (japonais) | https://www.blogbear.xyz/article/post-41571.html | 2027-01-01 | 6.55 | Le combat, avec des captures |
| TheGamer — How To Beat… | https://www.thegamer.com/final-fantasy-14-the-gilded-araya-asura-trial-guide-walkthrough/ | 2027-01-01 | 6.55, publié le 2024-01-17 | Le combat |
| MmoGah | https://www.mmogah.com/news/ffxiv/ffxiv-patch-655-the-gilded-araya-trial-guide-how-to-unlock-it-and-defeat-asura | 2027-01-01 | 6.55 | Le combat ; site marchand, appui seulement |
| Blog d'un joueur sur le Lodestone JP | https://jp.finalfantasyxiv.com/lodestone/character/41073510/blog/5336612/ | 2027-01-01 | 6.55 | Le combat, en bref |
| FFXIV.wtf | https://ffxiv.wtf/trials/the-gilded-araya/ | 2027-01-01 | sans date | Le combat, en bref |
| BossMod (code source) | https://github.com/awgil/ffxiv_bossmod — `BossMod.Modules/Endwalker/Trial/T08Asura.cs` | 2027-01-01 | marqué incomplet | Formes et tailles des attaques, relevées en jeu |

Écartée : Eorzean Tavern (https://eorzeantavern.com/gilded-araya/), lue le 2027-01-01 : texte généré à partir des mêmes faits que CGW, pas une source indépendante. Non lues : Destructoid (protection anti-robot), Fanbyte (erreur 403). Non regardées : les vidéos.

## araya-spoiler

- SPOILER : l'adversaire s'appelle Asura (*Asura*), BNpcName 12351 `[O]`. La fiche écrit « le boss » : c'est la surprise de la fin de la série, et la règle du site est de masquer au moindre doute. Le nom n'est pas saisi avec `revelateur`, parce que le masquage vaut pour tout le site et toucherait « Poings d'Asura », une attaque d'un autre guide.
- Aucun objectif « Vaincre … » parmi les textes de la mission (InstanceContentTextData 36800 à 36814) : seulement des répliques, où le boss se nomme `[O]`. Aucune n'est reprise.
- La description officielle de la mission raconte l'intrigue : non reprise.
- La note 6.55 donne le nom de la dernière quête, « Le cadeau des Dieux », mais masque son PNJ et son lieu (« ??? ») `[O]` : la fiche fait de même. SPOILER : Godbert, Thavnair (22.0, 34.1) `[O]` (données du jeu).
- Le titre de la mission ne nomme qu'un lieu, que la note 6.55 écrit en clair : non masqué.
- Attaques données à demi : Prestige de la Reine (*Lower Realm*), décrite sans son nom français, qui évoque le rang du boss ; Cercle rituel, sans son nom anglais *Asuri Chakra*, qui contient presque le nom du boss. Éveil d'incarnation (*Divine Awakening*) et Samsâra (*Many Faces*) n'ont pas été jugés utiles.

## araya-acces

Mission `[O]` (ContentFinderCondition 944) :

- Niveau 90, niveau d'objet 625, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS), 60 minutes. Patch 6.55, confirmé par la note officielle.
- Dans la mission aléatoire des défis et dans celle des mentors `[O]` (note 6.55 et données).
- Plafond d'équipement : `ItemLevelSync` vaut 0 ; la feuille ParamGrow donne 660 au niveau 90, auquel la mission synchronise `[O]`.
- Renforts : aucun `[O]`, la feuille DawnContent ne contient pas 944.
- « Sans restriction » : permis (`AllowUndersized`) `[O]`. Gamer Escape écrit le contraire ; Game8 décrit une victoire en solo sans restriction avec un tank de niveau 100 `[R]`, ce qui confirme les données.
- Écho depuis la 7.0 : 10 % de plus après chaque échec survenu au moins 3 minutes après le début, jusqu'à 50 % `[O]`.
- Pas de version extrême : une seule mission de ce nom dans les données `[O]`.
- Pas d'entrée au catalogue du site : la série y est déjà, sous « Hildibrand, gentilhomme détective ».

Chaîne de quêtes `[O]`, remontée une à une par le champ `PreviousQuest` de la feuille Quest, de 70336 à 66740. Chaque quête exige la précédente ; le nombre en gras est celui des quêtes de la série.

- A Realm Reborn, niveau 50, **21** : 66740 « Le gentilhomme détective » (*The Rise and Fall of Gentlemen*), 66741, 66742, 66743, 66851, 66852, 66853, 66854, 66974, 66975, 66976, 66977, 65702, 65738, 65739, 65740, 66026, 66027, 66028, 66029, 66038 « Boucler la boucle ». Départ : Wymond, Ul'dah - Faubourg de Nald (9.9, 8.7), après 70058 « L'ultime passe d'armes » (*The Ultimate Weapon*).
- Heavensward, niveau 60, **8** : 67762 « Détective à détecter » (*A Gentleman Falls, Rather than Flies*), 67763, 67764, 67765, 67905, 67906, 67907, 67908. Départ : Ishgard - Les Contreforts (5.9, 9.9) ; exige aussi 67205, la fin de l'épopée à la sortie de Heavensward.
- Stormblood, niveau 70, **9** : 68544 « La Miqo'te sur une affaire brûlante » (*A Hingan Tale: Nashu Goes East*), 68556, 68557, 68630, 68631, 68686, 68687, 68703, 68704. Départ : Kugane (10.7, 9.9) ; exige aussi 68089, la fin de l'épopée à la sortie de Stormblood.
- Shadowbringers : aucune.
- Endwalker, niveau 90, **10** : 70078 « Il dit “pardonné” ? » (*The Sleeping Gentleman*), 70079, 70177, 70178, 70254, 70255, 70290, 70291, 70335 « Une poêle dans la tête » (*Of Duplicity and Duplication*), 70336 « Le cadeau des Dieux » (*Gentlemen at Heart*). Départ : Radz-at-Han (11.9, 11.2) ; exige aussi 70000, la fin de l'épopée à la sortie d'Endwalker.
- Total : 48 quêtes. Recoupé par CGW (même ordre de séries) `[V]`.
- Défis exigés en route (paramètre INSTANCEDUNGEON0 des quêtes) : 66854, Affrontement sur le grand pont (*Battle on the Big Bridge*), niveau 50 ; 65740, le Col du dragon (*the Dragon's Neck*), niveau 50 ; 66038, Revanche au vieux château (*Battle in the Big Keep*), niveau 50 ; 68703, le Pont Ohashi (*Kugane Ohashi*), niveau 70 ; tous à 8 joueurs `[O]`.
- 70336 : INSTANCEDUNGEON0 vaut 20088, le contenu de la mission 944 `[O]`. TheGamer et CGW confirment `[V]`.
- Attente longue pour le Pont Ohashi, recherche d'équipe conseillée : voir `.kb/game/reliques/armes-manderville/prerequis-hildibrand.md` `[R]`.
- Une suite existe dans Dawntrail depuis la 7.15 `[R]` (CGW) : sans objet ici.

Carte `[O]` : `m5fb/00`, SizeFactor 400. Un disque clair centré (50 %, 50 %), d'environ 80 pixels de rayon sur 2048, soit 20 unités du jeu. Bord mortel au-delà de 19 unités `[R]` (BossMod). Avec `cote: 9.3`, une unité vaut 2,1 sur les schémas.

Actions `[O]` (rayon, longueur et largeur en unités du jeu) :

| Anglais | Français | Numéros | Forme |
|---|---|---|---|
| Lower Realm | Prestige de la Reine | 36001 | toute l'arène |
| Asuri Chakra ; Chakra | Cercle rituel ; Circonférentaille | 35994 ; 35995 à 35999 | cercle, rayon 5 ; anneaux 6-8, 9-11, 12-14, 15-17, 18-20 |
| Cutting Jewel | Illumination guerrière | 36000 | cercle, rayon 4 |
| Ephemerality ; Laceration | Transmigration ; Lacération | 35990 ; 35991 | toute l'arène ; cercle, rayon 9, affiché 1 s |
| Iconography: Pedestal Purge ; Pedestal Purge | Danselame tournoyante ; Entaille tournoyante | 35969 ; 35970 | cercle, rayon 10 ; rayon 60 |
| Iconography: Wheel of Deincarnation ; Wheel of Deincarnation | Danselame circulaire ; Entaille circulaire | 35971 ; 35972 | anneau 8-40 ; 48-96 |
| Iconography: Bladewise ; Bladewise | Danselame rayonnante ; Entaille rayonnante | 35973 ; 35974 | bande, largeur 6 ; largeur 28 |
| Iconic Execution | Danselame incarnée ; Transmigration incarnée | 36017 ; 36018 | deux noms français pour un seul anglais |
| Six-bladed Khadga ; Khadga | Sextuor de lames ; Éventaille | 35976 ; 35977 à 35982 | demi-disque, rayon 20 |
| The Face of Wrath ; The Face of Delight | Fureur incarnée ; Jubilation incarnée | 35984 à 35989, 36006, 36007 | demi-disque, rayon 20 |
| Myriad Aspects | Illumination fulgurante | 36019 à 36021 | éventails de 30°, à 4 s puis à 6 s |
| Bladescatter ; Scattering | Illumination chaotique ; Onde de lumière | 35992 ; 35993 | bande, longueur 20, largeur 6 |
| Ordered Chaos | Nirvâna | 36002, 36003 | cercle, rayon 5 |

Rayon intérieur des anneaux : chemins d'omen de la feuille Action (`gl_sircle_0806w`, soit 8 et 6) et BossMod `[V]`. Celui de l'Entaille circulaire (48) : omen `gl_sircle_2010bf`, rapport de 1 à 2 sur 96 `[V]` (BossMod).

## araya-combat

CGW, Ima sara kōryaku, Game8, BEAR GAME et TheGamer concordent sur toutes les attaques ; BossMod en donne les formes.

- Ouverture : dégâts sur tous, puis le bord du plateau devient mortel `[V]` (CGW, TheGamer, Ima sara kōryaku). Le bord reste allumé sur les captures de toute la suite du combat `[V]` (BEAR GAME, Ima sara kōryaku).
- Anneaux : un cercle et cinq anneaux en même temps ; se tenir entre deux `[V]`. Espaces larges d'une unité seulement `[O]` (tailles des données).
- Coup sur le tank, en cercle : les autres à l'écart `[V]` (CGW, BEAR GAME, Game8).
- Transmigration : dégâts sur tous, puis cinq images du boss (Game8, Ima sara kōryaku) ; un cercle sous chacune, affiché très peu de temps `[V]` (CGW : « very brief telegraph » ; 1 s dans les données). Places du schéma : relevées à l'œil sur une capture `[?]`.
- Copie géante, au nord, hors du plateau `[V]` (CGW, Ima sara kōryaku). Le boss attaque, la copie refait la même attaque en plus grand `[V]`. Ordre des trois au hasard `[R]` (CGW pour les deux séries, Ima sara kōryaku pour la seconde).
  - Cercle : loin de la copie `[V]`. Il dépasse le centre d'environ 8 unités, d'après le schéma de Ima sara kōryaku `[R]`.
  - Anneau : du côté de la copie `[V]`. Se tenir côté copie, au bord du cercle de cible du boss, évite les deux `[V]` (BEAR GAME ; tailles des données).
  - Ligne vers un joueur au hasard `[V]` (Game8, Ima sara kōryaku, MmoGah), puis bande large au milieu : bords gauche et droit `[V]`. Il reste 6 unités de chaque côté, bord mortel compris `[O]` (tailles).
  - Distance de la copie au centre : environ 52 unités, déduite de ce schéma et des rayons 60 et 48 `[?]`. Le format n'admet pas de centre hors du cadre : les zones rondes sont dessinées par un cercle plus petit centré sur le bord du cadre, exact sur l'axe et un peu plus étroit sur les côtés.
- Sextuor de lames : six demi-plateaux numérotés, nord, puis un côté, puis l'autre, et la même suite une seconde fois ; jamais le sud ; aller et retour entre deux places au sud `[V]` (CGW, Game8, Ima sara kōryaku, BEAR GAME ; MmoGah : rester derrière le boss). L'ordre des trois premiers varie `[R]` (Ima sara kōryaku ; CGW : sens horaire ou non). Être touché rend plus vulnérable `[R]` (TheGamer).
- Visages : un visage rouge ou bleu à l'écran ; la moitié de cette couleur explose `[V]`. Touché, on ne peut plus agir `[V]` (Ima sara kōryaku : 6 secondes ; MmoGah : étourdi).
- Éventails : deux séries, la seconde entre les premiers, affichée avant que la première n'explose `[V]` (capture de Ima sara kōryaku ; incantations de 4 s et 6 s) ; entrer là où la première a frappé `[V]` (Game8, Ima sara kōryaku, BEAR GAME, FFXIV.wtf). Six éventails par série `[V]` (Game8, Ima sara kōryaku) ; le blog du Lodestone en compte huit. La fiche n'écrit pas le nombre ; le schéma en dessine six. Orientation : exemple `[?]`.
- Lignes qui tournent : rester près du boss, suivre par derrière `[V]` (Ima sara kōryaku, TheGamer, FFXIV.wtf, BEAR GAME). Dans les deux sens `[R]` (CGW). Angle entre deux lignes du schéma : exemple `[?]`.
- Seconde série : la copie se déplace avant de frapper, vers l'un des trois autres côtés `[V]` (Ima sara kōryaku ; CGW : place au hasard). Se tenir vers le milieu en attendant `[V]` (Ima sara kōryaku, MmoGah). CGW nomme ce déplacement « Iconic Transcendence » : aucune action de ce nom dans les données, qui donnent « Iconic Execution » aux deux, et en français Transmigration incarnée pour celle de 3 s (36018) `[O]`. 36018 est bien le déplacement : son nom japonais dans les données, 化身転移, est celui que Ima sara kōryaku donne au déplacement `[V]`.
- Anneaux et cercle sur quatre joueurs en même temps `[V]` (Game8, Ima sara kōryaku ; CGW et TheGamer sans le nombre). Ensuite tout recommence `[R]` (TheGamer).
- Positions des joueurs sur les schémas : exemples `[?]`.
