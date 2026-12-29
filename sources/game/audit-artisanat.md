# Audit des noms du jeu : `.kb/game/artisanat/`

Lecture des noms français officiels dans les données du jeu, faite le 2026-12-29, pour corriger les notes de ce dossier et relire les neuf notes de fiabilité `M`. Suite de l'audit du 2026-12-28.

## Source lue
<a id="source"></a>

- **XIVAPI v2**, `https://v2.xivapi.com/api/sheet/<Feuille>?fields=Name@lang(en),Name@lang(fr)` (ou `Singular`, `Title`, `Text`, `ChapterName` selon la feuille), consultée le 2026-12-29. Version des données : `a6763f1ad063eb10` (patch 7.58), schéma `exdschema@2:rev:e773c41a90aed788cf4c1c48469fa85618ef01fb`.
- Feuilles lues en entier, en français et en anglais : `Item`, `Action`, `CraftAction`, `Trait`, `Status`, `PlaceName`, `ENpcResident`, `Addon`, `MainCommand`, `Completion`, `BaseParam`, `ClassJob`, `CompanyAction`, `JournalGenre`, `JournalCategory`, `QuestRedoChapterUI`, `GatheringType`, `GatheringPointName`, `RetainerTaskRandom`, `IKDRoute`, `SatisfactionNpc`, `Recipe` (métier, objet produit et sa catégorie, niveau, étoiles, spécialiste, livre).
- Quêtes : cache du dépôt `data/cache/quetes-jeu.json` (feuille `Quest`, français et anglais), plus onze lectures directes de `Quest` pour les récompenses des quêtes d'entrée en guilde et sept pour la catégorie de journal.
- Tout ce qui est repris de ces feuilles vaut `[O]` (données du jeu). Un numéro suivi de « (+N lignes) » signale que la feuille a plusieurs lignes du même nom anglais, toutes avec le même nom français sauf mention contraire.

## Méthode
<a id="methode"></a>

1. Les 57 notes du dossier ont été lues en entier ; chaque nom anglais (avec ou sans italique) a été cherché dans les feuilles par son nom anglais exact.
2. Les remplacements ont été appliqués par des scripts qui refusent d'écrire si le texte attendu n'est pas trouvé le nombre de fois prévu, et qui relisent chaque nom français dans la feuille avant de l'écrire.
3. Contrôle final : aucun chiffre présent avant n'a disparu du corps des notes, aucun lien `[[...]]` ni champ `id`, `type`, `publics`, `patch`, `liens` n'a changé.

Les chiffres des notes (prix en assignats, coûts, plafonds, niveaux de livraison, coordonnées) n'ont pas été relus, sauf ceux listés plus bas.

