# Sources — fiche d'instance : défi extrême de niveau 80 du patch 5.25

Compilé le 2027-01-01, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

SPOILER : ce fichier nomme la mission et son adversaire. La fiche masque les deux ; la note carrefour nomme la mission, pas l'adversaire.

Mission 725 : « Memoria Misera (extrême) » (*Memoria Misera (Extreme)*), patch 5.25 `[O]`. Il n'y a pas de version normale : le combat de l'histoire est une mission en solo, pendant la quête 69372 `[R]`.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de mise à jour 5.25 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/4e431a0551d2521251adc3a24b6c2d5c8e38c4dc | 2027-01-01 | 5.25 | Ajout de la mission, écrite « ??? (extrême) », conditions, échange |
| Lodestone FR — 5.3 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/c7292355899ba4a73a772acc2d349cb618657cfa | 2027-01-01 | 5.3 | Passage à l'outil de mission, Écho ; volume du son d'une attaque corrigé. La mission y est nommée |
| Lodestone FR — 6.0 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/ec1ebd5869e7f913e1e99a3e4f0db60e00c076c2/ | 2027-01-01 | 6.0 | « Sans restriction » ouvert aux missions de Shadowbringers |
| Lodestone FR — 5.25 à 7.58 | https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ (index) | 2027-01-01 | 5.25 à 7.58 | Recherche du nom de la mission et du boss dans les 61 notes : aucune mécanique changée |
| XIVAPI v2 (`language=fr` et `en`) | https://v2.xivapi.com/api/ ; carte : `/api/asset/map/n4b2/00` | 2027-01-01 | version de données a6763f1ad063eb10 | Mission, quêtes, PNJ, actions, carte |
| CGW — Memoria Misera (Extreme), The Bozja Incident | https://ffxiv.consolegameswiki.com/wiki/Memoria_Misera_(Extreme) ; https://ffxiv.consolegameswiki.com/wiki/The_Bozja_Incident | 2027-01-01 | 5.25, retouché depuis | Combat complet, déblocage |
| Gamer Escape, wiki | https://ffxiv.gamerescape.com/wiki/Memoria_Misera_(Extreme) (`action=raw`) ; …/wiki/Talk_about_Varis | 2027-01-01 | 5.25 | Combat complet, trois méthodes pour Fortius ; images non lues |
| Gamer Escape, article de T. Hyldahl | https://gamerescape.com/2020/04/14/ffxiv-shadowbringers-guide-memoria-misera-extreme/ | 2027-01-01 | 5.25, 2020-04-14 | Combat complet, conseils par rôle |
| まじ卍 (blog japonais) | http://lenafily0402.livedoor.blog/archives/22871142.html | 2027-01-01 | 5.25 | Combat, sauf la toute fin |
| ff14a.net (japonais) | https://ff14a.net/trials-memoria-misera-extreme | 2027-01-01 | 5.25 | Résumé des attaques |
| いつものFF14 (japonais) | https://itumononeko.com/ff14-very-valis-macro/ | 2027-01-01 | 5.25 | Places et groupes |
| Millenium | https://www.millenium.org/guide/363654.html | 2027-01-01 | 5.25 | Déblocage seulement |
| BossmodReborn (code source) | https://github.com/FFXIV-CombatReborn/BossmodReborn — `Ex5Varis.cs` | 2027-01-01 | 5.25 | Formes et tailles des attaques |

Non trouvés : Thonky et risinghisa (pages absentes). Non regardées : les vidéos liées par CGW et Gamer Escape.

## defi-80-525-spoiler

