# Sources — reprise du vol après l'audit du 2026-12-28

Lectures faites le 2026-12-28 (patch 7.58) pour corriger `.kb/game/vol/`, l'entrée du glossaire et les mentions de `.kb/api/` : libellés des menus, vocabulaire « vents éthérés », noms français des quêtes et des lieux. Aucune coordonnée n'a été relue ni modifiée.

## Sources lues

| Source | Adresse | Consultée | Patch couvert |
|---|---|---|---|
| XIVAPI v2, données du jeu en français (`language=fr`) | https://v2.xivapi.com/ ; feuilles `MainCommand`, `MainCommandCategory`, `Addon`, `EventItem`, `EventItemHelp`, `EObjName`, `LogMessage`, `Achievement`, `PlaceName` | 2026-12-28 | 7.58 |
| Cache local des quêtes, tiré de la feuille `Quest` de XIVAPI v2 par `tools/cache_jeu.py` | `data/cache/quetes-jeu.json` (ignoré par git) | 2026-12-28 | 7.58 |

## menus

Feuille `MainCommand` (lignes du menu principal) et sa colonne `MainCommandCategory` (rubrique), lues en français et en anglais.

| Ligne | Nom français | Nom anglais | Rubrique française | Rubrique anglaise |
|---|---|---|---|---|
| 67 | Vents éthérés | Aether Currents | Déplacements | Travel |
| 87 | Objets précieux | Collection | Missions | Duty |
| 11 | Objets-clefs | Key Items | Missions | Duty |

- Description de la ligne 67 : « Permet de voir les vents éthérés avec lesquels vous vous êtes harmonisé(e). »
- Description de la ligne 87 : « Affiche la liste des objets précieux que vous possédez. »
- Les sept rubriques du menu : Personnage, Missions, Carnets, Déplacements, Équipe, Communication, Système.
- `EventItem` 2001886 : « Boussole éthéréenne » (*Aether Compass*). `EventItemHelp` 2001886 : « Une petite boussole qui vous permet de découvrir les vents éthérés soufflant à proximité. * Cet objet a été déplacé dans les “Objets précieux”. »
- Non lu : l'ordre des lignes à l'écran et l'aspect du menu à la manette. Rien n'a été contrôlé en jeu.

Ce que la note `general/boussole-et-menu.md` disait avant : onglet « Collection » du menu « Devoirs » (*Duty*) ; rubrique « Voyage » (*Travel*). Ces deux noms français n'existent pas dans les données : ce sont « Objets précieux » dans « Missions », et « Déplacements ».

## vocabulaire

Le jeu français ne dit jamais « courant éthéré » pour ce système.

| Feuille | Ligne | Texte français | Texte anglais |
|---|---|---|---|
| `MainCommand` | 67 | Vents éthérés | Aether Currents |
| `Addon` | 2445 | Vents éthérés | Aether Currents |
| `Addon` | 2448 | Vents éthérés découverts | Aether Currents Discovered |
| `Addon` | 2449 | Harmonisation terminée | Attunement Complete |
| `EObjName` | 2005536 et suivantes (objet du terrain) | vent éthéré, pluriel vents éthérés | aether current |
| `LogMessage` | 3711 | Vous venez de vous harmoniser avec un vent éthéré. […] Vous pouvez vérifier votre avancement dans la rubrique Vents éthérés du menu principal. | |
| `LogMessage` | 3714 | La boussole ne détecte aucun vent éthéré... | The compass does not detect any nearby currents. |
| `LogMessage` | 849 | Les vents éthérés ne semblent pas souffler dans cette direction, rendant tout déplacement aérien impossible... | |
| `Achievement` | 1162, 1874, 2332, 3007… | Aux quatre vents : <zone> — S'harmoniser avec tous les vents éthérés de <zone>. | |

- Verbe du jeu : « s'harmoniser avec » un vent éthéré. Les notes écrivaient « attiser » ou « attuné », qui ne viennent d'aucune source.
- L'éthérite s'écrit « éthérite » dans le jeu (description de `MainCommand` 35, Téléportation) ; les notes écrivaient parfois « aethérite ».
- Décision du propriétaire, 2026-12-28 : le guide dit « vents éthérés ». « Courants éthérés » reste cité une fois dans `general/carrefour.md`, `general/principe.md`, `general/boussole-et-menu.md`, le glossaire et la note des hauts faits, et dans les étiquettes et mots-clés, pour la recherche.

## quetes

Les titres anglais laissés seuls dans le texte courant de `vol/` (rubriques « Particularités », « Pièges », « Ordre conseillé », colonnes « Accès ») ont reçu leur titre français, lu dans le cache des quêtes (champ `fr` de la quête dont le champ `en` est le titre cité) : 111 mentions, 88 titres distincts. Les tableaux de quêtes étaient déjà en français.

Cas particuliers :