## Fiches des huit métiers
<a id="metiers"></a>

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `menuisier/deblocage.md` | outil de départ « Weathered » | Scie usée (*Weathered Saw*) | `Item#2314` : Scie usée |
| `forgeron/deblocage.md` | outil de départ « Weathered » | Marteau à panne croisée usé (*Weathered Cross-pein Hammer*) | `Item#2340` : Marteau à panne croisée usé |
| `armurier/deblocage.md` | outil de départ « Weathered » | Marteau à emboutir usé (*Weathered Doming Hammer*) | `Item#2366` : Marteau à emboutir usé |
| `orfevre/deblocage.md` | outil de départ « Weathered » | Marteau de ciseleur usé (*Weathered Chaser Hammer*) | `Item#2391` : Marteau de ciseleur usé |
| `tanneur/deblocage.md` | outil de départ « Weathered » | Couteau à pied usé (*Weathered Head Knife*) | `Item#2416` : Couteau à pied usé |
| `couturier/deblocage.md` | outil de départ « Weathered » | Aiguille usée (*Rusty Needle*) | `Item#2442` : Aiguille usée |
| `alchimiste/deblocage.md` | outil de départ « Weathered » | Alambic usé (*Weathered Alembic*) | `Item#2467` : Alambic usé |
| `cuisinier/deblocage.md` | outil de départ « Weathered » | Poêle usée (*Weathered Skillet*) | `Item#2493` : Poêle usée |
| `menuisier/elements-a-debloquer.md` | catégorie « Carpenter Quests » | « Quêtes de menuisier » (*Carpenter Quests*) | `JournalGenre#165` : Quêtes de menuisier |
| `menuisier/elements-a-debloquer.md` | « New Game Plus : … Part 1, 2, 3 » `[?]` | « Quêtes de menuisier - 1er chapitre », 2e, 3e `[O]` | `QuestRedoChapterUI#30` : Quêtes de menuisier - 1er chapitre |
| `forgeron/elements-a-debloquer.md` | catégorie « Blacksmith Quests » | « Quêtes de forgeron » (*Blacksmith Quests*) | `JournalGenre#166` : Quêtes de forgeron |
| `forgeron/elements-a-debloquer.md` | « New Game Plus : … Part 1, 2, 3 » `[?]` | « Quêtes de forgeron - 1er chapitre », 2e, 3e `[O]` | `QuestRedoChapterUI#33` : Quêtes de forgeron - 1er chapitre |
| `armurier/elements-a-debloquer.md` | catégorie « Armorer Quests » | « Quêtes d'armurier » (*Armorer Quests*) | `JournalGenre#167` : Quêtes d'armurier |
| `armurier/elements-a-debloquer.md` | « New Game Plus : … Part 1, 2, 3 » `[?]` | « Quêtes d'armurier - 1er chapitre », 2e, 3e `[O]` | `QuestRedoChapterUI#36` : Quêtes d'armurier - 1er chapitre |
| `orfevre/elements-a-debloquer.md` | catégorie « Goldsmith Quests » | « Quêtes d'orfèvre » (*Goldsmith Quests*) | `JournalGenre#168` : Quêtes d'orfèvre |
| `orfevre/elements-a-debloquer.md` | « New Game Plus : … Part 1, 2, 3 » `[?]` | « Quêtes d'orfèvre - 1er chapitre », 2e, 3e `[O]` | `QuestRedoChapterUI#39` : Quêtes d'orfèvre - 1er chapitre |
| `tanneur/elements-a-debloquer.md` | catégorie « Leatherworker Quests » | « Quêtes de tanneur » (*Leatherworker Quests*) | `JournalGenre#169` : Quêtes de tanneur |
| `tanneur/elements-a-debloquer.md` | « New Game Plus : … Part 1, 2, 3 » `[?]` | « Quêtes de tanneur - 1er chapitre », 2e, 3e `[O]` | `QuestRedoChapterUI#42` : Quêtes de tanneur - 1er chapitre |
| `couturier/elements-a-debloquer.md` | catégorie « Weaver Quests » | « Quêtes de couturier » (*Weaver Quests*) | `JournalGenre#170` : Quêtes de couturier |
| `couturier/elements-a-debloquer.md` | « New Game Plus : … Part 1, 2, 3 » `[?]` | « Quêtes de couturier - 1er chapitre », 2e, 3e `[O]` | `QuestRedoChapterUI#45` : Quêtes de couturier - 1er chapitre |
| `alchimiste/elements-a-debloquer.md` | catégorie « Alchemist Quests » | « Quêtes d'alchimiste » (*Alchemist Quests*) | `JournalGenre#171` : Quêtes d'alchimiste |
| `alchimiste/elements-a-debloquer.md` | « New Game Plus : … Part 1, 2, 3 » `[?]` | « Quêtes d'alchimiste - 1er chapitre », 2e, 3e `[O]` | `QuestRedoChapterUI#48` : Quêtes d'alchimiste - 1er chapitre |
| `cuisinier/elements-a-debloquer.md` | catégorie « Culinarian Quests » | « Quêtes de cuisinier » (*Culinarian Quests*) | `JournalGenre#172` : Quêtes de cuisinier |
| `cuisinier/elements-a-debloquer.md` | « New Game Plus : … Part 1, 2, 3 » `[?]` | « Quêtes de cuisinier - 1er chapitre », 2e, 3e `[O]` | `QuestRedoChapterUI#51` : Quêtes de cuisinier - 1er chapitre |
| `*/elements-a-debloquer.md, */monter-rapidement.md, general/leveling-rapide.md` | Crystarium | Cristarium (*The Crystarium*) | `PlaceName#516` (+1 lignes) : Cristarium |
| `idem` | Studium | académie de magie (*The Studium*) | `PlaceName#3800` (+1 lignes) : Académie de magie |
| `idem` | Wachumeqimeqi (lieu) | Bazar aux Mille Perles (*Wachumeqimeqi*) | `PlaceName#4533` (+1 lignes) : Bazar aux Mille Perles |
| `forgeron, armurier, orfevre` | facette Forging | « métallurgistes » (*Facet of Forging*) | `JournalGenre#199` : Quêtes des métallurgistes |
| `menuisier, tanneur, couturier` | facette Crafting | « façonniers » (*Facet of Crafting*) | `JournalGenre#200` : Quêtes des façonniers |
| `alchimiste, cuisinier` | facette Nourishing | « préparateurs » (*Facet of Nourishing*) | `JournalGenre#201` : Quêtes des préparateurs |
| `forgeron, armurier, orfevre` | Archaeology | département d'archéologie (*Faculty of Archaeology*) | `JournalGenre#205` : Quêtes du département d'archéologie |
| `menuisier, tanneur, couturier` | Astronomy | département d'astronomie (*Faculty of Astronomy*) | `JournalGenre#206` : Quêtes du département d'astronomie |
| `alchimiste, cuisinier` | Medicine | département de médecine (*Faculty of Medicine*) | `JournalGenre#207` : Quêtes du département de médecine |
| `forgeron, armurier, orfevre` | *Rral Soj Metalwares* | quincaillerie de Rral Soj (*Rral Soj Metalwares*) | `JournalGenre#211` : Quêtes de la quincaillerie de Rral Soj |
| `menuisier, tanneur, couturier` | *Epistles by Pameka* | scriptorium de Pameka (*Epistles by Pameka*) | `JournalGenre#212` : Quêtes du scriptorium de Pameka |
| `alchimiste, cuisinier` | Xeerol Ja (sans nom de boutique) | bar à jus de Xeerol Ja (*Xeerol Ja Juicecraft*) | `JournalGenre#213` : Quêtes du bar à jus de Xeerol Ja |
| `menuisier/specificites.md, carrefour.md` | New Gridania | Nouvelle Gridania (*New Gridania*) | `PlaceName#52` : Nouvelle Gridania |
| `tanneur/specificites.md, carrefour.md` | Old Gridania | Vieille Gridania (*Old Gridania*) | `PlaceName#53` : Vieille Gridania |
| `orfevre, couturier, alchimiste : specificites.md, carrefour.md` | Ul'dah (Steps of Thal) | Ul'dah - Faubourg de Thal (*Steps of Thal*) | `PlaceName#41` : Ul'dah - Faubourg de Thal |
| `menuisier/deblocage.md` | chef Timbermaster Beatin | Beatin, « Maître de guilde » (*Guildmaster*) | `ENpcResident#1000153` (+6 lignes) : Beatin |
| `menuisier/deblocage.md` | fournisseur Ferreol | Ferreol, « Produits de guilde » (*Guild Supplier*) | `ENpcResident#1000392` : Ferreol |
| `menuisier/specificites.md` | marteau à griffe | marteau arrache-clou (*Claw Hammer*) | `Item#2329` : Marteau arrache-clou |
| `forgeron/specificites.md` | marteaux, limes | marteau à panne croisée, lime (*File*) | `Item#2356` : Lime |
| `orfevre/specificites.md` | *Skyruin Barding* | Barde de Valigarmanda (*Skyruin Barding*) | `Item#43602` : Barde de Valigarmanda |
| `orfevre/specificites.md` | *Death's Halo* | Halo obscur (*Death's Halo*) | `Item#46116` : Halo obscur |
| `alchimiste/specificites.md` | *Paved in Solitude* (partition) | Rouleau “Paved in Solitude” (*Paved in Solitude Orchestrion Roll*) | `Item#45016` : Rouleau “Paved in Solitude” |
| `armurier/specificites.md` | barding de monture de spécialiste | Barde en électrope (*Electrope Barding*) | `Item#43603` : Barde en électrope |
| `cuisinier/specificites.md` | (absent) | état « Repu » (*Well Fed*) | `Status#48` : Repu |

