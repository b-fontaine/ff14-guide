# Sources — fiche d'instance : Le Sanctuaire du Serment et Le Sanctuaire du Serment (extrême)

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire et l'alliée d'un défi de l'épopée de Dawntrail (7.2). La fiche et la note carrefour n'en reprennent que ce que dit defi-niveau-100-patch-7-2-spoiler.

Deux missions du patch 7.2 : « Le Sanctuaire du Serment » (défi d'épopée) et « Le Sanctuaire du Serment (extrême) ».

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 7.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/368fe4ca93995b762cc2d654536c86c20f5e3a36/ | 2027-01-01 | 7.2 | Ajout des deux missions, accès, échange, mission aléatoire |
| Lodestone FR — 7.21 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/79b5b546cb805e318c5493b6e358c622c9b32669/ | 2027-01-01 | 7.21 | Visibilité des cercles magiques ajustée dans les deux versions |
| Lodestone FR — 7.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/38e630fc438d4d506464fc8b043e22b06a7dc839/ | 2027-01-01 | 7.3 | Écho ; extrême déplacé vers l'outil de mission |
| Lodestone FR — 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Monture plus fréquente, échange contre 99 totems |
| Lodestone FR — 7.25, 7.31, 7.35, 7.38, 7.41, 7.45, 7.5, 7.51, 7.55 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index) | 2027-01-01 | 7.25 à 7.58 | Recherche du nom de la mission : aucun changement du combat |
| XIVAPI v2 (`language=fr` et `en`) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/x6fd/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Missions, quêtes, actions, effets, répliques, carte |
| CGW — Recollection | https://ffxiv.consolegameswiki.com/wiki/Recollection (`action=raw`) | 2027-01-01 | 7.2 | Combat normal, le guide le plus complet |
| CGW — Recollection (Extreme), Zelenia, How the West Was Sung | https://ffxiv.consolegameswiki.com/wiki/Recollection_(Extreme) (`action=raw`) | 2027-01-01 | 7.2 | Extrême : description des attaques et chronologie |
| Thonky — Recollection | https://www.thonky.com/final-fantasy-xiv/duties/recollection | 2027-01-01 | 7.2 | Combat normal, rédigé séparément de CGW |
| Icy Veins — Recollection Trial Guide | https://www.icy-veins.com/ffxiv/recollection-trial-guide | 2027-01-01 | 7.2, publié le 2025-03-29 | Combat normal, par Lyra |
| Icy Veins — Recollection (Extreme) Trial Guide | https://www.icy-veins.com/ffxiv/recollection-extreme-trial-guide | 2027-01-01 | 7.2, publié le 2025-03-29 | Extrême, le plus précis, avec trois schémas des cases |
| WTFDIG — EX4 | https://wtfdig.info/72/ex4 (texte du fichier `chunks/*.js`, schémas) | 2027-01-01 | 7.2 | Extrême : résumé de quatre stratégies (Kira Milana, Hector, Mrhappy, Yukizuri) ; vidéos non regardées |
| MmoGah — Recollection Extreme Trial Guide | https://www.mmogah.com/news/ffxiv/ffxiv-patch-72-recollection-extreme-trial-guide | 2027-01-01 | 7.2, publié le 2025-04-02 | Extrême, résumé de la vidéo de Mrhappy ; site marchand, appui seulement |
| Akurosia — listes des deux missions | https://ffxivguide.akurosia.org/dt/recollection-extreme.html | 2027-01-01 | 7.2 | Numéros des actions par mission, sans explication |

Refusée à la lecture automatique (403), donc non lue : Gamer Escape. Écartées : androidexperto.com, techyorker.com, geekchamp.com (textes presque identiques et généraux, vus dans les résultats de recherche seulement). Non regardées : les vidéos liées par CGW et WTFDIG.

## defi-niveau-100-patch-7-2-spoiler

- La base marque le nom de la mission `SPOILER` ; la fiche porte `titre_revelateur: true` et un `slug` neutre.
- SPOILER : l'adversaire s'appelle Zelenia (*Zelenia*), BNpcName 13861 `[O]`. Son nom et la description de la mission racontent qui est cette personne : la fiche écrit « le boss ».
- SPOILER : une alliée, Sphene, parle pendant le combat normal `[O]` (InstanceContentTextData 42301, 42313, 42315, 42316, 42320, 42325 à 42329, 42337, 42338). La fiche ne la mentionne pas. Aucune réplique n'est reprise.
- Aucun objectif « Vaincre … » parmi les textes de la mission (42300 à 42339) : seulement des répliques `[O]`.
- SPOILER : les noms anglais *Alexandrian …* citent un lieu de l'histoire ; la fiche ne donne que le nom français de ces attaques (« … chevaleresque »), sans l'anglais. *Queen's Crusade* (Domaine sacré) et le double du boss (*Zelenia's shade*) ne sont pas nommés non plus.
- Les armes, le totem et le barde de l'extrême portent un titre du boss : non repris dans la fiche ni dans la note.

