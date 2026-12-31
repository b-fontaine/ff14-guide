# Sources — fiche d'instance : La Lisière de ronces (Moggle Mog XII)

Compilé le 2026-12-31, état du jeu : patch 7.58 (Dawntrail). Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

Deux combats très différents portent ce nom. La version brutale a été refaite au patch 6.2 (août 2022) : seules les sources mises à jour depuis valent pour elle. La version extrême n'a pas changé depuis le patch 2.2 (2014) ; ses guides datent de cette époque et aucun ne dit avoir été revérifié au patch 7.58. Les conseils datés (actions de joueur disparues comme Virus ou la Posture du clerc, équipement à réunir) ne sont pas repris dans la fiche.

## sources-lues

| Source | URL | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Lodestone FR — notes de la mise à jour 6.2 | https://fr.finalfantasyxiv.com/lodestone/topics/detail/a27397a0b77648a667bd6f7693ea6846f3d15999/ | 2026-12-31 | 6.2 | « La Lisière de ronces (brutal) : les mécaniques de combat ont été ajustées. » Rien sur l'extrême |
| CGW — Patch 6.2 | https://ffxiv.consolegameswiki.com/wiki/Patch_6.2 (lu en texte brut, `action=raw`) | 2026-12-31 | 6.2 | « Revamped duty: Thornmarch (Hard). Extreme will remain unchanged. » |
| CGW — Thornmarch (Hard) | https://ffxiv.consolegameswiki.com/wiki/Thornmarch_(Hard) (`action=raw`) | 2026-12-31 | se dit à jour du patch 6.2 | Déroulé complet du combat refait, en deux phases et trois « décrets » |
| TheGamer — How To Defeat King Mog In Final Fantasy XIV | https://www.thegamer.com/final-fantasy-14-thornmarch-hard-king-moogle-walkthrough-guide/ | 2026-12-31 | mis à jour le 2022-09-09, « completely reworked » au patch 6.2 | Déblocage, quatre vagues, trois décrets |
| Thonky — Thornmarch (Hard), Trial Guide | https://www.thonky.com/final-fantasy-xiv/duties/thornmarch-hard | 2026-12-31 | page non datée ; décrit le combat refait (qu'elle date, à tort semble-t-il, du patch 6.1) | Déroulé du brutal, attaque par attaque |
| CGW — Thornmarch (Extreme) | https://ffxiv.consolegameswiki.com/wiki/Thornmarch_(Extreme) (`action=raw`) | 2026-12-31 | non daté (combat de 2.2) | Les sept Mogs, leurs combinaisons, quatre phases, conseils |
| FFXIV Guild — FFXIV Good King Moggle Mog (Thornmarch) Extreme Guide | https://ffxivguild.com/ffxiv-good-king-moggle-mog-xii-extreme-mode-em-guide/ et `…/2/` | 2026-12-31 | publié le 2014-04-05, modifié le 2018-04-13 | Mécanique centrale, combinaisons, trois phases |
| FFXIV Info — Thornmarch (Extreme) Trial | https://www.ffxivinfo.com/thornmarch-extreme | 2026-12-31 | non daté (combat de 2.2) | Mécanique centrale, quatre phases ; noms d'attaques approximatifs |
| CGW — You Have Selected Regicide, The King Lives | https://ffxiv.consolegameswiki.com/wiki/You_Have_Selected_Regicide , `…/The_King_Lives` (`action=raw`) | 2026-12-31 | 2.1 / 2.2 (infobox) | Quêtes de déblocage, donneur, quête précédente |
| Gamer Escape — Thornmarch (Hard), Thornmarch (Extreme) | https://ffxiv.gamerescape.com/wiki/Thornmarch_(Hard) , `…_(Extreme)` (`action=raw`) | 2026-12-31 | 2.1 / 2.2 (infobox) | Quêtes de déblocage, composition, ennemis ; la stratégie du brutal est celle d'avant la refonte (non retenue), aucune stratégie écrite pour l'extrême |
| Siliconera — How to Unlock Thornmarch Hard and Extreme in FFXIV | https://www.siliconera.com/how-to-unlock-thornmarch-hard-and-extreme-in-ffxiv/ | 2026-12-31 | 2024 (annonce Dawntrail à venir) | « There is no Normal version of this fight » ; déblocages |
| FandomSpot — FFXIV: How To Unlock Thornmarch (Extreme) | https://www.fandomspot.com/ffxiv-unlock-thornmarch-extreme/ | 2026-12-31 | non daté | Déblocage de l'extrême, pas à pas |
| Lodestone FR — Base de données d'Éorzéa, les deux défis | https://fr.finalfantasyxiv.com/lodestone/playguide/db/duty/6a88aecaec1/ , `…/b7c47c44490/` | 2026-12-31 | « Version : mise à jour 7.58 » | Noms français, niveau 50, catégorie Défis |
| XIVAPI v2, feuilles Action, Status, BNpcName, Quest, ContentFinderCondition, Map, PlaceName, TerritoryType (en, fr) | https://v2.xivapi.com/api/search et `/api/sheet/…` | 2026-12-31 | 7.58 | Noms français officiels, missions, carte, forme des attaques |
| Cache du jeu du dépôt : quetes-jeu.json, missions.json | data/cache/ (tiré de XIVAPI) | 2026-12-31 | 7.58 | Prérequis des quêtes, mission ouverte |

