# Sources — fiche d'instance : L'Amphithéâtre d'Akh Afah (Shiva)

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.
Le défi date du patch 2.4 et n'a pas été refait depuis (voir « Notes de patch » ci-dessous). Aucune des stratégies lues ne dit avoir été revérifiée au patch 7.58. Les conseils datés (niveau d'objet à réunir, actions de joueur disparues comme *Awareness* ou *Tempered Will*, chiffres de dégâts de 2014) ne sont pas repris dans la fiche.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| CGW — The Akh Afah Amphitheatre (Hard) | https://ffxiv.consolegameswiki.com/wiki/The_Akh_Afah_Amphitheatre_(Hard) (lu en texte brut, `action=raw`) | 2026-12-31 | non daté (infobox : 2.4 ; cite *Arm's Length*, donc relu après 5.0) | Quête de déblocage, capacités par arme, déroulé en trois temps |
| CGW — The Akh Afah Amphitheatre (Extreme) | https://ffxiv.consolegameswiki.com/wiki/The_Akh_Afah_Amphitheatre_(Extreme) (`action=raw`) | 2026-12-31 | non daté (infobox : 2.4 ; cite *Arm's Length*) | Capacités par arme, trois phases ; plusieurs phrases très proches du guide de Mrhappy : compté avec lui comme une seule source |
| CGW — The Instruments of Our Deliverance, Drop Dead Shiva, Let Us Cling Together | https://ffxiv.consolegameswiki.com/wiki/The_Instruments_of_Our_Deliverance , `…/Drop_Dead_Shiva` , `…/Let_Us_Cling_Together` (`action=raw`) | 2026-12-31 | 2.4 (infobox) | Quêtes qui ouvrent le brutal et l'extrême |
| CGW — The Akh Afah Amphitheatre (Unreal) | https://ffxiv.consolegameswiki.com/wiki/The_Akh_Afah_Amphitheatre_(Unreal) (`action=raw`) | 2026-12-31 | 5.3 | Lu seulement pour constater que la version irréelle a existé ; non traitée |
| Gamer Escape — The Akh Afah Amphitheatre (Hard) | https://ffxiv.gamerescape.com/wiki/The_Akh_Afah_Amphitheatre_(Hard) (`action=raw`) | 2026-12-31 | 2.4 (infobox) | Composition, quête de déblocage, tableau des attaques en trois phases, conseils |
| Gamer Escape — The Akh Afah Amphitheatre (Extreme) | https://ffxiv.gamerescape.com/wiki/The_Akh_Afah_Amphitheatre_(Extreme) (`action=raw`) | 2026-12-31 | 2.4 (infobox) | Composition, quête de déblocage, ennemis ; aucune stratégie écrite |
| Thonky — Akh Afah Amphitheatre (Hard), Trial Guide | https://www.thonky.com/final-fantasy-xiv/duties/akh-afah-amphitheatre-hard | 2026-12-31 | page non datée (le site liste les objets du patch 7.55) | Déblocage, déroulé du brutal en trois phases |
| Mrhappy — Shiva Extreme Guide (texte de la vidéo) | https://docs.google.com/document/d/1YocVjlu-CJ4mqHuJBgJOXWW4QkdMEFfQgHAfgH8O7gE/ (export texte) | 2026-12-31 | 2.4 (le texte se présente comme le guide du nouveau Primordial du patch 2.4) | Capacités par arme, trois phases, placements |
| Cloud — Cloud's Shiva Guide (ff-mine) | https://cloud7050.github.io/ff-mine/shiva | 2026-12-31 | page modifiée le 2024-02-26 (en-tête HTTP) ; écrite pour l'extrême joué au niveau d'objet minimal, sans l'Écho | Capacités, ordre des événements, placements ; la plus récente des sources de l'extrême |
| Lodestone FR — Base de données d'Éorzéa, les deux défis | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/c38bedcfa46/ , `…/5f786d57228/` | 2026-12-31 | « Version : mise à jour 7.58 » | Nom français, niveau, composition, niveau d'objet du brutal |
| Lodestone FR — notes de patch 2.4, 5.3, 5.4, 6.0 à 7.58 | index : https://fr.finalfantasyxiv.com/lodestone/special/patchnote_log/ | 2026-12-31 | chacune le sien | Ajout du défi (2.4), version irréelle (5.3, retirée en 5.4), aucune refonte ensuite |
| XIVAPI v2, feuilles Action, Status, BNpcName, Quest, ContentFinderCondition, TerritoryType, Map (en, fr) | https://v2.xivapi.com/api/search | 2026-12-31 | 7.58 | Noms français officiels, missions, quêtes, carte |
| Cache du jeu du dépôt : quetes-jeu.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Prérequis des quêtes |

