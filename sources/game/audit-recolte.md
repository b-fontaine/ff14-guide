# Audit des noms du jeu : `.kb/game/recolte/`

Lecture des noms français officiels dans les données du jeu, faite le 2026-12-29, pour corriger les 29 notes de ce dossier. Suite de l'audit du 2026-12-28. Le dossier n'avait aucune note de fiabilité `M`.

## Source lue
<a id="source"></a>

- **XIVAPI v2**, `https://v2.xivapi.com/api/sheet/<Feuille>?fields=Name@lang(en),Name@lang(fr)` (ou `Singular`, `Title`, `Text`, `ChapterName` selon la feuille), consultée le 2026-12-29. Version des données : `a6763f1ad063eb10` (patch 7.58), schéma `exdschema@2:rev:e773c41a90aed788cf4c1c48469fa85618ef01fb`.
- Feuilles lues en entier, en français et en anglais : `Item`, `Action`, `CraftAction`, `Trait`, `Status`, `PlaceName`, `ENpcResident`, `Addon`, `MainCommand`, `Completion`, `BaseParam`, `ClassJob`, `CompanyAction`, `JournalGenre`, `JournalCategory`, `QuestRedoChapterUI`, `GatheringType`, `GatheringPointName`, `RetainerTaskRandom`, `IKDRoute`, `SatisfactionNpc`, `Recipe` (métier, objet produit et sa catégorie, niveau, étoiles, spécialiste, livre).
- Quêtes : cache du dépôt `data/cache/quetes-jeu.json` (feuille `Quest`, français et anglais), plus onze lectures directes de `Quest` pour les récompenses des quêtes d'entrée en guilde et sept pour la catégorie de journal.
- Tout ce qui est repris de ces feuilles vaut `[O]` (données du jeu). Un numéro suivi de « (+N lignes) » signale que la feuille a plusieurs lignes du même nom anglais, toutes avec le même nom français sauf mention contraire.

Méthode et contrôles : les mêmes que pour l'artisanat, voir `sources/game/audit-artisanat.md`.

