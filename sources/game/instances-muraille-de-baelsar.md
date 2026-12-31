# Sources — fiche d'instance : La Muraille de Baelsar

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 3.5 (Heavensward). Le patch 6.3 (janvier 2023) y a ajouté les Renforts et a « ajusté » un seul combat, le dernier, sans dire en quoi. Deux guides ont été revus juste après (Thonky le 15 janvier 2023, TheGamer le 20 janvier 2023, qui dit tenir compte de ce changement). Aucun guide n'a été revérifié au patch 7.58.

Ce fichier ne raconte ni l'intrigue ni les scènes du donjon, et la fiche non plus. La description officielle de la mission, le journal de la quête, les répliques des combats, les introductions de TheGamer et de Thonky, et les sections « Lore », « Dialogue » et « Duty Support » du Console Games Wiki racontent l'histoire : lus, non repris. Le seul passage marqué SPOILER est le nom du dernier boss (voir « muraille-de-baelsar-spoiler »).

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/effe38bb429b553455582b9091a34d22bce2af9a/ | 2026-12-31 | 6.3 | Officiel : donjon ajouté aux Renforts ; déroulement du dernier combat ajusté |
| Lodestone FR — index des notes de mise à jour | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | toutes | Les 137 liens relevés ont été téléchargés (136 pages obtenues) et cherchés : trois pages citent le donjon (3.5, 6.1, 6.3) |
| Lodestone FR — notes 3.5 et 6.1 | `…/topics/detail/90b258adbe7c1ef535530f57905a50ded89b58e5`, `…/eb8d77e9276687d34630094f0449af5d93b50015/` | 2026-12-31 | 3.5, 6.1 | Officiel : création du donjon (niveau 60, niveau d'objet 230, 90 minutes) ; ajout au mode exploration |
| CGW — Baelsar's Wall | https://ffxiv.consolegameswiki.com/wiki/Baelsar%27s_Wall (`action=raw`) | 2026-12-31 | page actuelle | Infobox (quête, entrée, modes), objectifs, ennemis, attaques, coordonnées des coffres |
| CGW — Griffin, Griffin on the Wall | https://ffxiv.consolegameswiki.com/wiki/Griffin,_Griffin_on_the_Wall (`action=raw`) | 2026-12-31 | 3.5 | Quête : donneuse, lieu, « unlocks = dg Baelsar's Wall » |
| Thonky — Baelsar's Wall, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/baelsars-wall | 2026-12-31 | « Page last updated January 15, 2023 » (après 6.3) | Clefs et terminaux, attaques des trois boss, scène à la fin |
| TheGamer — Baelsar's Wall Dungeon Guide And Walkthrough | https://www.thegamer.com/final-fantasy-14-heavensward-baelsars-wall-dungeon-guide-walkthrough/ | 2026-12-31 | mis à jour le 20 janvier 2023 pour 6.3 | Déblocage, armures du chemin, attaques des trois boss |
| Game8 (japonais) | https://game8.jp/ff14/320676 | 2026-12-31 | page mise à jour le 12 mars 2026 ; date du texte du guide inconnue | Déblocage, attaques des trois boss, enchaînements du dernier |
| Game乱舞 (japonais) | https://gameranbu.jp/ff14/d02bdf4e31220b8057c8 | 2026-12-31 | 25 août 2020 (avant 6.3) | Attaques, conseil sur les archers du chemin |
| FFXIV Pocket Guide | https://ffxiv.guide/hw/baelsars-wall | 2026-12-31 | époque de Stormblood (avant 6.3) | Attaques des trois boss, rôle par rôle |
| FFXIV Pocket Guide, version d'Akurosia | https://ffxivguide.akurosia.org/hw/baelsars-wall.html | 2026-12-31 | relevé de combat | Rattache chaque numéro d'action à son ennemi ; durées des états |
| FFXIV Info — Baelsar's Wall Dungeon | https://www.ffxivinfo.com/?p=2695 | 2026-12-31 | non datée | Déblocage, quatre cartes « dans l'ordre d'entrée » ; aucune mécanique |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, TerritoryType, Map, MapMarker, PlaceName, Quest, Action, Status, BNpcName, EObjName, EventItem (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français officiels, objectifs, Renforts, formes et durées des attaques, cartes, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/f1da/01 à /04 | 2026-12-31 | même version | Les quatre cartes du donjon, 2048 × 2048 |

Illisibles ou absents : guidestrats et Icy Veins (404) ; Gamer Escape et Fandom (non essayés). La vidéo liée par le Console Games Wiki n'a pas été regardée.

Indépendance des sources : le Console Games Wiki, Thonky, TheGamer, Game8 et le FFXIV Pocket Guide ont des textes distincts et sont comptés comme indépendants. Les deux versions du Pocket Guide comptent pour une.

## muraille-de-baelsar-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Baelsar's Wall | la Muraille de Baelsar | ContentFinderCondition 219 ; PlaceName 1857 |
| Griffin, Griffin on the Wall | Le masque de la rancune | Quest 67890 |
| Alisaie | Alisaie | ENpcResident 1018020 (donneuse de la quête) |
| Mor Dhona | Mor Dhona | PlaceName 67 |
| East Shroud | Forêt de l'est | PlaceName 55 |
| Clear all barricades | Franchir toutes les barrières | InstanceContentTextData 14000 |
| Defeat the magitek predator | Vaincre le prédateur magitek | InstanceContentTextData 14001 |
| Slay all the imperial defenders | Éliminer tous les ennemis | InstanceContentTextData 14002 |
| Defeat the armored weapon | Vaincre l'arme blindée | InstanceContentTextData 14003 |
| Clear the parapet | Franchir le parapet | InstanceContentTextData 14004 |
| Imperial identification keys | Clefs d'identification impériales possédées | InstanceContentTextData 14008 |
| Lower Reaches | Strate inférieure | Map 337 (f1da/01) ; PlaceName 1858 |
| Outer Reaches | Strate extérieure | Map 338 (f1da/02) ; PlaceName 1859 |
| Inner Reaches | Strate intérieure | Map 339 (f1da/03) ; PlaceName 1860 |
| The Walk | Chemin de ronde | Map 340 (f1da/04) ; PlaceName 1861 |
| Via Praetoria | Via Praetoria | MapMarker 252:0 |
| Magitek Installation | Hangar magitek | MapMarker 254:0 |
| Airship Landing | Terrain d'atterrissage | MapMarker 255:0 |
| Parapet | Parapet | MapMarker 255:1 |
| Armory | Arsenal | MapMarker 253:0, 254:1 |
| magitek predator | prédateur magitek | BNpcName 5560 |
| sky armor reinforcement | armure aérienne magitek de soutien | BNpcName 5561 |
| armored weapon | arme blindée | BNpcName 5562 |
| magitek bit | drone magitek | BNpcName 5563 |
| restraint collar | chaîne de fer | BNpcName 5565 |
| Blade of the Griffin | lame du Griffon | BNpcName 5566 |
| security terminal | terminal de sécurité | EObjName 2007572 |
| imperial identification key | clef d'identification impériale | EventItem 2002049 |
| 3rd Cohort sagittarius | sagittarius de la 3e cohorte | BNpcName 5552 |
| magitek sky armor | armure aérienne magitek | BNpcName 5553 |
| magitek slasher | tailladeur magitek | BNpcName 5554 |
| magitek gunship | vaisseau magitek | BNpcName 5559 |
| Magitek Claw | Griffes magitek | Action 7346 (une cible, 4 s) |
| Magitek Ray | Rayon magitek | Action 7347 (ligne de 40 sur 6, 3 s) |
| Magitek Missile | Missiles magitek | Action 7348 (une cible, immédiat) |
| Magitek Hook | Crochet magitek | Action 7349, 7350, 7373 (une cible, immédiat) |
| Dynamic Sensory Jammer | Brouilleur sensoriel | Action 7353 (rayon 80, 3 s) et 7354 (la pénalité) |
| Diffractive Laser | Laser diffractif | Action 7355, 31469 (cercle de rayon 5, 4 s) |
| Launcher | Lance-roquettes | Action 7356 (rayon 80, 3 s) |
| Magitek Bit | Éjection de drones | Action 7357 (3 s) |
| Distress Beacon | Appel de renforts | Action 7358 (3 s) |
| Assault Cannon | Canon d'assaut | Action 7360 (ligne de 40 sur 2, 4 s) |
| Claw of the Griffin | Serre du Griffon | Action 7362 (une cible, 4 s) |
| Beak of the Griffin | Bec du Griffon | Action 7363 (rayon 80, 3 s) |
| Flash Powder | Poudre aveuglante | Action 7364 (rayon 80, 3 s) |
| Sanguine Blade | Lame sanguine | Action 7365 (demi-cercle de rayon 40, 4,5 s) |
| Big Boot | Chassé destructeur | Action 7367 (une cible, 3 s) |
| Restraint Collar | Chaîne de fer | Action 7368 (une cible, 3 s) |
| Restraint Collar | Étranglement | Action 7369 (15 s, lancée par la chaîne ; aucun guide n'en parle, la fiche non plus) |
| Lionshead | Tête de lion | Action 7370 (9 s) |
| Gull Dive | Piqué de l'aigle | Action 7371 (rayon 80, immédiat) |
| Corrosion | Désagrégation | Action 7372 (cercle de rayon 9, 20 s) |
| Carpet Bomb | Tapis de bombes | Action 7375 (cercle de rayon 5, 3 s) |
| Extreme Caution | Liberté réduite | Status 1132 : pénalité pour tout mouvement ou action à la fin de l'effet |
| Accuracy Down | Malus de précision | Status 28 |
| Damage Down | Malus de dégâts | Status 696 |
| Stun | Étourdissement | Status 149 |
| Fetters | Attache | Status 668, 3421 : toute action impossible |
| Arm's Length | Portée de bras | Action 7548 (repris de la fiche de La Voûte) |
| Surecast | Stoïcisme | Action 7559 (repris de la fiche de La Voûte) |

« Big Foot » et « Corruption » (Console Games Wiki) sont le Big Boot et la Corrosion des données.

## muraille-de-baelsar-spoiler

SPOILER (nom que la fiche ne donne pas). Les objectifs du donjon dans les données du jeu, en français comme en anglais, n'ont aucune ligne pour le dernier boss `[O]` ; le Console Games Wiki en liste pourtant une, « Defeat the Griffin » `[R]`. En combat, le nom affiché en français dit une identité que l'histoire cache jusque-là, alors que le nom anglais ne dit que le surnom.

| SPOILER — anglais | SPOILER — français | Feuille, ligne |
|---|---|---|
| the Griffin | Ilberd le Griffon | BNpcName 5564 |

La fiche dit « le dernier adversaire » : ce n'est pas un nom du jeu. Les noms d'attaques (« Serre du Griffon », « Bec du Griffon ») et de l'épée (« lame du Griffon ») sont gardés, parce que le jeu les affiche et que les règles demandent le nom officiel ; ils ne portent que le surnom, que la description de la mission et le nom anglais de la quête donnent déjà.

Non repris : qui est ce personnage, pourquoi on le combat, qui l'accompagne, les compagnons proposés par les Renforts, et tout ce qui se passe après le combat.

## muraille-de-baelsar-normal

### Données du jeu `[O]`

- Mission 219 (ContentFinderCondition) : donjon, niveau 60, synchronisé au niveau 60, niveau d'objet moyen 230, 90 minutes. Aucune autre mission ne porte ce nom : une seule version.
- Renforts : DawnContent 223 pointe sur la mission 219. Les notes 6.3 le confirment.
- Quatre cartes, toutes de facteur 200 : f1da/01 Strate inférieure (celle que le jeu donne à la mission), /02 Strate extérieure, /03 Strate intérieure, /04 Chemin de ronde.
- Repères des cartes (MapMarker 252 à 255, convertis en % de l'image) : Via Praetoria 51.0, 60.4 et passage vers la Strate extérieure 56.2, 60.3 (carte 01) ; Arsenal 50.0, 43.4 et passage vers la Strate intérieure 58.3, 50.0 (carte 02) ; Hangar magitek 47.9, 50.0 et passage vers le Chemin de ronde 54.0, 50.0 (carte 03) ; Terrain d'atterrissage 50.8, 59.5 et Parapet 36.1, 51.3 (carte 04). Seuls Via Praetoria, Hangar magitek et Terrain d'atterrissage portent l'icône de lieu 60442 ; les passages portent la 60446.
- Objectifs, dans l'ordre : franchir toutes les barrières, vaincre le prédateur magitek, éliminer tous les ennemis, vaincre l'arme blindée, franchir le parapet.
- Quête 67890 « Le masque de la rancune » : épopée, niveau 60, donnée par Alisaie à Mor Dhona. Le cache du dépôt ne lie pas la quête à la mission (`ouvre_mission` vide) : le lien vient des guides.

### Notes officielles `[O]`

- 6.3 : le donjon rejoint les Renforts. Section des donjons ajustés : une seule ligne, le déroulement du dernier combat « a été ajusté ». Rien sur les deux premiers.
- 6.1 : ajout au mode exploration. 3.5 : création.
- TheGamer dit que 6.3 a changé « quelques détails » du dernier combat, sans préciser lesquels `[R]`. Les guides d'avant et d'après 6.3 décrivent les mêmes attaques.

### Déblocage

- Quête « Griffin, Griffin on the Wall », niveau 60, donnée par Alisaie à Mor Dhona (22.1, 8.3), qui ouvre le donjon : CGW, Thonky, TheGamer, Game8 `[V]`.
- Entrée du donjon : East Shroud, 22.3, 31.3, d'après l'infobox du CGW `[R]` ; Game乱舞 donne la même zone, sans coordonnées.

### Chemin

- Des ennemis vaincus laissent tomber une clef ; un joueur la ramasse, puis n'importe qui peut ouvrir le terminal de sécurité (Thonky ; TheGamer) `[V]`.
- Au début du donjon, des armures aériennes se lient à un joueur au hasard ; on ne peut pas les attirer ; à tuer en premier (TheGamer) `[R]`.
- Les sagittarius posent de loin des dégâts qui durent sur un joueur au hasard : à tuer en priorité (Game乱舞) `[R]`.
- Le vaisseau magitek lance Carpet Bomb (relevé d'Akurosia) `[R]`, des cercles de rayon 5 `[O]`. Aucune source ne dit où : la fiche le place sur le Chemin de ronde par déduction `[?]`.
- Coffres (CGW) `[R]` : 10.9, 11.5 (Outer Reaches) ; 10.5, 9.6 ; 11.6, 10.8 ; 12.0, 11.9 (The Walk). Les trois derniers tombent bien sur le tracé de la carte 04 (46.3, 42.0 ; 51.7, 47.8 ; 53.7, 53.2).
- Lecture des cartes (interprétation) `[?]` : aucun guide ne décrit le chemin. Le tracé suit la carte 01 du bout nord à la Via Praetoria. La carte 02 n'a qu'une petite salle carrée : l'objectif « Éliminer tous les ennemis », entre les deux premiers boss, y est supposé. Les trois boss sont placés aux trois repères à icône 60442, seules grandes salles fermées des cartes 01, 03 et 04. À confirmer en jeu.

### Le prédateur magitek

- Magitek Claw : gros coup sur le tank (CGW, Thonky, TheGamer, Game8, Pocket Guide) `[V]`.
- Magitek Ray : longue ligne (les cinq) `[V]` ; vers un joueur au hasard (Thonky) ou devant le boss (TheGamer) ; bleue (Pocket Guide) `[R]`.
- Armures de soutien : elles se lient à des joueurs, on ne peut pas les attirer, à tuer vite (Thonky, TheGamer, Game8, Pocket Guide ; CGW : tuer les renforts en priorité) `[V]`. Deux armures : Game8, Game乱舞. Cible : les DPS (Game8, Game乱舞, Pocket Guide) ou au hasard (Thonky, TheGamer) `[?]`.
- Magitek Missile : marqueur rouge sur un joueur, forte explosion qui touche ses voisins ; s'écarter (CGW, Thonky, TheGamer, Pocket Guide) `[V]`. Dégâts élevés si le même joueur est aussi enchaîné (TheGamer, Pocket Guide) `[V]`.

### L'arme blindée

- Launcher : dégâts sur tout le groupe (les cinq) `[V]` ; la moitié de la vie restante (CGW seul) `[R]`.
- Dynamic Sensory Jammer : donne Extreme Caution, 5 secondes (Akurosia, Game8) `[V]`. Ce qui compte est d'agir au moment où l'état se termine (Thonky, Game8, texte de l'état dans le jeu `[O]`) ; CGW, TheGamer et le Pocket Guide disent de ne rien faire pendant toute la durée. Pénalité : gros dégâts et étourdissement (Game8, Game乱舞), projection en l'air (Thonky). L'attaque automatique compte : ranger l'arme (Thonky, TheGamer) ou s'éloigner avant (TheGamer) `[V]`. Trois marques rouges autour du joueur (Thonky).
- Diffractive Laser : cercle sous un joueur au hasard, souvent pendant Extreme Caution ; il faut attendre la fin de l'état puis sortir (TheGamer, Game8, Pocket Guide), et on en a le temps (TheGamer, Game8) `[V]`.
- Magitek Bit : drones qu'on ne peut pas cibler (Thonky) sur deux bords (Thonky, Game8), lignes en quadrillage (les cinq), se placer entre elles (Thonky, TheGamer, Pocket Guide) `[V]`.
- Distress Beacon : beaucoup de petits ennemis (les cinq) à peu de vie (CGW) ; les regrouper (TheGamer, Pocket Guide) et les tuer vite (Thonky, TheGamer, Pocket Guide) ; attaques de zone et soins (CGW) `[V]`.

### Le dernier adversaire

- Beak of the Griffin : dégâts sur tout le groupe ; Claw of the Griffin : gros coup sur le tank (les cinq) `[V]`.
- Flash Powder : tourner le dos ; sinon étourdissement et précision réduite (CGW, TheGamer, Game8, Pocket Guide ; Thonky : précision seulement) `[V]`. Suivie de Sanguine Blade (Game8 seul) `[R]`.
- Sanguine Blade : il saute vers un bord, puis frappe devant lui une très grande partie de la salle (les cinq) ; passer derrière lui (CGW : le suivre ; Thonky, TheGamer, Pocket Guide) `[V]`. Parfois plusieurs sauts (Thonky), deux (TheGamer) `[V]`. Données : demi-cercle `[O]`.
- Lionshead : des épées tombent, chacune blesse le groupe, puis dégâts sur tous ; chaque épée prépare Corrosion, un cercle ; toute l'équipe en détruit une et se place là (Thonky, TheGamer, Game8 ; CGW et Pocket Guide : celle du milieu) `[V]`. Neuf épées (TheGamer) `[R]` ; autour et au milieu (Game8) `[R]`. CGW seul décrit l'épée du milieu comme plus grande et dit que son explosion touche toute la salle `[?]` : la fiche le cite comme l'avis d'un guide. Corrosion réduit aussi les dégâts infligés (TheGamer) `[R]`.
- Pendant les épées, il lance Flash Powder et Big Boot (Thonky, Game8) `[V]`.
- Big Boot : marqueur rouge, coup qui repousse un joueur (les cinq) `[V]` ; au hasard (Thonky, TheGamer) ou un DPS (Pocket Guide) `[?]`. Arm's Length ou Surecast l'annulent (Thonky seul) `[R]` ; revenir vite à l'endroit sûr (TheGamer) `[R]`.
- Restraint Collar : le soigneur est attaché et ne peut plus agir ; les autres détruisent la chaîne en priorité (les cinq) `[V]`.
- Lionshead et la chaîne arrivent en fin de combat (Game乱舞, avant 6.3) `[R]`.

### Après le donjon

- Thonky : une scène importante suit, qu'il recommande de regarder `[R]`. Rien d'autre n'est repris.
