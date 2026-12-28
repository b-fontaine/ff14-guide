# Sources — audit des noms des notes d'extensions (2026-12-28)

Relevé des lectures faites pour remplacer, dans `.kb/game/extensions/` (hors Evercold), les noms laissés en anglais par leur nom français officiel. Patch couvert : 7.58 (aucun patch depuis le 2026-12-06).

## Sources lues

| Source | Consultée le | Ce qui y a été lu |
|---|---|---|
| Cache des quêtes du projet (`data/cache/quetes-jeu.json`, tiré de la feuille `Quest`, non versionné) | 2026-12-28 | nom français, nom anglais, niveau et lieu de 5 374 quêtes |
| `https://v2.xivapi.com/api/sheet/Quest?rows=…&fields=Name@lang(en),Name@lang(fr),ClassJobLevel,IssuerStart.Singular@lang(en),IssuerStart.Singular@lang(fr),PlaceName.Name@lang(fr)` | 2026-12-28 | nom, niveau, PNJ de départ et lieu des quêtes citées dans les notes |
| `https://v2.xivapi.com/api/sheet/ContentFinderCondition?fields=Name@lang(en),Name@lang(fr),ClassJobLevelRequired,ItemLevelRequired,ContentType.Name@lang(fr)` | 2026-12-28 | 1 119 lignes : nom des donjons, défis et raids, niveau et niveau d'objet minimum |
| `https://v2.xivapi.com/api/sheet/PlaceName?fields=Name@lang(en),Name@lang(fr)` | 2026-12-28 | 5 616 lignes : nom des lieux |
| `https://v2.xivapi.com/api/search?sheets=ENpcResident&query=Singular="…"` | 2026-12-28 | PNJ qui ne donnent pas la quête citée (Nedrick Ironheart, Gerolt, Glynard : même nom en français) |

Version des données renvoyée par XIVAPI : `a6763f1ad063eb10`.

## Méthode

- Chaque nom anglais des notes a été cherché par égalité stricte (casse, article *the* et tirets mis à part) dans les trois feuilles ; les noms écrits sans italique ont été relevés de la même façon.
- Le nom français est recopié tel que le jeu l'écrit, article compris (« le Manoir des Haukke », « La tour de Zott ») ; seule la première lettre est mise en capitale en tête de cellule.
- Les titres des quêtes de peuples alliés et de quelques quêtes annexes commencent dans la feuille par un caractère d'icône (U+E0BE ou U+E0BF) : il n'est pas recopié.
- Le titre français de la quête *The Café at the End of the Universe* est écrit par le jeu en caractères fantaisie, sur deux lignes : il est recopié tel quel, sur une ligne.
- Le jeu nomme « brutal » la version *Hard* d'un donjon ou d'un défi, et « extrême » la version *Extreme*.
- Paliers de raid : le jeu ne donne un nom qu'à chaque mission. Le nom français du palier est la partie commune aux quatre missions (« Les Limbes du Pandæmonium - Parvis » donne « Les Limbes du Pandæmonium »). Pour Alexander, les noms de palier Gordias, Midas et The Creator ne figurent pas dans les feuilles lues ; les missions s'appellent « Alexander - … du Père », « … du Fils », « … du Créateur ».
- Les noms français des patchs 7.1 à 7.5 sont ceux des quêtes d'épopée qui portent le même nom anglais ; le titre français du patch lui-même n'a pas été lu sur le Lodestone.

## Niveaux

Tous les niveaux de quête et de mission écrits dans les notes concordent avec le jeu. Trois précisions :

- *A Bad Bladder* (Ixali) : la note n'indiquait pas de niveau ; le jeu donne 1.
- *The Mothercrystal* : le niveau 89 était étiqueté `[M]` ; la feuille `ContentFinderCondition` donne 89.
- Niveaux d'objet minimum des donjons, défis et raids cités : identiques à la feuille.

## Noms introuvables

Absents des trois feuilles lues, laissés en anglais avec `[?]` dans les notes : Echoes of Vana'diel, Myths of the Realm, YoRHa: Dark Apocalypse, Return to Ivalice, The Sorrow of Werlyt, Tales from the Shadows, Stone, Sky, Sea.

Laissés tels quels sans recherche, car hors des feuilles visées (objets, systèmes, noms de palier) : mémoquartz Mathematics et Mnemonics, équipements Credendum et Cryptlurker, New Game+, Gordias, Midas, The Creator, Coils of Bahamut (nom de la série), noms des peuples alliés.

## complements

Missions dont le nom complet n'apparaît pas tel quel dans les notes (versions « brutal », première mission de chaque palier de raid, zones d'exploration), feuille `ContentFinderCondition`.