Introuvables ou non lus : Thonky n'a pas de page pour l'extrême (404) ; Guide Strats renvoie « page introuvable » pour ses deux pages ; les vidéos liées par les wikis n'ont pas été regardées ; les wikis Fandom et Icy Veins refusent la lecture automatique.

## amphitheatre-noms

Noms officiels lus dans XIVAPI v2 `[O]`. Les actions de Shiva existent en trois séries qui se suivent : 2451 à 2468, 3037 à 3052 et 21350 à 21371. La première contient tout ce que les guides du brutal décrivent, la deuxième ajoute l'arc (absent du brutal), la troisième date de la version irréelle (patch 5.3) : c'est une déduction, la base ne dit pas quelle série sert à quelle version `[?]`. Le nom français est le même dans les trois séries.

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Shiva | Shiva | BNpcName 2994 |
| ice soldier | soldat de glace | BNpcName 2995 |
| ice boulder | amas de glace | BNpcName 3218 (cinq autres lignes du même nom ; une sixième, 3812, porte « roche glacée ») |
| Frost Blade | Lame glaciale | Action 2451 ; effet Status 526 |
| Frost Staff (action), Frost Brand (effet) | Bâton glacial | Action 2453 ; effet Status 527 |
| Frost Bow | Arc glacial | Action 3037 ; effet Status 528 |
| Icebrand | Épée de glace | Action 2454, 3041 |
| Hailstorm | Averse de grêle | Action 2455, 2456, 3042 |
| Permafrost | Permafrost | Action 2457, 3043 (une ligne sans rapport, 4340, porte « Pergélisol ») |
| Absolute Zero | Zéro absolu | Action 2460, 3046 |
| Dreams of Ice | Illusions glacées | Action 2461, 3050 |
| Icicle Impact | Impact de stalactite | Action 2462, 3051 |
| Heavenly Strike | Frappe céleste | Action 2464, 3048 |
| Glacier Bash | Effondrement de glacier | Action 2465, 3049 |
| Diamond Dust | Poussière de diamant | Action 2442, 2466 |
| Whiteout | Fusion Glaciation | Action 2468, 3052 |
| Glass Dance | Danse de glace | Action 3039 |
| Avalanche | Avalanche | Action 3040 |
| Thin Ice (effet) | Verglas | Status 604 et 911 (une autre ligne, 905, porte « Glaciation » : la base ne dit pas laquelle sert ici `[?]`) |
| Frostbite (effet) | Gelure | Status 268 et suivantes |
| Deep Freeze (effet) | Congélation | Status 487 et suivantes |
| Vulnerability Up (effet) | Vulnérabilité augmentée | Status 64 et suivantes |
| Damage Up (effet) | Bonus de dégâts | Status 61 et suivantes |
| Blunt Resistance Down (effet) | Résistance au contondant réduite | Status 573 et suivantes |
| Slashing Resistance Down (effet) | Résistance au tranchant réduite | Status 572 et suivantes |
| Stun (effet) | Étourdissement | Status 2 |
| Surecast (action de joueur) | Stoïcisme | Action 7559 |
| Arm's Length (action de joueur) | Portée de bras | Action 7548 |

- « Queen of Ice » : Gamer Escape et Thonky nomment ainsi le bonus que Shiva se donne en appelant les soldats. Aucune action de ce nom n'existe dans les données du jeu (recherche `Name~"Queen of Ice"` vide) : la fiche ne le nomme pas.
- « Fusion Glaciation » (*Whiteout*) figure dans la première série d'actions (ligne 2468), mais aucun des trois guides du brutal ne la décrit : la fiche n'en parle que pour l'extrême.
- L'« amas de glace » : la ligne BNpcName qui sert dans ce combat n'est pas identifiée avec certitude `[?]` ; la fiche écrit « un bloc de glace » et donne le nom anglais *Ice Boulder*, que les trois wikis emploient.

Missions `[O]` (XIVAPI ContentFinderCondition, recoupé par le Lodestone et la note de patch 2.4) :

