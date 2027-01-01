# Sources — fiche d'instance : La tour de la Contingence

SPOILER : ce fichier nomme les deux derniers boss, leurs formes et les ennemies du pare-feu C. La fiche masque les deux boss ; la note ne nomme ni eux ni ces ennemies.

Compilé le 2027-01-01, état du jeu : patch 7.58. Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le raid date du patch 5.5 (avril 2021). Le patch 5.55 a adouci les effets de certaines attaques de boss, sans dire lesquelles : les guides d'avril 2021 peuvent donc exagérer la gravité d'un coup, pas son déroulement. Rien n'a été vérifié en jeu.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — base de données, page de la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/f1a29897772/ | 2027-01-01 | 7.58 | Officiel : boss, butin |
| Lodestone FR — notes de la mise à jour 5.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/c2f38826a8787c3690c5246530e5fcfd1ad28136 | 2027-01-01 | 5.5 | Officiel : ajout du raid, accès, composition, butin |
| Lodestone FR — notes 5.55, 5.57, 5.58, 6.0, 6.5, 7.0, 7.2 | liste : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 5.55 à 7.2 | Officiel : voir `contingence-patchs` |
| Lodestone FR — toutes les autres notes de 6.01 à 7.58 | même liste | 2027-01-01 | 6.01 à 7.58 | Officiel : cherchées sur « Contingence » ; rien sur le contenu du raid |
| Console Games Wiki (CGW) — The Tower at Paradigm's Breach | https://ffxiv.consolegameswiki.com/wiki/The_Tower_at_Paradigm%27s_Breach (texte brut, `action=raw`) | 2027-01-01 | page actuelle | Tous les combats sauf le pare-feu C |
| Digital Trends — NieR raid guide | https://www.digitaltrends.com/gaming/ffxiv-5-5-tower-paradigms-breach-raid-guide-all-strats/ | 2027-01-01 | avril 2021 (5.5) | Les quatre boss, en phrases |
| Game8 — 希望ノ砲台：「塔」攻略 | https://game8.jp/ff14/381004 | 2027-01-01 | mise à jour du 20 novembre 2025 | En japonais : tous les boss |
| アルとら (Arutora) | https://arutora.com/22811 | 2027-01-01 | 5.5 | En japonais : tous les boss, très détaillé |
| FF14予習室 (Rueka) | https://ru-eka.com/archives/8660 | 2027-01-01 | 5.5 et après | En japonais : tous les boss, avec conseils de placement |
| Tofu Games | https://tofu-games.com/ff14-ar-12/ | 2027-01-01 | 2021 | En japonais : tableau de toutes les attaques |
| ゲマジョライフ (Gemajo) | https://gemajolife.net/ff14/ff14kouryaku/5509 | 2027-01-01 | avril à juin 2021 (5.5) | En japonais : seul guide à décrire le pare-feu C |
| Lodestone JP, journal de Zero Mega | https://jp.finalfantasyxiv.com/lodestone/character/5627884/blog/4717857/ | 2027-01-01 | 5.5 | En japonais : texte d'un joueur, pas de l'éditeur |
| Lodestone JP, journal de Careless Mistake | https://jp.finalfantasyxiv.com/lodestone/character/3169336/blog/5575739/ | 2027-01-01 | 7.2 | En japonais : texte d'un joueur |
| Lodestone NA, journal d'Aretha Artemises | https://na.finalfantasyxiv.com/lodestone/character/1030908/blog/4714873/ | 2027-01-01 | 5.5 | En japonais : texte d'un joueur, premières impressions |
| BEAR GAME | https://www.blogbear.xyz/article/post-25982.html | 2027-01-01 | 5.5 | En japonais : seule la première page (premier boss) a été lue |
| FFXIV Info | https://www.ffxivinfo.com/raids/the-tower-at-paradigms-breach | 2027-01-01 | 5.5 | Butin seulement |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, Map, MapMarker, ParamGrow, Quest, BNpcName, Action, Status (fr, en) | https://v2.xivapi.com/api/ | 2027-01-01 | version courante | Noms français, objectifs, cartes, formes et durées des attaques |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/n4r3/01 à `/08` | 2027-01-01 | même version | Huit cartes, 2048 × 2048 |

Non lu : Gamer Escape (erreur 403), Thonky (pas de page pour ce raid). Aucun guide français trouvé. Les vidéos n'ont pas été regardées.

## contingence-noms