| id | Anglais | Français | Type | Niv. | IL min |
|---|---|---|---|---|---|
| 66 | Thornmarch (Hard) | la Lisière de ronces (brutal) | Défis | 50 | 54 |
| 72 | the Whorleater (Hard) | le Briseur de marées (brutal) | Défis | 50 | 60 |
| 77 | the Striking Tree (Hard) | l'Arbre du jugement (brutal) | Défis | 50 | 65 |
| 79 | the Akh Afah Amphitheatre (Hard) | l'Amphithéâtre d'Akh Afah (brutal) | Défis | 50 | 80 |
| 93 | the Binding Coil of Bahamut - Turn 1 | le Labyrinthe de Bahamut I | Raids | 50 | 70 |
| 98 | the Second Coil of Bahamut - Turn 1 | les Méandres de Bahamut I | Raids | 50 | 90 |
| 107 | the Final Coil of Bahamut - Turn 1 | l'Abîme de Bahamut I | Raids | 50 | 110 |
| 86 | Thok ast Thok (Hard) | Thok ast Thok (brutal) | Défis | 53 | — |
| 88 | the Limitless Blue (Hard) | L'Immensité bleue (brutal) | Défis | 57 | — |
| 134 | Containment Bay S1T7 | Unité de contention S1P7 | Défis | 60 | 190 |
| 183 | Containment Bay P1T6 | Unité de contention P1P6 | Défis | 60 | 220 |
| 223 | Containment Bay Z1T9 | Unité de contention Z1P9 | Défis | 60 | 235 |
| 112 | Alexander - The Fist of the Father | Alexander - Le Poing du Père | Raids | 60 | 170 |
| 136 | Alexander - The Fist of the Son | Alexander - Le Poing du Fils | Raids | 60 | 200 |
| 186 | Alexander - The Eyes of the Creator | Alexander - Les Yeux du Créateur | Raids | 60 | 230 |
| 252 | Deltascape V1.0 | Deltastice v1.0 | Raids | 70 | 295 |
| 286 | Sigmascape V1.0 | Sigmastice v1.0 | Raids | 70 | 325 |
| 587 | Alphascape V1.0 | Alphastice v1.0 | Raids | 70 | 355 |
| 285 | the Fractal Continuum (Hard) | le Continuum fractal (brutal) | Donjons | 70 | 310 |
| 584 | Saint Mocianne's Arboretum (Hard) | l'Arboretum Sainte-Mocianne (brutal) | Donjons | 70 | 340 |
| 653 | Eden's Gate: Resurrection | L'Éveil d'Éden - Résurrection | Raids | 80 | 425 |
| 715 | Eden's Verse: Fulmination | Les Accords d'Éden - Fulmination | Raids | 80 | 455 |
| 749 | Eden's Promise: Umbra | La Promesse d'Éden - Nuée | Raids | 80 | 485 |
| 808 | Asphodelos: The First Circle | Les Limbes du Pandæmonium - Parvis | Raids | 90 | 565 |
| 872 | Abyssos: The Fifth Circle | Le Purgatoire du Pandæmonium - Cages | Raids | 90 | 585 |
| 936 | Anabaseios: The Ninth Circle | Le Paradis du Pandæmonium - Métempsycose | Raids | 90 | 615 |
| 985 | AAC Light-heavyweight M1 | Poids mi-lourds CCA - match 1 | Raids | 100 | 685 |
| 1019 | AAC Cruiserweight M1 | Poids lourds-légers CCA - match 1 | Raids | 100 | 715 |
| 1068 | AAC Heavyweight M1 | Poids lourds CCA - match 1 | Raids | 100 | 745 |
| 735 | the Bozjan Southern Front | Front sud de Bozja | Garde-la-Reine | 71 | — |
| 778 | Zadnor | Hauts plateaux de Zadnor | Garde-la-Reine | 71 | — |
| 1018 | the Occult Crescent: South Horn | Île de Lunule méridionale | Île de Lunule | 100 | 690 |
| 283 | the Forbidden Land, Eureka Anemos | Eurêka Anemos | Eurêka | 70 | — |

## a-realm-reborn

A Realm Reborn. Noms relevés dans les notes de `.kb/game/extensions/a-realm-reborn/`.

### Quêtes (feuille `Quest`)

| id | Anglais | Français | Niv. | PNJ de départ | Lieu |
|---|---|---|---|---|---|
| 66695 | Primal Awakening | Une nouvelle menace | 50 | Urianger | Refuge des sables |
| 66849 | Another Turn in the Coil | Replongés dans l'abîme | 50 | Urianger | Refuge des sables |
| 65579 | Fragments of Truth | Réponses | 50 | Urianger | Refuge des sables |
| 66738 | Labyrinth of the Ancients | Le Dédale antique | 50 | G'raha Tia | Mor Dhona |
| 67010 | Syrcus Tower | La Tour de Syrcus | 50 | Rammbroes | Mor Dhona |
| 66030 | The World of Darkness | Le Monde des Ténèbres | 50 | Rammbroes | Mor Dhona |
| 66488 | In Pursuit of the Past | Le dragon du Vigile de Pierre | 41 | Alphinaud | Hautes terres du Coerthas central |
| 66753 | Peace for Thanalan | La révolte des cendres | 43 | Swift Ryder (*Swift*) | Ul'dah |
| 66788 | Seeking Solace | Un tour au Refuge | 42 | Vorsaile Heuloix | Gridania |
| 66856 | Highway Robbery | Un mystérieux vol de salpêtre | 41 | Trachraet | Limsa Lominsa |
| 66910 | They Came from the Deep | La menace des profondeurs | 44 | R'ashaht Rhiki | Limsa Lominsa |
| 67022 | A Bad Bladder | Qui sème le vent récolte des plumes | 1 | Scarlet | Gridania |
| 70058 | The Ultimate Weapon | L'ultime passe d'armes | 50 | Raubahn Aldynn (*Raubahn*) | Thanalan septentrional |
| 65781 | It's Probably Pirates | Les tréfonds de Sastasha | 15 | Baderon | Limsa Lominsa |
| 66213 | Fire in the Gloom | Les exaltés de Tam-Tara | 16 | Miounne (*Mother Miounne*) | Gridania |
| 66196 | Into a Copper Hell | Les révoltés de Clochecuivre | 17 | Momodi | Ul'dah |
| 65879 | Lord of the Inferno | L'épreuve des flammes | 20 | Minfilia | Refuge des sables |
| 66260 | Brotherly Love | La fugue de Claxio | 22 | Komuxio | Forêt de l'est |