### Récompenses des quêtes d'entrée en guilde

Lecture directe de `Quest` (`Reward`, `ItemCountReward`, `GilReward`) le 2026-12-29. Les notes disaient « les données du jeu ne montrent pas de gils » : c'était faux pour les huit métiers de la main.

| Quête | Ligne | Objet | Gils |
|---|---|---|---|
| La voie de la menuiserie | `Quest#65674` | Scie usée ×1 | 115 |
| La voie de la forge | `Quest#65827` | Marteau à panne croisée usé ×1 | 115 |
| La voie des plaques de métal | `Quest#65809` | Marteau à emboutir usé ×1 | 115 |
| La voie de l'orfèvrerie | `Quest#66144` | Marteau de ciseleur usé ×1 | 115 |
| La voie de la tannerie | `Quest#65641` | Couteau à pied usé ×1 | 115 |
| La voie de la couture | `Quest#66070` | Aiguille usée (*Rusty Needle*) ×1 | 115 |
| La voie de l'alchimie | `Quest#66111` | Alambic usé ×1 | 115 |
| La voie de la cuisine | `Quest#65807` | Poêle usée ×1 | 115 |

L'expérience (100 XP d'après le wiki) n'est pas un champ simple de la feuille : non relue, elle reste `[R]`.

## Relecture des neuf notes de fiabilité M
<a id="notes-m"></a>

