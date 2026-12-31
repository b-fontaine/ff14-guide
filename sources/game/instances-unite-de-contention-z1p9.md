# Sources — fiche d'instance : Unité de contention Z1P9 (Zurvan)

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

L'Unité de contention Z1P9 (*Containment Bay Z1T9*) est le défi contre Zurvan, sorti au patch 3.5 (Heavensward), en version normale et extrême. C'est le troisième et dernier défi d'une série de quêtes facultative. Une version irréelle a existé aux patchs 6.4 et 6.5 (niveau 90) ; elle a été retirée au patch 6.5 et n'est pas traitée.

Le nom du boss n'est pas masqué : la description officielle des deux missions et la mission d'entraînement nomment Zurvan. SPOILER : cette même description officielle raconte la mort d'un personnage ; rien n'en est repris dans la fiche ni dans la note.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes des mises à jour 2.1 à 7.58 (les 136 pages liées par le journal) | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ ; la 3.5 : `…/topics/detail/90b258adbe7c1ef535530f57905a50ded89b58e5` ; la 6.4 : `…/a25b89e87ce747f28fc45353fcb26b8e56333a86` ; la 6.5 : `…/90af3dab13baa2713fc9f0ae37e658422e0d2bf6` | 2026-12-31 | 2.1 à 7.58 | Recherche automatique de « Z1P9 » dans chaque page, puis lecture des passages trouvés |
| XIVAPI v2 (ContentFinderCondition et Transient, Quest, Action, Status, BNpcName, InstanceContentTextData, DawnContent, ParamGrow, Map ; en, fr) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/a2fg/00` | 2026-12-31 | 7.58 | Noms officiels, forme des attaques, carte |
| CGW — Containment Bay Z1T9 | https://ffxiv.consolegameswiki.com/wiki/Containment_Bay_Z1T9 (`action=raw`) | 2026-12-31 | non daté (combat de 3.5) | Normal, déroulé complet |
| CGW — Containment Bay Z1T9 (Extreme) | https://ffxiv.consolegameswiki.com/wiki/Containment_Bay_Z1T9_(Extreme) (`action=raw`, et ses deux images de schémas) | 2026-12-31 | non daté (combat de 3.5) | Extrême, déroulé complet, dispositions des zones |
| CGW — The Last Pillar to Fall ; A Demonic Duplicate | https://ffxiv.consolegameswiki.com/wiki/The_Last_Pillar_to_Fall , `…/A_Demonic_Duplicate` (`action=raw`) | 2026-12-31 | 3.5 (infobox) | Quêtes de déblocage |
| Gamer Escape — Containment Bay Z1T9 | https://ffxiv.gamerescape.com/wiki/Containment_Bay_Z1T9 , lu dans la Wayback Machine (`web.archive.org/web/2023id_/…`) | 2026-12-31 | non daté (combat de 3.5) | Normal ; texte très proche de CGW, compté avec lui comme **une seule** source |
| TheGamer — How To Beat Zurvan In Containment Bay Z1T9 | https://www.thegamer.com/final-fantasy-14-xiv-containment-bay-z1t9-zurvan-trial-guide-walkthrough/ (page non lisible directement ; texte lu sur une recopie, https://jovixie.pages.dev/posts/how-to-beat-zurvan-in-containment-bay-z1t9-in-final-fantasy-xiv ) | 2026-12-31 | non daté | Normal ; l'attribution à TheGamer repose sur le titre identique |
| Game Ranbu (japonais) — 鬼神ズルワーン討滅戦 (normal) | https://gameranbu.jp/ff14/7e995f7adad8da274ab5 | 2026-12-31 | 2020-09-16 | Normal, indépendant des précédents |
| Game Ranbu (japonais) — 極鬼神ズルワーン討滅戦 (extrême) | https://gameranbu.jp/ff14/e8463bb2c8c46d2d3a93 | 2026-12-31 | date non relevée | Extrême |
| Raven's Reminders — Containment Bay Z1T9 | https://ravensreminders.com/tldrguide/containment-bay-z1t9/ | 2026-12-31 | non daté | Normal, aide-mémoire très court |
| Next Stage (français) — Guide Zurvan extrême | https://www.next-stage.fr/2017/01/ffxiv-guide-zurvan-extreme.html | 2026-12-31 | 2017-01 (3.5) | Extrême, en français, avec schémas |
| Guide Strats — Zurvan EX Unlock & Trial Guide | https://guidestrats.com/ffxiv-containment-bay-z1t9-extreme/ , lu dans la Wayback Machine (`web.archive.org/web/2020id_/…`) | 2026-12-31 | postérieur à 6.0 (parle du niveau 90) | Extrême et déblocage |
| Game8 (japonais) — 幻・極ズルワーン討滅戦 (irréel) | https://game8.jp/ff14/528616 | 2026-12-31 | 2025-11-21 | Version irréelle, reprise de l'extrême ; sert à recouper la mécanique et les places, pas les dégâts |
| LoLTank — Zurvan (Unreal) Fight Guide | https://loltank.com/2023/05/24/ffxiv-containment-bay-z1t9-zurvan--unreal--fight-guide | 2026-12-31 | 2023-05-24 | Écrit d'après l'extrême ; confond des noms d'ennemis, appui secondaire seulement |

Lu mais non retenu : Eorzean Tavern (https://eorzeantavern.com/containment-bay-z1t9/, « Current for Patch 7.58 ») paraphrase CGW ; fil de forum Allakhazam (avis de joueurs de 2017, pas un guide). Illisibles : Final Fantasy Insider et Thonky (pages introuvables), Digital Phablet (page vide), php.cn (page vide). Non regardées : les vidéos liées par les wikis.

## contention-noms

Noms officiels lus dans XIVAPI v2 `[O]`.

Missions `[O]` (ContentFinderCondition) :

- 223 « Unité de contention Z1P9 » (*Containment Bay Z1T9*) : niveau 60, niveau d'objet moyen 235, 8 joueurs, 60 minutes ; territoire 637, `a2fg`. Dans la « Mission aléatoire : défis » (aussi notes 3.5).
- 224 « Unité de contention Z1P9 (extrême) » (*Containment Bay Z1T9 (Extreme)*) : niveau 60, niveau d'objet moyen 250, 8 joueurs ; territoire 638, même carte.
- La version normale ne porte aucun suffixe : clé `normal`.
- Plafond d'équipement : `ItemLevelSync` vaut 0 pour les deux missions ; la synchronisation au niveau 60 impose alors 270 (ParamGrow 60).
- Renforts : la feuille DawnContent, qui liste les missions jouables avec des Renforts, ne contient aucune Unité de contention `[O]`.
- Carte : `a2fg/00` pour les deux, SizeFactor 400. L'arène y est un disque centré à 50 % et 50 %, de rayon 4,4 % de l'image environ (mesuré sur l'image `[?]`), soit 22 à 23 unités du jeu.

Quêtes `[O]` (Quest) :

- 67205 « Les yeux rivés au ciel » (*Heavensward*), dernière quête de l'épopée 3.0.
- 67650 « Les Dieux d'autrefois » (*Gods of Eld*), prérequis 67205 : début de la série.
- 67766 « Pour qui sonne le glas » (*When the Bough Wakes*), prérequis 67650 et 67699 « Entre Lumière et Ténèbres » (*As Goes Light, So Goes Darkness*) : premier défi de la série `[R]` (TheGamer, Guide Strats).
- 67824 « Un coup de poker dangereux », prérequis 67766.
- 67868 « L'équilibre de la terreur » (*Balance unto All*), prérequis 67824 : deuxième défi `[R]` (TheGamer, Guide Strats).
- 67930 « Le crépuscule des héros » (*The Last Pillar to Fall*), niveau 60, Refuge des roches, donnée par Unukalhai, prérequis 67868. Débloque la mission 223 `[V]` (notes 3.5, CGW).
- 67931 « Programme de l'extrême » (*A Demonic Duplicate*), niveau 60, Refuge des roches, donnée par Unukalhai, prérequis 67930. Débloque la mission 224 `[O]` (`InstanceContentUnlock`, notes 3.5).

Il faut donc bien avoir fini les deux défis précédents de la série : la chaîne de prérequis passe par leurs deux quêtes.

Ennemis `[O]` (BNpcName) :

| Anglais | Français | Ligne |
|---|---|---|
| Zurvan | Zurvan | 5567 |
| execrated will | volonté honnie | 5569 |
| execrated wit | malice honnie | 5570 |
| execrated wile | ruse honnie | 5571 |
| execrated thew | muscle honni | 5572 |

Actions `[O]`. Deux séries : 7246-7283 et 7710-7776. Le nom de mise en scène qui accompagne l'attaque ultime dit laquelle est laquelle : 7262 porte la mention japonaise « extrême », 7726 la mention « normal ». Rayons en unités du jeu ; la forme se déduit de `CastType`, dont le sens n'est documenté par aucune source lue `[?]`.

| Anglais | Français | Normal | Extrême | Lu dans les données |
|---|---|---|---|---|
| Metal Cutter | Métaillade | 7738 | 7280 | cône de portée 30, sans incantation |
| Flare Star | Astre flamboyant | 7710, 7711 | 7246, 7247 | 3 s, cercles de rayon 6 |
| the Purge | Purge | 7712 | 7248 | tout le terrain |
| Soar | Ascension | 7689 (rattachement `[?]`) | 7689 (idem) | 5 s |
| Twin Spirit | Double spirituel | 7714, 7715 | 7250, 7251 | ligne large de 10 ; 5 s puis 1 s en extrême, 4 s en normal |
| Flaming Halberd | Hallebarde de flammes | 7716 | 7252 | cercle de rayon 12 ; 7768 et 7769 (10 s) : version finale `[?]` |
| Demonic Dive | Plongeon du démon | 7717 | 7253 | cercle de rayon 7 |
| Cool Flame | Flamme froide | 7718 | 7254 | cercle de rayon 8 |
| Wave Cannon | Canon plasma | 7740, 7741 | 7282, 7283 | 5 s, ligne de 50 sur 10 |
| the Demon's Claw | Griffe du démon | 7739 | 7281 | 3 s |
| Ice and Fire | Glace et feu | 7720 | 7256 | la glace sous Zurvan |
| Biting Halberd | Hallebarde mordante | 7721 | 7257 | 5 s, cône de portée 50 |
| Southern Cross | Croix du sud | 7724, 7725 | 7260, 7261 | 3 s, puis cercles de rayon 6 après 3 s (normal) ou 3,5 s (extrême) |
| Ciclicle | Cyclictite | 7723 | 7259 | 5 s, rayon 20 |
| Tail End | Pointe de queue | 7722 | 7258 | 5 s, cercle de rayon 15 |
| Hard Thrust | Transpercement violent | 7729 | 7265 | cible unique |
| Berserk | Furie | 7730 | 7266 | |
| Meracydian Meteor | Météore méracydien | 7731 | 7267 | 20 s, tout le terrain |
| Comet | Comète | 7732 | 7268 | 2 s, cercle de rayon 4 |
| Meracydian Fear | Peur méracydienne | 7734 | 7270 | 5 s, tout le terrain |
| Ahura Mazda | Ahura Mazda | 7728 | 7264 | tout le terrain |
| Infinite Fire / Infinite Ice | Feu infini / Glace infinie | 7770, 7771 | 7271, 7272 | |
| Broken Seal | Marque brisée | 7776 | 7623 (rattachement `[?]`) | 3 s |
| Southern Star / Northern Star | Étoile du sud / Étoile du nord | 7772-7775 | 7273-7276 | rayon 2 si la zone est tenue, tout le terrain sinon `[?]` |
| Tyrfing | Tyrfing | 7735, 7736 | 7277, 7278 | 3 s |
| Fire III | Méga Feu | 7737 | 7279 | cercle de rayon 5 |

La série du normal contient aussi la Griffe du démon, la Flamme froide et la Peur méracydienne, qu'aucun guide du normal ne décrit : la fiche les omet en normal.

Effets `[O]` (Status) : Feu infini (1143, « la marque du feu a été apposée sur le corps ») ; Glace infinie (1144) ; Agonie infinie (*Infinite Anguish*, 1159 et 1162 : dégâts périodiques et dégâts reçus augmentés) ; Saignement (*Bleeding*) ; Vulnérabilité augmentée (*Vulnerability Up*) ; Hystérie (*Hysteria*) ; Plombé (*Leaden*) ; Gelure (*Frostbite*).

Jauge pendant l'arrivée des ennemis : « Transcendance » (InstanceContentTextData 14327) `[O]`.

Notes officielles `[O]` :

- 3.5 : ajout des deux versions, conditions d'accès ci-dessus ; l'extrême n'est alors accessible que par l'outil de raid.
- 4.36, 5.55 et 6.0 : l'extrême cité dans des listes (hauts faits, butin, coffres d'arme), rien sur le combat.
- 6.4 : ajout de l'irréel. 6.5 : retrait de l'irréel ; correction, en normal et en extrême, d'un cas où un joueur « ne tombe pas » avec la plateforme sur laquelle il se trouve. C'est le seul changement du combat annoncé, et il confirme la règle : on tombe avec le sol.
- Aucune refonte n'est annoncée ; le territoire `a2fg` ne porte pas le suffixe `_re` des combats refaits.

## contention-normal

Mission 223, niveau 60, niveau d'objet 235, 8 joueurs `[O]`. « CGW » vaut ici pour CGW et Gamer Escape, aux textes presque identiques. Les groupes actuels sautent souvent des mécaniques, faute de temps pour les voir `[R]` (TheGamer).

- Sol qui tombe : quatre quarts, l'est d'abord, puis dans le sens inverse des aiguilles d'une montre (nord, ouest) ; qui reste sur un quart qui tombe meurt `[V]` (CGW, Game Ranbu, TheGamer ; notes 6.5 pour la chute). Au dernier quart, tout le monde tombe dans l'arène du bas, c'est normal `[V]` (CGW, Game Ranbu). Durée : 50 s environ `[R]` (Gamer Escape). Une marque au sol annonce la chute ; le tank commence au nord, puis passe à l'ouest et au sud `[R]` (Game Ranbu) ; Raven's Reminders le met d'emblée à gauche.
- Métaillade : devant Zurvan ; le tank le tourne à l'opposé du groupe `[V]` (CGW, TheGamer, Game Ranbu). Une fois sur le dernier quart, plus besoin de se séparer `[R]` (CGW).
- Astre flamboyant : cercles au sol sous des joueurs au hasard `[V]` (CGW, TheGamer, Game Ranbu : quatre). Les regrouper pour garder de la place `[R]` (Gamer Escape).
- Purge : dégâts sur tout le groupe à la chute `[R]` (TheGamer ; donnée du jeu : tout le terrain).
- Bord de l'arène du bas dangereux `[R]` (TheGamer ; mortel en extrême, plusieurs sources).
- Ascension : deux lignes au sol depuis Zurvan, qui sort de l'arène, puis ses copies traversent toute l'arène, en croix `[V]` (CGW ; Game Ranbu ; TheGamer : deux copies). Les lignes de départ annoncent celles de la traversée `[R]` (Gamer Escape).
- Hallebarde de flammes : deux joueurs marqués d'un grand cercle qui les suit ; s'écarter l'un de l'autre et des autres ; il reste une flaque de feu `[V]` (CGW, Game Ranbu ; TheGamer pour les deux joueurs).
- Plongeon du démon : aussitôt après, marque de regroupement sur un joueur, tous ensemble `[V]` (CGW : un soigneur ; Game Ranbu : au centre ; TheGamer).
- Canon plasma : Zurvan se tourne vers un joueur au hasard et tire en ligne, sans marque au sol ; sortir de la ligne, passer sur son côté ou derrière lui `[V]` (CGW, Game Ranbu, Raven's Reminders, TheGamer).
- Glace sous Zurvan : elle blesse et ralentit qui marche dedans, à peu près de la taille de sa cible au sol `[R]` (CGW, TheGamer).
- Hallebarde mordante : presque toute l'arène, 270° ; se mettre juste derrière lui `[V]` (CGW, TheGamer, Game Ranbu).
- Croix du sud : cercles sur plusieurs joueurs `[V]` (CGW, TheGamer, Game Ranbu), à regrouper pour garder de la place `[R]` (CGW).
- Cyclictite : anneau, rester près de lui `[V]` (CGW, TheGamer, Game Ranbu) ; Pointe de queue : grand cercle autour de lui, aller au bord `[V]` (CGW, TheGamer ; Game Ranbu l'écrit centrée sur le joueur, sans doute une coquille). Ordre Croix du sud, Cyclictite, Pointe de queue `[R]` (CGW ; Game Ranbu les cite dans cet ordre, sans dire qu'elles se suivent).
- Ennemis, trois vagues `[V]` (CGW, TheGamer, Raven's Reminders). Première : trois muscles honnis au nord ; deuxième : muscles et volontés ; troisième : deux volontés et une malice `[R]` (CGW). La malice d'abord `[V]` (CGW, Raven's Reminders) : son incantation remplit la jauge et fait très mal `[R]` (Gamer Escape).
- Ahura Mazda : dès le dernier ennemi mort, dégâts sur tout le groupe ; soigner avant `[V]` (Game Ranbu, TheGamer).
- Dernière partie : mêmes attaques, plus deux `[V]` (CGW, TheGamer).
  - Tyrfing : série de coups sur le tank `[V]` (CGW, TheGamer, Game Ranbu, Raven's Reminders). Cinq coups, puis un de plus à chaque fois `[R]` (CGW). Il finit par Méga Feu, petite zone autour du tank `[V]` (TheGamer ; rayon 5 dans les données). Game Ranbu le dit à cible unique `[?]`.
  - Marque brisée : chacun reçoit Feu infini ou Glace infinie ; des zones de feu et de glace apparaissent, chacune doit être tenue par au moins un joueur de la même marque `[V]` (CGW, TheGamer, Game Ranbu, Raven's Reminders). Zone vide : tout le groupe subit plus de dégâts `[V]` (CGW, TheGamer) ; mauvaise couleur : de même `[R]` (CGW). Feu : jusqu'à quatre joueurs, glace : les autres `[R]` (CGW). Nombre : trois, en triangle (CGW) ; trois ou quatre (Game Ranbu) `[?]`. Couleur de la glace : blanche (CGW) ou bleue (Game Ranbu) `[?]`.
- Aucun guide du normal ne parle de liens entre joueurs : non repris.

## contention-extreme

Mission 224, niveau 60, niveau d'objet 250, 8 joueurs `[O]`. Le combat irréel (Game8, LoLTank) reprenait celui de l'extrême : CGW affiche le même texte pour les deux `[R]`. Il sert ici de recoupement pour la mécanique.

- Quête : montrer un objet donné par Unukalhai au terminal d'Azys Lla ; réussir le défi n'est pas nécessaire pour finir la quête `[R]` (CGW, qui conseille un groupe sans restriction). Sans synchronisation, un joueur de niveau 90 ou plus le finit seul `[R]` (Guide Strats).
- Sol qui tombe : est, nord, ouest ; tout le monde finit au sud `[V]` (CGW, Next Stage, Guide Strats, Game Ranbu, Game8). Le tank principal commence au nord `[V]` (Next Stage, Game8, Game Ranbu), le reste du groupe au sud `[V]` (Guide Strats, CGW). Le quart s'illumine avant de tomber `[R]` (CGW). Astre flamboyant deux fois, cercles à regrouper `[V]` (CGW, Next Stage, Guide Strats). Sur le dernier quart, plus de Métaillade `[V]` (Next Stage, LoLTank).
- Purge : dégâts sur tous, sans moyen de l'éviter `[V]` (CGW, Guide Strats, Game Ranbu).
- Bord de l'arène du bas : 9999 points de dégâts `[V]` (CGW, Next Stage, Guide Strats).
- Canon plasma (marque bleue) : une ligne sur un joueur, avec Saignement de 20 s ; il va seul sur le côté de Zurvan `[V]` (CGW, Guide Strats, Next Stage, Game8, LoLTank).
- Seuils : l'Ascension commence vers 90 % (CGW), 89 % (LoLTank) ou 80 % (Guide Strats) `[?]`. Un groupe qui passe vite sous 75 % environ la saute `[V]` (CGW, Next Stage : 74 %, Guide Strats : 75 %, LoLTank : 74 %).
- Ascension : trois lignes au sol, puis trois copies qui traversent l'arène ; deux dispositions `[V]` (CGW, Guide Strats, Next Stage, Game8, LoLTank).
  - Trois branches égales : six parts sûres égales au bord, une par tank et DPS `[V]` (CGW, Guide Strats, LoLTank).
  - Lignes resserrées autour d'un même axe : deux moitiés sûres, trois tanks ou DPS dans chacune `[V]` (CGW, Guide Strats). L'axe varie : est-ouest sur l'image de CGW, à peu près nord-sud sur celle de Game8.
- Hallebarde de flammes : grands cercles sur les six joueurs qui ne sont pas soigneurs ; ne pas en prendre deux `[V]` (CGW, Next Stage, Guide Strats, Game Ranbu). Les soigneurs en partagent un avec quelqu'un, faute de place `[V]` (CGW, LoLTank) ; Game8 empile plutôt les deux tanks et laisse une part aux soigneurs, méthode de l'irréel. Il reste des flaques au sol `[V]` (CGW, Game8).
- Plongeon du démon et Flamme froide : un soigneur marqué pour le regroupement, au centre avec tous ; l'autre marqué seul, à l'écart `[V]` (CGW, Next Stage, Game Ranbu, Game8, LoLTank).
- Griffe du démon : le tank principal est projeté sur une demi-arène environ et étourdi `[V]` (CGW, Game Ranbu, Game8, Next Stage). Il passe du côté du groupe, collé à Zurvan, pour être projeté derrière les autres sans toucher le bord `[V]` (Game Ranbu, Next Stage, Game8, LoLTank). Canon plasma suit, en ligne à partager : l'autre tank en tête, car le premier de la ligne prend le plus ; les autres au milieu `[V]` (CGW, Game Ranbu, Game8, Next Stage, LoLTank). Autre méthode : le tank prend tout seul avec une invulnérabilité, les autres hors de la ligne `[V]` (Next Stage, Game8, LoLTank). Amener d'abord Zurvan un peu au nord `[R]` (Game8) ; s'il est en plein centre, se tenir sous lui `[R]` (CGW).
- Glace, à partir de 75 % environ : Zurvan reste au centre sur une plaque de glace, à ne pas traverser `[V]` (CGW, Guide Strats, Game Ranbu, Game8).
- Hallebarde mordante : 270°, vers un joueur au hasard (Game8 : les sept autres que le tank principal ; CGW : sans doute un DPS ou un soigneur) ; aller derrière lui en contournant la glace `[V]` (CGW, Game Ranbu, Game8, Guide Strats, LoLTank).
- Croix du sud : attendre derrière lui la fin de l'incantation, puis bouger tous ensemble d'un quart de tour dans le sens des aiguilles d'une montre `[V]` (CGW, Game8 ; Next Stage : de face à gauche de l'arène). Le tank principal part de l'autre côté, à cause de la Métaillade qui suit `[V]` (Next Stage, Game8, Guide Strats).
- Puis une attaque au hasard parmi trois : Hallebarde mordante (derrière), Pointe de queue (au bord), Cyclictite (près de lui) `[V]` (CGW, Next Stage, Guide Strats, Game Ranbu, Game8). La Cyclictite est sûre juste à l'extérieur de la glace `[R]` (Guide Strats). La Pointe de queue repousse `[V]` (Next Stage, Guide Strats, LoLTank). Rayon intérieur de la Cyclictite : non sourcé, estimé sur l'image de Game8 `[?]`.
- Ennemis : Zurvan part vers 60 % (CGW) ou 50 % (Guide Strats) `[?]`. Trois vagues ; une jauge monte, tous doivent être morts avant 100, sinon Ahura Mazda tue `[V]` (Game Ranbu, Guide Strats, LoLTank).
  - Première, au nord (Game8) : une volonté et quatre muscles (Game8, Guide Strats, LoLTank) ou trois (CGW) `[?]`. Un tank prend tout, attaques de zone `[V]` (CGW, Game8).
  - Deuxième : deux volontés à l'ouest, une malice à l'est, une ruse au sud `[V]` (Game8, LoLTank).
  - Troisième : ruse au nord, trois muscles à l'est, volonté au sud, malice à l'ouest `[V]` (Game8 ; LoLTank, qui confond deux noms).
  - Malice : Météore méracydien, 20 s d'incantation `[O]`, défaite si elle finit ; la tuer en premier `[V]` (CGW, Next Stage, Guide Strats, Game Ranbu, Game8). Elle ne bouge pas, a les ailes bleues `[R]` (Next Stage).
  - Tant que la malice vit, des cercles (Comète) tombent au sol `[V]` (CGW, LoLTank).
  - Ruse : Peur méracydienne, ne pas la regarder, sinon Hystérie de 10 s `[V]` (CGW, Next Stage, Guide Strats, Game8).
  - Volonté : se renforce avec le temps `[V]` (CGW, Guide Strats, Game Ranbu, Game8). Une par tank `[V]` (CGW, Game8).
  - Ordre après la malice `[?]` : la ruse puis les volontés (CGW) ; les volontés puis la ruse (Game8, LoLTank).
- Ahura Mazda : dès le dernier ennemi mort, dégâts sur tout le groupe `[V]` (CGW, Next Stage, Game Ranbu, Guide Strats). On est immobilisé pendant l'attaque : poser ses protections avant `[V]` (Guide Strats, LoLTank).
- Marques et liens : quatre joueurs reçoivent Feu infini, quatre Glace infinie ; chacun est lié à un joueur de même marque ; trop loin, le lien devient violet et les deux subissent l'Agonie infinie `[V]` (CGW, Next Stage, Guide Strats, Game Ranbu, Game8). Le joueur lié au tank reste près de Zurvan `[V]` (CGW, Next Stage). Au même moment, Canon plasma sur un joueur `[V]` (CGW, Next Stage, Game8).
- Tyrfing : cinq coups puis Méga Feu (CGW : en zone ; Guide Strats : cible unique) ou six puis un septième en zone (Game Ranbu) `[?]` ; un coup de plus à chaque fois `[V]` (CGW, Game8). Grosse protection `[V]` (tous).
- Croix du sud ensuite : comme avant, mais il n'y a plus de glace, on peut passer sous lui `[V]` (CGW, Game8, Guide Strats).
- Marque brisée : quatre zones de feu, quatre de glace, un joueur de la bonne marque dans chacune `[V]` (CGW, Next Stage, Guide Strats, Game Ranbu, Game8). Mauvaise couleur : très gros dégâts sur le joueur `[V]` (CGW, Game Ranbu). Zone vide : dégâts sur tous et Vulnérabilité augmentée `[V]` (CGW, Next Stage, Guide Strats). Qui a été ranimé a perdu sa marque `[V]` (CGW, Game Ranbu).
- Trois dispositions, et l'attaque qui suit chacune `[V]` (CGW, Next Stage, Guide Strats, Game8, LoLTank) : deux groupes de quatre à l'ouest et à l'est, puis Hallebarde mordante ; petit cercle autour de lui, puis Pointe de queue ; grand cercle au bord, puis Cyclictite. Places et couleurs : identiques sur les images de CGW et de Next Stage ; Game8 a les mêmes places, les mêmes couleurs pour les deux cercles, mais les couleurs inversées dans les deux croix `[?]`. La fiche suit CGW et Next Stage pour le schéma et dit de se fier aux couleurs vues. Pour le grand cercle : zones de son côté si la couleur convient, sinon au nord ou au sud `[R]` (LoLTank).
- Boucle : toutes les deux Marques brisées, l'enchaînement Ascension, Plongeon, Griffe revient `[V]` (CGW, Next Stage). Limite de temps : longue incantation de Hallebarde de flammes, défaite, après la cinquième Marque brisée (CGW), vers 11 minutes (Game Ranbu, LoLTank) `[V]` (aussi Next Stage).
- Transcendance de tank pour l'Ascension de la fin `[R]` (Next Stage).
