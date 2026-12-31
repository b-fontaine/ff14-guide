# Sources — fiche d'instance : Le Gardien du lac

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 2.5. Le patch 6.2 (23 août 2022) lui a ouvert les Renforts et a « ajusté » ses trois combats ; les notes officielles des patchs 6.3 à 7.5 ne le citent plus. Deux guides lus décrivent la version d'après 6.2 : le Console Games Wiki et Thonky (page mise à jour le 1er octobre 2023). Plusieurs de leurs phrases sont identiques mot pour mot : l'un a repris l'autre, ce ne sont donc pas deux sources pleinement indépendantes. Les formes d'attaques lues dans les données du jeu servent de second appui. Aucun guide n'a été revérifié au patch 7.58.

Pas de spoiler : le jeu masque le nom du dernier boss (« ??? ») dans les objectifs de la mission. Ce fichier le nomme parce qu'il faut bien citer les sources (nom SPOILER, à ne pas reprendre tel quel sur le site) ; la fiche l'appelle « le dernier boss ». Les pages lues racontent aussi la quête et la scène finale : rien n'en est repris ici.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2026-12-31 | 6.2 | Officiel : Renforts ajoutés, trois combats « ajustés », sans détail |
| Lodestone FR — notes des mises à jour 6.3, 6.4, 6.5, 7.0, 7.1, 7.2, 7.3, 7.4, 7.5 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (liste) | 2026-12-31 | 6.3 à 7.5 | Recherche de « Gardien du lac » dans chacune : aucune mention. Les mises à jour intermédiaires (6.x1, 7.x5…) n'ont pas été lues |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/5e75d2059af/ | 2026-12-31 | « mise à jour 7.58 » | Composition, niveau, noms français des trois boss ; ne donne pas la quête |
| CGW — The Keeper of the Lake | https://ffxiv.consolegameswiki.com/wiki/The_Keeper_of_the_Lake (lu en texte brut, `action=raw`) | 2026-12-31 | page actuelle, mention du patch 6.2 | Infobox, Renforts, objectifs, ennemis, boss et attaques, coffres |
| CGW — The Rising Chorus | https://ffxiv.consolegameswiki.com/wiki/The_Rising_Chorus (`action=raw`) | 2026-12-31 | 2.5 (infobox) | Quête : donneuse, lieu, « unlocks », quête précédente, étapes |
| CGW — Patch 6.2, Duty Support, Einhander | `…/Patch_6.2`, `…/Duty_Support`, `…/Einhander` (`action=raw`) | 2026-12-31 | 6.2 | Renforts ajoutés au patch 6.2 ; les quatre PNJ ; la page du boss ne donne aucune coordonnée |
| Thonky — The Keeper of the Lake, Dungeon Guide | https://thonky.com/final-fantasy-xiv/duties/the-keeper-of-the-lake | 2026-12-31 | « Page last updated October 1, 2023 » (après 6.2) | Déblocage, parcours objectif par objectif, attaques des trois boss |
| GameSkinny — FFXIV: Keeper of the Lake Dungeon Guide | https://www.gameskinny.com/tips/ffxiv-keeper-of-the-lake-dungeon-guide/ | 2026-12-31 | publié le 22 janvier 2015 (avant 6.2) | Ancienne version des combats : sert seulement à voir ce qui a changé |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, TerritoryType, Quest, Action, Status, BNpcName, EObjName, PlaceName, InstanceContentTextData, ContentRoulette, Map, MapMarker (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, formes et tailles des attaques, cartes, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/l1d1/01 , `…/l1d1/02` , `…/l1d1/03` | 2026-12-31 | même version | Les trois cartes du donjon, 2048 × 2048 |
| Cache du jeu du dépôt : quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Quête 65902 : nom, niveau, genre, lieu, quête précédente |