Noms officiels lus dans XIVAPI v2 `[O]`.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| The Tower at Paradigm's Breach | La tour de la Contingence | ContentFinderCondition 779 |
| Word about Komra / Konogg, Alone / Brave New World | Rencontre en noir et blanc / Au chevet de Konogg / Créatures ennemies | Quest 69207, 69570, 69571 |
| Knave of Hearts | Jack | BNpcName 9955 |
| Hansel / Gretel / Hansel & Gretel | Hansel / Gretel / duo d'armures | BNpcName 9988, 9989, 9990 |
| 2P / 2P-operated flight unit (SPOILER) | 2P / 2P : module de vol équipé | BNpcName 9918, 9919 |
| Red Girl (SPOILER) | fille en rouge | BNpcName 9920, 9950 |
| red sphere / white, black pylon / white, black wall | noyau orange / pilier blanc, noir / mur blanc, noir | BNpcName 9985, 9984, 9983, 9986, 9987 |
| Xun-Zi / Meng-Zi | identiques | BNpcName 9921, 9922 |
| False Idol / Her Inflorescence (SPOILER) | déesse factice / déesse éclose | BNpcName 9948, 9949 |
| Roar | Rugissement | Action 24245 |
| Colossal Impact | Attaque puissante | Action 24228 à 24231, 24774 à 24776 (bandes de 61 sur 20) |
| Magic Artillery Alpha / Beta | Balles magiques percutantes α / β | Action 24234, 24235 (rayon 5) / 24242, 24243 (rayon 3) |
| Replicate / Stacking the Deck | Réplication / Combinaison | Action 24233, 24586 / 24816 |
| Spheroids / Magic Barrage | Déploiement de sphères / Rafale magique | Action 24232 / 24236 (lignes de 61 sur 5) |
| Light Leap / Lunge | Bond / Charge | Action 24238, 24239 / 24241 (poussée, toute l'arène) |
| Upgraded Lance / Upgraded Shield / Repay | Renforcement : lance / bouclier / Tir de contre-attaque | Action 23656 à 23659, 23664 |
| Wail / Crippling Blow / Lamentation | Cri déchirant / Coup handicapant / Lamentation | Action 23670 à 23673, 23667, 23668 |
| Riot of Magic / Seed of Magic Alpha, Beta | Pilonnage magique / Balles magiques α, β | Action 23651, 23649, 23669 (rayon 5) |
| Tandem Assault: Bloody Sweep, Passing Lance, Breakthrough | Combinaison : balayage tranchant, ruée des lances, grande ruée | Action 25016 à 25021 |
| Bloody Sweep | Balayage tranchant | Action 23660 à 23663 (50 sur 25 par boss) |
| Passing Lance / Explosion | Ruée des lances / Explosion | Action 23654 (50 sur 24), 23655 |
| Wandering Trail / Breakthrough | Disques magiques / Grande ruée | Action 23642, 23645 ; choc 23647 |
| Hungry Lance | Lance tranchante | Action 23665, 23666 (éventails de 120°) |
| Lightfast Blade / Maneuver: Standard Laser | Lame éclair / Attaque : laser | Action 23550 (180°, incantation de 12 s) / 23551 (52 sur 5) |
| Cruelty / Manipulate Energy | Embûche / Concentration énergétique | Action 24594, 24596 / 24600, 24602 (rayon 3) |
| Shockwave / Shock: White, Black | Onde de choc / Blanc, Noir : impact | Action 24590 / 24591 à 24593 (rayon 5) |
| Generate: Barrier | Matérialisation : murs | Action 24580 à 24585 |
| Point: White, Black | Blanc, Noir : poignardage | Action 24607 à 24610 (lignes larges de 6) |
| Recreate Meteor / Wipe: White, Black | Recréation : météore / Blanc, Noir : grosse explosion | Action 24903 / 24588, 24589 |
| Diffuse Energy | Tirs dispersés | Action 24611, 24662 (120°, rayon 12) |
| Child's Play / Forced March | Marionnettiste / Marche forcée | Action 24612, 24613 / Status 1257, 3629, 3719 |
| Explosion | Explosion | Action 24614 (cercle noir, rayon 9, 15 s) |
| Sublime Transcendence | Abstraction | Action 25098, 25099 |
| Liminal Fire / F-0 Switch / Wave: White, Black | Tir / Inversion de polarité / Blanc, Noir : onde | Action 24619, 24621, 24973, 24974 |
| Deploy Armaments | Activation de l'armement | Action 23552 à 23557 (bandes de 50 sur 18) |
| Universal Assault / High-powered Laser / Low-powered Offensive | Attaque multidirectionnelle / Laser surpuissant / Balle de faible puissance | Action 23558, 23561 (70 sur 4), 23559 |
| Screaming Score / Eminence | Récital / Autorité | Action 23517, 23541 / 24021 |
| Made Magic | Déferlante magique | Action 23510, 23511 (50 sur 30) |
| Lighter Note / Darker Note | Blanc : imprécation / Noir : imprécation | Action 23512 à 23514, 23564 (rayon 6) / 23515, 23516, 23562 (rayon 6) |
| Rhythm Rings / Magical Interference | Cercles d'incantation (première forme), Anneau d'incantation (seconde) / Interférence magique | Action 23508, 23563 / 23509 (50 sur 10) |
| Seed of Magic | Balles magiques | Action 23518, 23542 |
| Pervasion / Recreate Structure / Uneven Footing | Perméabilisation / Recréation : immeuble / Impact frontal | Action 23520, 23521, 23522 (80 sur 30) |
| Recreate Signal / Mixed Signals / Crash | Recréation : feux de circulation / Allumage des feux / Collision | Action 23523, 23524, 23525 (50 sur 10) |
| Heavy Arms | Bras armé | Action 23533 (100 sur 12), 23534, 23535 (44 sur 100) |
| Distortion / The Final Song | Corruption / Ultime cantate | Action 23529, 24664 / 23530 |
| Pillar Impact / Shockwave / Towerfall | Éboulis / Onde de choc / Écroulement | Action 23536, 23566 / 23537 (rayon 7), 23538 / 23540 (70 sur 14) |
| Distorted (état) | Corruption | Status 2535 : noir devant, blanc derrière |
| Arm's Length, Surecast (actions de joueur) | Portée de bras, Stoïcisme | Action 7548, 7559 |

## contingence-mission

- ContentFinderCondition 779 : niveau requis 80, synchronisé à 80, niveau d'objet requis 495, pas de plafond propre (`ItemLevelSync` à 0) ; InstanceContent 30105, territoire 966 (`n4r3`), carte 659 ; 120 minutes (CGW, Game8) `[V]`.
- Plafond d'équipement : ParamGrow, ligne 80, `ItemLevelSync` 530 `[O]`. L'équipement du raid est de niveau d'objet 520.
- Trois équipes de 8, chacune d'un tank, deux soigneurs et cinq DPS (notes 5.5) `[O]`.
- Objectifs (InstanceContentTextData 26700 à 26705) `[O]` : franchir les pare-feux A, B, C et D, la plateforme élévatrice, puis le sommet. Ils ne nomment aucun boss ; le français et l'anglais désignent les mêmes lieux.
- Boss d'après la page officielle française, dans l'ordre `[O]` : Jack ; Hansel et Gretel ; Fille en rouge (SPOILER) ; Déesse factice (SPOILER).
- SPOILER : la description officielle de la mission résume l'histoire de la série ; la fiche ne la reprend pas.
- Ni Renforts ni Adjuration : la page et les notes n'en parlent pas `[O]`.
- Malaises et lumières clignotantes : avertissement en tête de la page du CGW, qui renvoie à des témoignages de joueurs `[R]`.

## contingence-deblocage

- Notes 5.5 `[O]` : « Au chevet de Konogg », Porion nain, Kholusia (34.7, 18.2), après « Konogg, le mal aimé » ; puis « Créatures ennemies », Porion nain, Base militaire des Pantins (9.8, 14.3), après « Au chevet de Konogg ». C'est cette seconde quête qui ouvre le raid (CGW, Rueka) `[V]`. Le site, qui calcule les coordonnées depuis les données du jeu, affiche 14.4 au lieu de 14.3.
- XIVAPI, Quest, champ PreviousQuest, en remontant `[O]` : 69571 ← 69570 « Au chevet de Konogg » ← 69534 « Konogg, le mal aimé » ← 69490 ← 69489 ← 69488 ← 69321 ← 69320 ← 69256 ou 69257 (premier raid) ← 69255 ← 69254 ← 69253, qui demande aussi 69190, dernière quête de l'épopée de base (5.0) ← 69207 « Rencontre en noir et blanc », Kholusia, qui se prend pendant l'épopée, après 69173.
- Aucune quête d'épopée lue ne demande la série `[O]`.

## contingence-patchs

- 5.5 : ajout du raid ; une pièce d'équipement par semaine ; récompenses de fin limitées `[O]`.
- 5.55 : effets de certaines actions de boss ajustés pour rendre la mission plus accessible, sans détail `[O]`.
- 5.57 : ajouté à la mission aléatoire « raids en alliance » `[O]`.
- 5.58 : plus de limite hebdomadaire sur les coffres ni sur les pièces rouillées de l'arche `[O]`.
- 6.0 : plus de limite hebdomadaire sur les agrégats stellaires inactifs `[O]`.
- 6.5 et 7.2 : changements de mémoquartz et de points d'expérience seulement `[O]`.
- Écho : non annoncé pour ce raid dans les notes lues.

## contingence-salles

- Huit cartes `[O]` : `n4r3/01` Niveau inférieur, `/02` Cyberespace A, `/03` Cyberespace B, `/04` Monorail, `/05` Niveau supérieur, `/06` à `/08` Cyberespace C (trois fois). Facteur 200 : 1 % de l'image = 10,24 m.
- Repères (MapMarker) en % `[O]` : pare-feu A (49.1, 58.1) et B (49.1, 36.0) sur la deuxième carte ; pare-feu C (45.4, 53.2) et D (54.3, 43.4) sur la troisième ; plateforme élévatrice (50.1, 53.7) sur la quatrième ; sommet (49.9, 49.9) sur la cinquième.
- Salles mesurées sur l'image, autour des repères : carré de 60 m (A), disque de 60 m (B), disque de 50 m (C), carrés de 50 m (D, plateforme, sommet).
- Quel combat dans quelle salle : six rencontres (deux boss, un groupe d'ennemies, un boss, deux machines, un boss) pour six objectifs, dans le même ordre. Aretha Artemises numérote ses étapes de la même façon `[R]`. La taille des attaques correspond : trois bandes de 20 m dans le carré de 60 m, cinq voies de 10 m dans le carré de 50 m. Attribution déduite `[?]`.
- L'arène jouable de Hansel et Gretel peut être plus petite que le disque dessiné `[?]`.
- Le petit jeu de tir se passe sans doute sur les cartes `/06` à `/08`, une par équipe `[?]` : non repris dans la fiche.

## contingence-jack

Recoupé par CGW, Digital Trends, Game8, Arutora, Rueka, Tofu et Zero Mega, sauf mention contraire `[V]`.

- Chute possible au bord (Careless Mistake, Arutora, Rueka).
- Bouche rouge : bande du milieu ; poings : deux bandes de côté (CGW, Game8, Tofu, Rueka, Digital Trends, Careless Mistake). Zero Mega écrit « mains ouvertes » pour les côtés, le CGW et Gemajo pour le milieu : la fiche ne parle que de la bouche et des poings serrés. Deux variantes à la suite la première fois : CGW `[R]`.
- Doubles à l'est ou à l'ouest, un puis deux (CGW, Game8, Arutora, Rueka). Cubes : ordre des coups (tous). Le vrai boss frapperait toujours en premier : CGW `[R]`, non repris.
- Deux cercles superposés tuent : Zero Mega `[R]` ; la fiche l'attribue à un joueur. Billes : dégâts subis augmentés (CGW, Arutora).
- Bond : deux points, à gauche et à droite ; aller au nord, devant le boss (CGW, Arutora, Careless Mistake, Tofu, Zero Mega).
- Charge : bloc dans le dos (tous). Nouveaux blocs avant la deuxième (Arutora, BEAR, Careless Mistake). Annulable (Zero Mega) `[R]`.
- Lignes en deux séries : CGW, Arutora, Tofu, BEAR, Gemajo.
- Charge du double en même temps que l'attaque en bande du vrai boss : Game8, Arutora, Rueka, Zero Mega, Gemajo, Careless Mistake. Mortel ou presque : Game8, Zero Mega.

## contingence-duo

Recoupé par CGW, Game8, Arutora, Rueka, Tofu et Zero Mega, sauf mention contraire `[V]`.

- Bouclier sur le plus blessé : CGW, Zero Mega, Careless Mistake. Arutora écrit l'inverse dans deux passages et la même chose dans un titre : écarté. Tofu décrit Coup handicapant comme une zone devant le boss ; la feuille Action (cible unique) le dément.
- Coup renvoyé de dos et de côté ; face libre ; pas de coup en zone devant lui (CGW, Game8, Rueka, Aretha Artemises). Marques : épée rouge, bouclier blanc (Rueka) `[R]`.
- Trop proches : les deux ont les deux effets (tous).
- Quelle équipe prend quel boss : Game8 cite les tanks des équipes A et C ; Careless Mistake et Rueka disent que rien n'est fixé. Divergent : pas de consigne par équipe.
- Balayage : lances dedans, bord opposé ; dehors, entre les boss ; échange annoncé par le lien rouge et bleu (tous). Tofu écrit que le coup part « du côté opposé aussi » : contredit par ses propres conseils, écarté.
- Ruée des lances : à hauteur de la boule manquante, au bord (Arutora, Rueka, Tofu, Zero Mega, Game8).
- Grande ruée : bord du côté sans lance (Arutora, Rueka, Tofu, Zero Mega, Careless Mistake, CGW). Digital Trends dit seulement « nord ou sud » : moins précis. Gemajo ne voit pas de frappe de côté à la première : non repris.
- Disques qui traversent par le centre, puis éventails (Game8, Arutora, Zero Mega, Careless Mistake). Les disques d'abord : Game8 `[R]`, Arutora.
- Lamentation répétée (CGW, Game8, Arutora, Zero Mega, Gemajo). Les baisser ensemble : Zero Mega ; Arutora précise que cela se règle seul en frappant toujours le même rôle `[R]`.

## contingence-parefeu-c

SPOILER pour le nom des ennemies. Gemajo, seul à décrire le combat `[R]` ; Zero Mega et Careless Mistake confirment la composition et les nombreuses zones au sol.

- Trois ennemies, puis trois en module de vol, l'une après l'autre (Gemajo). Zero Mega demande aux tanks des trois équipes de prendre des ennemis.
- Demi-cercle devant chacune, dans l'ordre d'apparition (Gemajo) ; la forme (180°) est confirmée par la feuille Action `[O]`.
- Lignes sur trois joueurs, à tourner vers un endroit vide (Gemajo).

## contingence-parefeu-d

SPOILER. Recoupé par CGW, Game8, Arutora, Rueka, Tofu et Careless Mistake, sauf mention contraire `[V]`.

- Combat le plus dur du raid : CGW, Careless Mistake, Aretha Artemises.
- Même couleur arrêtée, couleur opposée casse (tous). Bandes mortelles au bord et parfois au centre (CGW, Arutora, Rueka, Careless Mistake, Aretha Artemises).
- Cercles superposés mortels : CGW ; Gemajo estime qu'un seul cercle en trop ne tue pas.
- Carré de murs : joueurs enfermés ; casser avec l'autre couleur (CGW, Game8, Arutora, Zero Mega). Gemajo écrit « même couleur » : contredit par tous et par sa propre règle, écarté.
- Copies : sept (Digital Trends) ou huit (Gemajo) ; la fiche ne donne pas de nombre. Près du bord : Gemajo, Tofu.
- Petit jeu : mur et pilier de l'autre couleur, onde de la même (CGW, Game8, Careless Mistake, Gemajo). Arutora écrit « même couleur » pour les murs : contredit par les autres, écarté. La sphère se touche avec n'importe quelle couleur (Game8, Zero Mega, Gemajo, Careless Mistake) ; Tofu dit « la couleur de son onde » : écarté. Temps limité : Game8, Zero Mega. Vers la moitié des points de vie : Digital Trends, Tofu.
- Chaînes : gauche, droite ou vers le boss, jamais vers l'extérieur (CGW, Careless Mistake). Distance : la moitié de l'arène ou un peu plus. Ordre : cercles sur les joueurs, marche, puis explosions au sol (Careless Mistake ; CGW pour les deux derniers). Sprint allonge la marche : Game8 `[R]`.
- Flèches mêlées, deux fois, la seconde à angle droit : CGW ; couleurs et sens alternés : Game8, Rueka.
- Deux météores aux coins opposés, un seul abri (Game8, Arutora, Rueka, Zero Mega, CGW). Découpage en quatre : Arutora `[R]`. Zero Mega écrit « couleur inverse » puis « même couleur » : la seconde est la bonne. Flèches juste avant : CGW `[R]`.
- Copies tirées par les chaînes : CGW, Game8, Arutora, Rueka, Careless Mistake, Zero Mega ; trois boss géants (Gemajo).

## contingence-plateforme

Recoupé par CGW, Game8, Arutora, Rueka, Tofu, Gemajo et Careless Mistake, sauf mention contraire `[V]`.

- Barres électriques : milieu ; panneaux ouverts sur les flancs : côtés (Tofu, Gemajo, Careless Mistake, Arutora, Game8). Le CGW écrit « rouge : milieu, jaune : côtés », l'inverse de Tofu et de Careless Mistake : écarté, et la fiche ne parle pas de couleur.
- Les deux machines frappent parfois en même temps : Careless Mistake, Rueka.
- Lasers et billes : Tofu (six joueurs), Gemajo. Le CGW n'en parle pas.
- La première machine s'en va puis revient avec la seconde : CGW `[R]`, non repris.
- Pas de gros coup au tank : Zero Mega `[R]`.

## contingence-sommet

SPOILER. Recoupé par CGW, Digital Trends, Game8, Arutora, Rueka, Tofu et Zero Mega, sauf mention contraire `[V]`.

- Le boss s'appelle déesse factice, puis déesse éclose après Autorité. La page officielle ne donne que le premier nom ; la fiche aussi.
- Roue : le coup va du côté où elle roule (tous), et déborde le milieu (Zero Mega ; largeur de 30 m sur 50 d'après la feuille Action `[O]`).
- Ronds fléchés : trois joueurs (tous). Où les poser diffère : au centre (Game8, Aretha Artemises), au bord (Tofu, Zero Mega), dans un coin (Rueka, Careless Mistake). La fiche ne tranche pas.
- Anneaux et billes : tous. Le rayon part avant les ronds de Balles magiques : Arutora `[R]`.
- Reprise à la seconde forme en cas d'échec : CGW, Game8.
- Chute possible à la seconde forme : Careless Mistake, Aretha Artemises, Digital Trends. Aretha Artemises en parle dès la première forme.
- Immeuble : deux fois de suite (Zero Mega ; CGW : plusieurs fois). Sortir par le grand côté (Rueka) `[R]` ; il couvre environ la moitié de l'arène (Digital Trends ; 30 m sur 50 `[O]`). Aretha Artemises parle du « côté court », formule ambiguë.
- Trains : cinq voies, feu rouge sûr (tous) ; deux passages (Zero Mega, CGW). Un train tue même un joueur qui vient d'être ressuscité : Careless Mistake `[R]`, non repris.
- Bras armé : deux rochers, côtés ; un rocher, devant et derrière (Arutora, Rueka, Tofu, Game8, Zero Mega, CGW). Digital Trends écrit « bras tendus : devant ou derrière », ce qui revient au même.
- Anneaux de couleur : noir devant, blanc derrière (Status 2535 `[O]`, Rueka, Game8). Attaquer fait pivoter le joueur : Game8 `[R]`.
- Rochers : deux coins opposés, rond bleu, de l'un vers l'autre (tous). Annulable (CGW, Zero Mega, Arutora) ; les deux d'un coup, au dernier moment : Game8 `[R]` ; le CGW conseille aussi « juste avant le premier ».
- Chute des rochers : ils penchent puis tombent (Rueka, Gemajo, Careless Mistake), avec un arrêt entre les deux (Gemajo, Careless Mistake). L'ombre : trompeuse d'après Rueka `[R]`, bon repère d'après Arutora `[R]` ; la fiche cite la réserve.
- Train arrêté et copies qui tirent : CGW, Digital Trends, Tofu, Gemajo, Aretha Artemises.
- Enchaînement de fin : CGW, Careless Mistake, Gemajo. Les anneaux gênent la vue : CGW `[R]`. Zero Mega déconseille la transcendance en fin de combat, qui cache les billes `[R]`, non repris.

## contingence-limites

- Schémas indicatifs, en % du recadrage (1 m ≈ 1,2 %). Tailles tirées de la feuille Action ; côtés, sens, couleurs, place des blocs, des murs, des boules, des rochers et des feux sont des exemples `[?]`. Les deux points de chute de Bond sont posés à l'œil `[?]`.
- Sans schéma, faute de position sûre ou de forme adaptée : les doubles, les lignes du premier boss, les murs en croix avec cercles, le petit jeu, les chaînes, les ronds fléchés, les anneaux et leurs billes, la chute des rochers, le train arrêté.
- Aucune tâche propre à une équipe : voir `contingence-duo`.
- Les chemins entre les salles (portes à ouvrir, petits groupes d'ennemis) ne sont décrits par aucune source : omis.
