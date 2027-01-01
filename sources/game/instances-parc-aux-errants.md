# Sources — fiche d'instance : Le Parc-aux-Errants

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
La description de la mission, le journal et les dialogues de la quête, et la zone d'entrée du donjon racontent l'histoire : lus, non repris (`SPOILER`).

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/cd523999c2e/ | 2027-01-01 | « Version : mise à jour 7.58 » | Noms et ordre des boss, récompenses |
| Lodestone FR — notes 7.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/6d522ecb4153f567f7d5f7a80891d8be0e407b0c/ | 2027-01-01 | 7.1 | Mission aléatoire « expert » |
| Lodestone FR — notes 7.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/368fe4ca93995b762cc2d654536c86c20f5e3a36/ | 2027-01-01 | 7.2 | Synchronisation à 730 ; création de « donjons supérieurs » |
| Lodestone FR — notes 7.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/08da97d52cca7f154f6fd1238a8744f9586bff0d/ | 2027-01-01 | 7.5 | Niveau d'objet de « donjons supérieurs » |
| Lodestone FR — toutes les notes de 7.0 à 7.58 | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 7.0 à 7.58 | Cherchées pour le nom du donjon, de la quête et des boss : aucun changement des combats (7.15 n'ajoute que des meubles) |
| CGW — The Strayborough Deadwalk | https://ffxiv.consolegameswiki.com/wiki/The_Strayborough_Deadwalk (texte brut, `action=raw`) | 2027-01-01 | 7.0 et suites | Attaques des trois boss, ennemis, schéma des tasses |
| CGW — Something Stray in the Neighborhood | https://ffxiv.consolegameswiki.com/wiki/Something_Stray_in_the_Neighborhood | 2027-01-01 | 7.0 | Quête et condition |
| Gamer Escape — Dawntrail Guide: The Strayborough Deadwalk | https://gamerescape.com/2024/07/18/ffxiv-dawntrail-guide-the-strayborough-deadwalk/ | 2027-01-01 | 7.0 (18 juillet 2024) | Le plus détaillé : ennemis du chemin, ordre des attaques |
| Icy Veins — The Strayborough Deadwalk Dungeon Guide | https://www.icy-veins.com/ffxiv/the-strayborough-deadwalk-full-dungeon-guide | 2027-01-01 | 7.0 (page datée du 13 novembre 2024, journal arrêté au 3 juillet 2024) | Attaques, ennemis du chemin |
| TheGamer | https://www.thegamer.com/final-fantasy-14-xiv-dawntrail-strayborough-deadwalk-dungeon-guide-walkthrough/ | 2027-01-01 | 7.0 (11 juillet 2024) | Attaques des trois boss |
| Hardcore Gamer | https://hardcoregamer.com/strayborough-deadwalk-ffxiv-dawntrail/ | 2027-01-01 | 7.0 (4 août 2024) | Attaques des trois boss |
| FFXIV Eorzea Times (français) | https://www.ffxiv-eorzea.com/guides-instances/guide-donjon-le-parc-aux-errants/2024/12/20/ | 2027-01-01 | 7.1 (20 décembre 2024) | Attaques des trois boss, noms français |
| Nawiel (français) | https://nawiel.live/le-parc-aux-errants-quick-guide/ | 2027-01-01 | 7.0 (6 juillet 2024) | Attaques, repères pour les tasses |
| nowff14 (japonais) | https://nowff14.blogspot.com/2024/08/FF14-The-Strayborough.html | 2027-01-01 | 7.0 (24 août 2024) | Cartes annotées, schémas vus du dessus |
| Game8 (japonais) | https://game8.jp/ff14/622242 | 2027-01-01 | mis à jour le 12 mars 2026 | Attaques, grande roue, dernières poupées |
| GAMEONLIFE (japonais) | https://gemajolife.net/ff14/ff14kouryaku/17887 | 2027-01-01 | 7.0 (10 juillet 2024) | Attaques ; pas de PNJ alliés |
| Billet de Zattou Inugami, Lodestone (japonais) | https://na.finalfantasyxiv.com/lodestone/character/36478083/blog/5423600 | 2027-01-01 | 7.0 | Mouvement des tasses |
| Eorzean Tavern | https://eorzeantavern.com/the-strayborough-deadwalk/ | 2027-01-01 | — | Reprend CGW presque mot pour mot : ne compte pas comme recoupement |
| BossMod Reborn — `D08StrayboroughDeadwalk` (3 fichiers) | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Dawntrail/Dungeon/D08StrayboroughDeadwalk | 2027-01-01 | branche `main` | Code d'un outil tiers, lu pour ses seules mesures : salles, bord dangereux, place des tasses et des dalles |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, InstanceContentTextData, DawnContent, Map, MapMarker, PlaceName, Quest, Action, Status, BNpcName, LogMessage (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | version de données a6763f1ad063eb10 | Noms officiels, objectifs, Renforts, formes des attaques, messages |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/x6d5/01 , `/02` | 2027-01-01 | même version | Les deux cartes, 2048 × 2048 |

## errants-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| The Strayborough Deadwalk | Le Parc-aux-Errants | ContentFinderCondition 981 |
| Something Stray in the Neighborhood | Le parc des cauchemars | Quest 70550 |
| Dawntrail | Le sentier de l'aurore | Quest 70495 (quête préalable) |
| Nostalgia | Nostalgia | ENpcResident 1051440 |
| Arrive at Friendship Round | Atteindre le Cercle de l'Amitié | InstanceContentTextData 38300 (objectif 1) |
| Defeat His Royal Headness Leonogg I | Vaincre Sa Cabochesté Boubouille Ier | InstanceContentTextData 38301 (objectif 2) |
| Arrive at the Party Plaza | Atteindre la place de la Festivité | InstanceContentTextData 38302 (objectif 3) |
| Defeat Jack-in-the-Pot | Vaincre le diablothé | InstanceContentTextData 38303 (objectif 4) |
| Arrive at the Restive Hall | Atteindre la chambre des Sans-repos | InstanceContentTextData 38304 (objectif 5) |
| Defeat Träumerei | Vaincre Träumerei | InstanceContentTextData 38305 (objectif 6) |
| His Royal Headness Leonogg I | Sa Cabochesté Boubouille Ier | BNpcName 13073 |
| Jack-in-the-Pot | diablothé | BNpcName 12760 |
| Träumerei | Träumerei | BNpcName 12763 |
| stray memory | souvenir errant | BNpcName 13285 à 13288 |
| stray doll | poupée errante | BNpcName 13301 |
| Malicious Mist | Brume malfaisante | Action 36529 (rayon 50, 5 s) et 37168 (rayon 60, 5 s) |
| Falling Nightmare | Chute cauchemardesque | Action 36532 (cercle de rayon 2, 2 s) |
| Team Spirit | Esprit d'équipe | Action 36527 |
| Spirited Charge | Ordre d'attaque | Action 36598 |
| Evil Scheme | Plan machiavélique | Action 39682 à 39684 (cercle de rayon 4, 6 s, dessin à flèche) |
| Looming Nightmare | Terrain cauchemardesque | Action 39685 à 39687 (cercle de rayon 4) |
| Scream | Cri | Action 36530, 36531 (cône de 60°, rayon 20, 5 s) |
| Troubling Teacups | Tasses d'ectoplasme | Action 36716 |
| Tea Awhirl | Tasses tournantes | Action 36717 |
| Tricksome Treat | Diable en tasse | Action 36720 (cercle de rayon 19, 3 s) |
| Toiling Teapots | Théières meurtrières | Action 36722 |
| Last Drop | Dernière goutte | Action 36726 (une cible, 5 s) |
| Sordid Steam | Plan machiavélique | Action 36725 (rayon 40, 5 s) |
| Bitter Regret | Souvenirs amers | Action 37139 (rectangle de largeur 16) et 37147 (largeur 12) |
| Bitter Regret | Pensées négatives | Action 37137, 37340 (largeur 4 : le tir des rangées de fantômes) |
| Poltergeist | Esprit frappeur | Action 37132 ; chute des caisses, 37133, nommée Impact dans les deux langues (largeur 4) |
| Memorial March | Parade mémoriale | Action 37136, 37065, 37066 |
| Ill Intent, Malicious Mist | Paire fatale | Action 39607, 37138 (le coup du fantôme relié, 10 s) |
| Ghostduster | Purgation de spectre | Action 37145, 37146 (cercle de rayon 8, 8 s) |
| Fleshbuster | Hachoir à chair | Action 37148 (rayon 60, 8 s) |
| Ghostcrusher | Lourde réminiscence | Action 37142, 37143 (rectangle de largeur 8) |
| Grim Remembrance | Pensées noires | Action 39308 (cône de 120°, rayon 40, 5 s) |
| Trick and Treat | Une friandise et une farce | Action 38806 (cercle de rayon 5, 3 s) |
| Slapstick | Férule | Action 39504 (rayon 40) |
| Terrifying Glance | Yeux terrifiants | Action 39503 (cône de 120°, rayon 40, 4 s) |
| Benoggined | Bonne bouille | Status 3948 : actions bloquées, déplacement ralenti |
| Ghostly Guise | Ectoplasme | Status 3949 : on traverse les obstacles, certaines attaques sont fatales |
| (annonce de Ghostduster) | « Träumerei s'apprête à lancer une attaque anti-ectoplasme... » | LogMessage 10579 |
| (annonce de Fleshbuster) | « Träumerei s'apprête à découper de la chair bien palpable... » | LogMessage 10596 |

Écart entre le français et l'anglais `[O]` : « Plan machiavélique » traduit deux attaques sans rapport, *Evil Scheme* (premier boss) et *Sordid Steam* (deuxième boss). La fiche le signale.

Choix de masquage : le titre, la quête, le PNJ, Solution Neuf et les trois boss ne dévoilent rien ; le jeu n'en masque aucun dans les objectifs. Rien n'est masqué. Ne sont pas repris : la description de la mission, le nom de la zone d'entrée et les personnages rencontrés pendant la quête `SPOILER`.

Cartes `[O]` (XIVAPI Map 917 et 930), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères (MapMarker 32 et 33), en % de l'image :

- `x6d5/01` : Porche de la Joie (50.0, 80.6), Avenue du Parc (50.0, 64.7), Promenade des Guillerets (50.0, 36.6) ; avec une icône (60442), Cercle de l'Amitié (50.0, 50.0) et Place de la Festivité (51.7, 18.8).
- `x6d5/02` : Manoir sans fin (53.7, 57.4) ; avec une icône, Chambre des Sans-repos (54.7, 42.0).

## errants-normal

Le Parc-aux-Errants, mission 981 : niveau 100, niveau d'objet moyen 670 ou plus, 4 joueurs, limite de 90 minutes `[O]` (XIVAPI).

- Une seule mission porte ce nom `[O]`. Donjon sorti avec la 7.0 `[R]` (CGW, Gamer Escape).
- Synchronisation du niveau d'objet à 730, ajoutée par la mise à jour 7.2 `[O]` (notes 7.2 ; `ItemLevelSync`).
- Donjon facultatif. Quête « Le parc des cauchemars » (Quest 70550), niveau 100, donnée par Nostalgia, Solution Neuf X:18.5 Y:18.2 `[O]` ; elle ouvre le donjon `[V]` (CGW, Gamer Escape, Nawiel, Game8).
- Condition : avoir fini « Le sentier de l'aurore » (*Dawntrail*), la dernière quête de l'épopée de la 7.0 `[V]` (XIVAPI, `PreviousQuest` ; CGW, Nawiel, TheGamer).
- Ni Renforts ni Adjuration `[O]` : la mission 981 n'est pas parmi les 77 lignes de la feuille DawnContent. GAMEONLIFE le dit aussi.
- Missions aléatoires `[O]` : « expert » jusqu'à la 7.1 comprise, retiré par la 7.2, qui crée « donjons supérieurs » avec ce donjon. Celle-ci ne s'ouvre qu'une fois toutes ses missions terminées (notes 7.2) et demande un niveau d'objet moyen de 720 depuis la 7.5.
- Récompenses : accessoires d'antan (*Epochal*) de niveau d'objet 690 `[O]` (Base de données d'Éorzéa).
- Trois boss, dans l'ordre : Sa Cabochesté Boubouille Ier, diablothé, Träumerei `[O]` (objectifs, Base de données d'Éorzéa).

Parcours :

- Un seul chemin, du sud au nord, sur deux cartes `[O]` (cartes, repères, ordre des objectifs). Départ au bout du sud et salles des deux premiers boss : carte annotée de nowff14 `[R]`, conforme aux repères `[O]`. Passage à la seconde carte par des ballons `[R]` (nowff14), non repris.
- Avant le premier boss : Pensées noires du grand souvenir errant, immense cône vers un joueur au hasard `[V]` (CGW, Gamer Escape ; données). CGW conseille de l'étourdir `[R]` : non repris.
- Après le premier boss : cercles au sol posés par des fantômes au bord du chemin `[R]` (Gamer Escape ; données : Action 38806).
- Grande roue qui s'effondre, grand cercle au sol : un peu avant le deuxième boss `[V]` (nowff14, Game8, CGW, Gamer Escape). Dégâts modérés `[R]` (CGW).
- Juste avant le dernier boss : deux grandes poupées errantes frappent tout le groupe en boucle avec Férule `[V]` (CGW, Gamer Escape, Icy Veins, nowff14, Game8). En abattre une vite `[R]` (Game8). Yeux terrifiants : cône et regard `[V]` (Gamer Escape, Icy Veins, nowff14) ; se retourner si l'on est dedans `[R]` (Gamer Escape) ; inutile hors du cône `[R]` (nowff14).
- Icy Veins conseille d'enchaîner les groupes jusqu'au mur : non repris, le public du site joue tranquillement.

Salles : centres et tailles mesurés dans le code de BossMod, convertis sur la carte, et conformes au dessin et aux repères `[V]`.

- Premier boss : ronde, centre 50.0, 50.0, rayon 19,5 unités, 14 une fois le bord dangereux.
- Deuxième boss : ronde, centre 51.66, 18.75, rayon 19,5 unités.
- Dernier boss : carrée, centre 54.69, 41.9 (deuxième carte), demi-côté 19,5 unités ; quatre dalles de rayon 3, à 10,5 unités du centre dans chaque sens.

Commun aux trois combats : rater une mécanique laisse Vulnérabilité augmentée une minute, cumulable `[R]` (CGW) : non repris dans la fiche, pour l'alléger.

Sa Cabochesté Boubouille Ier :

- Brume malfaisante : dégâts sur tous ; bord dangereux dès la première `[V]` (CGW, TheGamer, nowff14).
- Chute cauchemardesque : une tête au-dessus de chaque joueur, cercle dessiné tard ; touché, on ne peut plus agir pendant dix secondes et on marche lentement `[V]` (tous ; Nawiel dit huit secondes). Plus tard, à divers endroits `[V]` (CGW, Gamer Escape, nowff14), en deux vagues `[V]` (Gamer Escape, nowff14).
- Esprit d'équipe et Ordre d'attaque : des bonshommes visent un joueur, traversent tout droit, puis retraversent ; attrapé, on est immobilisé puis coiffé d'une tête `[V]` (CGW, Gamer Escape, nowff14). Ils visent le plus éloigné puis le plus proche `[R]` (CGW ; nowff14 le suppose pour le premier passage) : non repris. L'image est un peu en avance sur la zone réelle `[R]` (Icy Veins) : la fiche dit « avec une bonne marge ».
- Plan machiavélique : quatre cercles partent du centre, puis quatre autres entre eux `[V]` (CGW, Gamer Escape, Hardcore Gamer, TheGamer, Eorzea Times, Nawiel, nowff14). X puis + `[R]` (nowff14). Se tenir entre deux flèches puis prendre la place libérée `[V]` (CGW, Gamer Escape, Hardcore Gamer, TheGamer).
- Terrain cauchemardesque : deux joueurs poursuivis, cinq explosions `[V]` (CGW, Gamer Escape, nowff14) ; quatre selon GAMEONLIFE et Eorzea Times. Courir autour de la salle `[V]` (Nawiel, Hardcore Gamer, nowff14).
- Cri : trois paires de cônes opposés ; attendre dans la dernière, puis entrer dans la première `[V]` (Gamer Escape, Icy Veins, nowff14, Hardcore Gamer). Plus d'allers-retours cette fois `[V]` (Gamer Escape : cinq ; nowff14), puis Terrain cauchemardesque `[V]` (CGW, Gamer Escape, nowff14).

Diablothé :

- Tasses, première fois : quatre tasses, une hantée, explosion dans un très grand cercle `[V]` (tous). Rester là où elle était au départ `[V]` (schéma de CGW, Nawiel, nowff14 ; positions de BossMod). Les tasses ne blessent pas en tournant `[R]` (Gamer Escape).
- Deuxième fois : huit tasses, deux hantées, opposées ou voisines ; en suivre une suffit `[V]` (CGW, Gamer Escape, Nawiel). Les opposées restent opposées, les voisines voisines `[V]` (Gamer Escape, Nawiel, CGW). Les repères tout faits (un huitième de tour dans le sens horaire) ne sont pas repris : trop à retenir.
- Troisième fois et suivantes : une tasse hantée au bord et l'autre près du centre possible `[V]` (Gamer Escape, Nawiel, GAMEONLIFE, Zattou Inugami, schéma de CGW). Le texte de CGW parle de tasses opposées seulement : écart avec son propre schéma. Pour ce cas, les repères de Nawiel, du schéma de CGW et les positions de BossMod ne concordent pas `[?]` : la fiche n'en donne aucun.
- Perdu : tout au bord, près d'une seule tasse, pour éviter le double coup `[V]` (nowff14, Hardcore Gamer). Suivre un autre joueur `[R]` (nowff14).
- Théières meurtrières : treize tasses, trois vagues (cinq, quatre, quatre), flaques qui grandissent et font saigner ; attendre près des dernières tasses, reconnaissables quand la deuxième vague se remplit (Gamer Escape), puis prendre la place des premières flaques `[V]` (CGW, Gamer Escape, Icy Veins, Game8). Dernière goutte pendant ce temps `[V]` (CGW, TheGamer, Gamer Escape).
- Dernière goutte : gros coup sur le tank `[V]` (tous sauf Game8) ; Plan machiavélique (*Sordid Steam*) : dégâts sur tous `[V]` (CGW, Gamer Escape, TheGamer, Hardcore Gamer, Eorzea Times, Nawiel, GAMEONLIFE).

Träumerei :

- Souvenirs amers : un cercle, rayon au milieu ; deux cercles, rayons sur les côtés `[V]` (tous). Milieu puis côtés, ensuite variable `[V]` (Gamer Escape, nowff14). Limites tracées au sol `[R]` (Gamer Escape).
- Esprit frappeur et premier lien : caisses en croix, dalles, forme de fantôme, traverser et étirer le lien jusqu'au violet `[V]` (CGW, Gamer Escape, nowff14, TheGamer). Repasser sur une dalle rend la forme physique `[V]` (Gamer Escape, nowff14).
- Purgation de spectre et Hachoir à chair : mort immédiate dans la mauvaise forme `[V]` (tous). Vivant, les cercles de Purgation ne font rien `[V]` (Gamer Escape, Eorzea Times, Hardcore Gamer) ; Nawiel conseille pourtant de se disperser.
- Brume malfaisante : dégâts sur tous et saignement `[V]` (CGW, Gamer Escape, Icy Veins, TheGamer, Eorzea Times, Nawiel, nowff14), 10 s (Eorzea Times) ou 12 s (nowff14).
- Parade mémoriale en rangées : cinq fantômes puis cinq, tirs dans l'ordre d'arrivée, puis Souvenirs amers `[V]` (Gamer Escape, CGW, Nawiel, nowff14). Attendre près de la limite `[R]` (Gamer Escape).
- Caisses et moitié de salle : étirer le lien dans la moitié libre `[V]` (CGW, Gamer Escape, Nawiel, nowff14, TheGamer).
- Lourde réminiscence : rayon à partager `[V]` (tous sauf Game8), avec les caisses encore là `[V]` (nowff14, Gamer Escape, Hardcore Gamer) ; sans danger particulier pour un fantôme `[V]` (Gamer Escape, nowff14). Hardcore Gamer dit qu'un tank peut le prendre seul `[R]` : non repris.
- Dernier mélange : lien et Souvenirs amers ensemble `[V]` (CGW, Gamer Escape, nowff14, Hardcore Gamer). Les caisses sont celles d'avant et disparaissent ensuite `[R]` (nowff14).

Consignes par rôle : les guides distinguent peu les rôles. « Soignez », « protégez-vous » et « continuez d'attaquer » ne font qu'expliquer ce qu'ils disent des dégâts.

Limites :

- Les schémas sont indicatifs `[?]` : la taille des zones et des salles suit les données et les mesures, mais la place des bonshommes, des joueurs visés, des cônes, des tasses de chaque vague, le côté balayé et les premiers couloirs touchés sont des exemples.
- L'ordre complet des attaques vient de Gamer Escape, de CGW et de nowff14, à peu près d'accord ; la fiche n'en donne que les grandes lignes.
