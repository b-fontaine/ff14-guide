# Sources — jobs DPS magiques et jobs restreints (lot jobs-magiques)

Consultées le 2026-12-06 (via outil de résumé WebFetch : faits reformulés, pas garantis au mot près). État : patch 7.58 ; les guides lus couvrent 7.4 à 7.55.

## Sources lues

| Source | URL | Patch couvert | Remarque |
|---|---|---|---|
| Guide des jobs FR, Mage noir | https://fr.finalfantasyxiv.com/jobguide/blackmage/ | 7.5 | Lue en entier. Pas de niveau de déblocage du job. |
| Guide des jobs FR, Invocateur | https://fr.finalfantasyxiv.com/jobguide/summoner/ | 7.5 | Tronquée : traits après « Galvanisation » et jauge non lus (40 000 derniers caractères). |
| Guide des jobs FR, Mage rouge | https://fr.finalfantasyxiv.com/jobguide/redmage/ | 7.5 | Lue. Ne donne ni classe de base ni niveau de départ. |
| Guide des jobs FR, Pictomancien | https://fr.finalfantasyxiv.com/jobguide/pictomancer/ | 7.5 | Quasi complète (8 600 derniers caractères non lus, sans doute PvP). Ne donne pas le déblocage. |
| Guide des jobs FR, Mage bleu | https://fr.finalfantasyxiv.com/jobguide/bluemage/ | 7.5 | Lue. Pas de liste complète des actions. |
| Guide des jobs FR, Dresseur (Beastmaster) | https://fr.finalfantasyxiv.com/jobguide/beastmaster/ | 7.56 | Lue. |
| Guide des jobs FR, liste | https://fr.finalfantasyxiv.com/jobguide/battle/ | 7.5 | Nom FR de Beastmaster. |
| The Balance, Mage noir | https://www.thebalanceffxiv.com/jobs/casters/black-mage/basic-guide/ | 7.4 (19/12/2025) | Lue. |
| The Balance, Invocateur | https://www.thebalanceffxiv.com/jobs/casters/summoner/basic-guide/ | 7.55 | Lue. |
| The Balance, Mage rouge | https://www.thebalanceffxiv.com/jobs/casters/red-mage/basic-guide/ | 7.4 (27/12/2025) | Lue. |
| The Balance, Pictomancien | https://www.thebalanceffxiv.com/jobs/casters/pictomancer/basic-guide/ | 7.4 (10/08/2025) | Lue ; ouverture et Starstruck non couverts. |
| Console Games Wiki : Black Mage, Summoner, Red Mage, Pictomancer, Blue Mage, Masked Carnivale, Blue Magic Spellbook, Beastmaster | https://ffxiv.consolegameswiki.com/wiki/ (page du job) | 7.5x | Lues partiellement (100 000 premiers caractères). Noms de quêtes en anglais. |
| Icy Veins (BLM 7.55, melding, PCT melding 7.55, BST) | https://www.icy-veins.com/ffxiv/ | 7.1 à 7.56 | **Illisible** (HTTP 403). Seuls les extraits de résultats de recherche sont connus. |
| Recherche web (extraits) | résultats WebSearch, Siliconera, MassivelyOP, Icy Veins | 7.56 | Date de sortie de Beastmaster : 2026-09-08. |
| Essai gratuit (rapport existant) | sources/recherche/2026-12-06-rapport-deep-research.md | 2026-04 | Jusqu'au niveau 80, 4 jeux (ARR à Shadowbringers), 18 jobs. Endwalker et Dawntrail exclus. |

## mage-noir

