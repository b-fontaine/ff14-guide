# Sources — fiche d'instance : défi de niveau 100 du patch 7.3, normal et extrême (SPOILER)

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme la mission, son adversaire et un lieu de la fin de l'épopée. La fiche masque le titre et ne nomme pas le boss.

Deux missions du patch 7.3 : « La Nécropole intemporelle » (défi d'épopée) et « La Nécropole intemporelle (extrême) ».

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 7.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/38e630fc438d4d506464fc8b043e22b06a7dc839/ | 2027-01-01 | 7.3 | Ajout des deux missions, accès, Renforts, échange ; noms masqués (« ??? ») |
| Lodestone FR — 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Écho, extrême déplacé dans l'outil de mission |
| Lodestone FR — 7.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/08da97d52cca7f154f6fd1238a8744f9586bff0d/ | 2027-01-01 | 7.5 | Monture : taux relevé, échange contre 99 totems |
| Lodestone FR — 7.31, 7.35, 7.38, 7.41, 7.45, 7.51, 7.55 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index) | 2027-01-01 | 7.31 à 7.58 | Recherche du nom de la mission : aucun changement des combats |
| XIVAPI v2 (`language=fr`) | https://v2.xivapi.com/api/ | 2027-01-01 | 7.58 | Missions, quêtes, actions, effets, textes, carte |
| CGW — The Ageless Necropolis | https://ffxiv.consolegameswiki.com/wiki/The_Ageless_Necropolis (`action=raw`) | 2027-01-01 | 7.3 | Combat normal, le plus précis |
| CGW — The Minstrel's Ballad: Necron's Embrace | même site (`action=raw`) | 2027-01-01 | 7.3 | Accès, butin, ordre des répliques ; mécaniques vides |
| Thonky — The Ageless Necropolis | https://www.thonky.com/final-fantasy-xiv/duties/the-ageless-necropolis | 2027-01-01 | 7.3 | Combat normal |
| Icy Veins — The Ageless Necropolis | https://www.icy-veins.com/ffxiv/the-ageless-necropolis-trial-guide | 2027-01-01 | 7.3, mis à jour le 2025-08-06 | Combat normal |
| Gamer Escape — FFXIV Dawntrail Guide | https://gamerescape.com/2025/08/19/ffxiv-dawntrail-guide-the-ageless-necropolis/ | 2027-01-01 | 7.3, publié le 2025-08-19 | Combat normal, ordre complet |
| Icy Veins — Necron's Embrace (Extreme) | https://www.icy-veins.com/ffxiv/necrons-embrace-extreme-trial-guide | 2027-01-01 | 7.3, mis à jour le 2025-08-11 | Extrême |
| Game8 — 極永遠の闇討滅戦 | https://game8.jp/ff14/709448 | 2027-01-01 | mis à jour le 2026-12-11 | Extrême, d'après la vidéo de Lucrezia ; schémas et chronologie |
| MMOGah — Extreme Trial Mechanics Guide | https://www.mmogah.com/news/ffxiv/ffxiv-patch-73-the-ageless-necropolis-extreme-trial-mechanics-guide | 2027-01-01 | 7.3, publié le 2025-08-13 | Extrême, résumé de la vidéo de Hector Lectures ; site marchand |
| WTFDIG — EX5 | https://wtfdig.info/73/ex5 | 2027-01-01 | 7.3 | Page lue sans ses stratégies, affichées par script : non utilisée |

Écarté : SSEGold (https://www.ssegold.com/ffxiv-necron-boss-guide-dawntrail), dont les attaques et le niveau d'objet n'existent pas dans les données du jeu. Refusé à la lecture automatique (403) : le wiki de Gamer Escape. Non regardées : les vidéos.

## defi-100-73-spoiler

- La base marque le nom de la mission `SPOILER` : titre masqué, slug neutre.
- SPOILER : l'adversaire est BNpcName 14093, « Darkness » en français, *Necron* en anglais `[O]`. Aucun objectif du jeu ne le nomme (InstanceContentTextData 42900 à 42921 : des répliques seulement) `[O]`. La fiche écrit « le boss ».
- SPOILER : la quête 70907 « Le jour de la promesse » (*A Terminal Invitation*) est donnée par Y'shtola à La Mémoire vivante `[O]`, lieu que la base marque `SPOILER`. La fiche remplace l'étape par une phrase.
- Deux attaques reprennent en anglais un mot d'un nom masqué : « Aile guide » (*The End's Embrace*) et « Obscurité éternelle » (*Darkness of Eternity*). La fiche n'écrit pas ces noms anglais, et appelle la seconde « la grande attaque ».
- Le totem de l'extrême porte le même nom que cette attaque : non repris dans la fiche.

## defi-100-73-acces

Missions `[O]` (ContentFinderCondition) :

