# Instance : Alexander - Le Bras du Père — sources

Compilation pour la fiche `tools/instances/alexander-bras-du-pere.yaml`. Lecture du 2026-12-31. Étiquettes : voir `.kb/CONVENTIONS.md`.

## bras-du-pere-sources

| Source | URL | Lu le | Date ou patch de la page | Ce qu'elle apporte |
|---|---|---|---|---|
| XIVAPI v2 (données du jeu, `language=fr` et `en`) | https://v2.xivapi.com/api | 2026-12-31 | 7.58 | Missions, quêtes, noms, statuts, carte, objectifs |
| Lodestone — fiches officielles des deux missions | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/16d0ba16753/ et …/aa5e1798294/ | 2026-12-31 | non datées | Noms français |
| Notes officielles 3.01 | https://na.finalfantasyxiv.com/lodestone/topics/detail/8d6ead756d63c285557418873e6e275711ca88e8 | 2026-12-31 | 3.01 (2015) | Arrivée du normal, quête de départ |
| Notes officielles 3.05 | https://na.finalfantasyxiv.com/lodestone/topics/detail/44dbad853713a8b307cc4745b8d28688cb23af11 | 2026-12-31 | 3.05 (2015) | Arrivée du sadique, conditions, deux corrections du normal |
| Notes officielles 3.57 | https://na.finalfantasyxiv.com/lodestone/topics/detail/7ee22ba181fbc53f3579bb5d97e21a459f2ab5b3 | 2026-12-31 | 3.57 (2017) | Écho du sadique |
| CGW — The Arm of the Father | https://ffxiv.consolegameswiki.com/wiki/Alexander_-_The_Arm_of_the_Father (`action=raw`) | 2026-12-31 | combat de 3.01, stratégie non datée | Normal complet |
| CGW — The Arm of the Father (Savage) | https://ffxiv.consolegameswiki.com/wiki/Alexander_-_The_Arm_of_the_Father_(Savage) (`action=raw`) | 2026-12-31 | combat de 3.05 ; cite des actions actuelles (Arm's Length) | Sadique complet, rotation |
| CGW — Alexander: Gordias, et sa page Savage ; Gear Lubricant, Piston Lubricant | https://ffxiv.consolegameswiki.com/wiki/Alexander:_Gordias | 2026-12-31 | non datées | Déblocage, coordonnées |
| Game8 (japonais) — 起動編3層(ノーマル) | https://game8.jp/ff14/308408 | 2026-12-31 | mis à jour le 2025-11-20 | Normal, attaques par forme |
| FF14予習室 (japonais) — 起動編3 | https://ru-eka.com/archives/7726 | 2026-12-31 | 2021-03-31 | Normal, conseils aux débutants, chemin |
| shunpon.com (japonais) — 起動編ノーマル1層から4層 | https://www.shunpon.com/entry/アレキサンダー起動編FF14 | 2026-12-31 | 2017-05-05 | Normal, notes d'un joueur DPS |
| nyacchi.com (japonais) — 起動編3 | https://www.nyacchi.com/arm-of-father/ | 2026-12-31 | 2023-05-16, revu le 2026-12-25 | Normal, passage en solo sans restriction |
| Raven's Reminders — A3 | https://ravensreminders.com/tldrguide/alexander-the-arm-of-the-father/ | 2026-12-31 | non datée | Aide-mémoire du normal ; renvoie à CGW pour le détail |
| FFXIV Guild — Alexander (Normal) | https://ffxivguild.com/ffxiv-alexander-normal-quick-strategy-guide/ | 2026-12-31 | 2015-07-08 (3.01) | Normal, notes courtes |
| Tiercel Noire (blog Lodestone) — Condensed Raid Guides V | https://na.finalfantasyxiv.com/lodestone/character/1039312/blog/3939753/ | 2026-12-31 | non relevée | Aide-mémoire ; la difficulté n'est pas précisée |
| 雨の音が好き (japonais) — 零式:起動編3層 | https://amaotob.hatenablog.com/entry/2015/08/30/202232 | 2026-12-31 | 2015-08-30 (3.05) | Sadique, formes de main en détail ; inachevé pour la fin |
| Segudia Orlha (blog Lodestone, japonais) — 零式3層 | https://na.finalfantasyxiv.com/lodestone/character/1569100/blog/2410651/ | 2026-12-31 | 2015 (3.05) | Sadique, toutes les phases |
| Oyoyo Thirtyone (blog Lodestone, japonais) — 零式3層 | https://jp.finalfantasyxiv.com/lodestone/character/4936570/blog/2409729 | 2026-12-31 | 2015 (3.05) | Sadique, limite de temps |
| XIV JP Raids — A3S | https://xivjpraids.com/3.0_heavensward/savage_raids/a3s/ | 2026-12-31 | non datée | Sadique, macro de placement des groupes japonais |

