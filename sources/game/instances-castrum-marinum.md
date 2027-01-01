# Sources — fiche d'instance : Castrum Marinum et Castrum Marinum (extrême)

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire et ce qu'il devient dans la deuxième partie du combat. La fiche et la note carrefour n'en reprennent que ce que dit castrum-marinum-spoiler.

Deux missions du patch 5.4 : « Castrum Marinum » (défi facultatif de la série Complainte de Werlyt) et « Castrum Marinum (extrême) ».

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 5.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/bc8f4a5330e6081e382f2d9a8d6bbee238ce4769 | 2027-01-01 | 5.4 | Ajout des deux missions, accès, échange, missions aléatoires |
| Lodestone FR — 5.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/c2f38826a8787c3690c5246530e5fcfd1ad28136 | 2027-01-01 | 5.5 | Écho dans les deux versions ; extrême : monture plus fréquente, passage à l'outil de mission |
| Lodestone FR — 5.55 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/f4726b6fba1f4ad20aa4007a2744911f68d7c961 | 2027-01-01 | 5.55 | Extrême : monture encore plus fréquente, et contre 99 totems |
| Lodestone FR — 6.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/ec1ebd5869e7f913e1e99a3e4f0db60e00c076c2/ | 2027-01-01 | 6.0 | « Sans restriction » ouvert aux missions de Shadowbringers |
| Lodestone FR — 5.41 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index) | 2027-01-01 | 5.41 à 7.58 | Recherche du nom de la mission et du boss dans chaque note : rien sur les mécaniques |
| XIVAPI v2 (`language=fr` et `en`) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/n4fg/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Missions, quêtes, actions, répliques, carte |
| CGW — Castrum Marinum, Castrum Marinum (Extreme), Weapon of Choice | https://ffxiv.consolegameswiki.com/wiki/Castrum_Marinum (`action=raw`) | 2027-01-01 | 5.4, retouché depuis | Les deux combats, le déblocage de l'extrême |
| Gamepur — normal et extrême | https://www.gamepur.com/guides/how-to-beat-emerald-weapon-normal-in-final-fantasy-xiv ; https://www.gamepur.com/guides/how-to-beat-emerald-weapon-extreme-in-final-fantasy-xiv | 2027-01-01 | 5.4, décembre 2020 | Les deux combats ; captures non lues (refusées) |
| Digital Trends | https://www.digitaltrends.com/gaming/final-fantasy-14-emerald-weapon-normal-guide/ | 2027-01-01 | 5.4 | Normal, avec captures |
| TheGamer | https://www.thegamer.com/final-fantasy-14-castrum-marinum-guide/ | 2027-01-01 | 5.4 | Normal ; donne un niveau d'objet de 470, faux d'après le jeu |
| Gameranbu (japonais) | https://gameranbu.jp/ff14/353f99a8cc6b843d2165 (normal) ; https://gameranbu.jp/ff14/cea0c54deb2c3a38094e (extrême) | 2027-01-01 | 5.4, 2020-12-10 et 2020-12-17 | Les deux combats |
| Millenium | https://us.millenium.gg/guide/21773.html | 2027-01-01 | 5.4 | Déblocage seulement |
| BossmodReborn (code source) | https://github.com/FFXIV-CombatReborn/BossmodReborn — `T06EmeraldWeapon.cs` et `Ex7EmeraldWeapon.cs` | 2027-01-01 | 5.4 | Formes et tailles des attaques |

Non lus : Gamer Escape (403), Icy Veins (page absente). Non regardées : les vidéos liées par CGW.

## castrum-marinum-spoiler