### Ce que fabrique chaque métier (huit notes `specificites.md`)

Feuille `Recipe` (14 909 lignes lues, dont 13892 avec un objet produit). Pour chaque recette : le métier (`CraftType`) et la catégorie de l'objet produit (`ItemResult.ItemUICategory`, en français). Les catégories « Autre » et « Divers » sont omises.

| Métier | Recettes | Catégories les plus fréquentes |
|---|---|---|
| Métallurgie | 1968 | Arme de maraudeur 85, Arme de surineur 76, Métal 75, Arme de chevalier noir 71, Arme de pugiliste 70, Arme de machiniste 70, Arme de gladiateur 66, Arme de samouraï 59, Outil principal de forgeron 42, Outil principal de menuisier 41, Outil principal d'armurier 41, Outil principal d'orfèvre 41 |
| Armurerie | 1477 | Mains 148, Tête 124, Pieds 121, Torse 115, Métal 89, Bouclier 64, Outil principal d'alchimiste 41, Outil principal de cuisinier 41, Mobilier de table 27, Meuble 16, Jambes 12, Table 12 |
| Tannerie | 1880 | Pieds 439, Mains 305, Torse 149, Jambes 130, Tête 83, Cuir 69, Collier 40, Bracelet 36, Meuble 22, Bague 18, Boucle d'oreille 13, Arme de pugiliste 8 |
| Couture | 2004 | Jambes 460, Torse 389, Tête 260, Tissu 86, Mains 86, Meuble 28, Mobilier de table 26, Mascotte 24, Tapis 21, Tapisserie 15, Collier 15, Pieds 13 |
| Orfèvrerie | 2254 | Boucle d'oreille 238, Bague 234, Bracelet 196, Collier 188, Tête 147, Pierre 90, Arme d'astromancien 70, Arme de mage rouge 60, Arme à deux mains d'occultiste 57, Métal 48, Outil principal de couturier 41, Meuble 35 |
| Cuisine | 1094 | Plat ou boisson 412, Mobilier de table 66, Ingrédient 55, Réactif 8, Appât de pêche 5, Meuble de jardin 5, Jardinage 1, Meuble 1, Catalyseur 1, Teinture 1 |
| Menuiserie | 1588 | Meuble 109, Table 80, Arme d'hast 69, Arme d'archer 68, Bracelet 67, Bois 65, Arme à deux mains d'élémentaliste 63, Collier 60, Meuble de jardin 41, Mobilier mural 41, Outil principal de pêcheur 40, Boucle d'oreille 40 |
| Alchimie | 1627 | Réactif 192, Médicament 184, Tête 171, Rouleau pour orchestrion 87, Arme d'arcaniste 84, Arme d'érudit 69, Meuble de jardin 47, Boucle d'oreille 36, Mobilier de table 28, Collier 18, Arme d'élémentaliste 17, Meuble 14 |