- 1061 « La Nécropole intemporelle » (*the Ageless Necropolis*) : niveau 100, niveau d'objet 725, 8 joueurs, 60 minutes, dans la mission aléatoire des défis et celle des mentors.
- 1062 « La Nécropole intemporelle (extrême) » (*the Minstrel's Ballad: Necron's Embrace*) : niveau 100, niveau d'objet 740, 8 joueurs, 60 minutes, dans aucune mission aléatoire.
- ItemLevelSync 0 pour les deux. ParamGrow donne 690 au niveau 100, moins que le minimum demandé : ce que cela implique n'est pas établi `[?]`, la fiche n'en dit rien.
- Patch 7.3 `[V]` : la note 7.3 ajoute un défi « ??? » (725) et sa version difficile, aux mêmes conditions ; CGW, Icy Veins.

Accès :

- Normal : pendant la quête d'épopée 70907, niveau 100, prérequis 70906 « La résolution du peuple » (*One of Our Own*) `[O]` ; la mission s'ouvre pendant cette quête `[V]` (CGW, Thonky, Icy Veins, Gamer Escape), après le donjon du patch 7.3 `[V]` (Thonky, Gamer Escape).
- Renforts : oui `[O]` (note 7.3 ; feuille DawnContent, ligne 35). 1062 n'y est pas `[O]`. Avec eux, deux charges de Volonté inébranlable (*Willful*, 2954), chacune changée en Persévérance absolue (*Will to Live*, 2955) au lieu d'un K.-O. ; tomber du bord recommence le combat `[R]` (CGW) ; effets `[O]`.
- Extrême : quête d'épopée terminée, puis ménestrel errant à Tuliyollal (11.1, 14.6) `[O]` (note 7.3), confirmé par CGW, Icy Veins et Game8 `[V]`. Aucune quête propre : aucune entrée au catalogue du site. CGW demande pour l'extrême du patch 7.5 la quête « Un ménestrel au Tural » (70540) ; aucune source lue ne la demande ici `[?]`.
- Écho depuis la 7.4 `[O]` : à chaque défaite du groupe entier, +10 % jusqu'à 50 % (normal), +5 % jusqu'à 25 % (extrême), sauf si l'essai a duré moins de 3 minutes.
- Depuis la 7.4, l'extrême se lance depuis l'outil de mission `[O]`.
- Butin de l'extrême : deux totems par victoire, dix contre une arme, 99 contre la monture `[V]` (CGW, Icy Veins, note 7.5), auprès d'Uah'shepya à Solution Neuf (8.7, 13.5) `[O]`. Monture plus fréquente depuis la 7.5 `[O]`.

Carte `[O]` : `x6fe/01`, SizeFactor 400, la même pour les deux territoires (1295 et 1296). L'arène y est un rectangle centré d'environ 7 % sur 5,9 % de l'image, soit 36 unités sur 30 `[?]` (mesuré à l'œil ; cohérent avec les largeurs d'attaque du jeu : trois bandes de 12 en largeur, trois rangées de 10 en profondeur). Game8 la dessine carrée.

Ennemis `[O]` : attrape-mort (*icy hands*, 14094), grand attrape-mort (*beckoning hands*, 14096), sphère d'énergie bleue (*azure aether*, 14095), agrippe-mort (*looming specter*, 14235).

Actions `[O]` (rayon, longueur et largeur en unités du jeu ; lignes normal / extrême) :

| Anglais | Français | Lignes | Forme |
|---|---|---|---|
| Fear of Death | Thanatophobie | 44521, 44522 / 44550, 44551 | toute l'arène, puis cercles de rayon 3 |
| Choking Grasp | Pression écrasante | 44523 / 44552, 44567, 44579, 44584, 44587, 44590 | ligne, 24 sur 6 |
| Cold Grip | Fouet létal | 44524, 44525 / 44553, 44554, 44611, 44612 | bandes, largeur 12 |
| Existential Dread | Jaillissement obscur | 44526 / 44555 | bande, largeur 24 |
| Memento Mori | Memento mori | 44532 / 44565, 44566 | bande, largeur 12 |
| Blue Shockwave | Onde bleue | 44546, 44547 / 44592 à 44594 | cône |
| Soul Reaping | Âme bleue | 44527 / 44556 | |
| Aetherblight | Voie bleue | 44528 à 44530 / 44561 à 44563, 44607, 44608 | cercle de rayon 20, anneau, bandes de largeur 12 (45181 à 45185) |
| Twofold Blight, Fourfold Blight | Voie bleue doublée, quadruplée | — / 44557, 44558 | |
| Grand Cross | Croix suprême | 44533 à 44537 / 44568 à 44572 | lignes de largeur 4, cercles de rayon 3 |
| Neutron Ring | Anneau de neutrons | 44538 / 44575 | toute l'arène |
| Darkness of Eternity | Obscurité éternelle | 44541 / 44580, 44613 | toute l'arène |
| Specter of Death, Invitation | Agrippe-morts, Entraînement | 44545 / 44605, 44606, 44591 | rangée, 36 sur 10 |
| Relentless Reaping | Âmes bleues enchaînées | 44531 / 44564 | |
| Crop Rotation | Rotation des âmes | 44609, 44610 | |
| Seasons of Blight | Motifs bleus enchaînés | 45166 | |
| The Second Season, The Fourth Season | Motifs bleus doublés, quadruplés | — / 45167, 45168 | |
| Mass Macabre | Panique collective | 44548 / 44595 | |
| Spreading Fear | Désagrégement | 44549 / 44585, 44586, 44596 | toute l'arène |
| The End's Embrace | Aile guide | — / 44597, 44598 | cercle, rayon 3 |
| Smite of Gloom | Coup des ténèbres | — / 44601, 44602 | cercle, rayon 10 |
| Circle of Lives | Sphères d'énergie bleues | — / 44599, 44600 | anneau, rayon extérieur 50 |
| Muted Struggle | Frappe écrasante | — / 44578 | ligne, 40 sur 6 |
| Necrotic Pulse | Déchirement | — / 44588 | |
| Chilling Fingers | Enroulement | — / 44589 | |