### Missions (feuille `ContentFinderCondition`)

| id | Anglais | Français | Type | Niv. | IL min |
|---|---|---|---|---|---|
| 92 | the Labyrinth of the Ancients | la Tour de Cristal - Dédale antique | Raids | 50 | 50 |
| 102 | Syrcus Tower | la Tour de Cristal - Tour de Syrcus | Raids | 50 | 70 |
| 111 | the World of Darkness | la Tour de Cristal - Monde des Ténèbres | Raids | 50 | 90 |
| 2 | the Tam-Tara Deepcroft | l'Hypogée de Tam-Tara | Donjons | 16 | — |
| 3 | Copperbell Mines | les Mines de Clochecuivre | Donjons | 17 | — |
| 1 | the Thousand Maws of Toto-Rak | les Mille Gueules de Toto-Rak | Donjons | 24 | — |
| 6 | Haukke Manor | le Manoir des Haukke | Donjons | 28 | — |
| 8 | Brayflox's Longstop | le Bivouac de Brayflox | Donjons | 32 | — |
| 11 | the Stone Vigil | le Vigile de Pierre | Donjons | 41 | — |
| 16 | the Praetorium | le Praetorium | Donjons | 50 | 42 |
| 27 | Snowcloak | Manteneige | Donjons | 50 | 80 |
| 32 | the Keeper of the Lake | le Gardien du lac | Donjons | 50 | 90 |
| 56 | the Bowl of Embers | le Cratère des tisons | Défis | 20 | — |
| 57 | the Navel | le Nombril | Défis | 34 | — |
| 58 | the Howling Eye | Hurlœil | Défis | 44 | — |
| 84 | the Chrysalis | La Chrysalide | Défis | 50 | 90 |
| 9 | the Sunken Temple of Qarn | le Temple enseveli de Qarn | Donjons | 35 | — |
| 12 | Cutter's Cry | le Gouffre hurlant | Donjons | 38 | — |
| 13 | Dzemael Darkhold | la Forteresse de Dzemael | Donjons | 44 | — |
| 5 | the Aurum Vale | le Val d'Aurum | Donjons | 47 | — |
| 10 | the Wanderer's Palace | le Palais du Vagabond | Donjons | 50 | 45 |
| 14 | Amdapor Keep | le Château d'Amdapor | Donjons | 50 | 45 |
| 17 | Pharos Sirius | le Phare de Sirius | Donjons | 50 | 48 |

### Lieux (feuille `PlaceName`)

| id | Anglais | Français |
|---|---|---|
| 420 | Crystal Tower | Tour de Cristal |
| 52 | New Gridania | Nouvelle Gridania |
| 360 | Thornmarch | Lisière de ronces |
| 1334 | The Whorleater | Briseur de marées |
| 1363 | The Striking Tree | Arbre du jugement |
| 1399 | Akh Afah Amphitheatre | Amphithéâtre d'Akh Afah |
| 23 | The Black Shroud | Forêt de Sombrelinceul ; Sombrelinceul |
| 22 | La Noscea | Noscea |
| 63 | Coerthas Central Highlands | Hautes terres du Coerthas central |

## heavensward

Heavensward. Noms relevés dans les notes de `.kb/game/extensions/heavensward/`.

### Quêtes (feuille `Quest`)

| id | Anglais | Français | Niv. | PNJ de départ | Lieu |
|---|---|---|---|---|---|
| 67116 | Coming to Ishgard | Vers la sainte Cité | 50 | Alphinaud | Salle de réception |
| 67626 | Disarmed | Un danger mécanique | 60 | Slowfix | Idyllée |
| 67785 | Rearmed | Le petit monde de Roundrox | 60 | Roundrox | Arrière-pays dravanien |
| 67871 | The Coeurl and the Colossus | Un danger en accélération | 60 | Mide | Arrière-pays dravanien |
| 67741 | To Rule the Skies | À l'abordage ! | 60 | Utata | L'Écume des cieux d'Abalathia |
| 67821 | The Weeping City | Un défi à double enjeu | 60 | Stacia | L'Écume des cieux d'Abalathia |
| 67909 | Where Shadows Reign | L'armée des ombres | 60 | Stacia | L'Écume des cieux d'Abalathia |
| 67700 | Three Beaks to the Wind | À plumes et à fleurs | 50 | Sonu Vanu | L'Écume des cieux d'Abalathia |
| 67791 | The Naming of Vath | Le Vathe sans nom | 50 | conteur des Vathes (*Vath storyteller*) | Avant-pays dravanien |
| 67856 | Tricks and Stones | Les Mogdernisateurs célestes | 50 | maçon en colère (*seething stonemason*) | L'Écume des cieux de Dravania |
| 67152 | Lord of the Hive | Le Maître des lames | 53 | Ysayle | Avant-pays dravanien |
| 67153 | Mourn in Passing | Les cimes de Sohm Al | 53 | Alphinaud | Avant-pays dravanien |
| 67170 | Into the Aery | La colère du dragon | 55 | Estinien | Ishgard |
| 67176 | A Knight's Calling | Le devoir du chevalier | 57 | Hilda | Ishgard |
| 67183 | Bolt, Chain, and Island | La pêche à la baleine | 57 | Alphinaud | L'Écume des cieux d'Abalathia |
| 67196 | Forbidden Knowledge | Dépoussiérage de livres | 59 | Matoya | Caverne de Matoya |
| 67205 | Heavensward | Les yeux rivés au ciel | 60 | sphère de guidage (*guidance node*) | Azys Lla |

