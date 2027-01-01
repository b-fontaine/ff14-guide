# Sources — fiche d'instance : Domaine divin - Aglaé

SPOILER : la section `aglae-deblocage` nomme le PNJ qui donne la seconde quête. La fiche et la note ne le nomment pas.

Compilé le 2027-01-01, état du jeu : patch 7.58. Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le raid date du patch 6.1 (avril 2022). Aucune note officielle lue n'annonce de retouche de ses mécaniques depuis : les guides de 2022 valent encore. Rien n'a été vérifié en jeu.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — base de données, page de la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/ced36158c27/ | 2027-01-01 | 7.58 | Officiel : boss, butin |
| Lodestone FR — notes de la mise à jour 6.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/eb8d77e9276687d34630094f0449af5d93b50015/ | 2027-01-01 | 6.1 | Officiel : ajout du raid, accès, composition, butin |
| Lodestone FR — notes de la mise à jour 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2027-01-01 | 6.2 | Officiel : fin des limites, mission aléatoire |
| Lodestone FR — notes 6.3, 6.5, 7.0, 7.2 | liste : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 6.3 à 7.2 | Officiel : voir `aglae-patchs` |
| Lodestone FR — autres notes de 6.11 à 7.58 | même liste | 2027-01-01 | 6.11 à 7.58 | Officiel : cherchées sur « Aglaé » ; rien sur le raid lui-même (6.18, 6.38, 6.58 : échange des pièces ; 6.4 : outil de visionnage) |
| Console Games Wiki (CGW) — Aglaia | https://ffxiv.consolegameswiki.com/wiki/Aglaia (texte brut, `action=raw`) | 2027-01-01 | page actuelle | Tous les combats, objectifs, récompenses |
| CGW — A Mission in Mor Dhona, The Realm of the Gods, The Omphalos | https://ffxiv.consolegameswiki.com/wiki/The_Realm_of_the_Gods et pages voisines | 2027-01-01 | 6.1 | Quêtes de déblocage, accès à Omphalos |
| TheGamer — Aglaia Raid Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-endwalker-aglaia-myths-of-the-realm-raid-walkthrough-guide/ | 2027-01-01 | 6.1 | Tous les combats, dans l'ordre |
| PCGamesN — FFXIV Aglaia Alliance Raid | https://www.pcgamesn.com/final-fantasy-xiv-a-realm-reborn/ffxiv-aglaia-raid | 2027-01-01 | 26 avril 2022 (6.1) | Mécaniques principales des quatre boss |
| いまさら攻略FF14 (Imasara) | https://nowff14.blogspot.com/2022/04/MotR1-Aglaia.html | 2027-01-01 | avril 2022 (6.1) | En japonais : tous les combats, dans l'ordre |
| 神ゲー攻略 (Kamigame) | https://kamigame.jp/ff14/page/260922481689261010.html | 2027-01-01 | 6.1 | En japonais : les quatre boss, accès |
| FF14プレイガイド (Playguide) | https://ff14.playguide2.net/20643/ | 2027-01-01 | 6.1 | En japonais : tableau des attaques, accès |
| ゲーム渉猟記 (Browsegames) | https://browsegames.net/ff14/ff14%E8%BC%9D%E3%81%91%E3%82%8B%E7%A5%9E%E5%9F%9F%E3%82%A2%E3%82%B0%E3%83%A9%E3%82%A4%E3%82%A2.html | 2027-01-01 | avril 2022 (6.1) | En japonais : notes sur tous les combats |
| にゃっち (Nyacchi) | https://www.nyacchi.com/aglaia/ | 2027-01-01 | 6.1 | En japonais : points principaux |
| ゲーム乱舞 (Ranbu) | https://gameranbu.jp/ff14/4616f0c37955a0038c1e | 2027-01-01 | 6.1 | En japonais : les quatre boss ; quelques erreurs |
| Eorzean Tavern — Aglaia Guide | https://eorzeantavern.com/endwalker/raids/myths-of-the-realm/aglaia/ | 2027-01-01 | 2026 | Reprend le texte du CGW : ne compte pas comme recoupement |
| Pocket Guide, version d'Akurosia | https://ffxivguide.akurosia.org/ew/aglaia.html | 2027-01-01 | 6.1 | Liste d'attaques seulement ; aucune consigne |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, Map, MapMarker, ParamGrow, Quest, BNpcName, Action, Status (fr, en) | https://v2.xivapi.com/api/ | 2027-01-01 | version courante | Noms français, objectifs, cartes, formes et durées des attaques |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/z5r1/01 à `/03` | 2027-01-01 | même version | Trois cartes, 2048 × 2048 |

