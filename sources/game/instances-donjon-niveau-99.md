# Sources — fiche d'instance : donjon de niveau 99

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
**SPOILER** : ce fichier contient des noms qui dévoilent l'histoire de Dawntrail, dans le tableau des sources et dans la section « donjon-99-spoiler ». Il ne raconte ni l'intrigue ni les scènes : la description de la mission, l'introduction des guides, les répliques et les textes des terminaux (Console Games Wiki) ont été lus et ne sont pas repris.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/5fed58bd8cb/ | 2027-01-01 | « Version : mise à jour 7.58 » | Officiel : niveau, trois boss, récompenses (niveau d'objet 678) |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : effet « Volonté inébranlable » en Renforts et en Adjuration |
| Lodestone FR — notes de la mise à jour 7.58 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/cd7e8b0606659ba1205161051924de7519399399/ | 2027-01-01 | 7.58 | Officiel : plus d'expérience en Adjuration, ce donjon est dans la liste |
| Lodestone FR — les 22 autres notes de 7.0 à 7.57 | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 7.0 à 7.57 | Cherchées pour le nom du donjon et des boss : seules mentions, deux meubles (7.15) |
| CGW — Origenics | https://ffxiv.consolegameswiki.com/wiki/Origenics (texte brut, `action=raw`) | 2027-01-01 | 7.0 (infobox) | Objectifs, attaques des trois boss, ennemis, récompenses |
| Thonky — Origenics, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/origenics | 2027-01-01 | non daté | Attaques des trois boss, dans l'ordre |
| Gamer Escape — FFXIV Dawntrail Guide: Origenics | https://gamerescape.com/2024/07/13/ffxiv-dawntrail-guide-level-99-dungeon/ | 2027-01-01 | 7.0, 13 juillet 2024 | Le plus détaillé : ordre des attaques, groupes d'ennemis |
| Icy Veins — Origenics Dungeon Guide | https://www.icy-veins.com/ffxiv/origenics-full-dungeon-guide | 2027-01-01 | 7.0, 30 juin 2024 | Liste courte des attaques, ennemis ordinaires |
| Game8 (anglais) — Origenics Dungeon Guide | https://game8.co/games/Final-Fantasy-XIV/archives/463316 | 2027-01-01 | 7.05, 8 août 2024 | Attaques principales ; une erreur sur les tourelles (voir plus bas) |
| Game8 (japonais) — オリジェニクスの攻略とマップ | https://game8.jp/ff14/622005 | 2027-01-01 | mis à jour le 12 mars 2026 | Attaques principales, sommeil sur la tortue |
| nowff14 — 魂魄工廠 オリジェニクス 攻略 | https://nowff14.blogspot.com/2024/08/FF14-Origenics.html | 2027-01-01 | 7.0, 10 août 2024 | En japonais : schémas de placement, cartes avec le départ et les boss |
| ff14jikoman — オリジェニクス 自分用攻略メモ | https://ff14jikomanblog.com/orijyenikusu/ | 2027-01-01 | revu le 4 janvier 2026 | En japonais : ordre des attaques, groupes d'ennemis |
| GoGoGamer — オリジェニクス コンテンツサポーター | https://55gamer.com/ffxiv/dawntrail/origenics/ | 2027-01-01 | revu le 9 mai 2026 | En japonais : fait en Renforts, liste courte |
| BossMod Reborn — module D05Origenics | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Dawntrail/Dungeon/D05Origenics | 2027-01-01 | branche principale | Code d'un outil tiers, lu pour les mesures : tailles de salle, angles, distances de poussée, rangées de tourelles |
| XIVAPI v2, feuilles ContentFinderCondition, ContentTodo, InstanceContentTextData, DawnContent, Map, MapMarker, PlaceName, Action, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | version de données a6763f1ad063eb10 | Noms officiels, objectifs, tailles et durées des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/x6d2/01 à `/05` | 2027-01-01 | même version | Les cinq cartes, 2048 × 2048 |

Non lus : TheGamer (page introuvable), vidéo liée par CGW. Indépendance : CGW, Thonky, Gamer Escape, Icy Veins, Game8, nowff14 et ff14jikoman ont des textes rédigés séparément ; leur accord vaut recoupement. Les deux pages de Game8 comptent pour une.

## donjon-99-spoiler

