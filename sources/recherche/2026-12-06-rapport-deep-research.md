# Rapport de recherche approfondie — 2026-12-06 (patch 7.58)

Produit par le workflow deep-research : 5 angles de recherche, sources lues, chaque affirmation soumise à 3 vérificateurs contradictoires.

## Synthèse

Les 25 affirmations vérifiées (toutes 3-0) ne couvrent qu'une petite partie de la question : l'essai gratuit en 2026, la liste officielle des jobs et rôles, le déblocage du Rôdeur vipère, les Livraisons personnalisées, l'Exploration cosmique et, côté technique, XIVAPI v2 et le scraping du Lodestone. Fait saillant pour les nouveaux joueurs : l'essai gratuit va désormais jusqu'au niveau 80 (ARR, Heavensward, Stormblood, Shadowbringers, 18 jobs), sans limite de temps, avec un plafond de 300 000 gils et de fortes restrictions sociales et économiques ; les guides qui citent encore le niveau 70 sont périmés. Fait saillant technique : XIVAPI v2 n'a aucun endpoint Lodestone (ceux de la v1 sont hors service depuis fin 2023), donc l'état d'un personnage passe par un parseur auto-hébergé (nodestone, godestone, NetStone, lodestone-css-selectors). Rien n'a été confirmé sur la grande majorité du périmètre demandé (rotations, statistiques, artisanat/récolte, vents éthérés, systèmes à débloquer, contrôle parental, Universalis, FFLogs, OAuth, conditions d'utilisation de Square Enix) : ces volets restent à rechercher. Les noms français officiels n'ont en général pas été vérifiés sur le Lodestone FR.

## Affirmations vérifiées

### A01

[O] Essai gratuit (état avril 2026, patch ~7.5, relu le 2026-12-06) : jeu gratuit sans limite de temps jusqu'au niveau 80, couvrant quatre jeux (A Realm Reborn, Heavensward, Stormblood, Shadowbringers) avec jusqu'à 18 jobs. Au-delà du niveau 80 l'expérience ne progresse plus mais le contenu de niveau 80 reste accessible. Endwalker et Dawntrail sont exclus. Idée périmée : « essai jusqu'au niveau 70 / Stormblood ».

- Confiance : high ; vote : 3-0 (affirmations 0 et 1 fusionnées)
- Éléments : Page officielle : « Jouez GRATUITEMENT jusqu'au niveau 80 sans limite de temps grâce à l'essai gratuit ! », « Découvrez gratuitement quatre jeux acclamés par la critique ! », « Vous pouvez jouer jusqu'à 18 jobs différents gratuitement ». L'extension à Shadowbringers est datée du 28 avril 2026 par des résumés de presse tierce (articles non ouverts). Incohérence sur la page : sous un titre annonçant le niveau 80, une phrase dit encore que les classes et jobs d'ARR, Heavensward et Stormblood sont « jouables jusqu'au niveau 70 » ; texte vraisemblablement non mis à jour, non résolu.
- Sources :
  - https://freetrial.finalfantasyxiv.com/fr/
  - https://support.eu.square-enix.com/rule.php?id=5384&la=3&tag=freetrial
  - https://na.finalfantasyxiv.com/product/product_comparison

### A02

[O] Restrictions de l'essai gratuit (règles mises à jour le 27 avril 2026) : plafond de 300 000 gils par personnage ; pas de tableau des ventes, d'échanges entre joueurs, d'envoi de lettres par Mog postier ni de servants ; impossible de créer ou rejoindre une compagnie libre ; impossible de monter une équipe (on peut en rejoindre une sur invitation ou via l'outil de mission) ; impossible de créer une linkshell, y compris inter-Monde (on peut en rejoindre une sur invitation) ; pas de chat Crier / Hurler / Murmurer (/tell).