Illisible : Gamer Escape (contrôle anti-robot). Aucun guide français trouvé. Les vidéos n'ont pas été regardées.

## aglae-noms

Noms officiels lus dans XIVAPI v2 `[O]`.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Aglaia | Domaine divin - Aglaé | ContentFinderCondition 866 |
| A Mission in Mor Dhona / The Realm of the Gods | Le monde chimérique / Divins démêlés | Quest 70072, 70073 |
| Byregot / Rhalgr / Azeyma / Nald'thal (Nald, Thal) | identiques | BNpcName 11281, 11273, 11277, 11286 (11288, 11289) |
| Rhalgr's emissary / lion, lioness of Aglaia | émissaire de Rhalgr / lion, lionne d'Aglaé | BNpcName 11274, 11292, 11293 |
| Byregot's avatar / Azeyma's heat / soul vessel | double de Byregot / mirage d'Azeyma / réceptacle d'âme | BNpcName 11282, 11278, 11290 |
| Ordeal of Thunder / Byregot's Ward | Épreuve électrique / Aire de l'Artisan | Action 29046, 29045 |
| Byregot's Strike / Builder's Build | Foreuse de Byregot / Besogne de Byregot | Action 29029, 29031 (cercle de 8), 29032 (cônes), 29433 |
| Levinforge / Byregot's Spire / Peal of the Hammer | Fulguration funeste / Tour de Byregot / Marteau divin | Action 29042 (50 × 10), 29040 (50 × 30), 29039 |
| Reproduce / Cloud to Ground | Reproduction / Attaque fulminante | Action 29035, 29037 (rayon 7) |
| Destructive Static / Destructive Strike | Taillade destructrice (même nom) | Action 28896 (demi-cercle, 8 s), 28889 (cône, portée 13, 5 s) |
| Destructive Charge / Boltloop | Charges destructrices / Anneaux électriques | Action 28891 (rayon 25), 28893 à 28895 (cercle de 10, anneaux 10-20 et 20-30) |
| Lightning Bolt / Bolts from the Blue | Éclair de foudre / Éclairs célestes | Action 28898 (rayon 6), 28899 |
| Lightning Reign / Destructive Bolt | Règne foudroyant / Foudre destructrice | Action 28837, 28852 (rayon 3) |
| Advent of the Eighth / Hand of the Destroyer | Anneaux astraux / Main du Destructeur | Action 28839, 28847 et 28848 (90 × 40) |
| Broken World / Lightning Storm | Comète de Rhalgr / Pluie d'éclairs | Action 28854, 29149 (morceaux, rayon 20), 28858 (rayon 5) |
| Rhalgr's Beacon / Hell of Lightning | Comète d'annihilation / Enfer électrique | Action 29460 (rayon 10), 28856 (rayon 50 ; distance de poussée non lue), 28845, 28851 (rayon 8) |
| Bronze Work | Bâton grondant | Action 28843 ; cônes 28857 |
| Double Immolation / Slash and Burn / Roaring Blaze | Immolation double / Griffes torrides / Brasier rugissant | Action 29143, 29136 (rayon 14), 29138 (anneau, creux de 6 d'après le dessin), 29134 (demi-cercle) |
| Trial by Fire / Spinning Slash | Épreuve du feu écarlate / Griffes tourbillonnantes | Action 29376, 29377 |
| Warden's Prominence / Warden's Warmth | Grandeur de la Gardienne / Étreinte effervescente | Action 28832, 28831 (rayon 6) |
| Solar Wings / Solar Flair / Sun's Shine / Haute Air | Ailes solaires / Poussière solaire / Mirages de chaleur / Éventement élevé | Action 28802 (150° d'après le dessin), 28804 (rayon 15), 28805, 28806 |
| Solar Fans / Radiant Rhythm / Radiant Finish / Radiant Flourish | Éventails solaires / Rythme enflammé / Final enflammé / Apothéose enflammée | Action 28814 (large de 10), 28815, 28817, 28820 (rayon 25) |
| Fleeting Spark | Retourné rayonnant | Action 28828 (270°, dessin tardif) |
| Solar Fold / Dancing Flame | Repli solaire / Flamme dansante | Action 29166 (croix, bras larges de 10), 28811 (30 × 30) |
| Wildfire Ward / Illuminating Glimpse | Enclave embrasée / Scintillement incandescent | Action 28826, 28827 |
| Noble Dawn / Sunbeam / Sublime Sunset | Aurore altière / Rayon de soleil / Crépuscule cérémoniel | Action 28821, 28823 (rayon 9), 28824 |
| As Above, So Below / Hells' Trial | Flamme de vie, flamme de mort / Jugement infernal | Action 28904, 28961 |
| Heat Above, Flames Below | Vie ou mort : cercle de feu | Action 29604, 29608 (cercle de 8), 29606 (anneau) |
| Far Above, Deep Below | Vie ou mort : déchaînement | Action 29610, 29613 (ligne large de 6), 29639 (rayon 6) |
| Once Above, Ever Below | Vie ou mort : calcination | Action 29631, 29633 et 29634 (rayon 6) |
| Hearth Above, Flight Below | Vie ou mort : arc ardent | Action 29642 |
| Heavens' Trial / Golden Tenet / Stygian Tenet | Jugement céleste / Dogme doré / Dogme destructif | Action 28958, 28954, 28956 |
| Hell of Fire / Wayward Soul | Enfer de feu / Anéantissement animique | Action 29368 (demi-cercle), 28944 (rayon 18) |
| Fired Up I, II, III / Fortune's Flux | Accumulation d'avoirs I, II, III / Flux de la fortune | Action 28945, 29577, 29721, 28947 |
| Soul's Measure / Twingaze / Magmatic Spell | Épreuve de la balance / Œillade odieuse / Fracas magmatique | Action 28962, 28970 (30°), 28973 (rayon 6) |
| Balance / Tipped Scales / On Balance | Jugement pananimique / Verdict suprême / En pesée | Action 28965, 28968 ; Status 3015 (pétrification à la fin) |
| Arm's Length, Surecast (actions de joueur) | Portée de bras, Stoïcisme | Action 7548, 7559 |

