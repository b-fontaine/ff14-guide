# Sources : exploration (opérations de terrain), reconstructions et armes reliques

Consulté le 2026-12-06, patch 7.58. Tout est reformulé. Étiquettes selon `.kb/CONVENTIONS.md`.

## Sources lues

- Console Games Wiki (https://ffxiv.consolegameswiki.com/wiki/<Page>), pages lues en entier (HTML converti en texte) le 2026-12-06 `[R]` : The Forbidden Land, Eureka ; Eureka Anemos / Pagos / Pyros / Hydatos ; Eureka FATEs ; Logos Actions ; Elemental Bonus ; The Baldesion Arsenal ; Eurekan Weapons ; Relic Weapons ; Bozjan Southern Front ; Resistance Rank ; Zadnor ; Castrum Lacus Litore ; Delubrum Reginae ; Resistance Weapons ; Occult Crescent ; Occult Crescent Quests ; Phantom Job ; Phantom Weapons ; Doman Enclave Reconstruction ; Ishgardian Restoration ; The Diadem ; The Firmament ; Skyrise Celebration ; Skybuilders' Scrips ; Cosmic Exploration ; Cosmic Tools ; Zodiac Weapons ; Anima Weapons ; Manderville Weapons ; Skysteel Tools ; Splendorous Tools ; Lucis Tools ; Hildibrand Adventures ; Leveling Guide ; pages de quêtes de déblocage (And We Shall Call it Eureka, Hail to the Queen, A New Playing Field, An Unexpected Proposal, The Weaponsmith of Legend, Up in Arms, Make It a Manderville, The Rise and Fall of Gentlemen, The Imperfect Gentleman, One Last Hurrah).
- XIVAPI v2 (https://v2.xivapi.com, `language=fr`, feuilles Quest, ENpcResident, Item, PlaceName, ContentFinderCondition, Addon, MKDSupportJob) : noms français officiels du jeu, étiquette `[O]`. Les noms d'objets, de quêtes, de PNJ et de lieux marqués `[O]` viennent de là.
- Rapport de recherche local : sources/recherche/2026-12-06-rapport-deep-research.md, constat A09 (Exploration cosmique) `[R]`.
- Dossier local : sources/ffxiv-base-de-connaissances.md (sections 2.2, 4.1, 4.2, 9.2) `[R]`.
- Icy Veins : non lu (illisible par fetch). Lodestone / Base de données d'Éorzéa FR : non consultés (XIVAPI utilisé à la place).
- Limite connue : le texte des pages du wiki ne contient pas les noms d'objets lorsqu'ils sont donnés par icône ; les quantités sans nom d'objet sont signalées dans les notes.

## noms-francais
- `[O]` Eurêka (Eurêka Anemos, Pagos, Pyros, Hydatos) ; Front sud de Bozja ; Hauts plateaux de Zadnor ; Delubrum Reginae (sadique pour Savage) ; Castrum Lacus Litore ; Le Dalriada ; Île de Lunule méridionale / septentrionale ; Ville fantôme ; Azurée (The Firmament) ; Le Diadème ; Quartier enclavé de Doma ; Glas des revenants (Revenant's Toll).
- `[O]` Termes d'interface : Niveau élémentaire, Niveau de savoir, Pts de faits d'armes (mettle), Rang de résistant(e), actions oubliées (lost actions), affrontement crucial (critical engagement), escarmouche, Actions Logos, job de soutien (phantom job), Missions cosmiques, Reconstruction d'Ishgard, Reconstruction du quartier enclavé, Assignat d'Azurée (skybuilders' scrip), Cristal bozjien, Mémoquartz allagois poétique / mathématique / mnémonique.
- `[O]` Jobs de soutien : Freelance, Paladin, Berserker, Moine, Rôdeur, Samouraï, Barde, Géomancien, Chronomancien, Artilleur, Alchimiste, Devin, Voleur, Chevalier mage, Gladiateur, Danseur, Ninja, Mage blanc, Mage noir, Chevalier dragon, Invocateur, Mage bleu, Mage rouge, Nécromancien (tous suivis de « fantôme »).
- `[?]` Arsenal de Baldesion (The Baldesion Arsenal) : nom français absent des feuilles interrogées. Tour fourchue (The Forked Tower) : seul « Tour fourchue de la Magie (extrême) » est confirmé `[O]`.

## zones-exploration
- Eureka : niveau 70, élémentaire ; Bozja et Zadnor : niveau 80 synchronisé, niveaux 71+ ; Occult Crescent : niveau 100, moyenne de niveau d'objet 690 minimum. `[R]`
- Occult Crescent « reprend des aspects d'Eureka et de Bozja » ; ne sert pas à monter de niveau ; Bozja sert à monter de 71 à 90 ; Zadnor et Bozja « moins utiles dans les 80 ». `[R]`
- Party Finder désactivé dans Eureka, Bozja et Occult Crescent ; groupes jusqu'à 8, 144 joueurs (Eureka), 72 (Bozja, Zadnor, Occult Crescent). `[R]`

## eureka
- Quête « And We Shall Call it Eureka » (O : « Eurêka, l'île mystérieuse »), Galiena, Rhalgr's Reach X:9.8 Y:12.5, niveau 70, exige la quête d'épopée Stormblood. Entrée : Rodney, Kugane X:8.5 Y:14.2. Gils de récompense 2 000. `[R]`
- Quatre zones, chacune débloquée par l'achèvement de la précédente : Anemos (4.25, niveau élémentaire 1-20, sync 20), Pagos (4.36, 20-35), Pyros (4.45, 35-50), Hydatos (4.55, 50-60). Arsenal de Baldesion (4.55) à l'intérieur d'Hydatos, niveau élémentaire 60, jusqu'à 56 joueurs, 25 minutes. Limite de temps 180 minutes par zone ; synchro de niveau d'objet 300. `[R]`
- Niveau élémentaire partagé par tous les jobs, conservé entre les visites ; la progression d'XP de job n'existe pas ; effet de l'Écho +150 %. Perte d'XP élémentaire à la mort sauf relevé sous 10 minutes ; pas de perte jusqu'au niveau 5. `[R]`
- Magia board : six éléments, jusqu'à 7 magicites (5 par élément) ; premiers cinq emplacements via l'histoire d'Anemos, 6e via trois butins de Pyros (Lamebrix's Dice, Ying-Yang's Tissue, Skoll's Claw), 7e via trois butins d'Hydatos (Molech's Horn, Goldemar's Horn, Ceto's Claw). Commandes /magiaattack, /magiadefense, /magiaauto. `[R]`
- Roue des éléments : un élément est fort contre celui situé deux crans plus loin dans le sens horaire. Tableau : ennemi foudre : attaque terre, défense foudre ; feu : vent / feu ; eau : foudre / eau ; glace : feu / glace ; terre : eau / terre ; vent : glace / vent. `[R]`
- Bonus passifs à Pyros et Hydatos : vent = esquive, feu = dégâts, glace = PV, foudre = immunité à la paralysie, eau = immunité à l'étourdissement, terre = immunité au poids. `[R]`
- Monstres notoires : tuer assez de monstres d'un type précis, 5 niveaux sous soi, fait apparaître le NM ; délai de réapparition 2 h réelles par instance ; santé adaptée au nombre de joueurs ; XP élémentaire, cristaux, coffres, mémoquartz poétiques. Liste (niveau, NM) : Anemos 1 Sabotender Corrido … 20 Pazuzu ; Pagos 20 The Snow Queen … 35 Louhi, Copycat Cassie ; Pyros 35 Leucosia … 50 Penthesilea, Skoll ; Hydatos 50 Khalamari … 60 Provenance Watcher, Ovni ; la FATE « The Baldesion Arsenal: Expedition Support » (Tristitia) n'apparaît que pendant un passage de l'Arsenal. Aux niveaux 20, 35 et 50, plusieurs NM partagent le niveau. `[R]`
- Logos : 56 actions Logos synthétisées à partir de « mnemes » (logogrammes identifiés par Drake) ; disponibles à Pyros, Hydatos, Arsenal ; actions utilisables comme actions de mission ; Eureka weapons exigent 10, 20, 30 actions uniques ; Elemental Armor 50 puis 56. `[R]`
- Arsenal de Baldesion : « Savage », entrée par Hydatos après l'histoire d'Eureka ; ennemis principaux : Art et Owain, Raiden, Absolute Virtue, Proto Ozma ; butin : fragments d'Eurêka pour Physeos, matériaux pour l'armure. `[R]`
- Traitement de l'accès actuel : jusqu'à 8 en groupe ou seul ; activité actuelle des serveurs non mesurée `[?]`.

## bozja
- Déblocage Save the Queen : quête « Hail to the Queen » (O : « La relique perdue »), Keiten, Kugane X:12.2 Y:12.3, niveau 80 ; exige Shadowbringers et « The City of Lost Angels » (O : « L'ange du monastère »). Hub : Gangos (accès par le quai ou l'éthérite du Quartier enclavé de Doma) ; Sjeros fait entrer à Gangos X:5.5 Y:5.4. `[R]`
- Front sud de Bozja : quête « Where Eagles Nest » (O : « Opération Aire des aigles »), Marsak, Gangos X:6.4 Y:5.7, niveau 80 ; exige « Vows of Virtue, Deeds of Cruelty », « The Bozja Incident » et « Fire in the Forge » ; patch 5.35 ; entrée niveau 71+, synchronisé niveau 80, objets niveau 430 fixes ; 72 joueurs, groupes de 8. `[R]`
- Zadnor : quête « A New Playing Field » (O : « Les plateaux naufragés »), Marsak, Gangos ; exige « Futures Rewritten » et « Fit for a Queen » ; patch 5.55 ; mêmes règles. `[R]`
- Pts de faits d'armes (mettle) gagnés dans escarmouches et affrontements cruciaux ; plafond 25 870 000 ; rang de résistant 1 à 25 (rang 2 : 300 ; 3 : 1 100 ; 5 : 3 800 ; 8 : 32 000 ; 10 : 78 000 ; 15 : 703 200 ; 20 : 6 163 000 ; 25 : 25 870 000, cumulés). Perte de mettle en cas de défaite à partir du rang 5. Rang 5 : Old Bozja ; rang 8 : Alermuc Climb ; rang 10 : Castrum ; rang 15 : Delubrum Reginae (Savage) ; rang 18 : Western Plateau (Zadnor) ; rang 22 : Northern Plateau ; rang 25 : The Dalriada. `[R]`
- Actions perdues : débloquées au rang 2 ; fragments oubliés à faire appareiller par l'appraiser d'Utya's Aegis X:15.2 Y:29.7 ; stock de 200 par action ; holster limité ; 10 sets. `[R]` (O : « actions oubliées »).
- Affrontements cruciaux : inscription 1 minute, préparation 2 minutes ; participation limitée ; priorité par butin ou par cristaux bozjiens (Resistance quartermaster, Utya's Aegis X:14.2 Y:29.6). `[R]`
- Castrum Lacus Litore : niveau 80, 20 minutes, rang 10 et quête « The Lady of Blades » ; réapparaît toutes les 60 minutes (réduites de 5 par affrontement) ; 500 mémoquartz poétiques. Delubrum Reginae : 24 joueurs, 400 mémoquartz poétiques, quête « Fit for a Queen », patch 5.45 ; son mode sadique est réservé aux groupes préformés. `[R]`
- Leveling : XP au niveau du job de 71 à 80, XP fixe à partir du niveau 81 ; « falls off in the 80s » ; Bozja et Zadnor « bien plus populaires qu'Eureka Orthos » pour monter de 71 à 90. `[R]` Leveling Guide.
- Delubrum Reginae non populaire depuis la 6.0, file à 10 minutes. `[R]`

## ile-de-lunule
- Occult Crescent = Île de Lunule `[O]` ; patch 7.25 (2025-05-27) ; niveau 100 ; North Horn ajouté en 7.55 (2026-07-28), niveau de savoir porté à 40, 8 jobs de soutien. `[R]`
- Déblocage : « One Last Hurrah » (O : « La dernière aventure de Ketenramm »), messager de l'expédition, Tuliyollal X:17.1 Y:11.8, niveau 100, exige Dawntrail ; Ville fantôme ; « Unfamiliar Territory » (O : « Un familier peu familier ») ouvre South Horn ; « Occult Reunion » (O : « Retour au croissant ») ouvre North Horn. Entrée : niveau d'objet moyen 690 minimum ; synchro 700 ; équipement Neo Kingdom (achat contre sacs de noix, Ryubool Ja, Tuliyollal X:13.9 Y:13.5). `[R]`
- Niveau de savoir : South Horn synchro 20 ; North Horn double le savoir des FATE et des Critical Encounters ; écart de niveau : +3 niveaux = 55 % de dégâts infligés et 450 % de dégâts subis ; table d'XP de 100 (niv. 1) à 1 770 800 (niv. 39). `[R]`
- 24 jobs de soutien, un par défaut (Freelance) puis trois par quête « New Job, Old Tricks » (O : « S.O.S. jobs fantômes ») : Paladin, Moine, Barde ; autres par éclats d'âme achetés (par exemple Voleur 1 600 monnaies auprès de l'Expedition Antiquarian, South Horn X:38.1 Y:7.0) ou butin d'affrontements ; patch 7.25 : 13 jobs ; 7.4 : Gladiateur, Danseur, Chevalier mage ; 7.55 : Ninja, Mage noir, Mage blanc, Chevalier dragon, Invocateur, Nécromancien, Mage bleu, Mage rouge. Chaque job maîtrisé donne un cumul permanent « Phantom Mastery ». `[R]`
- Rencontres : FATE (boss ou vagues avec Persistent Pot), Critical Encounters (arène fermée, timer de 3 minutes), chaînes d'XP (jusqu'à 30), coffres bronze/argent/or, Happy Bunny ; pas de Party Finder. `[R]`
- Forked Tower : Blood (South Horn, 24-48 joueurs, difficile) ; Magic (North Horn, normal, 1-48, nécessaire à l'histoire) ; Magic (Extreme) (alliance préformée, 12-48). `[R]` Obtenir l'histoire : la page n'indique pas explicitement la fin de l'épopée du contenu `[?]`.
- Monnaies : Enlightenment Silver/Gold Pieces (South Horn) et Obols (North Horn), plafond 9 999 chacune. `[R]`

## reconstruction-doma
- Quête « Precious Reclamation » (O : « Le grand rapatriement »), Kozakura, Quartier enclavé de Doma X:5.5 Y:5.7, niveau 70 ; exige « Elation and Trepidation » (O : « Entre joie et douleur »). Puis « A Thousand and One Farewells » (O : « Derniers au revoir » ; exige les quêtes de la guilde d'aventuriers domienne jusqu'à « Short Arms of the Law ») puis « It Takes an Enclave » (O : « Un quartier à rebâtir ») débloque la reconstruction. `[R]`
- Dons : panier de dons au Shazenkai ; gratification 120 % de la valeur de revente, jusqu'à 200 % ; budget hebdomadaire 20 000 gils, jusqu'à 40 000 ; réinitialisation le mardi à 8 h (fuseau non précisé par le wiki ; le reset hebdomadaire du jeu est le mardi 8 h UTC) ; 34 étapes de 5 000 à 270 000 gils, dont la première phase s'achève à 120 000 (le don au-delà exige « Emissary of the Dawn »). Vingt étapes de reconstruction visuelles. Boîte de récupération des 100 derniers objets. `[R]`
- Récompenses : vendeur d'objets du Quartier enclavé dès 110 000 gils donnés ; hauts faits Bio-Doma I à V, Philanthropist ; haori Yanxian merchant. `[R]`
- Particularité : « peut encore être vécu par les nouveaux joueurs au rythme prévu » grâce au plafond hebdomadaire ; objets suggérés pour le don : pièces allagoises des expéditions de servants, demi-matéria claire d'Eurêka. `[R]`
- Durée estimée de bout en bout : calcul maison à partir des budgets (environ 12 semaines) `[?]`.

## restauration-ishgard
- Quête « Towards the Firmament » (O : « Un avenir couleur azur »), Recruitment Notice, Foundation X:9.7 Y:11.5, niveau 60 ; exige « Litany of Peace ». PNJ de l'Azurée : Aurvael X:10.8 Y:14.0, Potkin X:12.2 Y:14.6 (dépôt des objets artisanaux), Flotpassant X:10.8 Y:14.0 (approbation des matériaux), Enie X:12.0 Y:14.0 (boutique d'assignats). `[R]`
- Disciples de la main et de la terre niveau 20 et plus ; recettes de niveaux 20, 40, 60, 70, 80 ; XP plafonnée à 1 000 par objet après le niveau 80 ; objets de grade 4 seuls rentables. Les produits sont toujours des objets collectionnables. Concurrencé par l'exploration cosmique (7.21) mais exige moins de progression d'épopée et reste ouvert à l'essai gratuit. `[R]`
- Diadème : excursion de récolte niveau 10, 5.21, entrée par l'Azurée X:10.8 Y:14.0, 180 minutes ; ouvert aux Mineurs, Botanistes et Pêcheurs. `[R]`
- Fêtes (Skyrise Celebration) : patch 5.5 ; cycles de 24 heures, 12 fêtes toutes les 2 heures, puis 1 à 2 jours de pause ; cinq types (A Twist of Fête, Made of Softer Stuff, Shear-a-Yak, Toy Hunter, Presents of Mind) ; XP de 1 % du niveau pour les artisans et récolteurs. `[R]`
- Assignats d'Azurée : monnaie de dépôt ; boutique d'Enie ; certains objets d'anciennes versions du Diadème ; haut fait « Castle in the Sky » (monture Pteranodon). `[R]`
- Outils Skysteel : quête « Mislaid Plans » (O : « Un projet en acier trempé »), ingénieur de la manufacture, Foundation X:14.2 Y:12.5, niveau 80. `[R]`

## exploration-cosmique
- Déblocage (constat A09) : quête « A Cosmic Homecoming » (O : « Un projet d'envergure cosmique »), Namingway, Old Sharlayan X:12.6 Y:13.6, métier niveau 10+, épopée Endwalker terminée ; patch 7.21 (2025-04-22). `[R]` `[V]` (A09 et page wiki recoupés).
- Lieux : Sinus Ardorum (lune, 7.21), Phaenna (7.31, 2025-09-02), Oizys (7.41, 2026-01-27), Auxesia (7.51, 2026-06-02). Aucun autre lieu jusqu'à la 7.58 dans la page. `[R]`
- Missions cosmiques : reçues via l'exotablette ; rangs bronze/argent/or (x1, x4, x5 de récompenses de base) ; synchro de niveau ; niveaux 10 à 100 ; missions provisoires (séquentielles, météo/heure), critiques (alerte rouge, 20 minutes), maîtrise d'outil (Auxesia). Missions A EX/EX+ de niveau 100 plus difficiles. Opérations de robots (Mech Ops) toutes les 20 minutes ; ouvrages collectifs (FATE). `[R]`
- Monnaies : crédits cosmiques (Mesouaidonque), crédits de secteur par planète (Lunar, Phaenna, Oizys, Auxesia), jetons d'exploration (6 000 par monture : Cosmoboard, Cosmic Armored Weapon, Cosmic Predator), drone bits (Oizys, Auxesia ; 200 par module). `[R]`
- Outils cosmiques : coffre prototype offert par la première quête ; 19 étapes de niveau 10 / objets 10 à niveau 100 / objets 780 ; données de recherche par classe ; Researchingway X:21.1 Y:21.8 (Sinus Ardorum). `[R]`
- Rythme : objets fournis, pas besoin de matériaux ; « moins de 1 h pour 10 à 50 ; 15 à 25 % d'un niveau par mission après 50 ; 5 à 10 % après 90 » (source sources/game/artisanat.md). `[R]`

## reliques-general
- Chaque extension a sa série (Zodiaque : niveau 50 ; Anima : 60 ; Eureka : 70 ; Résistance : 80 ; Manderville : 90 ; Fantômes : 100) ; non destinées au combat sauf cas particuliers ; séries obtenues dans n'importe quel ordre, hormis le lien Zodiaque-Anima ; les nouveaux jobs n'ont pas de reliques anciennes. `[R]`
- Intérêt actuel : apparence, hauts faits, collection ; les armes Manderville et fantômes finales sont les meilleures de leur niveau ; les anciennes sont dépassées. `[R]`
- Évolution en 8.0 : mémoquartz de poétique supprimés (dossier 2.2) ; effet sur les reliques non annoncé `[?]`.

## armes-zodiaque
- Série niveau 50, patch Legacy ; neuf étapes : Zodiac (IL 80), Zenith (90), Atma (100), Animus (100), Novus (110), Nexus (115), Braves (125), Zeta (135). Départ : quête « The Weaponsmith of Legend » (O : « Le forgeron légendaire »), Nedrick Ironheart, Western Thanalan X:12.0 Y:14.3, niveau 50 ; exige « The Ultimate Weapon » ; ensuite « A Relic Reborn » par job chez Gerolt (North Shroud, X:30.2 Y:20.2). Exige Amdapor Keep. `[R]`
- Zenith : Furnace, trois Lymphes de Thavnair (20 poétiques chacune, Auriana, Mor Dhona). Atma : « Up in Arms » (O : « L'âme des armes »), 12 âtmas par FATE de La Noscea, Thanalan et Forêt noire avec 20 % de chance ; Jalzahn. Animus : « Trials of the Braves » (O : « Les Chroniques du zodiaque »), G'jusana, 9 livres à 100 poétiques. Novus : « Celestial Radiance » + « Star Light, Star Bright », Hubairtin, 75 alexandrite, 75 matérias infusées, 25 poétiques par encre. Nexus : « Mmmmmm, Soulglazed Relics » (O : « L'harmonisation des âmes »), lumière. Braves : « Wherefore Art Thou, Zodiac » (O : « Une idée de génie »), quatre sous-quêtes. Zeta : « Rise and Shine » (O : « L'heure du réveil »), Remon, 12 mahatmas à 50 poétiques. `[R]`
- Les remplaçants (replicas) s'achètent à Drake. `[R]`

## armes-anima
- Série niveau 60 : Animated (IL 170), Awoken (200), Anima (210), Hyperconductive (230), Reconditioned (240), Sharpened (260), Complete (270), Lux (275). Départ : « An Unexpected Proposal » (O : « De l'esprit des armes »), Rowena, Idyllshire X:5.7 Y:5.5, niveau 60, exige Heavensward ; puis « Soul without Life » (O : « Les cristaux d'Ardashir »). `[R]`
- Détail des étapes et des coûts : voir les notes ; sources de coûts : mémoquartz poétiques, sceaux de grande compagnie. `[R]`

## armes-eureka
- Série niveau 70, départ « Antiquated » (IL 290, quête de job niveau 70 de Stormblood, rachat à 1 000 gils chez le Calamity Salvager) ; chaîne : Antiquated, Anemos (IL 355), Elemental (370), Pyros (385), Eureka (405), Physeos (405 + bonus élémentaire). Détails des objets dans la note. `[R]`

## armes-resistance
- Série niveau 80 (5.25) : Resistance (485), Augmented (500), Recollection (500), Law's Order (510), Augmented Law's Order (515), Blade's (535). Départ : « Hail to the Queen » → « Path to the Past » → « The Bozja Incident » → « Fire in the Forge » ; Zlatan, Gangos. `[R]`
- Coûts : Resistance : 4 écailles ombrales de Thavnair (250 poétiques chacune) ; Augmented : 20 de chaque souvenir (tortured, sorrowful, harrowing) ; Recollection : 6 souvenirs amers ; Law's Order : 15 souvenirs détestables ; Augmented Law's Order : 15 reliques abandonnées ; Blade's : 15 cristaux du volcan émotionnel. `[R]`

## armes-manderville
- Série niveau 90 (6.25), quatre étapes : Manderville (615), Amazing (630), Majestic (645), Mandervillous (665) ; chaque étape = 3 objets à 500 mémoquartz poétiques, soit 1 500 par étape et 6 000 par arme complète ; vendeur Jubrunnah, Radz-at-Han X:12.2 Y:10.9. `[R]`
- Prérequis : épopée Endwalker et la chaîne Hildibrand entière, de « The Rise and Fall of Gentlemen » (Wymond, Ul'dah - Steps of Nald X:9.8 Y:8.7, niveau 50) à « The Imperfect Gentleman » (Hildibrand, Mare Lamentorum X:27.9 Y:35.7, niveau 90). Première arme : « Make It a Manderville » (O : « Le secret ancestral des Manderville »), domestique des Manderville, Radz-at-Han X:11.8 Y:11.2. Étapes suivantes liées aux quêtes Hildibrand « Generational Bonding », « Not from Around Here », « Gentlemen at Heart » (essai The Gilded Araya). `[R]`
- Hildibrand ARR → SB : base de connaissances section 9.2 `[R]`.

## armes-fantomes
- Série niveau 100 (7.25 à 7.55) : Penumbrae (745), Umbrae (760), Obscurum (775), Eclipticum (790), Occultum (795). PNJ : Lydirceil (quêtes), Dodokkuli X:6.7 Y:7.1 (échanges), Ermina X:6.9 Y:7.3 (mémoquartz mathématique → lunulite), Ville fantôme. Coûts : 1 500 mémoquartz mathématiques par étape répétable. `[R]`
- Détails : voir les notes. `[R]`

## outils
- Skysteel (niveau 80, 5.25) : cinq paliers après l'outil de base (455, 475, 485, 500, 510). Splendorous (niveau 90, 6.3-6.5) : « An Original Improvement », Chora-Zoi, Cristarium X:7.8 Y:11.4 ; paliers 590, 620, 625, 630, 635, 640. Cosmic Tools : 19 étapes de 10 à 780. Lucis Tools : niveau 50, Talan, Mor Dhona. `[R]`