**SPOILER.** Noms officiels lus dans XIVAPI v2 `[O]`. « Non repris » : absent de la fiche et de la note.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Origenics | L'Origenèse | ContentFinderCondition 825 ; titre masqué |
| The Resilient Son | L'enfant prodige | quête d'épopée qui ouvre le donjon (CGW, Thonky, Gamer Escape, Icy Veins, Game8 ; nom français : base) ; non repris |
| Clear the hover docks | Franchir le port de livraison | InstanceContentTextData 38200 (objectif 1) ; non repris |
| Clear the resource transport elevator | Atteindre l'ascenseur de transport | 38201 (objectif 2) ; non repris |
| Defeat Herpekaris | Vaincre Herpekaris | 38202 (objectif 3) |
| Clear the soul management division | Franchir la zone de contrôle des âmes | 38203 (objectif 4) ; non repris |
| Defeat Deceiver | Vaincre Mystificatrix | 38204 (objectif 5) |
| Clear the soul research division | Franchir le laboratoire de recherche | 38205 (objectif 6) ; non repris |
| Defeat Ambrose the Undeparted | Vaincre Ambrose | 38206 (objectif 7) |
| Herpekaris | Herpekaris | BNpcName 12741 ; en clair |
| Deceiver | Mystificatrix | BNpcName 12693 ; masqué |
| Ambrose the Undeparted | Ambrose | BNpcName 12695 ; masqué |
| Superfluity, Origenics Eyeborg | superflu, monoborg de l'Origenèse | BNpcName 12697, 12840 ; « trois ennemis » dans la fiche |
| Origenics Sentry G9 | sentinelle de l'Origenèse G9 | BNpcName 12694 ; « robots » dans la fiche |
| Origenics Turret, Aerostat, Automatoise | tourelle, aérostat, automatoise de l'Origenèse | BNpcName 12838, 12895, 10792 ; « tourelle », « aérostat », « tortue » dans la fiche |
| Origenics Eyeclops, Katobleps, Sentry S9, S10, G10 | monocle, katobleps, sentinelle S9, S10, G10 de l'Origenèse | BNpcName 12834, 12835, 12837, 12836, 12894 ; non repris |
| Transport Elevator | Monte-charge | PlaceName 5010, carte 03 (premier boss) ; non repris |
| Surveillance Room | Salle de surveillance | repère MapMarker 618 (carte 04, deuxième boss) ; non repris |
| Enhancement Testing Grounds | Salle de renforcement expérimental | repère MapMarker 619 (carte 05, dernier boss) ; non repris |

Écarts entre le français et l'anglais `[O]` : le deuxième boss a un autre nom, le dernier perd son surnom anglais. La fiche suit le français. Aucun objectif n'est masqué par « ??? ».

Masquage. Le titre est masqué : la base le marquait déjà `SPOILER`. Le deuxième et le dernier boss sont masqués par prudence. Le premier est une bête sans rapport avec l'histoire : il reste en clair.

## donjon-99-actions

Noms et formes des attaques, lus dans XIVAPI v2 `[O]`. Lecture des feuilles : `CastType` 2 = cercle, 10 = anneau, 12 = rectangle, 13 = cône ; `EffectRange` = rayon ou longueur ; `XAxisModifier` = largeur.

