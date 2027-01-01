# Sources — fiche d'instance : La Chaire de l'Exilée et La Chaire de l'Exilée (extrême)

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme l'adversaire d'un défi de l'épopée d'Endwalker (6.4) et la créature qui l'accompagne. La fiche et la note carrefour n'en reprennent que ce que dit defi-niveau-90-patch-6-4-spoiler.

Deux missions du patch 6.4 : « La Chaire de l'Exilée » (défi d'épopée) et « La Chaire de l'Exilée (extrême) ».

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 6.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a25b89e87ce747f28fc45353fcb26b8e56333a86/ | 2027-01-01 | 6.4 | Ajout des deux missions, accès, échange, mission aléatoire |
| Lodestone FR — 6.41 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/344211eee85ec190ef314e9ec643b8aeae89e540/ | 2027-01-01 | 6.41 | Corrections de bogues du combat |
| Lodestone FR — 6.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/90af3dab13baa2713fc9f0ae37e658422e0d2bf6/ | 2027-01-01 | 6.5 | Écho ; extrême déplacé vers l'outil de mission ; monture plus fréquente |
| Lodestone FR — 6.55 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/88eefe20e22d5dc194c530bce4968b70d77eb50e/ | 2027-01-01 | 6.55 | Monture encore plus fréquente, échange contre 99 totems |
| Lodestone FR — toutes les autres notes de 6.45 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index) | 2027-01-01 | 6.45 à 7.58 | Recherche du nom de la mission : aucun changement du combat |
| XIVAPI v2 (`language=fr` et `en`) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/z5fb/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Missions, quêtes, actions, effets, répliques, carte |
| CGW — The Voidcast Dais | https://ffxiv.consolegameswiki.com/wiki/The_Voidcast_Dais (`action=raw`) | 2027-01-01 | 6.4 | Combat normal |
| CGW — The Voidcast Dais (Extreme) | https://ffxiv.consolegameswiki.com/wiki/The_Voidcast_Dais_(Extreme) (`action=raw`) | 2027-01-01 | 6.4 | Extrême : attaques, chronologie, explications détaillées |
| Icy Veins — The Voidcast Dais Trial Guide | https://www.icy-veins.com/ffxiv/the-voidcast-dais-trial-guide | 2027-01-01 | 6.4, mis à jour le 2023-05-19 | Combat normal, par Lyra |
| Icy Veins — The Voidcast Dais Extreme Trial Guide | https://www.icy-veins.com/ffxiv/the-voidcast-dais-extreme-trial-guide | 2027-01-01 | 6.4, mis à jour le 2023-05-25 | Extrême, par Lyra |
| Thonky — The Voidcast Dais | https://www.thonky.com/final-fantasy-xiv/duties/the-voidcast-dais | 2027-01-01 | 6.4 | Combat normal, rédigé séparément |
| Game8 (japonais) — défi normal | https://game8.jp/ff14/520811 | 2027-01-01 | 6.4, page mise à jour le 2026-09-07 | Combat normal, court |
| Game8 (japonais) — défi extrême | https://game8.jp/ff14/529320 | 2027-01-01 | 6.4, page mise à jour le 2026-09-29 | Extrême, 39 schémas d'arène relevés |
| Elemental Raid Macros | https://meynananeytha.github.io/FFXIV-Elemental-Raid-Macros/6.0_endwalker/extreme_trials/golbez | 2027-01-01 | 6.4 | Extrême : différences entre les deux stratégies japonaises |
| BossMod (code source) | https://github.com/awgil/ffxiv_bossmod/tree/master/BossMod.Modules/Endwalker (T06, Ex6) | 2027-01-01 | — | Formes, tours, repoussement, ordre des attaques, plan de l'arène |

Non lues : Twinfinite et Gamer Escape (page de contrôle anti-robot). Non regardées : les vidéos liées par CGW et Game8.

## defi-niveau-90-patch-6-4-spoiler