### Missions (feuille `ContentFinderCondition`)

| id | Anglais | Français | Type | Niv. | IL min |
|---|---|---|---|---|---|
| 120 | the Void Ark | l'Arche du néant | Raids | 60 | 175 |
| 168 | the Weeping City of Mhach | la Cité défendue de Mhach | Raids | 60 | 205 |
| 39 | the Aery | L'Aire | Donjons | 55 | 110 |
| 34 | the Vault | La Voûte | Donjons | 57 | 115 |
| 31 | the Great Gubal Library | la Grande bibliothèque de Gubal | Donjons | 59 | 120 |
| 38 | the Aetherochemical Research Facility | le Laboratoire de magismologie | Donjons | 60 | 142 |
| 141 | the Antitower | L'Antitour | Donjons | 60 | 180 |
| 219 | Baelsar's Wall | la Muraille de Baelsar | Donjons | 60 | 230 |
| 90 | the Singularity Reactor | le Réacteur de singularité | Défis | 60 | 142 |
| 169 | the Final Steps of Faith | la Dernière avancée de la Foi | Défis | 60 | 205 |
| 36 | the Dusk Vigil | le Vigile du Crépuscule | Donjons | 51 | 100 |
| 33 | Neverreap | Nalloncques | Donjons | 60 | 145 |
| 35 | the Fractal Continuum | Le Continuum fractal | Donjons | 60 | 145 |
| 41 | Saint Mocianne's Arboretum | l'Arboretum Sainte-Mocianne | Donjons | 60 | 170 |

### Lieux (feuille `PlaceName`)

| id | Anglais | Français |
|---|---|---|
| 2100 | The Sea of Clouds | L'Écume des cieux d'Abalathia |
| 2000 | The Dravanian Forelands | Avant-pays dravanien |
| 2002 | The Churning Mists | L'Écume des cieux de Dravania |
| 2151 | The Limitless Blue | L'Immensité bleue |
| 2300 | Foundation | Ishgard - L'Assise |
| 2301 | The Pillars | Ishgard - Les Contreforts |
| 2200 | Coerthas Western Highlands | Hautes terres du Coerthas occidental |
| 2001 | The Dravanian Hinterlands | Arrière-pays dravanien |
| 2082 | Idyllshire | Idyllée |

## stormblood

Stormblood. Noms relevés dans les notes de `.kb/game/extensions/stormblood/`.

### Quêtes (feuille `Quest`)

| id | Anglais | Français | Niv. | PNJ de départ | Lieu |
|---|---|---|---|---|---|
| 70058 | The Ultimate Weapon | L'ultime passe d'armes | 50 | Raubahn Aldynn (*Raubahn*) | Thanalan septentrional |
| 68465 | Into the Deltascape | Que le test commence | 70 | Cid | Fissure interdimensionnelle |
| 68568 | No Slowing Down | Attention au déraillement | 70 | Cid | Fissure interdimensionnelle |
| 68690 | In the Beginning, There Was Chaos | Dernier appel | 70 | Jessie | L'Étendue de Rhalgr |
| 68540 | A City Fallen | La Cité royale de Rabanastre | 70 | Ramza bas Lexentale | Kugane |
| 68628 | Annihilation | La lumière au bout du monde | 70 | Jenomis cen Lexentale | Kugane |
| 68725 | The City of Lost Angels | L'ange du monastère | 70 | Jenomis cen Lexentale | Kugane |
| 68509 | Heaven-sent | Kami miniature | 60 | pêcheur inquiet (*vexed villager*) | Mer de Rubis |
| 68572 | Brooding Broodmother | Les garde-frontières de la Velodyna | 60 | M'rahz Nunh | Les Marges |
| 68633 | One Size Fits All | Tenue de fête exigée | 60 | Seigetsu (*Seigetsu the Enlightened*) | Steppe d'Azim |
| 67982 | Beyond the Great Wall | Au-delà de la muraille | 60 | Alphinaud | Refuge des roches |
| 68005 | Not without Incident | Une grande traversée | 61 | Lyse | Mor Dhona |
| 68025 | The Lord of the Revel | Que la fête commence | 63 | Alisaie | Mer de Rubis |
| 68043 | In the Footsteps of Bardam the Brave | La Force de Bardam | 65 | Hien | Steppe d'Azim |

### Missions (feuille `ContentFinderCondition`)