## aglae-mission

- ContentFinderCondition 866 : niveau requis 90, synchronisé à 90, niveau d'objet requis 565, pas de plafond propre (`ItemLevelSync` à 0) ; InstanceContent 30115, territoire 1054 (`z5r1`), 120 minutes `[O]`.
- Plafond d'équipement : ParamGrow, ligne 90, `ItemLevelSync` 660 `[O]`. Le CGW parle d'absence de synchronisation : il faut comprendre « sans plafond propre ». L'équipement du raid est de niveau d'objet 590 `[O]`.
- Trois équipes de 8, chacune d'un tank, deux soigneurs et cinq DPS (notes 6.1) `[O]`.
- Objectifs (InstanceContentTextData 33000 à 33005) `[O]` : franchir la Gloire de l'ingéniosité ; le Corridor céleste ; le Monument à la destruction ; la Cité des splendeurs ; le Cercle de la justice ; le Palais jumeau. Ils ne nomment aucun boss ; l'anglais désigne les mêmes lieux.
- Boss d'après la page officielle française, dans l'ordre `[O]` : Byregot ; Rhalgr ; Azeyma ; Nald'thal. Ce sont des dieux connus dès la création du personnage : ils ne sont pas masqués. Les deux combats intermédiaires (émissaire, lions) viennent du CGW, de TheGamer et d'Imasara `[V]`, leurs noms de BNpcName `[O]`.
- Aucune source lue ne donne de tâche fixe à l'équipe A, B ou C. Browsegames croit voir que les tanks des équipes A et C prennent souvent les lions : impression d'un joueur `[R]`, non reprise.
- Ni Renforts ni Adjuration : la page et les notes n'en parlent pas `[O]`.