- *On Track* existe deux fois : 69149 « Réparateurs sur rails » (Amh Araeng, niveau 76) et 70453 « Le chemin de fer du Xak Tural » (Shaaloani). La note d'Amh Araeng cite la première.
- *To Kozama'uka* (70401) et *To Urqopacha* (70407) s'appellent « Kozama'uka » et « Urqopacha » en français. La note d'Urqopacha écrivait « Vers Urqopacha », traduit à la main.
- *Honoring the Past* (67410, « Le début de la fin ») : le cache donne « Ishgard » pour lieu ; la note disait « Foundation, Les Piliers ».
- Les quêtes annexes à vent éthéré portent dans la feuille un caractère d'icône en tête du titre ; il est retiré.
- Les traits d'union invisibles et espaces insécables des titres de la feuille ne sont pas recopiés.
- Dans les tableaux des zones de Shadowbringers à Dawntrail, la colonne « Prérequis » écrivait le français en italique et l'anglais entre parenthèses ; l'ordre est maintenant celui des conventions : français, puis anglais en italique.

## lieux

Feuille `PlaceName` lue en entier (5 299 lignes nommées), en français et en anglais. 71 noms de lieux de `vol/` ont reçu le nom français de la ligne dont le nom anglais est celui que citait la note. Plusieurs étaient des traductions faites à la main, remplacées :

| Nom anglais | La note disait | Le jeu dit (ligne) |
|---|---|---|
| Gorgagne Mills | moulins de Gorgagne | Bergeries de Gorgagne (2207) |
| Monsterie | Monsterie | Monstrère (2044) |
| Reunion | Réunion | Ralliement (2814) |
| The Derrick | Le Derrick | La Guette (3130) |
| The Inn at Journey's Head | auberge de Journey's Head | Auberge du Grand Départ (3129) |
| The Duergar's Tewel | Tewel des Duergar | Trou du Duergar (3112) |
| Cracked Shell Beach | plage de la Coquille fêlée | Plage des Coquilles brisées (3074) |
| The Accensor Gate | porte Accensor | Porte des Fidèles (3041) |
| Fort Gohn | fort Gohn | Forteresse de Gohn (3169) |
| Walls of the Forgotten | Murs des oubliés | L'Orphelin (3200) |
| The Thirty-third Facet | Trente-troisième facette | La trente-troisième Facette (3838) |
| House of Waters High | Maison des Eaux hautes | Chalet de l'Île aux Eaux claires (4593) |
| House of Winds High | Maison des Vents hauts | Demeure des Brises généreuses (4583) |
| Icuvlo's Inn | auberge d'Icuvlo | L'Aménité d'Icuvlo (4554) |
| Miplu's Mate Garden | jardin d'accouplement de Miplu | Matéière de Miplu (4559) |

- *Walls of the Forgotten* → « L'Orphelin » : l'audit demandait de le vérifier. La ligne 3200 est seule à porter ce nom anglais, entre 3199 « Crypte du Sans-branchies » (*Where the Dry Return*) et 3201 « Grotte purpurine » (*Purpure*), toutes de La Tempête : pas de décalage de ligne.
- *Ktisis Hyperboreia* a deux lignes : 3759 « Hyperborée » et 3943 « L'Hyperborée ». La seconde est rangée avec les lieux d'Elpis (3928 à 3943) ; c'est elle que la note cite.
- *Cracked Shell Beach* : la note ne donnait que « plage de la Coquille fêlée » ; l'anglais est déduit, puis lu dans la feuille.
- Noms corrigés d'après la feuille, la note les écrivait autrement : « Vyupne's Halo » → *Yyupye's Halo*, Auréole de Yyupye (4686) ; « Agave Jaw » → *Agave Jaws*, Les Quenottes d'Agave (4555) ; « village de Tesh'pyani » → *Tesh'pyani Village*, Ruines de Tesh'pyani (4679) ; « village d'Ilyon Asoh » → *Village of Ilyon Asoh*, Ruines d'Ilyon Asoh (4621).
- Noms identiques dans les deux langues, laissés tels quels : Loth ast Gnath, Ok' Zundu, Ala Gannha, Ala Ghiri, Sakazuki, Namai, Castrum Fluminis, Mord Souq, Lyhe Ghiah, Wolekdorf, Pla Enni, Fanow, Forum Solius, Forum Patens, Akyaali, Stigma-1, Xodune, Tonatenyawi, Worqor Lar Dor, Iq Br'aax, Xmun Hojaw, Yak Awak Tsoly, Moxutural Zooj, Mamook.

## introuvables

Noms que les feuilles lues ne donnent pas ; ils restent tels quels dans les notes, avec `[?]` :

- « Gatekeeper », marqueur de carte des Lacs (`stormblood/les-lacs.md`) : la seule ligne `PlaceName` de ce nom (1294, « Passage ») n'est pas rangée avec les lieux des Lacs ; non retenue.
- « rivière Rotzatl » (`shadowbringers/raktika.md`) : aucun nom de lieu ne contient « Rotzatl ».
- « cartes d'équitation » (*Riding Maps*, `general/conseils.md`) : nom français non lu dans les données ; laissé tel quel.
- Noms de PNJ donnés en anglais entre parenthèses (*House Fortemps steward*, *Vath storyteller*, *guidance node*…) : déjà accompagnés de leur nom français, non revérifiés ici.
