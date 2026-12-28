---
id: api.personnage.pages-privees.relier-aux-donnees-du-jeu
titre: "Des quêtes du Lodestone aux déblocages du joueur"
type: fiche
resume: "Le nom français d'une quête achevée retrouve sa ligne dans les données du jeu ; la dernière quête d'épopée situe le joueur, et les quêtes de déblocage disent ce qui est ouvert."
tags: [quetes, xivapi, progression, deblocages, epopee]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: O
sources:
  - sources/api/lodestone-pages-privees.md#quetes
  - sources/api/lodestone-pages-privees.md#hauts-faits-vol
liens: [api.personnage.pages-privees.carrefour, api.personnage.pages-privees.quetes-achevees, api.donnees.xivapi.carrefour]
---
La liste des quêtes achevées ([[api.personnage.pages-privees.quetes-achevees]]) ne sert que reliée aux données du jeu ([[api.donnees.xivapi.carrefour]]).

**Correspondance, testée sur une quête** `[O]` : la recherche `sheets=Quest`, `query=Name@fr="La délégation d'Ilsabard"` renvoie la ligne 69918 (*Best of the Best*, niveau 82, Endwalker). Son `JournalGenre` vaut 11, le même numéro que dans l'adresse `/quest/genre/11/` du Lodestone : les numéros de catégorie du Lodestone sont ceux de la feuille `JournalGenre` `[O]`. Son `PreviousQuest` est la quête listée juste avant sur le Lodestone `[O]`.

**Sur une liste complète** (1 689 quêtes, lecture du 2026-12-06) `[O]` : 1 680 reliées à une seule ligne du jeu, 8 homonymes non départagés, 1 sans correspondance.

Pièges rencontrés `[O]` :

- les noms du jeu contiennent des **césures invisibles** (U+00AD) et des espaces insécables, absents du Lodestone : les retirer avant de comparer (sans cela, 18 échecs au lieu de 1) ;
- des noms du jeu commencent par un **pictogramme** (caractère à usage privé, observé U+E0BE) suivi d'une espace, là où le Lodestone n'affiche qu'une espace : le retirer aussi (1 228 noms sur 5 374 dans le cache ; sans cela, 13 quêtes sans correspondance au lieu de 1 sur une liste de 1 741, lecture du 2026-12-28) ;
- 48 noms sont portés par plusieurs quêtes ; la catégorie ou le lieu affiché par le Lodestone en départage 40 ;
- les 8 restants sont des **variantes exclusives** d'une même quête (cité de départ, grande compagnie, quêtes de classe en double) : les compter toutes comme faites ;
- la seule quête sans correspondance diffère par ses guillemets (droits sur le Lodestone, typographiques dans le jeu) ;
- plusieurs quêtes portent le **même horodatage** : l'ordre se lit par `PreviousQuest`, pas par la date ;
- `order=1`, libellé « chronologique », renvoie les quêtes **les plus récentes d'abord**.

**Ce qu'on en tire**, mis en œuvre dans `tools/progression.py` `[O]` :

1. Position dans l'épopée : dans le dernier chapitre entamé (catégories 1 à 15), la quête non faite dont tous les `PreviousQuest` sont faits est la prochaine.
2. Déblocages : les quêtes dont `EventIconType` vaut 8 (icône de déblocage), non faites, dont les prérequis sont faits et le niveau atteint. Les jobs : `ClassJob.UnlockQuest`.
3. Vol : `AetherCurrentCompFlgSet` donne les quêtes à courant de chaque zone ; les courants de terrain, eux, ne sont lisibles nulle part.
4. Quêtes de job et de rôle en retard : comparer le niveau du job (`class_job/`) aux quêtes de sa catégorie.

Limites : les conditions autres que des quêtes (job précis, grade, haut fait) ne sont pas contrôlées, donc la liste des déblocages « disponibles » est trop large `[O]` ; une quête répétable ou quotidienne ne dit rien de l'état de la semaine ; les quêtes en cours ne sont pas listées `[O]`.

Retour : [[api.personnage.pages-privees.carrefour]].