## Noms remplacés
<a id="recolte"></a>

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `botaniste/deblocage.md` | hachette « Weathered » | Hachette usée (*Weathered Hatchet*) | `Item#2545` : Hachette usée |
| `mineur/deblocage.md` | pioche « Weathered » | Pioche usée (*Weathered Pickaxe*) | `Item#2519` : Pioche usée |
| `pecheur/deblocage.md` | canne « Weathered » | Canne à pêche usée (*Weathered Fishing Rod*) | `Item#2571` : Canne à pêche usée |
| `pecheur/deblocage.md` | vers (*Lugworm*) | Vers de vase (*Lugworm*) | `Item#2585` : Ver de vase |
| `botaniste/specificites.md` | Goldbranch | Branche d'arbuste doré | `Item#43933` : Branche d'arbuste doré |
| `botaniste/specificites.md` | Calamus Root | Racine de jonc odorant | `Item#46248` : Racine de jonc odorant |
| `botaniste/specificites.md` | Living Memory | La Mémoire vivante | `PlaceName#4510` : La Mémoire vivante |
| `botaniste/specificites.md` | bûcheronnage (Logging) `[?]` | Coupe (*Logging*) | `GatheringType#2` : Coupe |
| `botaniste/specificites.md` | cueillette (Harvesting) `[?]` | Fauche (*Harvesting*) | `GatheringType#3` : Fauche |
| `mineur/specificites.md` | roche (Quarrying) `[?]` | Extraction de pierre (*Quarrying*) | `GatheringType#1` : Extraction de pierre |
| `mineur/specificites.md` | affleurement (Mining) `[?]` | Extraction de minerai (*Mining*) | `GatheringType#0` : Extraction de minerai |
| `mineur/specificites.md` | Electrocoal | Roche à électrope noire | `Item#43931` : Roche à électrope noire |
| `mineur/specificites.md` | Levin Quartz | Quartz de foudre | `Item#46247` : Quartz de foudre |
| `general/tomes-folklore.md` | Ipe Log | Rondin d'ipe | `Item#44137` : Rondin d'ipe |
| `general/collectionnables-assignats.md` | Idyllshire | Idyllée | `PlaceName#2082` (+1 lignes) : Idyllée |
| `general/collectionnables-assignats.md` | Rhalgr's Reach | L'Étendue de Rhalgr | `PlaceName#2403` (+2 lignes) : L'Étendue de Rhalgr |
| `general/collectionnables-assignats.md` | Solution Nine | Solution Neuf | `PlaceName#4503` (+1 lignes) : Solution Neuf |
| `general/outils-servants.md` | Quick Exploration | Tâche improvisée | `RetainerTaskRandom#30053` : Tâche improvisée |
| `general/outils-servants.md, mineur/monter-rapidement.md` | Highland Exploration | Exploration en montagne | `RetainerTaskRandom#30014` : Exploration en montagne I |
| `general/outils-servants.md, botaniste/monter-rapidement.md` | Woodland Exploration | Exploration en forêt | `RetainerTaskRandom#30027` : Exploration en forêt I |
| `general/outils-servants.md, pecheur/monter-rapidement.md` | Waterside Exploration | Exploration en rivage | `RetainerTaskRandom#30040` : Exploration en rivage I |
| `general/outils-servants.md` | Ventures (monnaie) | Jetons de tâche (*Venture*) | `Item#21072` : Jeton de tâche |
| `pecheur/gros-poissons.md, peche-en-mer.md` | Fisher's Intuition | Instinct du pêcheur | `Status#568` : Instinct du pêcheur |
| `pecheur/gros-poissons.md` | Boxing Pleco | Pléco adonis | `Item#5008` : Pléco adonis |
| `pecheur/gros-poissons.md` | Purse of Riches | Poisson-archange pécunier | `Item#49794` : Poisson-archange pécunier |
| `pecheur/gros-poissons.md` | Fish Eyes | Yeux de poisson | `Action#4105` : Yeux de poisson |
| `pecheur/peche-au-harpon.md` | « Teeming Waters » | point de harponnage | `GatheringPointName#21` : point de harponnage |
| `pecheur/peche-au-harpon.md` | Gig | Harponnage | `Action#7632` : Harponnage |
| `pecheur/peche-au-harpon.md` | Baited Breath | Apnée | `Action#26871` : Apnée |
| `pecheur/peche-en-mer.md` | Ragworm | Teigne | `Item#29714` : Teigne |
| `pecheur/peche-en-mer.md` | Plump Worm | Ver charnu | `Item#29716` : Ver charnu |
| `pecheur/peche-en-mer.md` | Versatile Lure | Leurre universel | `Item#29717` : Leurre universel |
| `pecheur/peche-en-mer.md` | Thavnairian Coast | Thavnair | `IKDRoute#19` (+2 lignes) : Thavnair |
| `reduction-etheree/reduction.md` | Landborne | Sable éthéréen tellurique | `Item#12938` : Sable éthéréen tellurique |
| `reduction-etheree/reduction.md` | Leafborne | Sable éthéréen végétal | `Item#12939` : Sable éthéréen végétal |
| `reduction-etheree/reduction.md` | Seaborne | Sable éthéréen marin | `Item#12940` : Sable éthéréen marin |
| `reduction-etheree/reduction.md` | Sungilt Aethersand | Sable éthéréen doré | `Item#44035` : Sable éthéréen doré |
| `reduction-etheree/reduction.md` | Levinchrome Aethersand | Sable éthéréen de la foudre violette | `Item#46246` : Sable éthéréen de la foudre violette |
| `reduction-etheree/reduction.md` | glioaethers | « huiles », ex. Huile verdoyante | `Item#37693` : Huile verdoyante |
| `reduction-etheree/reduction.md` | Splendorous | « des merveilles » | `Item#38724` : Hachette des merveilles |
| `general/equipement.md` | Thunderyards | « des Prés fulgurants » | `Item#43320` : Gilet des ressources en soie des Prés fulgurants |
| `general/equipement.md` | Rise | « d'éclairé » (*-rise*) | `Item#43357` : Hachette d'éclairé de l'agronomie |
| `general/equipement.md` | Everseeker's | « de bourlingueur invétéré » | `Item#44419` : Pioche de bourlingueur invétéré |
| `general/equipement.md` | Innovator's | « d'innovateur » | `Item#46291` : Pioche d'innovateur |
| `general/equipement.md, statistiques-materias.md` | Crested | « du paon bleu » | `Item#47189` : Capuche des ressources du paon bleu |
| `general/equipement.md, statistiques-materias.md` | Star Tech | « de technologie interstellaire » | `Item#49334` : Pioche de technologie interstellaire |
| `general/equipement.md` | Ra'Kaznar | « de Ra'Kaznar » | `Item#43271` : Pioche de Ra'Kaznar |
| `general/equipement.md` | Gold Thumb's | « de la main dorée » | `Item#47171` : Pioche de la main dorée |
| `general/equipement.md` | Tools of the Stars | outils « des constellations » | `Item#51787` : Hachette des constellations |
| `general/equipement.md` | *Soph's* | « de sapiens » (*-soph's*) | `Item#35477` : Hachette de sapiens de l'agronomie |
| `general/equipement.md` | *Perfectionist's* | « de perfectionniste » | `Item#37711` : Pioche de perfectionniste |
| `general/equipement.md` | *Afflatus* | « de l'inspiration terrestre » | `Item#39833` : Pioche de l'inspiration terrestre |
| `general/equipement.md` | *Pactmaker's* | « des associés » | `Item#36695` : Pioche des associés |
| `general/equipement.md` | *Indagator's* | « d'indagator » | `Item#38898` : Pioche d'indagator |
| `botaniste/elements-a-debloquer.md` | catégorie « Botanist Quests » | « Quêtes de botaniste » | `JournalGenre#174` : Quêtes de botaniste |
| `botaniste/elements-a-debloquer.md` | « New Game Plus » `[?]` | « Quêtes de botaniste - 1er chapitre », 2e, 3e `[O]` | `QuestRedoChapterUI#57` : Quêtes de botaniste - 1er chapitre |
| `mineur/elements-a-debloquer.md` | catégorie « Miner Quests » | « Quêtes de mineur » | `JournalGenre#173` : Quêtes de mineur |
| `mineur/elements-a-debloquer.md` | « New Game Plus » `[?]` | « Quêtes de mineur - 1er chapitre », 2e, 3e `[O]` | `QuestRedoChapterUI#54` : Quêtes de mineur - 1er chapitre |
| `pecheur/elements-a-debloquer.md` | catégorie « Fisher Quests » | « Quêtes de pêcheur » | `JournalGenre#175` : Quêtes de pêcheur |
| `pecheur/elements-a-debloquer.md` | « New Game Plus » `[?]` | « Quêtes de pêcheur - 1er chapitre », 2e, 3e `[O]` | `QuestRedoChapterUI#60` : Quêtes de pêcheur - 1er chapitre |
| `general/leveling-rapide.md` | *Fish Time Forgot* | Fraîchement pêchés du passé (*Fish Time Forgot*) | `Quest#69701` (cache `quetes-jeu.json`), niveau 88 |
| `general/leveling-rapide.md` | *The Wandering Whale* | Baleine égarée et flux irréguliers (*The Wandering Whale*) | `Quest#69700` (cache `quetes-jeu.json`), niveau 85 |
| `general/collectionnables-assignats.md, pecheur/peche-en-mer.md (résumé et corps)` | Inscrutable Tastes, sans nom français | De nouvelles collections (*Inscrutable Tastes*) | `Quest#67631` (cache `quetes-jeu.json`), niveau 50 |
| `mineur/monter-rapidement.md` | « The Better Half » | Les bas-fonds (*The Better Half*) | `Quest#67118` (cache `quetes-jeu.json`), niveau 50 |
| `pecheur/peche-au-harpon.md (résumé)` | « A New Fishing Ex-spear-ience » | La pêche au harpon, c'est bon (*A New Fishing Ex-spear-ience*) | `Quest#68458` (cache `quetes-jeu.json`), niveau 61 |
| `pecheur/peche-en-mer.md` | « View Sailing Schedule » | « Itinéraires » (*Sailing Schedule*) | `Addon#13602` : Itinéraires |
| `pecheur/peche-en-mer.md` | route Indigo | « Pêche côtière » (*Indigo Route*) | `Addon#14358` : Pêche côtière |
| `pecheur/peche-en-mer.md` | route Ruby | « Pêche en haute mer » (*Ruby Route*) | `Addon#14359` : Pêche en haute mer |
| `reduction-etheree/reduction.md` | Stellar Reduction (nom français non lu) | Éthérolyse cosmique | `Addon#16796` (+1 lignes) : Éthérolyse cosmique |
| `general/tomes-folklore.md` | (absent) | « Légende locale » (*Regional Folklore*) | `Addon#14375` : Légende locale |