- [O] Occultiste est la classe de base. Quête initiale « Classe initiale : occultiste » ; niveau de déblocage du job non indiqué sur le guide FR.
- [R] CGW : le Occultiste devient Mage noir au niveau 30. Quêtes citées : « Sylph-management », « Facing Your Demons » (prérequis), job quest « Taking the Black » donnée par Yayake. Formateur : Lalai, Ul'dah - Faubourg de Thal, X:12.9 Y:13.5. Guilde : Guilde des occultistes, Ul'dah - Faubourg de Nald. Noms FR de quêtes non vérifiés.
- [O] Table des actions JcE, traits, jauge (Feu astral, Glace ombrale, Énochien, Cœur ombral, Polyglotte, Symbole paradoxal, Hexagramme astral) : guide FR.
- [R] The Balance 7.4 : boucle Méga Feu, six Giga Feu, Paradoxe, Astre flamboyant, Feu du désespoir, Méga Glace en Glace ombrale I avec Magie prompte ou Triple sort, Giga Glace ; Foudre majeure à renouveler à moins de 3 s ; Polyglotte à ne pas laisser déborder (2 à 80, 3 à 98) ; Amplificateur à la volée ; Manalignements à la volée ; ouverture 5+7 (12 Giga Feu, Vasque de mana au milieu). Multi-cibles : Gel, Infect ou Foudre majeure II en remplissage, Brasier x2, Vasque de mana pour deux Brasier de plus et un Astre flamboyant.
- [R] Stats : Icy Veins 7.3/7.55 (extraits) et Ginx : deux profils, vitesse de sort élevée ou critique élevé ; Arme et Intelligence d'abord.
- [O] Données du jeu relues le 2026-12-28, patch 7.58 : infobulles françaises du cache local des actions (`data/cache/actions.json`, tiré de XIVAPI v2, feuilles Action et ActionTransient) et descriptions des traits (`https://v2.xivapi.com/api/sheet/TraitTransient?rows=<ids>&language=fr&fields=Description`, version de données `a6763f1ad063eb10`). Méga Glace (35) : lancement 3,5 s, dissipe Feu astral et octroie Glace ombrale au plus haut degré. Trait Maîtrise des polarités III (35, T459) : au degré maximal, Feu astral augmente de 80 % la puissance des sorts de feu, réduit de 20 % celle des sorts de glace « et divise par deux leur temps de lancement » ; Glace ombrale fait de même pour les sorts de feu (puissance −30 %). Il n'existe donc pas de « pénalité de 30 % de temps de lancement » pour Méga Glace en Feu astral.

## invocateur

- [O] Arcaniste est la classe de base (quête « Classe initiale : arcaniste ») ; le guide FR donne les quêtes de classe/job associées aux actions (Invocation Topaze : classe ; Invocation Ifrit niv 30 : job).
- [R] CGW : déblocage au niveau 30, quête « Austerities of Flame » (Thubyrgeim), prérequis cités « Sylph-management » et « Sinking Doesmaga ». Formateur Y'mhitra, Vieille Gridania X:10.9 Y:6.3 ; Guilde des arcanistes, Limsa Lominsa. Le Savant (Érudit) est l'autre branche ; « Âme de l'érudit » doit être retirée pour débloquer l'Invocateur.
- [O] Table des actions : guide FR (niveaux 1 à 100). Noms EN des actions déduits des noms FR et de The Balance : [M].
- [R] The Balance 7.55 : boucle Éclat ardent (Searing Light), Sol-Bahamut, puis Bahamut ou Phénix en alternance, chacun suivi de Titan, Garuda, Ifrit ; Titan sans incantation, Ifrit le plus contraignant ; un Méga Ruine et un Giga Ruine entre deux démi-primordiaux ; Aspiration d'énergie 60 s ; Nécrose à garder pour la fenêtre de 2 minutes ; Lux solaris pendant Sol-Bahamut.
- [R] Stats : Icy Veins 6.55 (extrait) : Arme, Intelligence, Critique, Direct, Détermination, vitesse de sort ; non revu pour Dawntrail.

## mage-rouge

- [R] CGW : déblocage possible dès qu'un disciple de la guerre ou de la magie a le niveau 50 ; quête « Taking the Red » (« Distraught Lass »), Ul'dah - Faubourg de Thal X:14.1 Y:11.7 ; le job démarre au niveau 50. Pas de classe de base. Les autres détails (prérequis de quête principale) ne sont pas donnés.
- [O] Guide FR : ne donne ni classe de base ni niveau de départ ; Manafication (niv 60) et VerMiracle (niv 70) sont liés à des quêtes de job.
- [O] Table complète des actions, traits, jauge d'équilibre (mana blanc/noir, cristaux de mana) : guide FR.
- [R] The Balance 7.4 : mana 50|50 pour un combo de mêlée ; écart blanc/noir sous 30 ; combo Riposte enchantée, Zwerchhau enchanté, Redoublement enchanté, puis VerMiracle (si blanc plus bas) ou VerBrasier (si noir plus bas), Calcination, Résolution ; Enhardissement toutes les 2 minutes ; Manafication toutes les 110 s ; VerVie instantané avec Chaîne de sorts ou Magie prompte ; Barrière anti-magie et Embrouillement à utiliser régulièrement.
- [R] Stats : Icy Veins 7.1 (extrait) : Arme, Intelligence/Vitalité, Critique, Détermination = Direct, vitesse de sort.