- La base marque le nom de la mission `SPOILER` ; la fiche porte `titre_revelateur: true` et un `slug` neutre.
- SPOILER : l'adversaire s'appelle Golbez, BNpcName 12365 `[O]`. Son nom, celui du lieu (« Hypercube de Golbez ») et la description de la mission racontent l'histoire : la fiche écrit « le boss ».
- SPOILER : une dragonne, Azdaja, est mêlée au combat `[O]` (description de la mission, actions 33910 à 33913, répliques 36712 à 36719). Son sort est un moment de l'histoire : la fiche écrit « une créature d'ombre » ou « l'ombre violette », et ne cite ni « Ombre d'Azdaja » (*Azdaja's Shadow*), ni « Descente draconique » (*Dragon's Descent*).
- SPOILER : la quête du normal est donnée par Zero, sur la Lune rouge `[O]` : la fiche ne nomme ni la quête, ni le PNJ, ni le lieu.
- Aucun objectif « Vaincre … » : `ContentTodo` vaut 0 ; les textes 36700 à 36721 sont des répliques `[O]`. Aucune n'est reprise.
- Les armes et le totem de l'extrême portent un titre du boss : non repris dans la fiche ni dans la note.

## defi-niveau-90-patch-6-4-acces

Missions `[O]` (ContentFinderCondition) :