| id | Anglais | Français | Type | Niv. | IL min |
|---|---|---|---|---|---|
| 281 | the Royal City of Rabanastre | la Cité royale de Rabanastre | Raids | 70 | 305 |
| 550 | the Ridorana Lighthouse | le Phare de Ridorana | Raids | 70 | 335 |
| 636 | the Orbonne Monastery | le Monastère d'Orbonne | Raids | 70 | 365 |
| 238 | the Sirensong Sea | la Mer du Chant des sirènes | Donjons | 61 | 240 |
| 240 | Bardam's Mettle | la Force de Bardam | Donjons | 65 | 250 |
| 241 | Doma Castle | le Château de Doma | Donjons | 67 | 255 |
| 279 | the Drowned City of Skalla | la Cité engloutie de Skalla | Donjons | 70 | 300 |
| 585 | the Burn | L'Escarre | Donjons | 70 | 340 |
| 611 | the Ghimlyt Dark | Les Ténèbres de Ghimlyt | Donjons | 70 | 360 |
| 243 | the Pool of Tribute | la Crique aux tributs | Défis | 63 | — |
| 263 | Emanation | Émanation | Défis | 67 | — |
| 239 | the Royal Menagerie | la Ménagerie royale | Défis | 70 | 280 |
| 235 | Shisui of the Violet Tides | le Palais aux Marées violettes | Donjons | 63 | 245 |
| 262 | Kugane Castle | le Château de Kugane | Donjons | 70 | 280 |
| 236 | the Temple of the Fist | le Temple du Poing | Donjons | 70 | 280 |
| 284 | Hells' Lid | le Couvercle des enfers | Donjons | 70 | 310 |
| 285 | the Fractal Continuum (Hard) | le Continuum fractal (brutal) | Donjons | 70 | 310 |
| 536 | the Swallow's Compass | le Compas de l'Hirondelle | Donjons | 70 | 330 |
| 584 | Saint Mocianne's Arboretum (Hard) | l'Arboretum Sainte-Mocianne (brutal) | Donjons | 70 | 340 |
| 290 | the Jade Stoa | la Clairière de Jade | Défis | 70 | 325 |
| 474 | the Great Hunt | Chasse au Rathalos | Défis | 70 | 320 |
| 596 | Hells' Kier | le Nid des Lamentations | Défis | 70 | 355 |
| 637 | the Wreath of Snakes | l'Îlot des Amertumes | Défis | 70 | 365 |
| 595 | Kugane Ohashi | le Pont Ohashi | Défis | 70 | 365 |

### Lieux (feuille `PlaceName`)

| id | Anglais | Français |
|---|---|---|
| 2278 | Deltascape | Deltastice |
| 2409 | The Ruby Sea | Mer de Rubis |
| 2406 | The Fringes | Les Marges |
| 2411 | The Azim Steppe | Steppe d'Azim |
| 2403 | Rhalgr's Reach | L'Étendue de Rhalgr |
| 2407 | The Peaks | Les Pics |
| 2408 | The Lochs | Les Lacs |
| 2507 | The Doman Enclave | Quartier enclavé de Doma |

## shadowbringers

Shadowbringers. Noms relevés dans les notes de `.kb/game/extensions/shadowbringers/`.

### Quêtes (feuille `Quest`)

| id | Anglais | Français | Niv. | PNJ de départ | Lieu |
|---|---|---|---|---|---|
| 68792 | Deploy the Core | Conquérir le Cœur | 80 | Ryne | Le Grand Vide |
| 69324 | Blood and Thunder | Tonnerre sur la plaine | 80 | Gaïa (*Gaia*) | Le Grand Vide |
| 69512 | Fear of the Dark | Nuage à l'horizon | 80 | Gaïa (*Gaia*) | Le Grand Vide |
| 68791 | In the Middle of Nowhere | Le vrai visage du premier reflet | 80 | soldat zélé (*anxious Crystarium guard*) | Cristarium |
| 69254 | On the Threshold | Panique mécanique | 80 | porion nain (*dig site chief*) | Kholusia |
| 69489 | Everything You Know Is Wrong | Le réveil de 2P | 80 | Anogg | Entrée des ruines mécaniques |
| 69571 | Brave New World | Créatures ennemies | 80 | porion nain (*dig site chief*) | Base militaire des Pantins |
| 69253 | A Scandal in Komra | C'est tombé du chariot ! | 80 | Nain colporteur de rumeurs (*gossipy dwarf*) | Kholusia |
| 69219 | Manic Pixie Dream Realm | Entre rêve et réalité | 70 | Pixie rose (*pink pixie*) | Cristarium |
| 69330 | The Stewards of Note | Qui qui qui sont les Qitari ? | 70 | mère inquiète (*concerned mother*) | Rak'tika |
| 69432 | It's Dwarfin' Time | Révolution motorisée | 70 | Nain insouciant (*affable townsdwarf*) | Kholusia |
| 69370 | Hail to the Queen | La relique perdue | 80 | Keiten | Kugane |
| 69620 | A New Playing Field | Les plateaux naufragés | 71 | Marsak | Gangos |
| 69286 | One Final Journey | L'amour d'une mère | 80 | F'lhaminn | Mor Dhona |
| 68020 | In Soroban We Trust | Plongée dans les fonds marins | 63 | Soroban | Mer de Rubis |
| 68815 | The Syrcus Trench | La traversée | 70 | Tataru | Refuge des roches |
| 68836 | The Lightwardens | Un grand purgateur à Grand-Lac | 71 | exarque du Cristal (*Crystal Exarch*) | L'Observatoire |
| 68848 | The Key to the Castle | Ne pas toucher | 73 | Sul Uin | Il Mheg |
| 68856 | Acht-la Ormh Inn | Passation de pouvoir | 73 | Seto | Il Mheg |
| 68876 | The Burden of Knowledge | L'Enchevêtrement des Qitari | 75 | Almet | Rak'tika |
| 69157 | A Fresh Start | Le Puits de Malikah | 77 | Ryne | Amh Araeng |
| 69179 | Extinguishing the Last Light | Le dernier grand purgateur | 79 | Chai-Nuzz | Kholusia |
| 69186 | The Light of Inspiration | Un visage connu ? | 79 | Y'shtola | La Tempête |
| 69190 | Shadowbringers | Porteurs d'ombre | 80 | Alisaie | La Tempête |