## aglae-deblocage

- XIVAPI, Quest, champ PreviousQuest, en remontant `[O]` : 70073 « Divins démêlés » ← 70072 « Le monde chimérique » ← 70066 « Amour fraternel » (épopée, patch 6.1) ← 70065 « Le legs d'Alzadaal » (épopée, donjon du même nom).
- « Le monde chimérique » : membre des Élèves de Baldesion, Vieille Sharlayan (9.1, 11.5) ; données du jeu `[O]`, CGW, TheGamer, PCGamesN, Kamigame et Playguide `[V]`.
- « Divins démêlés » se prend à Omphalos (Quest 70073) `[O]`, en (6.2, 6.3) d'après le CGW `[R]`. SPOILER : donnée par G'raha Tia ; sa présence dévoile l'histoire de Shadowbringers, la fiche écrit donc l'étape en toutes lettres, sans PNJ. Elle demande d'entrer dans le raid (CGW) `[R]`.
- On entre à Omphalos par Mor Dhona : CGW (page The Omphalos), Kamigame `[V]`.
- Les notes 6.1 masquent le nom de la quête d'accès (« ??? ») et donnent pour condition d'avoir fini « Le monde chimérique » `[O]`.
- PCGamesN demande toute l'épopée du patch 6.1 : les données du jeu s'arrêtent à la quête 70066, suivies.
- Suite de la série, même champ `[O]` : 70202 « Retour à Omphalos » (deuxième raid) ← 70075 « Explorateur Deryk » ← 70074 « Le paradoxe du panthéon » ← 70073 « Divins démêlés ».
- Journal « Le Mythe éorzéen ».

## aglae-patchs

- 6.1 : ajout du raid ; une pièce d'équipement par semaine ; récompenses de fin limitées `[O]`.
- 6.2 : plus de limite hebdomadaire sur les coffres ni sur les pièces d'Aglaé rouillées ; raid ajouté à la mission aléatoire « raids en alliance » `[O]`.
- 6.3 : plus d'agrégats pétaloïdes inactifs en récompense de fin `[O]`. 6.5 : mémoquartz ajustés `[O]`.
- 7.0 : les pièces d'Aglaé ne sont plus données, d'après le CGW `[R]`.
- 7.2 : moins de points d'expérience `[O]`.
- Écho : non annoncé pour ce raid dans les notes lues.

## aglae-salles

- Trois cartes `[O]` : `z5r1/01` Voûte de la foudre, `/02` Voûte du feu, `/03` Palais jumeau. Facteur 200 : 1 % de l'image = 10,24 m.
- Repères (MapMarker) en % `[O]` : Gloire de l'ingéniosité (42.2, 64.6), Corridor céleste (49.4, 46.7), Monument à la destruction (40.4, 22.4) sur la première ; Cité des splendeurs (57.1, 54.2), Cercle de la justice (50.0, 40.2) sur la deuxième ; Palais jumeau (50.0, 50.0) sur la troisième.
- Salles vues sur l'image : carré d'environ 50 m (Byregot) ; disques d'environ 49 m (émissaire, lions) ; main ouverte, poignet au nord et doigts au sud, d'environ 62 sur 70 m (Rhalgr) ; disques d'environ 60 m (Azeyma, Nald'thal).
- Le lieu vient des objectifs `[O]` ; le centre et le cadre choisis sont déduits `[?]`.

## aglae-byregot

Recoupé par CGW, TheGamer et Imasara au moins `[V]`, sauf mention contraire.

