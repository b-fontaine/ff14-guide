# Sources — vol, première partie (général, A Realm Reborn, Heavensward, Stormblood)

Compilation du lot « vol-1 », consultée le 2026-12-06 (patch 7.58). Faits reformulés ; coordonnées au format X/Y (carte de zone).

## Sources lues

| Source | URL | Consultée | Patch couvert |
|---|---|---|---|
| CGW — Aether Currents | https://ffxiv.consolegameswiki.com/wiki/Aether_Currents | 2026-12-06 | 7.x (lue en entier ; certaines listes de quêtes d'Heavensward sont en retard sur le jeu) |
| CGW — Aether Compass | https://ffxiv.consolegameswiki.com/wiki/Aether_Compass | 2026-12-06 | 7.x |
| CGW — Flying Mount | https://ffxiv.consolegameswiki.com/wiki/Flying_Mount | 2026-12-06 | 7.x |
| CGW — The Ultimate Weapon | https://ffxiv.consolegameswiki.com/wiki/The_Ultimate_Weapon | 2026-12-06 | 7.x |
| CGW — Patch 5.3 | https://ffxiv.consolegameswiki.com/wiki/Patch_5.3 | 2026-12-06 | 5.3 |
| Lodestone — notes de patch 5.3 | https://eu.finalfantasyxiv.com/lodestone/topics/detail/dec171b9aa6a9b86ea8c3229b193f6c354e4dc8e | 2026-12-06 | 5.3 (officiel) |
| Lodestone — notes de patch 6.0 | https://na.finalfantasyxiv.com/lodestone/topics/detail/bdd208b52ddababad086dc9679e96a8412962edf/ | 2026-12-06 | 6.0 (officiel) |
| Lodestone — notes de patch 7.0 | https://eu.finalfantasyxiv.com/lodestone/topics/detail/c807875c5f8f7529887c86d2955f709eae0231ef/ | 2026-12-06 | 7.0 (officiel) |
| Forum officiel — Aether Currents Comparing Heavensward to Dawntrail | https://forum.square-enix.com/ffxiv/threads/523074 | 2026-12-06 | avis de joueurs, `[?]` |
| XIVAPI v2 (données du jeu, version « 7.58x1 ») | https://v2.xivapi.com/ ; feuilles AetherCurrentCompFlgSet, AetherCurrent, EObjName/EObj, Level, Quest, PlaceName, Addon, EventItem | 2026-12-06 | 7.58x1 |