### Missions (feuille `ContentFinderCondition`)

| id | Anglais | Français | Type | Niv. | IL min |
|---|---|---|---|---|---|
| 735 | the Bozjan Southern Front | Front sud de Bozja | Garde-la-Reine | 71 | — |
| 778 | Zadnor | Hauts plateaux de Zadnor | Garde-la-Reine | 71 | — |
| 700 | the Copied Factory | La réplique de l'usine désaffectée | Raids | 80 | 435 |
| 736 | the Puppets' Bunker | La base militaire des Pantins | Raids | 80 | 465 |
| 779 | the Tower at Paradigm's Breach | La tour de la Contingence | Raids | 80 | 495 |
| 676 | Holminster Switch | Holminster | Donjons | 71 | 370 |
| 651 | the Qitana Ravel | L'Enchevêtrement des Qitari | Donjons | 75 | 380 |
| 656 | Malikah's Well | le Puits de Malikah | Donjons | 77 | 385 |
| 659 | Mt. Gulg | Mont Gulg | Donjons | 79 | 390 |
| 652 | Amaurot | Amaurote | Donjons | 80 | 410 |
| 692 | the Grand Cosmos | le Cosmos coruscant | Donjons | 80 | 430 |
| 714 | Anamnesis Anyder | Anamnesis Anydre | Donjons | 80 | 440 |
| 737 | the Heroes' Gauntlet | La Traversée de Norvrandt | Donjons | 80 | 460 |
| 746 | Matoya's Relict | l'Atelier abandonné de Matoya | Donjons | 80 | 470 |
| 777 | Paglth'an | La grande prairie de Paglth'an | Donjons | 80 | 490 |
| 657 | the Dancing Plague | la Valse du Monarque | Défis | 73 | — |
| 666 | the Crown of the Immaculate | La Couronne de l'Immaculé | Défis | 79 | — |
| 687 | the Dying Gasp | le Râle de l'Agonie | Défis | 80 | 410 |
| 738 | the Seat of Sacrifice | Le Trône du Sacrifice | Défis | 80 | 465 |
| 655 | the Twinning | La Macle de Syrcus | Donjons | 80 | 410 |
| 661 | Akadaemia Anyder | Akadaemia Anydre | Donjons | 80 | 410 |
| 717 | Cinder Drift | Les Nuées de Brandons | Défis | 80 | 455 |
| 781 | the Cloud Deck | Le Tillac des Cirrus | Défis | 80 | 495 |

### Lieux (feuille `PlaceName`)

| id | Anglais | Français |
|---|---|---|
| 2408 | The Lochs | Les Lacs |
| 2300 | Foundation | Ishgard - L'Assise |
| 2953 | Lakeland | Grand-Lac |
| 2957 | The Rak'tika Greatwood | Rak'tika |

## endwalker

Endwalker. Noms relevés dans les notes de `.kb/game/extensions/endwalker/`.

### Quêtes (feuille `Quest`)

| id | Anglais | Français | Niv. | PNJ de départ | Lieu |
|---|---|---|---|---|---|
| 69644 | Far from Free | Paix à deux vitesses | 85 | attaché militaire d'Ala Mhigo (*Ala Mhigan delegate*) | Radz-at-Han |
| 70081 | Hippos Born to Run | Hippos dans la poussière | 80 | Kancana | Thavnair |
| 70137 | The Café at the End of the Universe | яÉmιni§c∈ηcε 0001 : t∈Rяe§  fεrTiL∑s | 80 | Jammingway | Ultima Thulé |
| 70217 | Must Be Dreaming(way) | Rêves partis ! | 80 | Dreamingway | Vieille Sharlayan |
| 70000 | Endwalker | Arpenteur des finitudes | 90 | Alphinaud | Ultima Thulé |
| 70179 | Seeking Sanctuary | Départ pour une vie de rêve ! | 1 | nouvel employé de la Tarufacture (*clueless crier*) | Vieille Sharlayan |
| 70011 | The Crystal from Beyond | “Tous les démons” | 90 | Nemjiji | Vieille Sharlayan |
| 70171 | An Unwelcome Visitor | Retour à la case prison | 90 | Claudien | Le Labyrinthos |
| 70292 | Eater of Souls | Le dévoreur d'âmes | 90 | Ruissenaud | Le Labyrinthos |
| 70072 | A Mission in Mor Dhona | Le monde chimérique | 90 | membre des Élèves de Baldesion (*fresh-faced Student*) | Vieille Sharlayan |
| 70074 | A Divine Dilemma | Le paradoxe du panthéon | 90 | Krile | Omphalos |
| 70203 | In Heavenly Company | Un voyage lapidaire | 90 | Menphina la Bien-aimante (*Menphina*) | Omphalos |
| 70188 | Make It a Manderville | Le secret ancestral des Manderville | 90 | domestique des Manderville (*House Manderville manservant*) | Radz-at-Han |
| 70199 | Delve into Myth | Le laboratoire secret | 81 | Koh Rabntah | Mor Dhona |
| 69715 | Perfect Specimens | La saison de l'élite | 90 | Northota | Vieille Sharlayan |
| 70115 | Bitter Snow | La bête venue du froid | 90 | Shirabaht | Radz-at-Han |
| 69893 | The Next Ship to Sail | Un pied devant l'autre | 80 | Alphinaud | Refuge des roches |
| 69913 | In the Dark of the Tower | La tour des fausses divinités | 81 | Krile | Vieille Sharlayan |
| 69931 | Gateway of the Gods | La porte des Dieux | 83 | Lucia | Garlemald |
| 69934 | The Martyr | La fin d'un long sommeil | 83 | chien nimbé de lumière (*lustrous dog*) | Mare Lamentorum |
| 69973 | Caging the Messenger | Le chercheur et l'oiseau | 87 | Hythlodaeus | Elpis |
| 69985 | Her Children, One and All | À tous mes enfants | 89 | Fourchenault | Le Labyrinthos |

