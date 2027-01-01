# Sources — fiche d'instance : Le Mésoterminal

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le donjon date du patch 7.3 (août 2025). Le 7.4 lui a donné un plafond d'équipement ; le 7.5 l'a passé de la mission aléatoire « expert » à « donjons supérieurs ». Les autres notes officielles, de 7.31 à 7.58, ne le citent pas `[O]`.
**SPOILER** : la section « mesoterminal-noms » contient des noms qui dévoilent l'histoire de Dawntrail. Ce fichier ne raconte ni l'intrigue ni les scènes. La description de la mission, l'introduction des guides, les dialogues du Console Games Wiki, le journal de la quête et les répliques d'InstanceContentTextData racontent l'histoire : lus, non repris.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 7.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/38e630fc438d4d506464fc8b043e22b06a7dc839/ | 2027-01-01 | 7.3 | Officiel : ajout, Renforts, Adjuration, mode exploration, niveau d'objet. Titre en clair, conditions d'accès masquées (« ??? ») |
| Lodestone FR — notes de la mise à jour 7.4 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4432a2b957590a2292334c1e1e8f84954a90b25f/ | 2027-01-01 | 7.4 | Officiel : synchronisation du niveau d'objet à 760 |
| Lodestone FR — notes de la mise à jour 7.5 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/08da97d52cca7f154f6fd1238a8744f9586bff0d/ | 2027-01-01 | 7.5 | Officiel : sortie de « expert », « donjons supérieurs » passe de 705 à 720 |
| Lodestone FR — notes 7.31, 7.35, 7.38, 7.41, 7.45, 7.51, 7.55 à 7.58 | liées depuis https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2027-01-01 | 7.31 à 7.58 | Cherchées pour « Mésoterminal » : aucune mention |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/abbf8a4eef4/ | 2027-01-01 | « Version : mise à jour 7.58 » | Boss, récompenses (niveau d'objet 735) |
| CGW — The Meso Terminal | https://ffxiv.consolegameswiki.com/wiki/The_Meso_Terminal (texte brut, `action=raw`) | 2027-01-01 | page révisée le 2026-12-13 | Objectifs, attaques des trois boss |
| CGW — la quête de déblocage | https://ffxiv.consolegameswiki.com/wiki/A_Terminal_Invitation | 2027-01-01 | 7.3 | « unlocks = dg The Meso Terminal » |
| Thonky — The Meso Terminal, Dungeon Guide | https://www.thonky.com/final-fantasy-xiv/duties/the-meso-terminal | 2027-01-01 | non daté | Attaques des trois boss |
| Icy Veins — The Meso Terminal Dungeon Guide | https://www.icy-veins.com/ffxiv/the-meso-terminal-full-dungeon-guide | 2027-01-01 | 7.3, mis à jour le 6 août 2025 | Attaques, ennemis du chemin |
| Gamer Escape — FFXIV Dawntrail Guide: The Meso Terminal | https://gamerescape.com/2025/08/09/ffxiv-dawntrail-guide-the-meso-terminal/ | 2027-01-01 | 7.3, 9 août 2025 | Le plus détaillé : ordre des attaques, ennemis du chemin |
| Game8 — メインターミナルの攻略 | https://game8.jp/ff14/699861 | 2027-01-01 | 7.3, mis à jour le 11 décembre 2026 | En japonais : trois boss, place des duels |
| BossMod Reborn — module D11MesoTerminal | https://github.com/FFXIV-CombatReborn/BossmodReborn/tree/main/BossMod/Modules/Dawntrail/Dungeon/D11MesoTerminal | 2027-01-01 | branche principale | Code d'un outil tiers, lu pour les seules mesures : poussées, tailles de salle et de cercle |
| MMOGah — Meso Terminal Mechanics & Strategy Guide | https://www.mmogah.com/news/ffxiv/ffxiv-73-dawntrail-the-meso-terminal-dungeon-mechanics-strategy-guide | 2027-01-01 | 7.3 | Résumé d'une vidéo, vendeur de services : ne compte pas comme recoupement |
| XIVAPI v2, feuilles ContentFinderCondition, InstanceContent, ContentTodo, InstanceContentTextData, DawnContent, Map, MapMarker, Quest, Action, Status, BNpcName (en, fr) | https://v2.xivapi.com/api/search , https://v2.xivapi.com/api/sheet/… | 2027-01-01 | version de données a6763f1ad063eb10 | Noms officiels, objectifs, tailles et durées des attaques, repères |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/x6d8/01 à `/04` | 2027-01-01 | même version | Les quatre cartes, 2048 × 2048 |

Vidéo liée par CGW non regardée. Indépendance : CGW, Thonky, Icy Veins, Gamer Escape et Game8 ont des textes rédigés séparément ; leur accord vaut recoupement.

## mesoterminal-noms

**SPOILER.** Noms officiels lus dans XIVAPI v2 `[O]`. « Non repris » : absent de la fiche et de la note, parce que le nom est un indice sur l'histoire.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Meso Terminal | Le Mésoterminal | ContentFinderCondition 1028 |
| A Terminal Invitation | Le jour de la promesse | Quest 70907 (PNJ : Y'shtola, La Mémoire vivante) ; non repris |
| Clear the lower circuits | Franchir l'étage inférieur | InstanceContentTextData 42603 (objectif 1) |
| Defeat the chirurgeon general | Vaincre la mémoire d'un chef de clinique | 42604 (objectif 2) |
| Clear the central circuits | Franchir l'étage intermédiaire | 42605 (objectif 3) |
| Defeat the hooded headsmen | Vaincre les mémoires de bourreaux | 42606 (objectif 4) |
| Clear the upper circuits | Franchir l'étage supérieur | 42607 (objectif 5) |
| Defeat the Immortal Remains | Vaincre Memoria populi | 42608 (objectif 6) |
| chirurgeon general | mémoire d'un chef de clinique | BNpcName 13970 ; masqué |
| hooded headsman | mémoire d'un bourreau | BNpcName 14239 ; masqué |
| bloody / ravenous / pale / pestilent headsman | mémoire du bourreau rouge / bleu / jaune / vert | BNpcName 14047 à 14050 ; non repris |
| Immortal Remains | Memoria populi | BNpcName 13974 ; masqué |
| preserved medic, prisoner, soldier | mémoire d'un médecin, d'un prisonnier, d'un soldat | BNpcName 14025 à 14035 ; non repris |
| hellmaker | four de torture | BNpcName 14052 |
| bygone aerostat | aérostat séculaire | BNpcName 13975 ; « appareils volants » dans la fiche |
| Triage Module | Place polyvalente inférieure | repère MapMarker 680 |
| Public Forum | Hall intermédiaire | repère MapMarker 681 |
| Non-volatile Memory | Chambre des souvenirs de haute importance | repères MapMarker 682 et 683 ; non repris |
| Medicine Field | Bain thérapeutique | Action 43798 (rayon 60, 5 s) |
| Sterile Sphere | Diffusion circulaire | Action 43805 (cercle de rayon 15, 5,5 s) et 43806 (rayon 8) |
| Pungent Aerosol | Solution explosive | Action 43807 (rayon 60, 5,5 s) |
| Biochemical Front | Pulvérisation avant | Action 43802 (rectangle, longueur 40, largeur 65, 5 s) |
| Sensory Deprivation | Anesthésie sensorielle | Action 43797 (rayon 60, 3 s) |
| Insensible | Troubles sensoriels | Status 4553 |
| Concentrated Dose | Injection concentrée | Action 43799 (une cible, 5 s) |
| Lawless Pursuit | Astreinte du condamné | Action 43577 (3 s) |
| Cell Block α, β, γ, δ | Astreinte du bourreau α, β, γ, δ | Status 4542 à 4545 ; non repris (mot du nom masqué) |
| Guard on Duty α, β, γ, δ | Astreinte du condamné α, β, γ, δ | Status 4546 à 4549 |
| Fugitive from Justice | Délivrance du condamné | Status 4550 |
| Shackles of Fate | Enchaînement du condamné | Action 43581 à 43583 |
| Head-splitting Roar | Cri de bourreau | Action 43578, 43579 (rayon 60) ; nom français non repris (mot du nom masqué) |
| Dismemberment | Lames coupe-jambes | Action 43587 (rectangle, longueur 16, largeur 4, 6 s) |
| Peal of Judgment | Lames électriques de châtiment | Action 43593, 43594 (longueur 2, largeur 4) |
| Chopping Block | Lune tranchante | Action 43595 (cercle de rayon 6, 3,5 s) |
| Execution Wheel | Éclipse tranchante | Action 43596 (anneau de rayon 9, 3,5 s) |
| Flaying Flail | Boulets de châtiment | Action 43592 (cercle de rayon 5, 5 s) |
| Will Breaker | Bombe pulvérisante | Action 44856 (7 s) |
| Relentless Torment | Volée de coups puissante | Action 43589 (5 s), 43590 |
| Death Penalty | Condamnation à mort | Action 43588 (5 s) |
| Doom | Glas | Status 4594 (ligne donnée par BossMod), retirable |
| Serial Torture | Châtiments multiples | Action 43597 (3 s) |
| Recollection | Remémoration | Action 43825 (rayon 60, 5 s) ; non repris |
| Memento | Reconstitution mémorielle | Action 43809 (4 s) ; non repris |
| Electray | Rayon électrique | Action 43810 (rectangle, longueur 45, largeur 8, 5 s) |
| Bombardment | Bombardement | Action 43811 (cercle de rayon 3), 43812 (rayon 14) |
| Keraunography | Fulguration funeste | Action 45176 (rectangle, longueur 60, largeur 20) |
| Turmoil | Commotion terrestre | Action 43816 (rectangle, longueur 40, largeur 20, sans incantation) |
| Impression | Impression terrestre | Action 43818 (rayon 10), 43819 (rayon 30), 5 s |
| Memory of the Storm | Orage mémoriel | Action 43821, 43822 (rectangle, longueur 60, largeur 12) ; non repris |
| Memory of the Pyre | Bombe mémorielle | Action 43823, 43824 (une cible, 5 s) ; non repris |
| Alexandrian Gravity | Gravité alexandrine | Action 44041 (cercle de rayon 6, 3 s) ; non repris |
| Steelforged Belief | Lame de la foi | Action 45042 (cercle de rayon 6, 4 s) |
| Interject, Esuna, Arm's Length, Surecast | Interjection, Guérison, Portée de bras, Stoïcisme | Action 7538, 7568, 7548, 7559 |

Écarts entre le français et l'anglais `[O]` : les trois boss. L'anglais dit « médecin-chef », « bourreaux encapuchonnés » et « restes immortels » ; le français ajoute « mémoire » aux deux premiers et donne un nom latin au troisième. La fiche suit le français. Aucun n'est masqué par « ??? ».

Masquage : les trois noms français disent ce que sont les ennemis, d'où `revelateur: true`. Le titre de la mission n'est pas masqué : les notes officielles 7.3 l'écrivent en clair à côté de missions et de quêtes masquées, et il ne dit rien de l'histoire.

Lecture des feuilles : `CastType` 2 = cercle, 10 = anneau, 12 = rectangle ; `EffectRange` = rayon ou longueur ; `XAxisModifier` = largeur. Les lignes 43800, 43801, 43803 et 43820 n'ont pas de nom français : sans doute non utilisées `[?]`.

Cartes `[O]` (XIVAPI Map 1055 à 1058), SizeFactor 200, 1 % de l'image = 10,24 unités du jeu. Repères à icône, en % de l'image : `x6d8/01` (63.5, 40.5), `x6d8/02` (46.9, 40.5), `x6d8/03` (57.9, 51.0), `x6d8/04` (50.0, 50.3).

## mesoterminal-normal

Mission 1028 : niveau 100, niveau d'objet moyen 720 ou plus, 4 joueurs (1 tank, 1 soigneur, 2 DPS), 90 minutes `[O]` (XIVAPI ; notes 7.3). Une seule mission porte ce nom `[O]`.

- Plafond : niveau d'objet synchronisé à 760 depuis le patch 7.4 `[O]` (notes 7.4 ; `ItemLevelSync`).
- Donjon demandé par l'épopée, ouvert pendant une quête du patch 7.3 `[V]` (CGW, Thonky, Gamer Escape ; Game8 : « 約束のとき », nom japonais de la même quête dans la feuille Quest). Icy Veins nomme une autre quête, « Dreams of Paradise » : écarté, les quatre autres s'accordent.
- Renforts (*Duty Support*), Adjuration (*Trust*) et mode exploration `[O]` (notes 7.3 ; DawnContent 34 pointe sur la mission). L'Adjuration n'y donne pas d'expérience `[R]` (CGW).
- Mission aléatoire « donjons supérieurs », qui demande 720 `[O]` (notes 7.5 ; `LevelCapRoulette`).
- Équipement de niveau d'objet 735 `[O]` (Base de données d'Éorzéa).
- Trois boss `[O]` (objectifs du jeu).

Parcours :

- Trois parties, une carte chacune, plus une carte pour la plateforme du dernier boss `[O]`. Départ au bout du sud : supposé `[?]`.
- Un faux mur au deuxième groupe d'ennemis : s'approcher pour continuer `[R]` (Icy Veins).
- Avant le premier boss : sept ennemis, grand cercle au sol à 50 % des PV maximum `[V]` (CGW, Icy Veins ; Gamer Escape : sept ennemis, grand cercle ; données : rayon 6).
- Avant le troisième boss : sept soldats lancent Lame de la foi, cercle autour d'eux, interruptible `[R]` (Gamer Escape). Icy Veins ne juge menaçant aucun groupe de cette partie.
- Icy Veins conseille d'enchaîner tous les groupes : non repris, le public du site joue tranquillement.

Salles : le jeu marque chacune d'un repère à icône `[O]` ; le rattachement suit l'ordre des objectifs, et CGW nomme les mêmes salles dans le même ordre `[V]`.

- Premier boss : carré, centre vers 63.5, 40.2, côté ≈ 4,2 % (≈ 43 unités).
- Deuxième : rectangle, centre vers 46.9, 40.4, ≈ 5,8 × 4,4 % (≈ 59 × 45 unités).
- Troisième : carré, centre 50, 50, côté ≈ 3,9 % (≈ 40 unités), sur la carte `x6d8/04`. La carte 03 porte le même repère, au pied de la dernière ligne droite.

Commun : rater une mécanique laisse Vulnérabilité augmentée une minute, cumulable `[R]` (CGW).

Premier boss :

- Bain thérapeutique : dégâts sur tous ; bord dangereux `[V]` (CGW, Icy Veins, Gamer Escape), qui fait perdre des PV pendant un moment `[V]` (Icy Veins ; Gamer Escape : 15 s). Bord large de 1,5 unité `[R]` (BossMod).
- Diffusion circulaire et Solution explosive : quatre appareils aux coins, deux grands cercles, deux petits, un repère vert de repousse ; viser un coin à petit cercle, puis s'ajuster `[V]` (CGW, Thonky, Gamer Escape). Repère à l'est ou à l'ouest `[R]` (CGW). Annulation de la poussée `[V]` (CGW, Gamer Escape). Poussée de 24 unités, appareils à 10 unités du milieu `[R]` (BossMod).
- Pulvérisation avant : moitié de la salle devant lui `[V]` (les cinq sauf Game8, qui n'en parle pas). Désaccord : Thonky et MMOGah citent aussi une version « arrière » (*Biochemical Back*). Les données du jeu n'ont que la version avant, et les autres guides aussi : non repris.
- Anesthésie sensorielle : second repère de repousse, faux ; le premier apparu est le vrai ; comptes à rebours illisibles `[V]` (CGW, Thonky, Icy Veins, Gamer Escape, Game8). Dégâts sur tous `[R]` (CGW). Faux repère à l'opposé du vrai `[R]` (CGW).
- Injection concentrée : gros coup sur le tank et poison de 15 s, retirable `[V]` (CGW, Gamer Escape, Game8 ; 15 s : CGW, Icy Veins).
- Tout ensemble, cercles cachés : agir d'abord là où les comptes à rebours s'affichent `[V]` (CGW, Thonky, Gamer Escape, Game8).

Deuxième boss :

- Un ennemi lié à chaque joueur, icône commune, seul le sien peut être blessé `[V]` (CGW, Thonky, Icy Veins, Gamer Escape ; Game8 confirme le duel ; statuts 4542 à 4549). Les couleurs et les noms ne changent rien `[R]` (Icy Veins).
- Petit cercle à ne pas quitter `[V]` (CGW, Game8, Icy Veins). Place : soigneur au nord, tank au sud, DPS à l'est et à l'ouest `[R]` (Game8). Soigner et relever à distance `[V]` (Gamer Escape ; Game8 : se tenir du côté intérieur pour que les soins portent).
- Cri : dégâts sur tous `[V]` (CGW, Thonky, Icy Veins, Gamer Escape).
- Lames coupe-jambes : deux fois deux lames, lignes ; passer là où les premières ont frappé `[V]` (Thonky, Gamer Escape, Game8).
- Lames électriques de châtiment : rangées qui traversent, des deux côtés ; paralysie `[R]` (CGW). Quatre rangées `[V]` (Icy Veins, Gamer Escape). Lune tranchante (autour de lui) ou Éclipse tranchante (anneau) pendant ce temps `[V]` (Gamer Escape, Game8).
- Boulets de châtiment : trois cercles ; sûr au bord, entre deux boulets `[V]` (Gamer Escape, Game8).
- Tank : Bombe pulvérisante à interrompre, puis Volée de coups puissante `[V]` (CGW, Gamer Escape, Game8 ; trois coups : Icy Veins). Sans interruption, la suite tue, sauf invincibilité `[R]` (Gamer Escape).
- Soigneur : Glas à retirer avec Guérison `[V]` (les cinq) ; 10 s `[R]` (CGW).
- DPS : four de torture à détruire, brûlure tant qu'il tient `[V]` (CGW, Thonky, Gamer Escape, Game8) ; elle empire avec le temps `[R]` (CGW).
- Châtiments multiples : lames, boulets, lames, puis centre ou anneau `[V]` (CGW, Gamer Escape, Game8).
- Duel gagné : on peut aider les autres `[V]` (CGW, Icy Veins, Gamer Escape). Joueur K.O. : son ennemi attend, puis enchaîne un joueur relevé ou libre `[V]` (CGW, Gamer Escape).

Troisième boss :

- Dégâts sur tous `[V]` ; on peut tomber `[V]` (CGW, Icy Veins, Game8).
- Rayon électrique : appareils à l'ouest et au sud `[V]` (CGW, Gamer Escape : cinq par bord) ; commencer sur ou près d'une silhouette non reliée, puis aller à la place d'une silhouette reliée `[V]` (CGW, Thonky, Gamer Escape, Game8). Deux silhouettes puis trois, ou l'inverse `[R]` (Gamer Escape).
- Ligne à partager `[V]` (CGW, Thonky, Icy Veins, Gamer Escape).
- Bombardement : groupes de cinq = grande explosion, seules = petite `[V]` (les cinq ; données : rayons 14 et 3). Trois de chaque `[R]` (Gamer Escape).
- Commotion terrestre : message à l'écran, pas de repère au sol, moitié de la plateforme du côté du bras levé `[V]` (Thonky, Icy Veins, Game8 ; CGW et Gamer Escape : bras armé).
- Impression terrestre : repousse depuis le milieu ; viser en diagonale un coin à silhouette seule `[V]` (CGW, Thonky, Gamer Escape, Game8). Poussée de 11 unités ; le cercle central, de rayon 10, blesse `[R]` (BossMod ; les données ont bien deux actions, 43818 et 43819 ; aucun guide ne le dit).
- Gros coup sur le tank `[V]` (CGW, Icy Veins, Gamer Escape, Thonky), magique `[V]` (CGW, Icy Veins).
- Fulguration funeste : deux groupes de trois courent, l'un droit, l'autre en diagonale ; coin non traversé `[V]` (CGW, Thonky, Gamer Escape ; données : largeur 20). Départ près du nord, souvent sûr au sud-est ou au sud-ouest `[R]` (CGW, Game8). Une variante finale part de deux coins opposés `[R]` (CGW) : non décrite, la consigne reste valable.

Limites :

- Les guides écrits ne donnent ni la distance des poussées, ni la largeur du bord dangereux, ni le rayon des petits cercles du deuxième boss (8 unités), ni le rayon intérieur d'Éclipse tranchante (4 unités) : ces mesures viennent du code de BossMod `[R]`.
- Les schémas sont indicatifs `[?]` : seules les tailles issues des données et les places signalées « d'après un guide » ont un appui. La place du dernier boss sur la plateforme est supposée.
- Les conseils « soignez », « protégez-vous » ne font qu'expliquer ce que les guides disent des dégâts.