Lus mais non retenus : FFXIV Info « Thornmarch (Hard) Trial » (https://www.ffxivinfo.com/thornmarch-hard) et la stratégie de Gamer Escape pour le brutal décrivent le combat d'avant le patch 6.2 (ordre de mise à mort des Mogs, Pompon explosif à interrompre) : rien n'en est repris. Illisibles : Fanbyte (accès refusé), les pages Guide Strats et Guildwork (pages introuvables), les wikis Fandom (protégés contre la lecture automatique). Non lues : les vidéos liées par les wikis.

## lisiere-noms

Noms officiels lus dans XIVAPI v2 `[O]`.

Lieu et ennemis :

| Anglais | Français | Feuille, ligne |
|---|---|---|
| Thornmarch | Lisière de ronces | PlaceName 360 |
| Good King Moggle Mog XII | Moggle Mog XII | BNpcName 725, 2752 |
| Whiskerwall Kupdi Koop | Kupdi Koop le moustachu | BNpcName 718 |
| Ruffletuft Kupta Kapa | Kupta Kapa l'ébouriffé | BNpcName 719 |
| Furryfoot Kupli Kipp | Kupli Kipp pieds-poilus | BNpcName 720 |
| Woolywart Kupqu Kogi | Kupqu Kogi le laineux | BNpcName 721 |
| Pukla Puki the Pomburner | Pukla Puki brûle-pompons | BNpcName 722 |
| Puksi Piko the Shaggysong | Puksi Piko le hirsute | BNpcName 723 |
| Pukna Pako the Tailturner | Pukna Pako tourne-queue | BNpcName 724 |

Les sept gardes s'appellent ensemble *Mogglesguard* dans les sources anglaises ; aucun nom français du groupe n'a été lu dans les données : la fiche écrit « les sept Mogs de la garde » ou « les gardes » `[?]` pour le nom collectif. Chacun porte l'arme d'un job, ce qui le rend reconnaissable `[V]` (CGW, TheGamer, FFXIV Guild) : Kupdi Koop épée et bouclier (paladin), Kupta Kapa hache (guerrier), Kupli Kipp mage blanc, Kupqu Kogi arc (archer), Pukla Puki mage noir, Puksi Piko harpe (barde), Pukna Pako dagues (surineur).

Actions de la version brutale refaite `[O]` (lignes 29188 à 29217, qui se suivent ; même territoire `f1fa_re`) :

| Anglais | Français | Ligne | Forme lue dans les données |
|---|---|---|---|
| Good King's Decree | Ordre du Mognarque | 29188-29190 | incantation de 4 s |
| Mograin of Death | Pluie mog mortelle | 29191, 29192 | cercle de rayon 6 |
| Pom Meteor | Pompon météorique | 29193 | |
| Explosion / Big Explosion | Explosion / Grosse explosion | 29194, 29195 | rayon 5 / rayon 40 |
| Moogle-Go-Round | Ronde mog | 29196, 29197 | cercle de rayon 20, incantation de 9 s |
| Mog Comet | Comète mog | 29198, 29199 | cercle de rayon 6 |
| Pom Stone III | Pompon méga-terrestre | 29200-29202, 29619 | cercle de rayon 10 ; couronnes jusqu'à 20 et jusqu'à 30 |
| Mog Stone IV | Pompon giga-terrestre | 29203, 29204 | cercle de rayon 6 |
| Twin Pom Meteor | Pompon double météorique | 29205, 29206 | cercle de rayon 6 |
| Pom Bog | Pompon marécageux | 29207 | cercle de rayon 8 |
| Mog Creation | Monarchie absolue | 29208 | bande de largeur 10, longueur 50 |
| 1000-kuponze Charge | Décharge de 1000 Mogs | 29209 | une cible |
| Pom Holy | Pompon miraculeux | 29210, 29211 | toute l'arène |
| Pom Cure | Pompon soignant | 29212 | une cible |
| Moggleday Night Fever | Fièvre du Mog du soir | 29213 | portée 30 |
| Moogle Thrust | Transpercement mog | 29214 | une cible |
| 1000-kuponze Swipe | Fauche de 100 Mogs | 29215 | portée 20 |
| Spinning Mogshield | Bouclier mog tournoyant | 29216 | cercle de rayon 6 |
| Memento Moogle | Mémento mog | 29217 | toute l'arène |
| Rhythmetic Fever (effet) | Fièvre | Status 3080 : « Impossible de s'arrêter de danser en état fiévreux. Des dégâts périodiques sont subis. » |

- « Fauche de 100 Mogs » : c'est bien le nom français que les données donnent à la ligne 29215, dont le nom anglais est *1000-kuponze Swipe* (la ligne 2050, de l'extrême, porte « Fauche de 1000 Mogs »). La fiche reprend le nom des données tel quel.
- Les rayons sont ceux des données, en unités du jeu ; les données ne disent pas le rayon de l'arène. La forme (cercle, couronne, bande) se déduit du champ `CastType`, dont le sens n'est documenté par aucune source lue `[?]` : la fiche ne s'en sert que là où les guides décrivent la même forme.