- Confiance : high ; vote : 3-0 (affirmations 2, 3, 5 et 6 fusionnées)
- Éléments : Deux pages officielles concordantes. Règles : « Les personnages de l'Essai connaissent une limite de 300 000 à la quantité de monnaie (gils) », « ne peuvent pas accéder au tableau des ventes », « ne peuvent ni rejoindre ni créer de compagnie libre », « ne peuvent pas monter une équipe ». Le tableau comparatif NA (« accurate as of April 2026 ») donne aussi 300 000 gils. Les règles interdisent également de créer ou rejoindre des équipes JcJ. Non tranché par le texte officiel : ce qu'il advient des gils gagnés une fois le plafond atteint. Pour les parents : l'absence de Murmurer/Crier/Hurler et d'échanges limite de fait les contacts non sollicités, mais ce n'est pas un contrôle parental.
- Sources :
  - https://support.eu.square-enix.com/rule.php?id=5384&la=3&tag=freetrial
  - https://freetrial.finalfantasyxiv.com/fr/
  - https://na.finalfantasyxiv.com/product/product_comparison

### A03

[O] Essai gratuit, comptes et personnages : jusqu'à 8 personnages par centre de données physique ; un seul compte d'essai par ID Square Enix, et seulement si cet ID n'a jamais été lié à une autre version du jeu.

- Confiance : high ; vote : 3-0 (affirmation 4)
- Éléments : « Les joueurs de l'Essai peuvent créer jusqu'à huit (8) personnages jouable par centre de données physique. » et « Un (1) seul compte dédié à l'Essai peut être enregistré par ID Square Enix n'ayant été lié à aucune autre version du jeu. » Des guides tiers parlent de « 8 personnages au total, un par Monde » : la limite d'un personnage par Monde n'a pas été vérifiée sur la page officielle.
- Sources :
  - https://support.eu.square-enix.com/rule.php?id=5384&la=3&tag=freetrial

### A04

[O] Guide des jobs officiel (bandeau « Updated for 7.5ier ») : 21 jobs de combat standards et 2 jobs restreints, en 5 rôles. Tank : Paladin, Guerrier (Warrior), Chevalier noir (Dark Knight), Pistosabreur (Gunbreaker). Soigneur : Mage blanc, Érudit (Scholar), Astromancien (Astrologian), Sage. DPS mêlée : Moine, Chevalier dragon (Dragoon), Ninja, Samouraï, Faucheur (Reaper), Rôdeur vipère (Viper). DPS physique à distance : Barde, Machiniste, Danseur. DPS magique à distance : Mage noir, Invocateur (Summoner), Mage rouge, Pictomancien (Pictomancer). Jobs restreints : Mage bleu (classé DPS magique) et Beastmaster (classé DPS mêlée, jouable depuis le patch 7.56, signalé le 8 septembre 2026).

- Confiance : high ; vote : 3-0 (affirmations 7 et 8 fusionnées)
- Éléments : La page NA liste exactement ces jobs (4+4+6+3+4 = 21) et marque « (Limited Job) » pour Beastmaster et Blue Mage uniquement. Le bandeau exact est « Updated for 7.5 ». Les noms français ci-dessus sont de la connaissance du modèle [M] : la page FR (fr.finalfantasyxiv.com/jobguide/battle/) n'a pas été relue, et le nom français de Beastmaster n'est pas vérifié. La date 7.56 pour Beastmaster vient de sources tierces (Icy Veins). Les jobs restreints n'ont pas d'actions de rôle et n'entrent pas dans les roulettes normales : le classement par rôle est une présentation, pas une parité.
- Sources :
  - https://na.finalfantasyxiv.com/jobguide/battle/

### A05

[O] Définitions officielles des rôles : le tank a beaucoup de PV, est formé à la défense et sert de bouclier au groupe ; le soigneur restaure les PV et peut aussi atténuer les dégâts, retirer les altérations et ressusciter ; le DPS mêlée attaque au contact et repose sur les combos et le placement ; le DPS physique à distance inflige des dégâts soutenus de loin et soutient ses alliés ; le DPS magique à distance est limité dans ses déplacements par les temps d'incantation mais excelle en dégâts explosifs (burst).