Illisible : Gamer Escape (403 par requête automatique, même via l'outil de lecture), Eorzea World (page de vérification humaine), Teamcraft (application dynamique). Aucun second site « texte » n'a donc pu recouper CGW ; le recoupement vient des **données du jeu** (XIVAPI), indépendantes de CGW.

## Méthode des coordonnées

- Courants de terrain : feuille `EObjName` (nom « aether current », 153 objets) -> feuille `Level` (position monde de l'objet) -> `EObj.Data` = ligne de `AetherCurrent` -> `AetherCurrentCompFlgSet` (courants par zone). Conversion monde vers carte : c = SizeFactor/100 ; coord = (41/c) * (((v + offset) * c + 1024) / 2048) + 1, avec v = X puis Z du `Level`. Résultat arrondi à 0,1.
- Quêtes : `AetherCurrentCompFlgSet` -> `AetherCurrent.Quest` -> `Quest` (nom EN/FR, niveau, PNJ de départ `IssuerStart`, lieu `IssuerLocation`, prérequis `PreviousQuest`), même conversion.
- Étiquette `[V]` : CGW et données du jeu concordent à 0,6 près (1,0 si CGW donne des entiers). `[R]` : un seul des deux, ou désaccord signalé.
- Les noms français des quêtes, PNJ et zones viennent de `language=fr` de XIVAPI (jamais traduits à la main).

## general

- Le jeu appelle la fenêtre « Vents éthérés » (Addon 2445) et le message « Vents éthérés découverts » (Addon 2448) ; l'objet est « Boussole éthéréenne » (EventItem 2001886). `[V]`
- Les zones depuis Heavensward exigent d'attiser tous les courants ; le menu de suivi est dans Travel du menu principal. CGW `[R]`.
- Boussole : donnée par *Divine Intervention* (quête 67133, niveau 50, majordome des Fortemps, FR « Les chevaliers de l'Azur »). Depuis 6.0, dans l'onglet Collection du menu Devoirs. CGW `[R]` + données `[V]`.
- Nombres : 4 terrain + 5 quêtes = 9 pour HW (5 zones), SB, ShB, EW ; Azys Lla 5 ; Dawntrail 10 + 5 = 15. Lu dans la feuille AetherCurrentCompFlgSet (lignes 1 à 31) `[V]` avec CGW.
- Allègement : notes 6.0 (« le nombre de courants éthérés dans toutes les zones d'Heavensward, Stormblood et Shadowbringers a été réduit », emplacement de certains ajusté ; joueurs remplissant le nouveau seuil : vol accordé) et 7.0 (idem pour Endwalker) `[O]`. Règle « 10 vers 4 à la sortie de l'extension suivante » : CGW `[R]`. Valeur avant 6.0 : CGW dit 10 de terrain ; une recherche web parle de 15 par zone HW (hors Azys Lla : 5) ; non vérifié par zone `[?]`.
- Vitesse en vol : CGW écrit « deux fois la vitesse d'une monture terrestre » `[?]` (non recoupé). Riding Maps et hausse de vitesse de la quête The Ultimate Weapon (Thanalan septentrional, quartiers résidentiels) : CGW `[R]`. Plongée : débloquée par *In Soroban We Trust* `[R]`.
- Contrôles : saut = Espace / Y ; descente Ctrl+Espace / A. CGW `[R]`.

## a-realm-reborn

- *The Ultimate Weapon* (FR « L'ultime passe d'armes », quête 70058, niveau 50, Raubahn, Thanalan septentrional X:15.6 Y:17.0 ; CGW X:15.5 Y:16.9 ; prérequis *Rock the Castrum* / « Assaut sur Castrum Meridianum ») `[V]`.
- Patch 5.3 : vol dans ARR après cette quête ; la quête de chocobo *I Believe I Can Fly* supprimée ; liste officielle des zones : Middle, Lower, Eastern, Western, Upper, Outer La Noscea ; Central, East, South, North Shroud ; Western, Central, Eastern, Southern, Northern Thanalan ; Coerthas Central Highlands ; Mor Dhona. Joueurs ayant déjà fini la quête : vol à la reconnexion, après changement de zone `[O]`.
- La feuille des courants a, pour ARR (ligne 19, territoire 156 Mor Dhona), une seule entrée : cette quête. Pas de courant de terrain `[V]`.
- Exception villes / logements / instances : déduite de la liste, non testée `[M]`.

## heavensward

6 zones. Voir les sections ci-dessous : coerthas, forelands, mists, sea, hinter, azys. Divergences CGW : Avant-pays (CGW cite *Stolen Munitions*, *The Hunter Becomes the Kweh* ; le jeu liste *Natural Repellent*, *Chocobo's Last Stand*), Écume de Dravania (CGW *Hide Your Moogles* ; jeu *The Unceasing Gardener*), Mer de nuages (CGW *Honoring the Past* ; jeu *Search and Rescue* ; CGW signale lui-même un bogue possible), Azys Lla (coordonnées de deux quêtes en désaccord).

## coerthas

Hautes terres du Coerthas occidental (*Coerthas Western Highlands*), feuille AetherCurrentCompFlgSet ligne 1.

Courants de terrain (données du jeu : X Y hauteur ; CGW : X Y, description EN abrégée)

- n°1 : jeu X:30.6 Y:33.8 (Z monde 191.5, EObj 2005536) ; CGW X:30.6 Y:33.7 `[V]`
- n°2 : jeu X:31.1 Y:11.8 (Z monde 164.3, EObj 2006187) ; CGW X:31.1 Y:11.8 `[V]`
- n°3 : jeu X:15.9 Y:22.0 (Z monde 126.8, EObj 2006189) ; CGW X:15.8 Y:22.3 `[V]`
- n°4 : jeu X:9.4 Y:15.0 (Z monde 135.5, EObj 2006190) ; CGW X:9.3 Y:15.0 `[V]`

Quêtes
- Purple Flame, Purple Flame / Une trahison millénaire (id 67144), niveau 51, Estinien, X:16.4 Y:22.5 ; CGW (16.4, 22.4) [V]
- Bridge over Frozen Water / Ouvriers en péril (id 67280), niveau 50, Ingaret, X:32.5 Y:35.9 ; CGW (32.4, 35.8) [V]
- Protecting What's Important / Des ours trop gourmands (id 67295), niveau 51, Luciae, X:16.6 Y:22.6 ; CGW (16.5, 22.5) [V]
- Baby Steps / L'étoffe des chasseurs de dragons (id 67296), niveau 51, Jantellot, X:16.8 Y:22.8 ; CGW (16.7, 22.8) [V]
- For All the Nights to Come / L'ombre du crépuscule (id 67647), niveau 51, Wealdtheow, X:17.0 Y:22.9 ; CGW (16.9, 22.8) [V]

## forelands

Avant-pays dravanien (*The Dravanian Forelands*), feuille AetherCurrentCompFlgSet ligne 2.

Courants de terrain (données du jeu : X Y hauteur ; CGW : X Y, description EN abrégée)

- n°1 : jeu X:37.9 Y:28.4 (Z monde -15.9, EObj 2006195) ; CGW X:37.8 Y:28.3 `[V]`
- n°2 : jeu X:31.3 Y:16.8 (Z monde -47.8, EObj 2006197) ; CGW X:31.2 Y:16.8 `[V]`
- n°3 : jeu X:13.0 Y:14.1 (Z monde -6.0, EObj 2006201) ; CGW X:12.9 Y:14.0 `[V]`
- n°4 : jeu X:30.7 Y:36.3 (Z monde -89.8, EObj 2006204) ; CGW X:30.6 Y:36.2 `[V]`

Quêtes
- Mourn in Passing / Les cimes de Sohm Al (id 67153), niveau 53, Alphinaud, X:23.8 Y:19.6 ; CGW (23.0, 19.0) [V]
- Some Bad News / On a tous nos problèmes (id 67307), niveau 52, Marcechamp, X:32.0 Y:23.0 ; CGW (31.9, 23.9) [R]
- Natural Repellent / Une fumée salvatrice (id 67328), niveau 52, Vath storyteller, X:24.0 Y:19.8 ; CGW absent de la liste actuelle [R]
- Chocobo's Last Stand / Le sale boulot (id 67334), niveau 53, Marcechamp, X:32.0 Y:23.0 ; CGW absent de la liste actuelle [R]
- A Lesson in Humility / Une leçon pour les dragons (id 67338), niveau 53, Ess Khas, X:16.5 Y:23.0 ; CGW (16.4, 23.0) [V]

## mists

L'Écume des cieux de Dravania (*The Churning Mists*), feuille AetherCurrentCompFlgSet ligne 4.

Courants de terrain (données du jeu : X Y hauteur ; CGW : X Y, description EN abrégée)

- n°1 : jeu X:31.0 Y:35.8 (Z monde -43.1, EObj 2006216) ; CGW X:30.9 Y:35.7 `[V]`
- n°2 : jeu X:20.7 Y:27.1 (Z monde -6.8, EObj 2006217) ; CGW X:20.6 Y:27.0 `[V]`
- n°3 : jeu X:7.1 Y:27.5 (Z monde 123.8, EObj 2006218) ; CGW X:7.0 Y:27.4 `[V]`
- n°4 : jeu X:29.4 Y:20.0 (Z monde -25.4, EObj 2006224) ; CGW X:29.3 Y:19.9 `[V]`

Quêtes
- Into the Aery / La colère du dragon (id 67170), niveau 55, Estinien, X:13.4 Y:11.1 ; CGW (13.0, 11.0) [V]
- The Bathing Bully / Se remettre dans le bain (id 67355), niveau 54, Mogret, X:29.9 Y:36.2 ; CGW (29.0, 36.0) [V]
- Road Kill / Passage difficile (id 67359), niveau 54, Mogsy, X:27.5 Y:33.9 ; CGW (27.0, 33.0) [V]
- The Unceasing Gardener / Jardiner n'est pas jouer (id 67365), niveau 54, manic moogle, X:12.2 Y:32.3 ; CGW absent de la liste actuelle [R]
- Waiting to Inhale / Borborygmes et bourdonnements (id 67371), niveau 54, moon-eyed moogle, X:32.9 Y:15.5 ; CGW (32.0, 15.0) [V]

## sea

L'Écume des cieux d'Abalathia (*The Sea of Clouds*), feuille AetherCurrentCompFlgSet ligne 5.

Courants de terrain (données du jeu : X Y hauteur ; CGW : X Y, description EN abrégée)

- n°1 : jeu X:7.6 Y:25.9 (Z monde -57.1, EObj 2006228) ; CGW X:7.6 Y:25.8 `[V]`
- n°2 : jeu X:7.4 Y:20.4 (Z monde -9.2, EObj 2006229) ; CGW X:7.3 Y:20.3 `[V]`
- n°3 : jeu X:19.0 Y:11.7 (Z monde -14.9, EObj 2006231) ; CGW X:18.9 Y:11.6 `[V]`
- n°4 : jeu X:11.3 Y:15.6 (Z monde -36.7, EObj 2006234) ; CGW X:11.2 Y:15.2 `[V]`

Quêtes
- Bolt, Chain, and Island / La pêche à la baleine (id 67183), niveau 57, Alphinaud, X:10.9 Y:13.6 ; CGW (11.0, 14.0) [V]
- Clipped Wings / Délicates ailes félines (id 67284), niveau 50, Laniaitte, X:17.0 Y:37.4 ; CGW (17.0, 37.0) [V]
- Search and Rescue / Les roses égarées (id 67437), niveau 56, Laniaitte, X:17.0 Y:37.4 ; CGW absent de la liste actuelle [R]
- Sleepless in Ok' Zundu / Gazon béni (id 67445), niveau 57, Ganu Vali, X:9.6 Y:14.2 ; CGW (9.6, 14.2) [V]
- Flying the Nest / Réveil difficile (id 67446), niveau 57, Guna Vanu, X:10.6 Y:14.8 ; CGW (10.6, 14.8) [V]

## hinter

Arrière-pays dravanien (*The Dravanian Hinterlands*), feuille AetherCurrentCompFlgSet ligne 3.

Courants de terrain (données du jeu : X Y hauteur ; CGW : X Y, description EN abrégée)

- n°1 : jeu X:37.2 Y:25.6 (Z monde 135.0, EObj 2006205) ; CGW X:37.1 Y:25.5 `[V]`
- n°2 : jeu X:24.6 Y:19.1 (Z monde 73.1, EObj 2006208) ; CGW X:24.5 Y:19.0 `[V]`
- n°3 : jeu X:12.8 Y:16.9 (Z monde 144.7, EObj 2006210) ; CGW X:12.8 Y:16.8 `[V]`
- n°4 : jeu X:13.5 Y:36.2 (Z monde 138.1, EObj 2006214) ; CGW X:13.5 Y:36.1 `[V]`

Quêtes
- Forbidden Knowledge / Dépoussiérage de livres (id 67196), niveau 59, Matoya, X:6.5 Y:6.4 ; CGW (6.0, 6.0) [V]
- Louder than Words / Avec nous ou contre nous (id 67472), niveau 58, Tapklix, X:22.0 Y:18.8 ; CGW (21.0, 18.0) [R]
- Ebb and Aetherflow / L'entretien des éthérites (id 67481), niveau 58, Halfsix, X:7.6 Y:6.8 ; CGW (7.5, 6.7) [V]
- Taking Stock / Les voleurs d'Idyllée (id 67499), niveau 58, Midnight Dew, X:5.6 Y:6.7 ; CGW (5.0, 6.0) [V]
- Saro Roggo's Common Life / Le serviteur poroggo (id 67502), niveau 59, Saro Roggo, X:6.8 Y:6.4 ; CGW (6.0, 6.0) [V]

## azys

Azys Lla (*Azys Lla*), feuille AetherCurrentCompFlgSet ligne 6.

Courants de terrain (données du jeu : X Y hauteur ; CGW : X Y, description EN abrégée)

- aucun courant de terrain `[V]`

Quêtes
- Fetters of Lament / Un dragon aux fers (id 67204), niveau 59, guidance node, X:18.6 Y:31.7 ; CGW (18.0, 31.0) [V]
- Systematic Exploration / Allag, l'autre empire (id 67200), niveau 59, Cid, X:9.6 Y:11.3 ; CGW (21.0, 15.0) [R]
- In Node We Trust / Suivez le guide (id 67201), niveau 59, guidance node, X:9.8 Y:11.0 ; CGW absent de la liste actuelle [R]
- Chimerical Maintenance / L'île des chimères (id 67202), niveau 59, guidance node, X:27.3 Y:10.2 ; CGW (27.0, 10.0) [V]
- Close Encounters of the VIth Kind / Revanche impériale (id 67203), niveau 59, guidance node, X:35.3 Y:24.1 ; CGW (37.0, 11.0) [R]

## stormblood

6 zones : fringes, ruby, yanxia, azim, peaks, lochs. Ruby Sea : courant n°4 sur l'île de Zekki ; CGW indique une grotte sous-marine en X:12.2 Y:25.3 (Z:-1.1) ; les données placent l'objet en X:5.4 Y:26.2, Z monde 36.6, sans accès indiqué `[?]`. *In Soroban We Trust* (« Plongée dans les fonds marins », quête 68020, niveau 63, Soroban, Mer de Rubis X:29.9 Y:17.1 calculé) débloque la plongée selon CGW `[R]`. La note Steppe d'Azim cite *The Children of Azim* (quête 68044, niveau 65, Lyse) pour le courant n°3 de la Steppe d'Azim.

## fringes

Les Marges (*The Fringes*), feuille AetherCurrentCompFlgSet ligne 7.

Courants de terrain (données du jeu : X Y hauteur ; CGW : X Y, description EN abrégée)

- n°1 : jeu X:11.7 Y:16.5 (Z monde 76.7, EObj 2007965) ; CGW X:11.7 Y:16.4 `[V]`
- n°2 : jeu X:24.6 Y:11.5 (Z monde 53.4, EObj 2007967) ; CGW X:24.5 Y:11.4 `[V]`
- n°3 : jeu X:28.0 Y:21.7 (Z monde 89.0, EObj 2007971) ; CGW X:27.9 Y:21.6 `[V]`
- n°4 : jeu X:36.4 Y:17.2 (Z monde 181.0, EObj 2007972) ; CGW X:36.3 Y:17.2 `[V]`

Quêtes
- The Silence of the Gods / L'hospitalité des M (id 68069), niveau 67, Vajra, X:31.7 Y:16.7 ; CGW (31.6, 16.6) [V]
- Magiteknical Failure / Traque en armure (id 68175), niveau 60, Loezkirz, X:8.4 Y:11.3 ; CGW (8.4, 11.2) [V]
- The Hidden Truth / Amères disparitions (id 68197), niveau 61, Serpent Marshal Brookstone, X:9.2 Y:10.9 ; CGW (9.2, 10.9) [V]
- Unexpected Guests / Querelle de chasseurs (id 68352), niveau 67, Prapti, X:27.0 Y:21.0 ; CGW (27.0, 21.0) [V]
- Eyes Bigger than Her Stomach / La peur du ventre vide (id 68357), niveau 67, M'zimzizi, X:30.2 Y:26.2 ; CGW (30.1, 26.1) [V]

## ruby

Mer de Rubis (*The Ruby Sea*), feuille AetherCurrentCompFlgSet ligne 8.

Courants de terrain (données du jeu : X Y hauteur ; CGW : X Y, description EN abrégée)

- n°1 : jeu X:30.0 Y:37.5 (Z monde 15.8, EObj 2007995) ; CGW X:29.9 Y:37.5 `[V]`
- n°2 : jeu X:21.9 Y:9.0 (Z monde 24.0, EObj 2007999) ; CGW X:21.9 Y:9.0 `[V]`
- n°3 : jeu X:35.4 Y:20.4 (Z monde 1.9, EObj 2008002) ; CGW X:35.3 Y:20.4 `[V]`
- n°4 : jeu X:5.4 Y:26.2 (Z monde 36.6, EObj 2008004) ; CGW X:5.3 Y:26.1 `[V]`

Quêtes
- Tide Goes in, Imperials Go Out / Isari, village libéré (id 68026), niveau 63, Lyse, X:6.2 Y:12.4 ; CGW (6.2, 12.3) [V]
- The Price of Betrayal / Curieux butin (id 68209), niveau 62, Yusui, X:31.5 Y:37.1 ; CGW (31.4, 37.1) [V]
- Pulling Double Booty / Sortir la tête de l'eau (id 68223), niveau 62, Hansaku, X:23.5 Y:9.1 ; CGW (23.4, 9.1) [V]
- The Sword in the Stone / Sauter sans avoir l'air sot (id 68229), niveau 62, slender Kojin, X:32.8 Y:18.5 ; CGW (32.7, 18.5) [V]
- The Palace of Lost Souls / Le Palais aux Marées troublées (id 68168), niveau 63, Kurenai, X:20.2 Y:20.2 ; CGW (20.2, 20.1) [V]

## yanxia

Yanxia (*Yanxia*), feuille AetherCurrentCompFlgSet ligne 10.

Courants de terrain (données du jeu : X Y hauteur ; CGW : X Y, description EN abrégée)

- n°1 : jeu X:31.5 Y:29.6 (Z monde 16.4, EObj 2008007) ; CGW X:31.4 Y:29.5 `[V]`
- n°2 : jeu X:24.8 Y:21.3 (Z monde 144.6, EObj 2008008) ; CGW X:24.7 Y:21.2 `[V]`
- n°3 : jeu X:30.7 Y:38.0 (Z monde 32.4, EObj 2008011) ; CGW X:30.6 Y:37.9 `[V]`
- n°4 : jeu X:19.5 Y:32.8 (Z monde 13.3, EObj 2008013) ; CGW X:19.7 Y:32.7 `[V]`

Quêtes
- All the Little Angels / Le premier pas en avant (id 68035), niveau 64, Isse, X:31.3 Y:29.0 ; CGW (31.2, 28.9) [V]
- Something Smells / La bouillie et l'odeur (id 68260), niveau 64, Fukata, X:29.9 Y:15.6 ; CGW (29.9, 15.6) [V]
- Fly, My Pretties / Vis ma vie de riziculteur (id 68264), niveau 64, Honami, X:30.5 Y:17.7 ; CGW (30.5, 17.7) [V]
- Whacking Day / Avoir les foies... de serpents (id 68266), niveau 64, Kohagi, X:30.8 Y:18.1 ; CGW (30.7, 18.0) [V]
- Wolves and Weeds / L'homme-loup est un loup pour l'homme (id 68269), niveau 64, Ryosen, X:30.2 Y:19.0 ; CGW (30.1, 18.9) [V]

## azim

Steppe d'Azim (*The Azim Steppe*), feuille AetherCurrentCompFlgSet ligne 12.

Courants de terrain (données du jeu : X Y hauteur ; CGW : X Y, description EN abrégée)

- n°1 : jeu X:32.9 Y:30.3 (Z monde -19.5, EObj 2008015) ; CGW X:32.8 Y:30.2 `[V]`
- n°2 : jeu X:26.1 Y:11.2 (Z monde 93.4, EObj 2008017) ; CGW X:26.1 Y:11.2 `[V]`
- n°3 : jeu X:23.6 Y:20.5 (Z monde 116.0, EObj 2008019) ; CGW X:23.5 Y:20.4 `[V]`
- n°4 : jeu X:7.6 Y:34.7 (Z monde 7.3, EObj 2008022) ; CGW X:7.5 Y:34.6 `[V]`

Quêtes
- Glory to the Khagan / Jubilation collective (id 68052), niveau 66, Hien, X:31.2 Y:12.2 ; CGW (31.2, 12.1) [V]
- Words Are Very Unnecessary / Un homme de bien des mots (id 68296), niveau 65, Tamachag, X:33.0 Y:28.4 ; CGW (32.9, 28.3) [V]
- Sheep Snatcher / Retrouve-moi un mouton (id 68307), niveau 65, Sukegei, X:28.4 Y:15.0 ; CGW (28.2, 14.8) [V]
- Forty Years and Counting / Quarante ans, toujours Poucet (id 68318), niveau 66, Esugen, X:23.1 Y:23.4 ; CGW (23.0, 23.3) [V]
- Mauci of the Seven Worries / Erreur sur la réincarnation ? (id 68327), niveau 66, Mauci, X:12.8 Y:34.5 ; CGW (12.7, 34.4) [V]

## peaks

Les Pics (*The Peaks*), feuille AetherCurrentCompFlgSet ligne 9.

Courants de terrain (données du jeu : X Y hauteur ; CGW : X Y, description EN abrégée)

- n°1 : jeu X:25.6 Y:6.4 (Z monde 133.9, EObj 2007976) ; CGW X:25.5 Y:6.4 `[V]`
- n°2 : jeu X:16.1 Y:15.9 (Z monde 157.9, EObj 2007978) ; CGW X:16.0 Y:15.8 `[V]`
- n°3 : jeu X:11.8 Y:26.5 (Z monde 304.5, EObj 2007981) ; CGW X:11.7 Y:26.4 `[V]`
- n°4 : jeu X:24.4 Y:30.7 (Z monde 303.8, EObj 2007984) ; CGW X:24.4 Y:30.6 `[V]`

Quêtes
- Liberty or Death / La liberté ou la mort ! (id 68082), niveau 69, Raubahn, X:26.7 Y:36.4 ; CGW (26.7, 36.2) [V]
- Saint Sayer / Les cœurs de pierre (id 68191), niveau 61, Raganfrid, X:24.4 Y:6.9 ; CGW (24.3, 6.8) [V]
- Out of Sight / Le bienfaiteur d'Ala Ghiri (id 68378), niveau 68, Brazen Brook, X:14.9 Y:36.7 ; CGW (14.9, 36.6) [V]
- A Hunger for Trade / Les laissés-pour-compte (id 68387), niveau 68, ponderous porter, X:27.8 Y:28.8 ; CGW (27.7, 28.7) [V]
- Closing Up Shop / Donner sans rien attendre en retour (id 68396), niveau 69, Sagar, X:27.2 Y:36.6 ; CGW (27.1, 36.5) [V]

## lochs

Les Lacs (*The Lochs*), feuille AetherCurrentCompFlgSet ligne 11.

Courants de terrain (données du jeu : X Y hauteur ; CGW : X Y, description EN abrégée)

- n°1 : jeu X:13.9 Y:21.8 (Z monde 10.1, EObj 2007987) ; CGW X:13.8 Y:21.8 `[V]`
- n°2 : jeu X:23.7 Y:37.3 (Z monde 42.0, EObj 2007992) ; CGW X:23.6 Y:37.2 `[V]`
- n°3 : jeu X:35.2 Y:31.9 (Z monde 70.0, EObj 2007994) ; CGW X:35.1 Y:31.9 `[V]`
- n°4 : jeu X:26.7 Y:22.9 (Z monde 78.4, EObj 2007993) ; CGW X:26.7 Y:22.8 `[V]`

Quêtes
- Stormblood / Tempête de sang (id 68089), niveau 70, Pipin, X:32.7 Y:22.9 ; CGW (32.6, 22.9) [V]
- It's a Zu Out There / Ennemi volant parfaitement identifié (id 68413), niveau 69, Munifrid, X:11.4 Y:20.7 ; CGW (11.3, 20.6) [V]
- A Rite to Rest / Âmes errantes (id 68416), niveau 69, Betha, X:11.0 Y:21.1 ; CGW (10.9, 21.0) [V]
- If I Were a Fish / Un secret impérial (id 68417), niveau 69, Dorothe, X:8.2 Y:20.5 ; CGW (8.2, 20.5) [V]
- Are They Ill-tempered / Une résistance à toute épreuve (id 68419), niveau 69, J'zula Tia, X:10.7 Y:22.5 ; CGW (10.6, 22.5) [V]
