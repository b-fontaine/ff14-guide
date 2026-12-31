# Sources — fiche d'instance : Alexander - Le Poing du Fils

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Premier combat de l'aile du Fils (*Alexander: Midas*), en normal et en sadique. Aucune refonte trouvée dans les notes officielles : les guides de 2016 décrivent toujours le combat. Aucun d'eux ne dit avoir été revérifié au patch 7.58.
Ce fichier ne raconte pas l'histoire, et la fiche non plus. La description officielle des deux missions, le journal des quêtes, la section « Dialogue » du Console Games Wiki et les répliques des feuilles de données (InstanceContentTextData 10103 à 10106 et 10108) la racontent : lus, non repris.

## sources-lues

| Source | URL | Consultée | Date ou patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — index des notes de mise à jour | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | toutes | Les 136 pages liées depuis l'index ont été téléchargées et cherchées pour « Poing du Fils », « : le Fils », « Ratfinx » et « Midas » |
| Lodestone FR — notes 3.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/c943d03754b1b6b7b654986a73d17865e9119f1e/ | 2026-12-31 | 3.2 | Officiel : ouverture du raid, quêtes, PNJ, coordonnées |
| Lodestone FR — notes 3.25, 3.3, 3.4, 3.41, 4.3, 6.1 | `…/topics/detail/03ec17e0…`, `…/3b69361e…`, `…/90aa009c…`, `…/7537c94d…`, `…/49194095…`, `…/eb8d77e9…` | 2026-12-31 | 3.25 à 6.1 | Changements qui citent ce raid, voir #poing-du-fils-versions |
| Lodestone FR — Base de données d'Éorzéa, les deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/39c6854e6a8/ , https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/2cf52917501/ | 2026-12-31 | « Version : mise à jour 7.58 » | Composition, niveau, niveau d'objet |
| CGW — Alexander - The Fist of the Son | https://ffxiv.consolegameswiki.com/wiki/Alexander_-_The_Fist_of_the_Son (lu en texte brut, `action=raw`) | 2026-12-31 | page actuelle | Normal : objectifs, stratégie de Ratfinx |
| CGW — Alexander - The Fist of the Son (Savage) | https://ffxiv.consolegameswiki.com/wiki/Alexander_-_The_Fist_of_the_Son_(Savage) (`action=raw`) | 2026-12-31 | page actuelle | Sadique : les deux combats, tableau des attaques, déroulé |
| CGW — pages liées | `…/Rearmed`, `…/A_Refrain_for_the_Undaunted`, `…/Hummelfaust`, `…/Ratfinx_Twinkledinks`, `…/Faust`, `…/Alexander:_Midas` (`action=raw`) | 2026-12-31 | pages actuelles | Quêtes, vol nécessaire, coordonnées de l'hummelfaust |
| Raven's Reminders — The Fist of the Son (A5) | https://ravensreminders.com/tldrguide/alexander-the-fist-of-the-son/ | 2026-12-31 | sans date | Normal, résumé |
| I'm Not Doctor Who (Pete Davison) | https://imnotdoctorwho.moegamer.net/2016/02/26/2229-the-fist-of-the-son-and-the-cuff-of-the-son/ | 2026-12-31 | 2016-02-26 | Normal, récit pas à pas, rédigé séparément |
| Hina Yuzuki, journal du Lodestone (japonais) | https://na.finalfantasyxiv.com/lodestone/character/1848378/blog/2797814/ | 2026-12-31 | 2016 (3.2) | Normal, guide de joueur |
| Aji Nira, journal du Lodestone (japonais) | https://jp.finalfantasyxiv.com/lodestone/character/1302030/blog/2791555 | 2026-12-31 | 2016 (3.2) | Normal, notes de joueur |
| Game8 (japonais) | https://game8.jp/ff14/308657 | 2026-12-31 | sans date | Normal |
| ff14a.net (japonais) | https://ff14a.net/raids-midas-1.php | 2026-12-31 | sans date | Normal |
| kc-blog (japonais) | http://kc-blog.com/ff14/2016/03/the-fist-of-the-son/ | 2026-12-31 | 2016-03 | Normal |
| Death & Taxes — A5S Guide (Shasta Kota) | https://web.archive.org/web/2017/http://dtguilds.enjin.com/a5sguide (le site d'origine ne répond plus) | 2026-12-31 | 2016-2017 (3.2 à 3.5) | Sadique, guide complet |
| Pastebin, notes anonymes | https://pastebin.com/49dv2eFv | 2026-12-31 | sans date | Sadique, résumé |
| Eorzean Tavern — A5N et A5S | https://eorzeantavern.com/a5n-ratfinx-twinkledinks/ , https://eorzeantavern.com/a5s-ratfinx-twinkledinks/ | 2026-12-31 | octobre 2026 | Réécrit CGW : ne compte pas comme recoupement |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, Quest, Map, MapMarker, PlaceName, Action, Status, BNpcName, ParamGrow | https://v2.xivapi.com/api/ | 2026-12-31 | version de données a6763f1ad063eb10 | Noms officiels, formes et portées des attaques, carte |
| Cache du jeu du dépôt : quetes-jeu.json, missions.json | data/cache/ | 2026-12-31 | 7.58 | Quêtes 67785 à 67790 |

