# Sources — fiche d'instance : L'Arche du néant

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le raid date du patch 3.1 (novembre 2015). Les notes officielles, de 2.1 à 7.58, ne signalent aucune refonte des combats (voir `adn-patchs`). Cinq guides indépendants ont été lus : deux wikis tenus à jour (Console Games Wiki, Gamer Escape) et trois guides de novembre 2015 (FFXIV100 et Mmogah en anglais, un fil du forum officiel en français). Aucun n'a été revérifié en jeu au patch 7.58.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 3.1 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/6f2a8c191fb77c45b711fdee13414a027fb57a2c | 2026-12-31 | 3.1 | Officiel : ajout du raid, niveau, IL, durée, quêtes, PNJ, composition des équipes |
| Lodestone FR — notes des mises à jour 2.1 à 7.58 (136 pages) | liste : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | 2.1 à 7.58 | Officiel : toutes les pages téléchargées et cherchées sur « Arche du néant » ; neuf la citent, voir `adn-patchs` |
| Lodestone FR — Base de données d'Éorzéa, la mission | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/07fc9cb5bc8/ | 2026-12-31 | « mise à jour 7.58 » | Officiel : niveau 60, Heavensward, Raids ; nomme les boss : Cetus, Irminsul, Dentata, Cúchulainn, Echidna |
| CGW — The Void Ark, et pages des quêtes et des boss | https://ffxiv.consolegameswiki.com/wiki/The_Void_Ark ; `…/Sky_Pirates`, `…/To_Rule_the_Skies`, `…/Cetus_(Boss)`, `…/Irminsul`, `…/Sawtooth_(Enemy)`, `…/Cuchulainn`, `…/Echidna` (`action=raw`) | 2026-12-31 | page actuelle | Objectifs, mécaniques de tous les boss, coordonnées des boss, quêtes |
| Gamer Escape — The Void Ark | https://ffxiv.gamerescape.com/wiki/The_Void_Ark (lu par `w/index.php?title=The_Void_Ark&action=raw`) | 2026-12-31 | page actuelle | Mécaniques, passages, places des équipes au ventilateur |
| FFXIV100 — Raid Visual Guide: Void Ark | https://www.ffxiv100.com/2015/11/16/final-fantasy-xiv-raid-visual-guide-void-ark/ | 2026-12-31 | 16 novembre 2015 (3.1) | Quatre boss et le passage du ventilateur ; les images n'ont pas été lues |
| Mmogah — Final Fantasy XIV Trail Strategy: The Void Ark | https://www.mmogah.com/news/ffxiv/final-fantasy-xiv-trail-strategy-the-void-ark | 2026-12-31 | 13 novembre 2015 (3.1) | Quatre boss ; rien sur les passages |
| Forum officiel FR — « Arche du Néant - Void Ark » (message d'un joueur) | https://forum.square-enix.com/ffxiv/threads/270239 | 2026-12-31 | 11 novembre 2015 (3.1) | En français, écrit le lendemain de la sortie ; l'auteur dit ne pas être sûr de tout. Source tierce malgré l'adresse |
| Siliconera — How to Unlock Void Ark | https://www.siliconera.com/how-to-unlock-void-ark-alliance-raid-in-ffxiv/ | 2026-12-31 | 27 novembre 2023 | Déblocage |
| XIVAPI v2, feuilles ContentFinderCondition, ContentMemberType, InstanceContent, InstanceContentTextData, ParamGrow, Map, MapMarker, Quest, BNpcName, Action, Status (en, fr) | https://v2.xivapi.com/api/ | 2026-12-31 | version de données a6763f1ad063eb10 | Noms français, objectifs, cartes et repères, formes et durées des attaques |
| XIVAPI v2, images des cartes | https://v2.xivapi.com/api/asset/map/z2r1/01 à `/04` | 2026-12-31 | même version | Les quatre cartes du raid, 2048 × 2048 |

Lus mais non comptés comme recoupement, parce qu'ils reprennent un guide ci-dessus : Eorzean Tavern (https://eorzeantavern.com/void-ark/) et Eorzea Wiki (https://ffxiv.com.ua/en/wiki/The_Void_Ark), dérivés de CGW ; un billet de blog du Lodestone (https://na.finalfantasyxiv.com/lodestone/character/9622634/blog/2650921/), dérivé de FFXIV100 ; Oreate (texte généré, écarté). FFXIV Info (https://www.ffxivinfo.com/raids/void-ark) ne donne que le butin et les cartes. Illisibles : Fandom (403), boother.mooo.com (sans réponse). Thonky n'a pas de page sur ce raid.

## adn-noms

Noms officiels lus dans XIVAPI v2 `[O]` :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| the Void Ark | l'Arche du néant | ContentFinderCondition 120 |
| The Shadow of Mhach | Ombre de Mhach | JournalGenre 21 |
| Heavensward (quête) / Sky Pirates / To Rule the Skies | Les yeux rivés au ciel / Les pirates des cieux / À l'abordage ! | Quest 67205, 67740, 67741 |
| Sterncastle Deck | Dunette | MapMarker 201:0 |
| The Beast | L'Abomination | MapMarker 201:3 |
| Forward Port Ventilator | Ventilateur bâbord arrière | MapMarker 201:4 |
| Modification Cell | Salle de culture cellulaire | MapMarker 203:2 |
| Central Conveyance Unit | Cœur de l'unité de convoyage | MapMarker 203:3 |
| Conversion Chamber / The Queen's Bedchamber | Chambre de conversion / Chambre de la Reine (SPOILER possible : nom de lieu absent de la fiche) | MapMarker 204:2, 204:3 |
| Ark anzu, cloudlarker, hydrosprite | anzu de l'Arche, rôdeur des nuages, hydro-élémentaire | BNpcName 4607, 4608, 4611 |
| Cetus | Cetus | BNpcName 4613 |
| hybodus, hybodus pup | hybodus, jeune hybodus | BNpcName 4609, 4610 |
| hydrocore, hydrosphere | hydrocore, hydrosphère | BNpcName 4612, 4606 |
| the Pagan's Knot, Shrub, Vine | nœud, arbuste, lierre d'Irminsul | BNpcName 4614, 4615, 4616 |
| teredo moth, teredo worm, Ark morbol | wamoura de l'Arche, wamouracampa de l'Arche, morbol de l'Arche | BNpcName 4617, 4618, 4619 |
| hellhound, sepulture gargoyle, Blackguard | limier des enfers, gargouille sacrale, Garde noir | BNpcName 4620, 4621, 4622 |
| Irminsul, sawtooth, Ark ked | Irminsul, Dentata, pou de l'Arche | BNpcName 4623, 4624, 4625 |
| Cuchulainn, gyrtower, foobar, black phlegm | Cúchulainn, gyrotour, Cruor, glaire noire | BNpcName 4626, 4627, 4629, 4630 |
| Echidna, Sinister, Dexter, bloodguard | Echidna, Senestre, Dextre, garde de sang | BNpcName 4631 à 4635 |
| Electric Swipe | Fauche électrique | Action 5156 (cône de rayon 17, 2,5 s) |
| Hydrocannon | Hydrocanon | Action 5155 (ligne longue de 22, large de 6, instantanée) |
| Body Slam | Charge physique | Action 5158 (cercle de rayon 10, 4 s) |
| Immersion | Immersion | Action 5159 (rayon 80, 3 s) |
| Symbiosis | Symbiose | Action 5157 |
| Bite and Run | Charge mordante | Action 5166 (ruée large de 5, 15 s) |
| Hydrobomb | Hydrobombe | Action 5162, 5170 (cercles de rayon 10) |
| Electric Whorl | Tourbillon électrique | Action 5161 (rayon 60, 4 s) |
| Expulsion | Expulsion | Action 5160 (autour du lanceur, rayon 6, 3 s) |
| Venom Burst | Explosion de venin | Action 5373 (rayon 30) |
| White Breath / Mean Thrash | Souffle blanc / Attaque vicieuse | Action 5208 (cône de rayon 22, 3,5 s), 5209 (cône de rayon 6, 2,5 s) |
| Mucus Bomb / Mucus Spray | Bombe de mucus / Aspersion de mucus | Action 5205 (rayon 12), 5206 et 5472 (rayon 20) |
| Pulse of the Void / Rootstorm | Impulsion du néant / Tempête de racines | Action 5211 (rayon 18), 5212 (rayon 100, 3 s) |
| Shockwave Stomp | Onde de sol | Action 5213 (rayon 100, incantation 15 s) |
| Corrosive Bile / Bile Bombardment | Bile corrosive / Bombardement bilieux | Action 5175 (cône de rayon 18), 5177 (cercle de rayon 8, 3 s) |
| Flailing Tentacles | Tentacules flagellants | Action 5179 (lignes longues de 32, larges de 7, 5 s) |
| Idol of Impurity / Void Pact | Idole de l'Impureté / Pacte du néant | Action 5180, 5183 |
| Beckon / Devour | Attirance / Dévoration | Action 5184 (cône de rayon 30, 7 s), 5185 |
| Bile Below / Pestilence | Parterre de bile / Pestilence | Action 5181 (rayon 80, 6 s), 5188 (rayon 80, 4 s) |
| Black Lung / Grand Corruption | Poumon noir / Grande putréfaction | Action 5182, 5192 |
| Sickle Strike / Sickle Slash | Frappe de faucille / Taillade de faucille | Action 5153 (3,5 s), 5143 et 5341 (4 s, portée 18) |
| Abyssal Reaper / Nemesis Burst | Faucheur des abysses / Explosion vindicative | Action 5144 (rayon 14, 4 s), 5145 (rayon 6, instantanée) |
| Petrifaction | Pétrification | Action 5154 (rayon 100, 3 s) |
| Demonic Descent / Bloody Harvest | Descente démoniaque / Récolte sanglante | Action 5146 (rayon 10), 5147 (rayon 12, 4 s) |
| Serpentine Strike / Flame Wreath / Gehenna | Frappe serpentine / Volute de flammes / Géhenne | Action 5150 (rayon 20, 3 s), 5149 (rayon 18, 6 s), 5152 (rayon 100) |
| Throttle, Unwilling Host, Bleeding | Suffocation, Parasite, Saignement | Status 938, 937, 940 |
| Ranged Resistance / Magic Resistance | Invincibilité à distance / Invincibilité magique | Status 941 (« insensible aux attaques à distance »), 942 (« insensible aux attaques magiques ») |
| Dropsy, Seized, Out of the Action | Œdème, Étreinte mortelle, Actions bloquées | Status (plusieurs lignes ; la description d'Étreinte mortelle parle d'immobilité et de dégâts périodiques) |

Écarts entre les langues : le jeu inverse avant et arrière pour les ventilateurs (*Forward* = « arrière », *Aft* = « avant ») ; la fiche suit le français. L'attaque nommée *Sawtooth Feeds* par CGW et *Feeding Time* par Gamer Escape n'a pas été trouvée sous ces noms dans la feuille Action : la fiche la décrit sans la nommer.

## adn-mission

- ContentFinderCondition 120 : niveau requis 60, niveau d'objet requis 175, InstanceContent 30029, territoire 508. `ItemLevelSync` 0, donc pas de plafond propre ; le niveau 60 plafonne à 270 (ParamGrow 60) `[O]`.
- ContentMemberType 4 : trois équipes de 8, chacune de 1 tank, 2 soigneurs, 5 DPS `[O]` (même composition dans les notes 3.1).
- Objectifs (InstanceContentTextData 9600 à 9606) `[O]` : Franchir la Dunette ; Vaincre Cetus ; Passer le ventilateur bâbord arrière ; Franchir la salle de culture cellulaire ; Franchir le cœur de l'unité de convoyage ; Vaincre Cúchulainn ; Vaincre Echidna.
- Libellés de jauge : 9607 « Niveau de toxicité de l'air », 9609 « Croissance d'Irminsul » `[O]`. Les objectifs ne nomment pas le boss de la salle de culture cellulaire, mais la page officielle de la mission nomme Irminsul et Dentata, la jauge nomme Irminsul et les notes 4.4 citent « Irminsul / Dentata » : le nom n'est pas masqué, la fiche l'emploie.
- Les lignes 9610 à 9621 sont des répliques et la description officielle de la mission raconte l'intrigue : non reprises (SPOILER). CGW reproduit ces répliques et résume l'histoire : non repris non plus.
- CGW : les coffres sont propres à chaque équipe ; durée limite de 120 minutes `[R]`, confirmée par les notes 3.1 `[O]`.
- Ce qui peut faire échouer toute l'alliance, d'après les guides `[V]` : le poison des nœuds au ventilateur (`adn-ventilateur`) ; Onde de sol, qui tue tous ceux qui ne sont pas cachés, et la croissance d'Irminsul à 100 % (`adn-irminsul`) ; les trois morceaux d'Echidna tués trop tard (`adn-echidna`). CGW y ajoute Parterre de bile, mortel dans toute la salle hors des estrades `[R]`.
- Forum : les ennemis sont là dès la fin de la cinématique d'entrée, et le groupe part aussitôt ; l'auteur, parti en sprint derrière son tank, a été tué d'un coup par un ennemi pas encore affiché `[R]`.

## adn-deblocage

- Notes 3.1 `[O]` : « Les pirates des cieux », marchand inquiet, les Contreforts (14, 10), niveau 60, après « Les yeux rivés au ciel » ; puis « À l'abordage ! », Utata, l'Écume des cieux d'Abalathia (25, 5), après « Les pirates des cieux ». Le raid demande « À l'abordage ! », le niveau 60 et un IL de 175. L'Outil de mission forme les équipes.
- XIVAPI : même chaîne, 67205 → 67740 → 67741 ; « À l'abordage ! » est suivie de 67821, début du raid suivant `[O]`.
- CGW : la première quête demande de pouvoir voler dans l'Écume des cieux d'Abalathia (*The Sea of Clouds*). Siliconera : il faut pouvoir voler, ou se faire porter par un autre joueur `[V]`.
- CGW : premier volet d'Ombre de Mhach (*Shadow of Mhach*), série de trois raids `[R]`. Série facultative pour l'épopée d'après la note `game.systemes.raids.liste-raids-alliance` `[R]`.

## adn-patchs

Recherche de « Arche du néant » dans les 136 pages de notes officielles `[O]` :

- 3.1 : ajout du raid ; butin limité à une fois par semaine. 3.2 : limite levée ; un défaut du compte à rebours corrigé. 3.3 : récompenses.
- 3.5 : défaut corrigé, le Saignement du combat contre Cúchulainn restait parfois de façon permanente (la note ne précise pas ; CGW, tenu à jour, et les autres guides décrivent toujours un Saignement qui dure tout le combat, et la fiche les suit). 4.1 : changement de l'Outil de mission (équipe réduite). 4.4 : l'icône d'immunité (magique ou à distance) d'Irminsul et de Dentata, qui n'apparaissait pas, est rétablie.
- 6.5 et 7.2 : récompenses et points d'expérience. 7.0 : rangement dans « Raids en alliance (Heavensward) ».
- Aucune note ne parle de refonte, de boss retouché ni de Renforts : les guides de 2015 valent encore pour les mécaniques.

## adn-salles

- Le raid a quatre cartes : `z2r1/01` Pont supérieur, `/02` Pont du milieu, `/03` Cale, `/04` Gaillard d'avant `[O]`. La mission ne porte que la première.
- Repères nommés (MapMarker, pixels ÷ 20,48) `[O]` : sur `/01`, Dunette (54.2, 69.1), L'Abomination (49.9, 49.9), Ventilateur bâbord arrière (35.7, 38.0) ; sur `/03`, Salle de culture cellulaire (50.0, 62.6), Cœur de l'unité de convoyage (50.0, 33.9) ; sur `/04`, Chambre de conversion (49.9, 45.9), Chambre de la Reine (49.9, 20.1). Centres des salles ajustés à l'œil sur l'image.
- Trois salles sont nommées par les objectifs : ventilateur, salle de culture cellulaire, cœur de l'unité de convoyage `[O]`. La Dunette aussi, mais son étendue exacte sur la carte est estimée `[?]`.
- CGW donne les coordonnées des boss : Cetus (11, 11), Irminsul et Dentata (11, 13), Cúchulainn (11, 10), Echidna (11, 5) `[R]`. Rapportées aux cartes (échelle 200), elles tombent dans L'Abomination, la Salle de culture cellulaire, la Chambre de conversion et la Chambre de la Reine, dans l'ordre des objectifs `[R]`.
- Trajet : le chemin passe d'une carte à l'autre (la Dunette, le Pont du milieu, retour au Pont supérieur, la Cale, le Gaillard d'avant). Aucune source ne le décrit et le format ne trace qu'une carte : il est omis.
- Orientation des salles, position des estrades de Cúchulainn, côtés « gauche » et « droite » : aucune source ne les rapporte à la carte ; toute place dans un schéma est indicative `[?]`.

## adn-dunette

- Gamer Escape : trois anzus de l'Arche, deux rôdeurs des nuages, deux hybodus, puis six hydro-élémentaires sortis d'une flaque quand Cetus passe `[R]`. FFXIV100 : trois anzus, deux hybodus, des hydro-élémentaires, sans mécanique. CGW liste les mêmes ennemis. Forum : quelques groupes vite tués `[V]`.

## adn-cetus

- Fauche électrique : cône étroit derrière Cetus, Électrocution (CGW) ; cône de foudre, paralysie (Gamer Escape, sans dire de quel côté) `[R]`. Hydrocanon : ligne droite instantanée depuis le boss (Gamer Escape, données) `[R]`.
- Un seul tank tient le boss (FFXIV100) `[R]`.
- Charge physique : cercle sur un joueur au hasard, le boss y bondit (CGW, Gamer Escape ; Mmogah : zone au hasard) `[V]`.
- Immersion : dégâts à tous, bulles au-dessus de quelques joueurs, puis flaques qui infligent Œdème (CGW, Gamer Escape ; Mmogah et FFXIV100 décrivent les bulles et les flaques) `[V]`.
- Jeunes hybodus et Charge mordante : chacun vise un joueur et fonce en ligne ; le joueur visé court au contact pour ne pas faire toucher les autres (Gamer Escape, FFXIV100, Mmogah) `[V]`. CGW n'en parle pas.
- Symbiose : trois hybodus, Cetus hors d'atteinte jusqu'à leur mort (CGW, Gamer Escape) `[V]`. Gamer Escape situe la première Symbiose à 80 % et la seconde vers 70 % `[R]`.
- Hydrobombe : pendant ce temps Cetus suit un joueur et lâche des bombes qui repoussent ; ce joueur s'éloigne du groupe (CGW, FFXIV100, Mmogah) `[V]`. Dégâts faibles pour CGW, énormes pour FFXIV100 et Mmogah `[?]`.
- Couleur du repère : vert pour la poursuite d'après CGW, vert pour la Charge physique d'après FFXIV100 `[?]` ; la fiche ne donne pas de couleur.
- Tourbillon électrique : anneau, seul endroit sûr sous Cetus (cinq guides) `[V]`. Expulsion : cercle autour de lui, repousse (CGW, Gamer Escape) `[V]`. Gamer Escape : courir vers Cetus après sa Charge physique, car le Tourbillon suit souvent, mais parfois c'est Expulsion `[R]` ; Expulsion seulement après l'hydrocore.
- Hydrocore : vers 30 % (Gamer Escape, FFXIV100) ; tout le monde est étourdi, une équipe est attirée au centre, les deux autres repoussées au bord, une barrière les sépare ; un hydrocore dedans, quatre hydrosphères dehors dont le lien réduit les dégâts reçus par l'hydrocore (CGW, Gamer Escape) `[V]`. Les prisonniers ont Suffocation, un compte à rebours mortel (Gamer Escape, données ; Mmogah et FFXIV100 : ils meurent si ce n'est pas fini à temps) `[V]`. Aucune source ne dit quelle équipe est attirée. Mmogah parle de la moitié du raid ; les trois autres et le forum, d'une équipe.

## adn-ventilateur

- Lieu en anneau, trois ronds-points reliés par des couloirs (carte `[O]` ; Gamer Escape, forum) `[V]`. Une équipe par rond-point (CGW, Gamer Escape, forum) `[V]`. Gamer Escape précise : A à gauche, B au milieu, C à droite, chaque équipe s'occupant du nœud à sa droite `[R]`. Il ne dit pas d'où l'on regarde : à quel rond-point de la carte correspondent gauche, milieu et droite reste `[?]`. CGW : attaquer les ennemis de chaque côté.
- Nœuds d'Irminsul dans les couloirs : priorité absolue ; laissés en vie, ils empoisonnent toute l'alliance (CGW, Gamer Escape, forum ; FFXIV100 dit seulement que le passage peut tuer tout le monde) `[V]` et deviennent des lierres (Gamer Escape). Forum : deux DPS suffisent par nœud `[R]`.
- Dalles rondes (*buttons*, *circular pads*) : s'y tenir met la ventilation en marche et chasse le poison ; ensuite elles se chargent de foudre un moment et blessent qui s'y tient (Gamer Escape), tuent (CGW) `[V]` pour ne pas y rester. Le jeu affiche « Niveau de toxicité de l'air » `[O]`.
- Wamouras et wamouracampas au début, puis trois morbols de l'Arche à la fin (Gamer Escape) `[R]`. Le forum parle d'un seul morbol, boss du passage. Gamer Escape : les traiter comme n'importe quel morbol ; la page de CGW sur le morbol de l'Arche lui prête *Bad Breath* `[R]`. Nom français, Mauvaise haleine : Action 3303 `[O]`. La forme (un cône devant lui) est celle des autres morbols du jeu, non vérifiée pour celui-ci `[M]`.

## adn-irminsul

- Irminsul, immobile au centre ; Dentata lui est relié par la queue. Il faut un tank sur chacun (Gamer Escape, FFXIV100, Mmogah) `[V]`. Mmogah : le troisième prend les ennemis en renfort `[R]`.
- Immunités : au hasard, l'un est insensible aux attaques à distance (jobs à distance physiques), l'autre à la magie (mages et soigneurs) (CGW, Gamer Escape, FFXIV100, données) `[V]`. La mêlée peut frapper les deux (Gamer Escape) `[R]`.
- Lien de vie : si l'écart de vie entre les deux devient trop grand, il est égalisé (CGW) `[R]`.
- Souffle blanc : cône large devant Dentata (CGW, données) `[R]`. Attaque vicieuse : cône derrière lui, repousse (Gamer Escape) ; Mmogah parle d'un coup de queue `[V]` pour l'arrière.
- Impulsion du néant : autour d'Irminsul, Poison (CGW, Gamer Escape, Mmogah) `[V]`.
- Le sol qui tremble : des zones apparaissent sous les poux de l'Arche ou sous des joueurs ; qui s'y trouve est avalé (cinq guides) `[V]`. Chaque proie fait grandir Irminsul (Gamer Escape, FFXIV100, Mmogah, forum) `[V]` ; à 100 % de croissance, toute l'alliance meurt (Gamer Escape, FFXIV100, Mmogah) `[V]`. Les joueurs avalés ressortent avec Parasite : ils attaquent leurs alliés sans contrôle, une quinzaine de secondes (CGW) ou dix (FFXIV100), et le transmettent `[V]`. Tuer les poux avant (quatre guides) `[V]`.
- Tempête de racines : peu après, gros dégâts sur toute l'alliance, et les proies sont recrachées ; répétée sans fin à 100 % de croissance (Gamer Escape) `[R]`. CGW dit au contraire que l'Impulsion du néant est la seule attaque directe d'Irminsul `[?]`.
- Bombe de mucus : cercle jaune sur des joueurs (trois d'après CGW, un d'après FFXIV100) ; ceux qui sont touchés ensemble sont reliés et immobilisés ; un joueur libre traverse le lien pour le rompre (CGW, Gamer Escape, FFXIV100, Mmogah ; le forum pour le lien seulement) `[V]`. Aspersion de mucus : même effet autour de Dentata (CGW, Gamer Escape ; le forum le place derrière lui) `[V]`.
- Onde de sol : longue incantation de Dentata (15 s) ; se cacher derrière Irminsul, du côté opposé à Dentata, sinon mort (cinq guides) `[V]`. Irminsul s'entoure d'un bouclier à ce moment (CGW, FFXIV100). Forum : deux fois dans le combat, vers 70 % puis 15 à 20 %, et Irminsul fait échouer l'alliance peu après la seconde s'il est encore en vie `[R]`.

## adn-convoyage

- Trois limiers des enfers d'abord, puis un Garde noir descend avec deux gargouilles sacrales, et d'autres gargouilles suivent (Gamer Escape). FFXIV100 et CGW citent les mêmes ennemis, le forum les Gardes noirs et d'autres, tous sans mécanique `[V]`. Le partage entre les trois tanks est un conseil éditorial.

## adn-cuchulainn

- Saignement permanent sur tout le monde dès le début, impossible à retirer (CGW, FFXIV100, Mmogah ; Gamer Escape : renouvelé pendant tout le combat) `[V]`.
- Bile corrosive : cône devant lui, sans annonce, en plusieurs vagues ; sortir (CGW, Gamer Escape, FFXIV100, Mmogah, forum) `[V]`.
- Bombardement bilieux : flaque empoisonnée visée sur un joueur ; ne pas la poser sur une estrade (Gamer Escape, Mmogah). Le nom vient des données `[V]`.
- Tentacules flagellants : quatre lignes en diagonale de la direction où il regarde (CGW) ; se tenir entre les tentacules (CGW, Gamer Escape, FFXIV100, Mmogah) `[V]`. Dégâts et Concussion (CGW : retirable ; Gamer Escape) `[V]`.
- Gyrotours : quatre (CGW), cinq (Mmogah) ; chacune ajoute un cran de Saignement tant qu'elle est debout ; à détruire vite (cinq guides) `[V]` ; sinon elles explosent (Mmogah) `[R]`. Sur les estrades pour Gamer Escape, dans l'arène pour CGW et le forum `[?]`.
- Pacte du néant : des Cruors sortent sur les estrades, deux vagues par portail (CGW) ; à tuer avant que le boss ne les attire (Attirance, un cône) et ne les dévore, ce qui le renforce (CGW, Gamer Escape, Mmogah) `[V]`. Pendant ce temps Cúchulainn est protégé : bouclier (CGW), invincible jusqu'à leur mort (Gamer Escape) `[?]`. Un joueur pris dans le cône est aussi attiré (CGW) `[R]`. Celui que les Cruors attaquent peut les éloigner du cône (Mmogah) `[R]`.
- Parterre de bile : le sol se couvre de vert, monter sur une des quatre estrades (cinq guides) `[V]`. Mortel hors des estrades pour CGW, gros dégâts pour Gamer Escape et Mmogah `[?]`. Après la seconde vague de Cruors (CGW) `[R]` ; Gamer Escape place Pestilence une fois les Cruors vaincus.
- Pestilence : dégâts à tous, plus forts s'il a dévoré des Cruors (CGW, Gamer Escape) `[V]` ; les estrades les réduisent (CGW) `[R]`.
- Poumon noir : huit glaires noires autour de la salle ; il faut toutes les toucher (CGW, Gamer Escape, FFXIV100, Mmogah, forum) `[V]`, avec toute sa vie (Gamer Escape, FFXIV100) `[V]` ou à plusieurs (FFXIV100) `[R]` ; un tank protégé peut en prendre plusieurs (Gamer Escape) `[R]`. CGW : un cran de Saignement de plus. Mmogah : deux fois dans le combat `[R]`. Oubliées, elles explosent en Grande putréfaction : tout le monde blessé et immobilisé (CGW, Mmogah) `[V]`.

## adn-echidna

- Frappe de faucille : gros coup sur le tank (CGW, Gamer Escape) `[V]`.
- Taillade de faucille : deux grands rectangles à gauche et à droite ; bande sûre dans l'axe du boss (cinq guides) `[V]`. FFXIV100 et Mmogah ajoutent les bords extérieurs `[R]`.
- Faucheur des abysses : cercle autour d'elle, sans dessin au sol, Vulnérabilité ; s'éloigner (CGW, Gamer Escape, FFXIV100) `[V]`. Explosion vindicative : cercle instantané qui repousse (CGW) `[R]`.
- Pétrification : lui tourner le dos avant la fin de l'incantation (cinq guides) `[V]`.
- Elle quitte la salle, puis soit un marqueur de partage sur un joueur, à rejoindre à plusieurs (Descente démoniaque), soit de grands cercles au sol, à éviter (Récolte sanglante) (CGW, Gamer Escape, Mmogah ; FFXIV100 pour le partage) `[V]`.
- Séparation en trois, vers 70 % puis 40 % (Gamer Escape, Mmogah) : Echidna et deux serpents, Senestre et Dextre ; chacun attaque de lui-même le tank d'une équipe (CGW, Gamer Escape, FFXIV100, Mmogah) `[V]`. Echidna va au tank de l'équipe A (CGW, Gamer Escape) `[V]`. Pour B et C, CGW donne Senestre à B et Dextre à C, Gamer Escape l'inverse `[?]`.
- Les tenir loin les uns des autres : proches, ils se relient et encaissent mieux (CGW, Gamer Escape, FFXIV100, Mmogah ; le forum dit seulement « aux extrémités ») `[V]`. Si on tarde, l'alliance échoue (FFXIV100, Mmogah) `[V]`. Forum : les achever en même temps `[R]`.
- Frappe serpentine : Senestre et Dextre frappent en cercle autour d'eux, vulnérabilité à la magie (CGW, Gamer Escape) `[V]`.
- Pendant ce temps, Echidna garde Pétrification (Gamer Escape, FFXIV100, Mmogah) et incante Volute de flammes, une grande zone de feu à interrompre par un étourdissement ou à quitter (Gamer Escape, FFXIV100) `[V]`. Conseil de Gamer Escape : se placer entre elle et son serpent, donc dos à elle `[R]`.
- Géhenne : quand les trois sont vaincus, elle se reforme et blesse tout le monde (CGW, Gamer Escape ; FFXIV100 et forum sans la nommer) `[V]`, d'autant plus que les trois ont duré (Gamer Escape) `[R]`.
- Gardes de sang : deux, plusieurs fois, à prendre et à tuer (CGW, Gamer Escape, Mmogah) `[V]`.

## adn-limites

- Non trouvé : quelle équipe Cetus attire au centre ; la correspondance des équipes B et C avec les deux serpents ; la place des estrades et l'orientation des salles.
- Aucune source ne dit quelles mécaniques un groupe très bien équipé peut aujourd'hui ignorer.
