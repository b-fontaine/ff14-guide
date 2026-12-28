# Audit des noms du jeu : `.kb/game/reliques/`

Lecture des noms français officiels dans les données du jeu, faite les 2026-12-28 et 2026-12-29 pour corriger les notes de ce dossier.

## Source lue {#source}

- **XIVAPI v2**, `https://v2.xivapi.com/api/sheet/<Feuille>?fields=Name@lang(fr),Name@lang(en)` (ou `Singular`, `Text`, `Masculine` selon la feuille), consultée le 2026-12-28. Version des données : `a6763f1ad063eb10` (patch 7.58), schéma `exdschema@2:rev:e773c41a90aed788cf4c1c48469fa85618ef01fb`.
- Feuilles lues en entier, en français et en anglais : `Quest`, `Item`, `EventItem`, `ContentFinderCondition`, `ENpcResident`, `BNpcName`, `PlaceName`, `Mount`, `Companion`, `Fate`, `DynamicEvent`, `Adventure`, `Stain`, `Title`, `Achievement`, `Action`, `CraftAction`, `Status`, `MainCommand`, `Addon`, `Completion`, `Leve`, `Emote`, `ContentsNote`, `ContentRoulette`, `ContentType`, `WeeklyBingoText`, `BeastTribe`, `GrandCompany`, `CompanyAction`, `GCRankLimsaMaleText`, `GCRankUldahMaleText`, `GCRankGridaniaMaleText`, `Weather`, `PublicContent`, `MKDSupportJob`, `JournalGenre`, `HowTo`, `EObjName`, `GeneralAction`.
- Lues à la demande par `/api/search` ou `/api/sheet` : `BuddyEquip`, `BeastReputationRank`, `GcArmyExpedition`, `GcArmyTraining`, `BgcArmyAction`, et le donneur de quelques quêtes (`Quest.IssuerStart`).
- Tout ce qui est repris de ces feuilles vaut `[O]` (données du jeu). Les chiffres des notes (prix, coûts, plafonds, récompenses) n'ont pas été relus ici.

## Méthode {#methode}

1. Un script a cherché dans chaque note les noms anglais présents dans les feuilles (avec ou sans italique, guillemets, tableau) et les a remplacés par le nom français de la même ligne de feuille, suivi de l'anglais en italique à la première mention.
2. Chaque note du dossier a ensuite été relue en entier : contrôle de la feuille retenue selon le contexte (donjon, lieu, PNJ, monstre, objet), grammaire, noms que le script avait manqués, gloses françaises qui n'étaient pas celles du jeu.
3. Contrôle final automatique : aucun chiffre, lien ni en-tête (hors `titre`, `resume`, `maj`, `perime_apres`, `sources`) n'a changé.

La colonne « Feuille » donne la feuille et le numéro de ligne quand il a été relevé.

