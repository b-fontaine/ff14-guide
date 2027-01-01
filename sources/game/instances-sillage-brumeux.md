# Sources — fiche d'instance : Le Sillage brumeux

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Le Sillage brumeux (*Mistwake*) est un donjon de l'épopée de Dawntrail, ajouté par la mise à jour 7.4 `[O]` (16 décembre 2025 `[R]`). Une seule version. Les notes officielles françaises de 7.41, 7.45, 7.5, 7.51, 7.55, 7.56, 7.57 et 7.58 ont été fouillées (« Sillage brumeux », « catoblépas », « Amdusias », « griffon de foudre ») : seule la 7.5 cite le donjon, dans la liste de la mission aléatoire « expert ». Aucun changement de combat signalé : absence de mention, pas une confirmation.

Indépendance des sources. Cinq guides décrivent les combats : Console Games Wiki (CGW), Thonky, Gamer Escape, Game8 (japonais) et Icy Veins. Ils sont rédigés différemment et ne donnent pas les mêmes détails (Gamer Escape donne l'ordre des attaques, Game8 des conseils de placement) : comptés comme indépendants. Quatre datent de la sortie (décembre 2025) ou ne sont pas datés ; Game8 porte la date du 11 décembre 2026. Overgear (plus vague) et dving.net (qui suit CGW) ne servent pas de recoupement ; Overgear sert seulement pour l'ordre des lieux. Leprestore, page d'avant la sortie aux noms de boss inventés, est écarté.

Pas de spoiler : ce fichier est le seul à nommer la quête et les lieux qui dévoilent l'histoire, marqués `SPOILER`. CGW reproduit les répliques du donjon et le nom des PNJ des Renforts, personnages de l'histoire : rien n'en est repris. Les objectifs du jeu nomment les trois boss sans les masquer.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : ajout du donjon, conditions, Renforts, Adjuration, mode exploration, effet « Volonté inébranlable », mission aléatoire « expert » |
| Lodestone FR — notes de la mise à jour 7.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/08da97d52cca7f154f6fd1238a8744f9586bff0d/ | 2027-01-01 | 7.5 | Officiel : le donjon reste dans « expert », avec Le Clyteum |
| Lodestone FR — notes 7.41, 7.45, 7.51 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 7.41 à 7.58 | Officiel : aucune mention du donjon |
| CGW — Mistwake | https://ffxiv.consolegameswiki.com/wiki/Mistwake (`action=raw`) | 2027-01-01 | 7.4 (infobox), non daté | Objectifs, ennemis, attaques des trois boss, coffres |
| Thonky — Mistwake Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/mistwake | 2027-01-01 | 16 décembre 2025 (7.4) | Attaques des trois boss, placement |
| Gamer Escape — FFXIV Dawntrail Guide: Mistwake | https://gamerescape.com/2025/12/19/ffxiv-dawntrail-guide-mistwake/ | 2027-01-01 | 19 décembre 2025 (7.4) | Groupes d'ennemis, attaques dans l'ordre |
| Game8 — ミストウェイク攻略 | https://game8.jp/ff14/750311 | 2027-01-01 | 11 décembre 2026 (site à jour de 7.55) | Attaques des trois boss, conseils |
| Icy Veins — Mistwake Dungeon Guide | https://www.icy-veins.com/ffxiv/mistwake-dungeon-guide | 2027-01-01 | 19 décembre 2025 (7.4) | Liste courte des attaques, ennemis ordinaires |
| Overgear — The Mistwake | https://overgear.com/guides/ffxiv/the-mistwake-dungeon/ | 2027-01-01 | 16 décembre 2025 | Ordre des lieux, salle de chaque boss ; combats décrits vaguement |
| dving.net — Mistwake in FFXIV | https://dving.net/guides/ffxiv-the-mistwake-dungeon-guide | 2027-01-01 | 18 octobre 2026 | Suit CGW : pas compté |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, Quest, BNpcName, PlaceName, Action, Status, ParamGrow, Map, MapMarker (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | version de données a6763f1ad063eb10 | Mission, objectifs, noms français, forme et durée des attaques, repères des cartes |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/x6d9/01 (à `/03`) | 2027-01-01 | même version | Plan des trois parties |

Non lues : la vidéo liée par CGW et la page du wiki Gamer Escape (sans stratégie). Aucun guide écrit en français trouvé.

## sillage-brumeux-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Mistwake | Le Sillage brumeux | ContentFinderCondition 1064 |
| Beyond the Mountains `SPOILER` | Un continent nébuleux `SPOILER` | Quest 70964 |
| Alexandria Crater `SPOILER` | Vestiges d'Alexandrie `SPOILER` | PlaceName 4762 |
| Quan Caverns | grotte de Kwane | PlaceName 5357, carte x6d9/01 |
| Electrope Mine | Mine abandonnée | repère de la carte x6d9/01 |
| Shattered Lair | Territoire des fauves | repère de la carte x6d9/01 |
| Derelict Railway | Voie ferroviaire | repère de la carte x6d9/01 |
| Treno Lowlands | plaine de Tréno | repère de la carte x6d9/02 |
| Treno Thoroughfare | Entrée de Tréno | repère de la carte x6d9/02 |
| Darkgate | Grande Porte de Tréno | repère de la carte x6d9/03 |
| Overture Plaza | Parvis de Tréno | repère de la carte x6d9/03 |
| Codetta Quarter | Quartier périphérique | repère de la carte x6d9/03 |
| Main Street | Avenue principale de Tréno | repère de la carte x6d9/03 |
| Bridge Street | Allée pavée de Tréno | repère de la carte x6d9/03 |
| Town Round | Place de l'hôtel de ville | repère de la carte x6d9/03 |
| Treno catoblepas | catoblépas de Tréno | BNpcName 14270 |
| Amdusias | Amdusias | BNpcName 14271 |
| thundergust griffin | griffon de foudre | BNpcName 14288 |
| Mistwake spirit | âme de foudre brumeuse | BNpcName 14317 |
| Earthquake | Tremblement de terre | Action 43327 |
| Thunder II | Extra Foudre | Action 43331 à 43333 |
| Bedeviling Light | Lumière du diable | Action 43330 |
| Thunder III (catoblépas) | Méga Foudre | Action 43329 |
| Ray of Lightning | Rayon d'éclair | Action 43334, 44825 |
| Petribreath | Pétrihaleine | Action 43335 |
| Thunderclap Concerto | Concerto fracassant | Action 45336, 45337, 45341, 45342 |
| Thunder | Foudre | Action 45343 |
| Bio II | Extra Bactérie | Action 45344, 45345 |
| Galloping Thunder | Galop tonnant | Action 45346, 45347 |
| Burst | Éclatement | Action 45349 |
| Thunder IV | Giga Foudre | Action 45350, 45351 |
| Thunder III (Amdusias) | Méga Foudre | Action 45352 à 45354 |
| Shockbolt | Arc d'éclair | Action 45355, 45356 |
| Thunderspark | Étincelle de foudre | Action 45291 |
| High Volts | Haut voltage | Action 45292 |
| Thundering Roar | Rugissement foudroyant | Action 45295 |
| Storm Surge | Tempête voltaïque | Action 45299 |
| Fulgurous Fall | Chute fulgurante | Action 45301 |
| Rush, Electrogenetic Force | Ruée, Frappe de foudre | Action 45302, 45303 et 45304 |
| Golden Talons | Serres dorées | Action 45305 |
| Thunderstrike | Coup de tonnerre | Action 45208, 46806 |
| Stone Curse | Piège de pierre ou Malédiction pétrificante selon la ligne | Status 437, 1417, 4537, 5058 (ligne de ce combat non identifiée) |
| Arm's Length, Surecast, Interject, Head Graze, Esuna | Portée de bras, Stoïcisme, Interjection, Écorche-tête, Guérison | Action 7548, 7559, 7538, 7551, 7568 |
| Duty Support, Trust | Renforts, Adjuration | notes officielles 7.4 |

## sillage-brumeux-normal

Fiche technique :

- Niveau 100, niveau d'objet minimum 735, 1 à 4 joueurs, 90 minutes `[O]` (notes 7.4, ContentFinderCondition 1064). Pas de synchronisation de niveau d'objet propre à la mission (`ItemLevelSync` 0) ; au niveau 100, `ParamGrow` donne un plafond de 690, inférieur au minimum demandé : son effet réel n'est pas établi `[?]`, la fiche n'en dit rien.
- Renforts, Adjuration et mode exploration `[O]` (notes 7.4). Depuis 7.4, en Renforts ou en Adjuration, un joueur mis K.O. par un boss reçoit à l'essai suivant « Volonté inébranlable », un degré par K.O. (5 au plus), chaque degré évitant un K.O. `[O]`.
- Mission aléatoire « expert » depuis 7.4 ; toujours en 7.5, avec Le Clyteum ; IL moyen demandé pour cette mission aléatoire : 750 depuis 7.5 `[O]`.
- Déblocage : quête d'épopée 70964 (niveau 100, après la quête 70963), genre « Les machinations des Hivernautes » `SPOILER` `[O]` ; CGW, Thonky, Gamer Escape et Icy Veins donnent la même quête `[V]`. Les notes officielles 7.4 masquent la quête et le lieu (« ??? »). La fiche ne la nomme pas : la page du site afficherait son PNJ et son lieu, `SPOILER`.
- Butin : équipement de niveau d'objet 755 `[R]` (CGW, Icy Veins).

Objectifs français du jeu `[O]` (InstanceContentTextData 43100 à 43105) : « Franchir la grotte de Kwane », « Vaincre le catoblépas de Tréno », « Franchir la plaine de Tréno », « Vaincre Amdusias », « Franchir le centre-ville de Tréno », « Vaincre le griffon de foudre ». Les noms anglais correspondent un à un.

Trajet :

- Trois cartes `[O]` : x6d9/01 (grotte de Kwane), x6d9/02 (plaine de Tréno), x6d9/03 (centre-ville de Tréno). Un seul chemin, sans détour `[R]` (Overgear) ; les cartes ne montrent pas d'embranchement.
- Ordre des lieux `[R]` (Overgear), conforme aux repères des cartes : grotte de Kwane, Mine abandonnée, Territoire des fauves (premier boss), Voie ferroviaire, plaine de Tréno, Entrée de Tréno, Grande Porte, Parvis (deuxième boss), Quartier périphérique, Avenue principale, Allée pavée, Avenue principale, Place de l'hôtel de ville (troisième boss).
- Salles des boss `[V]` : CGW (titres des répliques) et Overgear les nomment ; positions lues sur les repères des cartes. Le tracé de la fiche est posé à l'œil.
- On descend le long des rails après le premier boss `[R]` (Icy Veins). Dans la plaine, la foudre tombe par endroits en cercles au sol `[R]` (Gamer Escape).
- Ennemis ordinaires : peu dangereux avant les deux premiers boss, deuxième groupe parfois pénible avant le troisième `[R]` (Icy Veins) ; un zemzelett lance un cercle autour de lui, d'autres un cône ou une ligne vers le joueur qui a le plus d'hostilité `[R]` (Gamer Escape), formes confirmées par la feuille Action (45204 à 45206, 45209).
- Âmes de foudre brumeuses : par trois, Coup de tonnerre, grand cercle (rayon 8) `[V]` (Icy Veins, Gamer Escape, Action 45208). Centré sur elles d'après Icy Veins, posé sur le tank d'après Gamer Escape ; Action 45208 vise un endroit (portée 15). Interruptible d'après Gamer Escape seul `[R]`.

Catoblépas de Tréno :

- Tremblement de terre : dégâts de groupe `[V]` (les cinq guides). Suit toujours Lumière du diable d'après CGW ; dans l'ordre de Gamer Escape, il la suit la première fois et la troisième, mais Rayon d'éclair vient après la deuxième `[?]` : la fiche dit « souvent ».
- Extra Foudre : un cercle sur chaque joueur (rayon 5) et d'autres au sol ; ils brisent les rochers `[V]`. Sept cercles au sol `[R]` (Gamer Escape). Si l'on doit toucher un rocher, viser celui qui est déjà condamné `[R]` (Gamer Escape). Lancé avant chaque Lumière du diable `[R]` (Gamer Escape).
- Lumière du diable : toute la salle, 7 s d'incantation ; s'abriter derrière un rocher, sinon pétrification et K.O. au coup suivant `[V]`. Moins de rochers en fin de combat `[R]` (Game8).
- Méga Foudre : gros coup sur le tank, petit cercle (rayon 4) `[V]` (CGW, Thonky, données du jeu).
- Rayon d'éclair : ligne à partager, brise les rochers `[V]` (CGW, Gamer Escape). Joueur visé : au hasard (CGW, Thonky), le soigneur (Icy Veins) `[?]` ; la fiche dit « un joueur ».
- Pétrihaleine : cône de 120°, dessiné au dernier moment `[V]` (CGW, Thonky ; données du jeu) ; vers un joueur au hasard `[V]` (CGW, Gamer Escape) ; pétrifie `[V]` (CGW, Gamer Escape).

Amdusias :

- Concerto fracassant : orbes autour du boss, touche tout sauf un cône devant ou derrière `[V]` (CGW, Gamer Escape ; Thonky et Game8 : là où il n'y a pas d'orbe).
- Extra Bactérie : dégâts de groupe et bulles de poison `[V]`. Galop tonnant : charges en ligne l'une après l'autre `[V]`, cinq `[R]` (Gamer Escape) ; les bulles touchées changent de couleur (rouge d'après CGW, violet d'après Gamer Escape) et éclatent (rayon 9, Action 45349) `[V]`. Attendre hors de la première ligne, puis aller là où les bulles ont éclaté `[V]` (Thonky, Game8).
- Giga Foudre : dégâts de groupe, fait éclater les bulles restantes `[V]` (CGW, Thonky, Game8).
- Arc d'éclair : gros coup sur le tank `[V]`.
- À partir du troisième Concerto, un cercle de Foudre (rayon 5) sur chaque joueur `[V]` (CGW, Game8 ; Thonky et Gamer Escape le décrivent aussi), qui n'éclate qu'un peu après les ailes `[R]` (Gamer Escape). Game8 conseille de s'écarter dans la zone sûre.
- Méga Foudre : trois coups à partager `[V]`. Joueur visé : le soigneur d'après Icy Veins, au hasard d'après Thonky `[?]`.

Griffon de foudre :

- Étincelle de foudre : dégâts de groupe ; la première entoure la salle de foudre, qui inflige Électrocution `[V]` (CGW, Gamer Escape, Game8). Guérison ne la retire pas `[R]` (Gamer Escape).
- Haut voltage : un cercle par joueur et trois au sol, qui laissent des orbes `[V]` (CGW, Gamer Escape).
- Rugissement foudroyant : le boss va au bord ; des filets d'éclairs partent de lui et des orbes et annoncent des lignes ; deux fois de suite `[V]` (CGW, Gamer Escape). Regarder d'abord le boss, puis les orbes `[R]` (Game8).
- Serres dorées : gros coup sur le tank `[V]`.
- Chute fulgurante : ligne en travers de la salle, repousse de part et d'autre `[V]` ; rester près de la ligne (Thonky, Game8), près du milieu `[V]` (Game8, Gamer Escape). Portée de bras ou Stoïcisme `[V]` (Game8, CGW). Puis une seconde ligne perpendiculaire, plus large, et de nouvelles orbes `[V]` : quatre (CGW, Thonky) ou trois (Gamer Escape) `[?]`. Rugissement foudroyant ensuite `[V]`, depuis le centre `[R]` (CGW). Largeurs : 10, puis 18 (Action 45302, 45304).
- Tempête voltaïque : ligne, puis tourbillon en face, qui tourne autour de la salle et agit comme une orbe pendant deux Rugissement foudroyant `[V]` (CGW, Gamer Escape) ; il s'arrête quand l'incantation commence `[R]` (CGW). Thonky appelle ce passage « Fulgurous Fall » : erreur de nom.

Placements `[?]` : la place des rochers, cercles, orbes, bulles et lignes des schémas est indicative ; le rayon de l'aire de combat du griffon (20 yalms, foudre au-delà) est déduit de la longueur des charges (40, Action 45302), la salle de la carte étant plus grande (rayon 29 environ).