- Confiance : high ; vote : 3-0 (affirmation 9)
- Éléments : Citations de la page : « High in HP and trained in defense, a tank serves as the party's shield. », « Healers use restorative arts to mend wounded companions. », « Movement is restricted by casting times, but they excel at inflicting high burst damage. » Ce sont des résumés officiels d'une ligne, pas des conseils de jeu : bonnes pratiques, contraintes et entraînement par rôle ne sont pas couverts par les affirmations confirmées.
- Sources :
  - https://na.finalfantasyxiv.com/jobguide/battle/

<a id="A06"></a>
### A06

[R] Rôdeur vipère (Viper), patch 7.0 : DPS mêlée introduit avec Dawntrail, sans classe de base, commence au niveau 80. Déblocage : quête « Enter the Viper » auprès de la Worried Weaver à Ul'dah - Steps of Nald (Ul'dah - Faubourg de Nald), X:9.3 Y:9.2. Prérequis : posséder Dawntrail et avoir un Disciple de la guerre ou de la magie niveau 80 ou plus. Donc inaccessible en essai gratuit.

- Confiance : medium ; vote : 3-0 (affirmations 18, 19 et 20 fusionnées)
- Éléments : Console Games Wiki : « Speak to the Worried Weaver in Ul'dah - Steps of Nald (X:9.3, Y:9.2) to obtain the quest Enter the Viper. », « The player must have purchased the Dawntrail expansion and be a level 80 or higher Disciple of War or Magic. », « It is a Melee DPS job and does not have a base class. » Un résumé de recherche indique que la Base de données d'Éorzéa donne le même PNJ et les mêmes coordonnées, mais la page officielle n'a pas été ouverte. Noms français de la quête, du PNJ et du lieu non vérifiés [?]. Evercold 8.0 pourrait modifier le niveau requis. C'est le seul job dont le déblocage a été confirmé.
- Sources :
  - https://ffxiv.consolegameswiki.com/wiki/Viper
  - https://ffxiv.consolegameswiki.com/wiki/Enter_the_Viper

<a id="A07"></a>
### A07