- 79 « l'Amphithéâtre d'Akh Afah (brutal) » (*the Akh Afah Amphitheatre (Hard)*) : niveau 50, niveau d'objet moyen 80, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS). Territoire 377 (`r1fc`).
- 80 « l'Amphithéâtre d'Akh Afah (extrême) » (*the Akh Afah Amphitheatre (Extreme)*) : niveau 50, niveau d'objet moyen 95, 8 joueurs. Territoire 378 (`r1fc_2`).
- Pas de version normale : la recherche `Name~"Akh Afah"` (en et fr) ne rend que ces deux lignes. Pas de version irréelle non plus dans la feuille aujourd'hui : elle a existé au patch 5.3 (« L'Amphithéâtre d'Akh Afah (irréel) », niveau 80, niveau d'objet 430) et a été retirée au patch 5.4, remplacée par « Le Nombril (irréel) » (notes de patch 5.3 et 5.4 `[O]`).
- Aucun des deux territoires ne finit par `_re` (marque d'un combat refait, constatée sur d'autres défis).

Carte `[O]` (XIVAPI Map, ligne 173) : `r1fc/00`, « Amphithéâtre d'Akh Afah », SizeFactor 400, la même pour les deux missions.

Quêtes `[O]` (XIVAPI Quest et cache du jeu) :

- 65620 « Le second avènement » (*The Instruments of Our Deliverance*), niveau 50, épopée (genre « Septième ère astrale »), donnée par Minfilia au Refuge des roches ; prérequis 65618 « Leçon d'éthéritologie » (*A Simple Plan*). Son champ `missions` est vide dans les données : le lien avec le défi vient des wikis (ci-dessous).
- 65625 « Climat d'incertitudes » (*Let Us Cling Together*), niveau 50, épopée, donnée par Alphinaud en Thanalan septentrional ; prérequis 65624 (*The Reason Roaille*). La chaîne des prérequis remonte jusqu'à la quête du brutal : 65625 ← 65624 ← 65623 (*Eyes Unclouded*) ← 65622 (*The Road Less Traveled*) ← 65620. « Climat d'incertitudes » vient donc après la victoire sur Shiva en brutal.
- 65626 « La froideur de la Furie des neiges » (*Drop Dead Shiva*), niveau 50, quête de Primordial, donnée par Urianger au Refuge des sables ; prérequis 65625. Son champ `ouvre_mission` est vide dans les données : le lien avec l'extrême vient des wikis (ci-dessous).

Notes de patch `[O]` (Lodestone FR, lues le 2026-12-31) :

- 2.4 : ajoute les deux défis ; brutal « niveau d'objet requis 80 ou plus », extrême « 95 ou plus », « réservé aux équipes de 8 ».
- 6.0 : l'extrême figure dans une liste de missions où l'on peut désormais obtenir des coffres d'arme ; rien sur le combat.
- 6.01 à 7.58 (toutes les notes de la liste officielle, 49 pages) : le nom « Akh Afah » n'y apparaît pas. Le combat n'a donc pas été refait depuis 2.4, à la différence d'autres défis d'A Realm Reborn.

## amphitheatre-brutal

**Déblocage** `[V]` : CGW, Gamer Escape et Thonky donnent tous trois *The Instruments of Our Deliverance* comme quête qui ouvre le défi ; la page CGW de la quête dit qu'elle ouvre *The Akh Afah Amphitheatre (Hard)*. C'est une quête de l'épopée : Thonky précise que vaincre Shiva en est un des objectifs.