Illisibles : Gamer Escape (contrôle anti-robot), mmogah (403), Reddit (403), dopr.net (pas de réponse). Trois guides vidéo (YouTube `xFScI9ez8nQ`, `j4C3_zLFCTk`, `_c3qHbIJNkg`) n'ont pas été regardés.

## poing-du-fils-versions

- Ouvert au patch 3.2 `[O]` (notes 3.2).
- 3.25 : le point de départ et les raccourcis du sadique ont été modifiés `[O]`. 3.3 : niveau d'objet requis de 215 pour le sadique `[O]`. 3.4 : limite hebdomadaire de récompenses du sadique levée `[O]` ; correction d'un bogue de ciblage du boss en normal `[O]`. 3.41 : Écho de 10 % pendant toute la durée des sadiques du Fils `[O]` ; les attaques retouchées ce jour-là concernent les trois autres combats. 4.3 : ajouté à la mission aléatoire des raids normaux `[O]`. 6.1 : cité pour les Aventures imaginaires de Khloe seulement `[O]`.
- Aucune note lue n'annonce un changement des attaques de ce combat. Les guides de 2016 restent donc utilisables ; avec l'équipement d'aujourd'hui (synchronisé au niveau 60, 270 au plus : `ParamGrow` 60 `[O]`), une partie des mécaniques peut être sautée `[?]`.
- Pas de Renforts : la mission 136 n'est pas dans `DawnContent` `[O]`.

