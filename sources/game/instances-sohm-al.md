# Sources — fiche d'instance : Sohm Al (normal et brutal)

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Sohm Al existe en deux donjons distincts `[O]` : le normal (patch 3.0, niveau 53, épopée de Heavensward) et le brutal (patch 3.5, niveau 60, facultatif), aux boss et aux cartes différents. Le patch 6.2 (23 août 2022) a ouvert les Renforts au normal et « ajusté » ses trois combats `[O]`. Deux guides lus décrivent le normal d'après 6.2 : le Console Games Wiki (CGW) et Thonky (page mise à jour le 1er octobre 2023) ; leurs textes sont rédigés différemment et ne donnent pas les mêmes détails : comptés comme deux sources indépendantes. Les tableaux d'attaques de Gamer Escape ne sont pas datés (ils s'accordent avec les deux autres sur l'essentiel) : troisième appui, faible. Les données du jeu (feuille Action de XIVAPI) donnent la forme et la durée des attaques. Pour le brutal, aucune note officielle lue ne signale de changement depuis 3.5 (absence de mention, pas une confirmation) ; deux pages le décrivent, CGW et Gamer Escape, rédigées différemment. Aucun guide n'a été revérifié au patch 7.58.

Pas de spoiler : les pages lues racontent la quête, qui est le dernier boss du normal, et reproduisent ses répliques ; rien n'en est repris ici ni dans la fiche. Le jeu nomme les trois boss du normal dans les objectifs de la mission (« Vaincre Raskovnik », « Vaincre Myath », « Vaincre Tioman ») : la fiche les nomme donc aussi, sans dire qui ils sont. Les trois PNJ des Renforts sont des personnages de l'histoire : leurs noms ne sont pas repris.

## sources-lues

Sources lues pour le normal (le 2026-12-31) :

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2026-12-31 | 6.2 | Officiel : Renforts ajoutés à Sohm Al ; « Le déroulement du combat contre Raskovnik / Myath / Tioman a été ajusté » ; indices visuels de certains mécanismes modifiés |
| CGW — Sohm Al | https://ffxiv.consolegameswiki.com/wiki/Sohm_Al (lu en texte brut, `action=raw`) | 2026-12-31 | page actuelle : « With the addition of Duty Support in patch 6.2, changes to progression and bosses were implemented » | Infobox, Renforts, objectifs, ennemis, attaques des trois boss, coordonnées des quatre coffres |
| CGW — Raskovnik, Myath, Tioman, Patch 6.2, Mourn in Passing | `…/Raskovnik`, `…/Myath`, `…/Tioman`, `…/Patch_6.2`, `…/Mourn_in_Passing` (`action=raw`) | 2026-12-31 | 3.0 (infobox) ; 6.2 | Fiches de boss sans stratégie ni coordonnées ; Renforts ajoutés au patch 6.2 ; quête de déblocage |
| Thonky — Sohm Al, Dungeon Guide | https://thonky.com/final-fantasy-xiv/duties/sohm-al | 2026-12-31 | « Page last updated October 1, 2023 » (après 6.2) | Déblocage, parcours partie par partie, attaques des trois boss |
| Gamer Escape — Sohm Al | https://ffxiv.gamerescape.com/wiki/Sohm_Al (`action=raw`) | 2026-12-31 | 3.0 (infobox), tableaux d'attaques non datés | Objectifs, tableaux d'attaques des trois boss, coordonnées de coffres |
| Eorzean Tavern — Sohm Al | https://eorzeantavern.com/sohm-al/ | 2026-12-31 | « Current for Patch 7.58 » | Réécriture de CGW : pas comptée comme source indépendante |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, Quest, BNpcName, PlaceName, Action, Status, Map, MapMarker (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2026-12-31 | version de données a6763f1ad063eb10 | Missions, objectifs, Renforts, noms français, forme et durée des attaques, cartes et repères nommés |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/d2d1/01 (et `/02`, `/03`, `d2d8/01` à `/03`) | 2026-12-31 | même version | Plan des trois parties de chaque donjon |
| Cache du jeu du dépôt : missions.json, quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Missions 37 et 221 ; quêtes 67153 et 67938 |