- Le cercle bleu tue : CGW, Playguide, Browsegames ; TheGamer dit que seuls ceux qui y sont sont touchés : écarté. Poussée annulable : Imasara, Nyacchi. Viser un coin : Imasara, Kamigame.
- Croix d'éclairs partant du cercle bleu, sens inchangé : CGW, Imasara, Playguide, Nyacchi, Kamigame.
- Bord électrisé au début : CGW, Imasara. Playguide : Byregot vise le joueur le plus éloigné `[R]`, non repris.
- Aire de l'Artisan touche les voisins du tank : Kamigame, feuille Action (cône, portée 10).
- Arène de trois dalles sur cinq : Browsegames `[R]`, cohérent avec la feuille Action (Tour : 30 × 50 ; Fulguration : large de 10). Côtés est et ouest détruits : Imasara, Playguide. Les joueurs ne bougent pas avec les dalles : toutes les sources.
- Dalle du milieu sûre face à un marteau : déduit, une rangée de trois poussée d'une case couvre encore le milieu.
- Tour : attendre sur la dalle la plus loin du marteau : TheGamer, Playguide, Browsegames.
- Doubles : cinq, dont trois rapides (TheGamer, Imasara) ; à l'est (Playguide, Browsegames, Nyacchi), la fiche dit « un côté ».

## aglae-emissaire

CGW, TheGamer, Imasara, Playguide et Browsegames `[V]`.

- Charges : deux quarts d'arène (TheGamer, Playguide) ; message en jeu (CGW, TheGamer). Quarts opposés : déduit du tracé symétrique `[?]`, seulement dans le schéma.
- Trois cercles successifs sous des joueurs après les charges (Imasara, CGW). Seconde série avec la moitié : CGW, Imasara.
- Anneaux : cercle, anneau, grand anneau (TheGamer, Imasara, Browsegames, feuille Action). Deux foyers opposés (CGW).
- Gros coup en cône devant l'émissaire : CGW, feuille Action (portée 13).
- Retour au centre pour le dernier anneau : Browsegames `[R]`, cohérent avec les tailles des anneaux. Distance entre les deux foyers : non lue.

## aglae-rhalgr

Recoupé par CGW, TheGamer et Imasara au moins `[V]`, sauf mention contraire.

- Anneau frappé, même couleur : tous les guides. PCGamesN conseille aussi la couleur opposée.
- Comète brisée : abri sous la marque (CGW, TheGamer, Imasara, Kamigame, Playguide, Browsegames, Nyacchi). Seconde fois, avec deux anneaux : le CGW dit que la comète est toujours brisée ; TheGamer, Imasara, Kamigame, Playguide et Browsegames décrivent les deux cas : suivis.
- Cercles sur des joueurs après coup : trois (Imasara), huit (Browsegames) ; la fiche ne donne pas de nombre.
- Poussée : doigts repliés (Imasara, Ranbu) ; flèches vertes (CGW, TheGamer, Imasara, Nyacchi, Ranbu). Boules violettes : tous les doigts sauf un (TheGamer), certains (CGW) : la fiche dit « certains ».
- Cercles pendant les cônes : Imasara, TheGamer, Browsegames.

## aglae-lions

CGW, TheGamer, Imasara, Browsegames `[V]`.

- Ordre par les points ; lion en cercle, lionne en anneau (CGW, Browsegames). Lion d'abord : CGW, Nyacchi.
- Attaques du survivant : CGW, recoupé par la feuille Action (29376 cercle, 29377 anneau).
- Un tank par lion : Browsegames `[R]`, non repris.

## aglae-azeyma

Recoupé par CGW, TheGamer et Imasara au moins `[V]`, sauf mention contraire.