- SPOILER : le titre est masqué (`titre_revelateur`). Le nom latin parle de souvenir, et la série de Bozja repose sur cette idée à ce moment-là. La note officielle 5.25 l'écrit « ??? (extrême) », alors que celles de la 5.4 et de la 5.5 nomment les défis de la série Complainte de Werlyt. En cas de doute, on masque.
- SPOILER : le boss est Varis yae Galvus, BNpcName 9341 `[O]`, même nom en français et en anglais. Masqué (`revelateur`).
- Les objectifs de la mission (InstanceContentTextData 24300 à 24385) ne contiennent pas « Vaincre » le boss ; ils servent surtout à la mission en solo, et leurs répliques racontent l'histoire : lues, non reprises.
- Non nommés dans la fiche, parce que leur nom trahit le boss ou l'histoire : le totem (Totem du grand général des armées impériales), la geôle de la mémoire (prison du bord), et Terminus Est, déjà l'attaque d'un autre personnage (Praetorium, Castrum Marinum). La fiche écrit « croix bleues » et « copies du boss ».
- Les quêtes sont citées en `texte` et non en `{quete: …}` : sinon leur nom serait masqué sur tout le site, alors qu'elles ouvrent Bozja. Leurs coordonnées ne s'affichent donc pas dans la fiche ; celles de la première sont dans le parcours du site.

## defi-80-525-acces

Mission `[O]` (ContentFinderCondition 725) : niveau 80, niveau d'objet 470, 8 joueurs, 60 minutes. Mission aléatoire des mentors seulement. `AllowUndersized` vrai.

- Plafond d'équipement : aucun plafond propre (`ItemLevelSync` à 0) ; la feuille ParamGrow donne 530 au niveau 80 `[O]`.
- Renforts : aucun, 725 est absent de la feuille DawnContent `[O]`.
- Chaîne de quêtes « Garde-la-Reine » `[O]` : 69370 « La relique perdue » (*Hail to the Queen*), Keiten, Kugane ; 69371 « Les lames de Gunnhildr et les fileurs de songes » (*Path to the Past*), Marsak ; 69372 « Prélude à la catastrophe » (*The Bozja Incident*), employée des Forges, L'Étendue de Rhalgr.
- Prérequis de 69370 `[O]` : 69190 « Porteurs d'ombre » (*Shadowbringers*), dernière quête d'épopée de la 5.0, et 68725 « L'ange du monastère » (*The City of Lost Angels*), fin de Retour à Ivalice.
- Pas de quête propre à la mission. Après 69372, parler à l'auteur étranger (*wandering dramaturge*, ENpcResident 1032902), à Gangos, avec un combattant ou un mage de niveau 80 `[V]` (CGW, wiki Gamer Escape ; la note 5.25 dit « après avoir fini la quête annexe ??? […] parler au PNJ ??? »). Les données rattachent ce PNJ à la quête 69372 et à un dialogue (CustomTalk 721563) dont un paramètre vaut 725 `[O]`. Place : (6.7, 5.2) d'après la feuille Level `[O]`, (6.8, 5.2) pour CGW.
- Désaccord : l'article de Gamer Escape demande la quête suivante, 69380 « Une nouvelle lame pour Gunnhildr » (*Fire in the Forge*) `[?]`. La fiche suit les deux autres.
- Aucune entrée au catalogue du site, faute de quête propre.
- À la sortie, accessible par l'outil de raid ; depuis la 5.3, par l'outil de mission `[O]`.
- Écho depuis la 5.3 : 5 % de plus par échec survenu au moins 3 minutes après le début, jusqu'à 25 % `[O]`. InstanceContentBuff 1 donne aussi 5.
- « Sans restriction » depuis la 6.0 `[O]` ; un groupe formé y joue à son vrai niveau, c'est alors bien plus facile `[R]`.
- Récompenses : deux totems par victoire `[V]` (CGW, Gamer Escape, まじ卍), à échanger auprès de C'intana, Mor Dhona (22.7, 6.7) `[O]`, 3 à 5 par coffre d'équipement des idéalistes de niveau d'objet 480 `[R]` (CGW), 19 pour l'ensemble `[V]` (Gamer Escape, Millenium). Ces pièces se teignent `[V]`. Pas de monture dans le butin des sources lues.