Effets `[O]` : Glas (*Doom*), Vulnérabilité magique augmentée (*Magic Vulnerability Up*), Saignement (*Bleeding*), Lenteur (*Slow*). Actions des joueurs : Provocation (*Provoke*), Interjection (*Interject*), Guérison (*Esuna*).

- La forme se déduit de `CastType`, dont le sens n'est documenté par aucune source lue `[?]` : la fiche ne s'en sert que là où un guide décrit la même forme.

## defi-100-73-normal

Mission 1061. CGW, Thonky, Icy Veins et Gamer Escape concordent sur les attaques et leur ordre.

- On peut tomber du bord `[V]` (CGW, Icy Veins).
- Thanatophobie : tout le groupe, huit ronds, huit mains, ligne dans le sens des doigts `[V]` ; mains impossibles à cibler, dégâts dans le rond à leur apparition `[R]` (CGW).
- Fouet létal : bords d'abord, milieu sûr, puis les deux tiers du côté du bras sombre ; aller au bord opposé `[V]` (quatre guides).
- Memento mori : bande centrale, zone qui reste, cinq mains vers l'ouest ou l'est `[V]` (CGW, Gamer Escape) ; saignement `[R]` (CGW).
- Onde bleue : cône de 90° `[R]` (CGW), sur le tank principal, suit le joueur, aller dans un coin `[V]` (Thonky, Icy Veins, Gamer Escape). Thonky parle de l'un des deux premiers en inimitié `[?]`.
- Âme bleue puis Voie bleue : anneau, près ; cercle, loin `[V]`. La première part aussitôt, la seconde après Memento mori `[V]` (CGW, Gamer Escape).
- Croix suprême : tout le groupe, petite arène ronde, deux paires de sphères, lignes à compte à rebours, petits cercles `[V]`. Aller au centre pendant l'incantation : anneau évité `[R]` (Thonky). Cinq lignes `[R]` (Gamer Escape). À la fin, croix de proximité, aller au bord entre deux sphères `[V]` (quatre guides). Anneau de neutrons : tout le groupe, retour de la grande arène `[V]`.
- Jauge *Rising Fear of Death* (nom français non lu) : tuer les mains avant 100 `[V]`. Mains par paires `[V]` (CGW, Gamer Escape) ou trois d'abord (Thonky) `[?]` : la fiche dit « par petits groupes ».
- Abysse : chacun seul, Glas de 40 secondes, trois mains, plateformes à sauter `[V]` (CGW, Icy Veins, Gamer Escape) ; Glas ne se retire pas par un soin `[V]` (Icy Veins, Gamer Escape).
- Agrippe-morts : deux mains géantes sur les bords, une rangée sur trois sûre ; touché, retour dans l'abysse `[V]` (CGW, Gamer Escape). Fouet létal ensuite `[V]` (Icy Veins, Gamer Escape).
- Âmes bleues enchaînées : cercle et anneau alternent ; après la rotation, le rond du bas part en premier, puis le sens des aiguilles d'une montre ; premier numéro impair : même ordre ; pair : ordre inverse `[V]` (CGW, Gamer Escape, exemple d'Icy Veins).
- Panique collective : quatre cercles à quatre joueurs `[V]` ; tout le groupe ensemble, c'est plus simple et le temps suffit `[R]` (Icy Veins) ; cercle oublié : dégâts au groupe `[V]` (CGW, Thonky). Thanatophobie en même temps `[V]` (Icy Veins, Gamer Escape).
- Ensuite Âme bleue, Memento mori, Agrippe-morts, Onde bleue, Voie bleue `[V]` (CGW, Gamer Escape) ; Croix suprême, puis reprise à partir des quatre formes `[V]` (Icy Veins, Gamer Escape pour l'ordre).
- Positions des schémas : aucune source ne donne de coordonnées. Bandes et rangées découlent des largeurs du jeu ; place du boss au nord d'après les schémas de Game8 (extrême) ; mains, cercles à quatre et rayon de la petite arène (environ 10 unités) en exemple `[?]`.

## defi-100-73-extreme

Mission 1062. Trois guides écrits séparément (Icy Veins ; Game8, d'après Lucrezia ; MMOGah, d'après Hector) concordent sur les attaques et leur ordre, sauf mention.

- Paires tank et mêlée, soigneur et distance ; deux groupes de quatre, ouest et est ; places fixes, tanks et mêlée au nord `[V]`. Chez Game8 les paires sont les mêmes pour la petite arène.
- Onde bleue : deux coups, dans un coin nord, échange des tanks ou action d'invulnérabilité `[V]` (Icy Veins, Game8 pour l'échange ; Icy Veins, MMOGah pour l'invulnérabilité) ; le second tank provoque pendant l'incantation `[R]` (Icy Veins) ; le premier coup laisse Vulnérabilité magique augmentée `[R]` (Icy Veins).
- Thanatophobie : chaque main tire sur le joueur le plus proche, sans affichage ; l'attirer vers l'extérieur `[V]`. Ligne sud : soigneurs au milieu (Icy Veins, MMOGah) ou aux bouts (Game8) `[?]` : les schémas suivent les deux premiers. Place des ronds relevée sur Game8, qui montre deux dispositions.
- Memento mori et Coup des ténèbres : tanks du côté sombre (quatre mains, une bande libre), les six autres du côté clair (une main) `[V]`. Cercles qui ne doivent pas se superposer `[V]`.
- Âme bleue : cercle, anneau, bande centrale, bandes latérales ; doublée à quatre, quadruplée à deux `[V]`. Dedans ou dehors `[V]` (Game8, MMOGah). Seconde forme toujours contraire de la première `[R]` (MMOGah) : non repris.
- Aile guide : poser le cercle sur la première main, attirer, esquiver, puis Onde bleue, puis la forme gardée `[V]`.
- Croix suprême : se serrer au centre, attirer les ronds, aller dans la diagonale de la paire `[V]` ; premières lignes sur les points cardinaux, deuxièmes à côté des diagonales `[V]` (Icy Veins, MMOGah). Tours et cercles par rôle, deux séries inversées `[V]`. Game8 conseille plutôt les points cardinaux avant la seconde série, MMOGah aussi pour les lignes suivantes `[?]` : la fiche ne le précise pas. Derniers ronds au centre, puis proximité `[V]`.
- Jauge : petites mains par vagues (trois pour MMOGah, quatre pour Icy Veins `[?]`), deux grandes mains, une par tank, tournées vers l'extérieur `[V]`.
- Abysse : Glas de 50 secondes, épreuve par rôle `[V]` (trois guides). Le saignement du soigneur continue après la mort de la main `[R]` (MMOGah).
- Agrippe-morts, puis Aile guide dans la rangée sûre, puis Fouet létal `[V]`. Touché : retour dans l'abysse `[V]` ; s'y laisser mourir pour être relevé `[R]` (Icy Veins).
- Âmes bleues enchaînées : quatre formes différentes, départ par le rond du bas, ordre des numéros gardé, partage sur le dernier coup `[V]`.
- Sphères d'énergie bleues : cinq sphères, une main géante entre le deuxième et le troisième éclat, puis une forme avec partage `[V]` (Icy Veins, Game8, MMOGah). Deuxième passage : quatre sphères près du centre `[V]` (Icy Veins, MMOGah), mains géantes sur la moitié de la zone sûre `[R]` (Icy Veins).
- Panique collective : deux cercles à quatre, quatre à deux, quatre à trois `[V]` (Icy Veins, Game8). À quatre : tanks et mêlée au nord `[V]`. À deux : par partenaires (Icy Veins, MMOGah) ; Game8 apparie autrement. À trois : sans les tanks, d'abord loin du cône, puis l'inverse `[V]`. Effet de 5 secondes (Icy Veins) ou 4 (MMOGah) `[?]` : « quelques secondes ».
- Suite : Fouet létal, quatre formes, Thanatophobie, sphères, Memento mori, Croix suprême, puis dernière grande attaque fatale `[V]` (Game8 : 11 min 17 s ; MMOGah ; CGW, réplique).
- Positions des schémas : relevées à l'œil sur ceux de Game8 et ramenées au rectangle `[?]`.