- Mirages et boules : se mettre aux pieds d'un mirage (TheGamer, Kamigame, Nyacchi), ou derrière lui (PCGamesN) ; prudence plus tard, directions moins simples (Imasara).
- Éventails : quatre ou cinq quarts de tour (Imasara, TheGamer) ; toujours quatre d'après Browsegames : écarté. Rester au centre : TheGamer, Imasara, Kamigame, Playguide. TheGamer dit que le second passage prend l'autre nombre `[R]`, non repris.
- Retourné rayonnant : sûr derrière (TheGamer, Imasara, Kamigame, Playguide, Browsegames, Nyacchi). Message sur des flammes à ses pieds : CGW.
- Croix : deux mirages, leur quart est sûr (Imasara, TheGamer, Nyacchi, Ranbu) ; trois, un seul quart (CGW, Imasara, TheGamer).
- Triangle : du milieu d'un côté vers la pointe d'en face (Imasara, TheGamer, Playguide, Browsegames, Nyacchi). Deux poussées sur trois annulables : CGW `[R]`.
- Aurore : se placer à la troisième série, puis à la première : Kamigame, Nyacchi ; TheGamer et Imasara reviennent aussi là où les premières ont éclaté.
- Crépuscule : à l'opposé (CGW, TheGamer, Imasara, Kamigame, Playguide).

## aglae-naldthal

Recoupé par CGW, TheGamer et Imasara au moins `[V]`, sauf mention contraire.

- Nald orange, Thal bleu ; fond de l'arène (CGW, TheGamer, Imasara, Kamigame, Playguide, Browsegames) ; ailes (Imasara, Nyacchi). Changement en cours d'annonce (CGW, TheGamer, Imasara, Kamigame, Playguide, Browsegames), environ 3 secondes avant (Playguide) `[R]`. Ranbu inverse les couleurs d'une attaque : écarté.
- Calcination : aller du côté de la couleur inactive (Imasara, Playguide, PCGamesN).
- Enfer de feu : se fier à la lueur (TheGamer, Imasara, Nyacchi, Playguide).
- Jugement céleste : cônes à part, partage ensemble (TheGamer, Imasara, Kamigame).
- Sphères : rester près du boss (Kamigame, Playguide, Nyacchi, Browsegames).
- Losanges : bleu explosion, jaune ou orange poussée (CGW, PCGamesN, Ranbu) ; deux marques puis trois (Imasara, Browsegames) ; le dessin disparaît (Imasara) `[R]`.
- Réceptacles : un lien par équipe, tous les joueurs n'en ont pas (Imasara, Nyacchi, Playguide). Seule l'équipe liée peut les blesser : Browsegames `[R]`, non repris.
- Balance : joueur = 1. Réceptacle : 2 ou 3 (CGW), 3 (Ranbu), 5 ou 6 (TheGamer) : désaccord `[?]`, la fiche dit « plusieurs ». Aller à l'opposé du réceptacle de son équipe : CGW, TheGamer ; pour les joueurs liés seulement d'après Imasara et Kamigame, les autres restant du côté du réceptacle (Imasara). Une erreur d'un seul joueur ne suffit pas à tout perdre : Playguide, Browsegames. Une fois droite, ne plus bouger : Imasara. Échec = défaite (toutes).
- Jauge de Transcendance pleine ensuite : CGW, Nyacchi, Browsegames. Dégâts augmentés : CGW `[R]`. Jauge remise à zéro au début des boss 2, 3 et 4 : Playguide `[R]`. Ces deux points ne sont pas repris.
- Une alliance bien équipée finit parfois le combat avant la balance : CGW `[R]`, dit dans la note.
- Arc ardent : cercle de feu puis déchaînement (CGW, TheGamer, Imasara, Kamigame).

## aglae-limites

- Schémas indicatifs, en % du recadrage (1 m ≈ 1,2 %). Tailles tirées de la feuille Action quand elle les donne ; côtés, sens et places sont des exemples `[?]`. Ouverture des quatre éclairs de Byregot, place des grands anneaux et de la paume de Rhalgr, rayon du soleil d'Azeyma : supposés `[?]`.
- Sans schéma, faute de position sûre ou de forme adaptée : les dalles, les anneaux électriques, les comètes, les cônes doubles, les deux lions, les boules de feu, le triangle, les attaques à deux couleurs autres que la première, les sphères, les losanges, les réceptacles et la balance.