### Missions (feuille `ContentFinderCondition`)

| id | Anglais | Français | Type | Niv. | IL min |
|---|---|---|---|---|---|
| 798 | Endwalker | Arpenteur des finitudes | Batailles de quête | 90 | — |
| 866 | Aglaia | Domaine divin - Aglaé | Raids | 90 | 565 |
| 911 | Euphrosyne | Domaine divin - Euphrosyne | Raids | 90 | 595 |
| 962 | Thaleia | Domaine divin - Thalie | Raids | 90 | 625 |
| 783 | the Tower of Zot | La tour de Zott | Donjons | 81 | 500 |
| 785 | the Tower of Babil | La tour de Babil | Donjons | 83 | 505 |
| 787 | Ktisis Hyperboreia | l'Hyperborée | Donjons | 87 | 515 |
| 786 | the Aitiascope | le Prisme de l'Aitia | Donjons | 89 | 520 |
| 792 | the Dead Ends | L'Issue aux Impasses | Donjons | 90 | 540 |
| 844 | Alzadaal's Legacy | Le legs d'Alzadaal | Donjons | 90 | 560 |
| 869 | the Fell Court of Troia | Le Château de Troïa | Donjons | 90 | 575 |
| 822 | the Aetherfont | L'île de Haam | Donjons | 90 | 605 |
| 823 | the Lunar Subterrane | Le Souterrain lunaire | Donjons | 90 | 620 |
| 794 | Smileton | Risette-sur-lune | Donjons | 90 | 540 |
| 784 | the Stigma Dreamscape | Rêve électrique de Stigma-4 | Donjons | 90 | 540 |
| 802 | the Dark Inside | Le Cratère des Martyrs | Défis | 83 | — |
| 790 | the Mothercrystal | Le Cristal-mère | Défis | 89 | — |
| 796 | the Final Day | le Répons final | Défis | 90 | 540 |
| 870 | Storm's Crown | La Toison des tempêtes | Défis | 90 | 585 |
| 886 | Mount Ordeals | Le Mont du Supplice | Défis | 90 | 595 |
| 949 | the Voidcast Dais | La Chaire de l'Exilée | Défis | 90 | 615 |
| 964 | the Abyssal Fracture | La Fracture abyssale | Défis | 90 | 625 |

### Lieux (feuille `PlaceName`)

| id | Anglais | Français |
|---|---|---|
| 2529 | Eureka Orthos | Eurêka Orthos |
| 3708 | Labyrinthos | Le Labyrinthos |
| 3712 | Ultima Thule | Ultima Thulé |
| 3706 | Old Sharlayan | Vieille Sharlayan |

## dawntrail

Dawntrail. Noms relevés dans les notes de `.kb/game/extensions/dawntrail/`.

### Quêtes (feuille `Quest`)

| id | Anglais | Français | Niv. | PNJ de départ | Lieu |
|---|---|---|---|---|---|
| 70353 | Uncouth Customers | Sous la tutelle des totems | 90 | Br'uk Evu | Tuliyollal |
| 70496 | A New Challenger Appears | Le nouveau challenger de l'Arcadion | 100 | homme au chapeau de cow-boy (*stylish stranger*) | Solution Neuf |
| 70825 | Souls under Siege | Le mal rongeur d'âme | 100 | Yaana | Solution Neuf |
| 70971 | Feral Fandom | L'écho des fans | 100 | Yaana | Solution Neuf |
| 70769 | An Otherworldly Encounter | À la croisée des mondes | 100 | messager hoobigo (*Hoobigo messenger*) | Tuliyollal |
| 70862 | Dreams of Paradise | Dans la brume d'un rêve vieux de dix mille ans | 100 | messager de la Légion de l'Aurore (*Landsguard messenger*) | Tuliyollal |
| 71015 | The Hollow Promise | L'Aurarque du Néant | 100 | messager de la Légion de l'Aurore (*Landsguard messenger*) | Tuliyollal |
| 70729 | An Intrepid New Enterprise | Commerce d'un nouveau genre | 90 | Pelupelu vêtue de bleu (*blue-garbed Pelu*) | Tuliyollal |
| 70791 | Cultivating Hope | Un champ d'espoir | 90 | Gotoll Ja | Yak T'el |
| 70866 | Frosty Neighbors | Les esprits des neiges | 90 | Fahrafahr | Urqopacha |
| 70789 | A Cosmic Homecoming | Un projet d'envergure cosmique | 10 | Namingway | Vieille Sharlayan |
| 70000 | Endwalker | Arpenteur des finitudes | 90 | Alphinaud | Ultima Thulé |
| 70775 | Laying New Tracks | Nitowikwe et ses commandes spéciales | 90 | employée du chemin de fer (*railroad employee*) | Tuliyollal |
| 70996 | Taco Time | Tiisol Ja et ses commandes spéciales | 90 | Hhuki | Tuliyollal |
| 70396 | A New World to Explore | L'aurore d'une nouvelle aventure | 90 | Ojika Tsunjika | Vieille Sharlayan |
| 70415 | For All Turali | Pour le bien de tous | 91 | Wuk Lamat | Tuliyollal |
| 70427 | The High Luminary | Le grand chaman | 93 | Wuk Lamat | Urqopacha |
| 70430 | The Skyruin | Calamité déchaînée | 93 | Erenville | Urqopacha |
| 70445 | Road to the Golden City | Mystérieuse cité d'or | 95 | Ketenramm | Yak T'el |
| 70462 | All Aboard | Un train explosif | 97 | Wawlika | Shaaloani |
| 70481 | The Resilient Son | L'enfant prodige | 99 | Cahciua | L'Hoirie recouvrée |
| 70495 | Dawntrail | Le sentier de l'aurore | 100 | Wuk Lamat | La Mémoire vivante |
| 70786 | Crossroads | Au seuil de l'inconnu | 100 | Wuk Lamat | Shaaloani |
| 70842 | Seekers of Eternity | Explorateurs de l'éternité | 100 | Sphene | Solution Neuf |
| 70909 | The Promise of Tomorrow | La promesse de demain | 100 | Shale | Le Repaire |
| 70970 | Into the Mist | Voyage au bout de la brume | 100 | Krile | Tréno |
| 71010 | Trail to the Heavens | Le chemin vers le lointain | 100 | Alphinaud | Mare Lamentorum |