## armes-anima {#armes-anima}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `anima-hyperconductive.md` | *Adamantite Francesca* (« francisque en adamantium » `[O]`), Miroir en alliage de titane (*Titanium Alloy Mirror*), Flèche-amulette (*Dispelling Arrow*) et Brioche des rois (*Kingcake*) | francisque en adamantium (*Adamantite Francesca*) `[O]`, miroir en alliage de titane (*Titanium Alloy Mirror*), flèche-amulette (*Dispelling Arrow*) et brioche des rois (*Kingcake*) | Item#13589, Item#13591, Item#13593, Item#13595 |
| `anima-hyperconductive.md` | *Unidentifiable Bone* (« fragment d'os mystérieux » `[O]`), *Shell*, *Ore* et *Seeds* (40 objets) | fragment d'os mystérieux (*Unidentifiable Bone*) `[O]`, coquillage mystérieux (*Unidentifiable Shell*), gemme brute mystérieuse (*Unidentifiable Ore*) et graines mystérieuses (*Unidentifiable Seeds*) (40 objets) | Item#13582, Item#13584, Item#13586, Item#13588 |
| `anima-hyperconductive.md` | 5 **huiles isolantes** `[O]` à 350 poétiques chacune (1 750) chez Commise aux objets de classe/job et | 5 **huiles isolantes** (*Aether Oil*) `[O]` à 350 poétiques chacune (1 750) chez la commise aux objets de classe/job et | Item#14899, PlaceName#2562 |
| `anima-hyperconductive.md` | Dispelling Arrow | Flèche-amulette | Item#13593 |
| `anima-hyperconductive.md` | Kingcake | Brioche des rois | Item#13595 |
| `anima-hyperconductive.md` | Titanium Alloy Mirror | Miroir en alliage de titane | Item |
| `anima-hyperconductive.md` | Sundry Splendors | Commise aux objets de classe/job | PlaceName#2562 |
| `anima-hyperconductive.md` | chez Commise aux objets de classe/job (*Sundry Splendors*) | chez la commise aux objets de classe/job (*Sundry Splendors*) | PlaceName#2562 |
| `anima-hyperconductive.md` | en raid Alexander: Gordias. | en raid Alexander : le Père (*Alexander: Gordias*). | WeeklyBingoText#21 |
| `animated-awoken.md` | (*Churning Mists*) | (*The Churning Mists*) | PlaceName#2002 |
| `animated-awoken.md` | (*Dravanian Forelands*) | (*The Dravanian Forelands*) | PlaceName#2000 |
| `animated-awoken.md` | (*Dravanian Hinterlands*) | (*The Dravanian Hinterlands*) | PlaceName#2001 |
| `animated-awoken.md` | (Ardashir aux Pillars) | (Ardashir à Ishgard - Les Contreforts (*The Pillars*)) | PlaceName#2301 |
| `animated-awoken.md` | (Sea of Clouds : vent | (L'Écume des cieux d'Abalathia (*The Sea of Clouds*) : vent | PlaceName#2100 |
| `animated-awoken.md` | **Rowena**, Idyllshire X:5.7 | **Rowena**, Idyllée (*Idyllshire*) X:5.7 | PlaceName#2082 |
| `animated-awoken.md` | Amdapor Keep (Hard) | Le Château d'Amdapor (brutal) | ContentFinderCondition#29 |
| `animated-awoken.md` | Churning Mists | L'Écume des cieux de Dravania | PlaceName#2002 |
| `animated-awoken.md` | Coerthas Western Highlands | Hautes terres du Coerthas occidental | PlaceName#2200 |
| `animated-awoken.md` | Dravanian Forelands | Avant-pays dravanien | PlaceName#2000 |
| `animated-awoken.md` | Dravanian Hinterlands | Arrière-pays dravanien | PlaceName#2001 |
| `animated-awoken.md` | Sastasha (Hard) | Sastasha (brutal) | ContentFinderCondition#28 |
| `animated-awoken.md` | South Shroud | Forêt du sud | PlaceName#56 |
| `animated-awoken.md` | Southern Thanalan | Thanalan méridional | PlaceName#45 |
| `animated-awoken.md` | The Aery | L'Aire | ContentFinderCondition#39 |
| `animated-awoken.md` | The Dusk Vigil | Le Vigile du Crépuscule | ContentFinderCondition#36 |
| `animated-awoken.md` | The Keeper of the Lake | Le Gardien du lac | ContentFinderCondition#32 |
| `animated-awoken.md` | The Sunken Temple of Qarn (Hard) | Le Temple enseveli de Qarn (brutal) | ContentFinderCondition#26 |
| `animated-awoken.md` | The Vault | La Voûte | ContentFinderCondition#34 |
| `animated-awoken.md` | The Wanderer's Palace (Hard) | Le Palais du Vagabond (brutal) | ContentFinderCondition#30 |
| `animated-awoken.md` | de sortir : Snowcloak ; | de sortir : Manteneige (*Snowcloak*) ; | ContentFinderCondition#27 |
| `animated-awoken.md` | un **cristal astral** et un **cristal ombral** `[O]` | un **cristal astral** (*Astral Nodule*) et un **cristal ombral** (*Umbral Nodule*) `[O]` | Item#13575, Item#13576 |
| `animated-awoken.md` | « De l'esprit des armes » à Idyllshire, | « De l'esprit des armes » à Idyllée, | PlaceName#2082 |
| `complete-lux.md` | (*Best « L'union des liens sacrés » (*Friends Forever*)*) `[O]`, après « Un esprit qui fait corps » et « Un courrier qui fait autorité » `[O]` | (*Best Friends Forever*) `[O]`, après « Un esprit qui fait corps » (*Body and Soul*) et « Un courrier qui fait autorité » (*Words of Wisdom*) `[O]` | Quest#67940, Quest#67934, Quest#67939 |
| `complete-lux.md` | 1 **encre enchantée ancienne** `[O]` | 1 **encre enchantée ancienne** (*Archaic Enchanted Ink*) `[O]` | Item#16934 |
| `complete-lux.md` | 1) Cratère des tisons (*Bowl of Embers*), Hurlœil (*Howling Eye*), Le Nombril (brutal) (*Navel (Hard)*) ; 2) Lisière de ronces (*Thornmarch*), Briseur de marées (*Whorleater*), Arbre du jugement (*Striking Tree*), L'Amphithéâtre d'Akh Afah (brutal) (*Akh Afah Amphitheatre (Hard)*) ; 3) Thok ast Thok, L'Immensité bleue (brutal) (*Limitless Blue (Hard)*) ; 4) Unité de contention S1P7 (*Containment Bay S1T7*), P1T6, Z1T9 ( | 1) Le Cratère des tisons (brutal) (*The Bowl of Embers (Hard)*), Hurlœil (brutal) (*The Howling Eye (Hard)*), Le Nombril (brutal) (*The Navel (Hard)*) ; 2) La Lisière de ronces (brutal) (*Thornmarch (Hard)*), Le Briseur de marées (brutal) (*The Whorleater (Hard)*), L'Arbre du jugement (brutal) (*The Striking Tree (Hard)*), L'Amphithéâtre d'Akh Afah (brutal) (*The Akh Afah Amphitheatre (Hard)*) ; 3) Thok ast Thok (brutal) (*Thok ast Thok (Hard)*), L'Immensité bleue (brutal) (*The Limitless Blue (Hard)*) ; 4) Unité de contention S1P7 (*Containment Bay S1T7*), P1P6 (*P1T6*), Z1P9 (*Z1T9*) ( | ContentFinderCondition#59, #61, #60, #66, #72, #77, #79, #86, #88, #134, #183, #223 |
| `complete-lux.md` | Akh Afah Amphitheatre (Hard) | L'Amphithéâtre d'Akh Afah (brutal) | ContentFinderCondition#79 |
| `complete-lux.md` | Alexander - The Eyes of the Creator (Savage) | Alexander - Les Yeux du Créateur (sadique) | ContentFinderCondition#190 |
| `complete-lux.md` | Bowl of Embers | Cratère des tisons | PlaceName#357 |
| `complete-lux.md` | Containment Bay S1T7 | Unité de contention S1P7 | ContentFinderCondition#134 |
| `complete-lux.md` | Disarmed | Un danger mécanique | Quest#67626 |
| `complete-lux.md` | Enhanced Anima Glass | Lunette anima améliorée | EventItem#2002029 |
| `complete-lux.md` | Gods of Eld | Les Dieux d'autrefois | Quest#67650 |
| `complete-lux.md` | Howling Eye | Hurlœil | ContentFinderCondition#58 |
| `complete-lux.md` | Limitless Blue (Hard) | L'Immensité bleue (brutal) | ContentFinderCondition#88 |
| `complete-lux.md` | Navel (Hard) | Le Nombril (brutal) | ContentFinderCondition#60 |
| `complete-lux.md` | Sohm Al (Hard) | Sohm Al (brutal) | ContentFinderCondition#221 |
| `complete-lux.md` | Striking Tree | Arbre du jugement | PlaceName#1363 |
| `complete-lux.md` | The Great Gubal Library (Hard) | La Grande bibliothèque de Gubal (brutal) | ContentFinderCondition#196 |
| `complete-lux.md` | The Lost City of Amdapor (Hard) | Les Vestiges de la cité d'Amdapor (brutal) | ContentFinderCondition#140 |
| `complete-lux.md` | Thornmarch | Lisière de ronces | PlaceName#360 |
| `complete-lux.md` | When the Bough Wakes | Pour qui sonne le glas | Quest#67766 |
| `complete-lux.md` | Whorleater | Briseur de marées | PlaceName#1334 |
| `complete-lux.md` | la **pierre d'âme perpétuelle** `[O]` | la **pierre d'âme perpétuelle** (*Newborn Soulstone*) `[O]` | Item#16932 |
| `complete-lux.md` | remettre au Verification Node. | remettre au Verification Node `[?]`. | - |
| `reconditioned-sharpened.md` | (3 missions aléatoires de leveling) | (3 fois la Mission aléatoire : gain de niveaux (*Duty Roulette: Leveling*)) | ContentRoulette#1 |
| `reconditioned-sharpened.md` | (mission aléatoire de donjons de haut niveau) | (Mission aléatoire : donjons avancés (*Duty Roulette: High-level Dungeons*)) | ContentRoulette#2 |
| `reconditioned-sharpened.md` | + 5 lymphes de Thavnair (225 | + 5 lymphes de Thavnair (*Thavnairian Mist*) (225 | Item#6268 |
| `reconditioned-sharpened.md` | 5 avoirs d'artisan (bleu) (Avoir d'artisan (bleu) (*Blue Crafters' Scrip Token*), 125 assignats mauves) | 5 avoirs d'artisan (bleu) (*Blue Crafters' Scrip Token*, 125 assignats mauves) | Item#12839 |
| `reconditioned-sharpened.md` | 50 **agrégats résonnants** `[O]` : | 50 **agrégats résonnants** (*Singing Cluster*) `[O]` : | Item#16064 |
| `reconditioned-sharpened.md` | 57 à 60 **sables de cristal** `[O]` : à échanger chez **Ulan** (Idyllshire) | 57 à 60 **sables de cristal** (*Crystal Sand*) `[O]` : à échanger chez **Ulan** (Idyllée (*Idyllshire*)) | Item#15841, PlaceName#2082 |
| `reconditioned-sharpened.md` | fabrique alors le sable raffiné ; | fabrique alors le sable de cristal affiné (*Treated Crystal Sand*) ; | Addon#10384 |
| `reconditioned-sharpened.md` | à Blamprest (Idyllshire) | à Blamprest (Idyllée) | PlaceName#2082 |

## armes-eureka {#armes-eureka}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `antiquated-anemos.md` | (*Protean Crystals*) | (*Protean Crystal*) | Item#21801 |
| `antiquated-anemos.md` | (« Wail in the Willows ») | (ALÉA Défi : le démon des tempêtes (*Wail in the Willows*)) | Fate#1329 |
| `antiquated-anemos.md` | Calamity Salvager | consigneur | ENpcResident#1006004 |
| `antiquated-anemos.md` | Les **plumes de Pazuzu** : 3 | Les **plumes de Pazuzu** (*Pazuzu's Feather*) : 3 | Item#21802 |
| `antiquated-anemos.md` | chez l'Expedition Birdwatcher | chez la sentinelle de l'expédition (*Expedition Birdwatcher*) | ENpcResident#1009451 |
| `antiquated-anemos.md` | donne l'arme antique ; | donne l'arme vieillie ; | Item#8573 (Antiquated … = … vieilli) |
| `antiquated-anemos.md` | l'arme **Antiquated** (IL 290) | l'arme **vieillie** (*Antiquated*, IL 290) | Item#8573 |
| `antiquated-anemos.md` | les *cristaux Anemos* des | les cristaux Anemos (*Anemos Crystal*) des | Item#21803 |
| `antiquated-anemos.md` | monstres notoires | monstres célèbres (notorious monsters) | Completion#1430 |
| `antiquated-anemos.md` | « Eurêka, l'île mystérieuse » faite | « Eurêka, l'île mystérieuse » (*And We Shall Call It Eureka*) faite | Quest#68614 |
| `carrefour.md` | l'**arme antique** (*Antiquated*) | l'**arme vieillie** (*Antiquated*) | Item#8573 |
| `hydatos-eureka.md` | **Écailles de dragon de cristal** `[O]` : | **Écailles de dragon de cristal** (*Crystalline Scale*) `[O]` : | Item#24806 |
| `hydatos-eureka.md` | - **Cristaux Hydatos** : | - **Cristaux Hydatos** (*Hydatos Crystal*) : | Item#24807 |
| `hydatos-eureka.md` | Provenance Watcher | Gardien de Provenance | BNpcName#8061 |
| `hydatos-eureka.md` | la FATE « The Baldesion Arsenal: Expedition Support » | l'ALÉA Eurêka et son arsenal (*The Baldesion Arsenal: Expedition Support*) | Fate#1422 |
| `hydatos-eureka.md` | sur le Gardien de Provenance (*Provenance Watcher*) (« Crystalline Provenance ») | sur le gardien de Provenance (*Provenance Watcher*) (ALÉA Défi : Provenance indéfinie (*Crystalline Provenance*)) | BNpcName#8061, Fate#1423 |
| `pagos-elemental-pyros.md` | - Cristal instable de glace : on remplit une bouilloire d'éther vicié | - Cristal instable de glace (*Frosted Protean Crystal*) : on remplit une bouilloire Eurêka (*Eurekan Kettle*) d'éther vicié | Item#23309, EurekaAetherItem#1 |
| `pagos-elemental-pyros.md` | - Cristaux Pagos : NM de Pagos. Glace de Louhi : 2 | - Cristaux Pagos (*Pagos Crystal*) : NM de Pagos. Glace de Louhi (*Louhi's Ice*) : 2 | Item#22976, Item#22975 |
| `pagos-elemental-pyros.md` | chez l'Expedition Birdwatcher | chez la sentinelle de l'expédition (*Expedition Birdwatcher*) | ENpcResident#1009451 |
| `pagos-elemental-pyros.md` | puis 300 cristaux Pyros ; 5 « braises de Penthésilée » (3 par victoire d'or sur Penthesilea, ou 50 cristaux Pyros chez le Birdwatcher) | puis 300 cristaux Pyros (*Pyros Crystal*) ; 5 braises de Penthésilée (*Penthesilea's Flame*) (3 par victoire d'or sur Penthésilée (*Penthesilea*), ou 50 cristaux Pyros chez la sentinelle de l'expédition) | Item#24124, Item#24123, BNpcName#7731, ENpcResident#1009451 |
| `pagos-elemental-pyros.md` | à la forge à cristaux, | au réacteur d'éthéro-cristallisation (*Crystal Forge*), | EObjName#2009555 |
| `physeos.md` | 100 *fragments d'Eurêka* `[O]` | 100 fragments d'Eurêka (*Eureka Fragment*) `[O]` | Item#24808 |
| `physeos.md` | 2 *Smoldering Protean Crystals* | 2 cristaux instables de feu (*Smoldering Protean Crystal*) | Item#24122 |
| `physeos.md` | l'**Arsenal de Baldesion** (28 | l'**Arsenal de Baldesion** (*The Baldesion Arsenal*) (28 | Completion#5044 |
| `physeos.md` | la station du Mnemeworks (près | le kit de transplantation mnésique (*Mnemeworks Station*) (près | EObjName#2009647 |
| `physeos.md` | se relancent à la station de mnèmes. | se relancent au kit de transplantation mnésique. | EObjName#2009647 |

## armes-fantomes {#armes-fantomes}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `carrefour.md` | jusqu'à « Un familier peu familier » : | jusqu'à « Un familier peu familier » (*Unfamiliar Territory*) : | Quest#70847 |
| `eclipticum.md` | 3 *Ecliptic Arcanites* ( | 3 écliptites (*Ecliptic Arcanite*) ( | Item#50977 |
| `eclipticum.md` | Ancestral Alloy Ingot | Alliage atypique | Item#50972 |
| `eclipticum.md` | Ascendant Twine | Ficelle inusable | Item#50971 |
| `eclipticum.md` | Majestic Polish | Huile de camélia | Item#50973 |
| `eclipticum.md` | Monarch Whetstone | Pierre à aiguiser opaline | Item#50970 |
| `eclipticum.md` | alpha, bêta, gamma `[O]` : ALÉA (3 par réussite) et rencontres critiques (10) de la zone **Nord**, | alpha, bêta, gamma (*Phantom Dispeller α, β, γ*) `[O]` : ALÉA (3 par réussite) et confrontations critiques (*Critical Encounters*) (10) de la zone **Nord** (Île de Lunule septentrionale (*North Horn*)), | Item#50974, Item#50975, Item#50976, Completion#5170, PlaceName#5577 |
| `obscurum.md` | (*Merchant's Tale*) | (*The Merchant's Tale*) | ContentFinderCondition#1066 |
| `obscurum.md` | **1 200 pâtes de cristal** (Pâte de cristal (*Crystal Paste*) `[O]`) | **1 200 pâtes de cristal** (*Crystal Paste*) `[O]` | Item#50059 |
| `obscurum.md` | 3 *Waning Arcanites* ( | 3 alunites (*Waning Arcanite*) ( | Item#50058 |
| `obscurum.md` | AAC Heavyweight (normal et sadique) | Poids lourds CCA (*AAC Heavyweight*) (normal et sadique) | ContentFinderCondition#1068, #1069 |
| `obscurum.md` | Alliage additif aspecté (*Aspected Aetheroconductor*), *Aether Agglomerate* et *Aetherocatalyst* : artisanat niveau 100 ★★★★ (maître XII) | Alliage additif aspecté (*Aspected Aetheroconductor*), Composant additif aspecté (*Aspected Aether Agglomerate*) et Résine synthétique additive aspectée (*Aspected Aetherocatalyst*) : artisanat niveau 100 ★★★★ (Recettes expertes XII (*Master Recipes XII*)) | Item#50055, Item#50057, Addon#14212, Item#46314 |
| `obscurum.md` | Aspected Aetheroconductor | Alliage additif aspecté | Item#50056 |
| `obscurum.md` | Hell on Rails (Extreme) | Le Convoi maléfique (extrême) | ContentFinderCondition#1077 |
| `obscurum.md` | Merchant's Tale | Contes du Camelot - Donjon à embranchements | ContentFinderCondition#1066 |
| `obscurum.md` | Pilgrim's Traverse | Sanctuaire des pèlerins | PlaceName#5277 |
| `obscurum.md` | The Final Verse (Quantum) | Le Verset final (quantique) | ContentFinderCondition#1063 |
| `obscurum.md` | Umbral Clay | Argile ombrale | Item#50054 |
| `obscurum.md` | missions aléatoires (leveling, donjons | missions aléatoires (gain de niveaux, donjons | ContentRoulette#1 |
| `obscurum.md` | rencontres critiques du Sud | confrontations critiques (*Critical Encounters*) du Sud | Completion#5170 |
| `occultum.md` | (*Windward Wilds*) | (*The Windward Wilds*) | ContentFinderCondition#1043 |
| `occultum.md` | (Ville fantôme X:6.4 Y:7.0) avec une Écliptite ( | (Ville fantôme (*Phantom Village*) X:6.4 Y:7.0) avec une écliptite ( | PlaceName#4757, Item#50977 |
| `occultum.md` | Ecliptic Arcanite | Écliptite | Item#50977 |
| `occultum.md` | Heritage Found | L'Hoirie recouvrée | PlaceName#4509 |
| `occultum.md` | Living Memory | La Mémoire vivante | PlaceName#4510 |
| `occultum.md` | Knowledge Crystal | Cristal de savoir | EventItem |
| `occultum.md` | Remplir un *Knowledge Crystal* avec | Remplir un Cristal de savoir (*Knowledge Crystal*) avec | EventItem#2003836 |
| `occultum.md` | Windward Wilds | Chasse à l'Arkveld Gardien | ContentFinderCondition#1043 |
| `occultum.md` | les armes de Grand Champion ou de Palazzo Diamond de | les armes de grand champion (*Grand Champion's*) ou en diamant Palazzo (*Palazzo Diamond*) de | Item#49658, Item#52299 |
| `occultum.md` | pas de tomestones pour | pas de mémoquartz pour | Addon#3500 |
| `occultum.md` | raids à alliance d'Echoes of Vana'diel | raids à alliance d'Échos de Vana'diel (*Echoes of Vana'diel*) | JournalGenre#33 |
| `occultum.md` | un outil de cuisinier de glamour (*Phantom Philleter*). | un outil de cuisinier de glamour, le Couteau de cuisine fantôme (*Phantom Philleter*). | Item#52582 |
| `penumbrae.md` | **3 de chacun des six *demiatmas*** (« demi-âtma » `[O]` ; *Azurite*, *Verdigris*, *Malachite*, *Realgar*, *Caput Mortuum*, *Orpiment*) | **3 de chacun des six demi-âtmas** (*Demiatma*) `[O]` (saphir (*Azurite*), turquoise (*Verdigris*), émeraude (*Malachite*), corail (*Realgar*), améthyste (*Caput Mortuum*), ambre (*Orpiment*)) | Item#47744, Item#47745, Item#47746, Item#47747, Item#47748, Item#47749 |
| `penumbrae.md` | **Lydirceil** (Ville fantôme) : | **Lydirceil** (Ville fantôme (*Phantom Village*)) : | PlaceName#4757 |
| `penumbrae.md` | 1 500 *mémoquartz allagois mathématiques* `[O]` | 1 500 mémoquartz allagois mathématiques (*Allagan Tomestone of Mathematics*) `[O]` | Item#48 |
| `penumbrae.md` | 3 *Arcanites* (« lunulite » `[O]`) | 3 lunulites (*Arcanite*) `[O]` | Item#47750 |
| `penumbrae.md` | Heritage Found | L'Hoirie recouvrée | PlaceName#4509 |
| `penumbrae.md` | Living Memory | La Mémoire vivante | PlaceName#4510 |
| `penumbrae.md` | Urqopacha (azurite), Kozama'uka (vert-de-gris), Yak T'el (malachite), Shaaloani (réalgar), L'Hoirie recouvrée (*Heritage Found*) (caput mortuum), La Mémoire vivante (*Living Memory*) (orpiment) | Urqopacha (saphir), Kozama'uka (turquoise), Yak T'el (émeraude), Shaaloani (corail), L'Hoirie recouvrée (*Heritage Found*) (améthyste), La Mémoire vivante (*Living Memory*) (ambre) | Item#47744, Item#47745, Item#47746, Item#47747, Item#47748, Item#47749 |
| `penumbrae.md` | après « De la pénombre à l'ombre ». | après « De la pénombre à l'ombre » (*Wrought by Hands Phantasmal*). | Quest#70918 |
| `penumbrae.md` | chez le métallurgiste de l'expédition (X | chez le métallurgiste de l'expédition (*expedition metallurgist*) (X | ENpcResident#1054004 |
| `penumbrae.md` | ou des rencontres critiques (20 %) | ou des confrontations critiques (*Critical Encounters*) (20 %) | Completion#5170 |
| `penumbrae.md` | par 5 rencontres critiques ou | par 5 confrontations critiques ou | Completion#5170 |
| `penumbrae.md` | trois demiatmas de chaque couleur | trois demi-âtmas de chaque couleur | Item#47744 |
| `umbrae.md` | ***Magi sphérier (*Aetherwell Array*)*** : | **Magi sphérier** (*Aetherwell Array*) : | EventItem#2003766 |
| `umbrae.md` | *Synthetic Dark Matter* Alpha, Beta et Gamma (artisanat niveau 100 ★★★, recettes maîtres XII, ou marché) | Matière sombre artificielle α, β et γ (*Synthetic Dark Matter Alpha*, *Beta*, *Gamma*) (artisanat niveau 100 ★★★, Recettes expertes XII (*Master Recipes XII*), ou marché) | Item#46855, Item#46856, Item#46857, Addon#14212, Item#46314 |
| `umbrae.md` | 3 *Waxing Arcanites* ( | 3 ombralites (*Waxing Arcanite*) ( | Item#46850 |
| `umbrae.md` | Aetherwell Array | Magi sphérier | EventItem#2003766 |
| `umbrae.md` | Rroneek Glue | Colle de rroneek | Item#46854 |
| `umbrae.md` | Ut'ohmu Siderite | Fer météorique d'Ut'ohmu | Item#46852 |
| `umbrae.md` | puis une jauge d'éther (*Aetherwell Array*) à remplir | puis un magi sphérier (*Aetherwell Array*) à remplir | EventItem#2003766 |

## armes-manderville {#armes-manderville}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `carrefour.md` | Les **armes Manderville** (*Manderville Weapons* | Les **armes des Manderville** (*Manderville Weapons* | JournalGenre#86 |
| `couts.md` | (astronomie, puis causalité) | (astronomiques (*Allagan Tomestone of Astronomy*), puis déterministes (*Allagan Tomestone of Causality*)) | Item#43, Item#44 |
| `majestic-mandervillous.md` | 3 **achondrites rarissimes** `[O]` | 3 **achondrites rarissimes** (*Amplifying Achondrite*) `[O]` | Item#40322 |
| `majestic-mandervillous.md` | 3 **cristallites cosmiques** `[O]` | 3 **cristallites cosmiques** (*Cosmic Crystallite*) `[O]` | Item#41032 |
| `majestic-mandervillous.md` | The Gilded Araya | Le temple doré d'Araya | ContentFinderCondition#69 |
| `majestic-mandervillous.md` | chez l'Alchimiste des Manderville. | chez l'alchimiste des Manderville (*House Manderville alchemist*). | ENpcResident#1045554 |
| `manderville-amazing.md` | (*Manderium Meteorites*) | (*Manderium Meteorite*) | Item#38420 |
| `manderville-amazing.md` | 3 **chondrites rarissimes** `[O]` | 3 **chondrites rarissimes** (*Complementary Chondrite*) `[O]` | Item#38940 |
| `manderville-amazing.md` | Première arme : « Le secret ancestral des Manderville » ; | Première arme : « Le secret ancestral des Manderville » (*Make It a Manderville*) ; | Quest#70188 |
| `prerequis-hildibrand.md` | **Wymond**, Ul'dah - Faubourg de Nald, X:9.8 | **Wymond**, Ul'dah - Faubourg de Nald (*Ul'dah - Steps of Nald*), X:9.8 | PlaceName#40 |
| `prerequis-hildibrand.md` | 3 *météorites rarissimes* `[O]` | 3 météorites rarissimes (*Manderium Meteorite*) `[O]` | Item#38420 |
| `prerequis-hildibrand.md` | Kugane Ohashi | Le Pont Ohashi | ContentFinderCondition#595 |
| `prerequis-hildibrand.md` | le **domestique des Manderville** `[O]` | le **domestique des Manderville** (*House Manderville manservant*) `[O]` | ENpcResident#1043631 |
| `prerequis-hildibrand.md` | « *The Sleeping Gentleman* » (« Il dit “pardonné” ? » `[O]`) | « Il dit “pardonné” ? » (*The Sleeping Gentleman*) `[O]` | Quest#70078 |

## armes-resistance {#armes-resistance}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `augmented-laws-order.md` | (*Timeworn Artifacts*) | (*Timeworn Artifact*) | Item#32959 |
| `augmented-laws-order.md` | 4 solutions colloïdales à | 4 solutions colloïdales (*Aetherial Sealant*) à | Item#32960 |
| `augmented-laws-order.md` | Allagan Node | système de mémorisation | ENpcResident#1035454 |
| `augmented-laws-order.md` | au Palace of the Dead ( | au Palais des morts (*Palace of the Dead*) ( | Completion#2158 |
| `augmented-laws-order.md` | chez l'système de mémorisation (*Allagan Node*) | auprès du système de mémorisation (*Allagan Node*) | ENpcResident#1035454 |
| `augmented-laws-order.md` | « Les concentrés de la résistance » (30 hampes miniatures + 30 ressorts miniatures), « Les alliages de la résistance » (30 + 30 « Connaître les sujets de son royaume » (*A Day in the Life*)), « Les parchemins de la résistance » (30 amas de grièveté + 30 de rudesse) `[O]`, puis « Entourloupe à la loupe » `[O]` | « Les concentrés de la résistance » (*Spare Parts* ; 30 hampes miniatures (*Compact Axle*) + 30 ressorts miniatures (*Compact Spring*)), « Les alliages de la résistance » (*Tell Me a Story* ; 30 Chroniques de batailles I + 30 Chroniques de batailles II (*A Day in the Life: Battles for the Realm* et *Beyond the Rift*)), « Les parchemins de la résistance » (*A Fond Memory* ; 30 amas mémoriels de grièveté (*Bleak Memory of the Dying*) + 30 de rudesse (*Lurid Memory of the Dying*)) `[O]`, puis « Entourloupe à la loupe » (*A Done Deal*) `[O]` | Quest#69633, Item#33757, Item#33758, Quest#69634, Item#33759, Item#33760, Quest#69635, Item#33763, Item#33764, Quest#69636 |
| `augmented-laws-order.md` | « Les plateaux naufragés » (Zadnor) | « Les plateaux naufragés » (*A New Playing Field*, Hauts plateaux de Zadnor (*Zadnor*)) | Quest#69620, PlaceName#3662 |
| `blades.md` | (*Raw Emotions*) | (*Raw Emotion*) | Item#33767 |
| `blades.md` | - Le Dalriada : 3 | - Le Dalriada (*The Dalriada*) : 3 | PlaceName#3682 |
| `blades.md` | 1 chacun ; Heaven-on-High (étages | 1 chacun ; Pilier des Cieux (*Heaven-on-High*) (étages | DeepDungeon#2 |
| `blades.md` | Garder « Armes à la carte » active | Garder « Armes à la carte » (*A New Path of Resistance*) active | Quest#69576 |
| `blades.md` | Hells' Lid | Le Couvercle des enfers | ContentFinderCondition#284 |
| `carrefour.md` | dont le Gunbreaker et le Danseur | dont le Pistosabreur (*Gunbreaker*) et le Danseur | ClassJob#37 |
| `laws-order.md` | (*Loathsome Memories of the Dying*) | (*Loathsome Memory of the Dying*) | Item#32956 |
| `laws-order.md` | (*World of Darkness*) | (*The World of Darkness*) | ContentFinderCondition#111 |
| `laws-order.md` | (Dédale antique (*Labyrinth of the Ancients*), | (La Tour de Cristal - Dédale antique (*The Labyrinth of the Ancients*), | ContentFinderCondition#92 |
| `laws-order.md` | (Shadow of Mhach, 3 par raid) | (Ombre de Mhach (*The Shadow of Mhach*), 3 par raid) | Completion#2145 |
| `laws-order.md` | 18 amas de menace et 18 amas d'exécration | 18 amas mémoriels de menace (*Haunting Memory of the Dying*) et 18 amas mémoriels d'exécration (*Vexatious Memory of the Dying*) | Item#32957, Item#32958 |
| `laws-order.md` | Labyrinth of the Ancients | Dédale antique | PlaceName#478 |
| `laws-order.md` | Syrcus Tower | La Tour de Cristal - Tour de Syrcus | ContentFinderCondition#102 |
| `laws-order.md` | World of Darkness | La Tour de Cristal - Monde des Ténèbres | ContentFinderCondition#111 |
| `laws-order.md` | des raids d'Ivalice (3 | des raids de Retour à Ivalice (*Return to Ivalice*) (3 | Completion#2188 |
| `laws-order.md` | « Une vision d'avance », « Que les Dieux gardent la Reine » (un | « Une vision d'avance » (*A Sign of What's to Come*), « Que les Dieux gardent la Reine » (*Fit for a Queen* ; un | Quest#69561, Quest#69562 |
| `laws-order.md` | « À la lueur de l'épée sacrée » `[O]` | « À la lueur de l'épée sacrée » (*In the Queen's Image*) `[O]` | Quest#69573 |
| `recollection.md` | (*Bitter Memories of the Dying*, | (*Bitter Memory of the Dying*, | Item#31576 |
| `recollection.md` | 1 par mission aléatoire « Leveling » par jour | 1 par Mission aléatoire : gain de niveaux (*Duty Roulette: Leveling*) par jour | ContentRoulette#1 |
| `recollection.md` | The Antitower | L'Antitour | ContentFinderCondition#141 |
| `recollection.md` | la quête « Une arme à mémoire d'éléphant » active | la quête « Une arme à mémoire d'éléphant » (*For Want of a Memory*) active | Quest#69506 |
| `resistance-augmented.md` | (*Alermuc Climb*) | (*The Alermuc Climb*) | PlaceName#3538 |
| `resistance-augmented.md` | (*Churning Mists*) | (*The Churning Mists*) | PlaceName#2002 |
| `resistance-augmented.md` | (*Dravanian Forelands*) | (*The Dravanian Forelands*) | PlaceName#2000 |
| `resistance-augmented.md` | (*Dravanian Hinterlands*) | (*The Dravanian Hinterlands*) | PlaceName#2001 |
| `resistance-augmented.md` | (*Tortured, Sorrowful, Harrowing Memories of the Dying*) | (*Tortured*, *Sorrowful*, *Harrowing Memory of the Dying*) | Item#31573, Item#31574, Item#31575 |
| `resistance-augmented.md` | 4 « Écailles ombrales de Thavnair » `[O]` (250 | 4 « Écailles ombrales de Thavnair » (*Thavnairian Scalepowder*) `[O]` (250 | Item#30273 |
| `resistance-augmented.md` | : Sea of Clouds et | : L'Écume des cieux d'Abalathia (*The Sea of Clouds*) et | PlaceName#2100 |
| `resistance-augmented.md` | Alermuc Climb | Bourg d'Alermuc | PlaceName#3538 |
| `resistance-augmented.md` | Churning Mists | L'Écume des cieux de Dravania | PlaceName#2002 |
| `resistance-augmented.md` | Coerthas Western Highlands | Hautes terres du Coerthas occidental | PlaceName#2200 |
| `resistance-augmented.md` | Dravanian Forelands | Avant-pays dravanien | PlaceName#2000 |
| `resistance-augmented.md` | Dravanian Hinterlands | Arrière-pays dravanien | PlaceName#2001 |
| `resistance-augmented.md` | Hismena à Idyllshire X:5.8 | Hismena à Idyllée (*Idyllshire*) X:5.8 | PlaceName#2082 |
| `resistance-augmented.md` | Old Bozja | Ancienne Bozja | PlaceName#3537 |
| `resistance-augmented.md` | Revenant's Toll | Glas des revenants | PlaceName#411 |
| `resistance-augmented.md` | Southern Entrenchment | Tranchées sud | PlaceName#3536 |
| `resistance-augmented.md` | chez Auriana à Glas des revenants | chez Auriana au Glas des revenants | PlaceName#411 |
| `resistance-augmented.md` | prérequis « Vœux de vertu, actes de cruauté », « Opération Aire des aigles » et « La forge avant la boisson ». | prérequis « Vœux de vertu, actes de cruauté » (*Vows of Virtue, Deeds of Cruelty*), « Opération Aire des aigles » (*Where Eagles Nest*) et « La forge avant la boisson » (*A Sober Proposal*). | Quest#69218, Quest#69477, Quest#69505 |
| `resistance-augmented.md` | quête « L'ange du monastère ». Chaîne unique : « La relique perdue » (Keiten, Kugane X:12.2 Y:12.3) → « Les lames de Gunnhildr et les fileurs de songes » → « Prélude à la catastrophe » → « Une nouvelle lame pour Gunnhildr » `[O]` | quête « L'ange du monastère » (*The City of Lost Angels*). Chaîne unique : « La relique perdue » (*Hail to the Queen* ; Keiten, Kugane X:12.2 Y:12.3) → « Les lames de Gunnhildr et les fileurs de songes » (*Path to the Past*) → « Prélude à la catastrophe » (*The Bozja Incident*) → « Une nouvelle lame pour Gunnhildr » (*Fire in the Forge*) `[O]` | Quest#68725, Quest#69370, Quest#69371, Quest#69372, Quest#69380 |

## armes-zodiaque {#armes-zodiaque}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `animus.md` | (*Sunken Temple of Qarn*) | (*The Sunken Temple of Qarn*) | ContentFinderCondition#9 |
| `animus.md` | Cutter's Cry | Le Gouffre hurlant | ContentFinderCondition#12 |
| `animus.md` | Dzemael Darkhold | La Forteresse de Dzemael | ContentFinderCondition#13 |
| `animus.md` | Pharos Sirius | Le Phare de Sirius | ContentFinderCondition#17 |
| `animus.md` | Sunken Temple of Qarn | Le Temple enseveli de Qarn | ContentFinderCondition#9 |
| `animus.md` | The Aurum Vale | Le Val d'Aurum | ContentFinderCondition#5 |
| `animus.md` | The Lost City of Amdapor | Les Vestiges de la cité d'Amdapor | ContentFinderCondition#22 |
| `animus.md` | The Wanderer's Palace | Le Palais du Vagabond | ContentFinderCondition#10 |
| `animus.md` | et les versions difficiles de Les Mines de Clochecuivre (*Copperbell Mines*), Le Manoir des Haukke (*Haukke Manor*), Halatali, Le Bivouac de Brayflox (*Brayflox's Longstop*), plus | et les versions brutales (*Hard*) des Mines de Clochecuivre (*Copperbell Mines*), du Manoir des Haukke (*Haukke Manor*), d'Halatali, du Bivouac de Brayflox (*Brayflox's Longstop*), plus | ContentFinderCondition#18, #19, #21, #20 |
| `animus.md` | « Chief Sergeant » | « major » (*Chief Sergeant*) | GCRankLimsaMaleText#8, GCRankGridaniaMaleText#8, GCRankUldahMaleText#8 |
| `animus.md` | « Relic Weapon Atma Enhancement » | « Renforcer une arme antique âtma » (*Relic Weapon Atma Enhancement*) | CustomTalk#721062 |
| `atma.md` | Central Shroud | Forêt centrale | PlaceName#54 |
| `atma.md` | Central Thanalan | Thanalan central | PlaceName#43 |
| `atma.md` | East Shroud | Forêt de l'est | PlaceName#55 |
| `atma.md` | Eastern Thanalan | Thanalan oriental | PlaceName#44 |
| `atma.md` | Lower La Noscea | Basse-Noscea | PlaceName#31 |
| `atma.md` | Middle La Noscea | Noscea centrale | PlaceName#30 |
| `atma.md` | North Shroud | Forêt du nord | PlaceName#57 |
| `atma.md` | North Shroud | Forêt du nord | PlaceName |
| `atma.md` | Outer La Noscea | Noscea extérieure | PlaceName |
| `atma.md` | Southern Thanalan | Thanalan méridional | PlaceName#45 |
| `atma.md` | Upper La Noscea | Haute-Noscea | PlaceName#34 |
| `atma.md` | Western La Noscea | Noscea occidentale | PlaceName#33 |
| `atma.md` | Western Thanalan | Thanalan occidental | PlaceName#42 |
| `atma.md` | un par zone de La Noscea, Thanalan et Forêt noire, | un par zone de Noscea, du Thanalan et de Sombrelinceul, | PlaceName#22, PlaceName#24, PlaceName#507 |
| `atma.md` | « Relic Weapon Zenith Enhancement » | « Renforcer une arme antique zénith » (*Relic Weapon Zenith Enhancement*) | CustomTalk#721061 |
| `braves.md` | (recettes des Master Recipes (1)) : bois parfait, pilon, mortier, anneau de four, vélin, tissu, etc. | (recettes des Recettes expertes (*Master Recipes*) (1)) : bûches parfaites (*Perfect Firewood*), pilon parfait (*Perfect Pestle*), mortier parfait (*Perfect Mortar*), bague du feu (*Furnace Ring*), parchemin parfait (*Perfect Vellum*), étoffe antique parfaite (*Perfect Cloth*), etc. | Addon#14212, Item#9511, Item#9513, Item#9512, Item#9510, Item#9514, Item#9517 |
| `braves.md` | , Hypogée de Tam-Tara (brutal) | , L'Hypogée de Tam-Tara (brutal) | ContentFinderCondition#24 |
| `braves.md` | 3 000 gils à Bazar argenté | 3 000 gils au Bazar argenté | PlaceName#266 |
| `braves.md` | 4 « Eaux de montagne sacrée » `[O]` (200 | 4 « Eaux de montagne sacrée » `[O]` (*Sacred Spring Water*) (200 | Item#9540 |
| `braves.md` | A Ponze of Flesh | La liberté a un prix | Quest#65893 |
| `braves.md` | A Treasured Mother | Le cœur d'une mère est un trésor | Quest#65896 |
| `braves.md` | Hullbreaker Isle | L'Île de Crèvecarène | ContentFinderCondition#23 |
| `braves.md` | Labor of Love | L'art et la matière | Quest#65894 |
| `braves.md` | Method in His Malice | Le futur bras droit de Mutamix | Quest#65895 |
| `braves.md` | Sastasha (Hard) | Sastasha (brutal) | ContentFinderCondition#28 |
| `braves.md` | Tam-Tara Deepcroft (Hard) | Hypogée de Tam-Tara (brutal) | PlaceName#1375 |
| `braves.md` | The Silver Bazaar | Bazar argenté | PlaceName#266 |
| `braves.md` | The Stone Vigil (Hard) | Le Vigile de Pierre (brutal) | ContentFinderCondition#25 |
| `braves.md` | The Sunken Temple of Qarn (Hard) | Le Temple enseveli de Qarn (brutal) | ContentFinderCondition#26 |
| `braves.md` | une à Central Thanalan) | une au Thanalan central) | PlaceName#43 |
| `braves.md` | « Zodiac Weapon Recreation » | « Forger une arme du zodiaque » (*Zodiac Weapon Recreation*) | CustomTalk#721117 |
| `nexus.md` | (Drake en redonne un) | (Drake en redonne une) | - |
| `nexus.md` | (Final Coil tour 4, Ifrit extrême) | (L'Abîme de Bahamut IV, Ifrit extrême) | ContentFinderCondition#110 |
| `nexus.md` | The Aurum Vale | Le Val d'Aurum | ContentFinderCondition#5 |
| `nexus.md` | The Bowl of Embers (Extreme) | Le Cratère des tisons (extrême) | ContentFinderCondition#63 |
| `nexus.md` | The Final Coil of Bahamut - Turn 4 | L'Abîme de Bahamut IV | ContentFinderCondition#110 |
| `nexus.md` | The Thousand Maws of Toto-Rak | Mille Gueules de Toto-Rak | PlaceName#61 |
| `nexus.md` | Thornmarch (Extreme) | La Lisière de ronces (extrême) | ContentFinderCondition#67 |
| `nexus.md` | ou Mille Gueules de Toto-Rak | ou Les Mille Gueules de Toto-Rak | ContentFinderCondition#1 |
| `nexus.md` | « Relic Weapon Novus Enhancement » | « Renforcer une arme antique novus » (*Relic Weapon Novus Enhancement*) | CustomTalk#721104 |
| `novus.md` | (mission aléatoire de donjons de haut niveau) | (Mission aléatoire : donjons avancés (*Duty Roulette: High-level Dungeons*)) | ContentRoulette#2 |
| `novus.md` | 3 encres enchantées supérieures | 3 encres enchantées de haute qualité (*Superior Enchanted Ink*) | Item#7885 |
| `novus.md` | Central Thanalan | Thanalan central | PlaceName#43 |
| `novus.md` | Eastern La Noscea | Noscea orientale | PlaceName#32 |
| `novus.md` | Morbid Motivation | Échange de bons procédés | Quest#66677 |
| `novus.md` | North Shroud | Forêt du nord | PlaceName#57 |
| `novus.md` | Remplir un parchemin de sphère avec | Remplir un parchemin stellaire avec | Completion#2095, Item#7873 |
| `novus.md` | Treasures and Tribulations | La joie de la chasse aux trésors | Quest#66747 |
| `novus.md` | Wineport | Port-aux-Vins | PlaceName#216 |
| `novus.md` | le **parchemin de sphère** | le **parchemin stellaire** (*Sphere Scroll*) | Completion#2095, Item#7873 |
| `novus.md` | une carte mystérieuse (75 | une carte mystérieuse (*Mysterious Map*) (75 | Item#7884 |
| `novus.md` | « One Man's Trash » | « Une carte au trésor inestimable » (*One Man's Trash*) | Quest#66676 |
| `novus.md` | « Relic Weapon Animus Enhancement » | « Renforcer une arme antique animus » (*Relic Weapon Animus Enhancement*) | CustomTalk#721069 |
| `zenith.md` | 3 *Lymphes de Thavnair* `[O]` | 3 lymphes de Thavnair (*Thavnairian Mist*) `[O]` | Item#6268 |
| `zenith.md` | Amdapor Keep | Le Château d'Amdapor | ContentFinderCondition#14 |
| `zenith.md` | Calamity Salvager | consigneur | ENpcResident#1006004 |
| `zenith.md` | Interagir avec la fournaise près | Interagir avec le fourneau (*furnace*) près | EObjName#2002555 |
| `zenith.md` | North Shroud | Forêt du nord | PlaceName#57 |
| `zenith.md` | Western Thanalan | Thanalan occidental | PlaceName |
| `zenith.md` | une *huile de trempe de Radz-at-Han* `[O]` | une huile de trempe de Radz-at-Han (*Radz-at-Han Quenching Oil*) `[O]` | Item#6267 |
| `zenith.md` | « Le forgeron légendaire » à Vesper Bay, | « Le forgeron légendaire » à la Baie des Vêpres, | PlaceName#274 |
| `zeta.md` | (*Hyrstmill*), Forêt noire) | (*Hyrstmill*), Sombrelinceul (*The Black Shroud*)) | PlaceName#507 |
| `zeta.md` | , Mille Gueules de Toto-Rak | , Les Mille Gueules de Toto-Rak | ContentFinderCondition#1 |
| `zeta.md` | Bowl of Embers (Extreme) | Le Cratère des tisons (extrême) | ContentFinderCondition#63 |
| `zeta.md` | Final Coil tour 4, Le Cratère des tisons (extrême) (*Bowl of Embers (Extreme)*) | L'Abîme de Bahamut IV (*The Final Coil of Bahamut - Turn 4*), Le Cratère des tisons (extrême) (*The Bowl of Embers (Extreme)*) | ContentFinderCondition#110, #63 |
| `zeta.md` | Hyrstmill | Moulin des Bois | PlaceName#139 |
| `zeta.md` | Jalzahn, « Zodiac Weapon Awakening » : | Jalzahn, « Réveiller la conscience d'une arme du zodiaque » (*Zodiac Weapon Awakening*) : | CustomTalk#721146 |
| `zeta.md` | Kettle to the Mettle | La goutte d'eau qui fait déborder la bouilloire | Quest#67206 |
| `zeta.md` | Swiftperch | Le Martinet | PlaceName |
| `zeta.md` | The Aurum Vale | Le Val d'Aurum | ContentFinderCondition#5 |
| `zeta.md` | The Thousand Maws of Toto-Rak | Mille Gueules de Toto-Rak | PlaceName#61 |
| `zeta.md` | The Vital Title | Un titre pour deux | Quest#66097 |
| `zeta.md` | Thornmarch (Extreme) | La Lisière de ronces (extrême) | ContentFinderCondition#67 |
| `zeta.md` | Western La Noscea | Noscea occidentale | PlaceName#33 |
| `zeta.md` | la quête Anima « Les cristaux d'Ardashir », | la quête Anima « Les cristaux d'Ardashir » (*Soul without Life*), | Quest#67748 |
| `zeta.md` | puis « Zodiac Weapon Awakening » chez Jalzahn. | puis « Réveiller la conscience d'une arme du zodiaque » chez Jalzahn. | CustomTalk#721146 |

## general {#general}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `ordre-conseille.md` | en jouant Bozja, Zadnor et | en jouant Bozja, les Hauts plateaux de Zadnor (*Zadnor*) et | PlaceName#3662 |
| `principe.md` | (Phantom Weapons Occultum, objet 795) | (arme fantôme Occultum, objet 795) | JournalGenre#92 |

## outils {#outils}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `anciens.md` | The Boutique Always Wins | Retour aux affaires courantes | Quest#69139 |
| `anciens.md` | avec des recettes expertes (Master Recipes VIII) | avec des Recettes expertes VIII (*Master Recipes VIII*) | Addon#14212, Item#29484 |
| `carrefour.md` | : Cosmic Tools (niveau 100, | : outils cosmiques (*Cosmic Tools*) (niveau 100, | Item#48750 (Boîte à outils cosmiques) |
| `carrefour.md` | : Skysteel (niveau 80, Shadowbringers, 5.25). | : Skysteel, les outils de Cielacier (niveau 80, Shadowbringers, 5.25). | GilShop#263022 |
| `carrefour.md` | : Splendorous (niveau 90, | : Splendorous, les outils des merveilles (*Splendorous Tools*) (niveau 90, | JournalGenre#102 |
| `cosmiques.md` | Collector's Intuition +20 % | *Collector's Intuition* `[?]` +20 % | - |
| `cosmiques.md` | Cosmic Prototype Coffer | Boîte à outils cosmiques | Item#48750 |
| `cosmiques.md` | La quête « Un projet d'envergure cosmique » donne un Boîte à outils cosmiques | La quête « Un projet d'envergure cosmique » (*A Cosmic Homecoming*) donne une Boîte à outils cosmiques | Quest#70789, Item#48750 |
| `cosmiques.md` | les missions de maîtrise d'outil sur | les missions de maîtrise (*Tool Mastery Missions*) sur | Addon#17176 |
| `skysteel.md` | Denys, manufacture de l'Azurée X:8.0 | Denys, Manufacture de Cielacier (*Skysteel Manufactory*) X:8.0 | PlaceName#1292 |
| `skysteel.md` | Foundation | Ishgard - L'Assise | PlaceName |
| `skysteel.md` | Oddness in the End | La perfection faite outil | Quest#69518 |
| `skysteel.md` | Signature Skyball | Boulette de Cielacier | Item#30136 |
| `skysteel.md` | Trained Eye | Main preste | CraftAction#100283 |
| `skysteel.md` | après « The Tools of Tomorrow » ; Spanner après | après « Un ciel nouveau à l'horizon » (*The Tools of Tomorrow*) ; Bras d'acier (*Spanner*) après | Quest#69430, ENpcResident#1035014 |
| `skysteel.md` | donne un coffre de prototype Skysteel ( | donne une Boîte à outils de Cielacier (*Skysteel Prototype Coffer*) ( | Item#29679 |
| `skysteel.md` | l'ingénieur de la manufacture `[O]` | l'ingénieur de la manufacture (*Skysteel engineer*) `[O]` | ENpcResident#1032897 |
| `skysteel.md` | matériaux « *Oddly Specific* » achetés | matériaux « d'affinage » (*Oddly Specific*) achetés | Item#29645 |
| `skysteel.md` | matériaux « *Oddly Specific* » et objets cachés | matériaux « d'affinage » et objets cachés | Item#29645 |
| `skysteel.md` | quête « Un avenir couleur azur » faite | quête « Un avenir couleur azur » (*Towards the Firmament*) faite | Quest#69208 |
| `skysteel.md` | une quête à Foundation donne | une quête à Ishgard - L'Assise donne | PlaceName#2300 |
| `splendorous.md` | Réduction éthérée : [[ | Éthérolyse : [[ | GeneralAction#21 |
| `splendorous.md` | Select Bait Ball | Boulette des merveilles | Item#38808 |
| `splendorous.md` | The Crystalline Mean | La halle du Juste | Quest#69191 |
| `splendorous.md` | Trained Eye | Main preste | CraftAction#100283 |
| `splendorous.md` | de chance de Collector's Intuition ; | de chance de *Collector's Intuition* `[?]` ; | - |
| `splendorous.md` | et Boutique des splendeurs débloquée | et Maison des splendeurs (*House of Splendors*) débloquée | CustomTalk#721168 |
| `splendorous.md` | et « *Select* » achetés | et « des merveilles » (*Select*) achetés | Item#38748 |
| `splendorous.md` | par réduction éthérée (même | par éthérolyse (*Aetherial Reduction*) (même | GeneralAction#21 |

## Noms introuvables dans les feuilles {#introuvables}

Laissés tels quels dans les notes, avec `[?]` quand la note les présentait comme un nom du jeu.

| Note | Nom | Recherche faite |
|---|---|---|
| `armes-anima/complete-lux.md` | Verification Node | ENpcResident : deux lignes (#1016633 « sphère de contrôle », #1018444 « dispositif de vérification ») et BNpcName#4025 ; impossible de trancher laquelle sert à la quête Born Again Anima |
| `armes-anima/reconditioned-sharpened.md` | encres enchantées (nom partiel) | f:encre enchantée, Enchanted Ink : seules « Encre enchantée de haute qualité » (Item#7885, Superior Enchanted Ink) et des variantes colorées existent ; laissé tel quel |
| `armes-zodiaque/nexus.md` | Soulglaze | Item, EventItem, toutes feuilles : seule la quête Quest#65742 contient le mot ; laissé en italique |
| `armes-zodiaque/zeta.md` | mahatma (objets) | Item/Mahatma, f:mahatma : seul CustomTalk#721147 « Obtenir des mahatma » ; mot gardé |
| `armes-eureka/carrefour.md` | Eurekan Weapons | exact et sous-chaîne, toutes feuilles : introuvable ; glose anglaise laissée |
| `armes-eureka/pagos-elemental-pyros.md` | éther vicié | Vitiated Aether, Light Kettle : introuvable ; terme français laissé |
| `armes-resistance/carrefour.md` | Resistance Weapons | JournalGenre#91 donne « Garde-la-Reine » (pas « armes de la Résistance ») ; glose laissée, à arbitrer |
| `outils/cosmiques.md` | Collector's Intuition | Status/Intuition, exact toutes feuilles : seul Addon#14172 « Avec Intuition » (libellé d'interface) ; laissé en anglais avec [?] |
| `outils/splendorous.md` | Collector's Intuition | idem |
| `outils/cosmiques.md` | données de recherche | Research Data, f:données de recherche, Addon/Research (« Recherche cosmique ») : pas de ligne pour l'objet ; terme français laissé |
| `outils/carrefour.md` | Cosmic Tools / relic tools / Skysteel Tools | introuvables comme noms de série ; « outils de Cielacier » appuyé sur GilShop#263022 et Item#29679, « outils cosmiques » sur Item#48750 |
| `outils/anciens.md` | Lucis, Supra, Mastercraft, Resplendent (paliers) | étiquettes de paliers ; les objets sont « … lucis », « … supra » (Item#10132, Item#8436), pas de nom de série ; laissés |