## defi-niveau-100-patch-7-2-acces

Missions `[O]` (ContentFinderCondition) :

- 1030 « Le Sanctuaire du Serment » (*Recollection*) : niveau 100, niveau d'objet 715, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS), 60 minutes. Dans la mission aléatoire des défis et celle des mentors (données et note 7.2).
- 1031 « Le Sanctuaire du Serment (extrême) » (*Recollection (Extreme)*) : niveau 100, niveau d'objet 730, 8 joueurs, 60 minutes. Dans aucune mission aléatoire.
- Plafond d'équipement : `ItemLevelSync` 0 pour les deux. La feuille ParamGrow donne 690 au niveau 100, moins que le minimum demandé : ce que cela implique n'est pas établi `[?]`, la fiche n'en dit rien.
- Renforts : aucun `[O]`. La feuille DawnContent (missions proposées avec des Renforts ou l'Adjuration) contient 1061, mais ni 1030 ni 1031.

Accès :

- Normal : pendant la quête d'épopée 70840 « Départ pour les fondations » (*Descent to the Foundation*), niveau 100, donnée par Shale au Repaire, prérequis 70839 « La réunion » `[O]` ; son paramètre INSTANCEDUNGEON1 vaut 20100, le contenu de la mission 1030 `[O]`. Confirmé par CGW, Thonky et Icy Veins `[V]`. La note 7.2 masque la quête (« ??? ») : la fiche ne la nomme pas et n'affiche ni le PNJ ni le lieu.
- Extrême : avoir terminé la quête d'épopée (« ??? » dans la note 7.2), puis parler au ménestrel errant à Tuliyollal (11.1, 14.6) `[O]`. CGW et Icy Veins nomment « Départ pour les fondations » `[R]`. CGW ajoute « Un ménestrel au Tural » (*How the West Was Sung*, 70540, prérequis 70495 « Le sentier de l'aurore » `[O]`), faite une seule fois, après quoi il faut reparler au ménestrel pour chaque nouveau défi `[R]`. Ses coordonnées dans les données du jeu s'arrondissent à 11.2, 14.7 `[O]`. La mission n'a pas de quête à elle : aucune entrée au catalogue du site.
- À la sortie, l'extrême passait par l'outil de raid ; depuis la 7.3, par l'outil de mission `[O]`.
- Écho depuis la 7.3 : après un échec survenu au moins 3 minutes après le début, 10 % de plus par échec, jusqu'à 50 % en normal ; 5 %, jusqu'à 25 % en extrême `[O]`.
- Récompense de l'extrême : échange auprès d'Uah'shepya, à Solution Neuf (8.7, 13.5) `[O]` (7.2). Depuis la 7.4, la monture tombe plus souvent et s'échange contre 99 totems `[O]`. Un totem par victoire, dix pour une arme `[V]` (CGW, Icy Veins).
- 7.21 : la « densité » du motif des cercles magiques ajustée, dans les deux versions `[O]`. Aucune mécanique changée depuis : les guides de mars et avril 2025 restent valables.

Carte `[O]` : `x6fd/00`, SizeFactor 400, la même pour les deux territoires (1270 et 1271). Le disque dessiné est centré (50 %, 50 %), de rayon 4,6 % de l'image, soit environ 24 unités du jeu (mesuré sur l'image `[?]`). La zone où l'on se bat est plus petite, environ 16 unités : sur les schémas de Hector, le bord qui blesse est à deux fois le rayon de la couronne intérieure, et Giga Foudre a un rayon intérieur de 8 `[?]`. La fiche dessine ce bord par un anneau rouge.

Ennemis `[O]` : sphère arcanique (*roseblood drop*, 13860), Mortimer (*briar thorn*, 13862 ; la fiche dit « ronces »), double du boss (13864).

Actions `[O]` (rayon et largeur en unités du jeu ; numéros normal / extrême) :