- 949 « La Chaire de l'Exilée » (*the Voidcast Dais*) : niveau 90, niveau d'objet 615, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS), 60 minutes. Dans la mission aléatoire des défis (données et note 6.4) et celle des mentors.
- 950 « La Chaire de l'Exilée (extrême) » (*the Voidcast Dais (Extreme)*) : niveau 90, niveau d'objet 630, 8 joueurs, 60 minutes. Dans la mission aléatoire des mentors, pas dans celle des défis. Icy Veins écrit 640 : la note 6.4 et les données disent 630.
- Plafond d'équipement : `ItemLevelSync` 0 pour les deux missions ; la feuille ParamGrow donne 660 au niveau 90, plafond appliqué par la synchronisation de niveau `[O]`.
- Renforts : aucun `[O]`. La feuille DawnContent (missions proposées avec des Renforts ou l'Adjuration) ne contient ni 949 ni 950.

Accès :

- Normal : pendant la quête d'épopée 70278 « Un souvenir sibyllin » (*Abyssal Dark*), niveau 90, prérequis 70277 « La lune rouge » `[O]` ; son paramètre INSTANCEDUNGEON0 vaut 20089, le contenu de la mission 949 `[O]`. Confirmé par CGW, Thonky et Icy Veins `[V]`. La note 6.4 masque la quête (« ??? »).
- Extrême : avoir terminé la quête d'épopée (« ??? » dans la note 6.4), puis parler au ménestrel errant à Vieille Sharlayan (12.7, 14.2) `[O]`. Icy Veins nomme *Abyssal Dark* `[R]`. CGW donne comme quête requise « Vers sharlayanais » (*I Wandered Sharlayan as a Minstrel*, 69707) `[R]`, donnée par ce ménestrel, prérequis 70000 « Arpenteur des finitudes » `[O]`. Elle sert à tous les extrêmes d'Endwalker : la mission n'a pas de quête à elle, donc aucune entrée au catalogue du site.
- À la sortie, l'extrême passait par l'outil de raid ; depuis la 6.5, par l'outil de mission `[O]`.
- Écho depuis la 6.5 : après un échec survenu au moins 3 minutes après le début, 10 % de plus par échec, jusqu'à 50 % en normal ; 5 %, jusqu'à 25 % en extrême `[O]`.
- Récompense de l'extrême : échange auprès de Nesvaaz, à Radz-at-Han (10.6, 10.0) `[O]` (6.4). Deux totems par victoire, dix pour une arme `[V]` (CGW, Icy Veins ; Game8 pour les deux totems). La monture tombe plus souvent depuis la 6.5, encore plus depuis la 6.55, et s'échange contre 99 totems depuis la 6.55 `[O]`.
- 6.41 : deux bogues corrigés (direction du repoussement pour des joueurs au même endroit, boss immobile après certaines attaques) `[O]`. Aucune mécanique changée depuis : les guides de mai 2023 restent valables.

Carte `[O]` : `z5fb/00`, SizeFactor 400, la même pour les deux territoires (1140 et 1141). Le carré dessiné est centré (50 %, 50 %) ; son côté, mesuré sur l'image, est de 120 pixels sur 2048, soit 30 unités du jeu : c'est exactement l'arène de 30 sur 30 décrite par CGW et BossMod `[V]`. Sur un recadrage de côté 8, l'arène va de 13,4 à 86,6 et une unité vaut 2,44.

Actions `[O]` (rayon et largeur en unités du jeu ; numéros normal / extrême) :

| Anglais | Français | Numéros | Forme |
|---|---|---|---|
| Terrastorm | Aérolithe flottant | 33893 / 33894 | cercle, rayon 16 |
| Crescent Blade | Lame demi-lune | 33899 / — | demi-cercle, portée 22 |
| Phases of the Blade | Taillade demi-lune | — / 34523, 34546 | deux demi-cercles, devant puis derrière |
| Arctic Assault | Assaut arctique | 33888 / 33889 | carré de 15 sur 15 |
| Void Meteor, Void Comet | Météore du néant, Comète du néant | 33966, 33967 / 33968, 33969 | cercles, rayon 4 puis 6 |
| Lingering Spark | Étincelle persistante | 33897 / 33898 | cercle, rayon 5 |
| Binding Cold | Geôle glaciale | 33970 / 33971 | toute l'arène |
| Black Fang | Croc obscur | 33907 / 33908, 34512, 34586 | toute l'arène |
| Azdaja's Shadow | Ombre d'Azdaja | 33910, 34558 / 33912 (petit), 33913 (grand), 34559 | |
| Shadow Crescent | Lame demi-lune obscure | 33927 / — | demi-cercle, portée 22 |
| Phases of the Shadow | Taillade demi-lune obscure | — / 34535, 34543 | deux demi-cercles |
| Rising Beacon | Flambeau ascendant | 33935 / 34540 | cercle, rayon 10 |
| Rising Ring | Anneau ascendant | 33936 / 34541 | anneau, rayon extérieur 22 (intérieur 6 : BossMod) |
| Burning Shade | Ombre brûlante | 33939 / 33940 | cercle, rayon 5, à chacun le sien |
| Immolating Shade | Ombre incandescente | 33941 / 33942 | cercle, rayon 6, à partager |
| Flames of Eventide | Flammes du crépuscule | — / 33915 | bande, largeur 6 |
| Dragon's Descent | Descente draconique | 33943 / 33944 | repoussement |
| Explosion, Massive Explosion | Explosion, Grosse explosion | 33945 à 33947, 33951 / 33949, 33950, 33952 | tours, rayon 4 |
| Cauterize | Cautérisation | 33953 / 33954 | bande, largeur 12 |
| Double Meteor | Météore double | 33974, 34699 / 33975, 34700 | dégâts qui baissent avec la distance |
| Gale Sphere | Sphères de vent ténébreux | 33876 à 33879 / 33880 à 33883 | bandes, largeur 5 |
| Void Stardust | Pluie de comètes du néant | 33957, 33961 / 33958, 33962 | cercle, rayon 6 |
| Abyssal Quasar | Quasar abyssal | — / 33963 | cercle à partager, rayon 3 |
| Eventide Fall | Éclat crépusculaire concentré | 34483 / 34484 | bande, largeur 6 |
| Eventide Triad | Triple éclat crépusculaire | — / 34482 | cône |
| Void Blizzard III | Méga Glace du néant | — / 33890 | cercle à partager, rayon 6 |
| Void Aero III | Méga Vent du néant | — / 33884 | cercle à partager, rayon 3 |
| Void Tornado | Tornade du néant | — / 33885 | cercle à partager, rayon 6 |

Effet `[O]` : Flammes du crépuscule (*Flames of Eventide*, Status 3573) : d'importants dégâts si l'effet est accumulé 3 fois.

## defi-niveau-90-patch-6-4-normal

La Chaire de l'Exilée, mission 949. CGW, Thonky, Icy Veins et Game8 écrivent séparément et concordent sur les attaques.

- Arène carrée sans rebord : on peut tomber `[V]` (CGW, Icy Veins) ; un joueur tombé peut être relevé après un délai `[R]` (CGW).
- Aérolithe flottant : un rocher glisse vers un coin et couvre un grand cercle, environ la moitié de l'arène ; aller à l'opposé `[V]`. Lame demi-lune ensuite `[R]` (Icy Veins).
- Lame demi-lune : toute la moitié devant le boss, qui se tourne vers un joueur au hasard ; passer derrière `[V]`.
- Assaut arctique : deux murs de glace, pointes vers la zone frappée ; deux quarts opposés frappés, deux sûrs `[V]` (CGW, Icy Veins ; Thonky et Game8 pour le sens des pointes). Puis Lame demi-lune `[R]` (Icy Veins).
- Météore du néant : sur les deux tanks, quatre coups puis un gros, en cercle ; s'écarter l'un de l'autre et du groupe `[V]`.
- Étincelle persistante : plusieurs séries de cercles sous les joueurs, bouger `[V]` ; trois séries `[R]` (Game8).
- Geôle glaciale : tout le groupe, plus Gelure pendant environ 9 secondes `[V]`. Réduire les dégâts pendant l'incantation réduit aussi ceux qui suivent `[R]` (Game8 ; CGW dit la même chose de l'extrême).
- Scène, puis Croc obscur : plusieurs coups, le dernier fort `[V]`.
- Lame demi-lune obscure : la même moitié, puis un cercle autour du boss, puis un cercle sur chacun ou un partage `[V]`. La première fois les cercles, la seconde le partage `[R]` (Game8 ; Icy Veins dit « l'un ou l'autre »). L'anneau de l'extrême n'a pas été vu en normal `[R]` (BossMod).
- Tours : un soigneur marqué repousse tout le groupe ; deux tours à l'est et à l'ouest `[V]` (CGW, Game8). Une place et trois, ou deux et deux `[R]` (Game8 ; BossMod a des tours de 1, 2 et 3 ; Icy Veins ne cite que 1 et 3). Le nombre de piliers dans la tour donne le nombre de joueurs `[V]` (Thonky, Icy Veins). Le soigneur reste au centre `[V]` (Game8, CGW « au centre ou un peu au sud » ; Thonky dit au bord, à égale distance). Distance du repoussement : environ 10 unités, estimée par BossMod `[?]` ; place exacte des tours `[?]`.
- Ligne et météores : la créature reste liée au soigneur marqué et tire une bande vers lui ; deux météores tombent dans les deux coins d'un même côté et blessent moins de loin `[V]` (CGW, Icy Veins, Game8) ; ce côté est le nord ou le sud `[R]` (CGW). Diriger la bande à l'écart du groupe `[V]` (CGW, Game8, Thonky). Le schéma (météores au nord, groupe au sud-ouest, soigneur au sud-est) est un exemple `[?]`.
- Places des joueurs dans les schémas des tours (normal et extrême) : l'arrivée, pas le départ.
- Sphères de vent ténébreux : quatre doubles du boss aux quatre bords, l'un après l'autre, dans le sens des aiguilles d'une montre ou l'inverse `[R]` (CGW) ; les sphères de chaque bord tirent des bandes dans le même ordre ; se placer face au trou, puis changer `[V]`. Des deux premiers doubles on déduit le premier déplacement, des deux derniers le second `[R]` (CGW). Place des trous : relevée sur les schémas de l'extrême (Game8), presque identique d'après Icy Veins `[R]`.
- Pluie de comètes du néant : un cercle dans deux coins opposés, puis une file qui longe le bord et revient par l'intérieur ; commencer à côté du premier cercle, hors de la file, et y entrer dès qu'il a explosé `[V]` (Icy Veins, Thonky, Game8).
- Étincelle persistante, puis Éclat crépusculaire concentré : une bande à partager sur chaque soigneur, deux groupes de quatre, jamais dans les deux à la fois à cause de la vulnérabilité magique `[V]` (Icy Veins, Game8).
- Ordre de la deuxième partie : Icy Veins place les comètes après les premières sphères, Game8 à la fin `[?]` : la fiche reste vague. Les attaques se répètent ensuite `[R]` (Icy Veins).