Qui fabrique les outils (catégorie de l'objet → métier de la recette) :

- Outil principal d'alchimiste : Armurerie (41)
- Outil principal d'armurier : Métallurgie (41)
- Outil principal d'orfèvre : Métallurgie (41)
- Outil principal de botaniste : Métallurgie (40)
- Outil principal de couturier : Orfèvrerie (41)
- Outil principal de cuisinier : Armurerie (41)
- Outil principal de forgeron : Métallurgie (42)
- Outil principal de menuisier : Métallurgie (41)
- Outil principal de mineur : Métallurgie (40)
- Outil principal de pêcheur : Menuiserie (40)
- Outil principal de tanneur : Métallurgie (41)
- Outil secondaire d'alchimiste : Métallurgie (38)
- Outil secondaire d'armurier : Métallurgie (37)
- Outil secondaire d'orfèvre : Menuiserie (37)
- Outil secondaire de botaniste : Métallurgie (37)
- Outil secondaire de couturier : Menuiserie (37)
- Outil secondaire de cuisinier : Métallurgie (38)
- Outil secondaire de forgeron : Métallurgie (37)
- Outil secondaire de menuisier : Métallurgie (38)
- Outil secondaire de mineur : Métallurgie (37)
- Outil secondaire de tanneur : Métallurgie (38)

Catégories fabriquées par un seul métier : « Arme d'arcaniste » (Alchimie, 84), « Arme d'érudit » (Alchimie, 69), « Arme de faucheur » (Métallurgie, 23), « Arme de pistosabreur » (Métallurgie, 37), « Bois » (Menuiserie, 65), « Médicament » (Alchimie, 184), « Plat ou boisson » (Cuisine, 412).

Recettes de spécialiste de niveau 100 citées : Barde de Valigarmanda (*Skyruin Barding*, Orfèvrerie, ★), Halo obscur (*Death's Halo*, Orfèvrerie, ★★★), Rouleau “Paved in Solitude” (Alchimie, ★), Barde en électrope (*Electrope Barding*, Armurerie) : toutes avec `IsSpecializationRequired` vrai.

Bilan par note (affirmation → sort) :

| Note | Confirmé par les recettes : passe en `[O]` | Reste `[M]` ou `[R]` |
|---|---|---|
| `menuisier/specificites.md` | bois, meubles, armes d'hast, d'archer et d'élémentaliste, boucliers, cannes à pêche, outil secondaire de l'Orfèvre et du Couturier ; scie et marteau fabriqués par le Forgeron | « utile pour décorer sa maison » `[M]` ; le bois brut vient du Botaniste `[M]` |
| `forgeron/specificites.md` | armes de pugiliste, gladiateur, maraudeur ; ses outils et ceux d'autres métiers | le minerai vient du Mineur `[R]` (wiki, comme avant) |
| `armurier/specificites.md` | pièces d'armure, boucliers, outils principaux de l'Alchimiste et du Cuisinier ; barde de spécialiste ; outils fabriqués par le Forgeron | armures « lourdes », « de tank » `[M]` ; minerai `[R]` |
| `orfevre/specificites.md` | bijoux (quatre catégories), aiguilles du Couturier, deux recettes de spécialiste, outil secondaire venu du Menuisier | minerai et gemmes `[R]` |
| `tanneur/specificites.md` | cuir (69 recettes sur 71), pieds, mains, torse, jambes | origine des peaux `[M]` ; « en cuir » pour l'équipement `[M]` |
| `couturier/specificites.md` | tissu (86 sur 89), jambes, torse, tête ; aiguilles fabriquées par l'Orfèvre | utilité pour les mirages `[M]` ; origine des fibres `[M]` |
| `alchimiste/specificites.md` | tous les « Médicament », réactifs, rouleaux, armes d'arcaniste et d'érudit ; recette de spécialiste ; alambics fabriqués par l'Armurier | « potions de combat » `[M]` ; origine des ingrédients `[M]` |
| `cuisinier/specificites.md` | tous les « Plat ou boisson », ingrédients ; poêles fabriquées par l'Armurier ; état « Repu » | effet des repas sur les statistiques et l'XP `[M]` ; origine des ingrédients `[M]` |

Les huit notes passent de `fiabilite: M` à `fiabilite: O` (étiquette dominante). Termes français maison corrigés au passage : « couteau à tête » → Couteau à pied (`Item#2417`), « marteau à ciseler » → Marteau de ciseleur (`Item#2392`), « marteau à griffe » → Marteau arrache-clou (`Item#2329`), « la Botaniste » → le Botaniste.

### `general/rotations-par-palier.md`

Niveaux relus dans `CraftAction` et `Action` (lignes du Menuisier) : Vénération 15, Dernières vérifications 42, Bénédiction de Byregot 50, Mémoire musculaire 54, Manipulation 65, Réparation totale 98, Main suprême 100 : conformes. Les enchaînements eux-mêmes ne se lisent dans aucune feuille : la note garde `fiabilite: M`.

## Notes générales et commandes spéciales
<a id="general"></a>

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `general/manuels-xp-et-nourriture.md` | Earth and Water | « Terre et eau » (*Earth and Water*) | `CompanyAction#2` : Terre et eau |
| `general/manuels-xp-et-nourriture.md` | (absent) | « Être en bonnes mains » (*Helping Hand*) | `CompanyAction#3` : Être en bonnes mains |
| `general/manuels-xp-et-nourriture.md` | boucles d'oreilles Ala Mhigan | Boucles d'oreilles mhigoises (*Ala Mhigan Earrings*) | `Item#16039` : Boucles d'oreilles mhigoises |
| `general/assignats-artisan.md` | Cosmocredits | crédits cosmiques (*Cosmocredit*) | `Item#45690` : Crédit cosmique |
| `general/recettes-de-maitre.md` | Master XI, Master XII | *Menuiserie experte XI*, *XII* (*Master Carpenter XI*, *XII*) | `Item#44123` : Menuiserie experte XI |
| `general/equipement-par-palier.md` | Thunderyards | « des Prés fulgurants » (*Thunderyards*) | `Item#43314` : Casquette des créations en soie des Prés fulgurants |
| `general/equipement-par-palier.md` | Ra'Kaznar | « de Ra'Kaznar » | `Item#43263` : Scie de Ra'Kaznar |
| `general/equipement-par-palier.md` | Rise | « d'éclairé » (*-rise*) | `Item#43348` : Scie d'éclairé de l'établi |
| `general/equipement-par-palier.md` | Everseeker's | « de bourlingueur invétéré » | `Item#44411` : Scie de bourlingueur invétéré |
| `general/equipement-par-palier.md` | Innovator's | « d'innovateur » | `Item#46283` : Scie d'innovateur |
| `general/equipement-par-palier.md` | Crested | « du paon bleu » | `Item#47185` : Chemise des créations du paon bleu |
| `general/equipement-par-palier.md` | Gold Thumb's | « de la main dorée » | `Item#47163` : Scie de la main dorée |
| `general/equipement-par-palier.md` | Star Tech | « de technologie interstellaire » | `Item#49326` : Scie de technologie interstellaire |
| `general/equipement-par-palier.md` | *Tools of the Stars* | outils « des constellations » (*Saw of Stars*) | `Item#51778` : Scie des constellations |
| `general/equipement-par-palier.md` | *Afflatus* | « de l'inspiration manuelle » | `Item#39825` : Scie de l'inspiration manuelle |
| `general/equipement-par-palier.md` | *Soph's* | « de sapiens » (*-soph's*) | `Item#35468` : Scie de sapiens de l'établi |
| `general/equipement-par-palier.md` | *Perfectionist's* | « de perfectionniste » | `Item#37703` : Scie de perfectionniste |
| `general/equipement-par-palier.md` | *Pactmaker's* | « des associés » | `Item#36695` : Pioche des associés |
| `general/equipement-par-palier.md` | *Indagator's* | « d'indagator » | `Item#38890` : Scie d'indagator |
| `general/equipement-par-palier.md` | Splendorous | « des merveilles » (*Splendorous*) | `Item#38715` : Scie des merveilles |
| `general/equipement-par-palier.md` | *Lodestar* | « superstellaires » (*Lodestar*) | `Item#41191` : Scie superstellaire |
| `general/equipement-par-palier.md` | Godgyth (sans titre) | « Équipements et réparations » (*Merchant & Mender*) | `ENpcResident#1052589` (+6 lignes) : Godgyth |
| `livraisons-personnalisees/deblocage.md` | *Go West, Craftsman* | De nouveaux horizons (*Go West, Craftsman*) | `Quest#67634` (cache `quetes-jeu.json`), niveau 60 |
| `livraisons-personnalisees/deblocage.md` | *Arms Wide Open* | Zhloe Aliapoh et ses commandes spéciales (*Arms Wide Open*) | `Quest#67087` (cache `quetes-jeu.json`), niveau 60 |
| `general/recettes-de-maitre.md` | *Wayback Machine* | Discussion ancestrale (*Wayback Machine*) | `Quest#69674` (cache `quetes-jeu.json`), niveau 90 |
| `general/recettes-de-maitre.md` | *The Promised Star* | L'amitié brille sous les étoiles (*The Promised Star*) | `Quest#69681` (cache `quetes-jeu.json`), niveau 90 |
| `general/recettes-de-maitre.md` | *Sharlayan Cuisine* | L'avenir des papilles sharlayanaises (*Sharlayan Cuisine*) | `Quest#69688` (cache `quetes-jeu.json`), niveau 90 |
| `general/equipement-par-palier.md` | *Expanding House of Splendors* (*Le marché insulaire*) : ordre inversé | Le marché insulaire (*Expanding House of Splendors*) | `Quest#69711` (cache `quetes-jeu.json`), niveau 80 |
| `general/assignats-artisan.md` | *Dawn of a New Deal* | Un marché avec Rhodina (*Dawn of a New Deal*) | `Quest#70544` (cache `quetes-jeu.json`), niveau 90 |
| `general/leveling-rapide.md` | *Inscrutable Tastes* | De nouvelles collections (*Inscrutable Tastes*) | `Quest#67631` (cache `quetes-jeu.json`), niveau 50 |

Catégorie de journal des trois quêtes de l'académie (lecture directe de `Quest.JournalGenre`) : `Quest#69674` → « Quêtes du département d'archéologie », classes FRG ARM ORF ; `Quest#69681` → « Quêtes du département d'astronomie », MEN TAN COU ; `Quest#69688` → « Quêtes du département de médecine », ALC CUI.

Niveaux d'objet relus dans `Item.LevelItem` : Ra'Kaznar et Prés fulgurants 690, éclairé 700, bourlingueur invétéré et innovateur 720, paon bleu, main dorée et technologie interstellaire 750, constellations 780 ; sapiens 570, perfectionniste et associés 590, inspiration et indagator 620, merveilles 570, cristallin 620, superstellaire 640 : conformes aux notes.

Le bonus « Terre et eau » (`CompanyAction#2`) : « L'expérience obtenue en récoltant augmente de 5% pendant 24 heures » ; « Être en bonnes mains » (`CompanyAction#3`) : la même chose « en synthétisant ». Le wiki cite le premier dans une liste de bonus d'artisan : la note le signale.

### Compléments du 2026-12-29 (seconde relecture)

- Meule : `Item#2413` « Meule en grenat » (*Garnet Grinding Wheel*), catégorie « Outil secondaire d'orfèvre » ; les 37 recettes de cette catégorie en Menuiserie produisent toutes un objet dont le nom commence par « Meule ».
- Masques du Menuisier : 14 recettes de Menuiserie dans la catégorie « Tête », dont « Masque d'incantateur en hêtre » (*Beech Mask of Casting*) et « Masque de soigneur en hêtre ».
- Groupes de Cristarium, lecture directe de `Quest` : `Quest#68763` « Quêtes des métallurgistes », classes FRG ARM ORF ; `Quest#68766` « Quêtes des façonniers », MEN TAN COU ; `Quest#68769` « Quêtes des préparateurs », ALC CUI (niveau 70).
- « Sertissage avancé » n'est lu que dans `Completion#1628` (dictionnaire de saisie automatique), pas dans un libellé de menu ; c'est aussi le terme de la famille `systemes/materias/`.

## Termes français maison remplacés par le terme du jeu
<a id="termes-francais"></a>

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `livraisons-personnalisees/*, general/*, */monter-rapidement.md` | livraisons personnalisées | commandes spéciales | `Addon#5700` (+2 lignes) : Commandes spéciales |
| `general/leveling-rapide.md, assignats, equipement, */monter-rapidement.md` | Restauration d'Ishgard | Reconstruction d'Ishgard | `Addon#12750` (+1 lignes) : Reconstruction d'Ishgard |
| `general/fonctionnement.md` | état Médiocre | Mauvais | `Addon#229` : Mauvais |
| `general/fonctionnement.md, recettes-de-maitre.md` | journal d'artisanat | carnet d'artisanat | `Addon#1400` : Carnet d'artisanat |
| `general/recettes-de-maitre.md` | onglet « Recettes de maître » | « Recettes expertes » | `Addon#14212` : Recettes expertes |
| `general/actions-qualite.md, rotations, synthese-rapide` | recettes expert | recettes avancées | `Addon#1452` (+1 lignes) : Recettes avancées |
| `general/leveling-rapide.md` | Carnet d'objectifs hebdomadaire | Carnet d'objectifs | `Addon#8150` : Carnet d'objectifs |
| `general/leveling-rapide.md` | livraisons de fonction du Crystarium | Livraisons de Cristarium | `Addon#12571` (+1 lignes) : Livraisons de Cristarium / Livraisons de la halle du Juste |
| `general/leveling-rapide.md` | livraisons de fonction du Studium | Livraisons de l'académie | `Addon#14440` : Livraisons de l'académie |
| `general/synthese-rapide-et-recyclage.md` | XP de lien spirituel | symbiose | `Addon#499` (+2 lignes) : Symbiose |
| `general/statistiques-et-materias.md, equipement` | surfusion, pentameld | sertissage avancé | `Completion#1628` : Sertissage avancé |
| `*/elements-a-debloquer.md` | « New Game Plus » | Nouvelle partie + | `Addon#13352` : Nouvelle partie + |

S'y ajoutent les trois noms d'outils et « la Botaniste » de la section précédente, « collectables » → « objets collectionnables » (`Addon#1055`), « boucles d'oreilles Ala Mhigan » et « Cosmocredits » (tableau des notes générales). L'ancien terme est gardé une fois entre parenthèses ou dans le titre pour la recherche (« livraisons personnalisées », « surfusion »). Les identifiants des notes, les noms de dossiers et les étiquettes ne changent pas.

## Noms introuvables ou laissés tels quels
<a id="introuvables"></a>

- *Rested EXP* (« XP reposée ») : aucune ligne de ce nom dans `Addon`, `Status` ni `Completion` ; laissé tel quel.
- Rubrique *Master Recipes* des marchands d'assignats : `Addon#14212` donne « Recettes expertes » pour l'onglet du carnet ; le libellé de la rubrique du marchand n'a pas été trouvé : `[?]` dans la note.
- Ensembles *-soph's* et *-rise* : le wiki écrit *Soph's* et *Rise* ; dans le jeu les objets s'appellent *Millsoph's*, *Fieldsoph's*, *Millrise*, *Fieldrise*… selon le métier. La note donne le qualificatif français commun (« de sapiens », « d'éclairé ») et un exemple.
- *Tools of the Stars* : aucun objet de ce nom ; les outils de niveau d'objet 780 s'appellent *Saw of Stars*, *Hatchet of Stars*… (« … des constellations »).
- *Rral Soj Metalwares* : les données anglaises écrivent « XRral Soj Metalwares » (`JournalGenre#211`, `QuestRedoChapterUI#199`, `Addon#14451`), sans doute une coquille ; les notes gardent la graphie du wiki et le signalent.
- Noms des PNJ *Guiding Star*, *Redolent Rose*, *Serendipity* : identiques en français dans `ENpcResident` ; inchangés.
- « Points d'artisanat » (développé de PS), *FC buffs*, « tome de maître » : non cherchés ou non trouvés ; laissés tels quels.

## Limites
<a id="limites"></a>

- Non relus : prix en assignats, coûts, plafonds, coordonnées, niveaux des livraisons de fonction, règles hebdomadaires des commandes spéciales, numéros de patch.
- La feuille `SatisfactionNpc` a été téléchargée mais le tableau des douze clients n'a pas été recoupé ligne à ligne (il l'avait été le 2026-12-06).
- La répartition des métiers dans les groupes de Cristarium et les départements de l'académie est lue pour une quête par groupe, pas pour toutes.
- Les comptes de recettes sont ceux du patch 7.58 ; une recette compte une fois par métier qui la fabrique.
- Rien n'a été contrôlé en jeu : les libellés viennent des feuilles, pas d'une capture d'écran.
