# Lodestone : pages visibles seulement par le propriétaire connecté

Observation directe du 2026-12-06 (patch 7.58), site `fr.finalfantasyxiv.com`, dans le navigateur du propriétaire d'un personnage, qui s'était connecté lui-même. Lecture seule, une requête par seconde. Aucune valeur personnelle n'est consignée ici : seulement la structure des pages. `<id>` désigne l'identifiant Lodestone du personnage.

## sections

Chaque page a été demandée deux fois : avec la session du propriétaire, puis sans session.

| Chemin sous `/lodestone/character/<id>/` | Onglet | Avec session | Sans session |
|---|---|---|---|
| (racine) | Profil | 200 | 200 |
| `class_job/` | Classe/Job | 200 | 200 |
| `minion/` | Mascottes | 200 | 200 |
| `mount/` | Montures | 200 | 200 |
| `emote/` | Emotes | 200 | 200 |
| `achievement/` | Hauts faits | 200 | 200 (selon le réglage de confidentialité) |
| `ranking/` | Classements | 200 | 200 |
| `quest/` | Quêtes achevées | 200 | 404 |
| `currency/` | Devises/Réputation | 200 | 404 |
| `goldsaucer/` | Gold Saucer | 200 | 404 |
| `goldsaucer/tripletriad/` | Triple Triade | 200 | 404 |
| `orchestrion/` | Rouleaux d'orchestrion | 200 | 404 |
| `pvp/` | Profil JcJ | 200 | 404 |
| `bluemage/` | Grimoire de magie bleue | 200 | 404 |
| `mastersbestiary/` | Bestiaire de dresseur | 200 | 404 |
| `trust/` | Adjuration | 200 | 404 |
| `buddy/` | Compagnons | 200 | 404 |
| `retainer/` | Servants | 200 | 404 |

Sans session, une page privée répond 404 avec « Impossible de trouver la page. » : rien ne la distingue d'une adresse inexistante.

Rubriques de `currency/` : Gils ; Sceaux de compagnie ; Jetons de tâche ; Points du Gold Saucer (PGS) ; Marques de loup ; Insignes et récompenses (Insigne allié, Insigne Centurio…) ; ALÉA (Gemme bicolore) ; Mémoquartz allagois (poétique, héliologique, mathématique…) ; Honneurs ; Rapport avec les peuples alliés.
Rubriques de `class_job/` : niveaux et expérience de chaque job, plus le rang du Front sud de Bozja.
Rubriques de `retainer/` : Historique des transactions ; Objets en vente.
Rubriques de `goldsaucer/` : PGS ; résultats des tournois de Triple Triade ; billets du Méga Cactpot. `goldsaucer/tripletriad/` : liste numérotée des cartes, possédées ou « ??? ».

## quetes

`/lodestone/character/<id>/quest/` : « Quêtes achevées », avec le total (`.parts__total`).

- 50 quêtes par page ; pages suivantes par `?page=N` (34 pages pour 1 689 quêtes).
- Tri : paramètre `order` (1 chronologique, 2 antichronologique). Filtres : `category1` (0 Épopée ARR à Endwalker, 1 Épopée Dawntrail, 2 Chroniques d'une nouvelle ère, 3 Quêtes annexes, 4 et 5 Peuples alliés, 6 Quêtes de classe/job, 7 Divers), `category2`, `category3`.
- Filtre par catégorie de journal : `/quest/genre/<n>/` et, pour les quêtes annexes, `/quest/genre/<n>/<lieu>/`. Le menu ne liste que les catégories où le personnage a au moins une quête.
- Une entrée :

```html
<li class="entry__quest">
  <div href="/lodestone/playguide/db/quest/<hash>/">
    <div class="entry__quest__icon"><img src="…"></div>
    <div class="entry__quest__name"><p>
      <time><span id="datetime-…">-</span>
        <script>document.getElementById('datetime-…').innerHTML = ldst_strftime(1796560394, 'YMD');</script>
      </time><br>
      Chroniques de l'apocalypse "La délégation d'Ilsabard"
    </p></div>
  </div>
</li>
```

  Donc : identifiant de la fiche dans la Base de données d'Éorzéa (attribut `href` d'un `div`, pas d'un lien), horodatage Unix de l'achèvement (dans le script), catégorie de journal, nom français entre guillemets.

Correspondance avec les données du jeu, testée sur une quête : la recherche XIVAPI v2 `sheets=Quest`, `query=Name@fr="La délégation d'Ilsabard"` renvoie la ligne 69918 (*Best of the Best*, niveau 82, Endwalker), dont `JournalGenre` vaut 11, c'est-à-dire le `<n>` de `/quest/genre/11/` (« Chroniques de l'apocalypse »), et dont `PreviousQuest` est la quête listée juste avant sur le Lodestone. Les numéros de catégorie du Lodestone sont donc ceux de la feuille `JournalGenre`. Lecture complète du même jour (34 pages, 1 689 quêtes, une requête par seconde, aucune erreur) : 1 680 quêtes reliées à une seule ligne du jeu après retrait des césures invisibles (U+00AD) et des espaces insécables des noms du jeu ; 48 homonymes dont 40 départagés par la catégorie ou le lieu ; 8 variantes exclusives ; 1 échec dû aux guillemets. `order=1` renvoie les plus récentes d'abord. Plusieurs quêtes partagent le même horodatage.