- Titre : non masqué. C'est le nom d'une base visible dès A Realm Reborn (le carnet d'exploration la cite, Thanalan occidental), et la base ne le marque pas `SPOILER`. Il ne dit rien de l'histoire.
- SPOILER : le boss s'appelle Arme Émeraude (*the Emerald Weapon*), BNpcName 9696 `[O]`. Nom masqué (`revelateur`) dans les deux difficultés, par prudence : il dit de quoi parle la série.
- Le jeu n'a pas d'objectif « Vaincre … » parmi les textes de la mission (InstanceContentTextData 25800 à 25822) : seulement des répliques `[O]`, dont aucune n'est reprise.
- SPOILER : l'adversaire qui remplace le boss dans la deuxième partie est l'image de Gaius van Baelsar (*Black Wolf's Image*). La fiche écrit « un adversaire » et ne dit rien de son identité.
- Attaques non nommées, ou abrégées, parce que leur nom évoque le boss ou ce personnage : Rayon émeraude, Tir émeraude, Écraseur émeraude ; Terminus Est : Unus, Duo et Tres (écrits « Unus », « Duo », « Tres ») ; Legio Phantasmatis ; Fléau de l'héritier. Terminus Est et Fléau de l'héritier sont déjà, dans la fiche du Praetorium, les attaques de ce personnage.
- Les quêtes 69319 et 69431 sont affichées : leur PNJ (officier mhigois) et leurs lieux ne dévoilent rien. Le nom de 69516 (*Blood of Emerald*) laisse deviner celui du boss : la fiche la décrit sans la nommer, comme celle du Tillac des Cirrus.

## castrum-marinum-acces

Missions `[O]` (ContentFinderCondition) :

- 762 « Castrum Marinum » : niveau 80, niveau d'objet 485, 8 joueurs, 60 minutes. Dans la mission aléatoire des défis (données et note 5.4).
- 763 « Castrum Marinum (extrême) » : niveau 80, niveau d'objet 500, 8 joueurs, 60 minutes. Dans la mission aléatoire des mentors seulement.
- Plafond d'équipement : `ItemLevelSync` vaut 0 pour les deux missions ; la feuille ParamGrow donne 530 au niveau 80, le niveau auquel elles synchronisent `[O]`.
- Renforts : aucun `[O]`. La feuille DawnContent ne contient ni 762 ni 763.
- « Sans restriction » : permis pour les deux (`AllowUndersized`), depuis la 6.0 `[O]`. Un groupe déjà formé y joue à son vrai niveau ; c'est alors bien plus facile (voir `.kb/game/systemes/defis/lancer-en-recherche-equipe.md`) `[R]`.

Accès :

- Normal : pendant la quête 69516 « À la poursuite du joyau vert » (*Blood of Emerald*), niveau 80 ; son paramètre INSTANCEDUNGEON0 vaut 20073, le contenu de la mission 762 `[O]`. Officier mhigois, Les Lacs (11.4, 22.5) dans les données, (11.3, 22.5) dans la note 5.4.
- Chaîne `[O]` : 69319 « Une bataille en rouge » (*Ruby Doomsday*), puis 69431 « Sur la mer de saphir » (*Sleep Now in Sapphire*), puis 69516. La première demande la quête d'épopée 69297 « Une menace inattendue » (*Old Enemies, New Threats*) `[O]`, du patch 5.2 `[V]` (CGW donne 5.2 à la quête de l'extrême, qui suit la première). Série « Complainte de Werlyt » `[O]`.
- Extrême : quête 69378 « Un chef-d'œuvre de technologie » (*Weapon of Choice*), maquettiste des Forges, Les Lacs (11.6, 22.6) `[O]`, prérequis 69319 `[O]`. Elle se termine en parlant au PNJ et sert aux extrêmes de la série ; il faut lui reparler après chaque version normale `[R]` (CGW ; Millenium : parler à ce PNJ après la version normale). La note 5.4 demande d'avoir fini une quête « ??? » et donne ce PNJ en (11.5, 22.5) `[O]`. Cette quête n'est pas propre à cet extrême : elle ouvre d'abord celui des Nuées de Brandons. Aucune entrée au catalogue du site.
- À la sortie, l'extrême passait par l'outil de raid ; depuis la 5.5, par l'outil de mission `[O]`.
- Écho depuis la 5.5 : après un échec survenu au moins 3 minutes après le début, 10 % de plus par échec, jusqu'à 50 % en normal ; 5 %, jusqu'à 25 % en extrême `[O]`. Les données (InstanceContentBuff) donnent les mêmes pas de 10 et de 5.
- Récompense de l'extrême : échange auprès de C'intana, Mor Dhona (22.7, 6.7) `[O]` (5.4). Monture plus fréquente depuis la 5.5 puis la 5.55, qui l'échange aussi contre 99 « Totem smaragdin d'un Primordial inconnu » (*Emerald Totem*) `[O]`. Un totem par victoire, dix pour une arme `[V]` (CGW, Gameranbu).
- Aucune mécanique changée depuis la sortie dans les notes : les guides de décembre 2020 restent valables.

Carte `[O]` : `n4fg/00`, SizeFactor 400, la même pour les deux territoires (934 et 935). L'arène de la première partie y est un cercle centré (50 %, 50 %), d'environ 197 pixels de diamètre sur 2048, soit environ 25 unités du jeu de rayon (mesuré ; 25 pour CGW `[V]`). Dans la fiche, `cote: 12` : une unité vaut 1,63. Le carré de la deuxième partie (40 × 40 pour CGW) n'est pas sur la carte : les schémas le montrent par ses quatre bords en feu, et son centre est placé au centre de la carte `[?]`.

Actions `[O]` (rayon, longueur et largeur en unités du jeu ; numéros normal / extrême) :

| Anglais | Français | Numéros | Forme |
|---|---|---|---|
| Emerald Shot | Tir émeraude | 21844 / 21936 | une cible |
| Optimized Ultima | Ultima magitek | 21845, 23311 / 21937, 21938 | toute l'arène |
| Emerald Beam ; Heat Ray | Rayon émeraude ; Rayon ardent | 21802 à 21811, 20381 / 21873 à 21882, 23507 | cônes, rayon 25 (60° pour BossmodReborn et CGW) |
| Photon Laser | Laser à photons | 21812, 21814, 21816 / 21883, 21885, 21887 | cercle, rayon 12 ; anneaux jusqu'à 17, puis 23 |
| Magitek Magnetism ; Explosion | Électroaimant magitek ; Explosion | 23301, 23302, 23300 / 21908, 21909, 21910 | cercle, rayon 12 |
| Photon Burst | Salve photonique | — / 21918 à 21920 | dégâts selon la distance |
| Split | Séparation | 21818, 21819 / 21889, 21890, 21900, 21901, 21967, 21971 | |
| Sidescathe | Salve latérale | 21823 à 21826 / 21894 à 21897, 21972, 21973 | bande, largeur 25 |
| Emerald Crusher | Écraseur émeraude | 21820 à 21822 / 21891 à 21893, 21974 | cercle, rayon 6, puis recul |
| Bit Storm | Salve circulaire | 21834 / 21922 | anneau jusqu'à 25 |
| Photon Ring | Cercle photonique | 21843 / 21929 | cercle, rayon 12 |
| Divide et Impera | Divide Et Impera | 21813, 21838, 21871, 21872 / 21851, 21924, 21977, 21978 | cercle, rayon 4 ; cônes (30° pour BossmodReborn) |
| Pulse Laser | Pulsation laser | 21832 / 21914 | bande, largeur 6 |
| Bit Plasma ; Aetheroplasm | Vague éthéroplasmique ; Éthéroplasma | 21839, 21841 / 21925, 21927 | orbes, rayon 4 |
| Aetheroplasm Production | Condensation d'éthéroplasma | — / 21930, 21931 | sphères, rayon 8 |
| Extinction Impact ; Fusion Burst | Onde annihilatrice ; Fusion explosive | — / 21933, 21932 | toute l'arène |
| Expire | Jet de plasma | — / 21904, 21905, 21969 | cercle, rayon 12 |
| Aire Tam Storm ; Break | Aire Tam Storm ; Brèche | — / 21902, 21903, 21968 ; 21921 | cercle affiché de rayon 6, puis rayon 20 |
| Primus Terminus Est | Terminus Est : Unus | 21858 à 21862, 19262 / 21955 à 21959 | bande, largeur 5 ; cercles de rayon 5 (normal) |
| Secundus Terminus Est | Terminus Est : Duo | 21863 à 21866 / 21960 à 21963 | cercle, rayon 5, puis croix, bras de 25, largeur 10 |
| Tertius Terminus Est | Terminus Est : Tres | 21867 à 21869 / 21964 à 21966 | cercle, rayon 5, puis croix, bras de 25, largeur 10 |
| Legio Phantasmatis | Legio Phantasmatis | 21849 / 21940 | |
| Shots Fired | Fusillade | 21855 / 21943 | bande, largeur 5 |
| Heirsbane | Fléau de l'héritier | 21857 / 21945 | une cible |
| Mechanized Maneuver ; Airborne Explosion | Murmuration stratégique ; Bombardement aérien | — / 21946 ; 21948, 21949 | cercles, rayon 6 |
| Magitek Cannon | Canon magitek | — / 21950 | recul sur toute l'arène |
| Full Rank | Regroupement de toutes les unités | — / 21952 | |

Non décrits faute de source : Grande ruée (*Breakthrough*, 21939, bande de largeur 32) et Vrille tranchante (*Vicious Swipe*, 21842), présents dans les données, qu'aucun guide ne cite.

## castrum-marinum-normal

Castrum Marinum, mission 762. CGW, Gamepur, Digital Trends, TheGamer et Gameranbu concordent sur l'essentiel ; BossmodReborn donne les formes.

- Plate-forme ronde entourée de vide ; un joueur tombé peut être ranimé `[R]` (CGW). Le bord s'effondre à chaque Rayon émeraude `[V]` (CGW, Digital Trends, TheGamer ; Gamepur ne le dit que du second). Rayons de 25, 20 puis 15 unités : CGW, pour l'extrême `[R]`, supposés identiques en normal `[?]`.
- Ouverture : gros coup sur le tank `[V]`. Ultima magitek : coup sur tous `[V]`.
- Rayon émeraude : deux cônes, devant et derrière, tournent dans le sens de la flèche ; en même temps un cercle au centre, puis des anneaux de plus en plus loin `[V]`. Sens variable (CGW, Gamepur, Gameranbu) ; TheGamer et Digital Trends n'ont vu que le sens horaire.
- Électroaimant magitek : trois mines, deux reliées ; signes pareils, elles s'écartent ; signes différents, elles se rapprochent `[V]`. L'endroit sûr est entre deux signes pareils `[V]` (Gamepur, Digital Trends). Rayon 12 dans les données.
- Séparation, puis Salve latérale : la moitié de l'arène du côté de l'aile qui brille `[V]` (TheGamer, Digital Trends).
- Recul : cercle bleu, les jambes retombent ; se tenir près du cercle, dos au large ; un effet contre le recul marche `[V]` (Gamepur, CGW, Digital Trends). Distance : 18 unités `[R]` (BossmodReborn).
- Salve circulaire : les mains apparaissent, anneau sans affichage, aller contre le boss `[V]`. Zone sûre de rayon 8 : CGW, pour l'extrême `[R]`.
- Divide Et Impera, première partie : gros coup sur le tank, puis sur chacun `[V]` (Gamepur, TheGamer, Digital Trends ; CGW ne note que le tank).
- Pulsation laser : trois lignes sur des joueurs au hasard, plusieurs séries `[V]` (trois : CGW).
- Orbes : ils partent du tour de l'arène, traversent le centre et ressortent, pendant Salve latérale, puis le recul `[V]`. Départ en demi-cercle (CGW), des deux côtés (TheGamer), d'un seul bout (Gamepur) `[?]` : la fiche dit « autour de l'arène ».
- Boucle jusqu'à ce que le boss n'ait presque plus de vie : 1 % (CGW), 0,1 % (Gamepur) `[V]`. Puis une scène, et un point de reprise `[V]` ; il faut avoir frappé le boss une fois pour le garder `[R]` (Gamepur).
- Deuxième partie : carré bordé de flammes ou d'énergie bleue, mortel `[V]` (CGW, Gamepur ; Gameranbu parle de dégâts).
- Divide Et Impera : gros coup sur le tank et cônes vers les autres joueurs `[V]` (CGW, Gamepur ; « quelques joueurs au hasard » pour Gameranbu).
- Unus : trois joueurs poussés dans le sens de leur flèche, trois cercles du côté où l'on est poussé, les joueurs pris dans la ligne sont poussés aussi `[V]`.
- Duo : une croix (+ ou ×) part de chaque joueur `[V]`. + près des coins et × au milieu des côtés, le centre reste libre `[V]` (Gamepur ; Gameranbu et CGW pour l'extrême). Autre méthode : tous serrés dans un coin `[V]` (CGW, Gameranbu), non retenue pour que les deux versions se jouent pareil.
- Tres : trois paires d'épées, lignes dans l'ordre de chute ; entrer dans la zone de la dernière une fois qu'elle est tombée (la chute frappe aussi, rayon 5), puis passer dans celle des premières `[V]`. Places de la fiche : exemple `[?]`.
- Legio Phantasmatis : le boss s'en va, un adversaire le remplace, un tank le prend `[V]` ; ses blessures passent ensuite au boss `[R]` (CGW). Trois rangs de soldats sur un bord, un trou par rang, tirs l'un après l'autre `[V]`. Une seconde fois sur un autre bord `[R]` (Gamepur). Huit couloirs de 5 unités : largeur des données sur un carré de 40.
- Pas de temps limite en normal `[R]` (Gamepur).
- Positions des schémas : exemples `[?]`.

## castrum-marinum-extreme

Castrum Marinum (extrême), mission 763. CGW, Gamepur et Gameranbu écrivent séparément et concordent sur l'essentiel.

- Condensation d'éthéroplasma : quatre sphères bleues et quatre jaunes aux huit directions, reliées à la couleur opposée en face, avancent vers le centre ; rencontre : tout le groupe meurt `[V]`. Deux joueurs au moins par sphère ; l'une augmente les dégâts magiques reçus, l'autre les dégâts physiques, d'où l'alternance `[V]`. Quatre paires qui tournent dans le même sens, échange en diagonale si la couleur est la même `[V]` (CGW, Gameranbu) ; deux groupes de quatre : Gamepur, Gameranbu. La fiche ne garde que les paires. Quand une sphère éclate, celle d'en face doit éclater dans les 3 secondes `[R]` (CGW). Couleurs du schéma : exemple qui respecte ces règles `[?]`.
- Premier Électroaimant : trois mines, et Salve photonique sur les deux tanks, dégâts selon la distance `[V]`. Tanks à gauche et à droite de la mine seule `[V]` (CGW, Gameranbu).
- Deuxième : cinq mines, dont une paire aux signes différents `[V]`.
- Salve circulaire quand les mains sortent, Cercle photonique quand elles rentrent `[V]`. Divide Et Impera : partagé entre les deux tanks, petits cercles sur les autres `[V]`.
- Séparation : Jet de plasma autour des jambes, puis un cercle noir à un bord, qui grossit `[V]`. Rayon 20 : données (Brèche), CGW ; deux tiers de l'arène pour Gameranbu.
- Troisième : cinq mines et Pulsation laser sur deux joueurs `[V]` ; la ligne fait tomber `[R]` (Gamepur). Temps limite : 5 minutes 40 `[R]` (CGW) ; transcendance à garder pour la fin de cette partie `[R]` (Gamepur). Un second cercle noir après ces mines `[R]` (Gameranbu), non repris.
- Deuxième partie : Divide Et Impera, tanks ensemble, cônes vers les autres `[V]`.
- Unus : six joueurs, tous sauf les tanks ; dos au bord ; éviter les coins `[V]` (CGW, Gameranbu). Gamepur : par paires de même sens `[R]`. Poussée de 35 unités, tous du même côté de leur bord `[R]` (CGW).
- Tres : paire du centre première ou dernière, jamais deuxième `[R]` (CGW). Attendre au bord de la première zone puis y entrer `[V]`. CGW donne des lignes de 20 sur 5, les données 25 sur 10 : les schémas suivent les données.
- Murmuration stratégique : cinq avions à l'ouest, numérotés, explosions en ligne dans cet ordre ; attendre dans un grand numéro, passer dans une ligne déjà bombardée `[V]`. Puis Canon magitek : recul depuis le centre ; près du centre, vers un coin `[V]`. Recul de 20 `[R]` (CGW). Ordre des numéros du schéma : exemple `[?]`.
- Séparation, deux variantes dans un ordre variable `[V]`. Haut du corps : Salve latérale, puis Tres avec un recul. Jambes : Jet de plasma, puis Tres avec un cercle noir, sans recul `[V]` (CGW, Gameranbu). Avec le haut du corps, Gamepur et Gameranbu ajoutent aussi le cercle noir, CGW non ; les données associent le recul (21974) au haut et le cercle noir (21968) aux jambes : la fiche suit CGW, signale le désaccord et porte `R` `[?]`. Moment de l'effet contre le recul : chute de la troisième paire (Gamepur), vers la deuxième (Gameranbu).
- Avec le recul, la paire du centre tombe en premier ; se faire pousser vers la troisième `[R]` (CGW ; Gamepur pour la poussée vers la troisième).
- Regroupement de toutes les unités : avions à l'ouest et trois rangs de soldats au nord ; couloir du numéro 5, trous voisins d'un rang au suivant, puis recul `[V]` (le numéro 5 et les trous voisins : CGW).
- Duo : + aux coins, × au milieu des côtés `[V]` (les trois). Seconde Séparation, l'autre variante `[V]`. Puis Unus, Divide Et Impera et la longue Ultima magitek `[V]`. 6 minutes 15 `[R]` (CGW).
- Positions des schémas : exemples `[?]`.