Actions et effets de la version extrême `[O]` (lignes 2050 à 2072, 2121, 2166, 2185 ; les lignes 1613 à 1634 portent les mêmes noms et datent de l'ancien brutal) :

| Anglais | Français | Ligne | Remarque |
|---|---|---|---|
| 1000-kuponze Swipe | Fauche de 1000 Mogs | Action 2050 | portée 30, incantation de 3 s |
| Moogle-Go-Round | Ronde mog | Action 2051 | toute l'arène, incantation de 8 s |
| Stifling Mogdark / Searing Moglight | Ombre de mog / Lumière mog | Action 2052, 2054 | |
| Pom Flare | Pompon explosif | Action 2055 | incantation de 8 s |
| Pom Meteor | Pompon météorique | Action 2056 | cercle de rayon 8 |
| Pom Cure | Pompon soignant | Action 2058 | |
| Pom Holy | Pompon miraculeux | Action 2059 | toute l'arène, incantation de 8 s |
| Mog Anthem | Hymne à la Mog | Action 2060 | |
| Moogle Eye Shot | Œil de Mog | Action 2061 | |
| Mograin of Death | Pluie mog mortelle | Action 2062 | cercle de rayon 6 |
| Delta Mog Attack | Attaque delta mog | Action 2063, 2064, 2185 | |
| Mog Creation | Monarchie absolue | Action 2068 | bande de largeur 10 |
| Mooglesse Oblige | Moglesse oblige | Action 2069 | aucune source lue ne dit à quoi ce nom correspond |
| Royal Rouse | Méga mogtivation | Action 2071 | portée 15 autour du lanceur |
| Mog Meteor | Météore mog | Action 2072, 2166 | toute l'arène, incantation de 5 s |
| Memento Moogle | Mémento mog | Action 2121 | toute l'arène, incantation de 35 s |
| Pombination (effet) | Mogtimisation | Status 470 : « L'union des Mogs fait la force, et rend inefficaces Entrave et Silence. » |
| Moglight Resistance Down (effet) | Nyctophobie mog | Status 471 : « Une peur panique du noir amplifie les dégâts de l'Ombre de mog. » |
| Mogdark Resistance Down (effet) | Photophobie mog | Status 472 : « Une peur panique de la lumière amplifie les dégâts de la Lumière mog. » |
| Bemoggled (effet) | Tournis mog | Status 473 : « Une peur panique des rotations amplifie les dégâts de la Ronde mog. » |
| Royal Rouse (effet) | Mogtivation | Status 474 : « Le roi motive ses troupes. Les dégâts infligés et le potentiel curatif des soins sont augmentés. » |
| Esuna (action de soigneur) | Guérison | Action 7568 |
| Provoke (action de tank) | Provocation | Action 7533 |

- Les guides de l'extrême nomment souvent les attaques d'après les actions de joueur qui leur ressemblent (« Holmgang », « Overpower », « Holy », « Flare », « Charm », « Rain of Death ») : la fiche n'emploie un nom officiel que là où la correspondance est sûre (Pompon explosif, Pompon miraculeux, Ronde mog, Pluie mog mortelle, Attaque delta mog, Météore mog, Mémento mog, Monarchie absolue), et décrit le reste sans le nommer.
- Le nom de l'effet posé par l'enchaînement du Mog paladin n'a pas été identifié dans les données `[?]` : la fiche le décrit (« enchaîné sur place ») sans le nommer.

Missions `[O]` (XIVAPI ContentFinderCondition, recoupé par le Lodestone) :

- 66 « la Lisière de ronces (brutal) » (*Thornmarch (Hard)*) : niveau 50, niveau d'objet moyen 54, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS) ; territoire 1067, `f1fa_re`.
- 67 « la Lisière de ronces (extrême) » (*Thornmarch (Extreme)*) : niveau 50, niveau d'objet moyen 80, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS) ; territoire 364, `f1fa_2`.
- Il n'existe pas de version normale `[V]` : la recherche `Name@en~"Thornmarch"` dans ContentFinderCondition ne rend que ces deux lignes `[O]` ; Siliconera : « There is no Normal version of this fight » `[R]` ; la page CGW « Thornmarch » redirige vers « Thornmarch (Hard) ».

Carte `[O]` (XIVAPI Map, ligne 36) : `f1fa/00`, « Lisière de ronces », SizeFactor 400, la même pour les deux missions.

Quêtes `[O]` (XIVAPI Quest et cache du jeu) :

- 66725 « Le retour du bon roi » (*Hail to the King, Kupo*), niveau 50, genre « Chroniques de la 7e ère astrale » (la suite de l'épopée de A Realm Reborn), Gridania.
- 66726 « Régicide » (*You Have Selected Regicide*), niveau 50, même genre, Gridania, prérequis 66725. Son champ `ouvre_mission` est vide dans les données : le lien avec le défi vient des wikis (ci-dessous).
- 66727 « Un mauvais pressentiment » (*On the Properties of Primals*), niveau 50, même genre, prérequis 66726 : la quête qui suit dans l'épopée.
- 66948 « Le roi est mort, vive le roi ! » (*The King Lives*), niveau 50, genre « Primordiaux (A Realm Reborn) », Refuge des sables, prérequis 66727 ; ouvre « la Lisière de ronces (extrême) ».

## lisiere-brutal

La Lisière de ronces (brutal) (*Thornmarch (Hard)*), mission 66 : niveau 50, niveau d'objet moyen 54, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS) `[O]` (Lodestone, XIVAPI).

- Refonte : « les mécaniques de combat ont été ajustées » au patch 6.2 `[O]` (notes de mise à jour) ; le combat a été entièrement refait, l'extrême restant tel quel `[V]` (CGW Patch 6.2 et page du défi ; TheGamer : « completely reworked »). Le territoire de la mission s'appelle désormais `f1fa_re` `[O]`. Thonky date la refonte du patch 6.1 `[?]` (contredit par les notes officielles).
- Déblocage : quête d'épopée *You Have Selected Regicide* (« Régicide »), donnée par E-Sumi-Yan à Gridania (*Old Gridania*) `[V]` (CGW `req-quest` et page de la quête : « type = main scenario », « unlocks : Thornmarch (Hard) » ; TheGamer ; Thonky ; Gamer Escape `Unlock Quest`). La quête est dans les « Chroniques de la 7e ère astrale », la suite de l'épopée après la fin de A Realm Reborn, et la quête d'épopée suivante l'exige `[O]` (voir lisiere-noms) : le défi est sur le chemin de l'épopée. CGW : c'est le premier combat à 8 joueurs obligatoire que rencontre un nouveau joueur `[R]`.
- Malgré le mot « brutal », le défi n'est pas plus difficile qu'un autre défi de l'épopée `[R]` (CGW, page de la quête).
- Renforts : les infobox de CGW et de Gamer Escape n'en mentionnent pas `[?]` (argument par le silence ; la fiche n'en déclare pas).
- Plusieurs adversaires à la fois : le combat oppose le groupe aux sept Mogs de la garde, par vagues, puis à Moggle Mog XII seul `[V]` (CGW, TheGamer, Thonky).
- Ordre : dans la première partie, les Mogs arrivent par vagues, la suivante quand la précédente est vaincue `[V]` (CGW : « immediately after Kupdi Koop is defeated » ; TheGamer : « after defeating him, the next Mogglesguard will spawn » ; Thonky). Il n'y a plus d'ordre imposé à respecter `[R]` (Thonky : « the moogles no longer need to be defeated in a specific order »). Seul conseil d'ordre lu : dans la troisième vague, vaincre d'abord le mage blanc, qui soigne le barde avec Pompon soignant (*Pom Cure*) `[R]` (TheGamer ; CGW confirme que Kupli Kipp se sert de *Pom Cure*).
- Vague 1, Kupdi Koop (épée et bouclier) : Bouclier mog tournoyant (*Spinning Mogshield*), un cercle autour de lui `[V]` (CGW : « point-blank AoE » ; TheGamer ; Thonky). Selon TheGamer, il pose un effet qui augmente les dégâts subis `[R]`.
- Vague 2, Kupta Kapa (hache) et Kupqu Kogi (arc) : Fauche de 100 Mogs (*1000-kuponze Swipe*), un cône devant Kupta Kapa `[V]` (CGW : « cone frontal AoE » ; TheGamer ; Thonky : cône visant un joueur au hasard). Pluie mog mortelle (*Mograin of Death*) : un cercle marque les joueurs et les suit ; s'écarter les uns des autres pour que les cercles ne se recouvrent pas `[V]` (CGW : « cast on every player, who should spread out » ; Thonky : « marks all players » ; TheGamer ne parle que d'un seul joueur marqué `[?]`).
- Vague 3, Puksi Piko (harpe) et Kupli Kipp (mage blanc) : Fièvre du Mog du soir (*Moggleday Night Fever*), un large cône ; touché, on porte Fièvre (*Rhythmetic Fever*) : on danse sans pouvoir rien faire et on subit des dégâts quelques secondes `[V]` (TheGamer, Thonky ; description officielle de l'effet). CGW parle d'une ligne `[?]` et attribue la danse à *Pom Holy* (non repris). Pompon miraculeux (*Pom Holy*) : des dégâts à soigner `[V]` (TheGamer : « heal through the damage » ; Thonky). Portée : tout le groupe pour Thonky (« damages all players ») et d'après les données (portée 50) ; une zone autour du mage blanc pour TheGamer (« in an area around itself ») et CGW (« a small damage AoE ») `[?]` (divergence : la fiche dit « les joueurs autour de lui, et tout le groupe d'après un guide »).
- Vague 4, Pukna Pako (dagues) et Pukla Puki (mage noir) : Pompon météorique (*Pom Meteor*) fait apparaître quatre cercles où tombent des météores en forme de tête de Mog ; il faut un joueur dans chaque cercle, sinon le météore touche le sol et blesse tout le groupe `[V]` (CGW, TheGamer, Thonky). Un cercle occupé brille davantage `[R]` (Thonky). Aucune source ne situe les quatre cercles. Transpercement mog (*Moogle Thrust*) : une attaque très forte sur le tank qui tient Pukna Pako `[V]` (CGW : « tankbuster » ; TheGamer ; Thonky).
- Arrivée du roi : les sept Mogs vaincus se relèvent, on ne peut plus les cibler, et ils appellent Moggle Mog XII, qui lance Mémento mog (*Memento Moogle*) : de gros dégâts sur tout le groupe, impossibles à éviter `[V]` (CGW, Thonky).
- Seconde partie : seul le roi peut être attaqué ; le vaincre termine le défi `[V]` (CGW, TheGamer, Thonky). Avec Ordre du Mognarque (*Good King's Decree*), il rappelle quelques gardes, qui refont leurs attaques de la première partie et quelques nouvelles `[V]`. CGW et TheGamer comptent trois ordres, toujours dans le même ordre, puis le cycle recommence `[V]` ; Thonky décrit les mêmes attaques sans les ranger.
- Premier ordre : Pukna Pako et Kupqu Kogi `[V]` (CGW, TheGamer). Pompon marécageux (*Pom Bog*) laisse une flaque de poison au centre de l'arène `[V]` (CGW : « in the middle of the arena » ; TheGamer : « in the center » ; Thonky : « leaves a large poison puddle »). Le roi lance Pompon giga-terrestre (*Mog Stone IV*), une marque de regroupement : les joueurs se serrent sur le joueur marqué pour partager les dégâts `[V]` (CGW : « a stack marker » ; TheGamer ; Thonky). Thonky parle de deux joueurs marqués, qui ne doivent pas se tenir l'un près de l'autre, chacun rejoint par au moins un autre joueur `[?]` (divergence sur le nombre : la fiche dit « un joueur (deux, d'après un guide) » et reprend la consigne de Thonky pour le cas où il y en a deux). Pluie mog mortelle fait partie de cet ordre `[V]` (CGW, TheGamer) ; qu'elle vienne après le regroupement et oblige à s'écarter de nouveau ne vient que de CGW `[R]` (« be prepared to spread out afterwards ») ; TheGamer ne parle là encore que d'un joueur visé `[?]`. Puis Pompon miraculeux `[R]` (CGW).
- Deuxième ordre : Kupdi Koop, Puksi Piko et Kupta Kapa `[V]` (CGW, TheGamer). Ronde mog (*Moogle-Go-Round*) : plusieurs très grands cercles s'allument l'un après l'autre et finissent par couvrir toute l'arène ; éviter le premier cercle, puis, dès qu'il a frappé, passer là où il était `[V]` ; attendre pour cela dans le dernier cercle apparu `[R]` (Thonky seul ; CGW dit de se tenir sur le Mog qui incante ensuite, puis d'aller sur le roi quand il a fini : les trois phrases ne se recouvrent pas exactement). Citations (CGW : « stay on the Moogle who begins casting next, then move to the King when he finishes casting » ; TheGamer : « avoid the first AoE, then move into where it previously was » ; Thonky : « move into the last circle marker to appear, then when the neighboring circle disappears, move into the area where it was »). Qui lance les cercles : le roi et deux gardes pour CGW, les trois gardes pour TheGamer `[?]`. Aucune source ne situe les cercles. Juste après, Puksi Piko lance Fièvre du Mog du soir sur l'endroit sûr : en sortir `[V]` (CGW, TheGamer). Puis Pompon double météorique (*Twin Pom Meteor*) : une marque de regroupement sur un tank ; les deux tanks se mettent ensemble pour partager le coup `[V]` (CGW, TheGamer, Thonky) ; les autres joueurs restent hors de la marque `[R]` (Thonky seul). Puis Pompon miraculeux `[R]` (CGW).
- Troisième ordre : Kupli Kipp et Pukla Puki `[V]` (CGW, TheGamer). Pompon météorique revient : un joueur dans chaque cercle `[V]`. Entre-temps le roi lance Comète mog (*Mog Comet*) : des cercles poursuivent des joueurs pris au hasard ; ceux-ci s'éloignent des autres, puis on revient occuper les cercles des météores `[V]` (CGW, Thonky). Pompon méga-terrestre (*Pom Stone III*) : d'abord un cercle au centre et une couronne au bord, puis la couronne laissée libre entre les deux ; attendre que le cercle du centre ait frappé, puis y entrer `[V]` (CGW : « once the middle AoE has gone, go there » ; TheGamer : « stand just on the outside of the circle AoE, then quickly step inside » ; Thonky ; données : cercle de rayon 10, couronnes jusqu'à 20 et 30). Aussitôt après, Pompon giga-terrestre (se regrouper), suivi de près par Monarchie absolue (*Mog Creation*), une attaque en ligne droite : une fois le regroupement passé, s'écarter et sortir de la ligne `[V]` (CGW ; TheGamer : « move away from the front of the boss » ; Thonky : ligne visant un joueur au hasard).
- Fin du cycle : Pompon miraculeux, puis Décharge de 1000 Mogs (*1000-kuponze Charge*), une attaque très forte sur le tank qui tient le roi ; puis les ordres recommencent jusqu'à la mort du roi `[V]` (CGW, TheGamer, Thonky).
- CGW : comme le niveau d'objet n'est pas plafonné, les ennemis tombent vite et un groupe peut ne pas voir toutes ces attaques `[R]`.

## lisiere-extreme

La Lisière de ronces (extrême) (*Thornmarch (Extreme)*), mission 67 : niveau 50, niveau d'objet moyen 80, 8 joueurs (2 tanks, 2 soigneurs, 4 DPS) `[O]` (Lodestone, XIVAPI).

- Inchangé par la refonte du patch 6.2 `[R]` (CGW Patch 6.2 : « Extreme will remain unchanged » ; les notes officielles ne citent que le brutal `[O]`). Siliconera : l'extrême ressemble à ce qu'était le combat à l'origine `[R]`.
- Déblocage : quête « Le roi est mort, vive le roi ! » (*The King Lives*), donnée par Urianger au Refuge des sables ; elle ouvre la mission `[O]` (cache du jeu, voir lisiere-noms) `[V]` (CGW, Gamer Escape, FFXIV Info, FandomSpot, Siliconera). Elle demande d'avoir fini « Un mauvais pressentiment » (*On the Properties of Primals*), la quête d'épopée qui suit le brutal `[O]`. Il n'est pas nécessaire de réussir le défi pour finir la quête `[R]` (CGW).
- Mécanique centrale : la vie du roi ne baisse presque que d'une façon. Quand un des sept Mogs meurt, le roi donne de sa propre vie pour relever et soigner tous les gardes : plus ils étaient blessés, plus il en perd `[V]` (CGW : « the king will use his own HP to revive and heal all the mini-mogs two times » ; FFXIV Guild : « the king gives them any lost HP they have, damaging the king and healing everyone else to full » ; FFXIV Info). Tant qu'un garde est en vie, le roi ne peut pas être blessé `[R]` (FFXIV Guild). Divergences non reprises : CGW fait achever deux gardes à la fois dans la première manche (« physical DPS kill #1 while the mages kill #5, or any other 2 ») `[?]` ; FFXIV Guild écrit une fois que la mise à mort « has to be repeated three times », contre son propre schéma (deux mises à mort, puis tous) `[?]`. La consigne : amener tous les gardes à très peu de vie, vers 10 %, avant d'en achever un seul `[V]` (CGW, FFXIV Guild, FFXIV Info).
- Ordre : il n'y a pas d'ordre de mise à mort à suivre `[V]` (CGW : « no specific order » ; FFXIV Info : « the kill order is not important »). CGW conseille de garder pour la fin le mage noir, le mage blanc, le paladin et le guerrier, pour ne pas en tuer un par mégarde en l'interrompant ou en le reprenant `[R]`. Siliconera parle d'« ordres précis » sans les donner `[?]` (non repris).
- Déroulé : le roi est d'abord seul, jusqu'à 90 % de sa vie environ `[V]` (CGW : « DPS the boss by 10% » ; FFXIV Info : « bring his HP to 90% »). Puis les sept gardes arrivent. Le roi les relève deux fois `[V]` (CGW : « two times » ; FFXIV Guild : phase 1, phase 2, phase 3 ; FFXIV Info : phases 2, 3 et 4). La troisième fois, il faut tous les tuer `[V]`. FFXIV Info : la première mise à mort amène le roi vers 45 % de sa vie `[R]`.
- Le roi : une attaque en ligne facile à éviter, Monarchie absolue (*Mog Creation*) `[V]` (CGW : « laser charging attack » ; FFXIV Guild : « Moogle Creation, a laser attack » ; FFXIV Info : « line attack ») ; deux attaques en cône, dont une vide les PM `[V]` (CGW ; FFXIV Guild : « cleaving attack that reduces mana ») : le tank le tient donc à l'écart de tous les autres joueurs `[R]` (CGW : « keep the king away from all other players at all times »).
- Qui se laisse tenir par un tank : seuls le paladin (Kupdi Koop), le guerrier (Kupta Kapa) et le roi `[V]` (CGW, FFXIV Guild, FFXIV Info). Les autres choisissent leurs cibles eux-mêmes `[V]`. Un tank prend le paladin, l'autre le guerrier ; l'un des deux tient aussi le roi `[V]`.
- Les tanks ne peuvent pas s'échanger le paladin et le guerrier : chacun pose sur son tank un effet qui rend les coups de l'autre bien plus forts `[R]` (FFXIV Guild, article et commentaires de lecteurs) ; les données portent deux effets de ce genre, Nyctophobie mog et Photophobie mog `[O]`.
- L'échange du roi : le roi renforce régulièrement les gardes proches de lui, par un effet qui se cumule `[V]` ; les guides ne nomment pas l'effet, la fiche l'identifie à Mogtivation (*Royal Rouse*) d'après sa description officielle `[O]` (CGW : « stacks are buffs given out by the king when he wiggles his butt » ; FFXIV Guild : « Moogle Buff » ; FFXIV Info ; description officielle de l'effet). Quand le garde tenu par le tank qui a le roi atteint trois cumuls, l'autre tank reprend le roi avec Provocation (*Provoke*) `[V]` (CGW, FFXIV Guild ; FFXIV Info : ne pas atteindre quatre). Chaque tank peut garder en cible secondaire le garde de l'autre pour voir ses cumuls `[V]` (CGW, FFXIV Guild). Non repris : CGW demande d'attendre que les cumuls soient retombés avant de changer (« make sure the stacks fall off before switching »), sans dire lesquels `[?]`.
- Placement : les tanks sur le pourtour, sans jamais traverser le milieu ni se croiser ; le roi loin de l'archer et du surineur, qui deviennent très dangereux s'ils sont renforcés `[V]` (CGW, FFXIV Guild).
- Pompon explosif (*Pom Flare*), du mage noir (Pukla Puki) : une longue incantation qui met l'équipe K.-O. si elle aboutit ; on l'interrompt en frappant le mage noir pendant l'incantation `[V]` (CGW : cinq coups, « failure to disrupt this means you will wipe » ; FFXIV Guild : « can (must) be cancelled by dealing direct damage to the caster »). Un ou deux DPS en sont chargés tout le combat `[R]` (FFXIV Guild). Étourdir ou réduire au silence ne marche pas `[R]` (FFXIV Guild seul : « Stun/Silence have no effect ») ; FFXIV Info dit au contraire qu'on peut l'étourdir ou le réduire au silence `[?]` (non repris). L'effet Mogtimisation des données (« rend inefficaces Entrave et Silence ») ne tranche pas : FFXIV Guild en fait le signe de l'Attaque delta mog, et Entrave n'est pas Étourdissement.
- Pompon météorique (*Pom Meteor*), du mage noir : de petits cercles au sol, en deux séries rapprochées ; en sortir `[V]` (CGW, FFXIV Guild).
- Attaque delta mog (*Delta Mog Attack*) : le barde, le surineur et l'archer forment un triangle qui frappe très fort tout ce qui est dedans ; signes avant-coureurs : l'archer se déplace, les Mogs crient « Delta » `[V]` (CGW, FFXIV Guild ; FFXIV Info : « three moogles can form a triangle »). La parade : ne pas rester au milieu de l'arène `[V]` (les trois).
- Fauche de 1000 Mogs (*1000-kuponze Swipe*) : deux cônes étroits au sol, à quitter `[V]` (CGW, qui l'appelle « Overpower » : « 2 orange thin-cone markings on the ground. Move out of it » ; FFXIV Guild : « 1000 Kuponze Swing, a double cone effect targetting the person who gets a cross-hair »). Que les deux descriptions désignent la même attaque, et que ce soit la Fauche de 1000 Mogs des données, ne tient qu'au « double cône » `[R]`. Aucune source ne dit d'où partent les cônes ; FFXIV Guild les fait viser un joueur marqué d'un viseur `[?]`.
- Les autres gardes : l'archer (Kupqu Kogi) tire plusieurs fois sur un joueur marqué d'un viseur ; le surineur (Pukna Pako) saute sur un joueur au hasard ; le barde (Puksi Piko) renforce les gardes voisins ; le mage blanc (Kupli Kipp) les soigne `[V]` (CGW, FFXIV Guild, FFXIV Info).
- Les combinaisons : elles ne commencent qu'après la première mise à mort `[V]` (CGW : les gardes n'y ont pas accès dans la première partie à sept ; FFXIV Guild : « starts phase 2 »). Le roi crie avant chacune `[R]` (FFXIV Info) ; elles viennent sans ordre fixe `[R]` (FFXIV Guild).
- Combinaison Ronde mog et Pompon miraculeux : le sol de l'arène change de couleur (violet pour CGW, bleu pour FFXIV Guild) ; le mage blanc incante Pompon miraculeux (*Pom Holy*), qu'on interrompt comme Pompon explosif, en le frappant `[V]` (CGW, FFXIV Guild ; FFXIV Info dit de l'étourdir `[?]`). En même temps deux joueurs reçoivent un effet néfaste que les soigneurs doivent retirer avec Guérison (*Esuna*) en quelques secondes : sinon Ronde mog (*Moogle-Go-Round*) les tue `[V]` (CGW, FFXIV Guild). FFXIV Info décrit plutôt une zone dont il faut s'éloigner `[?]` (non repris). Aucune source ne dit ce qui arrive si Pompon miraculeux aboutit. L'effet est Tournis mog (*Bemoggled*) `[O]` d'après sa description, les guides ne le nommant pas. CGW : le joueur marqué court au milieu pour être à portée des soigneurs `[R]`.
- Combinaison du paladin : les trois joueurs les plus proches du Mog paladin reçoivent un effet néfaste pendant qu'une flaque de poison apparaît ; les soigneurs le retirent avec Guérison, les soigneurs d'abord, puis les DPS, puis les tanks `[V]` (CGW, FFXIV Guild, FFXIV Info). Nature de l'effet `[?]` : des chaînes pour CGW (« Holmgang looking attack… chains ») et FFXIV Guild (« people being chained », « taunt ») ; un charme qui fait marcher vers le poison pour FFXIV Info (« before the charmed players run into poison and die »). Aucune source ne dit en toutes lettres que les joueurs pris ne peuvent plus agir ; FFXIV Guild : deux soigneurs pris, l'équipe est perdue `[R]`. Les soigneurs évitent donc d'être parmi les plus proches du paladin `[V]` (FFXIV Guild : au moins deux joueurs qui ne sont pas soigneurs toujours au plus près de lui ; FFXIV Info). Signe avant-coureur : l'archer s'éloigne en courant `[R]` (CGW). CGW : les trois joueurs les plus éloignés sont visés en même temps par Pluie mog mortelle `[R]`.
- Pluie mog mortelle (*Mograin of Death*) : trois joueurs marqués au-dessus de la tête reçoivent chacun une forte attaque de zone ; ne pas se coller aux autres `[V]` (CGW, FFXIV Guild, FFXIV Info). CGW : plus on est près de l'archer, moins elle fait mal `[R]`. FFXIV Guild : si l'archer a été renforcé par le roi, elle peut mettre K.-O. d'un coup `[R]` ; FFXIV Info la juge au contraire facile à encaisser `[?]`.
- Remise à zéro de l'inimitié : un effet d'étoiles qui jaillissent du sol, et le paladin et le guerrier lâchent leurs tanks pour courir sur d'autres joueurs ; les tanks les reprennent aussitôt `[V]` (CGW, FFXIV Guild, FFXIV Info). FFXIV Info : les autres cessent de soigner et d'attaquer le temps que les tanks les reprennent `[R]` (source unique, la moins fiable des trois ; la fiche le dit). CGW : cette remise à zéro vient avec Pluie mog mortelle sur trois joueurs, qui courent alors vers l'archer `[R]`.
- Météore mog (*Mog Meteor*) : après la deuxième mise à mort, le roi lance un météore sur toute l'arène, qui risque de mettre K.-O. quiconque n'a pas toute sa vie (CGW : « will probably kill ») ; dès que ce garde meurt, tout le monde se regroupe au centre pour être soigné ensemble `[V]` (CGW phase 3 ; FFXIV Guild : « signals the end of this phase, shortly after a moogle is killed. Everyone stack up in the middle » ; FFXIV Info).
- La fin : après le second relèvement, amener de nouveau tous les gardes au plus bas, puis les tuer tous presque en même temps. Dès que l'un meurt, le roi incante Mémento mog (*Memento Moogle*) : si l'incantation aboutit, toute l'équipe est mise K.-O. Il faut avoir tué les sept gardes, puis le roi, avant la fin `[V]` (CGW : « you must kill all the mini-mogs AND the king before Momento finishes » ; FFXIV Guild ; FFXIV Info décrit une fin proche sous le nom de « Pom Flare », où tuer les gardes suffirait `[?]` ; la fiche suit CGW, qui demande de tuer aussi le roi). L'incantation dure 35 secondes d'après les données `[O]`. Amener les gardes plus bas encore que les fois précédentes `[V]` (CGW : « 10% or lower » ; FFXIV Guild : « really low »). La transcendance (*Limit Break*) d'un DPS de mêlée est gardée pour le roi à ce moment `[V]` (CGW, FFXIV Guild).
- Conseil d'organisation : un joueur annonce à voix haute ce qu'il voit (Delta, Pompon explosif, Pompon miraculeux) `[R]` (CGW).
- Découpage : quatre phases chez CGW et FFXIV Info, trois chez FFXIV Guild (qui ne compte pas le début où le roi est seul) ; les déroulés concordent.
- Positions : aucune source ne place précisément les ennemis ; seuls repères lus, les tanks sur le pourtour, le milieu à éviter (Attaque delta mog) et le regroupement au centre pour Météore mog.