### Récompenses des quêtes d'entrée en guilde

Lecture directe de `Quest` le 2026-12-29 : `Quest#65539` La voie de la botanique → Hachette usée ×1, 0 gil ; `Quest#66133` La voie de l'extraction minière → Pioche usée ×1, 0 gil ; `Quest#66643` La voie de la pêche → Canne à pêche usée ×1 et Ver de vase ×99, 0 gil. Les objets passent de `[R]` à `[O]` ; les 100 XP du wiki restent `[R]`.

### Quêtes de pêche de l'académie

`Quest#69700` « Baleine égarée et flux irréguliers » (niveau 85) et `Quest#69701` « Fraîchement pêchés du passé » (niveau 88) : catégorie de journal « Quêtes du département d'éthérologie » (*Faculty of Aetherology Quests*), classe requise PÊC. L'attribution au Pêcheur, qui venait du wiki seul, est donc lue dans le jeu pour ces deux quêtes ; les cinq autres du même PNJ n'ont pas été relues.

## Termes français maison remplacés par le terme du jeu
<a id="termes-francais"></a>

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `general/fonctionnement.md, collectionnables, actions-communes, */monter-rapidement.md, mineur/specificites.md, reduction` | points / nœuds non répertoriés | points intacts (*Unspoiled*) | `GatheringPointName#5` : filon de minerai intact ; `Addon#12672` « Point de récolte intact » |
| `general/fonctionnement.md` | Intégrité | Récoltes restantes | `Addon#14150` : Récoltes restantes |
| `general/collectionnables-assignats.md, statistiques-materias.md, reduction` | collectabilité | valeur de collection | `Addon#1056` (+14 lignes) : Val. collection min. / Valeur de collection |
| `reduction-etheree/*, general/carrefour.md, collectionnables` | Réduction éthérée (titres) | Éthérolyse | `Addon#2160` (+2 lignes) : Éthérolyse / Éthérolyser |
| `reduction-etheree/reduction.md` | amas (*clusters*) | agrégats | `Item#14` : Agrégat de feu |
| `reduction-etheree/reduction.md` | sanctuaire insulaire | Félicité insulaire | `Addon#15101` : Félicité insulaire |
| `general/leveling-rapide.md, */monter-rapidement.md` | missions stellaires | missions cosmiques | `Addon#16737` (+1 lignes) : Missions cosmiques |
| `general/leveling-rapide.md, */monter-rapidement.md` | Restauration d'Ishgard | Reconstruction d'Ishgard | `Addon#12750` (+1 lignes) : Reconstruction d'Ishgard |
| `general/leveling-rapide.md, */monter-rapidement.md` | livraisons personnalisées | commandes spéciales | `Addon#5700` (+2 lignes) : Commandes spéciales |
| `general/leveling-rapide.md` | Studium (livraisons) | Livraisons de l'académie | `Addon#14440` : Livraisons de l'académie |
| `general/outils-servants.md, */monter-rapidement.md` | ventures | tâches de servant | `Completion#1363` : Tâches de servant |
| `general/outils-servants.md` | journal de récolte | carnet de récolte | `Addon#610` : Carnet de récolte |
| `general/equipement.md, statistiques-materias.md` | pentameld | sertissage avancé | `Completion#1628` : Sertissage avancé |
| `pecheur/gros-poissons.md, comment-pecher.md (titre), carrefour.md` | mooch | pêche au vif | `Action#297` : Pêche au vif |

