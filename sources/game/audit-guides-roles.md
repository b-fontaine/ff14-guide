# Audit des noms du jeu : `.kb/game/guides/`, `roles/` et `glossaire/`

Lecture des noms français officiels dans les données du jeu, faite le 2026-12-29 pour corriger les notes de ces trois dossiers (100 notes lues en entier, une note ajoutée).

<a id="source"></a>

## Source lue

- **XIVAPI v2**, `https://v2.xivapi.com/api/sheet/<Feuille>?fields=Name@lang(fr),Name@lang(en)` (ou `Singular`, `Text` selon la feuille), consultée le 2026-12-29. Version des données : `a6763f1ad063eb10` (patch 7.58), schéma `exdschema@2:rev:e773c41a90aed788cf4c1c48469fa85618ef01fb`.
- Feuilles lues en entier, en français et en anglais : `Action`, `Status`, `Item`, `EventItem`, `ENpcResident`, `BNpcName`, `EObjName`, `PlaceName`, `ContentFinderCondition`, `ContentRoulette`, `ContentType`, `Quest`, `Addon`, `AddonTransient`, `MainCommand`, `GeneralAction`, `ActionCategory`, `BaseParam`, `ClassJob`, `Trait`, `CompanyAction`, `Completion`, `HowTo`, `ConfigKey`, `Lobby`, `LogMessage`, `LogFilter`, `TextCommand`, `World`, `WorldDCGroupType`, `GCRankLimsaMaleText`, `DeepDungeon`, `Town`.
- Lues par ligne, avec d'autres colonnes : `ClassJob` (`StartingTown`, `StartingLevel`, `IsLimitedJob`, `Role`), `Action` (`ClassJobLevel`, `Recast100ms`, `Cast100ms`, `MaxCharges`, `IsRoleAction`, `ClassJobCategory`, `ActionCategory`) pour les 24 actions de rôle et les 31 transcendances.
- Cache local des quêtes (`data/cache/quetes-jeu.json`, tiré de la feuille `Quest`) pour le niveau et le lieu des quêtes citées.
- Notes de `main` relues pour l'alignement : `.kb/game/systemes/donjons-sans-fond/` (six notes), `.kb/game/jobs/{paladin,moine,mage-noir,barde,mage-blanc}/traits-par-niveau.md`, `.kb/game/systemes/roulettes/bonus-de-role-en-demande.md`, `.kb/game/systemes/servants/taches.md`, `.kb/game/systemes/gold-saucer/`.
- Tout nom repris de ces feuilles vaut `[O]`. Les chiffres des notes (prix, pourcentages, durées, coordonnées) n'ont pas été relus, sauf ceux listés plus bas.

<a id="methode"></a>

## Méthode

1. Les 100 notes ont été lues en entier ; chaque nom anglais, chaque nom français de mémoire et chaque glose ont été relevés à la main (pas de script de détection).
2. Chaque nom a été cherché dans les feuilles par son anglais exact ; quand plusieurs lignes répondaient, la feuille a été choisie selon le contexte (PNJ, lieu, donjon, objet, action de transcendance).
3. Les remplacements ont été faits un par un, par chaîne exacte, jamais par remplacement global.
4. Le jargon de joueurs sans nom dans le jeu (pull, wipe, DoT, AoE, tankbuster, raidwide, weaving, positionnel, train de chasse, reset) est gardé, avec une explication courte là où une note l'emploie sans l'expliquer.

<a id="glossaire"></a>