## fraicheur

Les pages `currency/`, `goldsaucer/`, `goldsaucer/tripletriad/`, `pvp/` et `retainer/` portent une date de mise à jour (`.heading__icon__update`, horodatage Unix dans un appel `ldst_strftime`). Sur le personnage observé, ces dates allaient du jour même (devises) à plusieurs années en arrière (Gold Saucer, Triple Triade), alors que le personnage jouait le jour même. La règle de rafraîchissement n'est pas connue. La liste des quêtes, elle, contenait des quêtes achevées le jour même.

## acces

Ces pages s'obtiennent avec la session du site (cookie), ouverte par le joueur via la connexion Square Enix. Aucune API, aucun jeton documenté. Aucun texte de Square Enix n'a été lu sur la lecture automatisée de ces pages ; le Contrat d'utilisateur lu pour `sources/api/personnage-editeur.md` ne traite pas du Lodestone.

## hauts-faits-vol

Observation du 2026-12-28 (patch 7.58), même méthode que ci-dessus : navigateur du propriétaire, connecté par lui-même, lecture seule, une requête par seconde. Aucune valeur personnelle n'est consignée.

Données du jeu, XIVAPI v2 : `https://v2.xivapi.com/api/search?sheets=Achievement&query=Name@fr~"Aux quatre vents"&language=fr&fields=Name,Description` renvoie 30 hauts faits, un par zone à courants éthérés. Nom : « Aux quatre vents : <zone> ». Description : « S'harmoniser avec tous les vents éthérés de <zone>. »

| Extension | Identifiants (feuille `Achievement`) |
|---|---|
| Heavensward | 1157 à 1162 (Hautes terres du Coerthas occidental, Avant-pays dravanien, Arrière-pays dravanien, L'Écume des cieux de Dravania, L'Écume des cieux d'Abalathia, Azys Lla) |
| Stormblood | 1870 à 1875 (Les Marges, Les Pics, Les Lacs, Mer de Rubis, Yanxia, Steppe d'Azim) |
| Shadowbringers | 2329 à 2334 (Grand-Lac, Kholusia, Amh Araeng, Il Mheg, Rak'tika, La Tempête) |
| Endwalker | 3003 à 3008 (Le Labyrinthos, Thavnair, Garlemald, Mare Lamentorum, Elpis, Ultima Thulé) |
| Dawntrail | 3540 à 3545 (Urqopacha, Kozama'uka, Yak T'el, Shaaloani, L'Hoirie recouvrée, La Mémoire vivante) |

Lodestone : la fiche d'un haut fait pour un personnage est à `/lodestone/character/<id>/achievement/detail/<identifiant du haut fait>/`, l'identifiant étant celui de la feuille `Achievement`. La page répond 200 que le haut fait soit obtenu ou non. Obtenu : le bloc `.entry__achievement__view` porte en plus la classe `entry__achievement__view--complete` (et `.achievement__base` la classe `achievement__base--complete`). Les 30 fiches ont été lues avec la session du propriétaire ; la lecture sans session n'a pas été essayée.

Recoupement sur le personnage observé : le joueur a dit voler dans une zone ; son haut fait était marqué obtenu, et celui d'une zone où il n'a pas joué ne l'était pas. Dans quatre zones où le haut fait était obtenu, la liste des quêtes achevées ne permettait pas de retrouver une des quêtes à courant.

Pictogramme en tête des noms de quêtes : dans le cache des données du jeu (`data/cache/quetes-jeu.json`, tiré de XIVAPI v2), 1 228 noms français sur 5 374 commencent par un caractère de la zone à usage privé d'Unicode (observé : U+E0BE), suivi d'une espace. Le Lodestone affiche à cet endroit une simple espace. Sans retirer ce caractère avant de comparer, 13 quêtes d'une liste de 1 741 restaient sans correspondance, contre 1 après l'avoir retiré.