**Les armes** `[V]` (CGW, Gamer Escape, Thonky). Shiva change d'arme tout au long du combat, en s'élevant un peu dans les airs (Gamer Escape) ; chaque arme a ses attaques. En brutal : un bâton, une épée avec un bouclier, et des moments sans arme (CGW compte trois postures, Gamer Escape deux armes : c'est la même chose). Gamer Escape dit qu'elle alterne en commençant par le bâton.

**Bâton** `[V]` :

- *Hailstorm* : cercles sur plusieurs joueurs au hasard (CGW, Gamer Escape), qui suivent ces joueurs (Thonky). S'écarter les uns des autres pour que les cercles ne se recouvrent pas. Lancée dès qu'elle prend le bâton (Gamer Escape).
- *Absolute Zero* : dégâts sur tout le groupe (CGW, Thonky), sans avertissement au sol (CGW).

**Sans arme** :

- *Icicle Impact* `[V]` : cinq grands cercles au sol, un au centre et quatre autour (Thonky) ; quatre endroits sûrs à 90 degrés les uns des autres (CGW), le long du bord, entre les cercles (Gamer Escape, Thonky). Être touché pose *Vulnerability Up* (CGW, Gamer Escape). Aucune source ne dit si les quatre cercles du pourtour sont aux points cardinaux ou en diagonale `[?]`.
- Ses coups ordinaires, sans arme, touchent aussi un peu autour de leur cible : la tourner dos au groupe `[R]` (CGW seul).
- *Dreams of Ice* `[V]` : elle se donne un bonus de dégâts permanent qui se cumule (CGW, Gamer Escape, Thonky) ; plafonne à 16 cumuls en brutal, « presque jamais un problème » `[R]` (CGW).

**Épée et bouclier** `[V]` :

- *Icebrand* : coup en cône sur le tank, sans avertissement, dès qu'elle prend l'épée (CGW, Gamer Escape). Le tank la tourne dos au groupe, les autres ne se tiennent pas devant elle (CGW, Gamer Escape, Thonky). En brutal ce coup ne se partage pas (CGW). CGW ajoute qu'il met K.-O. d'un coup un soigneur ou un DPS `[R]` ; Gamer Escape parle de dégâts « modérés » : divergence, la fiche dit seulement de ne pas être devant.
- *Heavenly Strike* : léger recul depuis la position de Shiva, peu de dégâts (CGW, Gamer Escape, Thonky) ; *Surecast* ou *Arm's Length* l'annule `[R]` (CGW).
- *Glacier Bash* : cône devant elle, avec barre d'incantation, gros dégâts et étourdissement ; passer derrière elle (CGW, Thonky). Gamer Escape ne la cite pas.

**Les soldats** `[V]` : Shiva va au centre et fait apparaître quatre *Ice Soldiers* (CGW, Gamer Escape, Thonky), vers 65 % de sa vie `[R]` (Thonky seul). Les tanks les prennent et les regroupent, le groupe les tue (CGW) ; Gamer Escape confie les soldats au second tank pour que le premier garde Shiva tournée dos au groupe. Shiva continue d'attaquer et prend l'épée au début de ce moment (Gamer Escape) : attention à *Icebrand* (CGW, Gamer Escape). Quand les soldats sont morts ou qu'assez de temps a passé, elle gèle tout le monde (*Deep Freeze*) puis lance *Diamond Dust*, dégâts sur tout le groupe (CGW, Gamer Escape). S'il reste un soldat en vie, l'équipe est mise K.-O. (CGW, Gamer Escape) ; Thonky dit seulement que tuer les soldats réduit les dégâts : divergence, la fiche retient qu'il faut les tuer tous.

**Après la Poussière de diamant** `[V]` :

- Le bord de l'arène : le toucher enferme le joueur dans un bloc de glace (*Ice Boulder*) (CGW, Gamer Escape, Thonky), pour 20 secondes, avec des dégâts (Gamer Escape) et *Vulnerability Up* (Thonky). Les autres le libèrent plus tôt en détruisant le bloc (les trois). Le bord est marqué par un anneau bleu plus clair `[R]` (Gamer Escape).
- *Permafrost* : le sol gèle un moment ; tout le monde reçoit *Thin Ice* (les trois) et glisse loin au moindre pas, peut-être jusqu'au bord (CGW, Gamer Escape ; Thonky dit seulement que le sol est glissant). Ne pas bouger tant que le sol est gelé (CGW, Gamer Escape). S'y ajoutent des dégâts qui durent : *Frostbite* (Thonky), 50 secondes (Gamer Escape). Après chaque *Permafrost*, Shiva relance *Dreams of Ice* `[R]` (CGW).
- *Icicle Impact*, seconde forme : les cercles apparaissent l'un après l'autre (les trois) et finissent par couvrir l'arène (CGW, Gamer Escape) ; neuf cercles, milieu et pourtour (CGW) ; un anneau de cercles puis un au centre (Gamer Escape). Parade : attendre que le premier cercle soit tombé et entrer à sa place (les trois le disent, chacun à sa façon : CGW part du dernier cercle apparu, Gamer Escape du centre, qui est ce dernier cercle, Thonky de près du premier). Thonky écrit que les cercles « peuvent » apparaître ainsi : l'ancienne forme reste possible `[R]`.

## amphitheatre-extreme

Sources : CGW et Mrhappy (2014), très proches l'un de l'autre et comptés comme une seule source, et le guide de Cloud (2024), indépendant et plus récent. Un fait est `[V]` quand Cloud et l'un des deux autres le disent.

**Déblocage** `[V]` : CGW et Gamer Escape donnent *Drop Dead Shiva* comme quête qui ouvre l'extrême ; la page CGW de la quête la dit donnée par Urianger aux *Waking Sands* et précédée de *Let Us Cling Together*, ce que les données du jeu confirment (prérequis 65625).

**Placement de base** `[V]` : Shiva au centre de l'arène (les trois), tournée vers le nord (Mrhappy), le groupe regroupé derrière elle sans se coller (Mrhappy, Cloud). Rester près du centre rend tout le reste plus simple (Cloud). Elle change d'arme en s'élevant un instant : il faut réagir pendant ce geste, avant que l'arme soit sortie (Cloud) `[R]`.

**Deux tanks, un par arme** `[V]` : avec l'épée, les coups de Shiva posent *Blunt Resistance Down* sur sa cible, qui encaisse alors plus fort les coups du bâton ; avec le bâton, *Slashing Resistance Down*, qui rend plus fort les coups de l'épée (les trois). On désigne donc un tank pour l'épée et un pour le bâton (les trois). En première partie les armes durent trop peu pour qu'un échange soit nécessaire (Cloud ; Mrhappy : possible de laisser le tank de l'épée tout tenir pendant les deux premières phases). Dans la dernière partie on échange selon l'arme (Cloud).

**Épée** `[V]` :

- *Icebrand* : dès qu'elle prend l'épée, cône dont les dégâts, très lourds, se partagent entre tous ceux qu'il touche : tout le groupe doit être dedans (les trois). Le tank tourne Shiva vers le groupe (CGW, Mrhappy) ou la traverse pour rejoindre le groupe (Cloud), puis reprend sa place.
- *Heavenly Strike* : recul (les trois), qui touche tout le groupe (Cloud) ; aucune source de l'extrême ne le dit faible. Près du centre, il ne pousse pas jusqu'au bord (Cloud) `[R]`.
- *Glacier Bash* : cône devant elle, avec barre d'incantation, étourdit ; le tank l'évite en traversant Shiva (les trois).
- *Whiteout* : anneau sans avertissement qui frappe toute la salle sauf tout près d'elle (les trois) ; sans danger si l'on reste groupé près d'elle (Mrhappy, Cloud). Le cercle dessiné au centre de l'arène en donne à peu près la limite (Cloud) `[R]`.

**Bâton** `[V]` :

- *Hailstorm* : marques sur plusieurs joueurs (quatre d'après Cloud), dégâts autour de chacun. S'écarter dès qu'elle prend le bâton, sans attendre de voir les marques (les trois).
- *Absolute Zero* : dégâts sur tout le groupe (les trois), plusieurs fois (Mrhappy, Cloud).

**Sans arme** `[V]` : entre deux armes, *Dreams of Ice* (bonus de dégâts permanent qui se cumule) et *Icicle Impact* (cercles au sol, puis stalactites ; être touché pose *Vulnerability Up*) (les trois).

**Première partie, de 100 % à 80 % environ** : épée, bâton et sans arme seulement (les trois) ; ordre des deux armes au hasard (Mrhappy, Cloud). Dessin d'*Icicle Impact* à ce moment : Mrhappy décrit un cercle au centre toujours touché et, sur le pourtour, un emplacement laissé libre au hasard ; Cloud décrit cinq cercles dont le centre, puis trois autres l'un après l'autre, ne laissant qu'un endroit sûr, et conseille d'attendre au centre que tous les cercles soient apparus avant de bouger. Les deux descriptions s'accordent sur un seul endroit sûr, sur le pourtour ; le détail diffère `[R]`. Mrhappy ajoute qu'un joueur qui ne trouve pas l'endroit sûr peut rester au centre et n'encaisser qu'un seul impact `[R]`.

**Les soldats, vers 80 %** `[V]` : Shiva revient au centre, fait apparaître quatre *Ice Soldiers* et prend l'épée (les trois). Le tank du bâton (le second) les regroupe près du centre, les DPS les tuent (les trois) avec leurs attaques de zone (CGW, Mrhappy). *Icebrand* part peu après leur apparition : rester groupés pour le partager (Mrhappy, Cloud). Après une minute environ (les trois), ou vers 70 % de la vie de Shiva (Mrhappy ; CGW fait commencer sa dernière phase à 70 %), Shiva disparaît, gèle le groupe et lance *Diamond Dust* : s'il reste un soldat en vie, l'équipe est mise K.-O. (les trois). Elle reparaît sur le tank principal : il se tient au centre pour qu'elle y revienne `[R]` (Cloud).

**Dernière partie** :

- Le bord de l'arène enferme dans un bloc de glace (*Ice Boulder*), qui inflige des dégâts ; les autres libèrent le joueur en détruisant le bloc `[V]` (les trois).
- *Permafrost* `[V]` : le sol devient glissant, tout le monde reçoit *Thin Ice* et des dégâts qui durent ; au moindre pas on glisse en ligne droite, souvent jusqu'au bord. S'arrêter aussitôt et ne plus bouger (les trois) ; la glissade est en ligne droite (Cloud) ; on peut continuer d'attaquer (Mrhappy). Pendant l'incantation le sol prend l'aspect d'un tourbillon (Cloud) `[R]`. Moment variable, souvent vers la fin d'une arme (Cloud), toutes les 30 à 50 secondes (Mrhappy).
- *Icicle Impact* en deux temps `[V]` (« Icicle (Staff) » ou « (Sword) » chez Mrhappy, « Double » chez Cloud) : quatre cercles sur le pourtour, puis, quand ils sont tombés, cinq autres dont le centre. Rester au centre pour le premier temps ; pour le second, aller là où les premiers cercles viennent de tomber (Mrhappy ; cohérent avec le dessin de Cloud). Les endroits sûrs sont soit aux points cardinaux, soit en diagonale (Mrhappy). Shiva prend le bâton ou l'épée avant le second temps (les deux).
  - Avec le bâton : *Hailstorm* tombe en même temps que le second temps ; se répartir à deux par emplacement sûr, l'un près du centre, l'autre près du bord (Mrhappy) ; celui qui arrive le premier va au fond, près du bord (Cloud).
  - Avec l'épée : *Icebrand* part au début du second temps ; rester groupés pour le partager, puis seulement courir (les deux).
- *Icicle Impact* en ronde `[V]` (« Icicle (Bow) » chez Mrhappy, « Loop » chez Cloud) : les cercles apparaissent l'un après l'autre, le centre d'abord, puis le pourtour en tournant dans un sens ou dans l'autre. Mrhappy : aller là où apparaîtra le dernier cercle, puis revenir au centre dès que le centre a été frappé. Toujours suivi de l'arc (les deux).
- **Arc** `[V]`, seulement dans cette partie (les trois). Avec l'arc, ses coups ordinaires semblent plus forts (CGW, Mrhappy, soit une seule source `[R]`), plus rapides (Mrhappy) et sont plus souvent critiques (Mrhappy, Cloud) :
  - *Glass Dance* : dès qu'elle prend l'arc, cône de 270 degrés autour d'elle ; seul l'arrière est sûr, tout le groupe passe derrière elle (les trois). Assez fort pour mettre K.-O. d'un coup un joueur qui n'est pas tank (Cloud). Elle ne se tourne pas : elle garde l'orientation qu'elle avait en prenant l'arc (Cloud) `[R]`.
  - *Avalanche* : une vingtaine de secondes après, une marque sur un joueur au hasard, puis une attaque en ligne qui le repousse très loin, lui et ceux qui sont près de lui (les trois). Avant, le tank amène Shiva près du bord nord (CGW, Mrhappy ; Cloud dit « sur C », un repère qu'il ne situe pas), tournée vers l'extérieur (Cloud) ; le joueur marqué reste derrière elle, les autres s'écartent de lui : il est repoussé sans atteindre le bord (les trois ; CGW place les autres devant Shiva, Mrhappy et Cloud disent seulement qu'ils s'écartent). Ensuite le tank ramène Shiva au centre (Mrhappy, Cloud). Le tank qui tient Shiva peut être marqué : il va alors à la place prévue pour le joueur marqué, puis reprend Shiva `[R]` (Mrhappy, qui cite aussi des actions de tank aujourd'hui disparues). *Surecast* ou *Arm's Length* annule le recul d'après CGW ; Cloud prévient que ce n'est pas fiable, l'effet devant être posé très tôt : divergence `[?]`.
- Ordre `[V]` : la dernière partie commence par *Icicle Impact* en deux temps avec le bâton, puis la ronde et l'arc ; ensuite deux temps avec l'épée ou le bâton, au hasard, puis de nouveau la ronde et l'arc, et ainsi de suite (les trois).
- Limite de temps `[V]` : le bonus de dégâts de Shiva monte à chaque changement d'arme ; à 11 cumuls elle disparaît, gèle le groupe et lance une dernière *Diamond Dust* qui met toute l'équipe K.-O. (CGW) ; Cloud situe cette limite vers 11 minutes de combat.