Illisibles ou non lus : Icy Veins et TheGamer (404, pas de page trouvée pour ce donjon) ; guidestrats.com (404) ; ffxivinfo.com (page d'avant 6.2, non datée, écartée) ; la vidéo liée par CGW (« Updated for 6.2 »), non regardée. Aucun troisième guide décrivant la version d'après 6.2 n'a été trouvé par recherche web.

## gardien-du-lac-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Keeper of the Lake | le Gardien du lac | ContentFinderCondition 32 |
| The Rising Chorus | Le Gardien du lac | Quest 65902 (la quête porte en français le nom du donjon) |
| Best Laid Schemes | Une saisie au rabais | Quest 65901 |
| Einhander | Einhänder | BNpcName 3369 |
| magitek gunship | vaisseau magitek | BNpcName 3373 (et 5559) |
| Midgardsormr (SPOILER : « ??? » dans les objectifs du jeu) | Midgardsormr | BNpcName 3374 |
| mirage dragon | dragon mirage | BNpcName 3375 |
| ceruleum tank | réservoir de céruleum | BNpcName 7862 (et 10918) |
| 6th Cohort signifer | signifer de la 6e cohorte | BNpcName 3359 (et 3180) |
| 6th Cohort vanguard | avant-garde de la 6e cohorte | BNpcName 3357 (et 3179) |
| 6th Cohort colossus | colosse de la 6e cohorte | BNpcName 3358 |
| magitek field inductor | convertisseur de champ de force magitek | BNpcName 3379 |
| imperial identification key | clef d'identification impériale | EObjName 2000837 (plusieurs lignes, même nom) |
| magitek terminal | terminal magitek | EObjName 2000116 (plusieurs lignes, même nom) |
| Resounding Screech | Appel | Action 29270 (lancement, 3 s) |
| Mark XLI Quick-firing Cannon | Canon rapide type XLI | Action 29271 (ligne longue de 40, large de 4, 5 s) |
| Mark XLIII Mini Cannon | Mortier type XLIII | Action 29272 (cercle de rayon 31, 5 s) |
| Aero Blast | Souffle éthéréen | Action 29273 (cercle de rayon 40, 4 s) |
| Ceruleum Explosion | Explosion céruléenne | Action 29275 (cercle de rayon 12, 8 s) |
| Heavy Swing | Swing violent | Action 29620 (une cible, 5 s) |
| Flame Thrower | Crache-flammes | Action 3389 (`CastType` 3, cône de rayon 12, 3,5 s) |
| Carpet Bomb | Tapis de bombes | Action 3391 (lancement, 1 s) et 3392 (cercle de rayon 5, 3 s) |
| Blitz | Frappe éclair | Action 3393 (`CastType` 8, immédiat) |
| Garlean Fire | Napalm magitek | Action 3394 (cercle de rayon 5) |
| Phantom Kin | Invocation de fantômes | Action 29277 (lancement, 4 s) |
| Phantom Inner Turmoil | Commotion intérieure fantôme | Action 29278 (cercle de rayon 22, 7 s) |
| Phantom Outer Turmoil | Commotion extérieure fantôme | Action 29279 (`CastType` 13, un cône, portée 39, 7 s : pas un anneau) |
| Phantom Admonishment | Admonestation fantôme | Action 29280 (ligne longue de 40, large de 12, 7 s) |
| Animadversion | Aversion | Action 29281 et 29282 (cercle de rayon 50, 7 s) |
| Akh Morn | Akh Morn | Action 29283 (cercle de rayon 6, 5 s) et 29284 (même cercle, immédiat) |
| Antipathy | Antipathie | Action 29285 (lancement, 4 s), 29286 (cercle de rayon 6), 29287 (anneau jusqu'au rayon 12), 29288 (anneau jusqu'au rayon 20) |
| Admonishment | Admonestation | Action 29290 (ligne longue de 40, large de 12, 2 s) et 29889 (même ligne, 4 s) |
| Inner Turmoil | Commotion intérieure | Action 29888 (cercle de rayon 22, 4 s) |
| Outer Turmoil | Commotion extérieure | Action 3400 (`CastType` 3, un cône, portée 31, 4 s : pas un anneau ; ligne d'origine, aucune ligne récente de ce nom) |
| Disgust | Répugnance | Action 29891 (lancement, 4 s) et 29892 (cercle de rayon 20) |
| Condescension | Condescendance | Action 29602 (une cible, 5 s) |
| Burns | Brûlure | Status 250 (« Des dégâts périodiques de feu sont subis. ») ; plusieurs lignes portent ce nom |
| Mor Dhona | Mor Dhona | PlaceName 26 |
| The Rising Stones | Refuge des roches | PlaceName 481 |
| Forecastle | Niveau inférieur | PlaceName 1525 (carte `l1d1/01`) |
| Quarterdeck | Niveau intermédiaire | PlaceNameSub de la carte `l1d1/02` |
| Stern | Niveau supérieur | PlaceNameSub de la carte `l1d1/03` |
| Agrius Hull | Coque de l'Agrius | PlaceName 1503 |
| Provisional Research Camp | Laboratoire impérial | PlaceName 1504 |
| Ceruleum Spill | Canaux de céruleum | PlaceName 1505 |
| The Keeper's Spine | Épine du Gardien | PlaceName 1506 |
| The Forsworn Promise | Lice du Pacte | PlaceName 1507 |
| Clear the Agrius hull | Franchir la coque de l'Agrius | InstanceContentTextData 7500 |
| Deactivate the Garlean barriers | Désactiver les terminaux magitek | InstanceContentTextData 7501 |
| Clear the ceruleum spill | Franchir les canaux de céruleum | InstanceContentTextData 7502 |
| Defeat ??? | Vaincre ??? | InstanceContentTextData 7503 |
| Duty Roulette: High-level Dungeons | Mission aléatoire : donjons avancés | ContentRoulette 2 |

Les actions 29270 à 29290, 29602, 29620 et 29888 à 29892 `[O]` portent exactement les noms des attaques que CGW et Thonky attribuent à Einhänder et au dernier boss d'après 6.2 ; les lignes 29277 à 29290 se suivent dans la feuille Action. Rien dans les données lues ne rattache une action à un boss : c'est la concordance des noms et la suite des lignes qui font penser que ce sont celles de la refonte de 6.2 (interprétation). Les formes et tailles ci-dessus en viennent (`CastType` : 2 = cercle, 10 = anneau, 12 = ligne, 3 et 13 = cône, 8 = charge vers la cible, 1 = une cible ; `EffectRange`, `XAxisModifier`, `Cast100ms`). Pour le vaisseau magitek, aucun bloc récent n'a été trouvé : les lignes 3389 à 3394, d'origine (patch 2.5), sont les seules qui portent ces noms à côté de celles des deux autres boss ; elles ne disent pas ce que 6.2 a changé au combat `[?]`.

Une seule mission porte ce nom : la recherche de « Keeper of the Lake » dans ContentFinderCondition ne rend que la ligne 32. Il n'existe pas d'autre difficulté `[O]`. La mission pointe sur le territoire 1063 (`l1d1_re`), le territoire refait `[O]`.

Quête `[O]` (XIVAPI et cache du jeu) : 65902 « Le Gardien du lac » (*The Rising Chorus*), genre « Chroniques de la 7e ère astrale » (quête d'épopée de la fin des suites de A Realm Reborn), niveau 50, donnée par Tataru au Refuge des roches (*The Rising Stones*), après 65901 « Une saisie au rabais » (*Best Laid Schemes*). Le champ `InstanceContentUnlock` de la quête est vide (le cache du dépôt donne donc `ouvre_mission: null`), mais son script porte `INSTANCEDUNGEON0 = 32` : la quête envoie bien dans cette mission `[O]`.

Cartes `[O]` (XIVAPI Map 201, 202, 203) : `l1d1/01` « Niveau inférieur » (*Forecastle*), `l1d1/02` « Niveau intermédiaire » (*Quarterdeck*), `l1d1/03` « Niveau supérieur » (*Stern*), SizeFactor 200, sans décalage. Le jeu ne rattache à la mission que la première. Chaque carte ne montre que son étage. Une coordonnée du jeu *c* tombe à (c − 1) × 200 / 100 / 41 × 100 % de l'image, la formule de `tools/cartes.py`.

Repères `[O]` (XIVAPI MapMarker 153, 154, 155), en pixels de l'image :

- carte 01 : Coque de l'Agrius, 1061 × 991, soit 51.8 %, 48.4 % ; passage vers le Niveau intermédiaire, 1002 × 1018, soit 48.9 %, 49.7 % ;
- carte 02 : passage vers le Niveau inférieur, 829 × 848, soit 40.5 %, 41.4 % ; Laboratoire impérial, 829 × 676 ; Canaux de céruleum, 1042 × 726, soit 50.9 %, 35.4 % ; passage vers le Niveau supérieur, 1042 × 794, soit 50.9 %, 38.8 % ;
- carte 03 : passage vers le Niveau intermédiaire, 1136 × 799, soit 55.5 %, 39.0 % ; Épine du Gardien, 1103 × 940 ; Lice du Pacte, 945 × 863, soit 46.1 %, 42.1 %.

## gardien-du-lac-normal

Le Gardien du lac, mission 32 : niveau 50, niveau d'objet 90, 4 joueurs (1 tank, 1 soigneur, 2 DPS) `[O]` (XIVAPI ; Lodestone : « 1 à 4 joueurs (1 tank, 1 soigneur, 2 DPS) », « Niveau 50 »). Pas de synchronisation du niveau d'objet dans les données (`ItemLevelSync` 0) `[O]`. 90 minutes `[O]` (XIVAPI InstanceContent 32, `TimeLimitmin` ; CGW).

- Donjon d'épopée `[V]` (la quête est du genre « Chroniques de la 7e ère astrale » ; CGW, page de la quête : « type = main scenario » ; Thonky : « level 50 Main Scenario Quest »).
- Déblocage : quête *The Rising Chorus* (« Le Gardien du lac ») `[V]` (script de la quête dans XIVAPI ; CGW, page du donjon : « req-quest = The Rising Chorus », et page de la quête : « unlocks = dg The Keeper of the Lake » ; Thonky « How to Unlock »).
- Entrée à Mor Dhona, 28, 14 `[R]` (CGW, infobox, seule source). La quête fait parler à un PNJ de Mor Dhona juste avant d'entrer `[R]` (CGW, page de la quête, étapes : « Speak with the Doman watch in Mor Dhona », puis « Enter the Keeper of the Lake »).
- Renforts (*Duty Support*) possibles depuis le patch 6.2 `[O]` (notes officielles : « Le système de renforts a été ajouté aux donjons ci-dessous. A Realm Reborn : Manteneige, Le Gardien du lac »). CGW donne les quatre PNJ (maraudeur, élémentaliste, occultiste, maître d'hast) `[R]`.
- Roulette « Mission aléatoire : donjons avancés » `[V]` (XIVAPI : `HighLevelRoulette` vrai ; CGW : « roulette = High-level Dungeons »).
- Trois boss : Einhänder, le vaisseau magitek (*Magitek Gunship*), puis un dernier boss que le jeu affiche « ??? » `[V]` (CGW, Thonky, Lodestone, objectif du jeu « Vaincre ??? »). CGW : « his name is replaced with "???" in Duty Information for spoiler purposes ».

Ce que le patch 6.2 a changé :

- Officiel `[O]` (notes de 6.2) : le déroulement des trois combats « a été ajusté ». Les notes ne disent pas en quoi, et ne parlent pas du parcours.
- CGW `[R]` : « With the addition of Duty Support in patch 6.2, changes to progression and bosses were implemented », sans liste.
- Ce que décrit GameSkinny (2015) et que ni CGW ni Thonky ne mentionnent plus : contre Einhänder, des réservoirs « principaux » et « auxiliaires » qu'on déplaçait en les frappant, et trois armes successives ; non repris.

Parcours :

- Ordre des zones `[V]` (objectifs du jeu, repères des cartes, Thonky) : Niveau inférieur jusqu'à Einhänder (objectif « Franchir la coque de l'Agrius ») ; Niveau intermédiaire, par le Laboratoire impérial, jusqu'au vaisseau magitek (objectifs « Désactiver les terminaux magitek », puis « Franchir les canaux de céruleum ») ; Niveau supérieur, par l'Épine du Gardien, jusqu'au dernier boss (objectif « Vaincre ??? »).
- Détail, Thonky seul `[R]` :
  - avant Einhänder : battre les ennemis du passage pour ouvrir le chemin (« Defeat the enemies in the way to open the path ») ;
  - après Einhänder : aller à l'ouest ; tuer les ennemis de la 6e cohorte et ramasser la clef d'identification impériale qu'ils laissent ; l'utiliser sur le terminal magitek pour couper la barrière (« Check on the Magitek Terminal and say Yes to deactivate the barrier ») ;
  - monter l'escalier et suivre le chemin ; ne pas attaquer le convertisseur de champ de force magitek, ce qui libérerait le colosse (« Don't attack the Magitek Field Inductor or you will free the Colossus ») ; tuer d'abord les ennemis de la 6e cohorte hors de la barrière, puis détruire le convertisseur, puis tuer le colosse ; même chose dans la zone suivante ; puis ramasser la clef et l'utiliser sur le terminal ;
  - après le vaisseau magitek : aller au sud ; avancer en évitant les cercles que tire le vaisseau magitek (« while dodging the circle attacks from the Magitek Gunship ») ; battre tous les ennemis de chaque zone pour ouvrir la suivante.
- L'objectif du jeu compte deux barrières (CGW : « Deactivate the Garlean barriers: 0/2 ») `[R]`, ce qui concorde avec les deux terminaux de Thonky.
- Coffres `[R]` (CGW ; aucune autre source) : 14.8, 10.9 ; 9.5, 7.3 ; 9.8, 6.5 ; 12.1, 10.8. CGW ne dit pas sur quel étage. Rapportés aux images : 67.3 %, 48.3 % tombe dans la grande salle du Niveau inférieur ; 41.5 %, 30.7 % et 42.9 %, 26.8 % dans les deux salles du Laboratoire impérial (Niveau intermédiaire) ; 54.1 %, 47.8 % dans l'Épine du Gardien (Niveau supérieur). L'attribution aux étages est une lecture des cartes `[?]`.
- Tracé du Niveau inférieur (interprétation de la carte, aucun guide ne le décrit en mots) `[?]` : la carte ne montre qu'un seul chemin. La fiche le fait partir du renfoncement du nord-est (78.6 %, 34.9 %), le bout opposé à la salle ronde ; il descend vers le sud-ouest, traverse la grande salle du centre (premier coffre), repart vers l'ouest et arrive à la salle ronde de la Coque de l'Agrius, puis sort par le sud-ouest, là où le jeu place le passage vers le Niveau intermédiaire. Les deux autres étages ne sont pas tracés (limite du format : un seul trajet, sur une seule carte).
- Salles des boss : aucune source ne donne leurs coordonnées. La fiche les place sur les trois salles rondes, d'après les repères du jeu et l'ordre du parcours `[?]` :
  - Einhänder : salle ronde du Niveau inférieur, centre ≈ 51.5 %, 48.5 % (le repère « Coque de l'Agrius », 51.8 %, 48.4 %, tombe dans la salle), rayon ≈ 1,95 % ;
  - vaisseau magitek : salle ronde du Niveau intermédiaire, centre 50.8 %, 35.1 % (repère « Canaux de céruleum »), rayon ≈ 1,85 % ; Thonky : après ce boss, « go south », et le passage vers le Niveau supérieur est bien au sud de cette salle ;
  - dernier boss : salle ronde du Niveau supérieur, centre 45.9 %, 42.1 % (repère « Lice du Pacte »), au bout du seul couloir de l'étage, rayon ≈ 1,8 %.

Einhänder, d'après 6.2 :

- Souffle éthéréen (*Aero Blast*) : touche tout le groupe, inévitable `[V]` (CGW : « Unavoidable raidwide damage » ; Thonky : « damages all players » ; XIVAPI : cercle de rayon 40, 4 s).
- Appel (*Resounding Screech*) : de petits Einhänder qu'on ne peut pas cibler apparaissent et lâchent des réservoirs de céruleum sur la plate-forme ; il faut s'éloigner des réservoirs qui rougeoient, autour desquels éclate un grand cercle ; après la première explosion, d'autres peuvent rougeoyer à leur tour `[V]` pour l'essentiel, s'éloigner des réservoirs rouges et de leur grand cercle (CGW et Thonky, même texte ; XIVAPI : Explosion céruléenne, cercle de rayon 12, 8 s ; CGW, phrase propre : le tir de canon fait « glow and explode » des réservoirs). Les petits Einhänder qu'on ne peut pas cibler et les réservoirs qui rougeoient ensuite n'ont qu'une voix `[R]`.
- Canon rapide type XLI (*Mark XLI Quick-firing Cannon*) : en même temps, Einhänder tire en ligne droite `[V]` (CGW : « a line AoE », sous le nom « Mark XLT », une coquille ; Thonky ; XIVAPI : ligne large de 4, 5 s). Ce tir fait rougeoyer et exploser au moins deux réservoirs : CGW seul `[R]`.
- Thonky seul `[R]` : Einhänder va sur un côté de la salle ; l'attaque est soit une ligne qui passe par le milieu de la salle, soit une attaque partant du centre de la salle, plus faible à mesure qu'on s'en éloigne (« a proximity attack from the center of the room ») ; dans les deux cas, aller au bord de la salle, d'un côté vers lequel Einhänder n'est pas tourné. Les données du jeu ont dans le même bloc un Mortier type XLIII (*Mark XLIII Mini Cannon*), cercle de rayon 31, 5 s : c'est peut-être cette seconde attaque, mais aucun guide ne la nomme `[?]`.
- Swing violent (*Heavy Swing*) : gros coup sur le tank `[V]` (CGW : « Tankbuster » ; Thonky : « a high-damage attack on the player with highest enmity » ; XIVAPI : une cible, 5 s).

Vaisseau magitek (*Magitek Gunship*) :

- Crache-flammes (*Flame Thrower*) : un cône `[V]` (CGW et Thonky ; XIVAPI : cône, 3,5 s) ; il vise un joueur, dure plusieurs secondes, et il faut en sortir et rester hors de la zone en flammes `[R]` (CGW et Thonky, même texte, donc une seule voix). GameSkinny (2015) disait la même chose de l'ancienne version, ce qui ne prouve rien pour l'actuelle.
- Tapis de bombes (*Carpet Bomb*) : cercle sur un joueur `[V]` (CGW : « Circular AoE » ; Thonky : « target a player with Carpet Bomb, a circle attack » ; XIVAPI : cercle de rayon 5, 3 s).
- Traînée de feu : le vaisseau va à un bord puis traverse la plate-forme en laissant des flaques de feu `[V]` (Thonky : « go to an edge, then create a trail of flame puddles beneath it as it goes across » ; CGW : « goes across the arena and leaves behind temporary fire puddles »). Y marcher donne Brûlure (*Burns*) `[R]` (CGW). Plus tard dans le combat, une seconde traînée suit, dans une direction au hasard `[R]` (Thonky seul).
- Renforts ennemis : un signifer de la 6e cohorte et une avant-garde de la 6e cohorte, à tuer vite `[V]` (Thonky les nomme, dans cet ordre, sans dire que c'est l'ordre d'apparition ; CGW : « summons adds that should be dealt with »). Aucune source ne dit ce qu'est l'avant-garde (soldat ou machine).
- Frappe éclair (*Blitz*) : vise un joueur au hasard et le repousse `[R]` (Thonky seul).

Dernier boss (« ??? » en jeu ; nom SPOILER dans le tableau des noms), d'après 6.2 :

- Admonestation (*Admonishment*) : ligne très large devant lui `[V]` (CGW et Thonky : « a very wide line attack from the boss » ; XIVAPI : ligne large de 12, longue de 40).
- Répugnance (*Disgust*) : touche tout le groupe, inévitable `[V]` (CGW : « Unavoidable raidwide damage » ; Thonky : « damages all players »).
- Commotion intérieure (*Inner Turmoil*) : cercle centré sur le boss `[V]` (CGW : « close-range attack centered on the boss » ; Thonky : « circle attack centered on the boss » ; XIVAPI : cercle de rayon 22, 4 s).
- Commotion extérieure (*Outer Turmoil*) : anneau, la zone sûre est près du boss `[R]` (CGW et Thonky, même phrase : « a donut attack where the safe area is near the boss », donc une seule voix). Les données du jeu ne le confirment pas : les deux lignes de ce nom sont des cônes (`CastType` 3 et 13), pas des anneaux `[?]`.
- Invocation de fantômes (*Phantom Kin*) : deux dragons mirages qu'on ne peut pas cibler apparaissent `[V]` (CGW : « two untargetable Mirage Dragons » ; Thonky). Ils tirent chacun une ligne dans la direction où ils regardent, pendant que le boss enchaîne ses propres attaques, ce qui laisse peu de place `[V]` (CGW : « Both of them cast Admonishment, while Midgardsormr follows up Inner Turmoil and Outer Turmoil to leave even less room » ; Thonky : « a line attack followed by two smaller line attacks in the direction that the two phantom dragons are facing. Make sure not to stand in front of either of the two dragons » et « Phantom Outer Turmoil is a donut attack, followed by two line attacks in the direction that the two phantom dragons are facing » ; XIVAPI : Admonestation fantôme, Commotion intérieure fantôme et Commotion extérieure fantôme, 7 s chacune). Les guides divergent sur l'ordre : « while » chez CGW, « followed by » chez Thonky ; non tranché.
- Les dragons mirages à tuer : le boss ne peut plus être ciblé, rappelle des dragons mirages, cette fois attaquables, et remplit une jauge d'éther ; il faut les tuer avant que la jauge soit pleine `[V]` (CGW ; Thonky : « will summon two Mirage Dragons, then will begin filling an Aether Gauge. Kill the two dragons before the gauge fills »). Aversion (*Animadversion*) frappe ensuite tout le groupe : d'autant plus fort que la jauge s'est remplie (Thonky) ; à 100 %, elle tue tout le groupe (CGW) `[R]` pour chaque précision.
- Akh Morn : marque de regroupement sur un joueur au hasard, qui frappe plusieurs fois de suite ; rester groupés jusqu'à la fin des coups `[V]` (CGW : « multi-stack marker, which results in multiple attacks » ; Thonky : « hits that player several times » ; XIVAPI : cercle de rayon 6, une ligne avec préparation et une immédiate).
- Antipathie (*Antipathy*) : attaque qui s'étend : un cercle de feu au centre, puis un anneau autour, puis un anneau plus grand `[V]` (CGW et Thonky, même texte ; XIVAPI : cercle de rayon 6, anneau jusqu'à 12, anneau jusqu'à 20). Parade `[R]` (CGW et Thonky, même texte, donc une seule voix) : se tenir sur l'anneau du milieu, puis entrer au centre dès que les flammes y ont disparu.
- Condescendance (*Condescension*) : gros coup sur le tank `[V]` (CGW : « Tankbuster » ; Thonky : « a high-damage attack on the player with the highest enmity » ; XIVAPI : une cible, 5 s).
- Ensuite les attaques recommencent jusqu'à la fin `[R]` (CGW : « the mechanics repeat themselves until the boss is defeated »).
- L'ordre des attaques ci-dessus est celui de la liste de CGW ; aucun guide ne donne de pourcentage de vie ni de minutage `[?]`.
- Place du boss dans la salle : aucune source `[?]`. Les données du jeu sont en tension avec un boss au centre d'une salle de rayon 20 (rayon tiré des anneaux d'Antipathie) : Commotion intérieure, cercle de rayon 22 centré sur lui, couvrirait alors toute la salle. Soit il n'est pas au centre, soit la salle est plus grande. Les schémas de la fiche le dessinent au centre, hors échelle pour ce cercle : à confirmer en jeu. « Au centre », dans la parade d'Antipathie, ne dit pas s'il s'agit du centre de la salle ou du boss.