| Anglais | Français | Numéros | Forme |
|---|---|---|---|
| Alexandrian Thunder II | Méga Foudre chevaleresque | — / 43198, 43199 | cônes, portée 24, repère de 30° |
| Alexandrian Thunder III | Méga Foudre chevaleresque | 43100 à 43102 / 43235 à 43239 | cercles, rayon 4 ou 6 |
| Alexandrian Thunder IV | Giga Foudre chevaleresque | 43084, 43085 / 43219, 43220 (nommées *Thunder Slash*) | rond de rayon 8, puis anneau jusqu'à 24 |
| Shock | Choc | 43056 à 43063 / 43169 à 43180 | cercle, rayon 4 ; extrême : aussi anneau, rayon extérieur 6 |
| Power Break | Fente puissante | 43112, 43113 / 43184, 43185 | moitié de l'arène |
| Holy Hazard | Péril miraculeux | 43120 à 43126 / 43228 à 43234 | cônes, portée 24 |
| Specter of the Lost | Fente spectrale | 43128, 43129 / 43167, 43168 | cônes |
| Thunder Slash | Foudrolle | 43078 à 43083 / 43211 à 43216 | cônes de 60° |
| Perfumed Quietus | Quietus de la rose | 43094, 43095 / 43191, 43192, 43213, 43214 | toute l'arène |
| Roseblood Bloom | Déploiement arcanique | 43091, 43093 / 43193 | sol |
| Roseblood: 2nd à 6th Bloom | Déploiement arcanique : seconde à sixième forme | — / 43540 à 43544 | sol |
| Roseblood Withering | Déploiement arcanique : annihilation | — / 43545 | sol |
| Queen's Crusade | Domaine sacré | 43092 / 43194 | flaque du centre, rayon 4 (normal), 2 (extrême) |
| Stock Break | Fente | 43086 à 43090 / 43221 à 43225 | cercle, rayon 6, quatre coups |
| Valorous Ascension | Mortimer | 43070 à 43074 / 43206 à 43210 | toute l'arène ; ronces : bande, largeur 8 |
| Thorned Catharsis | Roses cathartiques | 43127 / 43166 | toute l'arène |
| Alexandrian Holy | Miracle chevaleresque | — / 43200 | tours |
| Escelons' Fall | Péril cruciforme | — / 43181 à 43183 | cônes, portée 24 |
| Blessed Barricade | Mur sacré | — / 43189 | |
| Spearpoint Push | Ruée fulgurante | — / 43187, 43188 | moitié de l'arène |
| Bud of Valor | Dupligenèse | — / 43186 | |
| Emblazon | Cercle d'exhortation | — / 43195 | |
| Encircling Thorns | Épine de rose | — / 43203, 43204 | |
| Alexandrian Banish II | Extra Bannissement chevaleresque | — / 43217, 43218 | cercle, rayon 4 |
| Alexandrian Banish III | Méga Bannissement chevaleresque | — / 43240, 43241 | cercle, rayon 4 |
| Rose Red | Rose finale | — / 43205 | toute l'arène |

Effets `[O]` : Vulnérabilité augmentée (*Vulnerability Up*), Saignement (*Bleeding*), Résistance au tranchant réduite (*Slashing Resistance Down*), Résistance à la foudre réduite+ (*Lightning Resistance Down II*), Sarment de ronces (*Thorny Vine*), Vulnérabilité magique augmentée (*Magic Vulnerability Up*).

- La forme se déduit des champs `CastType`, `EffectRange` et `Omen`, dont le sens n'est documenté par aucune source lue `[?]` : la fiche ne s'en sert que là où un guide décrit la même forme.

## defi-niveau-100-patch-7-2-normal

Le Sanctuaire du Serment, mission 1030. CGW, Thonky et Icy Veins concordent sur les attaques et leur ordre.