Sources lues pour le brutal (le 2026-12-31) :

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — Sohm Al (Hard) | https://ffxiv.consolegameswiki.com/wiki/Sohm_Al_(Hard) (`action=raw`) | 2026-12-31 | 3.5 (infobox), stratégie non datée | Infobox, objectifs, ennemis, attaques des trois boss |
| CGW — The Leightonward, Gowrow, The Fires of Sohm Al | `…/The_Leightonward`, `…/Gowrow`, `…/The_Fires_of_Sohm_Al` (`action=raw`) | 2026-12-31 | 3.5 | Fiches sans stratégie ni coordonnées ; quête de déblocage |
| Gamer Escape — Sohm Al (Hard) | https://ffxiv.gamerescape.com/wiki/Sohm_Al_(Hard) (`action=raw`) | 2026-12-31 | 3.5 (infobox) | Objectifs, tableaux d'attaques et conseils des trois boss |
| Eorzean Tavern — Sohm Al (Hard) | https://eorzeantavern.com/sohm-al-hard/ | 2026-12-31 | « Current for Patch 7.58 » | Réécriture de CGW (mêmes faits, mêmes tournures) : pas comptée comme source indépendante |

Illisibles ou sans page : TheGamer et Icy Veins (404 pour les adresses essayées, normal et brutal), Thonky (404 pour le brutal), ffxivinfo.com (pas de réponse). Les vidéos liées par CGW (« Sohm Al Guide (Updated for 6.2) », « Sohm Al (Hard) Dungeon Guide ») n'ont pas été regardées. Aucun guide en français trouvé.