| Anglais | Français | Feuille Action, ligne |
|---|---|---|
| Strident Shriek | Cri strident | 36519 (rayon 60, 5 s) |
| Vasoconstrictor | Vasoconstricteur | 36459 (3 s) |
| Venomspill | Effusion toxique | 37451, 36452 (5 s), 36453, 36454 (4 s) |
| Pod Burst | Gousse explosive | 38518, 38519 (cercles de rayon 6) ; nom non repris |
| Poison Heart | Décharge toxique | 36460 (cercle au sol de rayon 2), 37921 (cercle de rayon 5 sur un joueur, 8 s) |
| Writhing Riot | Anarchie du mal | 36463 (9 s) |
| Right Sweep, Left Sweep, Rear Sweep | Balayage droit, gauche, arrière | 36469 à 36471 (cônes de rayon 25 ; 210°, 210° et 90° d'après BossMod et CGW) ; noms non repris |
| Collective Agony | Agonie collective | 36473 (rectangle, longueur 50, largeur 8, 5,5 s) |
| Convulsive Crush | Rouste | 36518 (une cible, 5 s) |
| Electrowave | Électrovague | 36371 (rayon 72, 5 s) |
| Bionic Thrash | Bras bionique | 36368, 36369 (7 s), 36370 (cône de rayon 30 ; 90°) |
| Initialize Androids | Unités de soutien | 36363 (4 s) |
| Synchroshot | Fusillade | 36372, 36373 (rectangle, longueur 40, largeur 4, 5 s) ; nom non repris |
| Initialize Turrets | Tourelles | 36364, 36365 |
| Laser Lash | Pistolet laser | 36366 (rectangle, longueur 40, largeur 10, 5 s) ; nom non repris |
| Surge | Surtension | 36367 (40 sur 40, 8 s) |
| Electray | Électrorayon | 38320 (cercle de rayon 5 sur un joueur, 8 s) |
| Psychic Wave | Psychovague | 36436 (rayon 80, 5 s) |
| Overwhelming Charge | Réplétion | 39233 (cône de 180°, rayon 26, 5 s) |
| Psychokinesis | Psychokinésie | 36427, 36428 (rectangle, longueur 70, largeur 13, 10 s), 38929 (8 s) |
| Extrasensory Field | Psychochamp | 36432 (7 s) ; cases 36433 (20 sur 15), 36434 (15 sur 20) |
| Voltaic Slash | Taillade voltaïque | 36437 (une cible, 5 s) |
| Psychokinetic Charge | Psychochamp réplétif | 39055 (7 s), 39072 (cône de 180°, 9,8 s) |
| Electrolance | Électrolance | 36429 (cercle de rayon 22, 6 s) |
| Rush | Ruée | 38953, 38954 (largeur 10) ; nom non repris |
| Electrolance Assimilation | Assimilation d'électrolance | 36431 (rectangle, longueur 33, largeur 10) ; nom non repris |
| Whorl of the Mind | Psychovolute | 36438 (cercle de rayon 5 sur un joueur, 5 s) |
| Incendiary Circle | Cercle de napalm | 38328 (anneau, rayon extérieur 12, 4 s ; rayon intérieur 3 d'après BossMod) |
| Hard Stomp | Piétinement brutal | 39149 (cercle de rayon 24, 6 s) |
| Diffractive Laser | Laser diffractif | 38330 (cône, longueur 18, 2,5 s) ; nom non repris |
| Repose | Sérénité | 16560 (2,5 s) |
| Arm's Length, Surecast | Portée de bras, Stoïcisme | 7548 (tanks, corps à corps, tireurs), 7559 (soigneurs, mages) |

Cartes `[O]` (XIVAPI Map 905 à 909), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères des salles de boss, en % : `x6d2/03` (49.9, 49.9) ; `x6d2/04` (38.5, 49.9) ; `x6d2/05` (56.8, 39.1).

## donjon-99-normal

Mission 825 : niveau 99 (synchronisé à 100), niveau d'objet moyen 650 ou plus, 1 à 4 joueurs, 90 minutes `[O]` (XIVAPI). Une seule version `[O]`.

- Plafond : niveau d'objet synchronisé à 680 `[O]` (`ItemLevelSync`).
- Donjon demandé par l'épopée, ouvert pendant une quête d'épopée de niveau 99 `[V]` (CGW, Thonky, Gamer Escape, Icy Veins, Game8).
- Renforts (*Duty Support*) et Adjuration (*Trust*) `[O]` (DawnContent 29 pointe sur la mission ; les notes 7.58 le citent pour l'Adjuration ; Renforts : CGW, GoGoGamer). Mode exploration `[O]` (`AllowExplorerMode`).
- Depuis 7.4, en Renforts ou en Adjuration, un joueur mis K.O. par un boss reçoit à l'essai suivant « Volonté inébranlable », un degré par K.O. (5 au plus), chaque degré évitant un K.O. `[O]`.
- Depuis 7.58, les personnages de l'Adjuration y gagnent plus d'expérience `[O]`.
- Mission aléatoire « gain de niveaux » `[R]` (CGW).
- Accessoires de niveau d'objet 678 `[O]` (Base de données d'Éorzéa).
- Trois boss `[O]` (objectifs du jeu). Aucune note officielle ne signale de changement de ces combats, ce qui n'est pas une confirmation.

Parcours :

- Trois parties, cinq cartes : 01 et 02 (première partie), 03 (premier boss), 04 (deuxième partie et deuxième boss), 05 (troisième partie et dernier boss) `[O]` pour les cartes, `[R]` pour l'ordre (nowff14). Départ de la deuxième partie au nord-ouest de la carte 04, dans la salle isolée `[R]` (carte annotée de nowff14). Le tracé est posé à l'œil ; la carte laisse un blanc entre la dernière salle de l'est et la galerie courbe, que nowff14 relie par une flèche.
- Ascenseur à faire partir depuis un panneau de commande, première partie `[V]` (nowff14, Icy Veins). Ennemis de la première partie : coups forts sur le tank, un groupe à la fois conseillé `[R]` (Icy Veins).
- Mur camouflé à traverser dans la deuxième partie `[R]` (nowff14 ; une réplique relevée par CGW va dans ce sens). Aucune source ne le place sur la carte : la fiche ne dit pas où.
- Aérostat : anneau autour de lui `[V]` (Gamer Escape, ff14jikoman ; forme dans les données). « Mettez-vous sur lui » en est la conséquence (trou de 3 unités de rayon). Tourelles : cône vers le joueur qui a l'attention de l'ennemi `[R]` (Gamer Escape ; forme dans les données).
- Lignes et cercles sur un joueur au hasard, dans les trois parties, et cercles autour de certains ennemis `[R]` (Gamer Escape).
- Tortue de la dernière salle : très grand cercle `[V]` (CGW, Gamer Escape, Icy Veins, nowff14, ff14jikoman). Ne s'étourdit pas `[R]` (CGW), s'endort `[V]` (CGW, Game8 japonais, ff14jikoman), avec Sérénité pendant l'attaque, trois fois au plus `[V]` (Game8 japonais, ff14jikoman).

Salles `[V]` : repères de la carte, et centres donnés par BossMod (−88, −180 ; −172, −142 ; 190, 0), qui tombent sur les mêmes points (à 0,4 % près pour la dernière, où le centre de BossMod est retenu : il est au milieu de la salle dessinée).

- Premier boss : carré de 35 unités.
- Deuxième : carré de 50 unités, 40 une fois le bord dangereux.
- Troisième : rectangle de 30 × 39 unités une fois le bord dangereux.

Commun : rater une mécanique laisse Vulnérabilité augmentée une minute, cumulable `[R]` (CGW).

Premier boss :

- Cri strident : dégâts de groupe `[V]`.
- Vasoconstricteur : deux boules de poison devant le boss `[V]` (CGW, Gamer Escape, Icy Veins, nowff14) ; y entrer empoisonne `[V]` (CGW, nowff14).
- Effusion toxique : bras levé, cercles de ce côté `[V]` (les sept guides), débordant un peu sur l'autre moitié `[V]` (CGW, Gamer Escape), quatre fois `[V]` (Gamer Escape, nowff14, ff14jikoman). Deux fois de chaque côté `[R]` (Gamer Escape ; CGW dit seulement que la dernière est souvent du même côté que la précédente ; nowff14 : au hasard) : la fiche l'attribue à « un guide ». Revenir au milieu entre deux `[R]` (CGW).
- Anarchie du mal : trois zones montrées, puis frappées dans le même ordre `[V]` (CGW, Thonky, Icy Veins, Game8, nowff14, ff14jikoman). Ordre variable `[V]` (Icy Veins, nowff14) ; Gamer Escape dit qu'il commence toujours par un côté `[?]`, non repris. Se placer hors de la première, puis entrer là où elle a frappé, à l'abri des deux autres `[V]` (nowff14, ff14jikoman, Game8). Le conseil pour le cas où la zone arrière vient en premier est déduit des angles.
- Deuxième série : Décharge toxique, un cercle par joueur `[V]` (CGW, Thonky, Gamer Escape, Game8, nowff14, ff14jikoman), entre la troisième et la quatrième frappe (Gamer Escape) ou après la quatrième (nowff14, ff14jikoman) : la fiche dit « vers la fin de la série ».
- Agonie collective : ligne à partager `[V]`, après la deuxième série `[V]` (Gamer Escape, ff14jikoman, Game8 japonais). Rouste : gros coup sur le tank `[V]` (CGW, Thonky, Icy Veins, Gamer Escape, nowff14, ff14jikoman).

Deuxième boss :

- Électrovague : dégâts de groupe `[V]` ; bord dangereux `[V]` (CGW, Thonky, nowff14), qui paralyse `[R]` (CGW ; non repris).
- Bras bionique : deux quarts opposés, sous les bras `[V]` (CGW, Thonky, Gamer Escape, Game8, nowff14) ; zone affichée tard `[R]` (CGW).
- Unités de soutien : robots au nord, se placer devant les flous `[V]` (les sept guides) ; dix, dont cinq vrais la première fois `[V]` (Gamer Escape, schéma de nowff14). Ils rejoignent ensuite le combat `[V]`.
- Tourelles : quatre d'un côté, deux floues, puis quatre en face `[V]` (CGW, Gamer Escape, Thonky, nowff14). D'abord à l'ouest `[V]` (CGW, ff14jikoman ; nowff14 écrit « à l'ouest ou à l'est ») : la fiche ne le dit que du schéma. Les rangées sûres changent entre les deux côtés `[R]` (BossMod : les vraies tourelles de l'est sont dans les rangées des fausses de l'ouest).
- Surtension : poussée depuis la ligne du milieu, arrêtée par une vraie tourelle `[V]` (CGW, Thonky, Gamer Escape, Icy Veins, Game8 japonais, nowff14, ff14jikoman). Game8 anglais dit l'inverse (une tourelle floue) : contredit par les sept autres, dont sa propre version japonaise, non repris. Un cercle par joueur `[V]`. 30 unités `[R]` (BossMod). Empêchée par les actions prévues pour cela `[R]` (Gamer Escape).
  « Chacun la sienne » est déduit des données : quatre vraies tourelles, quatre joueurs. Gamer Escape et nowff14 disent de s'écarter après la poussée.
- Deuxième série : deux robots flous seulement, avec Bras bionique `[V]` (CGW, Gamer Escape, nowff14, ff14jikoman ; Game8 pour la combinaison). Reprise des tourelles et de la poussée, en boucle `[V]` (Gamer Escape, ff14jikoman).
- Aucun guide ne signale de gros coup sur le tank dans ce combat : la fiche n'en dit rien.

Dernier boss :

- Psychovague : dégâts de groupe `[V]` ; bord dangereux `[V]` (CGW, Thonky, nowff14).
- Réplétion : la moitié de la salle devant le boss `[V]` (les sept guides), au nord ou au sud `[V]` (nowff14, GoGoGamer) ; zone affichée tard `[R]` (CGW).
- Psychokinésie, cages : une à l'ouest, une à l'est, trois rangées, une seule sûre `[V]` (CGW, Gamer Escape, nowff14, ff14jikoman, Game8). Trois ennemis en sortent `[V]` (CGW, Gamer Escape, image de nowff14).
- Psychochamp : quatre cases, éviter celles qui poussent vers le bord `[V]` (CGW, Thonky, Gamer Escape, nowff14) ; environ une case `[V]` (CGW, Gamer Escape, nowff14) ; partir vers le nord ou le sud `[R]` (nowff14 ; formes dans les données). « Sans vous coller à la ligne du milieu » : 20 unités de poussée pour une demi-salle de 19,5 `[R]` (BossMod). Empêchée par les actions prévues pour cela `[R]` (CGW).
- Taillade voltaïque : gros coup sur le tank `[V]`.
- Psychochamp réplétif : se faire pousser de devant le boss vers son dos `[V]` (CGW, Thonky, Gamer Escape, Game8, nowff14, ff14jikoman). Ne pas bloquer la poussée : déduit.
- Électrolance : très grand cercle au bout de la salle `[V]` ; au sud `[V]` (nowff14, GoGoGamer).
- Retour de la lance : zigzag jusqu'au nord, diagonale vers le départ, puis passage par le milieu `[V]` (Gamer Escape, schéma de nowff14 ; CGW et Thonky pour les lignes qui s'effacent et la moitié frappée à la fin). Passages plus larges que les lignes `[V]` (Gamer Escape, nowff14 ; largeur 10 dans les données). Places sûres au nord, contre le bord est ou ouest `[R]` (nowff14) ; « du côté le plus large » `[R]` (ff14jikoman). Dernier passage retardé `[R]` (nowff14). Sur le schéma, la fin du dernier passage au nord est estimée : elle sort du dessin de nowff14.
- Ensuite : cages puis cercles, Psychochamp réplétif puis cercles `[V]` (CGW, Gamer Escape, nowff14, ff14jikoman).

Limites :

- Les schémas sont indicatifs `[?]` : tailles issues des données, places relevées sur les schémas de nowff14. Le schéma du poison remplace une dizaine de cercles par une bande un peu plus large que la moitié de la salle. La place des joueurs ne vient d'aucune source, sauf devant les robots flous, les tourelles, la case de départ et le creux du zigzag.
- Les conseils « soignez », « réduisez les dégâts » ne font qu'expliquer ce que les guides disent des dégâts.