- Le bord de l'arène est dangereux `[V]` (CGW, Thonky ; Icy Veins ne parle que d'un « mur »). Une attaque évitable donne Vulnérabilité augmentée une minute `[R]` (CGW).
- Giga Foudre : rond puis anneau, ou l'inverse, dans l'ordre d'apparition `[V]`.
- Choc : un cercle sur chacun avec un compte à rebours, qui reste au sol et frappe plusieurs fois ; en sortir à la fin du compte à rebours `[V]`. S'écarter les uns des autres `[V]` ; aller au bord `[R]` (Thonky). La réplique « keep moving » ne demande pas de courir sans arrêt `[R]` (CGW).
- Fente puissante : la moitié de l'arène du côté de l'épée `[V]` ; zone affichée tard `[R]` (CGW).
- Péril miraculeux : deux paires de cônes opposés de 120°, dans l'ordre d'apparition `[V]`. Deux fois dans la première partie `[R]` (Icy Veins : « after the second Holy Hazard »).
- Fente spectrale : un cône sur chaque tank `[V]`. Angle inconnu : 50° en exemple dans le schéma `[?]`.
- Foudrolle : trois paires de cônes avec le rond et l'anneau ; partir de la dernière paire, entrer dans la première `[V]` (CGW, Thonky). Cônes lents, surveiller d'abord rond et anneau `[R]` (Icy Veins). Que les deux cônes d'une paire soient opposés n'est pas dit `[?]` : exemple.
- Recul depuis le centre, puis scène et Quietus de la rose `[V]`. Rester près du boss `[R]` (Thonky). CGW dit le recul inévitable.
- Déploiement arcanique : quartiers couverts de roses, qui explosent en entier, avec les quartiers rouges voisins, quand une attaque les touche ; flaque au centre, Saignement `[V]` (CGW, Icy Veins ; Thonky dit la même chose sans la règle des voisins). Six quartiers `[R]` (CGW). Premier sol : deux quartiers rouges et des cercles `[R]` (CGW ; son compte de trois cercles est confus, la fiche n'en donne pas).
- Deuxième sol : quatre quartiers rouges, deux opposés libres, quatre cercles l'un après l'autre `[R]` (CGW), avec Fente puissante ; un seul quartier sûr du bon côté `[V]` (CGW, Icy Veins, Thonky).
- Fente : quatre coups à partager `[V]` ; sur un joueur au hasard pour CGW et Thonky, sur un soigneur pour Icy Veins `[?]`. Thonky place un Choc juste avant `[R]`.
- Troisième sol : un quartier rouge sur deux `[R]` (CGW), une sphère en rougit un de plus, puis Fente puissante avec d'autres cercles `[V]`.
- Quatrième sol : deux quartiers rouges opposés `[R]` (CGW), une sphère et Péril miraculeux, aller à l'opposé de la sphère `[V]` (CGW, Icy Veins).
- Mortimer : deux ou trois coups sur tout le groupe (trois pour CGW, deux pour Icy Veins `[?]` : la fiche dit « plusieurs »), deux ronces puis deux autres, lignes droites dans cet ordre `[V]` (CGW, Thonky). Choc en même temps, puis Fente puissante `[V]`. Les deux secondes ronces sont à côté des premières `[R]` (Thonky). Quatre lignes de largeur 8 couvrent les 32 unités de l'arène : chaque paire en frappe une moitié `[?]` (calcul).
- Cinquième sol : un quartier sur deux, une sphère, rond et anneau, puis des ronces `[V]` (CGW, Icy Veins ; Thonky pour le rond et l'anneau). Roses cathartiques avant `[V]` (CGW, Thonky). Puis tout se répète `[V]` (CGW, Icy Veins).
- Positions des schémas : aucune source ne donne de coordonnées. L'orientation des quartiers et l'emplacement des roses sont des exemples `[?]`.

## defi-niveau-100-patch-7-2-extreme

Le Sanctuaire du Serment (extrême), mission 1031. Icy Veins (Lyra), WTFDIG (stratégies de quatre auteurs) et MmoGah (vidéo de Mrhappy) écrivent séparément ; CGW donne la description des attaques et leur ordre. Ils concordent. MmoGah et la stratégie Mrhappy de WTFDIG viennent de la même vidéo : ces deux-là ne comptent pas comme deux sources.

- Places fixes, tanks et soigneurs sur les axes, DPS dans les diagonales, partenaires et groupes de quatre `[V]` (Icy Veins, WTFDIG, MmoGah). Bord mortel `[R]` (Icy Veins).
- Choc : un rôle reçoit les anneaux et prend les quatre tours des diagonales, l'autre des cercles à poser à l'écart puis à quitter `[V]` (Icy Veins, MmoGah, CGW). MmoGah décale les tours vers l'est ou l'ouest `[?]` : diagonales dans le schéma. Les cercles vont à la place du partenaire sur un axe, et les tanks ont besoin du centre pour les liens `[R]` (Icy Veins). Deux attaques de suite tuent `[R]` (Icy Veins).
- Fente spectrale : deux liens sur des joueurs, à prendre par les tanks `[V]` ; jamais sur un tank `[R]` (Icy Veins). Quatre fois d'après la chronologie de CGW (ouverture, deuxième et cinquième sols, fin) `[R]`.
- Péril cruciforme : quatre coups, losanges serrés pour les quatre plus proches, espacés pour les quatre plus éloignés ; deux équipes alternent `[V]` (CGW, Icy Veins, MmoGah). Quelle équipe commence varie d'une stratégie à l'autre (WTFDIG) `[?]` : la fiche laisse le choix. Fente ensuite `[V]`. Angle des cônes : estimé sur le schéma de Kira Milana `[?]`.
- Mur sacré : quatre sphères dans les diagonales, jauge à 100 fatale `[V]` (Icy Veins, MmoGah). Tanks et soigneurs à l'ouest, DPS à l'est `[V]` (Icy Veins, WTFDIG, MmoGah). Doubles reliés à un joueur, moitié d'arène frappée du côté de l'épée, à tourner vers l'extérieur ; tours à trois `[V]` (CGW, Icy Veins). La séquence se répète trois ou quatre fois, le lien change de joueur `[V]` (CGW, Icy Veins). Première tour au sud-ouest et au nord-est `[R]` (Icy Veins). CGW nomme l'attaque Ruée fulgurante, Icy Veins Fente puissante : la fiche suit CGW et la feuille Action.
- Cases : huit secteurs et deux couronnes `[V]` (schémas d'Icy Veins et de WTFDIG).
- Premier sol : trois cônes qui tournent d'un peu plus de 90°, à suivre, puis un cercle sur chacun, hors des cases rouges `[V]` (Icy Veins, MmoGah, CGW). Départ au sud-est ou au nord-ouest `[R]` (Icy Veins). Place des cônes non documentée : pas de schéma.
- Deuxième sol : deux cases libres au centre d'un côté, deux au bord de l'autre ; choisir le côté d'après la seconde zone `[V]` (Icy Veins, MmoGah). Pas de schéma : la position des roses n'est pas donnée.
- Troisième sol : quatre tours sur les cases rouges du bord, quatre roses à poser au centre, aucune tour reliée à une autre `[V]` (CGW, Icy Veins, WTFDIG, MmoGah). La case entre deux cases rouges pour l'un, les trois autres du côté opposé `[V]` (Icy Veins, schémas de Kira Milana). Schéma de la fiche : mêmes cases que ceux d'Icy Veins et de Kira Milana ; dans le jeu, le motif peut être tourné ou retourné.
- Péril cruciforme, deuxième fois : anneaux sur un rôle, cercles à partager, chaque rôle serré de son côté, le rôle libre prend le premier coup `[V]` (Icy Veins, MmoGah). Nord et sud ou ouest et est selon la stratégie (WTFDIG). Nombre d'anneaux : trois d'un rôle pour Icy Veins, non précisé par MmoGah `[?]` : la fiche dit « des joueurs ».
- Quatrième sol : quatre roses sur les quatre cases libres voisines, quatre cercles en face `[V]` (Icy Veins, WTFDIG, MmoGah). Deux cercles sans joueur, au nord-ouest et au nord-est du motif : relevés sur les schémas d'Icy Veins, de Kira Milana et de Hector, expliqués par aucun texte ; l'action 43238 a la même forme `[?]`. Schéma : motif d'Icy Veins et de Kira Milana.
- Épine de rose : chaque DPS relié à un tank ou un soigneur, lien cassé par la distance `[V]` (CGW, Icy Veins ; MmoGah écrit « proximity », contredit par les deux autres). Départ serré sur les deux cases libres du centre, arrivée sur les cases rouges du bord pour partager le coup sur un soigneur `[V]` (Icy Veins, WTFDIG). Tanks et soigneurs à gauche, DPS à droite en regardant le boss `[R]` (Icy Veins).
- Péril cruciforme, troisième fois : une moitié d'arène avant, une après `[V]` (Icy Veins, MmoGah, CGW). La seconde peut être du même côté ou de l'autre `[R]` (CGW).
- Cinquième sol : ronces, puis Foudrolle avec le rond et l'anneau ; partir du côté épargné par les premières, passer de l'autre `[V]` (Icy Veins, MmoGah). Liens des tanks ensuite `[V]` (Icy Veins, CGW).
- Sixième sol : groupes au nord et au sud, roses côte à côte pour étendre les tours, Péril miraculeux `[V]` (Icy Veins, MmoGah ; règle des cases reliées : CGW). Roses au bord si les tours du centre sont frappées d'abord, au centre sinon `[V]` (Icy Veins ; WTFDIG : relier la tour que les premiers cônes ne touchent pas). Tour du centre pour tank et mêlée, du bord pour soigneur et distance `[V]` (Icy Veins, WTFDIG). Deux tours reliées blessent tout le groupe `[V]` (CGW, MmoGah). Ouest et est chez Hector (WTFDIG). Une variante encaisse tout avec l'ultime des tanks `[V]` (Icy Veins, WTFDIG) : non reprise. Pas de schéma : aucune source lue ne montre les tours et les cônes ensemble.
- Fin : premier sol, liens, trois Fentes, puis Rose finale `[V]` (CGW, Icy Veins, MmoGah).
- Positions des schémas : relevées à l'œil sur ceux de WTFDIG et d'Icy Veins et ramenées à l'échelle de l'arène `[?]`.