## Glossaire

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `actions-et-jargon.md` | DoT : Dégâts sur la durée `[M]` | Dégâts périodiques `[O]` | Status#979 ; Completion#3542 |
| `actions-et-jargon.md` | AoE : Attaque de zone `[M]` | ajout : le jeu écrit « Aire d'effet » | Completion#1426 |
| `actions-et-jargon.md` | Jauge de serment / Chaleur, Batterie `[R]` | Jauge du serment ; Jauge de chaleur ; Jauge de batterie `[O]` | Completion#2901, 2926, 2941 |
| `actions-et-jargon.md` | Technique d'arme, Sort, Aptitude `[R]` | noms confirmés `[O]` | ActionCategory#3, 2, 4 |
| `combat-et-roles.md` | Mêlée (*Melee*) | DPS de mêlée ; DPS physique à distance ; DPS magique à distance | Addon#1084, 1085, 1086 |
| `combat-et-roles.md` | (absent) | Affaiblissement (*Weakness*) ; Job restreint (*Limited Job*) | Status#43 ; Addon#10570 |
| `contenus-et-interface.md` | Éthérite `[R]` | `[O]` | Completion#1201 |
| `contenus-et-interface.md` | (absent) | Mode exploration ; Opération de guilde ; Tableau des ventes ; Linkshell | Addon#13038 ; Completion#2020, 1212, 1559 |
| `contenus-et-interface.md` | (absent, équivalents) | Barre de raccourcis ; ATH ; Liste noire ; Liste muette ; Mog postier | Addon#1305 ; MainCommand#22, 14, 96 ; ENpcResident#1000063 |
| `equipement-et-statistiques.md` | Coup direct (*Direct Hit*) `[M]` | Coups nets (*Direct Hit Rate*) `[O]` | BaseParam#22 |
| `equipement-et-statistiques.md` | Vivacité (*Skill Speed / Spell Speed*) `[M]` | Vivacité (*Skill Speed*) ; Célérité (*Spell Speed*) `[O]` | BaseParam#45, 46 |
| `equipement-et-statistiques.md` | Critique, Détermination, Ténacité, Piété `[M]` | noms `[O]`, rôle de la statistique `[M]` | BaseParam#27, 44, 19, 6 |
| `equipement-et-statistiques.md` | Sertissage ; Niveau d'objet `[R]` | `[O]` ; « matéria » avec accent | Addon#4420, 5433 ; GeneralAction#12 |
| `mecaniques-de-boss.md` | (jargon) | précision : seuls « regard » et « projection » sont des mots du jeu | Completion#3511, 1473 |
| `progression-et-economie.md` | Commode à mirages `[R]` | Coiffeuse mirage `[O]` ; ajout Prisme mirage | Addon#3735 ; Item#21800 |
| `progression-et-economie.md` | (absent) | Mémoquartz allagois poétique, mathématique, mnémonique | Item#28, 48, 49 |
| `progression-et-economie.md` | Sous-lieutenant ; Bonus d'arsenal `[R]` | `[O]` ; ajout Bonus de repos | GCRankLimsaMaleText#9 ; HowTo#136 ; Completion#1315 |
| `noms-du-jeu-et-anciens-mots.md` | (note nouvelle) | 30 noms du jeu en face de l'ancien mot | voir la note |