Carte `[O]` : `n4b2/00`, SizeFactor 400, décalages -35 et 683. L'arène y est un carré centré d'environ 200 pixels sur 2048, soit 50 unités, comme chez CGW. BossmodReborn place son centre en (35, -683), donc au milieu exact de la carte. Avec `cote: 10`, une unité vaut 1,95 ; le carré de 40 unités laissé par la bordure va de 10,9 à 89,1.

Actions `[O]` (tailles en unités du jeu) :

| Anglais | Français | Numéros | Forme |
|---|---|---|---|
| Altius | Altius | 19658 ; 19681 (52 s, mortel) | toute l'arène |
| Terminus Est | Terminus Est | 19636 | ligne, 50 sur 8 |
| Alea Iacta Est | Alea Jacta Est | 19666 à 19670 | cône, 210° (CGW, BossmodReborn) |
| Citius | Citius | 19696 | cône, 90° (CGW, Gamer Escape, BossmodReborn) |
| Ignis Est | Ignis Est | 19638, 19653 | ligne, 50 sur 8 ; cercle, rayon 10 |
| Ventus Est | Ventus Est | 19655, 19656 | ligne, 50 sur 8 ; anneau, de 10 à 40 |
| Festina Lente | Festina Lente | 19657, 20107 | cercle à partager, rayon 6 |
| Electrified Gunshield ; Magitek Shock | Bouclier-canon : Choc magitek ; Choc magitek | 19671 ; 19674 | recul de 10 (CGW, BossmodReborn) |
| Reinforced Gunshield ; Magitek Shielding | Bouclier-canon : Contre magitek ; Contre magitek | 19673 ; 19675, 19676 | deux côtés opposés |
| Loaded Gunshield ; Magitek Burst | Bouclier-canon : Explosion magitek ; Explosion magitek | 19672 ; 19679 | cercle, rayon 6 (8 pour CGW) |
| Vivere Militare Est | Vivere Militare Est | 19661 (60 s) | |
| Reinforcements ; Assault Cannon | Demande de renforts ; Canon d'assaut | 19690 ; 19691 | ligne, 75 sur 2 |
| Aetherochemical Grenado ; Self-detonate | Grenade magitek ; Auto-atomisation | 19693 ; 19692 | une cible ; toute l'arène |
| Magitek Torch | Flammes magitek | 19683 | ligne, 50 sur 8 |
| Magitek Spark | Étincelle magitek | 19684 | cône, 10° (CGW, BossmodReborn) |
| Fortius | Fortius | 19687, 19689 | cône, 22,5° (CGW, BossmodReborn) |

Autres noms `[O]` : *Bladesblood*, onde de choc ; *Blade's Pulse*, repousser l'attaque (EObjName 2011051) ; *gunshield*, bouclier-canon.

## defi-80-525-extreme

CGW, le wiki Gamer Escape, l'article de Gamer Escape et まじ卍 concordent sur l'essentiel et sur l'ordre des attaques. Le wiki et l'article de Gamer Escape sont du même site : un fait porté par eux seuls reste `[R]`.