[R] Livraisons personnalisées (Custom Deliveries), état de la page au patch 7.51 (édition du 5 octobre 2026) : 12 livraisons par semaine au total, 6 au maximum par client ; réinitialisation le mardi à 08:00 UTC (9 h en France l'hiver, 10 h l'été). Système introduit au patch 3.55a avec Zhloe Aliapoh (Idyllshire X:4.6 Y:6.7), débloqué par la quête de niveau 60 « Arms Wide Open » (Geimlona, Idyllshire, environ X:5.8 Y:7.0) ; prérequis en amont : « Inscrutable Tastes » (niveau 50, Morgayne, Ishgard - L'Assise / Foundation X:10.1 Y:10.4), puis « Go West, Craftsman ».

- Confiance : medium ; vote : 3-0 (affirmations 21 et 22 fusionnées)
- Éléments : « Each player is limited to a total of 12 delivery allowances per week, and no more than 6 deliveries per NPC per week. » et « Eligibility for deliveries will be reset every Tuesday at 12:00 a.m. (PST). » (soit 08:00 UTC). « Custom Deliveries were first introduced with Zhloe Aliapoh in patch 3.55a. » La page liste aussi l'épopée « A Great New Nation » comme prérequis. Source unique (wiki communautaire, pages recoupées entre elles), aucune note de patch officielle consultée ; non revérifié pour 7.55 à 7.58. Noms français des quêtes non vérifiés.
- Sources :
  - https://ffxiv.consolegameswiki.com/wiki/Custom_Deliveries
  - https://consolegameswiki.com/wiki/Delivery_System
  - https://ffxiv.consolegameswiki.com/wiki/Arms_Wide_Open
  - https://ffxiv.consolegameswiki.com/wiki/Inscrutable_Tastes

<a id="A08"></a>
### A08

[R] Les 12 clients des Livraisons personnalisées et leur patch : Zhloe Aliapoh 3.55a, M'naago 4.1, Kurenai 4.3, Adkiragh 4.5, Kai-Shirr 5.1, Ehll Tou 5.3, Charlemend 5.5, Ameliance 6.15, Anden 6.3, Margrat 6.5, puis pour Dawntrail Nitowikwe (Shaaloani, environ X:14.3 Y:19.3 ; quête « Laying New Tracks », niveau 90, patch 7.15) et Tiisol Ja (Tuliyollal X:15.1 Y:12.0 ; quête « Taco Time », niveau 90, patch 7.51).

- Confiance : medium ; vote : 3-0 (affirmation 23)
- Éléments : Tableau du wiki, recoupé avec les pages des deux quêtes Dawntrail. Les coordonnées sont celles des clients, pas des points de départ des quêtes : « Taco Time » démarre auprès de Hhuki à Tuliyollal (X:13.7 Y:12.1), « Laying New Tracks » auprès d'un Railroad Employee à Tuliyollal (X:14.1 Y:12.1). La fiche PNJ de Nitowikwe donne X:14.1 Y:19.6, donc coordonnées approximatives. Prérequis : « Laying New Tracks » demande l'épopée « The Warmth of Family » et « Inscrutable Tastes » ; « Taco Time » demande « The Promise of Tomorrow » ; les deux exigent un Disciple de la main ou de la terre. Patchs et coordonnées des clients antérieurs non recoupés individuellement.
- Sources :
  - https://ffxiv.consolegameswiki.com/wiki/Custom_Deliveries
  - https://consolegameswiki.com/wiki/Delivery_System

<a id="A09"></a>
### A09

[R] Exploration cosmique (Cosmic Exploration) : contenu « lifestyle » d'artisanat et de récolte sorti au patch 7.21 (Dawntrail). Déblocage par la quête « A Cosmic Homecoming » donnée par Namingway à Vieille Sharlayan (Old Sharlayan, X:12.6 Y:13.6), avec un Disciple de la main ou de la terre niveau 10 ou plus et la quête d'épopée « Endwalker » terminée (quête finale du 6.0, pas l'histoire des patchs 6.x).

- Confiance : medium ; vote : 3-0 (affirmation 24)
- Éléments : Deux pages du même wiki concordent sur la quête, le PNJ, les coordonnées, le niveau 10 et le prérequis « Endwalker » ; « is a lifestyle content released in patch 7.21 ». Aucune source officielle ni indépendante consultée. Noms français de la quête et du PNJ non vérifiés. Conséquence : contenu hors de portée de l'essai gratuit.
- Sources :
  - https://ffxiv.consolegameswiki.com/wiki/Cosmic_Exploration
  - https://ffxiv.consolegameswiki.com/wiki/A_Cosmic_Homecoming
  - https://ffxiv.consolegameswiki.com/wiki/Star_contributor

### A10

[O] XIVAPI v2 est une réécriture complète, non rétrocompatible avec la v1 : le code client v1 doit être migré. Le serveur est boilmaster (ackwell/boilmaster), qui sert tout sous /api, s'appuie sur la bibliothèque Rust ironworks, utilise xivdev/EXDSchema comme schéma par défaut des feuilles Excel (SaintCoinach en est l'antécédent) et Thaliak pour détecter automatiquement les nouvelles versions du jeu.

- Confiance : high ; vote : 3-0 (affirmations 12 et 15 fusionnées)
- Éléments : Guide de migration : « XIVAPI v2 represents a from-scratch reimplementation of the service » et « it does not attempt to maintain backwards compatibilty with v1. » Changements cassants listés : « content/indexes » devient « sheets », « columns » devient « fields », passage à EXDSchema, champs calculés presque tous retirés, recherche inversée GameContentLinks supprimée, nouvelle syntaxe de recherche unique. Page logiciels : « ackwell/boilmaster The API server itself, responsible for everything under /api. » Pages non datées, lues le 2026-12-06. Aucune date d'arrêt de la v1 n'est donnée : ne pas écrire que la v1 est hors ligne.
- Sources :
  - https://v2.xivapi.com/docs/migrate/
  - https://v2.xivapi.com/docs/software/
  - https://github.com/ackwell/boilmaster

### A11

[O] XIVAPI ne fournit plus de données de personnage ou de compagnie libre : les endpoints Lodestone de la v1 sont de fait hors service depuis fin 2023, l'API ayant été entièrement bloquée par le Lodestone après une surutilisation en aval, et il n'y a pas de projet actuel de les réintroduire en v2. Idée périmée : les guides qui recommandent les endpoints /character de XIVAPI.

- Confiance : high ; vote : 3-0 (affirmations 10, 11 et 13 fusionnées)
- Éléments : « By late 2023, they were effectively rendered non-functional. », « There are no current plans to re-introduce Lodestone endpoints in v2. », « Eventually the API was completely blocked by Lodestone. There are no current plans to re-introduce this functionality. » Nuances : la source dit « no current plans », à conserver tel quel ; le blocage visait les requêtes de XIVAPI, pas le scraping en général ; la documentation v1 (xivapi.com/docs) affiche encore ces endpoints mais elle est obsolète. Les endpoints v1 n'ont pas été testés en direct.
- Sources :
  - https://v2.xivapi.com/docs/migrate/
  - https://v2.xivapi.com/docs/software/

### A12

[O] Pour lire l'état d'un personnage, XIVAPI renvoie vers des parseurs du Lodestone public à faire tourner soi-même : xivapi/nodestone (TypeScript, bibliothèque ou serveur), xivapi/godestone (Go), xivapi/NetStone (C#/.NET), ou un parseur maison basé sur xivapi/lodestone-css-selectors. nodestone (v0.2.7, Node 20 ou plus, non archivé, dernier push le 13 avril 2026) récupère le HTML du Lodestone et l'analyse avec des sélecteurs CSS ; ce n'est pas une API officielle Square Enix. En auto-hébergement depuis les sources, il faut ajouter le dépôt de sélecteurs à la main avant l'installation.

- Confiance : high ; vote : 3-0 (affirmations 14, 16 et 17 fusionnées)
- Éléments : Page logiciels : « xivapi/nodestone : TypeScript, library or server. xivapi/godestone : Go, library. xivapi/NetStone : C#/.NET, library. » Dépôt : « nodestone is a node.js lodestone parser. » ; dépendances axios et linkedom, aucun SDK Square Enix ; README et Dockerfile exécutent « yarn add xivapi/lodestone-css-selectors » puis « yarn install » ; ce paquet n'est pas dans package.json et src/profile/character.ts l'importe. L'étape manuelle vaut pour le clone auto-hébergé ; pour l'usage en bibliothèque le README indique seulement « yarn add @xivapi/nodestone » (paquet npm publié non vérifié). L'état de maintenance de godestone et NetStone et la validité actuelle des sélecteurs n'ont pas été vérifiés.
- Sources :
  - https://v2.xivapi.com/docs/software/
  - https://www.github.com/xivapi/nodestone
  - https://github.com/xivapi/lodestone-css-selectors

## caveats

Couverture très partielle. Les 25 affirmations confirmées ne traitent que : l'essai gratuit, la liste et les définitions officielles des rôles et jobs, le déblocage d'un seul job (Rôdeur vipère), les Livraisons personnalisées, l'Exploration cosmique, XIVAPI v2 et les parseurs Lodestone. Rien n'est confirmé sur : rotations, compétences, priorités de statistiques et materias ; déblocage des 20 autres jobs ; artisanat et récolte (hors livraisons) ; vents éthérés et coordonnées ; chocobo, montures, grandes compagnies, mirages, Gold Saucer, servants, donjons, raids, donjons sans fond, Eureka, Bozja, Île de Lunule, housing, Félicité insulaire, armes reliques, chasse, cartes aux trésors, quêtes tribales ; reprise après pause et progression par extension ; contrôle parental, PEGI et contenus pour enfants ; Garland Tools, Teamcraft, SaintCoinach/Lumina, Universalis, FFLogs, FFXIV Collect, Lalachievements ; existence d'un OAuth Square Enix ; vérification de propriété d'un personnage ; conditions d'utilisation, limites de débit et flux du Lodestone, de la boutique et de la Station Mog.

Qualité des sources. Les constats sur l'essai gratuit, le guide des jobs et XIVAPI reposent sur des sources primaires ; ceux sur le Rôdeur vipère, les Livraisons personnalisées et l'Exploration cosmique reposent sur un seul wiki communautaire (Console Games Wiki), d'où la confiance moyenne et l'étiquette [R]. La plupart des pages ont été lues via un outil de résumé et non en HTML brut : les citations sont quasi littérales, pas garanties au mot près.

Langue. Presque toutes les vérifications ont porté sur des pages anglaises. Les noms français officiels (jobs, quêtes, PNJ, lieux) sont de la connaissance du modèle ou non vérifiés et doivent être recoupés avec le Lodestone FR avant publication ; le nom français de Beastmaster est inconnu.

Fraîcheur. Les règles de l'essai sont datées du 27 avril 2026 (patch ~7.5), non reconfirmées au patch 7.58 ; la page des livraisons est à l'état 7.51 ; le guide des jobs indique 7.5. Les pages de XIVAPI ne sont pas datées. L'extension Evercold 8.0 (2027-02-23) peut modifier les conditions de l'essai, les niveaux requis et le niveau maximum.

Incohérence non résolue : la page de l'essai gratuit annonce le niveau 80 mais garde une phrase limitant les jobs d'ARR, Heavensward et Stormblood au niveau 70. La date du 28 avril 2026 pour l'ajout de Shadowbringers et la sortie de Beastmaster au 7.56 viennent de résumés de sources tierces non ouvertes.

## openQuestions

- Sur l'essai gratuit, les jobs d'ARR, Heavensward et Stormblood montent-ils bien au niveau 80, quels sont exactement les 18 jobs jouables, et la limite d'un personnage par Monde s'applique-t-elle ?
- Existe-t-il une authentification officielle Square Enix (type OAuth) pour lire l'état d'un personnage, et que disent précisément les conditions d'utilisation sur le scraping du Lodestone (limites de débit, profils privés, visibilité des montures et mascottes, vérification de propriété par le champ de profil) ?
- Quel est l'état en décembre 2026 des autres sources de données (Garland Tools, Teamcraft, Universalis, FFLogs, FFXIV Collect, Lalachievements, Lumina/SaintCoinach) et les sélecteurs de lodestone-css-selectors fonctionnent-ils encore sur le Lodestone actuel ?
- Quels sont les noms français officiels et les conditions de déblocage (quête, PNJ, coordonnées) des autres jobs et de tous les systèmes listés, y compris les vents éthérés zone par zone ?
- Quels réglages de contrôle parental, classification PEGI et options de chat Square Enix propose-t-il pour un enfant qui débute ?

## refuted


## unverified


## sources

- {"url": "https://freetrial.finalfantasyxiv.com/fr/", "quality": "primary", "angle": "Officiel / débutants, essai gratuit et parents", "claimCount": 5}
- {"url": "https://support.eu.square-enix.com/rule.php?id=5384&la=3&tag=freetrial", "quality": "primary", "angle": "Officiel / débutants, essai gratuit et parents", "claimCount": 5}
- {"url": "https://eu.finalfantasy.com/news/1008", "quality": "unreliable", "angle": "Officiel / débutants, essai gratuit et parents", "claimCount": 0}
- {"url": "https://www.icy-veins.com/ffxiv/machinist-pve-dps-guide", "quality": "unreliable", "angle": "Jobs de combat : déblocage, rotations, stats (7.x)", "claimCount": 0}
- {"url": "https://na.finalfantasyxiv.com/jobguide/battle/", "quality": "primary", "angle": "Jobs de combat : déblocage, rotations, stats (7.x)", "claimCount": 5}
- {"url": "https://ffxiv.consolegameswiki.com/wiki/Viper", "quality": "secondary", "angle": "Jobs de combat : déblocage, rotations, stats (7.x)", "claimCount": 5}
- {"url": "https://www.icy-veins.com/ffxiv/crafting-leveling-guide-for-ffxiv", "quality": "unreliable", "angle": "Artisanat, récolte et leveling rapide", "claimCount": 0}
- {"url": "https://www.icy-veins.com/ffxiv/gatherers-leveling-guide-in-ffxiv", "quality": "unreliable", "angle": "Artisanat, récolte et leveling rapide", "claimCount": 0}
- {"url": "https://www.icy-veins.com/ffxiv/doh-dol-gear-progression", "quality": "unreliable", "angle": "Artisanat, récolte et leveling rapide", "claimCount": 0}
- {"url": "https://consolegameswiki.com/wiki/Delivery_System", "quality": "secondary", "angle": "Artisanat, récolte et leveling rapide", "claimCount": 4}
- {"url": "https://ffxiv.consolegameswiki.com/wiki/Star_contributor", "quality": "secondary", "angle": "Artisanat, récolte et leveling rapide", "claimCount": 5}
- {"url": "https://ffxiv.consolegameswiki.com/wiki/Level_100_Gear_Guide", "quality": "secondary", "angle": "Artisanat, récolte et leveling rapide", "claimCount": 5}
- {"url": "https://ffxiv.consolegameswiki.com/wiki/Content_Unlock", "quality": "secondary", "angle": "Systèmes et contenus annexes : déblocages et coordonnées", "claimCount": 5}
- {"url": "https://ffxiv.consolegameswiki.com/wiki/Aether_Currents", "quality": "secondary", "angle": "Systèmes et contenus annexes : déblocages et coordonnées", "claimCount": 5}
- {"url": "https://www.icy-veins.com/ffxiv/unlocking-flying-in-endwalker", "quality": "unreliable", "angle": "Systèmes et contenus annexes : déblocages et coordonnées", "claimCount": 0}
- {"url": "https://ffxiv.consolegameswiki.com/wiki/Phantom_Weapons", "quality": "secondary", "angle": "Systèmes et contenus annexes : déblocages et coordonnées", "claimCount": 5}
- {"url": "https://www.icy-veins.com/ffxiv/occult-crescent-field-operation", "quality": "unreliable", "angle": "Systèmes et contenus annexes : déblocages et coordonnées", "claimCount": 0}
- {"url": "https://www.destructoid.com/all-ffxiv-aether-curren-locations-by-expansion-map-and-compass/", "quality": "unreliable", "angle": "Systèmes et contenus annexes : déblocages et coordonnées", "claimCount": 0}
- {"url": "https://v2.xivapi.com/docs/migrate/", "quality": "primary", "angle": "Technique : API de données et état du personnage", "claimCount": 5}
- {"url": "https://v2.xivapi.com/docs/software/", "quality": "primary", "angle": "Technique : API de données et état du personnage", "claimCount": 5}
- {"url": "https://www.github.com/xivapi/nodestone", "quality": "primary", "angle": "Technique : API de données et état du personnage", "claimCount": 5}
- {"url": "https://www.fflogs.com/api/docs", "quality": "unreliable", "angle": "Technique : API de données et état du personnage", "claimCount": 0}
- {"url": "https://www.icy-veins.com/ffxiv/evercold-changes", "quality": "unreliable", "angle": "Sceptique : idées reçues, infos périmées et changements récents", "claimCount": 0}
- {"url": "https://www.siliconera.com/ffxiv-free-trial-now-includes-shadowbringers-expansion/", "quality": "secondary", "angle": "Sceptique : idées reçues, infos périmées et changements récents", "claimCount": 5}
- {"url": "https://www.gamesradar.com/games/final-fantasy/final-fantasy-14-evercold-gets-a-four-week-delay-the-mmos-new-expansion-now-launches-in-next-years-very-busy-february-season/", "quality": "secondary", "angle": "Sceptique : idées reçues, infos périmées et changements récents", "claimCount": 5}

## stats

{
 "angles": 6,
 "sourcesFetched": 25,
 "claimsExtracted": 74,
 "claimsVerified": 25,
 "confirmed": 25,
 "killed": 0,
 "unverified": 0,
 "afterSynthesis": 12,
 "urlDupes": 2,
 "budgetDropped": 9,
 "agentCalls": 108
}