## pictomancien

- [R] CGW : nécessite Dawntrail et un disciple de la guerre ou de la magie niveau 80 ou plus ; quête « The Joy of Pictomancy » (« Cheerless Hearer »), Vieille Gridania X:8.0 Y:10.3 ; démarre au niveau 80. Pas de classe de base. Le guide FR ne donne pas le déblocage.
- [O] Table complète des actions, traits, jauge de palette, peintures, toiles, symboles : guide FR.
- [R] The Balance 7.4 : combo de base Feu en rouge, Vent en vert, Eau en bleu (25 de jauge et une Peinture blanche) ; Palette soustractive à 50 de jauge puis Glace en cyan, Terre en jaune, Foudre en magenta ; Picto (créature, arme, paysage) pour préparer Imagi ; Imagi Ciel (Starry Muse) toutes les 2 minutes ; Miracle en blanc et Comète en noir pour bouger.
- [R] Stats : Icy Veins 7.55 (extrait) : Intelligence/Vitalité, Critique, Détermination >= Direct, vitesse de sort ; Critique en priorité pour les materias.

## mage-bleu

- [O] Guide FR : DPS magique, job restreint, niveau max 80, commence au niveau 1, sans classe de base. Quête « Escroc, mais pas trop » (Limsa Lominsa, L'Entrepont, X:9.9 Y:11.0 ; la page affiche « 9.9 ; 11.0 »). Prérequis : disciple de la guerre ou de la magie niveau 50, sentinelle incorruptible, quête épique « L'ultime passe d'armes ».
- [O] Actions acquises en observant des monstres ; monter de niveau ne donne aucune action ; totems bleus achetés à « Gaheel Ja » (Ul'dah, Faubourg de Thal, X:12.5 Y:12.9) après « M comme Martyn » ; jusqu'à 24 actions actives, 5 sets enregistrables, set non modifiable en combat ; exclu de nombreux contenus (missions aléatoires, Eurêka, donjons sans fond, JcJ) mais accès à l'Antre des loups ; bonus d'EXP en abattant des ennemis hors missions.
- [R] CGW : le Mage bleu s'obtient avec l'arme Rainmaker ; Mimétisme éthéré (Aetheric Mimicry) : Tank, DPS (+20 % critique et direct), Soigneur (+20 % soins) sur un équipier ; Mascarade (Masked Carnivale, 32 stages) débloquée par la quête « The Real Folk Blues » au niveau 50 ; PNJ Maudlin Latool Ja, Ul'dah - Faubourg de Thal. Nom FR « Mascarade » : [M].
- [R] CGW Blue Magic Spellbook : règles d'apprentissage (toucher l'ennemi, il doit réussir le sort, rester en vie ; taux aléatoire en monde ouvert, 100 % en instance synchronisée) ; exemples : Water Cannon (début), Flying Sardine (Apkallu, Est de La Noscea, niv 30), Bomb Toss, Final Sting (Killer Wespe, Centre de La Noscea), Mind Blast (Tam-Tara Deepcroft), etc. Noms FR des sorts non lus.

## beastmaster

- [O] Guide FR : nom français **Dresseur** (« Job restreint »), classé DPS de mêlée, niveau 1 à 50, sans classe de base, réclame Dawntrail. Quête « Un drôle d'animal » (Aventurier fébrile, Nouvelle Gridania, X:11.8 Y:13.6). Prérequis : Combattant ou Mage niveau 50 et quête épique « L'ultime passe d'armes ».
- [O] Fonctionnement : Jaugeage (évalue la chance de capture) et Capture (marque la cible, à vaincre ensuite ; plus ses PV sont bas, plus la chance est haute) ; bestiaire ; Corne d'appel pour appeler une bête (une seule à la fois) ; jauge de PT, techniques instinctives, combos instinctifs ; Urnes du cornago (bestiaire sans capture), achetées avec des essences bestiales. Pas d'actions de rôle. Exclusions : missions aléatoires, Eurêka, Bozja, Île de Lunule, donjons sans fond, JcJ ; Antre des loups accessible.
- [O] Dédale bestial : donjon solo à plateau avec bêtes, niveau 30 du job et quête « La bête humaine », accès via Lauda, Forêt centrale X:21.9 Y:22.8.
- [R] CGW 7.56 : maître bestiaire de 50 bêtes max, quêtes de job aux niveaux 1, 8, 18, 30, 40 et 50 (tutoriel), alias anglais « Strangers in the Wood » / « Crucible of the Unbroken » = « Un drôle d'animal » / « Dédale bestial » : correspondance [V] par PNJ et coordonnées. Sortie 7.56 le 2026-09-08 [R]. Icy Veins illisible.
- [?] Meilleures bêtes à capturer : aucune source lue.

<a id="verification-xivapi-du-2026-12-06"></a>
## Vérification XIVAPI du 2026-12-06

Source : XIVAPI v2 (`https://v2.xivapi.com/api`, version de données `a6763f1ad063eb10` = patch 7.58), lue le 2026-12-06 avec `language=fr` et `language=en`. Feuilles `ClassJob` (UnlockQuest, StartingLevel, ClassJobParent), `Quest` (Name, ClassJobLevel, ClassJobCategory0, PreviousQuest, IssuerStart, IssuerLocation, ActionReward, Expansion) et `JournalGenre` (listes de quêtes de job et de rôle). Coordonnées calculées avec c = SizeFactor/100 ; coord = (41/c) × (((v + offset) × c + 1024) / 2048) + 1, v = X puis Z du `Level` du donneur, offset = OffsetX puis OffsetY de la `Map`, arrondi à 0,1 `[O]`. Écarts de 0,1 avec Console Games Wiki : arrondi différent, valeur des données retenue.
Constat général : pour les jobs issus d'une classe de base, `ClassJob.StartingLevel` vaut 1 ; le job reprend en pratique le niveau de la classe (30 minimum, imposé par la quête). Pour les jobs autonomes : Machiniste, Chevalier noir, Astromancien 30 ; Samouraï, Mage rouge 50 ; Pistosabreur, Danseur 60 ; Faucheur, Sage 70 ; Rôdeur vipère, Pictomancien 80 ; Mage bleu, Dresseur 1 `[O]`.
Prérequis de quête : `PreviousQuest` vide pour Samouraï, Mage rouge, Pistosabreur, Danseur, Faucheur, Sage, Rôdeur vipère, Pictomancien : la condition de scénario éventuelle n'est pas lisible dans la feuille `Quest` `[?]`.

- **Mage noir** (ClassJob `25`, StartingLevel 1) : quête de déblocage `66609` (Taking the Black / La voix des Marchands), niveau 30 ; prérequis directs : `65889`, `66049` ; guilde de classe : `65719`, `65880`, `65881` ; 19 quêtes dans le genre de journal « Black Mage Quests » (ids `66609` à `68752`).
- **Invocateur** (ClassJob `27`, StartingLevel 1) : quête de déblocage `66627` (Austerities of Flame / Le baptême du feu), niveau 30 ; prérequis directs : `65997`, `66049` ; guilde de classe : `65987`, `65988`, `65989` ; 19 quêtes dans le genre de journal « Summoner Quests » (ids `66627` à `69569`).
- **Mage rouge** (ClassJob `35`, StartingLevel 50) : quête de déblocage `68112` (Taking the Red / Le vagabond rouge), niveau 50 ; prérequis directs : aucun ; 13 quêtes dans le genre de journal « Red Mage Quests » (ids `68112` à `68760`).
- **Pictomancien** (ClassJob `42`, StartingLevel 80) : quête de déblocage `70390` (The Joy of Pictomancy / Entretien d'ébauche), niveau 80 ; prérequis directs : aucun ; 6 quêtes dans le genre de journal « Pictomancer Quests » (ids `70390` à `70395`).
- **Mage bleu** (ClassJob `36`, StartingLevel 1) : quête de déblocage `68728` (Out of the Blue / Escroc, mais pas trop), niveau 50 ; prérequis directs : `70058` ; 26 quêtes dans le genre de journal « Blue Mage Quests » (ids `68728` à `70314`).
- **Dresseur** (ClassJob `43`, StartingLevel 1) : quête de déblocage `71026` (Strangers in the Wood / Un drôle d'animal), niveau 50 ; prérequis directs : `70058` ; 10 quêtes dans le genre de journal « Beastmaster Quests » (ids `71026` à `71035`).
- Quêtes de rôle (magranged) : `69159` à `69164` ; `69662` à `69667` ; `70378` à `70383` (Shadowbringers, Endwalker, Dawntrail) `[O]`.