## defi-niveau-90-patch-6-4-extreme

La Chaire de l'Exilée (extrême), mission 950. CGW, Icy Veins et Game8 écrivent séparément et concordent ; BossMod confirme l'ordre et les formes.

- Places : tanks au nord et au sud, soigneurs à l'est et à l'ouest, DPS dans les diagonales ; deux groupes d'un tank, un soigneur, deux DPS ; des paires tank ou soigneur avec un DPS `[V]` (Icy Veins, Game8, CGW).
- Aérolithe flottant : deux rochers dans deux coins opposés, et Étincelle persistante sous chacun ; attendre dans un coin libre, près du boss, la fin de l'incantation, puis tourner d'un quart `[V]`.
- Taillade demi-lune : devant, puis derrière `[V]`. Geôle glaciale ensuite `[V]`.
- Sphères : le nord et le sud d'abord, dans un ordre variable, puis l'est et l'ouest `[V]`. Assaut arctique frappe avec la deuxième salve `[V]`. L'un des deux premiers bords laisse libre un côté, l'autre le milieu ; les deux derniers font passer du nord au sud ou l'inverse `[V]` (CGW, schémas de Game8). Taillade demi-lune juste après `[V]`.
- Météore du néant, puis Croc obscur en plusieurs coups `[V]` ; six d'après BossMod `[R]`.
- Ombre : petite, tout près du boss, elle annonce cercle au centre et partage à quatre ; grande, sur toute l'arène, anneau et cercle sur chacun `[V]`. La forme sert à la Taillade demi-lune obscure suivante, parfois bien plus tard `[V]`. La seconde est toujours l'inverse de la première `[R]` (Icy Veins). Pour la petite ombre, être déjà vers le bord au deuxième coup `[R]` (Game8) ; se regrouper au sud avant l'attaque `[R]` (CGW).
- Flammes du crépuscule : trois coups en bande sur le premier en inimitié ; à trois, mort, même sous invulnérabilité `[V]` (Icy Veins, Game8). L'autre tank provoque après le deuxième `[V]` ; CGW accepte aussi après le premier.
- Météore double : tour à trois au nord, tour à deux au sud, dans deux coins opposés ; un soigneur repousse depuis le centre ; un DPS et un tank ou soigneur portent un météore `[V]`. DPS au nord, tanks et soigneurs au sud, les porteurs dans les coins sans tour `[V]`. Le soigneur marqué tire ensuite la bande vers le sud `[V]`. Environ 13 unités (BossMod) ou 15 (CGW) de recul `[?]`.
- Comètes et Quasar abyssal : deux groupes, chacun près d'un des deux premiers cercles, puis dedans ; partage par deux, tank et mêlée près du boss, soigneur et distance au loin `[V]`. La paire proche du boss prend la place du deuxième cercle, l'autre celle du premier `[R]` (Game8). Un cercle reçu rend le partage mortel `[V]` (CGW, Game8). Nord et sud, ou ouest et est, selon la stratégie `[V]` (Elemental Raid Macros, Icy Veins). CGW nomme le partage Méga Vent du néant ; Icy Veins, BossMod et la feuille Action disent Quasar abyssal.
- Éclat crépusculaire concentré : une bande par soigneur, à quatre. Triple éclat : un cône de 90° (CGW) sur un joueur de chaque rôle ; tanks au nord, soigneurs à l'est et à l'ouest, DPS au sud `[V]` (Icy Veins, Game8).
- Aérolithe flottant avec Assaut arctique : les deux murs visent la même moitié, un seul coin est libre ; deux partages à quatre, un groupe près du boss, l'autre au fond du coin `[V]`. Le groupe qui va au fond varie `[V]` (Elemental Raid Macros).
- Sphères avec partages : par deux ou par quatre à la première salve, l'autre à la quatrième `[V]`. Le partage à quatre y est Tornade du néant (Icy Veins, BossMod), que CGW nomme Méga Glace du néant. Les paires s'alignent, mêlée près du boss `[V]` (Icy Veins, Game8).
- Troisième partie : les comètes partent à côté des coins, on attend dans le coin `[V]` (CGW, Icy Veins) ; Game8 montre les deux tracés sans les attribuer à une partie `[?]` ; Étincelle persistante tombe après le partage `[V]` ; l'attaque crépusculaire est l'autre que la première fois `[R]` (CGW). Puis Taillade demi-lune obscure, Météore double, Météore du néant, sphères avec partages, Taillade demi-lune, Geôle glaciale, une dernière ombre et sa Taillade `[V]`.
- Fin : deux Geôles glaciales `[V]`, un Météore du néant `[V]` (CGW, BossMod), puis un Croc obscur long qui tue tout le groupe, à 11 minutes `[V]` (CGW, Icy Veins).
- Schémas : relevés à l'œil sur ceux de Game8 et ramenés à l'échelle de l'arène `[R]` ; le centre des rochers est estimé à 11 unités du milieu dans chaque direction `[?]`.