Lus pour la note nouvelle : Bestiaire (MainCommand#8), Contrats de chasse (Addon#8613), JACTA (Completion#3039), Revue de mode (Addon#8819), Missions d'incursion (Addon#10510), Monstre célèbre (Completion#1430), Prises de guerre (Addon#4574), Commandes spéciales (Addon#5700), Bonus de rôle recherché (Addon#10997), Lieu de repos (Completion#1209).

<a id="guides"></a>

## Guides

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `debuter/changer-de-job.md` | « cristal de paladin » | « Cristal de paladin » (*Soul of the Paladin*) | Item#4542 |
| `debuter/changer-de-job.md` | « Liste des tenues » | ajout de l'anglais *Gear Set List* | Addon#764 |
| `debuter/cite-de-depart.md` | répartition des classes par cité `[M]` | `[O]` : Gridania (archer, élémentaliste, maître d'hast), Limsa Lominsa (maraudeur, arcaniste), Ul'dah (gladiateur, pugiliste, occultiste) | ClassJob#1 à 7, 26, colonne StartingTown |
| `debuter/cite-de-depart.md` | guilde des surineurs `[M]` | Guilde des surineurs (*Rogues' Guild*) ; le surineur n'a pas de cité de départ | PlaceName#1289 ; ClassJob#29 |
| `debuter/etherites-et-deplacements.md` | Foundation | Ishgard - L'Assise (*Foundation*) | PlaceName#2300 |
| `debuter/etherites-et-deplacements.md` | sceaux d'alliance | insignes alliés (*Allied Seal*) | Item#27 |
| `debuter/etherites-et-deplacements.md` | *Calamity Salvager* | consigneur (*Calamity Salvager*) | ENpcResident#1006004 à 1006006 |
| `debuter/etherites-et-deplacements.md` | Firmament ; Vesper Bay ; Bestways Burrow | Azurée ; Baie des Vêpres ; Halot de Bestway | PlaceName#3435, 274, 3966 |
| `debuter/etherites-et-deplacements.md` | billets de grande compagnie (sans nom) | Billet de transport éthéré : Maelstrom, Deux Vipères, Immortels | Item#21069 à 21071 |
| `debuter/etherites-et-deplacements.md` | anneau d'éternité | Anneau du lien éternel (*Eternity Ring*) | Item#8575 |
| `debuter/etherites-et-deplacements.md` | sanctuaires ; expérience de repos | lieux de repos ; Bonus de repos | Completion#1209, 1315 |
| `debuter/etherites-et-deplacements.md` | billets d'éthérite (titre, résumé, intertitre) | billets de transport éthéré | Item#7569 |
| `debuter/etherites-et-deplacements.md` | (absent) | favori gratuit (Identificateur) ; Voyage inter-Monde ; `/instance` | Addon#8494, 12510 ; TextCommand#212 |
| `debuter/gagner-des-gils.md` | Servants en tâche (*ventures*) | Tâches de servant (*Retainer Ventures*) ; Jeton de tâche (*Venture*) | HowTo#168 ; Item#21072 |
| `debuter/gagner-des-gils.md` | Recycler (*desynthesis*) | Recyclage (*Desynthesis*) | GeneralAction#5 |
| `debuter/gagner-des-gils.md` | matière noire (*dark matter*) | matière sombre (*Dark Matter*) | Item#33916 |
| `debuter/gagner-des-gils.md` | Prismes de mirage ; objets de glamour | Prismes mirage ; objets de mirage | Item#21800 ; Completion#1360 |
| `debuter/gagner-des-gils.md` | Moogle livreur | Mog postier (*delivery moogle*) | ENpcResident#1000063 |
| `debuter/gagner-des-gils.md` | enclave de Doma | Quartier enclavé de Doma (*The Doman Enclave*) | PlaceName#2507 |
| `debuter/gagner-des-gils.md`, `niveau-max/contenus-niveau-100.md`, `niveau-max/routine-hebdomadaire.md` | Livraisons personnalisées | Commandes spéciales (*Custom Deliveries*) | Addon#5700 ; ContentType#25 |
| `debuter/hall-of-the-novice.md` | Forgeron (Smith) | chef instructeur (*the Smith*) | ENpcResident#1017058 |
| `debuter/hall-of-the-novice.md` | New Gridania ; Ul'dah (Faubourg de Nald) | Nouvelle Gridania ; Ul'dah - Faubourg de Nald | PlaceName#52, 40 |
| `debuter/hall-of-the-novice.md` | *Hearts on Fire* | « Le moral des troupes » (*Hearts on Fire*), niveau 49 | Quest#66579, 69408 |
| `debuter/monde-et-centre-de-donnees.md` | monde « Preferred » | « Monde désigné » (*Preferred World*) | Status#1411 ; LogMessage#1415 |
| `debuter/monde-et-centre-de-donnees.md` | Chaos et Light `[M]` | noms présents dans le jeu `[O]`, région `[M]` | WorldDCGroupType#6, 7 |
| `debuter/reglages-interface.md` | Configuration du personnage | Configuration personnage (*Character Configuration*) | MainCommand#34 |
| `debuter/reglages-interface.md` | Disposition des éléments de l'interface (HUD) | ATH (*HUD Layout*), « Organisation de l'interface » | MainCommand#22 ; Addon#17333 |
| `debuter/reglages-interface.md`, `enfants/chat-et-filtres.md` | filtre de grossièretés ; liste des joueurs ignorés ou en sourdine | filtre à grossièretés ; Liste noire ; Liste muette | Addon#1280 ; MainCommand#14, 96 |
| `enfants/contenus-adaptes.md` | *It Could Happen to You* | « Destination Gold Saucer », niveau 15, Ul'dah | Quest#65970 |
| `enfants/contenus-adaptes.md`, `niveau-max/routine-hebdomadaire.md` | Fashion Report ; Cactpot | Revue de mode ; Méga Cactpot | Addon#8819, 9272 |
| `enfants/jobs-simples.md` | niveau de départ 80 `[R]` | confirmé `[O]` pour Rôdeur vipère et Pictomancien | ClassJob#41, 42, colonne StartingLevel |
| `niveau-max/a-ignorer-sans-culpabiliser.md`, `equipement-par-paliers.md`, `routine-hebdomadaire.md`, `reprise/memoquartz-et-evercold.md` | Mnemonics ; Mathematics | mémoquartz allagois mnémoniques ; mathématiques | Item#49, 48 |
| `niveau-max/a-ignorer-sans-culpabiliser.md` | chasses de rang élevé | contrats de chasse (*The Hunt*) | Addon#8613 |
| `niveau-max/contenus-niveau-100.md` | Occult Crescent | Île de Lunule (*Occult Crescent*) | ContentType#38 ; PlaceName#4931 |
| `niveau-max/contenus-niveau-100.md` | Experts, Défis, Raids normaux, Raids en alliance | expert, défis, raids normaux, raids en alliance | ContentRoulette#5, 6, 17, 15 |
| `niveau-max/monter-ses-autres-jobs.md` | Bozja et Zadnor | Front sud de Bozja ; Hauts plateaux de Zadnor | ContentFinderCondition#735 ; PlaceName#3662 |
| `niveau-max/monter-ses-autres-jobs.md` | Repos (*rested EXP*) | Bonus de repos (*rested bonus*) | Completion#1315 |
| `niveau-max/monter-ses-autres-jobs.md` | chiffre corrigé : Pilier des Cieux 60-70 ; « étage 50 », « groupes constitués par le jeu » | 61-70 ; 50e sous-sol, équipes fixes et groupage, zones | `quand-les-debloquer.md`, `fonctionnement.md`, `pilier-des-cieux.md`, `sanctuaire-des-pelerins.md` de `main` |
| `reprise/guides-perimes.md` | *Redraw* ; Astrodyne ; Lame étripante | Retirage ; Astrodynamie ; Lame étripante (*Goring Blade*) | Action#3593, 25870, 3538 |
| `reprise/campagne-de-retour.md` | plumes de chocobo doré | pennes de chocobo doré | Item#12994 |

Confirmés sans changement : Rapatriement (Action#6), Téléportation (Action#5), Réseau de transport urbain éthéré (Addon#2723), Enregistrer comme favori (Addon#102302), Enregistrer comme point de retour (Addon#102301), Insigne Centurio (Item#10307), responsable de la Chasse (ENpcResident#1001379), Ardolain (ENpcResident#1012225), Titre de circulation militaire (Item#14954), Pendule éthérite (Item#8213), Penne de chocobo doré (Item#12994), Arsenal (MainCommand#25), « Le danger des Sylphes » niveau 20 (Quest#66049), « L'ultime passe d'armes » niveau 50 (Quest#66060), Feu du combat (CompanyAction#1), Repu (Status#48), Manuel militaire de stratégie (Item#14948), Mission aléatoire : gain de niveaux (ContentRoulette#1), Sastasha et l'Hypogée de Tam-Tara (ContentFinderCondition#4, 2), les quatre donjons sans fond (DeepDungeon#1 à 4), Hurler, Crier, Murmurer (LogFilter#2, 16, 3), Linkshell (MainCommand#28), Mog postier (ENpcResident#1000063), dresseur (ClassJob#43), Carnet d'objectifs (MainCommand#60), Aventures imaginaires de Khloe (Addon#5600), Salle des novices (MainCommand#70), Missions (MainCommand#43).

<a id="roles"></a>

## Rôles

<a id="transcendance"></a>

### Transcendances

Toutes de la feuille `Action`, catégorie « Transcendance », lues ligne par ligne.

| Rôle | Niveau 1 | Niveau 2 | Niveau 3 par job |
|---|---|---|---|
| Tank | Mur protecteur (*Shield Wall*, #197) | Citadelle (*Stronghold*, #198) | Dernier bastion (#199), Terre vierge (*Land Waker*, #4240), Force des ténèbres (*Dark Force*, #4241), Âme de métal (*Gunmetal Soul*, #17105) |
| Soigneur | Vent curateur (*Healing Wind*, #206) | Souffle de la Terre (*Breath of the Earth*, #207) | Pulsation vitale (*Pulse of Life*, #208), Plumes d'ange (*Angel Feathers*, #4247), Équilibre astral (*Astral Stasis*, #4248), Techne Makre (#24859) |
| DPS de mêlée | Ardeur courageuse (*Braver*, #200) | Danse de la lame (*Bladedance*, #201) | Paradis final (*Final Heaven*, #202), Plongeon des dragons (*Dragonsong Dive*, #4242), Chimatsuri (#4243), Destin des vivants (*Doom of the Living*, #7861), Dernier voyage (*The End*, #24858), Dévoreur du monde (*World-swallower*, #34866) |
| DPS physique à distance | Gros calibre (*Big Shot*, #4238) | Desperado (#4239) | Flèche du sagittaire (*Sagittarius Arrow*, #4244), Rayon satellite (*Satellite Beam*, #4245), Lotus pourpre (*Crimson Lotus*, #17106) |
| DPS magique | Éclat de ciel (*Skyshard*, #203) | Tempête d'étoiles (*Starstorm*, #204) | Météore (*Meteor*, #205), TéraBrasier (*Teraflare*, #4246), Fléau vermeil (*Vermilion Scourge*, #7862), Fantaisie chromatique (*Chromatic Fantasy*, #34867) |

*World-swallower* a une seconde ligne, #39190 « Dévoreur des cieux » : `IsPvP` vrai, c'est la version JcJ ; #34866 (`IsPvP` faux) est l'action des donjons, défis et raids. Les multiplicateurs, pourcentages et durées des notes viennent du wiki et n'ont pas été relus.

<a id="actions-de-role"></a>

### Actions de rôle

Les 24 actions de rôle des cinq tableaux ont été relues (`Action`, lignes 7531, 7540, 7533, 7538, 7535, 7548, 7537, 7541, 7863, 7542, 7549, 7546, 7554, 7553, 7557, 7551, 7560, 25880, 7562, 7561, 7559, 16560, 7568, 7571) : nom français, nom anglais, niveau, recharge, incantation, charges et type concordent tous avec les notes. Magie prompte a 60 s de recharge dans la feuille ; les 40 s viennent du trait de niveau 94.

Traits de rôle (`Trait` 639 à 644, effets repris des notes `traits-par-niveau.md` de `main`) : Rempart amélioré (94), Rétorsion améliorée (98, 15 s), Restreinte améliorée (98, 15 s), Second souffle amélioré (94, puissance 800), Embrouillement amélioré (98, 15 s), Magie prompte améliorée (94, 40 s). Trois tableaux donnaient « 15 s » ou « puissance 800 » sans dire que c'est à partir du niveau 98 ou 94 : précisé. Le tableau du DPS de mêlée gagne le chiffre « puissance 800 » pour Second souffle, et celui du tank « +15 % de soins reçus » et « 15 s » : chiffres repris des notes `traits-par-niveau.md`, pas de la feuille `Trait` (qui n'a été lue que pour les noms). « Durée d'avant non donnée par le jeu » reprend aussi ces notes.

Écart corrigé : `dps-magique/jobs-pour-debuter.md` disait, d'après le wiki, que le Mage bleu n'a pas d'actions de rôle. Les cinq actions de rôle magiques ont `IsRoleAction` vrai et une catégorie de jobs qui contient le Mage bleu (`ClassJobCategory` 116 pour 7560 et 25880, 120 pour 7562, 7561 et 7559, colonne `BLU` vraie). Phrase réécrite en `[O]`. Les traits 643 et 644 (`ClassJobCategory` 198 et 199, colonne `BLU` fausse) l'excluent. L'absence de transcendance reste `[R]`.

<a id="autres-noms"></a>

### Autres noms

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `entrainement/mannequins-et-stone-sky-sea.md` | Stone, Sky, Sea | Entraînement sur mannequin (*Stone, Sky, Sea*) ; lieu « Solitude » | Addon#10122 ; PlaceName#2089 |
| idem | *A Striking Opportunity* | « Défilé de mannequins », niveau 60, Idyllée | Quest#67654 |
| idem | Boisterous Bruiser ; Soft-faced Bloke ; Sharp-eyed Radiant | aventurier musclé ; ancien soldat au doux tempérament ; soldat au regard perçant | ENpcResident#1017083, 1030409, 1040741 |
| idem | Idyllshire ; Palaka's Stand ; Spire of Trial ; Heritage Found | Idyllée ; Écoute des Palaka ; Tour des Épreuves ; L'Hoirie recouvrée | PlaceName#2082, 3894, 4690, 4509 |
| idem | quête *Endwalker* | « Arpenteur des finitudes » | Quest#70000 |
| `entrainement/hall-of-the-novice.md` | PNJ non relu `[?]` | chef instructeur (*the Smith*) | ENpcResident#1017058 |
| `entrainement/donjons-mode-exploration.md` | mode exploration `[M]` | nom `[O]` | Addon#13038 |
| `entrainement/soutien-de-mission-et-escouades.md` | (absent) | Missions d'incursion (*Command Missions*) | Addon#10510 |
| `notions-de-combat/dot-mitigation-resurrection.md` | Dégâts sur la durée ; faiblesse | Dégâts périodiques ; Affaiblissement (*Weakness*) | Status#979, 43 |
| idem | Rempart (90 s), Rétorsion (60 s) | recharges confirmées, anglais ajouté | Action#7531, 7535 |
| `notions-de-combat/statistiques.md`, `materias.md` | Coup direct ; Vivacité (*Skill/Spell Speed*) ; materia | Coups nets ; Vivacité et Célérité ; matéria | BaseParam#22, 45, 46 ; GeneralAction#12 |
| `notions-de-combat/positionnels.md` | Vrai Nord niv. 50, 45 s, 2 charges | confirmé | Action#7546 |
| `notions-de-combat/zones-et-marqueurs.md` | The Tower of Zot | « La tour de Zott » | ContentFinderCondition#783 |
| `dps-magique/attentes.md`, `jobs-pour-debuter.md` | job limité | job restreint (*Limited Job*) | Addon#10570 ; ClassJob#36 |
| `dps-melee/jobs-pour-debuter.md`, `transcendance.md` | Chevalier-dragon ; mudras | Chevalier dragon ; mudrâ | ClassJob#22 ; Status#496 |
| `dps-distance-physique/jobs-pour-debuter.md` | partenaire de danse ; jauge de chaleur et de batterie | Position rapprochée (*Closed Position*) ; Jauge de chaleur, Jauge de batterie | Action#16006 ; Completion#2926, 2941 |
| `tank/transcendance.md` | trials | défis (*trials*) | ContentType#4 |

Aussi exacts, sans changement de nom : Limsa Lominsa - Le Tillac (PlaceName#28, *Limsa Lominsa Upper Decks*), Voile divin (*Divine Veil*, Action#3540), Clémence (*Clemency*, Action#3541) ; l'anglais de PlaceName#4690 est *Spire of Trial*, sans article. « Regard » et « projection » se lisent dans le jeu (Completion#3511, 1473) ; que les autres mots du lexique des mécaniques n'y figurent pas n'a pas été prouvé.

Listes de jobs par rôle (quatre tanks, quatre soigneurs, six DPS de mêlée, trois DPS physiques à distance, quatre DPS magiques et le Mage bleu) : conformes à `ClassJob`. `ClassJob` range aussi le Dresseur (43, job restreint) dans le rôle 2, avec les DPS de mêlée. Niveaux de départ : Rôdeur vipère et Pictomancien 80.

<a id="notes-m"></a>

## Les 16 notes de fiabilité M

| Note | Confirmé par les données `[O]` | Resté `[M]` ou `[?]` |
|---|---|---|
| `guides/debuter/cite-de-depart.md` | les huit classes et leur cité ; le surineur sans cité de départ ; nom de la Guilde des surineurs. En-tête passé à `O` | récits qui se rejoignent, guildes, files d'attente |
| `guides/debuter/monde-et-centre-de-donnees.md` | « Monde désigné », son effet de bonus d'expérience ; existence de Chaos et Light | tout le reste (région, conseils, statuts) |
| `guides/debuter/reglages-interface.md` | libellés « Configuration personnage », « ATH », « Barre de raccourcis », « Liste noire », « Outil de mission » | les chemins de menus et les conseils |
| `guides/debuter/routine-une-heure.md` | rien de neuf (noms déjà exacts) ; note non modifiée | durées et conseils |
| `guides/enfants/jobs-simples.md` | niveau de départ 80 du Rôdeur vipère et du Pictomancien | tout l'avis |
| `guides/niveau-max/a-ignorer-sans-culpabiliser.md` | noms « mémoquartz allagois mnémoniques », « contrats de chasse » | tout l'avis ; le plafond de 900 reste celui du dossier |
| `roles/*/jobs-pour-debuter.md` (5 notes) | liste des jobs de chaque rôle ; « job restreint » ; niveau de départ du Rôdeur vipère ; noms des jauges du Machiniste | tous les avis de difficulté |
| `roles/entrainement/donjons-mode-exploration.md` | le nom « Mode exploration » | contenus concernés, niveau, récompenses |
| `roles/entrainement/progresser-sans-pression.md` | rien à confirmer (méthode) | toute la méthode |
| `roles/notions-de-combat/materias.md` | « Sertissage de matéria » | le reste |
| `roles/notions-de-combat/positionnels.md` | Vrai Nord : niveau, recharge, charges | la définition du positionnel |
| `roles/notions-de-combat/statistiques.md` | les sept noms de statistiques | ce que fait chaque statistique |

Aucun conseil ni aucun chiffre existant n'a été changé dans ces notes. Quatre ajouts de fait, tous lus : le niveau de départ 80 du Rôdeur vipère (`dps-melee/jobs-pour-debuter.md`), le constat sur le Mage bleu et les actions de rôle (`dps-magique/jobs-pour-debuter.md`), la séparation Vivacité / Célérité (`statistiques.md`, noms seuls ; « techniques d'arme » et « sorts » restent `[M]`), la répartition des classes par cité passée de `[M]` à `[O]`.

<a id="perime"></a>

## `perime_apres`

Date en usage dans la base : `2027-02-19` (accès anticipé à la 8.0).

- Ajoutée à 40 notes de rôles : les cinq `actions-de-role`, `attentes`, `bien-jouer`, `jobs-pour-debuter` et `transcendance` ; les `erreurs-frequentes` du soigneur, du DPS magique et du DPS physique à distance (elles citent des actions de rôle) ; dans `entrainement`, `donjons-mode-exploration`, `hall-of-the-novice`, `mannequins-et-stone-sky-sea`, `soutien-de-mission-et-escouades` ; les huit notes de `notions-de-combat` hors carrefour.
- Laissées sans date, 11 notes de rôles qui ne citent ni chiffre, ni action, ni liste de jobs : les sept carrefours, `entrainement/etiquette-en-groupe.md`, `entrainement/progresser-sans-pression.md`, `tank/erreurs-frequentes.md`, `dps-melee/erreurs-frequentes.md`.
- Ajoutée à cinq notes de guides qui citent un chiffre ou un état du patch : `debuter/changer-de-job.md`, `debuter/gagner-des-gils.md`, `debuter/hall-of-the-novice.md`, `debuter/monde-et-centre-de-donnees.md`, `niveau-max/a-ignorer-sans-culpabiliser.md`.

<a id="introuvables"></a>

## Noms introuvables

- Libellé français du menu d'éthérite *Travel to Instanced Area* : aucune ligne de `Addon` ne porte ce texte anglais. Laissé en anglais avec `[?]`.
- *Scions of the Seventh Dawn* : d'abord cru introuvable (recherche par l'anglais exact), le nom français est « Héritiers de la Septième Aube » (`Item` 28915 « Reproduction de “Héritiers de la Septième Aube” », `ENpcResident` 1003862, `Quest` 66045 « La Voie des Héritiers », `Addon` 9471 « Héritiers »). Mention remise dans `etherites-et-deplacements.md` : c'est le nom d'un groupe rencontré dès les premières heures, sans révélation d'histoire.
- *Road to 90* : le jeu français n'a pas de nom propre (le message parle d'« un bonus de gain d'expérience »). Anglais gardé.
- Noms des exercices de la Salle des novices et de ses bagues de récompense : non cherchés, les notes ne les nomment pas.
- *Winter's Prelude* (campagne de retour) : hors des données du jeu, laissé `[?]`.

<a id="evercold"></a>

## Notes qui parlent d'Evercold

Contenu non modifié sur ce point, à reprendre après la lettre du producteur des 8 et 9 janvier 2027 : `guides/niveau-max/consequences-evercold.md` (non touchée), `guides/niveau-max/carrefour.md` (non touchée), `guides/niveau-max/equipement-par-paliers.md`, `guides/niveau-max/monter-ses-autres-jobs.md`, `guides/reprise/memoquartz-et-evercold.md`, `guides/reprise/guides-perimes.md`, `guides/reprise/carrefour.md` (non touchée), `guides/reprise/campagne-de-retour.md`, `guides/reprise/premiere-session.md` (non touchée), `guides/essai-gratuit/carrefour.md` (non touchée), `guides/debuter/erreurs-classiques.md` (non touchée).

<a id="limites"></a>

## Limites

- Dans `monter-ses-autres-jobs.md`, trois puces sur les donjons sans fond sont réécrites d'après les notes de `main` ; leur `[O]` est celui de ces notes (Lodestone), pas une lecture de feuille.
- « Matière sombre » : la feuille n'a que des lignes par grade (`Item` 33916, « Matière sombre grade VIII ») ; « Sous-lieutenant » : la feuille donne l'anglais *Second Storm Lieutenant*. « Jauge de chaleur » a un homonyme anglais (`Completion` 2940, « Thermovoltmètre ») : la ligne 2926 est retenue pour le Machiniste sans preuve de feuille.
- Une relecture indépendante du diff (sous-agent, lecture seule) a recoupé environ 110 paires de noms avec les feuilles, sans écart de nom ; ses remarques sur les étiquettes sont intégrées ci-dessus.
- Rien n'a été contrôlé en jeu : ordre des menus, chemins, affichage à la manette.
- Les coordonnées, prix, pourcentages, durées et plafonds des notes n'ont pas été relus, hors actions de rôle et Vrai Nord.
- Les effets des transcendances et des statistiques ne sont pas dans les feuilles lues.
- Les notes d'autres familles qui emploient encore « commode à mirages », « coup direct », « matière noire » ou « livraisons personnalisées » n'ont pas été touchées.
