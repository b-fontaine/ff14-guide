# Sources — fiche d'instance : L'Île de Crèvecarène (normal et brutal)

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Aucune des deux versions n'a de Renforts `[O]` (feuille DawnContent de XIVAPI : aucune ligne pour les missions 23 et 172), et aucune source lue ne signale de refonte : les notes officielles des patchs 6.2 à 6.5 et 7.0 à 7.5 (notes principales, en anglais) ne citent « Hullbreaker » qu'une fois, au 6.2, dans la liste des donjons ouverts au mode Exploration `[O]` ; les pages du Console Games Wiki (CGW) ne portent ni mention « Duty Support » ni section d'historique. C'est une absence de mention, pas une confirmation ; les notes intermédiaires (6.x1, 7.x1…) et celles du 6.1 n'ont pas été relues. Les guides de 2022 (TheGamer) sont donc tenus pour valables, et les données du jeu (feuilles Action et Status de XIVAPI) servent de second appui. Eorzean Tavern reprend CGW presque mot pour mot : pas comptée comme source indépendante.

## sources-lues

Sources lues le 2026-12-31 :

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Hullbreaker Isle | https://ffxiv.consolegameswiki.com/wiki/Hullbreaker_Isle (lu en texte brut, `action=raw`) | 2026-12-31 | 2.3 (infobox), stratégie non datée | Objectifs, trois boss et leurs attaques, coordonnées des coffres ; `modes = explorer` |
| CGW — Hullbreaker Isle (Hard) | https://ffxiv.consolegameswiki.com/wiki/Hullbreaker_Isle_(Hard) (`action=raw`) | 2026-12-31 | 3.3 (infobox), stratégie non datée | Objectifs, ennemis, trois combats, coordonnées des coffres ; `modes = explorer` |
| CGW — pages des quêtes | `…/King_of_the_Hull`, `…/Storming_the_Hull` (`action=raw`) | 2026-12-31 | 2.3 ; 3.3 | Donneur, lieu, prérequis, étapes |
| CGW — pages des boss et des patchs | `…/Sasquatch_(Boss)`, `…/Sjoorm`, `…/Kraken_(Hullbreaker_Isle)`, `…/Ymir_(boss)`, `…/Grand_Storm_Marshal_Slafyrsyn`, `…/Mistbeard`, `…/Patch_7.1` à `…/Patch_7.4` (`action=raw`) | 2026-12-31 | 2.3 ; 3.3 ; 7.x | Fiches sans stratégie ni coordonnées dans le donjon ; aucune mention du donjon dans les patchs 7.1 à 7.4 |
| Lodestone — notes des patchs 6.2, 6.3, 6.4, 6.5, 7.0, 7.1, 7.2, 7.3, 7.4, 7.5 | https://eu.finalfantasyxiv.com/lodestone/special/patchnote_log/ (liens « Patch x.y Notes ») | 2026-12-31 | 6.2 à 7.5 | Recherche du mot « Hullbreaker » : une seule occurrence, au 6.2 (« New dungeons are available for Explorer Mode ») ; aucun ajustement, aucun ajout aux Renforts |
| TheGamer — Hullbreaker Isle Dungeon Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-hullbreaker-isle-dungeon-guide-walkthrough/ | 2026-12-31 | publié le 2022-07-07 (6.x) | Déblocage, parcours, attaques nommées des trois boss |
| TheGamer — Hullbreaker Isle (Hard) Dungeon Guide | https://www.thegamer.com/final-fantasy-14-heavensward-hullbreaker-isle-hard-dungeon-guide-walkthrough/ | 2026-12-31 | publié le 2022-03-12 (6.x) | Déblocage, parcours, attaques nommées des trois combats |
| FFXIV Info — Hullbreaker Isle | https://www.ffxivinfo.com/dungeons/hullbreaker-isle | 2026-12-31 | non daté (texte écrit pour 2.3) | Déblocage, trois boss |
| FFXIV Info — Hullbreaker Isle (Hard) | https://www.ffxivinfo.com/dungeons/hullbreaker-isle-hard | 2026-12-31 | non daté | Déblocage seulement (pas de guide des boss) |
| Eorzean Tavern — Hullbreaker Isle, Hullbreaker Isle (Hard) | https://eorzeantavern.com/hullbreaker-isle/ , https://eorzeantavern.com/hullbreaker-isle-hard/ | 2026-12-31 | « Updated 23 October 2026 · Current for Patch 7.58 » | Réécriture de CGW (mêmes faits, mêmes tournures) : pas comptée comme source indépendante |
| XIVAPI v2, feuilles ContentFinderCondition, DawnContent, Quest, BNpcName, ENpcResident, EObjName, PlaceName, Action, Status, Map (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français ; forme, portée et durée d'incantation des attaques ; cartes ; absence de Renforts |
| Cartes du jeu `s1d5/00` et `s1da/00` | https://v2.xivapi.com/api/asset/map/s1d5/00 , …/s1da/00 | 2026-12-31 | 7.58 | Plan des deux donjons, noms des lieux en alphabet éorzéen |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Missions 23 et 172 ; quêtes 67062 et 67784 |

Illisibles ou sans page : Gamer Escape (défi Cloudflare, 403, pour les deux versions : ses coordonnées de boss n'ont donc pas pu être lues), Icy Veins (404 pour les deux versions), FFXIV Guild (404), Fawnleaper (404). Les vidéos liées par CGW n'ont pas été regardées. Aucun guide en français trouvé.

## crevecarene-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Hullbreaker Isle | l'Île de Crèvecarène | ContentFinderCondition 23 |
| Hullbreaker Isle (Hard) | l'Île de Crèvecarène (brutal) | ContentFinderCondition 172 |
| Lower La Noscea | Basse-Noscea | PlaceName 31 |
| Moraby Drydocks | Chantier naval de Moraby | PlaceName 337 |
| Limsa Lominsa Upper Decks | Limsa Lominsa - Le Tillac | PlaceName 28 |
| Runner's Reel | Breuil des Écumeurs | PlaceName 1378 |
| Hidden Cache | Butin de Barbe-Brume | PlaceName 1379 |
| The Haar | Le Frimas | PlaceName 1380 |
| Survivor Spit | Crique des Naufragés | PlaceName 1381 |
| Hell of Howls | Secteur de dressage militaire | PlaceName 1772 |
| Hell of Malms | Parcours de manœuvre forestier | PlaceName 1773 |
| Hell of Waves | Parcours de manœuvre marin | PlaceName 1774 |
| Maelstrom | Arène du Maelstrom | PlaceName 1775 |
| Bloezoeng, Denston | (mêmes noms) | ENpcResident 1006975, 1009231 |
| sifaka | sifaka | BNpcName 2889 |
| iron leg trap | piège à mâchoire | BNpcName 2891 |
| treasure coffer (monstre) | coffre au trésor | BNpcName 2896 |
| sasquatch | Sasquatch | BNpcName 2901 |
| smallfoot sifaka | sifaka petite-patte | BNpcName 2902 |
| Sjoorm | Sjoorm | BNpcName 2903 |
| kraken | Kraken | BNpcName 2904 |
| kraken's arm | bras du Kraken | BNpcName 2905 |
| tentacle | tentacule du Kraken | BNpcName 2906 |
| geyser | geyser | BNpcName 2907 |
| wild banana tree | bananier sauvage | EObjName 2004062 à 2004065, 2004070, 2004071 (six lignes) |
| stone tablet | tablette étrange | EObjName 2004054 à 2004056 (trois lignes) |
| stone pedestal | piédestal étrange | EObjName 2004057 à 2004059 (trois lignes) |
| Stool Pelt | Catapultage | Action 2206, 2211 |
| Chest Thump | Tambourinage | Action 2207 |
| Streak | Charge primate | Action 2208 |
| Wallop | Taloche tentaculaire | Action 2209, 2219 |
| Clearout | Fauchage | Action 2210, 2218 |
| Ink Blot | Jet d'encre | Action 2212, 2213 |
| Seize ; Hurl | Poigne tentaculaire ; Projection | Action 2215 ; 2216 |
| World's End | Fin du monde | Action 2220 |
| Jaws of Death | Piège à Sasquatch | Action 2227 |
| Upwell | Torrent violent | Action 2228 |
| Spittle Splatter | Éclate-bave | Action 2230 |
| Watery Grave | Geôle aqueuse ; Éclaboussement | Action 2232 ; 2233 |
| Waterwhirl | Trombe d'eau | Action 2234 |
| Surface Breach | Grand jaillissement | Action 2235 |
| Whirlpool | Grand tourbillon | Action 2236 |
| Suppuration | Morsure du feu | Status 375 (« Les PV maximums sont réduits et les dégâts reçus sont augmentés. ») |
| Dropsy | Œdème | Status 272 (« Des dégâts périodiques d'eau sont subis. ») |
| Ink | Sépia venimeux | Status 484 (« Le corps est enduit de sépia du Kraken. La vitesse de déplacement est réduite et des dégâts périodiques sont subis. ») |
| Vulnerability Up | Vulnérabilité augmentée | Status 64 (« Les dégâts reçus sont augmentés. ») |
| Sanguine Sirens targirl / lodeswoman / gunner | manœuvrière / pilote / canonnière des Sirènes sanguinaires | BNpcName 4907, 4908, 4909 |
| battle coeurl | coeurl de combat | BNpcName 4910 |
| Ymir | Ymir | BNpcName 4911 |
| Storm Commander Rhiki | colonelle des tempêtes Rhiki | BNpcName 4906 |
| Grand Storm Marshal Slafyrsyn | grand maréchal des tempêtes Slafyrsyn | BNpcName 4913 |
| Mistbeard (SPOILER : seconde forme du dernier boss du brutal) | Barbe-Brume | BNpcName 4914 |
| firesand keg | tonneau de poudre | BNpcName 4916 |
| Dead or Alive | Mort ou vif | Action 6110 |
| Cannonfire | Canonnade | Action 6112 |
| Excretion | Mucus | Action 6115, 6116 |
| Megavolt | Mégavolt | Action 6117, 6118 |
| Flash Freeze | Glaciation totale | Action 6119 |
| Iceberg | Amas de glace | Action 6120, 6121 |
| Blanket Thunder | Déluge d'éclairs | Action 6124 |
| Lightning Chain | Chaîne d'éclairs | Action 6125 |
| Galadion Ram | Bélier du Galadion | Action 6129 |
| Maelstrike | Lame du Maelstrom | Action 6130 |
| Ghomoro Splitter | Fendeur de Ghomoro | Action 6131, 6132 |
| Spread Shot | Tir dispersé | Action 6133 |
| Leg Graze | Écorche-jambe | Action 6134 |
| Grenado Shot | Tir de grenade | Action 6135 |
| Poison Mist | Brume empoisonnée | Action 6136 |
| Bullet Hell | Grêle de balles | Action 6137 |
| Theriac | Antidote | Action 6138 |
| Blast Trap | Piège explosif | Action 6139 |
| Fetters | Attache | Status 292 (« Toute action est impossible. ») |
| Dirty Venom | Contamination | Status 1067 (« La contamination par un agent toxique réduit les dégâts infligés et les PV maximums. ») |
| Heavy | Pesanteur | Status 14 (« La vitesse de déplacement est réduite. ») |
| Healing Magic Down | Malus de soin | Status 422 (« La puissance curative des sorts de soin est diminuée. ») |
| Damage Up | Bonus de dégâts | Status 61 (« Les dégâts infligés sont augmentés. ») |
| Esuna (action de rôle des soigneurs, niveau 10) | Guérison | Action 7568 |

Les actions 2206 à 2236 se suivent dans la feuille Action et portent les noms que CGW et TheGamer donnent aux attaques du normal ; les actions 6110 à 6139 portent ceux du brutal : c'est ce qui rattache ces lignes au donjon. Plusieurs états portent le même nom sur plusieurs lignes (Morsure du feu, Œdème, Attache, Pesanteur, Malus de soin, Bonus de dégâts) : le français et la description sont les mêmes sur toutes les lignes lues ; la ligne précise que le donjon applique n'a pas été identifiée.

Ce que la feuille Action dit des attaques `[O]` (type de zone, portée, durée d'incantation) :

- Catapultage (2206) : cercle de rayon 5 posé sur une cible, incantation de 2,5 secondes.
- Tambourinage (2207) : centré sur le lanceur, rayon 50 (toute la salle), sans incantation.
- Charge primate (2208) : charge en ligne, largeur 6.
- Torrent violent (2228) : ligne de 40 sur 4, incantation de 2 secondes. Éclate-bave (2230) : cercle de rayon 8 posé sur une cible, incantation de 3 secondes.
- Trombe d'eau (2234) : cercle de rayon 4. Grand jaillissement (2235) : cercle de rayon 8 autour du lanceur. Grand tourbillon (2236) : rayon 65 (toute la salle). Éclaboussement (2233, *Watery Grave* en anglais) : rayon 50 autour du lanceur.
- Taloche tentaculaire (2209) : ligne de 26 sur 8, sans incantation. Fauchage (2210, 2218) : cône de portée 13, incantation de 4 secondes, sans indicateur au sol (`Omen` vide). Jet d'encre (2212) : cercle de rayon 5 posé sur une cible, incantation de 3 secondes. Fin du monde (2220) : cercle de rayon 23 autour du lanceur.
- Canonnade (6112) : cercle de rayon 7, incantation de 3 secondes. Mort ou vif (6110) : ligne de 40 sur 3, incantation de 3 secondes.
- Mucus (6116) : cercle de rayon 3, incantation de 3 secondes. Mégavolt (6118) : incantation de 7 secondes. Déluge d'éclairs (6124) : rayon 40, incantation de 3 secondes. Glaciation totale (6119) : rayon 40, incantation de 4 secondes. Amas de glace (6120) : incantation de 5 secondes ; (6121) : cercle de rayon 6.
- Bélier du Galadion (6129) : cône de portée 20. Lame du Maelstrom (6130) : rayon 40. Fendeur de Ghomoro (6132) : cercle de rayon 4, incantation de 3 secondes. Tir dispersé (6133) : cône de portée 8. Tir de grenade (6135) : cercle de rayon 5, incantation de 5 secondes. Brume empoisonnée (6136) : rayon 50. Grêle de balles (6137) : rayon 50, incantation de 13 secondes.

Non trouvés ou non rattachés : *Water Puddle* (nom que CGW donne à une zone de Sjoorm ; aucune action de ce nom dans le bloc, sans doute l'Éclate-bave de TheGamer `[?]`) ; *Tunnel* et *Burrow* (CGW) : aucune ligne de ce nom dans le bloc ; *Scoop* (CGW) et *Tentacle Toss* (TheGamer) : aucune ligne de ce nom dans le bloc, où figurent en revanche Poigne tentaculaire (*Seize*) et Projection (*Hurl*) `[?]` ; *Banana Bunch* : aucun nom français trouvé, la fiche dit « bananes ». Le rapport entre les pièges *Jaws of Death* de TheGamer, l'action 2227 « Piège à Sasquatch » et le monstre 2891 « piège à mâchoire » est déduit du voisinage des lignes `[?]` : la fiche dit seulement « des pièges au sol ».

Quêtes `[O]` (cache du jeu, XIVAPI Quest) :

- 67062 « Le trésor caché de Crèvecarène » (*King of the Hull*), niveau 50, quête annexe de Mor Dhona ; prérequis 70058 « L'ultime passe d'armes » (*The Ultimate Weapon*, épopée).
- 67784 « Retour à Crèvecarène » (*Storming the Hull*), niveau 60, quête annexe de Limsa Lominsa ; prérequis 67205 « Les yeux rivés au ciel » (*Heavensward*, épopée) et 67062.
- Dans le cache, le champ `ouvre_mission` de ces deux quêtes est vide : le lien entre quête et mission vient de CGW (`unlocks`), de TheGamer et de FFXIV Info `[V]`.

Missions `[O]` (XIVAPI ContentFinderCondition, cache du jeu) : mission 23, niveau 50, IL 70 (synchronisé à 110), 4 joueurs, carte `s1d5/00` ; mission 172, niveau 60, IL 200, 4 joueurs, carte `s1da/00`.

Cartes `[O]` (XIVAPI Map) : `s1d5/00` (normal, Map 168) et `s1da/00` (brutal, Map 297), une seule carte chacune, SizeFactor 200, sans décalage. Une coordonnée du jeu *c* tombe à (c − 1) × 4,88 % de l'image (formule de `tools/cartes.py`). Les deux cartes montrent le même chemin, sans embranchement, de la Crique des Naufragés (*Survivor Spit*, sud-est) à l'ouest. Elles portent des noms en alphabet éorzéen ; leur lecture est la mienne, appuyée sur les lignes voisines de PlaceName (1378 à 1381 pour le normal ; 1772 à 1775, plus 1378, 1379 et 1381, pour le brutal).

## crevecarene-normal

L'Île de Crèvecarène, mission 23 : niveau 50, IL 70, synchronisé à l'IL 110, 4 joueurs (1 tank, 1 soigneur, 2 DPS) `[O]` (cache du jeu ; CGW donne les mêmes chiffres). Pas de Renforts `[O]` (DawnContent ; CGW : `modes = explorer`).

- Entrée en Basse-Noscea (*Lower La Noscea*), 26, 36 `[R]` (CGW, infobox) ; la quête fait embarquer au Chantier naval de Moraby (*Moraby Drydocks*) `[R]` (CGW, page de la quête).
- Déblocage : quête annexe *King of the Hull* (« Le trésor caché de Crèvecarène »), donnée par Bloezoeng à Mor Dhona (22.1, 8.7), disponible après la quête d'épopée *The Ultimate Weapon* (« L'ultime passe d'armes ») `[V]` (CGW, TheGamer, FFXIV Info ; prérequis confirmé par les données `[O]`). Étapes : parler à Denston à Limsa Lominsa, puis au Chantier naval de Moraby, entrer dans le donjon, revenir voir Denston `[R]` (CGW). Donjon facultatif : « optional level 50 dungeon » `[V]` (CGW, TheGamer).
- Objectifs affichés par le jeu, dans l'ordre : *Defeat the sifakas* (0/5), *Slay the sasquatch*, *Find the stone tablets* (0/3), *Slay Sjoorm*, *Navigate the geysers* (0/2), *Dismember the arms and tentacles* (0/10) `[R]` (CGW).
- Trois boss, dans cet ordre : Sasquatch, Sjoorm, le Kraken `[V]` (CGW, TheGamer, FFXIV Info).

Parcours :

- Première partie : cinq sifakas à vaincre, tous sur le chemin principal ; des pièges posés au sol (*Jaws of Death*) font de gros dégâts et immobilisent quelques secondes : les contourner `[R]` (TheGamer ; les cinq sifakas sont aussi le premier objectif `[V]`).
- Après le premier boss : trois tablettes étranges (*stone tablets*) à trouver pour ouvrir le passage. Elles sont dans certains coffres au trésor, qui deviennent des monstres (« Mimics ») quand on les ouvre ; le coffre qui tient une tablette change d'une visite à l'autre `[R]` (TheGamer). Les trois tablettes sont aussi le troisième objectif `[V]` ; un monstre nommé « coffre au trésor » figure dans le bloc du donjon (BNpcName 2896) `[O]`.
- Après le deuxième boss : l'objectif *Navigate the geysers* (0/2) `[R]` (CGW) ; aucune source lue ne décrit ce passage. La fiche dit seulement qu'il y a deux geysers à emprunter.
- Coffres (CGW) : 15.4, 8.3 (trois coffres donnés au même point, à 0,1 près) et 5.3, 10.3 `[R]`.

Emplacements sur la carte `s1d5/00` (posés à l'œil, positions en % de l'image) :

- La carte montre un seul chemin, sans embranchement, entre la Crique des Naufragés (*Survivor Spit*, extrémité sud-est, vers 82.6 %, 83.2 %) et quatre plates-formes rondes à l'extrémité ouest, marquées *The Haar* (Le Frimas). Le dernier boss se combat sur quatre plates-formes `[V]` (CGW, TheGamer, FFXIV Info), et la quête envoie « to the wreck of the Haar » `[R]` (CGW) : le Kraken est donc à l'ouest, et l'entrée à l'autre bout, à la Crique des Naufragés. Entrée : déduite, aucune source lue ne la situe `[?]`.
- Le chemin traverse deux salles rondes nommées : le Breuil des Écumeurs (*Runner's Reel*, vers 71.5 %, 49.2 %), puis le Butin de Barbe-Brume (*Hidden Cache*, vers 42.0 %, 38.0 %). La fiche y place Sasquatch puis Sjoorm, parce que ce sont les deux seules salles rondes nommées entre l'entrée et le Kraken et que les boss se suivent dans cet ordre : déduction, aucune source lue ne situe ces deux boss `[?]`.
- Tracé de la fiche : il suit le chemin de la carte d'un bout à l'autre `[?]` (posé à l'œil).

Sasquatch :

- Six bananiers sauvages (*Wild Banana Tree*) au bord de l'arène ; en secouer un fait tomber un régime de bananes `[V]` (CGW : six ; TheGamer ; six lignes EObjName).
- Tambourinage (*Chest Thump*) : de temps en temps, Sasquatch a faim et se frappe le torse à répétition ; chaque coup blesse tout le groupe `[V]` (CGW, TheGamer ; Action 2207 : toute la salle) et ajoute un cumul de Vulnérabilité augmentée `[V]` (TheGamer, FFXIV Info). TheGamer : il prend aussi beaucoup moins de dégâts pendant ce temps `[R]`.
- Pour l'arrêter : secouer un bananier ; il cesse, va manger les bananes et se calme un moment `[V]` (CGW, TheGamer, FFXIV Info). Les bananes lui donnent un bonus de dégâts qui se cumule `[V]` (CGW : « stacking damage buff » ; TheGamer : « permanent damage buff ») : ne secouer qu'un bananier à la fois `[R]` (CGW).
- Sifakas petite-patte (*Smallfoot Sifaka*) : ils apparaissent quand le boss commence Tambourinage et courent manger les bananes à sa place ; il faut les tuer d'abord, ou les tenir loin des bananes `[V]` (CGW, TheGamer, FFXIV Info). TheGamer : sans trop tarder, sinon Tambourinage devient intenable `[R]`.
- Catapultage (*Stool Pelt*) : zone en cercle sur un joueur au hasard ; on en sort `[V]` (CGW, TheGamer ; Action 2206 : cercle de rayon 5, incantation de 2,5 secondes).
- Charge primate (*Streak*) : il marque un joueur puis charge vers lui, en blessant ce qui est sur son passage ; le joueur visé s'écarte du groupe `[V]` (charge en ligne : TheGamer ; FFXIV Info : « Streak dashes across the arena » ; Action 2208 : charge en ligne, largeur 6). La marque et la consigne de s'écarter ne viennent que de TheGamer `[R]`. CGW ne cite pas cette attaque.

Sjoorm :

- Torrent violent (*Upwell*) : longue ligne devant lui `[V]` (CGW, TheGamer ; Action 2228 : ligne de 40 sur 4) ; inflige Œdème, une perte de vie continue qui se cumule et que Guérison ne retire pas `[R]` (TheGamer).
- Éclate-bave (*Spittle Splatter*) : grande zone en cercle, qui inflige Œdème `[R]` (TheGamer ; Action 2230 : cercle de rayon 8 posé sur une cible, incantation de 3 secondes `[O]`). CGW décrit sous le nom *Water Puddle* une grande zone sous chaque joueur, qui frappe après quelques secondes : sans doute la même attaque `[?]`. Les deux disent d'en sortir `[V]`.
- Bulles : de grosses bulles d'eau (*Watery Grave* chez CGW, Geôle aqueuse) apparaissent dans la salle, en grille de trois sur trois d'après CGW. Y entrer immobilise et blesse un peu : on n'y entre pas, sauf pour le Grand tourbillon `[V]` (CGW, TheGamer, FFXIV Info). CGW : une bulle aspire le joueur qui se tient trop près de l'endroit où elle apparaît `[R]`.
- Sjoorm s'enfouit et devient impossible à cibler, puis fait l'une de deux choses, en alternance d'après CGW `[R]` :
  - il traverse la salle sous terre, vers un joueur au hasard d'après CGW, en faisant jaillir de petites zones d'eau au-dessus de lui (*Tunnel* chez CGW ; Trombe d'eau, *Waterwhirl*, chez TheGamer, qui ajoute Œdème), et ressort par Grand jaillissement (*Surface Breach*), qui frappe fort autour de lui ; on suit son déplacement (une flaque d'eau qui bouge au sol, d'après FFXIV Info) et on s'en écarte `[V]` (CGW, TheGamer, FFXIV Info ; Action 2235 : cercle de rayon 8 autour du lanceur) ;
  - Grand tourbillon (*Whirlpool*) : il gagne le centre, une grande zone qui pulse couvre la salle, les joueurs sont aspirés vers le centre et frappés, puis frappés de nouveau quand il ressort ; on y échappe en entrant dans une bulle `[V]` (CGW, TheGamer, FFXIV Info ; Action 2236 : toute la salle). Quand entrer : CGW dit qu'entrer trop tôt ou trop tard ne protège pas, FFXIV Info d'entrer quand le sol tourbillonne, TheGamer dès que Sjoorm s'enfouit ; la fiche suit CGW et FFXIV Info, puisque l'enfouissement peut aussi annoncer la traversée `[R]`.
- CGW : les bulles éclatent en blessant tout le groupe `[R]` (Action 2233 Éclaboussement, rayon 50 `[O]`).

Kraken :

- On ne tue pas le Kraken : on détruit ses bras et ses tentacules, dix en tout (objectif 0/10) ; huit bras et deux tentacules `[V]` (FFXIV Info : « 8 arms and two tentacles » ; CGW, liste des attaques : quatre plates-formes, un bras puis un second sur chacune, puis deux tentacules, ce qui fait le même compte). L'introduction de CGW écrit pourtant « 10 of its arms, two per platform », et TheGamer « ten arms and two tentacles » : non repris, l'objectif du jeu compte dix membres en tout.
- Quatre plates-formes entourées d'eau ; on passe de l'une à l'autre par les geysers (*Waterspouts*, *geysers*) de leur bord `[V]` (CGW, TheGamer, FFXIV Info). Un bras du Kraken (*Kraken's Arm*) par plate-forme ; quand il meurt, un second apparaît au même endroit `[V]` (CGW, TheGamer).
- Chaque passage par un geyser donne un cumul de Morsure du feu (*Suppuration*) : vie maximale réduite et dégâts reçus augmentés ; il faut donc sauter le moins possible `[V]` (CGW : 15 secondes par cumul ; TheGamer ; FFXIV Info ; description officielle du Status).
- Tentacule du Kraken (*Tentacle*) : apparaît après quatre bras détruits ; sa mort en fait venir un second, le dernier `[R]` (CGW). À tuer en priorité sur les bras `[V]` (CGW, FFXIV Info). Il suit le tank d'une plate-forme à l'autre : le tank évite de sauter `[R]` (CGW). Il saisit un joueur et le jette sur une autre plate-forme (*Scoop* chez CGW, *Tentacle Toss* chez TheGamer) ; le joueur revient vers le groupe `[V]` (CGW, TheGamer, FFXIV Info).
- Fin du monde (*World's End*) : un joueur (deux plus tard dans le combat) est marqué d'une icône verte ; quelques secondes après, une tornade tombe là où il se tient, puis explose quelques secondes plus tard en très large zone. Le joueur marqué saute sur une autre plate-forme, y dépose la tornade et revient `[V]` (CGW, TheGamer, FFXIV Info ; Action 2220 : cercle de rayon 23). CGW : la déposer au bord le plus éloigné, la zone est assez grande pour toucher la plate-forme voisine ; le reste du groupe se colle au bord opposé `[R]`.
- Jet d'encre (*Ink Blot*, *Inkblot*) : zone en cercle sur un joueur, qui laisse une flaque d'encre ; l'encre ralentit et fait perdre de la vie en continu `[V]` (CGW, TheGamer ; description officielle du Status 484 Sépia venimeux). TheGamer : changer de plate-forme retire l'effet, au prix de cumuls de Morsure du feu `[R]`.
- Taloche tentaculaire (*Wallop*) : les sources divergent. CGW : cône devant le bras ; TheGamer : le centre de la plate-forme, on l'évite près du bord ; feuille Action : ligne de 26 sur 8 `[?]`.
- Fauchage (*Clearout*) : les sources divergent. CGW : anneau, on l'évite collé au bras ; TheGamer : large cône ; feuille Action : cône de portée 13, incantation de 4 secondes, sans indicateur au sol `[?]`. Les deux guides s'accordent sur le recul, qui peut jeter dans un geyser `[V]`.
- La fiche range ces deux attaques dans une phase étiquetée `?` et donne un placement qui vaut dans toutes les lectures : sur le flanc du bras et contre lui, jamais en face, et pas dos à un geyser.

## crevecarene-brutal

L'Île de Crèvecarène (brutal) (*Hullbreaker Isle (Hard)*), mission 172 : niveau 60, IL 200, 4 joueurs (1 tank, 1 soigneur, 2 DPS) `[O]` (cache du jeu ; CGW). Donjon de Heavensward, ajouté au patch 3.3 `[R]` (CGW, FFXIV Info ; TheGamer écrit 3.2 : divergence, la fiche ne cite pas le patch). Donjon différent du normal : autres boss, autre carte (`s1da/00`), même île `[O]`. Entrée en Basse-Noscea, 26.9, 36.0 `[R]` (CGW, infobox). Pas de Renforts `[O]` (DawnContent ; CGW : `modes = explorer`).

- Déblocage : quête *Storming the Hull* (« Retour à Crèvecarène »), donnée par Denston à Limsa Lominsa - Le Tillac (11.0, 10.4) `[V]` (CGW, TheGamer, FFXIV Info ; données du jeu). Il faut avoir terminé la quête d'épopée *Heavensward* (« Les yeux rivés au ciel ») et la quête du donjon normal, *King of the Hull* `[V]` (CGW, TheGamer ; prérequis 67205 et 67062 dans les données `[O]`). Étapes : parler à Denston au Chantier naval de Moraby, faire le donjon, revenir à Limsa Lominsa `[R]` (CGW).
- CGW (page de la quête) : malgré son nom, le donjon n'est pas plus difficile qu'un donjon d'épopée `[R]`.
- Objectifs affichés par le jeu, dans l'ordre : *Clear the Hell of Howls*, *Defeat the Sanguine Sirens*, *Clear the Hell of Malms*, *Defeat Ymir*, *Clear the Hell of Waves*, *Defeat Eynzahr* `[R]` (CGW).
- Trois combats de boss, dans cet ordre : les Sirènes sanguinaires (*Sanguine Sirens* ; « Maelstrom Trial » chez TheGamer), Ymir, puis le grand maréchal des tempêtes Slafyrsyn (*Grand Storm Marshal Slafyrsyn*), qui change de forme en cours de combat `[V]` (CGW, TheGamer). SPOILER : sa seconde forme porte le nom Barbe-Brume (*Mistbeard*) ; la fiche ne le nomme pas.
- Parcours : dans la première partie, des cercles de lumière apparaissent pendant les combats contre les monstres ordinaires ; ils renforcent les ennemis qui s'y tiennent (attaque et vitesse d'incantation) : on en sort les ennemis `[R]` (TheGamer). Vers la fin, la colonelle des tempêtes Rhiki (*Storm Commander Rhiki*), un adversaire plus coriace juste avant le dernier boss, inflige au tank un effet qui augmente les dégâts qu'il reçoit : le soigneur surveille sa vie `[R]` (TheGamer ; CGW la cite parmi les ennemis).
- Emplacements sur la carte `s1da/00` : un seul chemin, sans embranchement, de la Crique des Naufragés (sud-est, vers 83.2 %, 83.4 %) à une grande salle ronde à l'extrémité ouest (vers 15.4 %, 55.4 %), près de laquelle la carte écrit *Maelstrom* (Arène du Maelstrom, PlaceName 1775). La fiche y place le dernier boss : c'est le bout du chemin et le dernier objectif `[?]` (déduit, aucune source lue ne le situe). Entrée : déduite de même `[?]`. Les Sirènes et Ymir ne sont pas placés : le chemin compte une dizaine de salles rondes, les noms des trois secteurs (*Hell of Howls*, *Hell of Malms*, *Hell of Waves*) sont écrits à côté du chemin et non sur une salle, et aucune source lue ne donne de coordonnée `[?]`. Tracé : posé à l'œil sur le chemin de la carte `[?]`.
- Coffres (CGW) : 12.4, 11.2 ; 10.5, 8.6 ; 7.2, 10.2 ; 5.2, 11.2 `[R]`.

Les Sirènes sanguinaires :

- Plusieurs vagues d'ennemis à la suite : canonnières, pilotes et manœuvrières des Sirènes sanguinaires (*Sanguine Sirens Gunner*, *Lodeswoman*, *Targirl*) ; on esquive des zones en ligne venues des ennemis et des zones en cercle tirées par des canons au large `[V]` (CGW, TheGamer ; Action Mort ou vif, ligne de 40 sur 3 ; Canonnade, cercle de rayon 7). TheGamer : un long combat de monstres ordinaires, à regrouper `[R]`.
- Coeurl de combat (*Battle Coeurl*) : il apparaît relié au soigneur par un lien ; à tuer en priorité `[V]` (CGW, TheGamer). À partir de la deuxième vague, puis aux suivantes `[R]` (CGW ; TheGamer : « periodically »). CGW : il inflige Malus de soin au soigneur et se donne Bonus de dégâts `[R]` ; TheGamer : il attaque le soigneur sans relâche `[R]`.

Ymir :

- Déluge d'éclairs (*Blanket Thunder*) : frappe tout le groupe, puis une chaîne d'éclairs relie deux joueurs et les blesse en continu ; ils la rompent en s'éloignant l'un de l'autre `[V]` (CGW, TheGamer ; Action 6124, rayon 40 ; Action 6125 Chaîne d'éclairs).
- Flaques de mucus (« slime spots » chez CGW, « mud puddles » chez TheGamer ; Action Mucus, cercle de rayon 3) : y entrer inflige Attache (*Fetters*), on ne peut plus agir `[V]` (CGW, TheGamer ; description officielle du Status).
- Mégavolt (*Megavolt*) : on y échappe en entrant dans une flaque de mucus, où l'on est attaché mais protégé `[V]` (CGW, TheGamer). Qui est visé : CGW parle de joueurs marqués d'un drapeau rouge, TheGamer de gros dégâts sur tous les joueurs `[?]` ; la fiche dit à tout le monde d'entrer dans une flaque. Incantation de 7 secondes `[O]` (Action 6118).
- Glaciation totale (*Flash Freeze*) : le sol devient glissant, on glisse sans pouvoir s'arrêter ; puis Amas de glace (*Iceberg*) marque chaque joueur d'un cercle ; chaque cercle laisse un bloc de glace, qui explose quelques secondes plus tard en large zone `[V]` (CGW, TheGamer ; Action 6121 : cercle de rayon 6). Placement : les deux guides disent de ne pas superposer les cercles puis de s'éloigner des blocs `[V]` ; CGW veut les cercles proches les uns des autres, TheGamer veut qu'on s'écarte `[?]`, non tranché.
- TheGamer : plus tard dans le combat, Mégavolt tombe pendant que le sol est glissant `[R]`.

Grand maréchal des tempêtes Slafyrsyn, première forme :

- Bélier du Galadion (*Galadion Ram*) : cône devant lui ; le tank le tient dos au groupe `[V]` (TheGamer ; CGW : le tenir à l'écart du groupe ; Action 6129 : cône de portée 20).
- Lame du Maelstrom (*Maelstrike*) : frappe tout le groupe `[V]` (CGW, TheGamer ; Action 6130, rayon 40).
- Fendeur de Ghomoro (*Ghomoro Splitter*) : des cercles (de feu, d'après CGW) apparaissent au sol puis explosent ; on en sort `[V]` (CGW, TheGamer ; Action 6132 : cercle de rayon 4, incantation de 3 secondes).

Seconde forme (vers 80 % de sa vie d'après TheGamer `[R]`) :

- Tir dispersé (*Spread Shot*) : court cône sur le tank ; le tank garde le boss dos au groupe `[R]` (TheGamer ; Action 6133 : cône de portée 8).
- Brume empoisonnée (*Poison Mist*) : tous les joueurs sont empoisonnés `[V]` ; Guérison ne retire pas l'effet `[R]` (CGW seul ; TheGamer : Contamination, *Dirty Venom*, qui réduit la vie maximale et les dégâts infligés ; description officielle du Status 1067). Puis des coffres apparaissent dans la salle : certains contiennent un antidote, qui guérit un seul joueur ; les autres contiennent une bombe, qui explose sur tout le groupe `[V]` (CGW : potion bleue ; TheGamer ; Actions Antidote et Piège explosif). TheGamer : quatre coffres à antidote ; après un court délai les coffres se referment et cachent leur contenu ; un poison qui n'est pas retiré reste jusqu'à l'occasion suivante `[R]`. Chacun va à son propre coffre `[V]` (CGW, TheGamer).
- Grêle de balles (*Bullet Hell*) : gros dégâts sur tout le groupe, peu après la Brume empoisonnée d'après TheGamer `[V]` (CGW, TheGamer ; Action 6137 : rayon 50, incantation de 13 secondes).
- Écorche-jambe (*Leg Graze*) puis Tir de grenade (*Grenado Shot*) : un joueur au hasard est marqué d'une mire et reçoit Pesanteur (*Heavy*), qui le ralentit fortement ; le boss lance ensuite sur lui une zone en cercle qui fait très mal. Le soigneur retire Pesanteur avec Guérison (*Esuna*) pour que le joueur puisse sortir du cercle `[V]` (CGW, TheGamer ; Action 6135 : cercle de rayon 5, incantation de 5 secondes). CGW : le délai est très court ; si le joueur ne peut pas sortir, le remonter à pleine vie pour qu'il encaisse `[R]`.
- Tonneaux de poudre (*Firesand Kegs*) : le boss en fait apparaître dans la salle, puis les vise un par un ; un tonneau visé explose quelques secondes plus tard en large zone. Frapper un tonneau le repousse, ce qui dégage un abri `[V]` (CGW, TheGamer).