### Missions (feuille `ContentFinderCondition`)

| id | Anglais | Français | Type | Niv. | IL min |
|---|---|---|---|---|---|
| 1015 | Jeuno: The First Walk | Jeuno - La première perambulation | Raids | 100 | 695 |
| 1058 | San d'Oria: The Second Walk | San d'Oria - La deuxième perambulation | Raids | 100 | 725 |
| 1117 | Windurst: The Third Walk | Windurst - La troisième perambulation | Raids | 100 | 755 |
| 798 | Endwalker | Arpenteur des finitudes | Batailles de quête | 90 | — |
| 826 | Ihuykatumu | La Remontée de l'Ihuykatumu | Donjons | 91 | 630 |
| 829 | the Skydeep Cenote | Le cénote des Cieux infinis | Donjons | 95 | 640 |
| 831 | Vanguard | L'Avant-garde | Donjons | 97 | 645 |
| 825 | Origenics | L'Origenèse | Donjons | 99 | 650 |
| 827 | Alexandria | Alexandrie | Donjons | 100 | 670 |
| 1008 | Yuweyawata Field Station | Le centre de recherche de Yuweyawata | Donjons | 100 | 690 |
| 1027 | the Underkeep | La Gardienne de l'Immémorial | Donjons | 100 | 705 |
| 1028 | the Meso Terminal | Le Mésoterminal | Donjons | 100 | 720 |
| 1064 | Mistwake | Le Sillage brumeux | Donjons | 100 | 735 |
| 1011 | the Clyteum | Le Clyteum | Donjons | 100 | 750 |
| 834 | Tender Valley | La Vallée des Pampas | Donjons | 100 | 670 |
| 981 | The Strayborough Deadwalk | Le Parc-aux-Errants | Donjons | 100 | 670 |
| 995 | Everkeep | Le Pinacle de l'Éternité | Défis | 99 | — |
| 984 | the Interphos | Interphos | Défis | 100 | 670 |
| 1030 | Recollection | Le Sanctuaire du Serment | Défis | 100 | 715 |
| 1061 | the Ageless Necropolis | La Nécropole intemporelle | Défis | 100 | 725 |
| 1076 | Hell on Rails | Le Convoi maléfique | Défis | 100 | 745 |
| 1115 | the Unmaking | L'Anticréation | Défis | 100 | 755 |
| 1043 | the Windward Wilds | Chasse à l'Arkveld Gardien | Défis | 100 | 725 |

### Lieux (feuille `PlaceName`)

| id | Anglais | Français |
|---|---|---|
| 4931 | The Occult Crescent | Île de Lunule |
| 5322 | Beastmaster | Dresseur |
| 5277 | Pilgrim's Traverse | Sanctuaire des pèlerins |
| 4509 | Heritage Found | L'Hoirie recouvrée |

## vocabulaire-et-donjons-sans-fond

Ajouts du 2026-12-28, après la première passe.

- « Vents éthérés » remplace « courants éthérés » dans les notes d'extensions (décision du propriétaire du 2026-12-28 : c'est le terme du jeu). L'ancien mot reste une fois entre parenthèses dans `a-realm-reborn/deblocages`, `heavensward/deblocages`, `heavensward/conseils` et `endwalker/deblocages`. Chaque mention a été relue.
- Déblocage d'Eurêka Orthos (`endwalker/deblocages`) et du Sanctuaire des pèlerins (`dawntrail/deblocages`) alignés sur `.kb/game/systemes/donjons-sans-fond/quand-les-debloquer.md` : PNJ, coordonnées et conditions (fin d'Endwalker, 50e sous-sol du Palais des morts). Cache des quêtes : 70199 *Delve into Myth* « Le laboratoire secret » niv. 81 ; 70941 *Pilgrimage of Light* « Pèlerinage de Lumière » niv. 91, Cristarium.