Non lues : Gamer Escape, Final Fantasy Wiki (Fandom), GameRevolution et MMOGAH refusent la lecture automatique (403) ; dopr.net ne répond plus. FFXIV Info et Eorzean Tavern (page de la série) ne décrivent aucune mécanique du combat.

### Refonte

Aucune refonte trouvée `[?]` (absence de preuve : toutes les notes de patch n'ont pas été relues). Les notes 3.05 corrigent deux défauts du normal : l'effet de Drainage mal affiché après un K.-O., et des zones sans dégâts dans certains cas `[O]`. Les notes 3.57 donnent au sadique un Écho de 15 % (PV, dégâts, soins) `[O]` ; CGW indique aujourd'hui 20 % `[R]`.

## bras-du-pere-noms

Missions `[O]` (ContentFinderCondition) :

- 114 « Alexander - Le Bras du Père » : niveau 60, IL 170, 8 joueurs, `ItemLevelSync` 0.
- 118 « Alexander - Le Bras du Père (sadique) » : niveau 60, IL 200, 8 joueurs, `ItemLevelSync` 0.
- Pas de plafond d'équipement propre : le plafond est celui du niveau 60.

Objectifs `[O]` (InstanceContentTextData 9400, 9401) : « Franchir le Stratègéion » (*Clear the Strategeion*), « Atteindre le grand condenseur GC-9 » (*Arrive at Condensate Demineralizer #9*). Le troisième, chez CGW : « Defeat the living liquid » `[R]`. Le jeu ne masque pas le nom.

Noms `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Living Liquid | liquide vivant | BNpcName 3765 |
| Liquid Limb | membre liquide | BNpcName 3766 |
| Liquid Rage | furie liquide | BNpcName 3767 |
| Piston Lubricant | lubrifiant de piston | BNpcName 3769 |
| Gear Lubricant | lubrifiant d'engrenage | BNpcName 3770 |
| Embolus | caillot | BNpcName 3771 |
| Fluid Swing | Coup fluide | Action 3827, 4846 |
| Splash | Éclaboussement | Action 3828, 4847 |
| Protean Wave | Vague inconstante | Action 3829, 4848 |
| Sluice | Éclusage | Action 3833, 4850 |
| Cascade | Cascade | Action 3838, 4855 |
| Digititis | Phalangette | Action 3840, 4857 |
| Ferrofluid | Ferrofluide | Action 3841, 4858 |
| Liquid Gaol | Geôle liquide | Action 3842, 3866 |
| Fluid Strike | Frappe fluide | Action 3845, 4861 |
| Wash Away | Lessivage | Action 3847, 4863 |
| Equal Concentration | Nivellement aqueux | Action 3849, 4865 |
| Hand of Pain | Main de douleur | Action 3850, 4866 |
| Hand of Prayer | Main de prière | Action 3851 |
| Hand of Parting | Main de séparation | Action 3852 |
| Severe Contamination | Contamination grave | Action 3857, 4869 |
| Drainage | Drainage | Action 3856, 4868 |
| Mucilage | Mucilage | Action 3873, 4878 |
| Anthropomorph | Anthropomorphie (« L'ennemi a pris la forme d'un humain. ») | Status 766 |
| Chiromorph | Chiromorphie (« L'ennemi a pris la forme d'une main. ») | Status 767 |
| Anemomorph | Hélicomorphie (« L'ennemi a pris la forme d'une trombe marine. ») | Status 768 |
| Atrophy | Épuisement (caractéristiques physiques réduites de 30 %) | Status 647 |
| Marked for Vulnerability Up | Cible : Vulnérabilité physique augmentée | Status 691 |
| Marked for Damage Down | Cible : Malus de dégâts | Status 692 |
| Marked for Healing Magic Down | Cible : Malus de soin | Status 693 |
| Hard Marked | Transmission de cible impossible | Status 694 |
| Positive Charge, Negative Charge | Charge positive, Charge négative | Status 698, 699 |
| Throttle | Suffocation (« Rend inconscient lorsque la durée de l'effet s'est écoulée. ») | Status 700, 938 |
| Blunt Resistance Down | Résistance au contondant réduite | Status 573, 821 |
| Dropsy | Œdème | Status 272 |
| Paralysis, Stun, Heavy | Paralysie, Étourdissement, Pesanteur | Status 17, 2, 14 |
| Damage Up | Bonus de dégâts | Status 61 |
| Arm's Length, Surecast, Provoke, Esuna, Leg Graze | Portée de bras, Stoïcisme, Provocation, Guérison, Écorche-jambe | Action 7548, 7559, 7533, 7568, 7554 |

Les deux séries d'actions (3827 à 3873, 4846 à 4878) portent les mêmes noms : laquelle est celle du normal ne change rien à la fiche.

Quêtes `[O]` :

- 67628 « Le dernier élément » (*Tinker, Seeker, Soldier, Spy*, en japonais 機械仕掛けの理想郷), niveau 60, Arrière-pays dravanien, donnée par Biggs, prérequis 67627 « Une forteresse mobile » (*Steel and Steam*). `ouvre_mission` est vide dans les données : le lien avec la mission vient de CGW (`req-quest`) et de FF14予習室 (« 開放クエスト […] 機械仕掛けの理想郷 », Biggs, X:21.7 Y:18.8) `[V]`.
- 67644 « La ballade du géant mécanique » (*A Song of Steam and Steel*), Mor Dhona, prérequis 67630 « Le trésor de Roundrox » (*Enigma*), dernière quête de la suite du normal ; les données disent qu'elle ouvre le premier combat sadique (Le Poing du Père). Aucune quête propre au Bras du Père sadique : pas d'entrée au catalogue.

Ordre des combats normaux : la suite commence par 67626 « Un danger mécanique » (*Disarmed*) `[O]` ; le deuxième combat est Le Poignet du Père (mission 113, *The Cuff of the Father*) `[R]` (CGW). CGW (*Alexander: Gordias*) : « To unlock each floor after the first, continue the quest line and complete the previous floor », auprès de Biggs `[R]`.

Ordre des combats sadiques : CGW donne la même quête pour les quatre combats `[R]`. Les notes 3.05 disent que la progression est enregistrée à mesure qu'on avance dans chaque zone `[O]`, ce qui laisse entendre un ordre. Les données (`UnlockCriteria`) sont vides. Savoir s'il faut encore vaincre les deux premiers combats sadiques reste donc `[?]`.

Carte `[O]` : `d2a3/00`, « Le Bras du Père », SizeFactor 200, la même pour les deux missions. Le condenseur est la salle ronde au nord-est, étiquetée « Condensate Demineralizer 9 » sur l'image ; CGW situe les deux lubrifiants à X:12.3 Y:9.8, soit 55.1 %, 42.9 % : dans cette salle `[R]`. Centre mesuré sur l'image : 55.7 %, 43.8 %. L'image montre un disque central (rayon 2 %) et une couronne : lire la couronne comme le bord électrifié est une déduction `[?]`.

## bras-du-pere-normal

Chemin jusqu'au boss :

- Un seul chemin, mais sur plusieurs hauteurs : la carte est difficile à lire `[V]` (FF14予習室 : « 道中は一本道ですが、高低差があって » ; nyacchi : on s'y perd facilement, des ennemis dans les couloirs, à tuer groupés). Les scorpions lancent une attaque de zone : ne pas rester serrés `[R]` (shunpon).

Déroulement :

- Le boss prend trois formes : humaine, main, tornade ; puis une dernière forme humaine `[V]` (CGW, Game8, FFXIV Guild, shunpon). CGW : les trois formes passent deux fois avant la dernière `[R]`. Le passage dépend de sa vie `[V]` (CGW : la dernière vers 35 %, « possibly » ; nyacchi : formes selon les PV ; shunpon : main à 80 %). Seuils exacts `[?]`.
- Bord de l'arène électrifié : étourdit, blesse, paralyse ; garder le boss au centre `[V]` (CGW ; FF14予習室 : un malus quand on est projeté sur le bord électrifié ; Game8 : « 外周のダメージエリア »).

Forme humaine :

- Fluid Swing : cône devant le boss sur le tank principal, sans incantation ; boss dos au groupe `[V]` (CGW, Game8, FF14予習室, shunpon).
- Protean Wave : cônes dans plusieurs directions, dégâts et repoussement ; se décaler hors des zones `[V]` pour les cônes (CGW, Game8), `[R]` pour le repoussement (CGW).
- Sluice : quatre joueurs marqués, à écarter des autres ; puis des cercles au sol sous des joueurs `[V]` (CGW, shunpon ; FF14予習室 et Game8 pour l'écartement). Marque bleue `[R]` (FF14予習室). Divergence : pour Game8, un marqué reçoit soit la zone immédiate, soit le cercle au sol.
- Splash : dégâts légers sur tous, trois fois de suite `[V]` pour les dégâts de groupe répétés (CGW, Game8, shunpon ; Raven's Reminders).
- Ordre : Protean Wave, Sluice, Splash ×3 `[R]` (CGW).

Forme de main :

- Fluid Strike : gros coup devant le boss, sans incantation, à partager entre les deux tanks `[V]` (CGW, Game8, Raven's Reminders, FFXIV Guild, shunpon).
- Wash Away : repousse chacun dans une direction au hasard, un peu moins loin que le rayon de l'arène ; se tenir au centre, ou annuler le recul (Arm's Length) `[V]` (CGW, FF14予習室 ; centre aussi chez Game8, FFXIV Guild et shunpon). Divergence : Game8 parle d'une poussée depuis le boss ; la place est la même.
- Scission : un second ennemi, Liquid Limb, pris par le tank secondaire `[V]` (CGW, Raven's Reminders, Game8). Chaque main tournée à l'opposé de l'autre et du groupe `[V]` (CGW, Tiercel Noire). Leurs coups cumulent Résistance au contondant réduite `[V]` (CGW, FFXIV Guild).

Tornade :

- Boss invulnérable au centre, entouré d'une mare qui blesse `[V]` pour l'invulnérabilité (CGW, Game8, nyacchi), `[R]` pour la mare (CGW).
- Gear Lubricant et Piston Lubricant partent du centre vers le bord ; au bord, gros dégâts sur tous : les tuer avant `[V]` (CGW, Game8, nyacchi, shunpon, Tiercel Noire). Les Piston Lubricant, plus résistants, accélèrent à mi-chemin : les étourdir `[V]` (CGW, Tiercel Noire).
- Severe Contamination : dégâts réguliers sur tous `[V]` (Game8, shunpon).
- Drainage : un lien du boss vers un joueur ; un tank le prend en passant dedans et s'écarte ; à la fin, une zone frappe très fort autour de lui `[V]` (CGW, Game8, Raven's Reminders, shunpon, Tiercel Noire).
- Ferrofluid : deux joueurs liés, marqués + (rouge) ou − (bleu). Même signe : se rapprocher, ils seront repoussés ; signes opposés : s'éloigner, ils seront attirés `[V]` (CGW, Game8, shunpon, Raven's Reminders, Tiercel Noire). Se heurter : dégâts et Épuisement `[V]` (CGW : 40 s ; Game8). FF14予習室 juge l'échec sans gravité pour les signes opposés et conseille de rester au centre `[R]` : il parle de la fin du combat ; divergence avec les autres, non reprise.

Dernière forme humaine :

- Le boss reprend ses attaques de la première forme (« same abilities as phase 1 ») `[V]` (CGW ; Game8 range Cascade avec les attaques de la forme humaine).
- Cascade : dégâts sur tous, puis trois mares à éviter `[V]` (CGW ; Game8 : « 全体範囲攻撃+デバフエリア生成 » ; shunpon : zones rondes au bord).
- Le cône du boss pose Résistance au contondant réduite : les tanks échangent le boss tous les 4 ou 5 cumuls et se tiennent à l'écart l'un de l'autre `[V]` pour l'échange (CGW ; Tiercel Noire : à 4 cumuls).
- Ferrofluid revient, avec les mares et le bord à éviter `[R]` (CGW ; FF14予習室 le situe aussi vers la fin).
- Limite de temps : une dernière Cascade met tout le groupe K.-O. `[R]` (CGW). Durée non donnée.

## bras-du-pere-sadique

Mêmes formes, séparées en phases selon le temps, pas selon la vie du boss `[V]` (CGW : « transition purely based on time » ; Oyoyo Thirtyone : « 時間トリガー »). Limite de temps : 12 min 45 s `[R]` (Oyoyo Thirtyone), environ 13 minutes, non recoupée ; elle se termine par une Cascade mortelle `[V]` (Oyoyo Thirtyone, Segudia Orlha). Bord électrifié : étourdissement de 3 s, paralysie de 15 s impossible à retirer, dégâts jusqu'à la sortie `[R]` (CGW).

Forme humaine (environ 1 minute) :

- Fluid Swing : cône sur le tank seul `[V]` (CGW, 雨の音が好き).
- Protean Wave : une première série de cônes visibles, au fort recul, à esquiver ; aussitôt après, six cônes invisibles sur six joueurs : chacun sur sa ligne autour du boss, places convenues d'avance ; deux joueurs dans la même direction prennent deux coups et peuvent mourir `[V]` (CGW, 雨の音が好き, Segudia Orlha, Oyoyo Thirtyone). Une fois la première série partie, on peut entrer dans sa zone (雨の音が好き).
- Sluice : quatre à six marqués à écarter, puis des cercles au sol, deux fois plus forts `[R]` (CGW) ; quatre cercles chez Segudia Orlha. Marques et cercles `[V]`. Divergence : Oyoyo Thirtyone voit les cercles au sol d'abord, les marques résolues un peu après ; dans les deux cas, s'écarter puis sortir des cercles.
- Splash : ×3 `[V]` (CGW, Segudia Orlha).

Une main (environ 1 minute) :

- Le boss est invulnérable « temporairement » selon CGW `[?]` : les guides japonais y décrivent des DPS qui frappent ; non repris.
- Fluid Strike : coup sans annonce, partagé par ceux qui se tiennent devant : tout le groupe, ou les deux tanks avec leurs défenses `[V]` pour le partage (CGW, 雨の音が好き, Segudia Orlha, Oyoyo Thirtyone), `[R]` pour la variante à deux tanks (CGW).
- Wash Away : comme au normal, au centre `[V]` (CGW, Segudia Orlha).
- Digititis : au début de l'incantation, un tank, un soigneur et un DPS reçoivent chacun une marque « Cible » : dégâts physiques subis +50 %, soins −33 %, dégâts infligés −30 %. Toucher un autre joueur lui passe la marque ; elle ne bouge plus ensuite. À la fin de l'incantation (6,6 s chez 雨の音が好き, 7 s chez Segudia Orlha), elle devient le malus `[V]` (CGW, les trois guides japonais). But : que la marque de chaque rôle finisse chez un rôle qu'elle gêne peu. CGW : tank → DPS, DPS → soigneur, soigneur → tank ; guides japonais et macro : tank → DPS sans marque, DPS et soigneur échangent. Commun `[V]` : la marque du tank va à un DPS, celle du DPS à un soigneur ; celle du soigneur va à un tank ou à un DPS. Variante à deux soigneurs qui prennent les marques du tank et du DPS (雨の音が好き) `[R]`. Celui qui a Vulnérabilité physique augmentée quitte le partage de Fluid Strike `[V]`.

Deux mains (environ 1 minute) :

- Liquid Limb apparaît et partage la vie du boss `[R]` (CGW) ; le tank secondaire le provoque `[V]` (CGW, 雨の音が好き). Chacun le sien, tourné vers l'extérieur ; Résistance au contondant réduite monte `[V]` (CGW, 雨の音が好き, Oyoyo Thirtyone).
- Une main luit en bleu : paume ouverte (Hand of Parting), rapprocher les deux mains ; poing fermé (Hand of Prayer), les éloigner. Raté : gros dégâts et Épuisement pour tous `[V]` (CGW, 雨の音が好き, Segudia Orlha, Oyoyo Thirtyone). La forme dépend de la distance au début : loin → paume, près → poing `[V]` (雨の音が好き, Segudia Orlha).
- Equal Concentration : une main donne environ 4 à 5 % de sa vie à l'autre ; puis Hand of Pain frappe tout le groupe d'autant plus que leurs vies diffèrent : écart à ramener sous 3 à 5 % selon les sources, sinon mort `[V]` (CGW 5 % ; Oyoyo Thirtyone 4 % ; Segudia Orlha 3 à 4 % ; 雨の音が好き 3 %). Frapper la main qui a le plus de vie ; les zones qui touchent les deux n'aident pas (雨の音が好き).
- Digititis revient `[V]` (CGW, 雨の音が好き).

Tornade (environ 1 min 30) :

- Mare au centre : Œdème `[R]` (CGW). Six vagues de lubrifiants ; au bord : dégâts sur tous, Électrocution, Bonus de dégâts pour le boss `[V]` (CGW, Segudia Orlha). Première vague : deux gros ; dernière : quatre gros `[V]` (CGW, Segudia Orlha). Les gros lancent Mucilage pour accélérer : étourdir ou interrompre `[V]` (CGW, Segudia Orlha, Oyoyo Thirtyone). La Pesanteur les ralentit `[R]` (Segudia Orlha).
- Drainage : deux liens, un par tank, à prendre et à écarter ; coup très fort après 6 s `[V]` pour les deux liens (CGW, Segudia Orlha, Oyoyo Thirtyone).
- Ferrofluid : deux paires `[V]` (CGW, Segudia Orlha). Même signe : côte à côte, la mare sur le côté, pas derrière ; opposés : aux deux bouts de l'arène, sans la tornade entre eux `[R]` (CGW).
- Contamination et Severe Contamination : dégâts réguliers `[V]` (CGW, Segudia Orlha).

Dernière forme humaine, en boucle de trois tours, chacun ouvert par Cascade :

- Cascade : gros dégâts sur tous, puis trois mares (Œdème) `[V]` (CGW ; Segudia Orlha, 雨の音が好き pour les dégâts).
- Échange des tanks : à chaque Cascade `[V]` (CGW, Segudia Orlha) ; après 4 cumuls `[R]` (CGW).
- Premier tour : Ferrofluid sur les huit joueurs (quatre paires) `[R]` (Segudia Orlha), entre les mares `[R]` (CGW) ; puis Sluice suivi de Protean Wave, puis Sluice avec Digititis, qui vise alors deux DPS, un tank et un soigneur `[V]` (CGW, Segudia Orlha). Aux tours suivants, Segudia Orlha compte un tank, deux soigneurs et deux DPS `[R]` : la fiche dit seulement que la répartition est à convenir.
- Deuxième tour : un soigneur est marqué, étourdi avec ceux qui l'entourent, puis saisi par un Liquid Limb qui l'emporte vers le bord le plus proche. Le tuer avant ; il regagne de la vie s'il traverse une mare `[V]` (CGW, Segudia Orlha). Étourdissement et Pesanteur le ralentissent `[R]` (CGW ; la macro prévoit aussi un relais d'étourdissements). Raté : il lâche le soigneur dans l'électricité, puis attaque le tank principal `[V]` (CGW, Segudia Orlha).
- Troisième tour : des tornades dans les trois mares. Ferrofluid et Sluice y reviennent `[V]` (CGW, Segudia Orlha). Un cône Protean Wave, un lien Drainage pour le tank secondaire, Liquid Gaol : Suffocation sur deux joueurs, à retirer par Guérison (15 s chez CGW) sous peine de mort ; Embolus : une bulle qui avance vers le boss ; touchée par un joueur ou par le boss, elle éclate : dégâts sur tous et Bonus de dégâts. S'écarter, et déplacer le boss `[V]` (CGW, Segudia Orlha ; macro). Déplacement du boss : à côté de la tornade (« to the side of the tornado », sens ambigu) d'où part la première bulle, puis retour au centre à la seconde `[R]` (CGW).
- Puis retour au premier tour, jusqu'à la limite de temps `[V]` (CGW, Segudia Orlha, Oyoyo Thirtyone).

Non repris : les places exactes de la macro japonaise, le minutage, la composition de chaque vague, les seuils de dégâts de 2015.