## poing-du-fils-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Alexander - The Fist of the Son | Alexander - Le Poing du Fils | ContentFinderCondition 136 |
| Alexander - The Fist of the Son (Savage) | Alexander - Le Poing du Fils (sadique) | ContentFinderCondition 147 |
| Clear Engine Room #334 | Franchir le compartiment machine CM-334 | InstanceContentTextData 10100 |
| Clear the Clevering | Franchir la salle de recherches gobscientifiques | InstanceContentTextData 10101 |
| Arrive in Advanced Clevering | Franchir la salle d'expérimentation super-avancée | InstanceContentTextData 10102 |
| Goblixer Sample | Doses de sérum secret | InstanceContentTextData 10107 |
| The Clevering | Goblaboratoire | PlaceName 1711 |
| Faust | faust | BNpcName 3745 |
| Hummelfaust | hummelfaust | BNpcName 4709 |
| Ratfinx Twinkledinks | Ratfinx le Génie | BNpcName 4687 (boss de l'instance : `BNpcBaseBoss` 4687) |
| gobbledygroper | gobchimère | BNpcName 4688 |
| glassy-eyed shabti | chaouabti au regard vide | BNpcName 4689 |
| glassy-eyed cobra | cobra au regard vide | BNpcName 4690 |
| aether converter | convertisseur d'éther | BNpcName 4696 |
| Yorn pig | cochon de Yorn | BNpcName 4697 |
| gobbledygawker | gobœil | BNpcName 4701 |
| glassy-eyed minotaur | minotaure au regard vide | BNpcName 4702 |
| smartbomb | mégagobbombe | BNpcName 3646 |
| bomb | bombe | BNpcName 1385 et autres |
| Kaltstrahl | Kaltstrahl | Action 5605, 5607, 5836, 5838 (cône de 6) |
| Panzerschreck | Panzerschreck | Action 5609, 5840 (tout le groupe) |
| Guzzle | Glouglou | Action 5528 |
| Gobjab | Gobcoup du gauche | Action 5525, 5801 |
| Gobstraight | Gobdirect du droit | Action 5526, 5802 (ligne de 40, large de 4) |
| Gobcut | Gobuppercut | Action 5804 (cercle de 8) |
| Gobdash | Gobcharge | Action 5535, 5807 (charge large de 8) |
| Gobhook | Gobcrochet | Action 5536 (cône de 40, 3 s) |
| Boost | Contraction musculaire | Action 5522 (6 s), 5798 (5 s) |
| Gobswing | Gobcrochet plongeant | Action 5523, 5799 (rayon 50) |
| Glupgloop | Gobacide gluant | Action 5534, 5806 (cercle de 8) |
| Shock Therapy | Thérapie de choc | Action 5532, 5533 (rayon 45) |
| Bomb's Away | Lâcher de bombe | Action 5520 |
| Big Burst | Grande explosion | Action 5521, 5797 (cercle de 35) |
| Tetra Burst | Explosion en croix | Action 5518, 5795 (ligne de 50, large de 10) |
| Therapeutic Shock | Choc foudroyant ; Thérapie de choc | Action 5519, 5796 ; 5805 |
| Regorge | Vomissure | Action 5516, 5793 (cercle de 4) |
| Steel Scales | Écailles d'acier | Action 5517, 5794 (3 s) |
| the Lion's Breath | Souffle du lion | Action 5524, 5800 (cône de 6) |
| Oogle | Vue pétrifiante | Action 5788 (3 s) |
| Bomb Toss | Lancer de bombe | Action 5789 |
| Feast | Festin | Action 5786 |
| 10-tonze Slash | Taillade de 10 tonz | Action 5792 (cône de 40, 4 s) |
| Browbeat | Torgnole | Action 5475 |
| Apothecary | Apothicaire | Action 5476 |
| Wing Cutter | Aile tranchante | Action 5477 |
| Headache | Traumatisme | Status 995 (« provoque une commotion cérébrale s'il est cumulé ») |
| Concussion | Commotion cérébrale | Status 996, 997 (« Impossible d'agir […]. Les dégâts subis sont augmentés. ») |
| Bigbulge Goblixer | Gobsérum de force | Status 998 (« La transformation en sasquatch empêche toute action autre que Torgnole. ») |
| Swiftkicks Goblixer | Gobsérum de vitesse | Status 999 (« La transformation en vautour empêche toute action autre qu'Aile tranchante. ») |
| Blankface Goblixer | Gobsérum de furtivité | Status 1000 |
| Nohurts Goblixer | Gobsérum de soin | Status 1008 (dissipe l'anticoagulant, rend des PV) |
| Goblixer Overgulp | Dépendance | Status 1001 (effet secondaire à la fin ou si elle est cumulée) |
| Goblixer Grumblygut | Effet secondaire | Status 1002 |
| Bigbulge Biggerbrain | Scientifique super musclé | Status 1003 (dégâts infligés augmentés, dégâts subis réduits) |
| Anti-coagulant | Anticoagulant | Status 1004 (« rend inconscient s'il est accumulé ») |
| Enervation | Capacité de combat réduite | Status 1059, 1401 |
| Prey | Marquage | Status 420 et autres |

Le jeu parle de « sasquatch » et de « vautour » ; les guides disent gorille et oiseau, mots gardés dans la fiche. L'objectif « Vaincre Ratfinx » : le Console Games Wiki le donne en anglais (*Defeat Ratfinx Twinkledinks*) `[R]` ; aucune ligne française trouvée. Le nom ne dévoile rien de l'histoire : la fiche l'écrit.

Lecture des feuilles `[?]` : les lignes 5516 à 5536 semblent celles du normal, 5784 à 5807 celles du sadique. Gobcharge a une ligne dans chaque série (5535, 5807) et Gobcrochet une seule, dans la première : le normal pourrait donc les employer, mais aucun guide du normal ne les décrit. Elles ne sont pas dans la partie normale de la fiche.

## poing-du-fils-carte

- Carte `d2a5/00` (Map 286), SizeFactor 200, la même pour les deux missions `[O]`.
- Repères (MapMarker 215, pixels sur 2048, convertis en %) `[O]` : coursive d'entretien 50.2, 54.2 ; compartiment machine 50.2, 51.1 ; Goblaboratoire 50.2, 45.4 ; coursive d'entretien 50.2, 41.7 ; salle d'expérimentation 50.2, 31.4. Les objectifs suivent le même ordre, du sud au nord.
- Hummelfaust : coordonnées 11.2, 10.1 `[R]` (CGW), soit 49.8 %, 44.4 % : dans le Goblaboratoire. Les fausts sont au même endroit d'après CGW (sadique : l'hummelfaust tombe pendant leur combat) `[R]`.
- Ratfinx : la salle carrée du nord, dernière salle et dernier objectif `[?]` (déduction : aucune source ne donne ses coordonnées). Elle mesure environ 40 de côté, soit la grille de 4 × 4 cases de 10 que décrit Death & Taxes, ce qui va dans le même sens.
- Tracé du trajet : lecture de l'image de la carte, du sud au nord `[?]`. Le passage entre la coursive du nord et la salle de Ratfinx n'est pas dessiné ; c'est un tapis roulant d'après Pete Davison `[R]`.

## poing-du-fils-deblocage

- Quête 67785 « Le petit monde de Roundrox » (*Rearmed*), niveau 60, Roundrox, Arrière-pays dravanien (21.7, 18.9 dans les données ; 21.7, 18.8 dans les notes 3.2), prérequis 67630 « Le trésor de Roundrox » (*Enigma*) `[O]` (données du jeu, notes 3.2). CGW donne la quête comme ouvrant le raid `[R]`. Le champ `ouvre_mission` est vide pour cette quête.
- 67630 est la dernière quête de l'aile du Père : la chaîne 67626 à 67630 passe par ses quatre combats `[O]` (voir `sources/game/instances-lot-1.md`, alexander-1-noms).
- Au cours de la quête, il faut parler à Lightkix, qu'on ne peut atteindre qu'en volant dans l'Arrière-pays dravanien `[R]` (CGW, *Rearmed* : « requires flying unlocked »).
- Suite de l'aile du Fils : 67786 « Doutes et regrets » (*The Folly of Youth*), 67787 « Intervention cérébrale » (*Toppling the Tyrant*), 67788 « Étranges prédictions » (*One Step Behind*), 67789 « Une question de temps » (*A Gob in the Machine*), chacune prérequis de la suivante `[O]`.
- Sadique : quête 67790 « Un chant mythologico-mécanique » (*A Refrain for the Undaunted*), niveau 60, ménestrel errant, Mor Dhona (21.8, 8.8 dans les données ; 21.7, 8.7 dans les notes 3.2), prérequis 67789 « Une question de temps » `[O]` (données du jeu, notes 3.2) ; elle ouvre la mission « Alexander - Le Poing du Fils (sadique) » `[O]` (`InstanceContentUnlock` 30034).

## poing-du-fils-normal

Mission 136 : niveau 60, IL 200, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS), 90 minutes `[O]`.

Trajet et premier combat :

- Traverser la première zone, se servir des jets de vapeur pour sauter jusqu'en haut de la salle, passer la porte ; après l'hummelfaust, un tapis roulant mène à la salle du boss `[R]` (Pete Davison).
- Deux fausts, puis l'hummelfaust dès qu'ils sont vaincus ; ce sont des combats de dégâts, à finir vite `[V]` (Pete Davison, Hina Yuzuki, Aji Nira, kc-blog, ff14a). Façon de les prendre : un tank chacun (Pete Davison) ou les deux sur le tank principal (Hina Yuzuki) `[?]`. ff14a conseille de les tuer presque ensemble, sinon l'hummelfaust arrive renforcé `[R]` ; Pete Davison, l'un après l'autre `[R]` : divergence non reprise.
- L'hummelfaust tombe sur une zone qui pulse au sol : plus on est près, plus on prend de dégâts `[R]` (Pete Davison ; même mécanique en sadique chez CGW et Death & Taxes). Un tank le prend, l'autre aide à frapper `[R]`. Le tank reçoit des affaiblissements qui s'accumulent `[R]` (Aji Nira).

Ratfinx :

- Placement : tenir le boss dans un coin `[V]` (CGW, Raven's Reminders, Pete Davison, Hina Yuzuki, Aji Nira). Lequel : le nord-ouest `[V]` (Aji Nira ; Hina Yuzuki : nord-ouest ou nord-est ; Pete Davison : coin du fond à gauche en entrant, soit le nord-ouest). Les bombes vont au coin opposé, le sud-est `[V]` (les trois mêmes). Il ne se laisse pas déplacer avant sa première transformation `[R]` (Pete Davison).
- Flaques : entrer dans le cercle violet du centre fait couler une flaque rouge à l'est et une violette à l'ouest `[V]` (couleurs : tous ; côtés : Hina Yuzuki, Aji Nira). Le cercle blesse tant qu'on y reste `[V]` (CGW, Raven's Reminders, Game8, Aji Nira). Y rester trop longtemps menace tout le groupe `[V]` (Aji Nira : la jauge trop pleine déclenche des dégâts répétés sur tous, jusqu'à tuer le groupe `[R]` ; ff14a : l'attaque de groupe qui suit est d'autant plus forte ; même règle en sadique chez CGW). Seringues verte (nord) et bleue (sud) présentes mais sans doute inutilisées en normal `[?]` (Aji Nira).
- Rouge = gorille, pour frapper les bombes ; violette = oiseau, pour échapper à la Contraction musculaire ; la seconde action rend la forme normale `[V]` (CGW, Raven's Reminders, Pete Davison, kc-blog, ff14a). La forme de gorille n'est utile qu'à une ou deux personnes, celle d'oiseau à tout le monde `[V]` (Hina Yuzuki, kc-blog, Raven's Reminders, Aji Nira).
- Bombes (Lâcher de bombe) : explosion presque aussi large que la salle `[V]` (CGW ; rayon 35 dans les données `[O]`, salle d'environ 40) ; le gorille les envoie dans le coin opposé au groupe `[V]` ; une, puis deux, puis trois `[V]` (CGW, Aji Nira) ; à trois, deux gorilles `[R]` (Aji Nira). Ratfinx est alors petit `[R]` (ff14a). Qui active le cercle : un soigneur ou un DPS à distance `[R]` (Hina Yuzuki). Le reste du groupe se tient sur le boss `[R]` (Hina Yuzuki).
- Forme géante : Gobcoup du gauche ajoute un cumul de Traumatisme au tank ; au quatrième, Commotion cérébrale l'étourdit et Gobdirect du droit suit, à environ 90 % de sa vie s'il le prend (CGW) `[V]` (CGW, Pete Davison, Hina Yuzuki, Aji Nira). Nombre de cumuls : 4 pour ces quatre sources, 3 pour Game8 et ff14a, 5 pour kc-blog ; 4 retenu. L'autre tank provoque à ce moment-là `[V]` ; à défaut, capacités de défense `[R]` (Game8, kc-blog, ff14a).
- Contraction musculaire (*Boost*), à partir de la deuxième forme géante `[R]` (Pete Davison) : série de coups au sol sur toute la salle, presque mortelle sans la forme d'oiseau `[V]` (CGW, Pete Davison, Hina Yuzuki, Aji Nira, kc-blog, ff14a) ; quatre coups `[R]` (ff14a). Tout le monde, tanks compris, entre dans la flaque violette `[V]`.
- Gobacide gluant : une marque rouge sur un joueur au hasard, puis une grande flaque reste sous lui et blesse qui s'y tient `[V]` (CGW, Pete Davison, Game8, ff14a, kc-blog, Hina Yuzuki). À poser au bord, ni au centre, ni devant les seringues, ni dans les deux coins utilisés `[V]` ; côté sud (Hina Yuzuki) ou coin libre (Pete Davison) : le sud-ouest convient aux deux `[?]` (déduction ; donné comme exemple dans la fiche). Le tank principal n'est pas visé `[R]` (Hina Yuzuki ; DnT et Pastebin en sadique : DPS et soigneurs).
- Thérapie de choc : dégâts sur tout le groupe `[V]` (Hina Yuzuki, Game8).
- Renforts : le tank secondaire les prend `[V]` (CGW, Pete Davison, Game8, ff14a) ; des serpents faibles, à tuer vite `[R]` (Hina Yuzuki) ; une gobchimère, qui souffle devant elle : la tourner dos au groupe `[R]` (Hina Yuzuki ; cône de 6 dans les données `[O]`), à tuer en priorité `[R]` (kc-blog).

## poing-du-fils-sadique

Mission 147 : niveau 60, IL 215, 8 joueurs, 90 minutes `[O]`. « DnT » = Death & Taxes ; « Pastebin » = les notes anonymes.

Premier combat :

- Deux fausts ; Kaltstrahl, attaque devant eux ; les tanks les tournent dos au groupe `[R]` (CGW ; DnT les donne tous deux au tank principal, dans un coin). Au bout d'environ 50 secondes, l'hummelfaust tombe sur un joueur au hasard, avec des dégâts selon la distance `[V]` (CGW, DnT) ; il arrive aussi dès que les deux fausts sont vaincus `[R]` (CGW ; DnT conseille au contraire de garder ses ressources si l'on va trop vite).
- Un faust encore en vie explose : dégâts sur le groupe et Bonus de dégâts pour l'hummelfaust `[R]` (CGW).
- L'hummelfaust : Kaltstrahl en série, qui rend le tank plus vulnérable ; changer de tank après chaque série `[R]` (CGW). Panzerschreck frappe tout le groupe ; le quatrième tue l'équipe `[V]` (CGW, DnT). Limite : 90 secondes `[R]` (CGW). Le compte part de son arrivée : garder ses grosses attaques pour lui `[R]` (DnT). Après lui, la progression est gardée `[R]` (DnT).

Flaques :

- Quatre seringues : vert au nord, rouge à l'est, bleu au sud, violet à l'ouest `[V]` (CGW, DnT). Vert : retire Anticoagulant et soigne un peu ; rouge : gorille ; bleu : invisible 10 secondes, casse le lien de la gobchimère ; violet : oiseau `[V]` (CGW, DnT, Pastebin). (Pastebin écrit une fois « blue puddle » pour le gorille, puis « Red » dans sa liste : coquille.)
- Le boss qui passe dans une flaque en reçoit l'effet (soin, dégâts, invisibilité) `[V]` (CGW, DnT pour le bleu).
- Une seule personne désignée active le cercle du centre `[R]` (DnT) : une jauge pleine tue l'équipe `[V]` (CGW ; DnT : trop d'activations déclenchent la fin du combat).
- Chaque flaque pose Dépendance ; quand elle expire, ou à 12 cumuls (CGW), Effet secondaire fait de très gros dégâts `[V]` (CGW, DnT). Durée : 180 secondes puis moins à chaque cumul (CGW), 4 minutes (DnT) `[?]`, non reprise. Reprendre une flaque à temps la renouvelle `[V]` (DnT ; CGW : chaque cumul repart d'une durée).

Attaques qui reviennent :

- Gobcoup du gauche ×4 → Commotion cérébrale ; l'autre tank provoque aussitôt `[V]` (CGW, DnT, Pastebin).
- Ensuite, au hasard, Gobdirect du droit (ligne sur le tank, repousse : la tourner loin du groupe et du tank étourdi) ou Gobuppercut (marque de regroupement : partager à au moins 4, sinon c'est mortel `[R]` CGW) `[V]` (CGW, DnT, Pastebin). DnT : seul le premier est au hasard, puis ils alternent `[?]` (contredit par Pastebin et CGW). L'invulnérabilité ne protège pas de Gobuppercut `[V]` (CGW, DnT).
- Gobcharge : un joueur marqué (Marquage) ; Ratfinx fonce sur lui, dégâts plus faibles avec la distance ; s'éloigner d'au moins la moitié de la salle, avec un bouclier de soigneur ; le moindre dégât pose Capacité de combat réduite ; personne sur le trajet `[V]` (CGW, DnT, Pastebin). La première n'a pas lieu si le boss est sous 90 % `[V]` (CGW, DnT).
- Gobcrochet, juste après une charge (pas après la première, d'après les deux déroulés) : attaque mortelle sur 180 degrés devant lui ; passer derrière `[V]` (CGW, DnT, Pastebin).
- Gobacide gluant : flaque de Saignement sous le joueur marqué, 6 à 7 secondes après `[V]` (CGW, DnT). Endroit : côté ouest (CGW), milieu d'un mur nord, sud ou est (DnT) `[?]` ; accord sur « loin du groupe » `[V]`. À éviter : le centre et la flaque verte au nord (CGW) `[R]`, les coins (DnT) `[R]` ; DnT admet pourtant le milieu du mur nord `[?]`. La fiche retient les trois interdits.

Première partie (CGW : jusqu'à 60 % de vie ou 3 minutes `[R]`) :

- Deux cobras : Écailles d'acier augmente leurs dégâts, à interrompre en les étourdissant ; Vomissure pose Anticoagulant, mortel à 8 cumuls ; les tuer vite, puis flaque verte `[V]` (CGW, DnT). Tanks : le secondaire (CGW) ou un chacun (DnT) `[?]`.
- Premières bombes : une bombe à pointes dans un coin (explosion en croix, impossible à déplacer) et deux mégagobbombes vers le centre ; le gorille pousse celles-ci vers la bombe à pointes ; le groupe se met dans le coin opposé `[V]` (CGW, DnT, Pastebin). Chaque mégagobbombe ne bouge qu'une fois `[R]` (CGW).
- Contraction musculaire + quatre bombes à pointes en diagonale : la première dans un coin, la deuxième dans le coin opposé, les deux autres en revenant vers la première ; elles explosent dans l'ordre ; attendre sur la dernière, puis aller dans le premier coin dès qu'il a explosé `[V]` (CGW, DnT, Pastebin).
- Puis Gobcharge, Gobcrochet, quatre Gobcoups et leur suite `[V]`.

Deuxième partie :

- Gobchimère : liée à un joueur ; flaque bleue pour casser le lien, puis le tank secondaire la tourne dos au groupe `[V]` (CGW, DnT, Pastebin). Elle arrive au sud-ouest `[R]` (DnT).
- Bombes trompeuses : une première bombe à pointes tombe dans un coin ; rester juste à côté, hors de sa croix, puis entrer dans ce coin quand elle a explosé ; le gorille envoie les mégagobbombes au coin opposé, où tombe la deuxième bombe à pointes `[V]` (CGW, DnT, Pastebin « double corner bombs »).
- Cinq Thérapies de choc d'affilée : bon moment pour frapper, le boss est petit `[V]` (CGW, DnT, Pastebin).
- Contraction musculaire + trois bombes à pointes : sur une grille de 4 cases sur 4, une seule case reste sûre ; se tenir vers le centre avant qu'elles tombent `[V]` pour la case unique (CGW, DnT, Pastebin), `[R]` pour le centre (DnT).
- Double charge : deux joueurs marqués l'un après l'autre et un Gobuppercut à partager ; le premier marqué part dans un autre coin ; le groupe se regroupe ; Ratfinx fonce sur le premier, puis sur le second, puis lance Gobcrochet `[V]` (CGW, DnT, Pastebin). Le second marqué partage d'abord le Gobuppercut (CGW) ou s'écarte tout de suite (DnT) `[?]` ; jamais vers le premier `[V]`.
- Vague de renforts : deux gobœils, six cochons de Yorn, un minotaure ; le tank secondaire tient le minotaure à l'écart, on ne le frappe pas ; le tank principal prend les cochons pour que le minotaure ne les mange pas ; tuer les gobœils en priorité et détourner le regard de Vue pétrifiante `[V]` (CGW, DnT, Pastebin). Minotaure au nord-ouest (DnT) ou dans l'un de deux coins (CGW) `[?]`. Puis trois cochons, là où le minotaure était apparu (d'où la consigne de l'en éloigner avant) `[V]` (CGW ; DnT : nord-ouest pour les deux), et un cobra : le minotaure mange le cobra et en meurt `[V]` (CGW, DnT).
- Cinq autres Thérapies de choc, puis un chaouabti : coups critiques à chaque attaque, en zone devant lui ; le tank secondaire le tourne dos au groupe avec ses grosses défenses, à tuer avant la quatrième frappe sur le tank principal `[V]` (CGW, DnT).
- Fin : DnT place la limite de temps environ 50 secondes après une seconde gobchimère `[R]` ; CGW écrit que la partie recommence `[R]`.

Limite des sources : aucune ne situe la bulle exacte du cercle central ni celle des flaques ; leur taille dans les schémas est indicative.