## sohm-al-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Sohm Al | Sohm Al | ContentFinderCondition 37 |
| Sohm Al (Hard) | Sohm Al (brutal) | ContentFinderCondition 221 |
| Mourn in Passing | Les cimes de Sohm Al | Quest 67153 |
| The Fires of Sohm Al | Pour le repos des dragons | Quest 67938 |
| Heavensward (quête) | Les yeux rivés au ciel | Quest 67205 |
| The Dravanian Forelands | Avant-pays dravanien | PlaceName 2000 |
| The Churning Mists | L'Écume des cieux de Dravania | PlaceName 2002 |
| Idyllshire | Idyllée | PlaceName 2082 |
| The South Face | Versant sud | repère des cartes d2d1/01 et /02 |
| Greenlinn | Vertaven | repère de la carte d2d1/01 |
| The Veins | Les Artères | repère des cartes |
| The Red Crypt, The Blue Crypt | La Crypte rouge, La Crypte bleue | repères des cartes d2d1/02 et d2d8/02 |
| The Wound | La Plaie | PlaceName 1612 |
| Betrayal | Sente de l'Immoralité | repère des cartes |
| Hess Afah | Hess Afah | repère des cartes d2d1/03 et d2d8/01 |
| The Fever | La Fièvre | PlaceName 1890 |
| The Heart | Le Cœur | PlaceName 1889 |
| Lava Tube | Tunnel de lave | repère de la carte d2d8/03 |
| Raskovnik | Raskovnik | BNpcName 3791 |
| Myath | Myath | BNpcName 3793 |
| Tioman | Tioman | BNpcName 3798 |
| the Right Wing of Injury, the Left Wing of Tragedy | aile droite, aile gauche | BNpcName 4389, 4388 |
| drakespur | éperon draconique | BNpcName 3803 |
| pollen cluster | grappe de pollen | BNpcName 3802 |
| blooming ochu | otyugh épanoui | BNpcName 3799 |
| flying killer | tueur volant | BNpcName 3800 |
| Abalathian vulture | vautour d'Abalathia | BNpcName 3801 |
| Dravanian hornet | frelon dravanien | BNpcName 3444 |
| pyrodragon, cryodragon | pyrodragon, cryodragon | BNpcName 3809, 3810 |
| wounded pyrodragon, wounded cryodragon | pyrodragon blessé, cryodragon blessé | BNpcName 3815, 3816 |
| ice boulder | roche glacée | BNpcName 3812 |
| glacier sprite | élémentaire de glacier | BNpcName 3026 |
| deep-mountain wyvern | wyverne des cimes | BNpcName 3814 |
| ergodragon | ergodragon | BNpcName 3811 |
| blood of the mountain | sang des montagnes | BNpcName 3797 |
| rheum of the mountain | sécrétion des montagnes | BNpcName 3796 |
| chyme of the mountain | chyme des montagnes | BNpcName 3794 |
| Bloody Caress | Caresse sanglante | Action 3793 |
| Acid Rain | Pluie acide | Action 3794, 3799 |
| Phytobeam | Rayon solaire | Action 3797 |
| Leafstorm | Tempête de feuilles | Action 3798 |
| Floral Trap | Piège floral | Action 5009 |
| Flower Devour | Bâfrée | Action 5010 |
| Spit | Crachat | Action 5011, 5012 |
| Sweet Scent | Doux parfum | Action 5013 |
| Overbite | Morsure violente | Action 3803 |
| Razor Scales | Écailles rasantes | Action 3804 |
| Ensnare | Piégeage | Action 3805 |
| Mad Dash | Ruée démente | Action 3806 à 3809 |
| Primordial Roar | Rugissement primitif | Action 3810 |
| Third Leg Forward | Fauchage | Action 4994 (et d'autres lignes du même nom) |
| The Last Song | Dernière rengaine | Action 4995 (et d'autres lignes du même nom) |
| Abyssic Buster | Brisement abyssal | Action 3811 |
| Dark Star | Étoile noire | Action 3812 |
| Chaos Blast | Explosion de chaos | Action 3813, 3819 |
| Comet | Comète | Action 3814, 3816 |
| Heavensfall | Chute céleste | Action 3815, 3817, 3818 |
| the Leightonward | Chortocyon | BNpcName 5529 |
| spore sac, small spore sac | sac de spores, petit sac de spores | BNpcName 5585, 5586 |
| Gowrow | Gowrow | BNpcName 5530 |
| lava scorpion | scorpion de lave | BNpcName 5531 |
| the scorpion's claw, the scorpion's tail | pince du scorpion, queue du scorpion | BNpcName 5532, 5533 |
| Wild Horn | Corne sauvage | Action 7213 |
| Excretion | Mucus | Action 7214 |
| Spore Sac | Sac de spores | Action 7215 |
| Inflammable Fumes | Gaz inflammable | Action 7216, 7217 |
| Glorious Blaze | Embrasement | Action 7218, 7219 |
| Volcanic Howl | Hurlement volcanique | Action 7220 |
| Tail Smash | Queue fracassante | Action 7221 |
| Tail Swing | Queue balayante | Action 7222 |
| Ripper Claw | Griffe éventreuse | Action 7223 |
| Wind Slash | Rafale cinglante | Action 7224 |
| Wild Charge | Charge sauvage | Action 7225 |
| Hot Charge | Charge brûlante | Action 7226 |
| Fireball | Boule de feu | Action 7227 |
| Lava Flow | Flot de lave | Action 7228, 7229 |
| Flying Press | Aplatissement | Action 7230 |
| Volcanic Activity | Éruption volcanique | Action 7231 |
| Deadly Thrust | Transpercement mortel | Action 7232, 7240 |
| Realm Shaker | Secousse tellurique | Action 7233 |
| Molten Silk | Soie en fusion | Action 7234 à 7236 |
| Hiss | Sifflet | Action 7237 |
| Borehole | Forage | Action 7238 |
| Rampart (action de rôle des tanks, niveau 8) | Rempart | Action 7531 |
| Esuna (action de rôle des soigneurs, niveau 10) | Guérison | Action 7568 |
| Poison | Poison | Status 18 (« Des dégâts périodiques de poison sont subis. ») |
| Heavy | Pesanteur | Status 14 (« La vitesse de déplacement est réduite. ») |
| Infirmity | Infirmité | Status 172 (« L'effet des sorts de restauration des PV est réduit. ») |
| Damage Up | Bonus de dégâts | Status 61 (« Les dégâts infligés sont augmentés. ») |
| Stun | Étourdissement | Status 2 (« Toute action est impossible. ») |

Objectifs de la mission, lus dans InstanceContentTextData `[O]` : normal (8700 à 8702) « Vaincre Raskovnik », « Vaincre Myath », « Vaincre Tioman » ; brutal (14400 à 14404) « Atteindre La Plaie », « Vaincre Chortocyon », « Atteindre La Fièvre », « Vaincre Gowrow », « Franchir Le Cœur ». Le dernier boss du brutal n'apparaît pas dans ces lignes : le jeu ne le masque pas par « ??? », il ne le nomme simplement pas à cet endroit. CGW et Gamer Escape donnent un sixième objectif, « Defeat the lava scorpion » ; le nom français « scorpion de lave » vient de BNpcName 5531, ligne voisine de celles des deux autres boss (5529, 5530). Ce nom ne dévoile rien de l'histoire : la fiche le nomme (choix à relire).

Ce que la feuille Action dit des attaques `[O]` (type de zone `CastType` : 1 = une cible, 2 = cercle posé, 3 = cône, 4 = ligne, 5 = cercle autour du lanceur, 8 = charge, 10 = anneau ; `EffectRange` = portée ; `Cast100ms` = incantation ; `Omen` = indicateur au sol). Les lignes 3793 à 3819 et 5009 à 5013 portent les noms des attaques du normal, les lignes 7213 à 7240 celles du brutal, et se suivent ; rien dans les données lues ne rattache une action à un boss : c'est la concordance des noms avec les guides et la suite des lignes qui le font penser (interprétation). Aucun bloc récent (patch 6.2) portant ces noms n'a été trouvé : ces lignes ne disent pas ce que 6.2 a changé `[?]`. Les durées d'incantation ne viennent que de ces lignes : la fiche les donne « d'après les données du jeu » ou ne les chiffre pas.

- Normal. Caresse sanglante : cône de 8, sans incantation. Pluie acide : une ligne sur une cible (3794, 4 s) et une ligne en cercle de 6 posé (3799, 3,5 s). Rayon solaire : ligne de 45 de long et 12 de large, 3 s. Tempête de feuilles : toute la salle, 3 s. Piège floral : cône de portée 45 (ce qui appuie Thonky : les joueurs proches du joueur marqué sont attirés aussi). Bâfrée : cercle de 8, 3 s. Crachat : toute la salle, 3 s. Doux parfum : 3 s.
- Normal. Écailles rasantes : cône de 60° (indicateur `gl_fan060`), 3 s. Ruée démente : cercle de 6, quatre lignes (3 s et 5 s). Rugissement primitif : toute la salle, 3 s. Dernière rengaine (ligne 4995, voisine de Fauchage 4994 ; sept lignes portent ce nom, de 0 à 12 s) : toute la salle, incantation de 12 s. Le rattachement de cette ligne au donjon est le plus plausible, sans plus `[?]`.
- Normal. Brisement abyssal : cône de 25, sans incantation. Explosion de chaos : cercle de 2 (2 s), puis lignes de 50 de long et 4 de large (2 s). Comète : cercle de 4 posé (3 s). Chute céleste : cercles de 5 (3 s). Étoile noire : toute la salle, 5 s.
- Brutal. Corne sauvage : cône de 10, sans incantation. Mucus : une cible, 3 s. Gaz inflammable : toute la salle, 3 s. Sac de spores : 3 s. Embrasement : une ligne en cercle de 8 (3 s) et une ligne à toute la salle avec l'indicateur des attaques « de proximité » (`gl_shipimpact`).
- Brutal. Hurlement volcanique : toute la salle. Queue fracassante : cône de 12. Queue balayante : cercle de 10. Griffe éventreuse : cône de 5. Rafale cinglante : cercle de 6. Charge sauvage : charge large de 8 ; Charge brûlante : charge large de 12. Boule de feu : cercle de 6. Flot de lave : cône de 24. Aucune de ces lignes n'a d'indicateur au sol, sauf Hurlement volcanique.
- Brutal. Soie en fusion : trois lignes, un anneau (`gl_sircle_1005`, intérieur 5, extérieur 10) et deux éventails de 270° (`gl_fan270`), 3 s. Transpercement mortel : une cible, deux lignes (7232, 4 s ; 7240, 3 s) ; rien ne dit laquelle est celle du boss et laquelle celle des queues. Secousse tellurique : cercle autour du lanceur, portée 3, avec indicateur au sol, 3 s (ce qui va dans le sens du « courte portée » de CGW plutôt que du « grand » de Gamer Escape). Aplatissement : cercle de 6, 4 s. Éruption volcanique : cercle de 4, 3 s. Forage : incantation de 12 s.

## sohm-al-normal

Mission et déblocage :

- Mission 37 `[O]` : donjon, niveau 53, synchronisé au 54, niveau d'objet moyen 105, 4 joueurs, extension Heavensward.
- Ouvert par la quête d'épopée « Les cimes de Sohm Al » (*Mourn in Passing*), niveau 53, prise dans l'Avant-pays dravanien `[V]` (CGW, Thonky, Gamer Escape ; cache du jeu pour le nom, le niveau et le lieu). Le cache ne lie pas la quête à la mission (`ouvre_mission` vide) : le lien vient des guides.
- Renforts possibles `[O]` : DawnContent 215 pointe vers la mission 37 ; notes de 6.2 (« Le système de renforts a été ajouté aux donjons ci-dessous. […] Heavensward : Sohm Al, L'Aire, La Voûte »). CGW liste trois PNJ : un tank ou DPS, un soigneur ou DPS, un DPS `[R]`.
- Entrée dans l'Avant-pays dravanien `[R]` (CGW, infobox : coordonnées 8, 6, non reprises dans la fiche).

Ce que le patch 6.2 a changé :

- Officiel `[O]` : le déroulement des combats contre Raskovnik, Myath et Tioman « a été ajusté », sans dire en quoi ; Sohm Al figure aussi dans la liste des missions dont « les indices visuels associés à certains mécanismes ont été modifiés ».
- CGW `[R]` : « changes to progression and bosses were implemented », sans liste. Les notes officielles des patchs suivants n'ont pas été relues une à une pour ce donjon `[?]`.

Plan `[O]` (cartes et repères du jeu) : trois cartes, une par partie, d2d1/01 « Sohm Al - Versant sud », d2d1/02 « Sohm Al - Les Artères », d2d1/03 « Sohm Al - Sente de l'Immoralité ». Le jeu ne rattache à la mission que la première. Chaque carte ne montre que sa propre partie. Repères nommés (position en % de l'image) : carte 01, passage vers Les Artères (60,2 ; 66,4) et Vertaven (56,0 ; 71,6) ; carte 02, arrivée du Versant sud (64,2 ; 65,4), La Crypte rouge (68,4 ; 48,7), La Crypte bleue (60,2 ; 52,3), La Plaie (49,3 ; 46,0), passage vers la Sente de l'Immoralité (51,4 ; 38,6) ; carte 03, arrivée des Artères (49,4 ; 37,4), Hess Afah (44,7 ; 17,1).

Place des boss sur les cartes :

- Aucune source lue ne donne la salle ni les coordonnées de Raskovnik et de Myath. La fiche les place d'après la carte et l'ordre du parcours `[?]` : Raskovnik dans la salle ovale de Vertaven, dernière salle de la première carte avant le passage vers Les Artères ; Myath dans La Plaie, grande salle ronde de la deuxième carte, dernière avant le passage vers la troisième (dans le brutal, les objectifs du jeu font de La Plaie une salle de boss, ce qui va dans le même sens sans rien prouver pour le normal). À confirmer en jeu.
- Tioman `[R]` : sur la plate-forme ronde de Hess Afah, au bout de la troisième carte. Thonky place deux coffres « à l'est de l'escalier qui monte à la plate-forme ronde », juste avant le combat ; CGW donne ces coffres en (10,4 ; 5,2) et (10 ; 5), soit au pied du cercle de Hess Afah (10,2 ; 4,5 d'après le repère du jeu). Le texte d'ambiance repris par CGW situe aussi Tioman à Hess Afah.
- Départ du trajet `[?]` : aucune source ne le situe ; pris au bout en cul-de-sac de la première carte, à l'opposé du passage vers Les Artères. Le couloir n'a pas d'embranchement.
- Coffres `[R]` (CGW) : (13,4 ; 10,3) et (11,2 ; 11,6), que leurs coordonnées placent sur la deuxième carte (entre les deux cryptes, puis juste avant La Plaie) ; (10,4 ; 5,2) et (10 ; 5) sur la troisième. Aucun sur la première. Le rattachement d'un coffre à une carte est une déduction `[?]`.

Parcours `[R]` (Thonky seul le décrit ; les ennemis cités sont dans la liste de CGW et dans les données du jeu) :

- Première partie. Un éperon draconique (*Drakespur*) sème des grappes de pollen (*Pollen Cluster*) immobiles ; une grappe explose si un joueur est près d'elle et inflige Poison, qui s'accumule et que Guérison (*Esuna*) retire. Tuer l'éperon vite ; les attaques à distance détruisent les grappes sans risque. Tuer les otyughs épanouis (*Blooming Ochu*) et les tueurs volants (*Flying Killer*) ouvre le rideau de lianes ; la salle suivante a deux éperons, puis le premier boss.
- Deuxième partie. Un dragon qu'on ne peut pas cibler bombarde le chemin de boules de feu, puis le pyrodragon se pose : on l'attaque, il s'envole à la moitié de sa vie et le passage s'ouvre. Plus loin, un dragon fait tomber des roches glacées (*Ice Boulder*) d'où sortent des élémentaires de glacier (*Glacier Sprite*) : détruire les roches arrête les élémentaires ; le cryodragon se pose, même chose à 50 %.
- Troisième partie. Tuer les dragons fait disparaître le rocher qui barre le chemin ; derrière, une wyverne des cimes puis un ergodragon. Les deux dragons d'avant reviennent et lancent ensemble roches glacées et boules de feu : éviter, détruire les roches ; au bout d'un moment le cryodragon blessé et le pyrodragon blessé se posent et il faut les vaincre. Deux coffres à l'est de l'escalier de la plate-forme ronde.
- CGW (dialogues des Renforts) recoupe seulement l'existence des éperons draconiques et de leur pollen dans la première partie.

Raskovnik :

- Pluie acide (*Acid Rain*) `[V]` : de petits cercles sous tous les joueurs ; en sortir (CGW, Thonky, Gamer Escape ; données : cercle de 6).
- Doux parfum (*Sweet Scent*), Piège floral (*Floral Trap*), Bâfrée (*Flower Devour*) `[V]` : des frelons dravaniens apparaissent, ne font pas de dégâts et avancent lentement vers le boss ; un joueur est marqué. Après quelques instants le boss attire le joueur marqué à lui (Thonky : et les joueurs proches de lui) et l'étourdit (CGW : 2 secondes), puis lance Bâfrée, un cercle autour de lui. Chaque frelon pris dans Bâfrée donne au boss un bonus de dégâts qui s'accumule : tuer les frelons avant. Le joueur attiré s'enfuit dès qu'il peut bouger (Thonky). Gamer Escape : avec de bons dégâts, on peut ignorer les frelons (non repris : conseil non daté).
- Crachat (*Spit*) et Tempête de feuilles (*Leafstorm*) `[R]` : dégâts à tout le groupe, à soigner (CGW pour Crachat ; Thonky pour Tempête de feuilles ; Gamer Escape et données pour les deux). Aucune des deux n'est citée par les deux guides d'après 6.2 à la fois, et Gamer Escape n'est pas daté : pas de recoupement suffisant.
- Rayon solaire (*Phytobeam*) `[R]` : ligne droite partant du boss vers un joueur au hasard (Thonky, Gamer Escape ; données : ligne large). CGW, à jour de 6.2, ne le cite pas, et Gamer Escape n'est pas daté : pas de recoupement suffisant.
- Caresse sanglante (*Bloody Caress*) `[R]` : coup sur le joueur que le boss vise (Thonky) ; Gamer Escape et les données en font un cône devant le boss.

Myath :

- Écailles rasantes (*Razor Scales*) `[V]` : grand cône vers un joueur au hasard (CGW, Thonky, Gamer Escape ; données : cône de 60°, 3 s).
- Rugissement primitif (*Primordial Roar*) `[V]` : un peu de dégâts à tout le groupe et quatre créatures gluantes, deux rouges (sang des montagnes) et deux bleues (sécrétion des montagnes) (CGW). Thonky les dit bleues et orange, et impossibles à cibler ; Gamer Escape (non daté) conseillait de les tuer : divergence sur le fait qu'on puisse les attaquer `[?]`, la fiche ne dit pas de les tuer.
- Piégeage (*Ensnare*) puis Ruée démente (*Mad Dash*) `[V]` : Myath saute sur une créature (CGW) ou l'avale (Thonky, Gamer Escape), puis vise un joueur. Créature rouge (orange chez Thonky) : marque de regroupement, tout le monde se serre contre le joueur marqué pour partager les dégâts. Créature bleue : un cercle sur le joueur visé, qui s'écarte des autres. Les trois sources s'accordent sur la règle.
- Chyme des montagnes (*Chyme of the Mountain*) `[V]` : à partir du deuxième Rugissement primitif (CGW ; Thonky : « plus tard »), une cinquième créature, grosse et verte, incante Dernière rengaine (*The Last Song*), de très gros dégâts à tout le groupe si l'incantation aboutit : la tuer avant (CGW, Thonky, Gamer Escape ; données : incantation de 12 s).
- Fauchage (*Third Leg Forward*) `[?]` : Thonky dit qu'il frappe devant le boss (le tank le tourne dos au groupe) ; Gamer Escape en fait un coup de queue vers l'arrière. Sources divergentes : la fiche conseille de rester sur les flancs. Morsure violente (*Overbite*) `[R]` : coup sur le joueur que le boss vise (Thonky).

Tioman :

- Brisement abyssal (*Abyssic Buster*) `[V]` : cône devant le boss, sur le joueur qu'il vise ; le tank le garde dos au groupe (CGW, Thonky, Gamer Escape ; données : cône).
- Explosion de chaos (*Chaos Blast*) `[V]` : un petit cercle à un endroit de la salle, puis des lignes qui en partent dans plusieurs directions (CGW, Thonky ; données : cercle de 2 puis lignes de 4 de large). Gamer Escape dit « sur chaque joueur » (non repris).
- Comète (*Comet*) `[V]` : des cercles au hasard dans la salle (CGW) et deux joueurs autres que le tank marqués. Quelques secondes plus tard un rocher tombe là où chaque joueur marqué se trouvait, et ses dégâts sont d'autant plus forts qu'on en est près. Les joueurs marqués vont au bord de la salle, loin du tank, et reviennent dès que la marque disparaît (CGW) ; les autres s'éloignent des rochers (Thonky). Gamer Escape : ne pas poser deux comètes l'une près de l'autre. Plus tard dans le combat (Thonky : après la phase des ailes), trois joueurs sont marqués.
- Phase des ailes `[V]` : à 50 % de sa vie, Tioman devient invulnérable (Gamer Escape : elle va au centre de la salle) ; l'aile droite et l'aile gauche deviennent deux cibles, à détruire toutes les deux pour reprendre le combat (CGW, Thonky, Gamer Escape). Thonky : Tioman gagne un bonus de dégâts qui s'accumule tant que les ailes tiennent.
- Chute céleste (*Heavensfall*) `[V]`, pendant cette phase, plusieurs fois : un joueur au hasard est marqué, puis un groupe de cercles tombe là où il se trouve ; il s'écarte des autres et sort des cercles dès qu'ils paraissent (CGW, Thonky, Gamer Escape).
- Étoile noire (*Dark Star*) `[V]` : dégâts à tout le groupe, inévitables (CGW, Thonky ; données : toute la salle, 5 s). Thonky dit qu'elle revient régulièrement à partir de la phase des ailes.

## sohm-al-brutal

Mission et déblocage :

- Mission 221 `[O]` : donjon, niveau 60, niveau d'objet moyen 230, 4 joueurs. Territoire et cartes différents du normal (d2d8) : rien de commun dans les combats.
- Pas de Renforts `[O]` : aucune ligne de DawnContent ne pointe vers la mission 221 ; CGW ne lui donne que le mode exploration `[R]`.
- Ouvert par la quête annexe « Pour le repos des dragons » (*The Fires of Sohm Al*), niveau 60, prise à Idyllée `[V]` (CGW, Gamer Escape pour le nom de la quête ; cache du jeu pour le nom français, le niveau et le lieu). Quête préalable : « Les yeux rivés au ciel » (*Heavensward*), dernière quête de l'épopée de Heavensward 3.0 `[V]` (CGW : `req-quest = Heavensward (Quest)` ; cache du jeu : `prev` 67205).
- Entrée dans L'Écume des cieux de Dravania `[R]` (CGW, infobox : 26,1 ; 36,7, non reprises dans la fiche).

Plan `[O]` (cartes et repères du jeu) : trois cartes, d2d8/01 « Sohm Al - Sente de l'Immoralité », d2d8/02 « Sohm Al - Les Artères », d2d8/03 « Le Cœur ». Le donjon se parcourt du haut vers le bas, à l'inverse du normal : la première carte part de Hess Afah (52,2 ; 42,4) et rejoint Les Artères (56,8 ; 63,0). Repères de la deuxième carte : arrivée de la Sente de l'Immoralité (41,2 ; 48,4), La Plaie (40,7 ; 56,2), La Crypte bleue (51,4 ; 61,6), La Fièvre (53,5 ; 43,3), passage vers Le Cœur (52,3 ; 38,6). Troisième carte : arrivée des Artères (61,0 ; 62,6), Tunnel de lave (43,8 ; 38,7), une salle ronde au bout du couloir.

Place des boss et trajet :

- Chortocyon dans La Plaie, Gowrow dans La Fièvre `[O]` pour la salle : les objectifs du jeu s'enchaînent « Atteindre La Plaie », « Vaincre Chortocyon », « Atteindre La Fièvre », « Vaincre Gowrow », et les repères du jeu situent ces deux salles sur la deuxième carte. Le centre et la taille du recadrage sont posés à l'œil `[?]`.
- Scorpion de lave `[?]` : aucune source ne situe son combat. Placé dans la salle ronde du Tunnel de lave, au bout de la troisième carte (« Le Cœur »), seule salle de cette carte. À confirmer en jeu.
- Trajet `[?]` : aucun guide lu ne décrit le parcours du brutal. La fiche trace la deuxième carte seulement, de l'arrivée à La Plaie, puis à La Crypte bleue, La Fièvre et la sortie, en suivant le seul couloir que la carte montre, dans l'ordre des objectifs. Interprétation de la carte et des repères du jeu.
- Coffres `[R]` (Gamer Escape) : (11,7 ; 12,2) et (12,8 ; 10,9), non placés dans la fiche.

Chortocyon (*The Leightonward*) :

- Corne sauvage (*Wild Horn*) `[V]` : coup en cône devant le boss, sans zone dessinée (Gamer Escape ; données : cône sans incantation) ; CGW le dit « petit coup sur le tank ». Gamer Escape : garder le boss dos au groupe.
- Gaz inflammable (*Inflammable Fumes*) `[V]` : dégâts à tout le groupe (CGW, Gamer Escape ; données).
- Sac de spores (*Spore Sac*) `[V]` : de nombreux petits sacs qu'on ne peut pas cibler apparaissent au sol et explosent chacun en cercle après un moment (CGW, Gamer Escape ; données : Embrasement, cercle de 8). À partir de la deuxième fois, un gros sac s'y ajoute, puis un de plus à chaque fois (CGW seul `[R]` ; Gamer Escape dit seulement qu'il y a deux tailles) ; le gros sac explose en frappant toute la salle, d'autant plus fort qu'on en est près : aller à l'autre bout de la salle en évitant les petits (CGW, Gamer Escape ; données : indicateur de proximité).
- Mucus (*Excretion*) `[V]` : le boss se tourne vers un joueur au hasard (Gamer Escape), le blesse et lui inflige Pesanteur, 30 secondes d'après CGW.

Gowrow :

- Pas de barre d'incantation `[V]` : ses attaques ne s'annoncent que par ses gestes (CGW, Gamer Escape ; données : aucune zone au sol). CGW : le journal de combat affiche quand même « Gowrow prépare… ».
- Toutes ses attaques sauf Hurlement volcanique infligent Infirmité pendant 8 secondes (soins reçus réduits), que Guérison ne retire pas `[V]` (CGW, Gamer Escape ; description du Status).
- Hurlement volcanique (*Volcanic Howl*) `[V]` : dégâts à tout le groupe ; le boss gagne pour un temps un bonus de dégâts, son ventre rougeoie, et ses attaques changent (CGW, Gamer Escape).
- Griffe éventreuse (*Ripper Claw*) `[V]` : il lève le bras gauche ; coup en cône devant lui. Quand il rougeoie, une tornade apparaît en plus là où était le tank et explose en repoussant après quelques secondes `[R]` (CGW seul). Gamer Escape décrit à part Rafale cinglante (*Wind Slash*) : bras droit levé, repousse les joueurs devant lui ; les données en font un cercle de 6. Divergence de détail `[?]`.
- Queue fracassante (*Tail Smash*) `[V]` : il lève la queue (CGW : en se tordant vers sa gauche) ; cône derrière lui, qui repousse. Quand il rougeoie, Queue balayante (*Tail Swing*) à la place : cercle autour de lui (CGW, Gamer Escape ; données : cône de 12, cercle de 10).
- Boule de feu (*Fireball*) `[V]` : il se dresse, mains jointes, tourné vers un joueur, puis frappe en cercle là où ce joueur se trouvait. Quand il rougeoie, Flot de lave (*Lava Flow*) à la place : un cône étroit de feu qui dure, vers un joueur (CGW, Gamer Escape ; données). CGW dit que le geste est le même ; Gamer Escape ajoute que son dos luit en blanc.
- Charge sauvage (*Wild Charge*) `[V]` : il prend une posture d'épaule en avant, puis charge en ligne vers un joueur et repousse. Quand il rougeoie, Charge brûlante (*Hot Charge*) : même chose, en repoussant beaucoup plus loin (CGW). Gamer Escape : la charge a une portée maximale ; le geste de l'épaule en avant n'est décrit que par CGW `[R]`.

Scorpion de lave (*Lava Scorpion*) :

- Soie en fusion (*Molten Silk*) `[V]` : zone dessinée au sol autour du boss, de plusieurs formes. Un éventail de 270° dont l'abri est derrière lui (CGW) ou, selon le cas, devant ou derrière (Gamer Escape ; données : deux lignes en éventail de 270°) ; ou un anneau, dont l'abri est tout contre lui ou plus loin (Gamer Escape ; données : anneau de 5 à 10). CGW : il se retourne souvent et recommence de l'autre côté.
- Transpercement mortel (*Deadly Thrust*) `[V]` : très gros coup sur le tank (CGW, Gamer Escape ; données : une cible, 4 s).
- Sifflet (*Hiss*) `[V]` : fait apparaître 2 à 4 créatures à tuer (CGW, Gamer Escape). Les pinces du scorpion incantent Forage (*Borehole*), qui dépose une flaque de lave : les tuer avant la fin de l'incantation, en premier (CGW, Gamer Escape ; données : incantation de 12 s). Gamer Escape : deux pinces à la fois plus tard. Sur les queues du scorpion, les deux pages divergent (CGW : une version faible de Transpercement mortel ; Gamer Escape : Soie en fusion) `[?]`, non repris.
- Secousse tellurique (*Realm Shaker*) `[V]` : cercle autour du boss, de courte portée (CGW) ; « grand » d'après Gamer Escape (données : cercle autour du lanceur, 3 s).
- Aplatissement (*Flying Press*) `[V]` : un joueur au hasard est marqué (Gamer Escape : d'une flèche rouge) ; le boss se tourne vers lui et lui saute dessus après quelques secondes. Les dégâts touchent aussi les voisins (CGW). Une flaque de lave reste à l'endroit de l'impact et les flaques grandissent (CGW, Gamer Escape). Gamer Escape : déposer les flaques au bord de la plate-forme, les unes contre les autres ; pendant que le boss revient, de petits cercles apparaissent au sol (données : Éruption volcanique, cercle de 4).
- Les flaques de lave font très mal (CGW) `[R]`. Le bord de la salle se fissure et s'effondre dans la lave, ce qui réduit beaucoup la place ; y rester blesse en continu (Gamer Escape seul) `[R]`.
- CGW : attention à Transpercement mortel quand des créatures frappent en même temps ; le tank garde une action défensive et le soigneur se tient prêt `[R]`.
