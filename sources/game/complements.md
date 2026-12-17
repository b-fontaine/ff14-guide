# Sources : compléments (actions offertes, mascottes, déplacements, gils, changement de job, leveling de combat)

Consulté le 2026-12-06, patch 7.58. Tout est reformulé. Étiquettes selon `.kb/CONVENTIONS.md`.
Les pages de Console Games Wiki (`https://ffxiv.consolegameswiki.com/wiki/<Page>`) ont été téléchargées en entier par `curl` (HTML complet, texte extrait localement), à raison d'une requête par seconde. `[R]`
Les noms français viennent de XIVAPI v2 (`https://v2.xivapi.com/api`, `language=fr`, version de données `a6763f1ad063eb10`), 1 requête par seconde. `[O]`

<a id="actions-offertes"></a>
## actions-offertes

Colonne « Action offerte » des notes `jobs/*/deblocage.md` et `jobs/*/quetes-de-job.md`.
- Méthode : pour chaque quête dont la colonne était vide (217 lignes, 23 jobs), recherche `GET /search?sheets=Quest&query=Name="<nom français>"&fields=Name,ClassJobLevel,IssuerStart.Singular,ActionReward.Name&language=fr`, puis rapprochement par niveau (`ClassJobLevel[0]`) et PNJ (`IssuerStart.Singular`). 213 lignes trouvées par le nom français ; 4 non trouvées sous ce nom (« Des nouvelles inquiétantes », « Un voyage d'apprentissage », « Quand l'entraînement paye », « Un entraînement payant » : la feuille contient des traits d'union conditionnels dans ces noms) et retrouvées par le nom anglais (`language=en`) : Ride Like the Wind (id 67946), Into the Crucible (71030), Blue Collar Work (68730), Something Borrowed, Something Blue (69269). `[O]`
- Résultat : `ActionReward` vaut 0 (nom vide) pour les 217 quêtes ; les 217 cellules deviennent « — ». Les jobs Rôdeur vipère, Beastmaster et Pictomancien n'ont aucune quête offrant une action : la colonne est supprimée de leurs notes. `[O]`
- Exemple de contrôle : la quête « Le serment du paladin » (id 66591) a `ActionReward` = action 29, déjà citée dans la note (Esprits intérieurs). `[O]`
- La feuille `Quest` expose aussi `GeneralActionReward` (tableau d'actions générales), non utilisé ici : pour « Un poison nommé Solkzagyl » (id 66594) il est à 0. `[O]`

<a id="gagner-des-gils"></a>
## gagner-des-gils

- Console Games Wiki, page *Gil* (https://ffxiv.consolegameswiki.com/wiki/Gil), lue en entier par curl le 2026-12-06 (HTML complet, 129 Ko). Patch 7.58. `[R]`
  - Plafond : 999 999 999 gils pour le joueur et pour chaque servant ; 300 000 en essai gratuit.
  - Gains cités : missions aléatoires (75 120 gils par jour pour l'ensemble, 53 760 de plus pour le rôle « en demande »), entrées du carnet d'objectifs (jusqu'à 95 000 par semaine), dons à l'enclave de Doma (jusqu'à 40 000 par semaine), livraisons personnalisées (jusqu'à 20 040 par semaine), quêtes, mandats, donjons, cartes aux trésors, jardinage, vente au tableau des ventes, vente à des marchands, servants en tâche, recyclage, groupes « mercenaires ».
  - Économies : billets d'éthérite, destinations favorites et gratuites, Retour (15 min), actions de compagnie libre, équipement de donjons/quêtes/mandats, fabrication et récolte soi-même, matière noire achetée avec une autre monnaie, sertissage soi-même, prismes de mirage, attente de la baisse des prix.
  - Transferts : échange direct (1 000 000 au plus par échange), tableau des ventes, lettres du Moogle livreur ; entre personnages par un mannequin de logement (sans taxe) ; coffre de compagnie libre.
- Console Games Wiki, page *Market Board* (https://ffxiv.consolegameswiki.com/wiki/Market_Board), lue en entier par curl le 2026-12-06. `[R]` Taxe de 5 % pour l'acheteur ; vendeur 5 % à 0 % selon la ville du servant, variable chaque jour ; Gridania, Limsa Lominsa et Ul'dah toujours à 5 % ; pas d'accès en essai gratuit ; on ne met en vente que sur son monde d'origine.
- Console Games Wiki, page *Duty Roulette* (https://ffxiv.consolegameswiki.com/wiki/Duty_Roulette), lue en entier par curl le 2026-12-06. `[R]` Tableau des récompenses quotidiennes par roulette (colonne « Daily Gil » : 7 050 à 12 000 pour un niveau 90 ; supplément du rôle « en demande ») ; le même tableau est repris dans `game.systemes.roulettes.recompenses-quotidiennes`.
- Console Games Wiki, page *Retainer Ventures* (https://ffxiv.consolegameswiki.com/wiki/Retainer_Ventures), lue en entier par curl le 2026-12-06. `[R]` Quête « An Ill-conceived Venture » niveau 17 ; classes de servant ; deux servants par défaut.
- Noms français (« gils », « tableau des ventes », « Carnet d'objectifs », « Reconstruction de Doma ») : repris des notes existantes de la base et de la note d'essai gratuit `[O]` ; non relus ici dans XIVAPI.

<a id="etherites-et-deplacements"></a>
## etherites-et-deplacements

Console Games Wiki, pages lues en entier par curl le 2026-12-06 (HTML complet, texte extrait localement), patch 7.58. `[R]`
- *Aetheryte* (https://ffxiv.consolegameswiki.com/wiki/Aetheryte) : grande éthérite et bornes d'une ville (*aethernet*), activation (*attune*), portes de ville après activation de toutes les bornes, instances de zone (`/instance`, « Travel to Instanced Area »), sanctuaires et expérience de repos (+50 %, barre pleine en 7 jours), billets et laissez-passer (Priority Aetheryte Pass : −40 % pendant 2 h, récompense de missions d'escouade), possibilité de visiter d'autres mondes depuis les éthérites principales des trois cités de départ (4.57).
- *Teleport* (https://ffxiv.consolegameswiki.com/wiki/Teleport) : coût selon le nombre de zones ; 3 destinations favorites à moitié prix, 4 avec l'application compagnon ; destination gratuite par mot de passe à usage unique ; destination gratuite supplémentaire avec l'abonnement en ligne de console ; logement 25 % et logement d'ami 50 % ; anneau d'éternité ; Pendule éthérite ; billets à destination fixe ; partage de la téléportation avec le groupe ; zones en copies multiples.
- *Return* (https://ffxiv.consolegameswiki.com/wiki/Return) : niveau 1, délai 900 s, gratuit, retour au point de retour ; sans délai en instance (début de la mission) ; interdit en combat de groupe.
- *Aetheryte Ticket* (https://ffxiv.consolegameswiki.com/wiki/Aetheryte_Ticket) : une téléportation gratuite n'importe où ; vendeurs : Ardolain à Foundation (X:13.1 Y:11.9, 5 sceaux centurio), Hunt Billmaster des trois cités (5 sceaux d'alliance, membre de la compagnie), Calamity Salvager (1 penne de chocobo doré) ; récompenses de quêtes.
- Noms français (XIVAPI v2, `language=fr`, 2026-12-06) `[O]` : Action 5 « Téléportation » (*Teleport*), Action 6 « Rapatriement » (*Return*), objet « billet de transport éthéré » (*Aetheryte Ticket*), « titre de circulation militaire » (*Priority Aetheryte Pass*), « pendule éthérite » (*Aetheryte Pendulum*), « éthérite privée » (*Miniature Aetheryte*), « penne de chocobo doré » (*Gold Chocobo Feather*), « Enregistrer comme favori », « Enregistrer comme point de retour », « Réseau de transport urbain éthéré » et « Réseau de transport éthéré » (feuille `Addon`, ids 2723 et 2735 ; l'id 2720 donne « Téléporteur » pour *Aethernet*), nom de PNJ « Ardolain » et « responsable de la Chasse » (*Hunt Billmaster*, 3 PNJ homonymes).

<a id="changer-de-job"></a>
## changer-de-job

Console Games Wiki, pages lues en entier par curl le 2026-12-06, patch 7.58. `[R]`
- *Job* (https://ffxiv.consolegameswiki.com/wiki/Job) : jobs et classes, changement de job (cristal de job, arme), niveau partagé entre classe et job, barres d'action non partagées (`/hotbar copy`, `/chotbar copy`), tableau des jobs avec classes de départ, prérequis et niveaux de départ.
- *Soul Crystals* (https://ffxiv.consolegameswiki.com/wiki/Soul_Crystals) : cristaux de job, quêtes de niveau 30 après « Sylph-management », prérequis des jobs d'extension.
- *Armory Chest* (https://ffxiv.consolegameswiki.com/wiki/Armory_Chest) : contenances de l'Arsenal.
- *Gear Set* (https://ffxiv.consolegameswiki.com/wiki/Gear_Set) : page signalée incomplète par le wiki ; tenue liée à une arme, emplacements croissants, nombre maximal non indiqué.
- *Experience* (https://ffxiv.consolegameswiki.com/wiki/Experience) : bonus d'arsenal.
- Noms français (XIVAPI v2) `[O]` : « cristal de paladin » et « cristal de guerrier » (objets), « Arsenal » (*Armoury Chest*, `Addon` 1370), « Liste des tenues » (*Gear Set List*, `Addon` 764), quête « Le danger des Sylphes » (*Sylph-management*, id 66049).

<a id="mascottes"></a>
## mascottes

- Console Games Wiki, page *Minions* (https://ffxiv.consolegameswiki.com/wiki/Minions), lue en entier par curl le 2026-12-06 (HTML complet, 110 Ko de texte, tableau de 587 lignes analysé localement). `[R]`
  - Définition, invocation, comportements (indépendante, obéissante, immobile), interactions (Wolf Pup / Coeurl Kitten), usage dans *Lord of Verminion* et pour les marques d'élite, malles-surprises (20 000 sceaux de compagnie, rang de capitaine), types de boutique (édition collector, objet optionnel, précommande, code de produit).
  - Comptages du tableau : 587 mascottes ; 539 encore obtenables ; 48 non ; 52 des 539 passent par la boutique en ligne ; 487 sans boutique. Répartition par type d'obtention (hors boutique) : donjons 71, métiers 36 (fabrication), raids 34, tribus alliées 32, tâches de servant 27, « premium » 24, cartes aux trésors 23, quêtes 19, certificats de haut fait 16, épopée 14, pêche 13, Gold Saucer 13, ALÉAS 12, restauration d'Ishgard 12, PvP 12, voyages sous-marins 11, chasse 10, Île de Lunule 10, donjons V&C 10, carnet de Khloe 9, Eurêka 9, Faux Hollows 8, donjons sans fond 8, ALÉAS partagés 7, gils 7, jardinage 6, défis 6, grande compagnie 6, Bozja 4, Exploration cosmique 4, Île sanctuaire 4, divers 8.
  - Exemples et prix : voir les lignes citées dans `.kb/game/systemes/mascottes/ou-en-obtenir-facilement.md` ; les prix et lieux sont ceux du tableau de la page, à reconfirmer en jeu.
- Noms français des mascottes (XIVAPI v2, feuille `Companion`, champ `Singular`, `language=fr`, 2026-12-06) `[O]` : bébé chacal (*Wolf Pup*), joli coeurl (*Coeurl Kitten*), taupe trapue (*Mini Mole*), aéronef mécanique (*Wind-up Airship*), goobbue goulu (*Goobbue Sproutling*), bufflon (*Buffalo Calf*), mini-pampa (*Cactuar Cutting*), bébé chauve-souris (*Baby Bat*), bombino (*Cherry Bomb*), pantin P001 (*Mammet #001*), bébé chocobo (*Wayward Hatchling*), lapin mutin (*Dust Bunny*), dodu dodo (*Fledgling Dodo*), faon aux yeux de biche (*Wide-eyed Fawn*), petit kappa (*Water Imp*), poussin zu (*Zu Hatchling*), coeurl noir (*Black Coeurl*), bébé chocobo grassouillet (*Heavy Hatchling*), porcelet promeneur (*Piggy*), lapin malchanceux (*Unlucky Rabbit*), corgi, chimpanzé, tamandua (*Anteater*), renard des sables (*Sand Fox*), momonga (*Pterosquirrel*), bébé chocobo des Immortels / du Maelstrom / des Deux Vipères (*Flame / Storm / Serpent Hatchling*), Khloe miniature (*Wind-up Khloe*), Estinien miniature, bébé raptor, bébé renard (*Fox Kit*), bébé cabiaï (*Capybara Pup*), lapin nain, hérisson mignon, bébé koala, petit tapir, Chevalier aubergine, Prince oignon, etc. Noms de PNJ français relus quand un seul résultat existait : marchande de mascottes (*Minion Trader*), Marchandréa (*Horrendous Hoarder*), Auriana, Bango Zango. Quêtes : « Le chacal amical » (id 66826, *Man's Best Fiend*), « Le félin orphelin » (66827, *Curiosity Killed the Coeurl*), « Taupologie » (67021, *Thwack-a-Mole*), « De piquants compagnons » (66558, *Zombies Are People Too*), « Aventures imaginaires » (67928, *Keeping Up with the Aliapohs*). Interface : « Encyclopédie des mascottes » (*Minion Guide*, `Addon` 8317). `[O]`

<a id="monter-ses-autres-jobs"></a>
## monter-ses-autres-jobs

Console Games Wiki, pages lues en entier par curl le 2026-12-06, patch 7.58. `[R]`
- *Experience* (https://ffxiv.consolegameswiki.com/wiki/Experience) : sources d'XP des jobs de combat, bonus d'arsenal (+100 % de 1 à 89, +50 % de 90 à 100, uniquement pour les ennemis battus et les ALÉAS, multiplicatif avec « The Heat of Battle »), repas (+3 %, 30 min, 60 min avec plusieurs portions), expérience de repos, actions de compagnie libre (+5/10/15 %), manuel d'escouade (+15 %, 120 min), équipements spéciaux.
- *Duty Roulette* (https://ffxiv.consolegameswiki.com/wiki/Duty_Roulette) : roulette de gain de niveaux (niveau 16 minimum, après Sastasha et L'Hypogée de Tam-Tara), récompenses par roulette, supplément quand le rôle est « en demande », groupes de 1 à 4.
- *Deep Dungeons* (https://ffxiv.consolegameswiki.com/wiki/Deep_Dungeons) : Palais des morts (200 étages, niveaux 1 à 60), Heaven-on-High (100 étages, 60 à 70), Eureka Orthos (100 étages, 81 à 90), Pilgrim's Traverse (100 étages, 91 à 100) ; étages sans groupes constitués par le jeu.
- *The Bozjan Southern Front* (https://ffxiv.consolegameswiki.com/wiki/The_Bozjan_Southern_Front) : flexible 1 à 72 joueurs, niveau 71 (synchro 80), entrée par Gangos.
- *Khloe Aliapoh* (https://ffxiv.consolegameswiki.com/wiki/Khloe_Aliapoh) : PNJ à Idyllée (X:5.7 Y:6.0), quête de niveau 60 « Keeping Up with the Aliapohs » ; détail du carnet dans les notes `game.systemes.carnets-hebdomadaires.*`.
- Noms français (XIVAPI v2) `[O]` : « Repu » (statut *Well Fed*), « manuel militaire de stratégie » (*Squadron Battle Manual*), « Feu du combat » (*The Heat of Battle*, action de compagnie libre, ids 1 et 31 pour I et II).