L'ancien terme est gardé une fois entre parenthèses là où il sert à la recherche (« non répertoriés », « réduction éthérée », « livraisons personnalisées », *mooch*, « intégrité »). « Sertissage avancé » et « tâches de servant » ne sont lus que dans `Completion` (dictionnaire de saisie automatique), pas dans un menu. « Perception » reste employé à côté de « Savoir-faire » (`BaseParam#73`), comme les notes l'expliquaient déjà.

## Noms introuvables ou laissés tels quels
<a id="introuvables"></a>

- *Gatherer's Boon* : aucune ligne de ce nom dans `Addon`, `Status`, `Trait`, `Action` ni `Completion` ; `[?]` dans `general/fonctionnement.md`.
- Tâches ciblées des servants (*Mining*, *Botany*, *Fishing*) : `Addon#2340` donne « Travaux pour mineur » pour *Mining*, sans contexte sûr ; libellé français laissé `[?]`.
- Objets *Prime* de l'éthérolyse : nom français non cherché faute de nom anglais complet ; `[?]`.
- *Tome of Regional Folklore* : ce n'est pas un objet ; les objets s'appellent « Légendes géologiques / botaniques / ichtyologiques de … » (déjà dans la note).
- Cornelia, Krill : identiques en français (`Item#8760`, `Item#29715`).
- *big fish* (« gros poissons ») : `Addon#14377` donne « Maître », sans contexte sûr ; inchangé. La note disait déjà que le jeu parle de « poisson énorme ».
- Teamcraft, Gathering Buddy : noms d'outils de la communauté, inchangés.
- Noms français des lieux de pêche au harpon : toujours non lus `[?]`.

## Limites
<a id="limites"></a>

- Non relus : coûts en PR, seuils de Collecte, durées et heures d'apparition des points, prix, plafonds d'assignats, horaires et règles de la pêche en mer, coordonnées.
- Les tableaux d'actions par niveau n'ont pas été relus ligne à ligne (l'audit du 2026-12-28 les donnait conformes) ; seuls les noms cités dans les tableaux ci-dessus l'ont été.
- Le niveau 11 du deuxième type de points (Fauche, Extraction de pierre) n'est pas dans les feuilles lues.
- Rien n'a été contrôlé en jeu.