- Arène carrée ; peu après le début, une bordure de 5 unités devient lumineuse. Y toucher enferme dans une prison qui blesse sans arrêt ; les autres la cassent, elle a très peu de vie `[V]`.
- Le boss marche très lentement ; le garder au centre, le groupe au sud `[V]` (wiki et article Gamer Escape, ff14a ; lenteur : CGW).
- Places en étoile et deux groupes de quatre `[V]`. Tanks nord et sud, soigneurs aux coins sud, mêlée à l'est et à l'ouest : wiki Gamer Escape. いつものFF14 place les tanks et les soigneurs aux mêmes endroits. Groupes nord et sud : Gamer Escape ; les blogs japonais acceptent aussi ouest et est.
- Altius : coup sur tous, une croix bleue par joueur, lancée dans la direction où il regardait à la fin de l'incantation `[V]`.
- Alea Jacta Est : vers un joueur au hasard ; quatre coups devant, une pause, un derrière `[V]`. 210° (CGW, BossmodReborn), 180° (article). Les croix partent avec le cinquième coup (article) ou juste après (CGW).
- Citius : cône de 90°, partagé par les deux tanks `[V]` ; invincibilité seul : article, まじ卍 (« possible avec beaucoup de défenses »).
- Ignis Est : croix rouge vers un joueur au hasard, cercle de rayon 10 et ligne `[V]`. Festina Lente au même moment, sur les deux soigneurs, par quatre `[V]`. Le cercle dessiné au sol marque la zone si le boss est au centre `[R]` (Gamer Escape).
- Choc magitek : ordre Altius, Ignis Est, puis recul aussitôt `[V]`. Effet contre le recul vers 85 sur la jauge `[R]` (wiki Gamer Escape).
- Contre magitek : Citius, puis boucliers devant et derrière ou des deux côtés ; recul, saignement, dégâts réduits `[V]`. Durée 5 secondes `[V]` (CGW, まじ卍). Les coups automatiques comptent `[R]` (wiki Gamer Escape) ; rengainer : CGW et wiki Gamer Escape.
- Ventus Est : anneau, sûr dans le cercle de rayon 10, et ligne ; puis Explosion magitek, deux cercles reçus tuent `[V]`. Aller contre un voisin si la ligne vise sa place `[R]` (Gamer Escape).
- Vivere Militare Est : deux emplacements à prendre par les tanks, touches à l'écran ; les autres détruisent la croix en 60 secondes ; échec, tout le groupe meurt `[V]`. Dernier coup quand elle est détruite `[R]` (article).
- Trois séries dans un ordre variable `[V]` :
  - Choc : cinq tourelles, dont trois à détruire (35 secondes, CGW `[R]`) et deux à liens pour les tanks ; quatre copies au nord, un couloir libre sur cinq ; recul ; Alea Jacta Est `[V]`. Commencer par les tourelles loin du couloir : wiki et article Gamer Escape `[R]`.
  - Contre : Altius, Ventus Est et Contre presque ensemble, Citius `[V]`. Ordre exact des boucliers et de l'anneau : juste avant pour まじ卍.
  - Explosion : Ignis Est et Explosion presque ensemble, copies, Festina Lente dans le couloir libre, Citius `[V]`.
- Bouclier : le boss va au nord ; Altius de 52 secondes (données), environ 50 pour CGW ; Étincelle et Flammes dans un ordre variable `[V]`.
- Fortius : cône et flaque sur chacun, puis trois rotations `[V]`. Angle de rotation : 22,5° (CGW), environ 30° (wiki Gamer Escape), 20° (BossmodReborn) `[?]` ; la fiche ne donne pas de chiffre et son schéma prend 22,5°. Méthode en étoile : CGW, wiki et article Gamer Escape, いつものFF14 `[V]`. Méthode en éventail : まじ卍, wiki Gamer Escape.
- Suite `[V]` : Explosion, Festina Lente, Citius ; puis Choc avec les copies et un second Fortius, les copies tirent après la dernière rotation, puis le recul ; puis Altius avec les copies, Festina Lente dans le couloir, Ventus Est, Alea Jacta Est, tout part au cinquième coup, Citius ; puis Ignis Est avec Alea Jacta Est.
- Ignis Est avec le cinquième coup : CGW et wiki Gamer Escape `[V]`. まじ卍 s'arrête avant.
- Temps limite : environ 12 minutes `[R]` (CGW) ; Altius mortel `[V]`.
- Positions des schémas, ordre des couloirs et couloir libre : exemples `[?]`. « Tout part au cinquième coup » n'a pas de schéma : la place du boss et le sens de la ligne verte y changent d'un essai à l'autre.
