# Audit des noms du jeu : `.kb/game/systemes/`

Lecture des noms français officiels dans les données du jeu, faite les 2026-12-28 et 2026-12-29 pour corriger les notes de ce dossier (hors `donjons-sans-fond/`).

## Source lue {#source}

- **XIVAPI v2**, `https://v2.xivapi.com/api/sheet/<Feuille>?fields=Name@lang(fr),Name@lang(en)` (ou `Singular`, `Text`, `Masculine` selon la feuille), consultée le 2026-12-28. Version des données : `a6763f1ad063eb10` (patch 7.58), schéma `exdschema@2:rev:e773c41a90aed788cf4c1c48469fa85618ef01fb`.
- Feuilles lues en entier, en français et en anglais : `Quest`, `Item`, `EventItem`, `ContentFinderCondition`, `ENpcResident`, `BNpcName`, `PlaceName`, `Mount`, `Companion`, `Fate`, `DynamicEvent`, `Adventure`, `Stain`, `Title`, `Achievement`, `Action`, `CraftAction`, `Status`, `MainCommand`, `Addon`, `Completion`, `Leve`, `Emote`, `ContentsNote`, `ContentRoulette`, `ContentType`, `WeeklyBingoText`, `BeastTribe`, `GrandCompany`, `CompanyAction`, `GCRankLimsaMaleText`, `GCRankUldahMaleText`, `GCRankGridaniaMaleText`, `Weather`, `PublicContent`, `MKDSupportJob`, `JournalGenre`, `HowTo`, `EObjName`, `GeneralAction`.
- Lues à la demande par `/api/search` ou `/api/sheet` : `BuddyEquip`, `BeastReputationRank`, `GcArmyExpedition`, `GcArmyTraining`, `BgcArmyAction`, et le donneur de quelques quêtes (`Quest.IssuerStart`).
- Tout ce qui est repris de ces feuilles vaut `[O]` (données du jeu). Les chiffres des notes (prix, coûts, plafonds, récompenses) n'ont pas été relus ici.

## Méthode {#methode}

1. Un script a cherché dans chaque note les noms anglais présents dans les feuilles (avec ou sans italique, guillemets, tableau) et les a remplacés par le nom français de la même ligne de feuille, suivi de l'anglais en italique à la première mention.
2. Chaque note du dossier a ensuite été relue en entier : contrôle de la feuille retenue selon le contexte (donjon, lieu, PNJ, monstre, objet), grammaire, noms que le script avait manqués, gloses françaises qui n'étaient pas celles du jeu.
3. Contrôle final automatique : aucun chiffre, lien ni en-tête (hors `titre`, `resume`, `maj`, `perime_apres`, `sources`) n'a changé.

La colonne « Feuille » donne la feuille et le numéro de ligne quand il a été relevé.

## Trois noms signalés par l'audit du 2026-12-28 {#trois-noms}

- Teinture *Rose Pink* : `Stain#7` donne « Rose floral » (la note disait « Rose pâle »). Corrigé.
- *Mech Ops* : `PlaceName#5300`, `Addon#16724`, `Addon#16738` et sept lignes de `ENpcResident` donnent « Interventions mécaniques » (la note disait « Opérations de robots »). Corrigé.
- *Hunting Log* : `MainCommand#8`, `Addon#1880`, `Addon#1888`, `Addon#8603` et `HowTo#45` donnent « Bestiaire » ; `Addon#8604` donne « Bestiaire (GC) ». Les hauts faits `Achievement#728` à `#738` et `#1051` (*Bump on a Log: …*) s'appellent « Carnet de chasse : … ». Le propriétaire a retenu « Bestiaire » le 2026-12-29 : appliqué dans les six notes de `grandes-compagnies/` qui en parlent, « carnet de chasse » gardé une fois entre parenthèses, nom exact des hauts faits inchangé, fichier et identifiant `carnet-de-chasse-de-compagnie` non renommés.
- *Aether Currents* : `MainCommand#67` donne « Vents éthérés ». Terme retenu par le propriétaire le 2026-12-28 ; appliqué dans `montures/` (trois notes), « courants éthérés » gardé une fois entre parenthèses.

## Carnet d'exploration, entrées 1 à 80 {#carnet-exploration}

Les lignes 1 à 80 de `Adventure` (`#2162688` à `#2162767`) suivent l'ordre du carnet : 79 noms anglais sur 80 sont identiques à ceux des notes (le 8 s'écrit *The Brewer's Beacon* dans le jeu). Nom français : `Adventure.Name` ; zone : `Adventure.Level.Territory.PlaceName` ; émote : `Adventure.Emote`.

Écart corrigé : pour les entrées 24, 54 et 80, le jeu attend l'émote « S'asseoir par terre » (*Sit on Ground*, `Emote#52`) et non « S'asseoir » (*Sit*) comme le disait le wiki. Coordonnées, météo et heures : non relues.

## aleas {#aleas}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `aleas-boss-speciaux.md` | A Finale Most Formidable | Formidable : l'arme secrète | Fate#1464 |
| `aleas-boss-speciaux.md` | A Horse Outside | Défi : l'étalon survolté | Fate#1103 |
| `aleas-boss-speciaux.md` | Chi | Khi (*Chi*) | BNpcName#10400 |
| `aleas-boss-speciaux.md` | Devout Pilgrims vs. Daivadipa | Le culte des Mrga : le faux dieu | Fate#1763 |
| `aleas-boss-speciaux.md` | Forêt noire ; Tension | Forêt de Sombrelinceul (*The Black Shroud*) ; Désespérance (*Tension*) | PlaceName#23 ; Weather#20 |
| `aleas-boss-speciaux.md` | He Taketh It with His Eyes | Défi : contre-traque | Fate#506 |
| `aleas-boss-speciaux.md` | Mascot Murder | Mica le mu : le grand final | Fate#1922 |
| `aleas-boss-speciaux.md` | Mica ; Mémoire vivante | Mica le mu (*Mica the Magical Mu*) ; La Mémoire vivante (*Living Memory*) | BNpcName#13049 ; PlaceName#4510 |
| `aleas-boss-speciaux.md` | Steel Reign | Défi : le Chevalier des ombres | Fate#196 |
| `aleas-boss-speciaux.md` | The Serpentlord Seethes | Ttokrrone : lutte ensablée | Fate#1871 |
| `astuces.md` | Vierge solitaire | jouvencelle délaissée | BNpcName#6737 |
| `rangs-partages-et-gemmes.md` | Clerk PX-0029 | sentinelle PX-0027 (*Clerk PX-0029*) | ENpcResident#1049528 |
| `rangs-partages-et-gemmes.md` | Labyrinthos | Le Labyrinthos | PlaceName#3708 |
| `rangs-partages-et-gemmes.md` | « ALÉAS partagés » | « ALÉA » (*Shared FATE*) | MainCommand#84 |
| `types-d-aleas.md` | Firmament | Azurée | PlaceName#3435 |
| `types-d-aleas.md` | monstres notoires | monstres célèbres (*notorious monsters*) | Completion#1430 |
| `types-d-aleas.md` | « Pots persistants » | « Pas de pot pour les pots » (*Persistent Pots*) | Fate#1976 |
| `xp-et-twist-of-fate.md` | The Forlorn | Délaissé | BNpcName#6738 |
| `xp-et-twist-of-fate.md` | Twist of Fate | ALÉA de l'expérience | Status#1288 |
| `xp-et-twist-of-fate.md` | Twist of Fate | ALÉA de l'expérience (*Twist of Fate*) | Status#1288 |
| `xp-et-twist-of-fate.md` | Twist of Fate (Vierge solitaire) | ALÉA de l'expérience (jouvencelle délaissée) | Status#1288 ; BNpcName#6737 |
| `xp-et-twist-of-fate.md` | Vierge solitaire (*Forlorn Maiden*) | jouvencelle délaissée (*Forlorn Maiden*) | BNpcName#6737 |
| `xp-et-twist-of-fate.md` | Vierge solitaire ; Twist of Fate | jouvencelle délaissée ; ALÉA de l'expérience | Status#1288 ; BNpcName#6737 |

## bozja {#bozja}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `actions-oubliees.md` | **fragments oubliés** (*forgotten fragments*) | **éclats oubliés** (*forgotten fragments*) | Completion#4025 |
| `actions-oubliees.md` | *lost finds cache* ; *lost finds holster* ; quête de holster | malle du rappel (*lost finds cache*) ; mémento (*lost finds holster*) ; quête du mémento | Addon#13875 ; Addon#13820 |
| `actions-oubliees.md` | L'appraiser de la Résistance | L'expert de la résistance (*Resistance appraiser*) | ENpcResident#1032389 ; PlaceName#3529 |
| `actions-oubliees.md` | fragments de compétence, de préparation et de prudence | éclats de perfectionnement, de soutien et de guérison | Item#30886 ; Item#30885 ; Item#30888 |
| `actions-oubliees.md` | fragments oubliés ; holster | éclats oubliés ; mémento | Completion#4025 ; Addon#13820 |
| `carrefour.md` | opérations de terrain | missions d'exploration (Field Operations) | Addon#2307 |
| `carrefour.md` | « Save the Queen: Blades of Gunnhildr » | « Garde-la-Reine » (*Save the Queen: Blades of Gunnhildr*) | JournalGenre#301 |
| `castrum-delubrum.md` | Castrum Lacus Litore (*The Battle of Castrum Lacus Litore*) | Assaut sur Castrum Lacus Litore (*The Battle of Castrum Lacus Litore*) | DynamicEvent#16 |
| `castrum-delubrum.md` | Party Finder | Recherche d'équipe (*Party Finder*) | MainCommand#57 |
| `castrum-delubrum.md` | version sadique (*Savage*) | Delubrum Reginae (sadique) (*Delubrum Reginae (Savage)*) | ContentFinderCondition#761 |
| `conseils.md` | Party Finder | Recherche d'équipe (*Party Finder*) | MainCommand#57 |
| `deblocage.md` | (anglais absent) | (*Fit for a Queen*) | Quest#69562 |
| `deblocage.md` | (anglais absent) | (*Path to the Past*) ; (*The Bozja Incident*) ; (*Fire in the Forge*) | Quest#69371 ; Quest#69372 ; Quest#69380 |
| `deblocage.md` | (anglais absent) | (*Vows of Virtue, Deeds of Cruelty*) | Quest#69218 |
| `deblocage.md` | Futures Rewritten | Avenirs réécrits | Quest#69552 |
| `deblocage.md` | Party Finder désactivé | Recherche d'équipe (*Party Finder*) désactivée | MainCommand#57 |
| `escarmouches-affrontements.md` | *Resistance Recruitment* (« Recrutement de la Résistance » non vérifié `[?]`) | « Affrontements en cours » (*Resistance Recruitment*) `[O]` | Addon#13821 |
| `escarmouches-affrontements.md` | actions perdues | actions oubliées | Action#21023 |
| `escarmouches-affrontements.md` | l'intendant de la Résistance, Utya's Aegis (Avant-poste d'Utya) | la tacticienne (*Resistance quartermaster*), Avant-poste d'Utya (*Utya's Aegis*) | ENpcResident#1034202 ; PlaceName#3529 |
| `rang-et-faits-d-armes.md` | L'Alermuc Climb | Bourg d'Alermuc (*The Alermuc Climb*) | PlaceName#3538 |
| `rang-et-faits-d-armes.md` | Law's Order | verdict des Juges (*Law's Order*) | Item#32651 |
| `rang-et-faits-d-armes.md` | Old Bozja | Ancienne Bozja | PlaceName#3537 |
| `rang-et-faits-d-armes.md` | Plateau de l'Ouest | Plateau ouest (*The Western Plateau*) | PlaceName#3669 |
| `rang-et-faits-d-armes.md` | Plateau du Nord | Plateau nord (*The Northern Plateau*) | PlaceName#3670 |
| `rang-et-faits-d-armes.md` | « shout » | « Hurler » (*Shout*) | Addon#645 |
| `zadnor.md` | (anglais absent) | (*Fit for a Queen*) | Quest#69562 |
| `zadnor.md` | (anglais absent) | (*Resolve Unshaken*) | Quest#69621 |
| `zadnor.md` | Futures Rewritten | Avenirs réécrits | Quest#69552 |
| `zadnor.md` | Le Dalriada (*The Dalriada*, « Le Dalriada ») | Assaut sur le Dalriada (*The Dalriada*) | DynamicEvent#32 |
| `zadnor.md` | pièces de mythril et de platine de Bozja | pièces bozjiennes en mithril (*Bozjan Mythril Coin*) et en platine (*Bozjan Platinum Coin*) | Item#33886 ; Item#33796 |
| `zadnor.md` | plateau du Sud, de l'Ouest, du Nord | Plateau sud, Plateau ouest, Plateau nord | PlaceName#3668 ; PlaceName#3669 ; PlaceName#3670 |
| `zadnor.md` | « cristaux du volcan émotionnel » | cristaux du volcan émotionnel (*Raw Emotion*) | Item#33767 |

## carnet-exploration {#carnet-exploration}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `arr-1-a-40.md` | Apkallu Falls | Chutes de l'Apkallu | Adventure#2162697 |
| `arr-1-a-40.md` | Barracuda Piers | Quais du barracuda | Adventure#2162688 |
| `arr-1-a-40.md` | Bentbranch Meadows | Ranch de Brancharquée | Adventure#2162698 |
| `arr-1-a-40.md` | Camp Bronze Lake | Camp du lac d'Airain | Adventure#2162717 |
| `arr-1-a-40.md` | Camp Overlook | Camp du Guet | Adventure#2162721 |
| `arr-1-a-40.md` | Camp Skull Valley | Camp de la vallée du Crâne | Adventure#2162715 |
| `arr-1-a-40.md` | Central Shroud | Forêt centrale | PlaceName#54 |
| `arr-1-a-40.md` | Central Thanalan | Thanalan central | PlaceName#43 |
| `arr-1-a-40.md` | Comfort | Consoler | Emote#9 |
| `arr-1-a-40.md` | East Shroud | Forêt de l'est | PlaceName#55 |
| `arr-1-a-40.md` | Eastern La Noscea | Noscea orientale | PlaceName#32 |
| `arr-1-a-40.md` | Eastern Thanalan | Thanalan oriental | PlaceName#44 |
| `arr-1-a-40.md` | Gullperch Tower | Tour de la Mouette | Adventure#2162712 |
| `arr-1-a-40.md` | Haukke Manor | Manoir des Haukke | Adventure#2162727 |
| `arr-1-a-40.md` | Hidden Falls | Chute cachée | Adventure#2162711 |
| `arr-1-a-40.md` | Highbridge | Le Viaduc | Adventure#2162707 |
| `arr-1-a-40.md` | Jijiroon's Trading Post | Comptoir de Jijiroon | Adventure#2162719 |
| `arr-1-a-40.md` | La Thagran Eastroad | Route orientale de la Thagran | Adventure#2162692 |
| `arr-1-a-40.md` | Limsa Lominsa Lower Decks | Limsa Lominsa - L'Entrepont | PlaceName#29 |
| `arr-1-a-40.md` | Limsa Lominsa Upper Decks | Limsa Lominsa - Le Tillac | PlaceName#28 |
| `arr-1-a-40.md` | Little Solace | Le Refuge | Adventure#2162700 |
| `arr-1-a-40.md` | Lookout | Scruter | Emote#22 |
| `arr-1-a-40.md` | Lower La Noscea | Basse-Noscea | PlaceName#31 |
| `arr-1-a-40.md` | Middle La Noscea | Noscea centrale | PlaceName#30 |
| `arr-1-a-40.md` | New Gridania | Nouvelle Gridania | PlaceName#52 |
| `arr-1-a-40.md` | Old Gridania | Vieille Gridania | PlaceName#53 |
| `arr-1-a-40.md` | Outer La Noscea | Noscea extérieure | PlaceName#350 |
| `arr-1-a-40.md` | Pray | Prier | Emote#58 |
| `arr-1-a-40.md` | Red Rooster Stead | Métairie du Coq rouge | Adventure#2162694 |
| `arr-1-a-40.md` | Royal Promenade | Promenade royale | Adventure#2162701 |
| `arr-1-a-40.md` | Salute | Saluer | Emote#31 |
| `arr-1-a-40.md` | Seasong Grotto | Stèle du chant marin | Adventure#2162690 |
| `arr-1-a-40.md` | Sit | S'asseoir | Emote#50 |
| `arr-1-a-40.md` | Sit on Ground | S'asseoir par terre | Emote#52 |
| `arr-1-a-40.md` | Summerford Farms | Vergers d'Estival | Adventure#2162709 |
| `arr-1-a-40.md` | The Astalicia | Astalicia | Adventure#2162689 |
| `arr-1-a-40.md` | The Bannock | Le Bannock | Adventure#2162726 |
| `arr-1-a-40.md` | The Brewer's Beacon | Phare des Brasseurs | Adventure#2162695 |
| `arr-1-a-40.md` | The Carline Canopy | Don de Figaga | Adventure#2162724 |
| `arr-1-a-40.md` | The Floating City of Nym | Cité flottante de Nym | Adventure#2162720 |
| `arr-1-a-40.md` | The Gold Court | Cour dorée | Adventure#2162702 |
| `arr-1-a-40.md` | The Grey Fleet | Flotte grise | Adventure#2162710 |
| `arr-1-a-40.md` | The Hermit's Hovel | Masure de l'ermite | Adventure#2162723 |
| `arr-1-a-40.md` | The Invisible City | La Cité invisible | Adventure#2162706 |
| `arr-1-a-40.md` | The Jewel of the Desert | Ul'dah | Adventure#2162703 |
| `arr-1-a-40.md` | The Lancers' Guild | Guilde des maîtres d'hast | Adventure#2162725 |
| `arr-1-a-40.md` | The Leatherworkers' Guild | Guilde des tanneurs | Adventure#2162696 |
| `arr-1-a-40.md` | The Lonely Giant | Le géant solitaire | Adventure#2162705 |
| `arr-1-a-40.md` | The Navigator | Statue de Llymlaen | Adventure#2162713 |
| `arr-1-a-40.md` | The Ruins of Sil'dih | Vestiges de Sil'dih | Adventure#2162704 |
| `arr-1-a-40.md` | The Salt Strand | Atolls de sel | Adventure#2162693 |
| `arr-1-a-40.md` | The Sanctum of the Twelve | Sanctuaire des Douze | Adventure#2162699 |
| `arr-1-a-40.md` | The Ship Graveyard | Cimetière de bateaux | Adventure#2162714 |
| `arr-1-a-40.md` | The Skylift | Ascenciel | Adventure#2162691 |
| `arr-1-a-40.md` | Tidegate | Barrages du nord et du sud | Adventure#2162716 |
| `arr-1-a-40.md` | U'Ghamaro Mines | Mines d'U'Ghamaro | Adventure#2162722 |
| `arr-1-a-40.md` | Ul'dah - Steps of Thal | Ul'dah - Faubourg de Thal | PlaceName#41 |
| `arr-1-a-40.md` | Upper La Noscea | Haute-Noscea | PlaceName#34 |
| `arr-1-a-40.md` | Western La Noscea | Noscea occidentale | PlaceName#33 |
| `arr-1-a-40.md` | Western Thanalan | Thanalan occidental | PlaceName#42 |
| `arr-1-a-40.md` | Woad Whisper Canyon | Canyon des Chuchotements | Adventure#2162708 |
| `arr-41-a-80.md` | Abandoned Amajina Mythril Mine | Mine de mithril abandonnée | Adventure#2162754 |
| `arr-41-a-80.md` | Alder Springs | Sources de l'Aulne | Adventure#2162737 |
| `arr-41-a-80.md` | Black Brush Station | Gare de Roncenoire | Adventure#2162740 |
| `arr-41-a-80.md` | Bluefog | Brumebleue | Adventure#2162752 |
| `arr-41-a-80.md` | Boulder Downs | Coteaux rocheux | Adventure#2162759 |
| `arr-41-a-80.md` | Buscarron's Druthers | Au Choix de Buscarron | Adventure#2162731 |
| `arr-41-a-80.md` | Camp Dragonhead | Camp de la Tête du dragon | Adventure#2162762 |
| `arr-41-a-80.md` | Central Shroud | Forêt centrale | PlaceName#54 |
| `arr-41-a-80.md` | Central Thanalan | Thanalan central | PlaceName#43 |
| `arr-41-a-80.md` | Ceruleum Pipeline | Céruléoducs | Adventure#2162751 |
| `arr-41-a-80.md` | Coerthas Central Highlands | Hautes terres du Coerthas central | PlaceName#63 |
| `arr-41-a-80.md` | East Shroud | Forêt de l'est | PlaceName#55 |
| `arr-41-a-80.md` | East Watchtower | Tour de guet est | Adventure#2162750 |
| `arr-41-a-80.md` | Eastern Thanalan | Thanalan oriental | PlaceName#44 |
| `arr-41-a-80.md` | Fallen Neurolink | Ombrage du Météore | Adventure#2162736 |
| `arr-41-a-80.md` | Gate of Nald | Porte de Nald | Adventure#2162741 |
| `arr-41-a-80.md` | Ixali Logging Grounds | Site de déboisement ixal | Adventure#2162735 |
| `arr-41-a-80.md` | Lookout | Scruter | Emote#22 |
| `arr-41-a-80.md` | Minotaur Malm | Malm du Minotaure | Adventure#2162749 |
| `arr-41-a-80.md` | Nald's Reflection | Thébaïde de Nald | Adventure#2162745 |
| `arr-41-a-80.md` | North Shroud | Forêt du nord | PlaceName#57 |
| `arr-41-a-80.md` | Northern Thanalan | Thanalan septentrional | PlaceName#46 |
| `arr-41-a-80.md` | Point | Montrer | Emote#27 |
| `arr-41-a-80.md` | Pray | Prier | Emote#58 |
| `arr-41-a-80.md` | Psych | Se motiver | Emote#30 |
| `arr-41-a-80.md` | Quarrymill | Moulin de la Carrière | Adventure#2162734 |
| `arr-41-a-80.md` | Rainbow Bridge | Cascade de l'arc-en-ciel | Adventure#2162729 |
| `arr-41-a-80.md` | Rathefrost | Hâtegel | Adventure#2162766 |
| `arr-41-a-80.md` | Raubahn's Push | La Poussée de Raubahn | Adventure#2162753 |
| `arr-41-a-80.md` | Salute | Saluer | Emote#31 |
| `arr-41-a-80.md` | Sit | S'asseoir | Emote#50 |
| `arr-41-a-80.md` | Sit on Ground | S'asseoir par terre | Emote#52 |
| `arr-41-a-80.md` | Snowcloak | Manteneige | Adventure#2162761 |
| `arr-41-a-80.md` | South Shroud | Forêt du sud | PlaceName#56 |
| `arr-41-a-80.md` | South Shroud Landing | Aérodrome de la Forêt du sud | Adventure#2162732 |
| `arr-41-a-80.md` | Southern Thanalan | Thanalan méridional | PlaceName#45 |
| `arr-41-a-80.md` | Thal's Respite | Sursis de Thal | Adventure#2162744 |
| `arr-41-a-80.md` | The Burning Wall | Le Mur incandescent | Adventure#2162742 |
| `arr-41-a-80.md` | The Crystal Tower | Tour de Cristal | Adventure#2162765 |
| `arr-41-a-80.md` | The Frozen Fang | Cadavre de dragon | Adventure#2162757 |
| `arr-41-a-80.md` | The Fury's Gaze | L'Œil de la Conquérante | Adventure#2162760 |
| `arr-41-a-80.md` | The Golden Bazaar | Bazar doré | Adventure#2162743 |
| `arr-41-a-80.md` | The Guardian Tree | Arbre gardien | Adventure#2162728 |
| `arr-41-a-80.md` | The Holy See of Ishgard | Sainte Cité d'Ishgard | Adventure#2162758 |
| `arr-41-a-80.md` | The Keeper of the Lake | Gardien du lac | Adventure#2162767 |
| `arr-41-a-80.md` | The Nail | L'Épée | Adventure#2162755 |
| `arr-41-a-80.md` | The Observatorium | Observatoire | Adventure#2162756 |
| `arr-41-a-80.md` | The Sagolii Desert | Foreuse de Byregot | Adventure#2162747 |
| `arr-41-a-80.md` | The Seedbed | Le Berceau | Adventure#2162730 |
| `arr-41-a-80.md` | The Steel Vigil | Vigile d'Acier | Adventure#2162763 |
| `arr-41-a-80.md` | The Sunken Temple of Qarn | Temple enseveli de Qarn | Adventure#2162748 |
| `arr-41-a-80.md` | Urth's Gift | Le Don d'Urth | Adventure#2162733 |
| `arr-41-a-80.md` | Vesper Bay | Baie des Vêpres | Adventure#2162739 |
| `arr-41-a-80.md` | Western Thanalan | Thanalan occidental | PlaceName#42 |
| `deblocage-et-fonctionnement.md` | Nouvelle-Gridania | Nouvelle Gridania | PlaceName#52 |
| `deblocage-et-fonctionnement.md` | prévisionniste | météorologue (*skywatcher*) | ENpcResident#1009716 |
| `deblocage-et-fonctionnement.md` | « A Sight to Behold » (FR : « Un carnet vers l'exploration ») ; Nouvelle-Gridania | « Un carnet vers l'exploration » (*A Sight to Behold*) ; Nouvelle Gridania (*New Gridania*) | Quest#65698 ; PlaceName#52 |
| `extensions-et-outils.md` | *Sights of Crimson and Dawn* (« Vers la tanière du soleil levant ») | « Vers la tanière du soleil levant » (*Sights of Crimson and Dawn*) | Quest#68456 |
| `extensions-et-outils.md` | *Sights of the End* (« L'exploratrice du bout du monde ») | « L'exploratrice du bout du monde » (*Sights of the End*) | Quest#69710 |
| `extensions-et-outils.md` | *Sights of the First* (« Les nerfs d'acier pour l'exploration ») | « Les nerfs d'acier pour l'exploration » (*Sights of the First*) | Quest#69140 |
| `extensions-et-outils.md` | *Sights of the North* (« Un carnet les cieux ») | « Un carnet les cieux » (*Sights of the North*) | Quest#67643 |
| `extensions-et-outils.md` | Sights of the West | L'exploratrice du sud du nouveau continent | Quest |
| `extensions-et-outils.md` | Prévisionniste | Météorologue (*skywatcher*) | ENpcResident#1009716 |
| `extensions-et-outils.md` | Rhalgr's Reach | L'Étendue de Rhalgr | PlaceName#2403 |
| `extensions-et-outils.md` | Sights of the West | L'exploratrice du sud du nouveau continent | Quest#70542 |
| `extensions-et-outils.md` | Sights of the West and Beyond | L'exploratrice du nord du nouveau continent | Quest#70543 |
| `extensions-et-outils.md` | phrase redondante « X = X » produite par la passe automatique | (supprimée ; les noms FR sont dans le tableau, colonne marquée `[O]`) | Quest#70542 ; Quest#70543 |

## carnets-hebdomadaires {#carnets-hebdomadaires}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `carnet-d-objectifs.md` | (anglais absent) | (*Call of the Sea*) | Quest#66209 |
| `carnet-d-objectifs.md` | « Dungeon Master » | « Donjons : victoires » (*Dungeon Master*) | ContentsNote#2 |
| `carnet-d-objectifs.md` | « Feeling Lucky » | « Missions aléatoires » (*Feeling Lucky*) | ContentsNote#1 |
| `carnet-d-objectifs.md` | « In Your FATE I/II » | « ALÉA : médaille d'or I » et « II » (*In Your FATE I/II*) | ContentsNote#70 ; ContentsNote#71 |
| `carnet-de-khloe-recompenses.md` | certificat d'argent de Khloe | certificat de mérite d'argent de Khloe (*Khloe's Silver Certificate of Commendation*) | Item#22444 |
| `carnet-de-khloe-recompenses.md` | certificat d'or de Khloe | certificat de mérite d'or de Khloe (*Khloe's Gold Certificate of Commendation*) | Item#22443 |
| `carnet-de-khloe-recompenses.md` | « Remaniement » | « Recollage » (*Shuffle*) | Addon#5629 |
| `carnet-de-khloe-secondes-chances.md` | (absent) | « points de chance » | Addon#5626 |
| `carnet-de-khloe-secondes-chances.md` | Retry (réessayer) | Transfert (*Retry*) | Addon#5627 |
| `carnet-de-khloe-secondes-chances.md` | Shuffle | Recollage | Addon#5629 |
| `carnet-de-khloe-secondes-chances.md` | Shuffle (remaniement) | Recollage (*Shuffle*) | Addon#5629 |
| `carnet-de-khloe-secondes-chances.md` | relancer ; remanier | transférer ; recoller | Addon#5627 ; Addon#5629 |
| `carnet-de-khloe-secondes-chances.md` | « Retry » | « Transfert » (*Retry*) | Addon#5627 |
| `carnet-de-khloe.md` | sceau | sceau (« vignette » dans le jeu `[O]`, *seal*) | Addon#5604 |
| `carrefour.md` | Rapport de mode | Revue de mode | Addon#8819 |
| `rendez-vous-hebdomadaires.md` | (anglais absent) | (*Scratch It Rich*) ; (*Hitting the Cactpot*) | Quest#66024 ; Quest#66025 |
| `rendez-vous-hebdomadaires.md` | Faux Hollows | Touché-tourné (*Faux Hollows*) | Addon#11013 |
| `rendez-vous-hebdomadaires.md` | Livraisons personnalisées | Commandes spéciales (*Custom Deliveries*) | Addon#5700 |
| `rendez-vous-hebdomadaires.md` | Rapport de mode | Revue de mode | Addon#8819 |
| `rendez-vous-hebdomadaires.md` | Rapport de mode | Revue de mode (*Fashion Report*) | Addon#8819 |
| `rendez-vous-hebdomadaires.md` | Tableaux de chasse | Tableaux des contrats de chasse (*Hunt Board*) | PlaceName#1287 |
| `rendez-vous-hebdomadaires.md` | le Rapport de mode | la Revue de mode | Addon#8819 |

## cartes-aux-tresors {#cartes-aux-tresors}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `dechiffrer-et-creuser.md` | sac de chocobo | sacoche chocobo (*Chocobo Saddlebag*) | MainCommand#77 |
| `donjons-au-tresor.md` | (anglais absent ou partiel) | The Dungeons of Lyhe Ghiah ; The Shifting Oubliettes of Lyhe Ghiah | ContentFinderCondition#688 ; ContentFinderCondition#745 |
| `donjons-au-tresor.md` | Presumably Special Timeworn Map | Vieille carte au trésor inhabituelle V | Item#44349 |
| `donjons-au-tresor.md` | carte « de voleur » spéciale | Carte de portail magique caché (*Timeworn Thief's Map*) | Item#19770 |

## chasse {#chasse}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `deblocage.md` | (anglais absent) | (*Let the Hunt Begin*) | Quest#67099-67101 |
| `deblocage.md` | Foundation | Ishgard - L'Assise | PlaceName#2300 |
| `deblocage.md` | Ishgard - L'Assise (*Foundation*) (Ishgard) | Ishgard - L'Assise (*Foundation*) | PlaceName#2300 |
| `deblocage.md` | One-star Veteran Clan Hunt | De la chasse... | Quest#68472 |
| `deblocage.md` | Rhalgr's Reach | L'Étendue de Rhalgr | PlaceName#2403 |
| `deblocage.md` | Wing of Protection Scout | Mamool Ja du ministère de la Force du Tuliyollal | ENpcResident#1051413 |
| `deblocage.md` | « De la chasse… » (« De la chasse... » (*One-star Veteran Clan Hunt*), niv. 61) | « De la chasse... » (*One-star Veteran Clan Hunt*, niv. 61) | Quest#68472 |
| `monnaies-et-recompenses.md` | Foundation | Ishgard - L'Assise (*Foundation*) | PlaceName#2300 |
| `monnaies-et-recompenses.md` | Hunt Billmaster | responsable de la Chasse | ENpcResident#1001379 |
| `monnaies-et-recompenses.md` | Rhalgr's Reach | L'Étendue de Rhalgr | PlaceName#2403 |
| `monnaies-et-recompenses.md` | responsable de la Chasse (*Hunt Billmaster*) … (nom FR non lu `[?]`) | Responsable de la Chasse (*Hunt Billmaster*) | ENpcResident#1001379 |
| `quoi-acheter.md` | Aphorisme et Astronomie | aphoristiques (*Aphorism*) et astronomiques (*Astronomy*) | Item#42 ; Item#43 |
| `quoi-acheter.md` | Droit et Ésotérisme | juridiques (*Law*) et ésotériques (*Esoterics*) | Item#30 ; Item#31 |
| `quoi-acheter.md` | Esthétique | esthétiques (*Aesthetics*) | Item#46 |
| `quoi-acheter.md` | Goétia et Fantasmagorie | goétiques (*Goetia*) et fantasmagoriques (*Phantasmagoria*) | Item#38 ; Item#39 |
| `quoi-acheter.md` | Vérité et Création | véridiques (*Verity*) et cosmogoniques (*Creation*) | Item#34 ; Item#35 |

## chocobo-compagnon {#chocobo-compagnon}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `bardes.md` | Les noms anglais Barde des Deux Vipères (*Gridanian Barding*) (barde de la compagnie), etc. s'appliquent aux trois compagnies. | Barde des Deux Vipères (*Gridanian Barding*), Barde du Maelstrom (*Lominsan Barding*), Barde des Immortels (*Ul'dahn Barding*) | BuddyEquip#7 ; #3 ; #11 (XIVAPI v2) |
| `bardes.md` | Gridanian Barding | Barde des Deux Vipères | Item |
| `bardes.md` | sergent 3e classe | adjudant (*Sergeant Third Class*) | GCRankLimsaMaleText#5 ; #8 |
| `carrefour.md` | opération de terrain | mission d'exploration (Field Operations) | Addon#2307 |
| `carrefour.md` | sacoche | sacoche chocobo | MainCommand#77 |
| `debloquer.md` | (anglais absent) | (*My Little Chocobo*) | Quest#66236-66238 |
| `debloquer.md` | sacoche de chocobo | sacoche chocobo | MainCommand#77 |
| `debloquer.md` | sacoche de chocobo | sacoche chocobo (*Chocobo Saddlebag*) | MainCommand#77 |
| `ecurie-et-entrainement.md` | Breaking Bo | Meilleur ami des chocobos | Achievement#1020 |
| `invoquer-et-legumes-de-gysahl.md` | *bunch of gysahl greens* | *Gysahl Greens* | Item#4868 |
| `invoquer-et-legumes-de-gysahl.md` | opérations de terrain | missions d'exploration (Field Operations) | Addon#2307 |
| `montee-rapide.md` | défis Bosom Buddies | défis « Compagnon : ennemis vaincus » | ContentsNote#17 |
| `montee-rapide.md` | « Mon fier destrier I (*Bosom Buddies I*) et II » (remplacement automatique : haut fait homonyme) | « Compagnon : ennemis vaincus I » et « II » (*Bosom Buddies I* et *II*) | ContentsNote#17 ; ContentsNote#18 |
| `rangs-et-xp.md` | (anglais absent) | (*Landing a Stable Job*) ; (*A Hunter's True Nature*) | Quest#67265 ; Quest#67462 |
| `rangs-et-xp.md` | *Mon fier destrier I (*Bosom Buddies I*), II, III* | Mon fier destrier I, II et III (*Bosom Buddies I*, *II*, *III*) | Achievement#808-810 |
| `rangs-et-xp.md` | Bosom Buddies I | Mon fier destrier I | Achievement#808 |
| `rangs-et-xp.md` | « Bosom Buddies » | « Compagnon : ennemis vaincus I » et « II » (*Bosom Buddies I* et *II*) | ContentsNote#17 ; ContentsNote#18 |
| `sacoche-de-chocobo.md` | Sacoche de chocobo | Sacoche chocobo | MainCommand#77 |
| `sacoche-de-chocobo.md` | sacoche de chocobo | sacoche chocobo | MainCommand#77 |
| `teinture-du-plumage.md` | Noir de suie | Noir suie (*Soot Black*) | Stain#6 |
| `teinture-du-plumage.md` | Rose pâle (*Rose Pink*) | Rose floral (*Rose Pink*) | Stain#7 |
| `teinture-du-plumage.md` | grappe de raisin d'O'Ghomoro | raisin d'O'Ghomoro (*O'Ghomoro Berries*) | Item#8161 |
| `teinture-du-plumage.md` | jaune par défaut | Jaune désert (*Desert Yellow*) | Stain#36 |

## defis {#defis}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `deblocage-extremes.md` | (noms EN : … | (par exemple … | Quest#66731 ; Quest#67651 |
| `deblocage-extremes.md` | Gale-force Warning | La furie de la Souffleuse de rafales | Quest#66731 |
| `deblocage-extremes.md` | The Diabolical Bismarck | Les nuées du Migrateur des brumes | Quest#67651 |
| `deblocage-extremes.md` | « Faux Hollows » | « Touché-tourné » (*Faux Hollows*) | Addon#11013 |
| `lancer-en-recherche-equipe.md` | « IL minimum » | « Niveau d'objet minimum » (*Minimum IL*) | Addon#10010 |
| `liste-a-realm-reborn-et-heavensward.md` | mission aléatoire « défis » | « Mission aléatoire : défis » (*Duty Roulette: Trials*) | ContentRoulette#6 |
| `liste-endwalker-et-dawntrail.md` | Faux Hollows | Touché-tourné (*Faux Hollows*) | Addon#11013 |
| `liste-stormblood-et-shadowbringers.md` | Chasse au Rathalos extrême | Chasse au Rathalos (extrême) | ContentFinderCondition#475 |
| `recompenses-montures.md` | barding de chocobo | bardes de chocobo (*barding*) | BuddyEquip (XIVAPI v2) |
| `types-de-defis.md` | « IL minimum » | « Niveau d'objet minimum » (*Minimum IL*) | Addon#10010 |

## donjons {#donjons}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `fonctionnement.md` | « IL minimum » | « Niveau d'objet minimum » (*Minimum IL*) | Addon#10010 |
| `liste-endwalker.md` | Cutting the Cheese | La face cachée de la lune | Quest#69703 |
| `liste-endwalker.md` | « La face cachée de la lune » (anglais retiré par la passe automatique) | « La face cachée de la lune » (*Cutting the Cheese*) | Quest (tableau de la note) |
| `liste-endwalker.md` | équipement Credendum | équipement du credo (*Credendum*) | Item#40035 |
| `liste-shadowbringers.md` | Paglth'an | La grande prairie de Paglth'an | ContentFinderCondition#777 |
| `liste-stormblood.md` | Hells' Lid | Le Couvercle des enfers | ContentFinderCondition#284 |
| `liste-stormblood.md` | L'Arboretum (brutal) ; de Le Couvercle des enfers | L'Arboretum Sainte-Mocianne (brutal) ; du Couvercle des enfers | ContentFinderCondition (Hells' Lid ; Saint Mocianne's Arboretum (Hard)) |
| `liste-stormblood.md` | Skalla ; Ténèbres de Ghimlyt | La Cité engloutie de Skalla ; Les Ténèbres de Ghimlyt | ContentFinderCondition#279 ; #611 |
| `variantes-et-criterion.md` | V&C Dungeon Finder | Donjons spéciaux | MainCommand#94 |
| `variantes-et-criterion.md` | actions de variante | actions embranchées (*Variant Actions*) | Addon#15413 |
| `variantes-et-criterion.md` | « Donjons à embranchements » et « Donjons supplémentaires » / « alternatifs » | « Donjons à embranchements » (*Variant*) ; « Donjons supplémentaires » (*Advanced/Criterion*) ; « Donjons alternatifs » (*Criterion Dungeons*) | Addon#15402 ; Addon#15403 ; JournalGenre#306 |

## escouades {#escouades}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `carrefour.md` | missions commandées | missions d'incursion | Addon#10510 |
| `composer-et-optimiser.md` | missions commandées | missions d'incursion (*Command Missions*) | Addon#10510 |
| `debloquer.md` | sous-lieutenant (*Second Lieutenant*) | sous-lieutenant (*Second Storm / Serpent / Flame Lieutenant*) | GCRankLimsaMaleText#9 |
| `grades-debloques.md` | Flagged Mission: Crystal Recovery | Subtilisation de cristaux (important) | GcArmyExpedition#14 (XIVAPI v2) |
| `grades-debloques.md` | Flagged Mission: Sapper Strike | Destruction des forces spéciales impériales (important) | GcArmyExpedition#34 (XIVAPI v2) |
| `grades-debloques.md` | Flagged Mission: Voidsent Elimination | Élimination d'être du néant (important) | GcArmyExpedition#7 (XIVAPI v2) |
| `grades-debloques.md` | missions commandées | missions d'incursion | Addon#10510 |
| `interet-aujourdhui.md` | missions commandées | missions d'incursion (*Command Missions*) | Addon#10510 |
| `missions-commandees.md` | Dear Leader I | Officier modèle I | Achievement#1966 |
| `missions-commandees.md` | Disengage / Re-engage | Ordre : repli temporaire / Ordre : fin de repli | BgcArmyAction#2, #3 (XIVAPI v2) |
| `missions-commandees.md` | Engage | Ordre : engager le combat (*Engage*) | BgcArmyAction#1 (XIVAPI v2) |
| `missions-commandees.md` | Halatali (*Halatali*) | Halatali (FR = EN) | ContentFinderCondition#7 |
| `missions-commandees.md` | Limite d'escouade (*Ungarmax*) | Ordre : Transcendance (*Execute Limit Break*) ; Furamax (*Ungarmax*) | BgcArmyAction#4 (XIVAPI v2) ; Action#10001 |
| `missions-commandees.md` | Missions commandées (titre) | Missions d'incursion | Addon#10510 |
| `missions-commandees.md` | Sohm Al (*Sohm Al*) | Sohm Al (FR = EN) | ContentFinderCondition#37 |
| `missions-commandees.md` | Voidsent Elimination | Élimination d'être du néant (important) | GcArmyExpedition#7 (XIVAPI v2) |
| `missions-commandees.md` | la Forteresse de Dzemael (début de cellule) | La Forteresse de Dzemael | ContentFinderCondition#13 |
| `missions-commandees.md` | le Bivouac de Brayflox (brutal) (début de cellule) | Le Bivouac de Brayflox (brutal) | ContentFinderCondition#20 |
| `missions-commandees.md` | le Bivouac de Brayflox (début de cellule) | Le Bivouac de Brayflox | ContentFinderCondition#8 |
| `missions-commandees.md` | le Palais du Vagabond (brutal) (début de cellule) | Le Palais du Vagabond (brutal) | ContentFinderCondition#30 |
| `missions-commandees.md` | le Palais du Vagabond (début de cellule) | Le Palais du Vagabond | ContentFinderCondition#10 |
| `missions-commandees.md` | le Phare de Sirius (brutal) (début de cellule) | Le Phare de Sirius (brutal) | ContentFinderCondition#40 |
| `missions-commandees.md` | le Phare de Sirius (début de cellule) | Le Phare de Sirius | ContentFinderCondition#17 |
| `missions-commandees.md` | le Val d'Aurum (début de cellule) | Le Val d'Aurum | ContentFinderCondition#5 |
| `missions-commandees.md` | le Vigile de Pierre (début de cellule) | Le Vigile de Pierre | ContentFinderCondition#11 |
| `missions-commandees.md` | les Mille Gueules (début de cellule) | Les Mille Gueules | ContentFinderCondition#1 |
| `missions-commandees.md` | les Mines de Clochecuivre (brutal) (début de cellule) | Les Mines de Clochecuivre (brutal) | ContentFinderCondition#18 |
| `missions-commandees.md` | missions commandées (*command missions*) | missions d'incursion (*Command Missions*) | Addon#10510 |
| `missions-commandees.md` | tactique (*Independent, Offensive, Defensive, Balanced*) | stratégie : Libre, Offensive, Défensive, Standard | Addon#10680, #10682-10685 |
| `missions-commandees.md` | « Officier modèle I (*Dear Leader I*) à III » | « Officier modèle I » à « III » (*Dear Leader I* à *III*) | Achievement#1966-1968 |
| `missions-d-escouade.md` | Allied Maneuvers | Manœuvre générale de l'Alliance | GcArmyExpedition#13 (XIVAPI v2) |
| `missions-d-escouade.md` | City Patrol | Patrouille urbaine | GcArmyExpedition#1 (XIVAPI v2) |
| `missions-d-escouade.md` | Flagged Mission: Crystal Recovery | Subtilisation de cristaux (important) | GcArmyExpedition#14 (XIVAPI v2) |
| `missions-d-escouade.md` | Flagged Mission: Sapper Strike | Destruction des forces spéciales impériales (important) | GcArmyExpedition#34 (XIVAPI v2) |
| `missions-d-escouade.md` | Flagged Mission: Voidsent Elimination | Élimination d'être du néant (important) | GcArmyExpedition#7 (XIVAPI v2) |
| `missions-d-escouade.md` | Pest Eradication | Extermination de créatures gênantes | GcArmyExpedition#6 (XIVAPI v2) |
| `missions-d-escouade.md` | Primal Recon | Reconnaissance avec les Héritiers | GcArmyExpedition#25 (XIVAPI v2) |
| `missions-d-escouade.md` | Stronghold Assault | Offensive sur base homme-bête | GcArmyExpedition#16 (XIVAPI v2) |
| `missions-d-escouade.md` | fenêtre des minuteries | fenêtre Calendrier (*Timers*) | MainCommand#5 |
| `statistiques-et-entrainement.md` | City Patrol | Patrouille urbaine | GcArmyExpedition#1 (XIVAPI v2) |
| `statistiques-et-entrainement.md` | séance « complète » | « Programme complet » (*Comprehensive Training Course*) | GcArmyTraining#7 (XIVAPI v2) |

## estheticien {#estheticien}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `coiffures-a-debloquer.md` | Méthode de coiffure “Coupe à ras” | + (*Modern Aesthetics - A Close Shave*) | Item#39473 |
| `coiffures-a-debloquer.md` | cosmétique (*modern cosmetics*) | méthode de maquillage (*modern cosmetics*) | Item#28614 |
| `fantasia.md` | Moogle vagabond | Mog bourlingueur (*wandering moogle*) | ENpcResident#1052475 |

## eureka {#eureka}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `arsenal-baldesion.md` | Absolute Virtue | Vertu absolue | BNpcName#7976 |
| `arsenal-baldesion.md` | Arsenal de Baldesion (nom français non trouvé [?]) | Arsenal de Baldesion (confirmé) | Completion#5044 |
| `arsenal-baldesion.md` | Phoenix Down | Queue de phénix | Item#4570 |
| `arsenal-baldesion.md` | Proto Ozma | Proto-Ozma | BNpcName#7981 |
| `arsenal-baldesion.md` | armure Elemental +2 | armure élémentaire +2 (*Elemental +2*) | Item#24759 |
| `arsenal-baldesion.md` | fragments d'Eurêka | + (*Eureka Fragments*) | Item#24808 |
| `carrefour.md` | boss « notoires » | « monstres célèbres » (*notorious monsters*) | Completion#1430 ; Addon#15948 |
| `carrefour.md` | magia board | plateau Magia | Addon#11600 |
| `conseils.md` | boss notoires | monstres célèbres (*notorious monsters*) | Completion#1430 ; Addon#15948 |
| `deblocage.md` | Rhalgr's Reach | L'Étendue de Rhalgr | PlaceName |
| `deblocage.md` | Party Finder | Recherche d'équipe (*Party Finder*) | Addon#2201 |
| `deblocage.md` | Rhalgr's Reach (resume) | L'Étendue de Rhalgr | PlaceName#2403 |
| `deblocage.md` | quêtes Pagos / Pyros / Hydatos (FR seul) | + noms anglais | Quest#68478, #68148, #68149 |
| `logos.md` | Actions Logos | + (*Logos Actions*) | Action#12870 |
| `logos.md` | armure Elemental | armure élémentaire (*Elemental*) | Item#24088 |
| `logos.md` | logogrammes (« logograms ») | éclats Logos (*logograms*) | Addon#11633 |
| `logos.md` | machine à logos ; matrices (ombrale ou astrale) | mélangeur Logos (*Logos Manipulator*) ; réacteurs (ombral ou astral) | Addon#11640 ; Addon#11670, #11678 |
| `logos.md` | mnemes | souvenirs (*mnemes*) | Addon#11647 |
| `logos.md` | mnemes (resume) | souvenirs (*mnemes*) | Addon#11647 |
| `logos.md` | « Sagesses » | « Mémoires » (*Wisdom of…*) | Action#12958-12962 |
| `monstres-notoires.md` | Khalamari | Khalamar (*Khalamari*) | BNpcName#8063 |
| `monstres-notoires.md` | Leucosia ; Penthesilea ; Skoll | Leucosie ; Penthésilée ; Sköll | BNpcName#7759, #7731, #7739 |
| `monstres-notoires.md` | Provenance Watcher | Gardien de Provenance | BNpcName#8061 |
| `monstres-notoires.md` | Sabotender Corrido | Pampa corrido | BNpcName#1009 |
| `monstres-notoires.md` | The Snow Queen | Reine des neiges | BNpcName#7526 |
| `monstres-notoires.md` | monstre notoire (NM) | monstre célèbre (*notorious monster*, NM) | Completion#1430 ; Addon#15948 |
| `monstres-notoires.md` | monstres notoires (titre) | monstres célèbres | Completion#1430 ; Addon#15948 |
| `niveau-elementaire.md` | Magia board | Plateau Magia (*Magia Board*) | Addon#11600 |
| `niveau-elementaire.md` | Niveau élémentaire | + (*Elemental Level*) | Addon#11602 |
| `niveau-elementaire.md` | boss notoires | monstres célèbres (*notorious monsters*) | Completion#1430 ; Addon#15948 |
| `niveau-elementaire.md` | magia board (titre) | plateau Magia | Addon#11600 |
| `zones.md` | boss notoires | monstres célèbres (*notorious monsters*) | Completion#1430 ; Addon#15948 |
| `zones.md` | magia melder ; elementals | répartiteur Magia (*magia melder*) ; élémentaires (*elementals*) | EObjName#2009414 ; BNpcName#8131 |

## exploration-cosmique {#exploration-cosmique}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `carrefour.md` | jetons | avoirs | Item#47594 |
| `carrefour.md` | missions stellaires, provisoires, opérations de robots | missions cosmiques, temporaires, interventions mécaniques | Addon#16737 ; Addon#16749 ; Addon#16724 |
| `deblocage.md` | Bestways Burrow | Halot de Bestway | PlaceName#3966 |
| `deblocage.md` | Cosmic Prototype Coffer | Boîte à outils cosmiques | Item#48750 |
| `deblocage.md` | de Halot de Bestway (auto) | du Halot de Bestway | PlaceName#3966 |
| `deblocage.md` | un Boîte à outils cosmiques (auto) | une Boîte à outils cosmiques | Item#48750 |
| `missions.md` | Critiques | + (*Critical Missions*) | Addon#16750 |
| `missions.md` | Maîtrise d'outil | Missions de maîtrise (*Tool Mastery Missions*) | Addon#17176 |
| `missions.md` | Opérations de robots (*Mech Ops*) | Interventions mécaniques (*Mech Ops*) | Addon#16724 |
| `missions.md` | Projets collectifs (ouvrages collectifs) | Ouvrages collectifs (*Cosmic Exploration Projects*) | Addon#11490 |
| `missions.md` | Provisoires ; séquentielles | Temporaires (*Provisional Missions*) ; successives (*Sequential Missions*) | Addon#16749 ; Addon#16871 |
| `missions.md` | opérations de robots (resume) | interventions mécaniques | Addon#16724 |
| `missions.md` | « bourse cosmique » | Sacoche cosmique (*Cosmopouch*) | Addon#16794 |
| `monnaies-recompenses.md` | Cosmic Armored Weapon | Arme blindée cosmique | Mount#416 |
| `monnaies-recompenses.md` | Cosmic Predator | Prédateur cosmique | Mount#440 |
| `monnaies-recompenses.md` | Dronebits ; module de drone ; artefacts | Jetons de drone ; Batterie portative ; vestiges cachés | Item#49170 ; Item#50414 ; Addon#17173 |
| `monnaies-recompenses.md` | Jetons d'exploration ; carnet ; Cosmoboard | Avoirs de l'exploration cosmique ; attestation d'exploration ; Cosmo-planche | Item#47594 ; Item#47343 ; Mount#402 |
| `monnaies-recompenses.md` | jetons d'exploration (resume) | avoirs de l'exploration cosmique | Item#47594 |
| `monnaies-recompenses.md` | points de classe cosmique | points cosmiques (*Cosmic Class Score*) | Addon#17185 |
| `monnaies-recompenses.md` | teintures « Wide Spectrum » | teintures additionnelles (*Wide Spectrum Dyes*) | Item#52255 |
| `monnaies-recompenses.md` | « Cosmic Fortunes » ; Big Bang Ticket | Roue de la fortune cosmique ; Ticket Big Bang | ENpcResident#1052590 ; Item#48092 |
| `monnaies-recompenses.md` | « Star Contributor Awards » | « Contributeur exemplaire » (*Star Contributor*) | Addon#16730 |
| `outils-cosmiques.md` | coffre-prototype | Boîte à outils cosmiques (*Cosmic Prototype Coffer*) | Item#48750 |
| `planetes.md` | navette « cosmoliner » | cosmo-navettes (*cosmoliner*) | Fate#1979 |

## felicite-insulaire {#felicite-insulaire}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `atelier-et-programme.md` | *groove* | Enthousiasme (*groove*) | Addon#15106 |
| `atelier-et-programme.md` | assignats insulaires azur (Assignat insulaire azur (*Seafarer's Cowrie*) (auto, doublon) | assignats insulaires azur (*Seafarer's Cowries*) | Addon#14298 |
| `atelier-et-programme.md` | « Revoir les matériaux » | « Vérifier les matériaux nécessaires » (*Review Materials*) | Addon#15118 |
| `carrefour.md` | félicité insulaire | Félicité insulaire | ContentType#36 |
| `deblocage-et-rangs.md` | Felicitous Favors | Requêtes de Chamoiselle (*Felicitous Favors*) | Addon#15569 |
| `deblocage-et-rangs.md` | Moraby Drydocks | Chantier naval de Moraby | PlaceName#337 |
| `deblocage-et-rangs.md` | Mountain Hollow | Caverne du pic acéré | PlaceName#4359 |
| `deblocage-et-rangs.md` | Seeing the Cieldalaes | En quête des îles Cieldalaes | Quest#70180 |
| `deblocage-et-rangs.md` | The Land, Wind, and Sea | Bien profiter de ses congés | Quest#70181 |
| `deblocage-et-rangs.md` | « Seeking Sanctuary » (FR : …) ; Clueless Crier (FR : …) | « Départ pour une vie de rêve ! » (*Seeking Sanctuary*) ; nouvel employé de la Tarufacture (*clueless crier*) | Quest#70179 ; ENpcResident#1043789 ; PlaceName#3706 |
| `deblocage-et-rangs.md` | à Chantier naval de Moraby (auto) | au Chantier naval de Moraby | PlaceName#337 |
| `greniers-et-monnaies.md` | Enterprising Exporter ; au Marchandréa | Laracheteuse (*Enterprising Exporter*) ; auprès de Marchandréa | ENpcResident#1043464 |
| `greniers-et-monnaies.md` | Felicitous Furball | Chamoiselle | ENpcResident#1043080 |
| `greniers-et-monnaies.md` | Felicitous Tokens ; du Chamoiselle ; Felicitous Favors | Avoirs de Chamoiselle ; de Chamoiselle ; Requêtes (*Felicitous Favors*) | Item#41668 ; Addon#15569 ; ENpcResident#1043080 |
| `greniers-et-monnaies.md` | Horrendous Hoarder | Marchandréa | ENpcResident#1043463 |
| `greniers-et-monnaies.md` | Island Adenium | Adenium insulaire | Mount#340 |
| `greniers-et-monnaies.md` | Island Adenium (resume) | Adenium insulaire | Mount#340 |
| `greniers-et-monnaies.md` | Isle Farmhand, Isle Shepherd, Baronial, Recreationisle | fermier insulaire, berger insulaire, baronniale, loisir insulaire | Item#45479 ; Item#45493 ; Item#45523 ; Item#45543 |
| `greniers-et-monnaies.md` | Market Board ; conteneur de matériel | tableau des ventes (*Market Board*) ; Malle-surprise insulaire (*Sanctuary Materiel Container*) | EObjName#2000073 ; Item#41667 |
| `greniers-et-monnaies.md` | Produce Producer | Rodolfermier | ENpcResident#1043465 |
| `greniers-et-monnaies.md` | Vegetal Voucher | Certificat végétal | Item#41709 |
| `greniers-et-monnaies.md` | « Maximize Length » | « Maximiser les jours » (*Maximize Length*) | Addon#15589 |
| `recolte-cultures-elevage.md` | Creature Comforter | Béberger | ENpcResident#1043466 |
| `recolte-cultures-elevage.md` | Cropworker's Tools ; au Rodolfermier | Outils de cultivateur taille réduite ; à Rodolfermier | Item#37685 |
| `recolte-cultures-elevage.md` | Pastureworker's Tools ; chez le Béberger | Outils de curateur taille réduite ; chez Béberger | Item#37686 |
| `recolte-cultures-elevage.md` | Produce Producer | Rodolfermier | ENpcResident#1043465 |
| `routine-minimale.md` | Felicitous Favors | Requêtes de Chamoiselle (*Felicitous Favors*) | Addon#15569 |

## gold-saucer {#gold-saucer}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `achats-et-route.md` | *Triple Triad Traders* | spécialistes des cartes (*Triple Triad traders*) | ENpcResident#1010478 |
| `achats-et-route.md` | Adamantoise Whistle | Sifflet adamankhélone | Item#10078 |
| `achats-et-route.md` | Arch Demon Horns | Cornes d'archidémon | Item#24338 |
| `achats-et-route.md` | Black Coeurl | Coeurl noir | Item#6181 |
| `achats-et-route.md` | Bunny Chief Bustier | Bustier de maître lapin | Item#13252 |
| `achats-et-route.md` | Fenrir Horn | Cor Fenrir | Item#10079 |
| `achats-et-route.md` | GATE | JACTA (*GATE*) | Addon#2308 ; ContentType#35 |
| `achats-et-route.md` | Gold Saucer Attendant | préposé aux lots (*Gold Saucer attendant*) | ENpcResident#1011039 |
| `achats-et-route.md` | Heavy Hatchling | Bébé chocobo grassouillet | Item#9346 |
| `achats-et-route.md` | Korpokkur Kolossus Horn | Cor poro-korpokkur | Item#21054 |
| `achats-et-route.md` | Minion Trader | marchande de mascottes | ENpcResident#1011595 |
| `achats-et-route.md` | Piggy | Porcelet promeneur | Item#15438 |
| `achats-et-route.md` | Rapport de mode | Revue de mode (*Fashion Report*) | Addon#8819 |
| `achats-et-route.md` | Sabotender Emperador Horn | Cor pampa emperador | Item#24628 |
| `achats-et-route.md` | Tack & Feed Trader | marchande | ENpcResident#1010488 |
| `achats-et-route.md` | Typhon Horn | Cor Maître Typhon | Item#21910 |
| `achats-et-route.md` | Unlucky Rabbit | Lapin malchanceux | Item#30101 |
| `achats-et-route.md` | Water Imp | Petit kappa | Item#9351 |
| `achats-et-route.md` | Wind-up Nero tol Scaeva | Nero tol Scaeva miniature | Item#14096 |
| `achats-et-route.md` | Zu Hatchling | Poussin zu | Item#7565 |
| `attractions-gate.md` | Air Force One | As de l'air | ContentFinderCondition#640 |
| `attractions-gate.md` | Any Way the Wind Blows | Un sacré courant d'air | Addon#9985 |
| `attractions-gate.md` | Cliffhanger | Mascotte en détresse | Addon#9982 |
| `attractions-gate.md` | GATE | JACTA (*GATE*) | Addon#2308 ; ContentType#35 |
| `attractions-gate.md` | GATE (titre) | JACTA (GATE) | Addon#2308 ; ContentType#35 |
| `attractions-gate.md` | Leap of Faith | Haute voltige | ContentFinderCondition#600 |
| `attractions-gate.md` | The Slice Is Right | La coupe est pleine | Addon#9996 |
| `cactpot.md` | bonus « Early Bird » | « Prime de célérité » (*Early Bird Bonus*) | Addon#9256 |
| `cactpot.md` | « Hitting the Cactpot » (FR : …) ; courtier du Méga Cactpot | « À la découverte du Méga Cactpot » (*Hitting the Cactpot*) ; courtière (*Jumbo Cactpot broker*) | Quest#66025 ; ENpcResident#1010446 |
| `cactpot.md` | « Scratch It Rich » (FR : …) ; courtier du Mini Cactpot | « À la découverte du Mini Cactpot » (*Scratch It Rich*) ; courtier (*Mini Cactpot broker*) | Quest#66024 ; ENpcResident#1010445 |
| `carrefour.md` | GATE | JACTA (*GATE*) | Addon#2308 ; ContentType#35 |
| `carrefour.md` | Lord of Verminion et mah-jong de Doma | Choc des mascottes (*Lord of Verminion*) et mahjong domien (*Doman Mahjong*) | Addon#9550 ; Addon#17035 |
| `carrefour.md` | Rapport de mode | Revue de mode (*Fashion Report*) | Addon#8819 |
| `courses-chocobos.md` | Chocobo Square | Square des chocobos | PlaceName#1500 |
| `courses-chocobos.md` | Feathertrader | maquignonne | ENpcResident#1011585 |
| `courses-chocobos.md` | au maquignonne (auto) | à la maquignonne | ENpcResident#1011585 |
| `courses-chocobos.md` | « Like Sire Like Fledgling » (FR : …) | « Comment on fait les bébés chocobos ? » (*Like Sire Like Fledgling*) | Quest#66112 |
| `courses-chocobos.md` | « So You Want to Be a Jockey » (FR : …) ; registraire des chocobos de course | « Avant de faire les courses » (*So You Want to Be a Jockey*) ; responsable des inscriptions (*race chocobo registrar*) | Quest#65972 ; ENpcResident#1010464 |
| `deblocage-et-points.md` | Crystal Tower Striker, Cuff-a-cur, Monster Toss, Moogle's Paw, Out on a Limb, The Finer Miner | Catapultour de Cristal, Gilg-a-Moche, Lance-bombo, Attrap'Mog, Oh, la hache !, Bonne pioche ! | Addon#9989, #9988, #9987, #9990, #9994, #9993 |
| `deblocage-et-points.md` | GATE ; Verminion | JACTA (*GATE*) ; Choc des mascottes (*Lord of Verminion*) | Addon#2308 ; ContentType#35 ; Addon#9550 |
| `deblocage-et-points.md` | Gold Saucer Aetheryte Plaza | Place de l'Éthérite du Gold Saucer | PlaceName#1486 |
| `deblocage-et-points.md` | Rapport de mode | Revue de mode (*Fashion Report*) | Addon#8819 |
| `deblocage-et-points.md` | Rapport de mode ; GATE (resume) | Revue de mode ; JACTA (GATE) | Addon#8819 ; Addon#2308 ; ContentType#35 |
| `deblocage-et-points.md` | carte VIP | Coupon bonus du Gold Saucer (*Gold Saucer VIP Card*) | Item#14947 |
| `deblocage-et-points.md` | quêtes d'envoyé (*The Gridanian / Ul'dahn / Lominsan Envoy*) | « L'émissaire de Gridania », « L'émissaire d'Ul'dah », « L'émissaire de Limsa Lominsa » | Quest#66043, #66064, #66082 |
| `deblocage-et-points.md` | « It Could Happen to You » (FR : …) | « Destination Gold Saucer » (*It Could Happen to You*) | Quest#65970 |
| `deblocage-et-points.md` | « Make It Rain » | festival du Gold Saucer (*Make It Rain Campaign*) | Item#50086 |
| `rapport-de-mode.md` | It Could Happen to You | Destination Gold Saucer | Quest#65970 |
| `rapport-de-mode.md` | Rapport de mode (*Fashion Report*) | Revue de mode (*Fashion Report*) | Addon#8819 |
| `rapport-de-mode.md` | Rapport de mode (titre) | Revue de mode | Addon#8819 |
| `rapport-de-mode.md` | You Look Marvelous III | Classe mannequin III | Achievement#2003 |
| `rapport-de-mode.md` | carte VIP | Coupon bonus du Gold Saucer (*Gold Saucer VIP Card*) | Item#14947 |
| `rapport-de-mode.md` | « Passion for Fashion » (FR : …) | « Le masque et le costume » (*Passion for Fashion*) | Quest#68617 |
| `triple-triade.md` | *Tournament Recordkeeper* ; Battlehall | administratrice des tournois (*tournament recordkeeper*) ; Arène Triple Triade (*The Battlehall*) | ENpcResident#1011594 ; PlaceName#1665 |
| `triple-triade.md` | *Triple Triad Traders* | spécialistes des cartes (*Triple Triad traders*) | ENpcResident#1010478 |
| `triple-triade.md` | Card Square | Square des duellistes | PlaceName#1487 |
| `triple-triade.md` | It Could Happen to You | Destination Gold Saucer | Quest |
| `triple-triade.md` | Tournois ouverts ; responsable des tournois ouverts | Tournois officiels (*Open Tournaments*) ; guichetier des tournois officiels (*Open tournament official*) | Completion#3314 ; ENpcResident#1011061 |
| `triple-triade.md` | « Triple Triad Trial » (FR : …) | « Triple Triade en trois mots » (*Triple Triad Trial*) | Quest#65973 |
| `verminion-et-mahjong.md` | *Quick Match* | partie rapide (*Quick Match*) | ContentFinderCondition#768 |
| `verminion-et-mahjong.md` | Chocobo Square | Square des chocobos | PlaceName#1500 |
| `verminion-et-mahjong.md` | Clockwork Twintania | Mini-Gémellia | Item#13282 |
| `verminion-et-mahjong.md` | Entrance Square | Hall d'accueil | PlaceName#1485 |
| `verminion-et-mahjong.md` | It Could Happen to You | Destination Gold Saucer | Quest#65970 |
| `verminion-et-mahjong.md` | Lord of Verminion | Choc des mascottes (*Lord of Verminion*) | Addon#9550 |
| `verminion-et-mahjong.md` | Lord of Verminion et mah-jong de Doma (titre) | Choc des mascottes (Lord of Verminion) et mahjong domien | Addon#9550 ; Addon#17035 |
| `verminion-et-mahjong.md` | Mah-jong de Doma | Mahjong domien (*Doman Mahjong*) | Addon#17035 |
| `verminion-et-mahjong.md` | Minion Square | Square des mascottes | PlaceName#1578 |
| `verminion-et-mahjong.md` | Penguin Prince | Manchot prince | Item#13281 |
| `verminion-et-mahjong.md` | Shalloweye | Poussin oculus (*Shalloweye*) | Item#13280 |
| `verminion-et-mahjong.md` | pierres d'arcane | pierres arcaniques (*Arcana Stones*) | Completion#3046 |
| `verminion-et-mahjong.md` | quatre types en anglais : *monster*, *critter*, *poppet*, *gadget* | Monstre, Créature, Poupée, Mécanisme | Addon#9631-9634 |
| `verminion-et-mahjong.md` | « Verminion Challenge » | « Entraînement » (*Verminion Challenge*) | Addon#9564 |

## grandes-compagnies {#grandes-compagnies}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `acheter-avec-les-sceaux.md` | Manuels d'instruction (défensive, offensive, magie) | Manuel d'instruction défensive / offensive / magique | Item#15772-15774 |
| `approvisionnement-et-livraisons.md` | (approvisionnement) ; (*provisioning*) | « Matériel » (*Supply*) ; « Ressources » (*Provisioning*) | Addon#4572 ; Addon#4573 |
| `approvisionnement-et-livraisons.md` | Camp Drybone | Camp des Os desséchés | PlaceName#300 |
| `approvisionnement-et-livraisons.md` | Hawthorne Hut | Hutte des Hawthorne | PlaceName#107 |
| `approvisionnement-et-livraisons.md` | Leves de compagnie | Mandats de grande compagnie (*Grand Company leves*) | Completion#2015 ; HowTo#112 |
| `approvisionnement-et-livraisons.md` | Little Ala Mhigo | Petite Ala Mhigo | PlaceName#313 |
| `approvisionnement-et-livraisons.md` | Livraison d'équipement (*Expert Delivery*) | Prises de guerre (*Expert Delivery*) | Addon#4574 ; HowTo#90 |
| `approvisionnement-et-livraisons.md` | Missions d'approvisionnement | Missions de ravitaillement (*Supply & Provisioning Missions*) | Addon#4570 ; HowTo#89 |
| `approvisionnement-et-livraisons.md` | Missions d'approvisionnement, livraisons d'équipement et leves de compagnie (titre) | Missions de ravitaillement, Prises de guerre et mandats de grande compagnie | Addon#4570 ; HowTo#89 ; Addon#4574 ; HowTo#90 ; Completion#2015 ; HowTo#112 |
| `approvisionnement-et-livraisons.md` | Moraby Drydocks | Chantier naval de Moraby | PlaceName#337 |
| `approvisionnement-et-livraisons.md` | Observatorium ; Camp des Sentes tranquilles | Observatoire (*The Observatorium*) ; + (*Camp Tranquil*) | PlaceName#385 ; PlaceName#123 |
| `approvisionnement-et-livraisons.md` | Saint Coinach's Find | Trouvaille de Saint-Coinach | PlaceName#416 |
| `approvisionnement-et-livraisons.md` | Whitebrim Front | Poste de L'Arête blanche | PlaceName#402 |
| `approvisionnement-et-livraisons.md` | fenêtre des minuteries (*Timers*) du menu Devoirs (libellé non vérifié) | fenêtre Calendrier (*Timers*) | MainCommand#5 |
| `carnet-de-chasse-de-compagnie.md` | Amalj'aa Hunter | Chasseur amalj'aa | BNpcName#250 |
| `carnet-de-chasse-de-compagnie.md` | Amalj'aa Seer | Voyant amalj'aa | BNpcName#259 |
| `carnet-de-chasse-de-compagnie.md` | Guivre foudroyante, Murmureur sylvain, Fantassin kobold, Piocheur kobold, Voyant amalj'aa (majuscules de la passe automatique en milieu de phrase) | guivre foudroyante, murmureur sylvain, fantassin kobold, piocheur kobold, voyant amalj'aa | BNpcName#1196, #230, #380, #370, #259 |
| `carnet-de-chasse-de-compagnie.md` | Ixali Boundwing | Ixal aile-garrottée | BNpcName#662 |
| `carnet-de-chasse-de-compagnie.md` | Ixali Lightwing | Ixal aile-légère | BNpcName#208 |
| `carnet-de-chasse-de-compagnie.md` | Kobold Footman | Fantassin kobold | BNpcName#380 |
| `carnet-de-chasse-de-compagnie.md` | Kobold Pickman | Piocheur kobold | BNpcName#370 |
| `carnet-de-chasse-de-compagnie.md` | Sandgate ; Doctore ; Firemane ; Thanalan du sud | Le Seuil de sable ; laniste ; Crin-de-feu ; Thanalan méridional | PlaceName#251 ; BNpcName#1188 ; BNpcName#1194 ; PlaceName#45 |
| `carnet-de-chasse-de-compagnie.md` | Sunken Temple of Qarn | Le Temple enseveli de Qarn | ContentFinderCondition#9 |
| `carnet-de-chasse-de-compagnie.md` | Sylvan Sough | Murmureur sylvain | BNpcName#230 |
| `carnet-de-chasse-de-compagnie.md` | Thunderclap Guivre | Guivre foudroyante | BNpcName#1196 |
| `carnet-de-chasse-de-compagnie.md` | Wanderer's Palace | Le Palais du Vagabond | ContentFinderCondition#10 |
| `carnet-de-chasse-de-compagnie.md` (et cinq autres notes du dossier) | carnet de chasse (hunting log) | bestiaire | MainCommand#8, Addon#1880, Achievement#736 |
| `carrefour.md` | missions d'approvisionnement, livraisons d'équipement, leves | missions de ravitaillement, Prises de guerre, mandats de grande compagnie | Addon#4570 ; HowTo#89 ; Addon#4574 ; HowTo#90 ; Completion#2015 ; HowTo#112 |
| `changer-de-compagnie.md` | missions commandées | missions d'incursion (*Command Missions*) | Addon#10510 |
| `choisir.md` | Quartier général des Deux Vipères | + (*Adders' Nest*) | PlaceName#591 |
| `choisir.md` | Quartier général des Immortels | + (*Hall of Flames*) | PlaceName#614 |
| `choisir.md` | Quartier général du Maelstrom | + (*Maelstrom Command*) | PlaceName#755 |
| `choisir.md` | intendant | officier de la logistique | ENpcResident#1002387 |
| `choisir.md` | leves | mandats (*leves*) | Addon#455 |
| `grades-et-promotions.md` | Forteresse de Dzemael ; Val d'Aurum | + noms anglais | ContentFinderCondition#13 ; ContentFinderCondition#5 |
| `grades-et-promotions.md` | Storm Private Third Class | soldat 3e classe | GCRankLimsaMaleText#1 |
| `grades-et-promotions.md` | leves de compagnie | mandats de grande compagnie (*Grand Company leves*) | Completion#2015 ; HowTo#112 |
| `grades-et-promotions.md` | livraison d'équipement | Prises de guerre (*Expert Delivery*) | Addon#4574 ; HowTo#90 |
| `grades-et-promotions.md` | premier lieutenant | lieutenant | GCRankLimsaMaleText#10 |
| `grades-et-promotions.md` | « Crystal Recovery » | « Subtilisation de cristaux (important) » | GcArmyExpedition#14 (XIVAPI v2) |
| `grades-et-promotions.md` | « Opération Dzemael » | + (*Shadows Uncast*) | Quest#66664 |
| `grades-et-promotions.md` | « Opération Val d'Aurum » | + (*Gilding the Bilious*) | Quest#66667 |
| `grades-et-promotions.md` | « Sapper Strike » ; missions commandées | « Destruction des forces spéciales impériales (important) » ; missions d'incursion | GcArmyExpedition#34 (XIVAPI v2) ; Addon#10510 |
| `logement-et-sous-lieutenant.md` | « Opération Dzemael » ; « Opération Val d'Aurum » | + noms anglais | Quest#66664 ; Quest#66667 |
| `logement-et-sous-lieutenant.md` | « Un carnet oublié » | + (*Rising to the Challenge*) | Quest#66967 |
| `rejoindre.md` | « Tales of Adventure » | « Contes d'aventures » (*Tales of Adventure*) | Item#13991 |
| `sceaux-de-compagnie.md` | Leves de compagnie | Mandats de grande compagnie (*Grand Company leves*) | Completion#2015 ; HowTo#112 |
| `sceaux-de-compagnie.md` | Livraison d'équipement | Prises de guerre (*Expert Delivery*) | Addon#4574 ; HowTo#90 |
| `sceaux-de-compagnie.md` | Missions d'approvisionnement | Missions de ravitaillement (*Supply & Provisioning Missions*) | Addon#4570 ; HowTo#89 |
| `sceaux-de-compagnie.md` | Seal Sweetener | Solde accrue | CompanyAction#6 |
| `sceaux-de-compagnie.md` | missions d'approvisionnement, livraisons d'équipement, leves (resume) | missions de ravitaillement, Prises de guerre, mandats de grande compagnie | Addon#4570 ; HowTo#89 ; Addon#4574 ; HowTo#90 ; Completion#2015 ; HowTo#112 |
| `sceaux-de-compagnie.md` | prime « aventurier en détresse » | « Bonus de rôle recherché » (*Adventurer in Need*) | Addon#10997 |
| `sceaux-de-compagnie.md` | « Opération Dzemael » ; « Opération Val d'Aurum » | + noms anglais | Quest#66664 ; Quest#66667 |

## housing {#housing}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `decorer.md` | Hall du domaine | « Bâtiment » (*Estate Hall*) | Addon#6205 |
| `decorer.md` | cloche | sonnette | EObjName#2000072 |
| `demolition-automatique.md` | gardien résidentiel | officier du logement (*resident caretaker*) | ENpcResident#1005632 |
| `installations.md` | Cloche de convocation ; un marché | Sonnette (*summoning bell*) ; tableau des ventes (*market board*) | EObjName#2000072 ; EObjName#2000073 |
| `installations.md` | Livre de messages | Livre de correspondance (*Message Book*) | Addon#6390 |
| `installations.md` | Réglages du domaine > renoncer au terrain ; « Vacate Chambers » | Réglages > « Céder le terrain » ; « Détruire la chambre » (*Vacate Chambers*) | Addon#6208 ; Addon#6234 ; Addon#6468 |
| `installations.md` | locataires | cohabitants (*tenants*) | Addon#16218 |
| `installations.md` | Écurie à chocobo | Écurie à chocobos (*Chocobo Stable*) | Item#7989 |
| `installations.md` | écurie à chocobo ; cloche des servants (resume) | écurie à chocobos ; sonnette des servants | Item#7989 ; EObjName#2000072 |
| `quartiers-et-quetes.md` | (*Where the Heart Is*) | (*Where the Heart Is (Mist)*) | Quest#66750 |
| `quartiers-et-quetes.md` | Ingleside | Le Coin de l'Âtre (*Ingleside*) | PlaceName#3718 |
| `quartiers-et-quetes.md` | Lily Hills | Plaine-aux-Lys | PlaceName#1807 |
| `quartiers-et-quetes.md` | Red Rooster Stead | Métairie du Coq rouge | PlaceName#200 |
| `quartiers-et-quetes.md` | The Sultana's Breath | Le Souffle de la Sultane | PlaceName#1211 |
| `quartiers-et-quetes.md` | The Topmast | Le Mât de hune | PlaceName#1805 |
| `quartiers-et-quetes.md` | de Métairie du Coq rouge (auto) | de la Métairie du Coq rouge | PlaceName#200 |
| `quartiers-et-quetes.md` | sous-division | annexe (*subdivision*) | PlaceName#1806 |
| `quartiers-et-quetes.md` | « La maison de mes rêves à La Coupe » | + (*Where the Heart Is (The Goblet)*) | Quest#66749 |
| `quartiers-et-quetes.md` | « La maison de mes rêves à Lavandière » | + (*Where the Heart Is (The Lavender Beds)*) | Quest#66748 |
| `types-et-prix.md` | *Cottage*, *House*, *Mansion* | Maisonnette, Pavillon, Villa | PlaceName#1106-1108 |
| `types-et-prix.md` | gardien du hall | officier des appartements (*apartment caretaker*) | ENpcResident#1018089 |
| `types-et-prix.md` | ward ; sous-division | secteur (*ward*) ; annexe (*subdivision*) | Addon#6351 ; PlaceName#1806 |

## ile-de-lunule {#ile-de-lunule}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `carrefour.md` | rencontres critiques | confrontations critiques | Addon#16619 ; Completion#5170 |
| `carrefour.md` | « Tour fourchue » | + (*The Forked Tower*) | Completion#5171 |
| `conseils.md` | Party Finder ; « shout » | Recherche d'équipe (*Party Finder*) ; « Hurler » (*Shout*) | Addon#2201 ; Addon#645 |
| `conseils.md` | rencontres critiques | confrontations critiques | Addon#16619 ; Completion#5170 |
| `deblocage.md` | *Sacks of Nuts* | Insignes de chasse (*Sacks of Nuts*) | Item#26533 |
| `deblocage.md` | Neo Kingdom | du néo-royaume (*Neo Kingdom*) | Item#42696 |
| `jobs-de-soutien.md` | *Phantom Mastery* | Maître fantôme (*Phantom Mastery*) | Status#4226 |
| `jobs-de-soutien.md` | Expedition Antiquarian | numismate de l'expédition (*expedition antiquarian*) | ENpcResident#1053614 |
| `jobs-de-soutien.md` | rencontres critiques | confrontations critiques | Addon#16619 ; Completion#5170 |
| `jobs-de-soutien.md` | « Occult Libra » | Magi Acuité (*Occult Libra*) | Action#49094 |
| `niveau-de-savoir.md` | rencontres critiques | confrontations critiques | Addon#16619 ; Completion#5170 |
| `recompenses.md` | *Enlightenment Pieces* ; *Enlightenment Obols* (en argent et en or) | pièces d'argent et d'or des douze cités ; pièces de nickel et de platine des douze cités | Addon#16597, #16598, #17251, #17252 |
| `recompenses.md` | Persistent Pots | Pas de pot pour les pots | Fate#1976 |
| `recompenses.md` | des Pas de pot pour les pots (auto) | « Pas de pot pour les pots » | Fate#1976 |
| `recompenses.md` | rencontres critiques | confrontations critiques | Addon#16619 ; Completion#5170 |
| `recompenses.md` | « carotte de la bonne fortune » | + (*Fortune Carrot*) | Item#48096 |
| `rencontres.md` | *Vulnerability Up* ; *Battle High* | Vulnérabilité augmentée ; Passion du combat | Status#64 ; Status#4229 |
| `rencontres.md` | Persistent Pots | Pas de pot pour les pots | Fate#1976 |
| `rencontres.md` | Rencontres critiques (*Critical Encounters*) | Confrontations critiques (*Critical Encounters*) | Addon#16619 ; Completion#5170 |
| `rencontres.md` | des Pas de pot pour les pots (auto) | « Pas de pot pour les pots » | Fate#1976 |
| `rencontres.md` | rencontres critiques (titre) | confrontations critiques | Addon#16619 ; Completion#5170 |
| `rencontres.md` | « Occult Libra » | Magi Acuité (*Occult Libra*) | Action#49094 |
| `tour-fourchue.md` | *The Forked Tower: Blood* (nom français non vérifié) | Tour fourchue de la Force (*The Forked Tower: Blood*) | Completion#5171 |
| `tour-fourchue.md` | *The Forked Tower: Magic* (français confirmé pour l'extrême seulement) | Tour fourchue de la Magie (*The Forked Tower: Magic*) | Completion#5198 ; ContentFinderCondition#1114 |
| `tour-fourchue.md` | rencontres critiques | confrontations critiques | Addon#16619 ; Completion#5170 |

## jardinage {#jardinage}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `arrosage-et-delais.md` | Blood Pepper | Piment sanglant | Item#13754 |
| `arrosage-et-delais.md` | Curiel Root | Carotte de Curiel | Item#7894 |
| `arrosage-et-delais.md` | Doman Plum | Prune de Doma | Item#8158 |
| `arrosage-et-delais.md` | Gysahl Greens | Légumes de Gysahl | Item#4868 |
| `arrosage-et-delais.md` | Han Lemon | Citron de Radz-at-Han | Item#8163 |
| `arrosage-et-delais.md` | Krakka Root | Carotte de Krakka | Item#8165 |
| `arrosage-et-delais.md` | Mimett Gourd | Potiron de Mimett | Item#7897 |
| `arrosage-et-delais.md` | Pahsana Fruit | Tomate de Pahsana | Item#7900 |
| `arrosage-et-delais.md` | Royal Fern | Fougère royale | Item#20793 |
| `arrosage-et-delais.md` | Sylkis Bud | Artichaut de Sylkis | Item#7895 |
| `arrosage-et-delais.md` | Tantalplant | Aubergine de Tantal (*Tantalplant*) | Item#7898 |
| `arrosage-et-delais.md` | Thavnairian Onion | Oignon de Thavnair | Item#8166 |
| `ce-qui-vaut-la-peine.md` | Blood Pepper | Piment sanglant | Item#13754 |
| `ce-qui-vaut-la-peine.md` | Byakko Cub | Bébé Byakko | Item#21920 |
| `ce-qui-vaut-la-peine.md` | Cieldalaes Pineapple | Ananas des Cieldalaes | Item#8162 |
| `ce-qui-vaut-la-peine.md` | Curiel Root | Carotte de Curiel | Item#7894 |
| `ce-qui-vaut-la-peine.md` | Doman Plum | Prune de Doma | Item#8158 |
| `ce-qui-vaut-la-peine.md` | Faust Striking Dummy | Mannequin d'entraînement faust | Item#14066 |
| `ce-qui-vaut-la-peine.md` | Flying Chair | Fauteuil volant | Item#21052 |
| `ce-qui-vaut-la-peine.md` | Glazenut ; Cloudsbreath ; Broombush | Noix luisante ; Jasmin céleste ; Genêt | Item#7775 ; Item#20791 ; Item#7776 |
| `ce-qui-vaut-la-peine.md` | Gysahl Greens | Légumes de Gysahl | Item#4868 |
| `ce-qui-vaut-la-peine.md` | Han Lemon | Citron de Radz-at-Han | Item#8163 |
| `ce-qui-vaut-la-peine.md` | Hunt Billmaster | responsable de la Chasse | ENpcResident#1001379 |
| `ce-qui-vaut-la-peine.md` | Krakka Root | Carotte de Krakka | Item#8165 |
| `ce-qui-vaut-la-peine.md` | Magic Broom | Balai enchanté | Item#7568 |
| `ce-qui-vaut-la-peine.md` | Magicked Bed | Lit magique | Item#26782 |
| `ce-qui-vaut-la-peine.md` | Mamook Pear | Poire alligator de Mamook | Item#8159 |
| `ce-qui-vaut-la-peine.md` | Mimett Gourd | Potiron de Mimett | Item#7897 |
| `ce-qui-vaut-la-peine.md` | O'Ghomoro Berry | Raisin d'O'Ghomoro (*O'Ghomoro Berries*) | Item#8161 |
| `ce-qui-vaut-la-peine.md` | Pahsana Fruit | Tomate de Pahsana | Item#7900 |
| `ce-qui-vaut-la-peine.md` | Private Moai | Mini-moai | Item#21916 |
| `ce-qui-vaut-la-peine.md` | Royal Fern | Fougère royale | Item#20793 |
| `ce-qui-vaut-la-peine.md` | Sylkis Bud | Artichaut de Sylkis | Item#7895 |
| `ce-qui-vaut-la-peine.md` | Tantalplant | Aubergine de Tantal | Item#7898 |
| `ce-qui-vaut-la-peine.md` | Thavnairian Onion | Oignon de Thavnair | Item#8166 |
| `ce-qui-vaut-la-peine.md` | Umbrella Fig | Branche de figuier parasol | Item#7773 |
| `ce-qui-vaut-la-peine.md` | Valfruit | Groseille sanguine du Val | Item#8160 |
| `ce-qui-vaut-la-peine.md` | Wind-up Shinryu | Mini-Shinryu | Item#21065 |
| `ce-qui-vaut-la-peine.md` | Xelphatol Apple | Pomme de Xelphatol | Item#8157 |
| `ce-qui-vaut-la-peine.md` | fournisseur de matériaux | marchand (*material supplier*) | ENpcResident#1005633 |
| `ce-qui-vaut-la-peine.md` | oignon de Thavnairian (resume) | Oignon de Thavnair | Item#8166 |
| `croisements.md` | Curiel Root | Carotte de Curiel | Item#7894 |
| `croisements.md` | Gysahl Greens | Légumes de Gysahl | Item#4868 |
| `croisements.md` | Mimett Gourd | Potiron de Mimett | Item#7897 |
| `croisements.md` | Pahsana Fruit | Tomate de Pahsana | Item#7900 |
| `croisements.md` | Sylkis Bud | Artichaut de Sylkis | Item#7895 |
| `croisements.md` | Tantalplant | Aubergine de Tantal | Item#7898 |
| `croisements.md` | Thavnairian Onion | Oignon de Thavnair | Item#8166 |
| `croisements.md` | oignon de Thavnairian | Oignon de Thavnair | Item#8166 |
| `materiel-et-lieux.md` | Blood Pepper | Piment sanglant | Item#13754 |
| `materiel-et-lieux.md` | Broombush | Genêt | Item#7776 |
| `materiel-et-lieux.md` | Glazenut | Noix luisante | Item#7775 |
| `materiel-et-lieux.md` | Thanalan ; Shroud ; La Noscea (terreaux) | Terreau thanalanais ; Terreau sombrelinçois ; Terreau noscéen | Item#7764-7766 ; Item#7761-7763 ; Item#7758-7760 |
| `materiel-et-lieux.md` | Thavnairian Onion | Oignon de Thavnair | Item#8166 |
| `materiel-et-lieux.md` | engrais (*Fish Meal*) | Farine de poisson (*Fish Meal*) | Item#7767 |
| `materiel-et-lieux.md` | fournisseur de matériaux | marchand (*material supplier*) | ENpcResident#1005633 |
| `materiel-et-lieux.md` | ronde / oblongue / deluxe | Potager rond / rectangulaire / de luxe | Item#7128-7130 |
| `materiel-et-lieux.md` | terreau Thanalan de grade 3 ; Hammerlea | Terreau thanalanais III ; Martelterre (*Hammerlea*) | Item#7766 ; PlaceName#243 |

## mandats {#mandats}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `deblocage-et-allocations.md` | - **Allocations** : 3 | - **Allocations** (en jeu « autorisations de mandats », *leve allowances*) : 3 | Addon#1092, Addon#4593 |
| `ou-les-prendre.md` | **Forêt noire** | **Forêt de Sombrelinceul** (*The Black Shroud*) | PlaceName#23 |
| `ou-les-prendre.md` | - Noms français de lieux et de la plupart des PNJ non vérifiés ; **Malihali** `[O]`. | - Noms français des lieux et des PNJ lus dans les données du jeu `[O]`. | PlaceName, ENpcResident#1011208/1018997/1027847/1037263/1048390 |
| `ou-les-prendre.md` | Aleport 15-19 | Port-aux-Ales (*Aleport*) 15-19 | PlaceName#223 |
| `ou-les-prendre.md` | Bentbranch 10-14 | Brancharquée (*Bentbranch*) 10-14 | PlaceName#70 |
| `ou-les-prendre.md` | Camp Bluefog | Camp de Brumebleue | PlaceName#325 |
| `ou-les-prendre.md` | Camp Drybone | Camp des Os desséchés | PlaceName#300 |
| `ou-les-prendre.md` | Camp Tranquil | Camp des Sentes tranquilles | PlaceName#123 |
| `ou-les-prendre.md` | Hawthorne Hut | Hutte des Hawthorne | PlaceName#107 |
| `ou-les-prendre.md` | Little Ala Mhigo | Petite Ala Mhigo | PlaceName#313 |
| `ou-les-prendre.md` | Moraby Drydocks | Chantier naval de Moraby | PlaceName#337 |
| `ou-les-prendre.md` | Observatorium 35-39 | Observatoire (*Observatorium*) 35-39 | PlaceName#385 |
| `ou-les-prendre.md` | Quarrymill 20-29 | Moulin de la Carrière (*Quarrymill*) 20-29 | PlaceName#129 |
| `ou-les-prendre.md` | Red Rooster Stead | Métairie du Coq rouge | PlaceName#200 |
| `ou-les-prendre.md` | Saint Coinach's Find | Trouvaille de Saint-Coinach | PlaceName#416 |
| `ou-les-prendre.md` | Scorpion Crossing | Rond-point des Scorpions | PlaceName#263 |
| `ou-les-prendre.md` | Swiftperch 10-14 | Le Martinet (*Swiftperch*) 10-14 | PlaceName#218 |
| `ou-les-prendre.md` | The Bannock | Le Bannock | PlaceName#90 |
| `ou-les-prendre.md` | Whitebrim 40-44 | L'Arête blanche (*Whitebrim*) 40-44 | PlaceName#383 |
| `ou-les-prendre.md` | Wineport 35-39 | Port-aux-Vins (*Wineport*) 35-39 | PlaceName#216 |
| `ou-les-prendre.md` | le donneur s'appelle un *levemete* (nom FR non vérifié) | le donneur s'appelle un mandant (*levemete*) | ENpcResident#1000101 / Addon#678 |
| `types.md` | **Temples d'Ishgard** : grandes versions | **Mandats ishgardais** (*Temple Leves*) : grandes versions | HowTo#218 |

## mascottes {#mascottes}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `carrefour.md` | (PGS, *Lord of Verminion*) | (PGS, Choc des mascottes (*Lord of Verminion*)) | Addon#9550 |
| `ce-que-c-est.md` | dans le jeu de plateau *Lord of Verminion* (patch 3.1) | dans le jeu de plateau Choc des mascottes (*Lord of Verminion*, patch 3.1) | Addon#9550 |
| `ou-en-obtenir-facilement.md` | (*The Gridanian / Lominsan / Ul'dahn Envoy*) | (« L'émissaire de Gridania », « L'émissaire de Limsa Lominsa » ou « L'émissaire d'Ul'dah », *The Gridanian / Lominsan / Ul'dahn Envoy*) | Quest#66043, Quest#66082, Quest#66064 |
| `ou-en-obtenir-facilement.md` | / Mini-jeu de Faux Hollows (Idyllée) / | / Mini-jeu Touché-tourné (*Faux Hollows*, Idyllée) / | Addon#11013 |
| `ou-en-obtenir-facilement.md` | ; les PNJ et quêtes sont en anglais quand le nom français n'a pas été relu. | ; ceux des PNJ, lieux et quêtes aussi `[O]`. | Quest, ENpcResident, PlaceName |
| `ou-en-obtenir-facilement.md` | Aleport | Port-aux-Ales | PlaceName#223 |
| `ou-en-obtenir-facilement.md` | Chocobo Square | Square des chocobos | PlaceName#1500 |
| `ou-en-obtenir-facilement.md` | It Was a Very Good Year | Un pied de vigne ambulant | Quest#66386 |
| `ou-en-obtenir-facilement.md` | It's Possibly a Primal | Un nouveau Primordial ? | Quest#66724 |
| `ou-en-obtenir-facilement.md` | Junkmonger Nonoroon | Nonoroon renifle-nid | BNpcName#1237 |
| `ou-en-obtenir-facilement.md` | Khloe Aliapoh à Idyllée / | Khloe Aliapoh à Idyllée (*Idyllshire*) / | PlaceName#2082 |
| `ou-en-obtenir-facilement.md` | Poor Maid's Mill | Hameau des Malheureuses | PlaceName#232 |
| `ou-en-obtenir-facilement.md` | Revenant's Toll | Glas des revenants | PlaceName#411 |
| `ou-en-obtenir-facilement.md` | chez le Faux Commander (X:5.7 Y:6.1) | chez le « Président » (*faux commander*, X:5.7 Y:6.1) | ENpcResident#1028179 |
| `ou-en-obtenir-facilement.md` | quête du Moogle livreur « Taupologie » | quête du Mog postier (*delivery moogle*) « Taupologie » | ENpcResident#1000063 |
| `par-mode-d-obtention.md` | - Les voies sûres (achat direct) : gils, PGS, sceaux, certificats, mini-jeu | - Les voies sûres (achat direct) : gils, PGS, sceaux, jetons de hauts faits, mini-jeu | Item#21172 |
| `par-mode-d-obtention.md` | / Éditions collector, cérémonies d'union éternelle, produits | / Éditions collector, cérémonies du lien éternel, produits | Addon#1615 |
| `par-mode-d-obtention.md` | PGS, sceaux, certificats de haut fait, Aventures imaginaires de Khloe, mini-jeu, cauris, assignats / | PGS, sceaux, jetons de hauts faits (*Achievement Certificates*), Aventures imaginaires de Khloe, mini-jeu, assignats insulaires (*cowries*), assignats / | Item#21172, Item#37549, Item#37550 |
| `par-mode-d-obtention.md` | chez le quartier-maître de n'importe quelle grande compagnie | chez l'officier de la logistique (*quartermaster*) de n'importe quelle grande compagnie | ENpcResident#1002387 |
| `par-mode-d-obtention.md` | des éditions collector et des cérémonies d'union éternelle, qui | des éditions collector et des cérémonies du lien éternel (*Ceremony of Eternal Bonding*), qui | Addon#1615 |
| `par-mode-d-obtention.md` | par lettre du Moogle livreur | par lettre du Mog postier (*delivery moogle*) | ENpcResident#1000063 |

## materias {#materias}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `bases.md` | « Matéria de la barbarie maîtrisée XII » (*Savage Aim*) | Matéria de la barbarie maîtrisée XII (*Savage Aim Materia XII*) | Item#41772 |
| `extraire-symbiose.md` | **Extraire** : équipement | **Extraire** (en jeu « Matérialiser », *Extract Materia*) : équipement | Addon#4435 |
| `extraire-symbiose.md` | PNJ Swynbroes au Brasier | PNJ Swynbroes aux Fumerolles (*The Bonfire*) | PlaceName#295 |
| `retirer-et-transmuter.md` | **Retirer** (*Retrieve Materia*) | **Retirer** (en jeu « Dessertir », *Retrieve Materia*) | Addon#5484 |
| `retirer-et-transmuter.md` | **Transmuter** : quête | **Transmuter** (en jeu « Transmatérialisation », *Materia Transmutation*) : quête | Addon#3902 |
| `retirer-et-transmuter.md` | après « Le maître des matérias » | après « Le maître des matérias » (*Life, Materia and Everything*) | Quest#65808 |
| `sertir.md` | **F'hobhas**, Le Brasier (Thanalan central) | **F'hobhas**, Les Fumerolles (*The Bonfire*, Thanalan central) | PlaceName#295 |
| `sertir.md` | resume: "Débloquer le sertissage avec « Attachement spirituel » (niveau 19) ; un sertisseur PNJ ou | resume: "Débloquer le sertissage avec « Attachement spirituel » (niveau 19) ; un spécialiste ès matérias (PNJ) ou | ENpcResident#1017619 |
| `sertir.md` | un sertisseur se trouve | un spécialiste ès matérias (*materia melder*) se trouve | ENpcResident#1017619 |
| `sertissage-avance.md` | Les sertisseurs PNJ **ne** le font pas | Les spécialistes ès matérias (*materia melders*, les PNJ sertisseurs) **ne** le font pas | ENpcResident#1017619 |

## meteo {#meteo}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `carrefour.md` | conversion, prévisionniste, usages | conversion, météorologue, usages | ENpcResident#1009716 |
| `carrefour.md` | cycles de météo, prévisionniste en jeu | cycles de météo, météorologue en jeu | ENpcResident#1009716 |
| `cycles-et-usages.md` | (Tension pour Défi : le Chevalier des ombres (*Steel Reign*)) | (Désespérance pour Défi : le Chevalier des ombres (*Steel Reign*)) | Weather#20 |
| `cycles-et-usages.md` | (par exemple Tension, en français « Désespérance ») | (par exemple Désespérance (*Tension*)) | Weather#20 |
| `cycles-et-usages.md` | **Prévisionniste** (*Skywatcher*, en français « météorologue ») | **Météorologue** (*skywatcher*) | ENpcResident#1009716 |
| `cycles-et-usages.md` | - **Eureka** : | - **Eurêka** (*Eureka*) : | ContentType#26 |
| `cycles-et-usages.md` | Steel Reign | Défi : le Chevalier des ombres | Fate#196 |
| `cycles-et-usages.md` | la puissance de *Sea Shanty* | la puissance d'Explosion tournicoton (*Sea Shanty*) | Action#34580 |
| `cycles-et-usages.md` | le prévisionniste du jeu donne | le météorologue du jeu donne | ENpcResident#1009716 |
| `cycles-et-usages.md` | matériaux du Diadem | matériaux du Diadème (*The Diadem*) | PlaceName#1647 |
| `cycles-et-usages.md` | titre: 'Météo : cycles de huit heures, prévisionniste et usages' | titre: 'Météo : cycles de huit heures, météorologue et usages' | ENpcResident#1009716 |
| `formule-de-calcul.md` | préférer le prévisionniste | préférer le météorologue | ENpcResident#1009716 |

## mirages {#mirages}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `belles-tenues-facilement.md` | **Quartier-maître de grande compagnie** | **Officier de la logistique (*quartermaster*) de grande compagnie** | ENpcResident#1002387 |
| `belles-tenues-facilement.md` | Les tenues complètes (patch 7.1) | Les mirages d'ensemble (*Outfit Glamours*, patch 7.1) | Addon#15645 |
| `carrefour.md` | commode à mirages, plaques, armoire, tenues | coiffeuse mirage, planches mirage, bahut personnel, mirages d'ensemble | Addon#3735, Addon#3185, Addon#3734, Addon#15645 |
| `commode-et-plaques.md` | - **Appliquer une plaque** : depuis la commode, | - **Appliquer une planche** : depuis la coiffeuse, | Addon#3185 |
| `commode-et-plaques.md` | - **Armoire** : stockage de capacité infinie pour certains équipements ; ses objets entrent dans les plaques. Nom français et liste des objets non vérifiés. `[R]` | - **Bahut personnel** : stockage de capacité infinie pour certains équipements ; ses objets entrent dans les planches. Liste des objets non vérifiée. `[R]` | Addon#3734 |
| `commode-et-plaques.md` | - **Commode à mirages** : dans | - **Coiffeuse mirage** : dans | Addon#3735 |
| `commode-et-plaques.md` | - **Plaques de mirage** : 20 plaques (10 à l'origine | - **Planches mirage** (*Glamour Plates*) : 20 planches (10 à l'origine | Addon#3185 |
| `commode-et-plaques.md` | - **Tenues** (*Outfit Glamours*, patch 7.1) : un ensemble assorti occupe un seul emplacement de commode | - **Mirages d'ensemble** (*Outfit Glamours*, patch 7.1) : un ensemble assorti occupe un seul emplacement de coiffeuse | Addon#15645 |
| `commode-et-plaques.md` | On crée une plaque en choisissant, par catégorie, un mirage stocké ou un objet de l'armoire. | On crée une planche en choisissant, par catégorie, un mirage stocké ou un objet du bahut personnel (*Armoire*). | Addon#3734 |
| `commode-et-plaques.md` | Piège : une commode pleine | Piège : une coiffeuse pleine | Addon#3735 |
| `commode-et-plaques.md` | on range les apparences dans une commode. | on range les apparences dans une coiffeuse mirage (*Glamour Dresser*). | Addon#3735 |
| `commode-et-plaques.md` | resume: "La commode à mirages stocke 800 objets en chambre d'auberge ; 20 plaques mémorisent | resume: "La coiffeuse mirage stocke 800 objets en chambre d'auberge ; 20 planches mirage mémorisent | Addon#3735, Addon#3185 |
| `commode-et-plaques.md` | titre: "Mirages : commode, plaques, armoire et tenues" | titre: "Mirages : coiffeuse mirage, planches, bahut personnel et mirages d'ensemble" | Addon#3735, Addon#3185, Addon#3734, Addon#15645 |
| `deblocage-et-prismes.md` | A Self-improving Man | L'homme le plus classe du monde | Quest#66957 |
| `deblocage-et-prismes.md` | Submission Impossible | Juste une illusion | Quest#66958 |
| `deblocage-et-prismes.md` | Vesper Bay | Baie des Vêpres | PlaceName#274 |
| `deblocage-et-prismes.md` | quartier-maître de grande compagnie (200 sceaux | officier de la logistique (*quartermaster*) de grande compagnie (200 sceaux | ENpcResident#1002387 |
| `deblocage-et-prismes.md` | rangé dans la commode. | rangé dans la coiffeuse mirage. | Addon#3735 |
| `deblocage-et-prismes.md` | sanctuaire insulaire | Félicité insulaire (*Island Sanctuary*) | ContentType#36 |
| `deblocage-et-prismes.md` | « Juste une illusion » (*Submission Impossible*), noms FR non vérifiés) | « Juste une illusion » (*Submission Impossible*)) | Quest#66957, Quest#66958 |
| `deblocage-et-prismes.md` | « Le mirage est dans le jus », Disciple | « Le mirage est dans le jus » (*Absolutely Glamourous*), Disciple | Quest#68554 |

## montures {#montures}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `aleas-et-gemmes-bicolores.md` | / Edelina - Mor Dhona - 500 bons de gemmes bicolores / | / Edelina - Mor Dhona - 500 bons de livraison de gemmes bicolores (*Bicolor Gemstone Vouchers*) / | Item#35833 |
| `aleas-et-gemmes-bicolores.md` | 12 Chi Bolts (FATE "Mémoire vive : arrêter le processus (*Omicron Recall: Killing Order*)" - Ultima | 12 boulons de Khi (*Chi Bolts*) (ALÉA Mémoire vive : arrêter le processus (*Omicron Recall: Killing Order*) - Ultima | Item#36633 |
| `aleas-et-gemmes-bicolores.md` | 12 Ixion Horns (FATE "Défi : l'étalon survolté (*A Horse Outside*)" - Les Lacs | 12 cornes d'Ixion (*Ixion Horns*) (ALÉA Défi : l'étalon survolté (*A Horse Outside*) - Les Lacs | Item#20638 |
| `aleas-et-gemmes-bicolores.md` | 12 Rouage du Formidable (*Formidable Cog*) (FATE "Formidable : l'arme secrète (*A Finale Most Formidable*)" - Kholusia) | 12 rouages du Formidable (*Formidable Cog*) (ALÉA Formidable : l'arme secrète (*A Finale Most Formidable*) - Kholusia) | Item#27973 |
| `aleas-et-gemmes-bicolores.md` | 500 Turali bons de gemmes bicolores / | 500 bons de livraison de gemmes bicolores turaliens (*Turali Bicolor Gemstone Vouchers*) / | Item#43961 |
| `aleas-et-gemmes-bicolores.md` | A Finale Most Formidable | Formidable : l'arme secrète | Fate#1464 |
| `aleas-et-gemmes-bicolores.md` | A Horse Outside | Défi : l'étalon survolté | Fate#1103 |
| `aleas-et-gemmes-bicolores.md` | Omicron Recall: Killing Order | Mémoire vive : arrêter le processus | Fate#1855 |
| `aleas-et-gemmes-bicolores.md` | Rhalgr's Reach | L'Étendue de Rhalgr | PlaceName#2403 |
| `aleas-et-gemmes-bicolores.md` | The Lochs | Les Lacs | PlaceName#2408 |
| `aleas-et-gemmes-bicolores.md` | The Serpentlord Seethes | Ttokrrone : lutte ensablée | Fate#1871 |
| `aleas-et-gemmes-bicolores.md` | Uah'shepya - Solution Nine - 12 Ttokrrone Scales (FATE "Ttokrrone : lutte ensablée (*The Serpentlord Seethes*)" - Shaaloani) | Uah'shepya - Solution Neuf (*Solution Nine*) - 12 écailles de Ttokrrone (*Ttokrrone Scales*) (ALÉA Ttokrrone : lutte ensablée (*The Serpentlord Seethes*) - Shaaloani) | PlaceName#4503, Item#41803 |
| `aleas-et-gemmes-bicolores.md` | Ultima Thule | Ultima Thulé | PlaceName#3712 |
| `aleas-et-gemmes-bicolores.md` | demandent **500 bons de gemmes bicolores** (*bicolor gemstone vouchers*, `[O]` : bon de livraison de gemmes bicolores) chez | demandent **500 bons de livraison de gemmes bicolores** `[O]` chez | Item#35833 |
| `aleas-et-gemmes-bicolores.md` | par des objets de FATE précis (cornes d'Ixion, rouages, boulons, écailles) ou par des bons de gemmes bicolores échangés | par des objets d'ALÉA précis (cornes d'Ixion, rouages, boulons, écailles) ou par des bons de livraison de gemmes bicolores échangés | Addon#5768, Item#35833 |
| `artisanat-recolte-assignats.md` | (100,000 Orange Gatherer's Scrips `[?]`) | (100,000 assignats orange de récolteur (*Orange Gatherers' Scrips*)) | Item#41785 |
| `artisanat-recolte-assignats.md` | (100,000 Orange Gatherer's Scrips) | (100,000 assignats orange de récolteur) | Item#41785 |
| `artisanat-recolte-assignats.md` | / 5.21 / Kupo of Fortune / | / 5.21 / Kupo de la fortune (*Kupo of Fortune*) / | Addon#12780 |
| `artisanat-recolte-assignats.md` | / Cosmic Fortune - Sinus Ardonum ; Mech Pilot Reward - Sinus Ardonum / | / Roue de la fortune cosmique (*Cosmic Fortune*) - Sinus Ardorum ; Mech Pilot Reward `[?]` - Sinus Ardorum / | PlaceName#2568 / Addon#16915, PlaceName#5219 |
| `artisanat-recolte-assignats.md` | / Crafted by Alchemist / | / Fabriqué par un alchimiste (*Alchemist*) / | ClassJob#14 |
| `artisanat-recolte-assignats.md` | / Crafted by Carpenter - Le Donjon | / Fabriqué par un menuisier (*Carpenter*) - Le Donjon | ClassJob#8 |
| `artisanat-recolte-assignats.md` | / Enie - The Firmament - 4,200 assignats d'Azurée / | / Enie - Azurée (*The Firmament*) - 4,200 assignats d'Azurée / | PlaceName#3435 |
| `artisanat-recolte-assignats.md` | 60 Auxesia Token Booklets | 60 attestations d'exploration d'Auxesia (*Auxesia Token Booklets*) | Item#52091 |
| `artisanat-recolte-assignats.md` | 60 Oizys Token Booklets | 60 attestations d'exploration d'Oizys (*Oizys Token Booklets*) | Item#50829 |
| `artisanat-recolte-assignats.md` | 60 Phaenna Token Booklets | 60 attestations d'exploration de Phaenna (*Phaenna Token Booklets*) | Item#47343 |
| `artisanat-recolte-assignats.md` | Cosmic Fortune - | Roue de la fortune cosmique - | PlaceName#2568 / Addon#16915 |
| `artisanat-recolte-assignats.md` | Enie - The Firmament - 30 Fête Tokens | Enie - Azurée - 30 coupons de feste (*Fête Tokens*) | PlaceName#3435, Item#33870 |
| `artisanat-recolte-assignats.md` | Enie - The Firmament - 8,400 | Enie - Azurée - 8,400 | PlaceName#3435 |
| `artisanat-recolte-assignats.md` | Fête Present | Boîte à cadeaux de feste | Item#33441 |
| `artisanat-recolte-assignats.md` | Gold Ancient Record | Relique archéologique (or) | Item#50411 |
| `artisanat-recolte-assignats.md` | Splendors Vendor | négociante en articles rares | ENpcResident#1012229 |
| `artisanat-recolte-assignats.md` | The Dungeons of Lyhe Ghiah | Le Donjon hypogéen du Lyhe Ghiah | ContentFinderCondition#688 |
| `artisanat-recolte-assignats.md` | demandent 100 000 assignats de récolte orange `[R]` | demandent 100 000 assignats orange de récolteur `[R]` | Item#41785 |
| `artisanat-recolte-assignats.md` | jetons de monture de récolte et crédits | avoirs de cavalier (récolte) et crédits | Item#41807 |
| `artisanat-recolte-assignats.md` | les autres coûtent 8 400 assignats ou des enregistrements anciens `[R]` | les autres coûtent 8 400 assignats ou des reliques archéologiques (or) `[R]` | Item#50411 |
| `artisanat-recolte-assignats.md` | négociante en articles rares (*Splendors Vendor*) - Solution Nine - 100 Mount Tokens (100,000 Orange Gatherer's Scrips) | négociante en articles rares (*Splendors Vendor*) - Solution Neuf (*Solution Nine*) - 100 avoirs de cavalier (*Mount Tokens*) (100,000 Orange Gatherer's Scrips `[?]`) | PlaceName#4503, Item#41807 |
| `artisanat-recolte-assignats.md` | négociante en articles rares - Solution Nine - 100 Mount Tokens (100,000 Orange Gatherer's Scrips) | négociante en articles rares - Solution Neuf - 100 avoirs de cavalier (100,000 Orange Gatherer's Scrips) | PlaceName#4503, Item#41807 |
| `artisanat-recolte-assignats.md` | ou des livrets de jetons `[R]` | ou des attestations d'exploration `[R]` | Item#47343 |
| `aventures-imaginaires.md` | / 2 certificat de mérite d'argent de Khloe ; 250 | / 2 certificats de mérite d'argent de Khloe ; 250 | Item#22444 |
| `aventures-imaginaires.md` | comptoir de Khloe Aliapoh à Idyllshire) | comptoir de Khloe Aliapoh à Idyllée (*Idyllshire*)) | PlaceName#2082 |
| `carrefour.md` | courants d'éther | vents éthérés | MainCommand#67 |
| `carrefour.md` | montures finales (Kirin, Firebird, etc.) | montures finales (Kirin, Hôô, etc.) | Mount#105 |
| `cartes-aux-tresors.md` | (Excitatron 6000, Shifting Gymnasion Agonon, Cenote Ja Ja Gural, Vault Oneiron) | (Le Ludodrome, Elpis Gymnasion, Cénote Ja Ja Gural, Le coffre d'Oneiron) | ContentFinderCondition#819, #909, #993, #1060 |
| `cartes-aux-tresors.md` | (plumes resplendissantes, cornes brûlantes, bouteilles de tonique excitant `[?]` pour les noms français) | (plumes resplendissantes, cornes ardentes, ludotoniques `[O]` pour les noms français) | Item#37491, Item#39592, Item#39590 |
| `cartes-aux-tresors.md` | 3 Bottles Of Ludotonique (*Exciting Tonic*) (Le Ludodrome | 3 ludotoniques (*Bottles of Exciting Tonic*) (Le Ludodrome | Item#39590 |
| `cartes-aux-tresors.md` | 3 Burning Horns (Elpis Gymnasion - Gold Chests) | 3 cornes ardentes (*Burning Horns*) (Elpis Gymnasion - Gold Chests) | Item#39592 |
| `cartes-aux-tresors.md` | Cenote Ja Ja Gural | Cénote Ja Ja Gural | ContentFinderCondition#993 |
| `cartes-aux-tresors.md` | Exciting Tonic | Ludotonique | Item#39590 |
| `cartes-aux-tresors.md` | Nesvaaz - Radz-at-Han - 3 Resplendent Feathers (Le Ludodrome (*The Excitatron 6000*) or Elpis Gymnasion (*The Shifting Gymnasion Agonon*)) | Nesvaaz - Radz-at-Han - 3 plumes resplendissantes (*Resplendent Feathers*) (Le Ludodrome (*The Excitatron 6000*) ou Elpis Gymnasion (*The Shifting Gymnasion Agonon*)) | Item#37491 |
| `cartes-aux-tresors.md` | The Excitatron 6000 | Le Ludodrome | ContentFinderCondition#819 |
| `cartes-aux-tresors.md` | The Shifting Gymnasion Agonon | Elpis Gymnasion | ContentFinderCondition#909 |
| `cartes-aux-tresors.md` | Uah'shepya - Solution Nine - 3 Twilight Gemstones (Cénote Ja Ja Gural (*Cenote Ja Ja Gural*) or Le coffre d'Oneiron (*Vault Oneiron*)) | Uah'shepya - Solution Neuf (*Solution Nine*) - 3 gemmes du crépuscule (*Twilight Gemstones*) (Cénote Ja Ja Gural (*Cenote Ja Ja Gural*) ou Le coffre d'Oneiron (*Vault Oneiron*)) | PlaceName#4503, Item#41805 |
| `cartes-aux-tresors.md` | Vault Oneiron | Le coffre d'Oneiron | ContentFinderCondition#1060 |
| `cartes-aux-tresors.md` | viennent de Le coffre d'Oneiron ou s'achètent avec 3 gemmes crépusculaires `[R]` | viennent du Coffre d'Oneiron ou s'achètent avec 3 gemmes du crépuscule `[R]` | ContentFinderCondition#1060, Item#41805 |
| `chasse.md` | Bertana - Idyllshire - 6 Clan Mark Logs | Bertana - Idyllée (*Idyllshire*) - 6 journaux de membre du clan (*Clan Mark Logs*) | PlaceName#2082, Item#13625 |
| `chasse.md` | Old Sharlayan | Vieille Sharlayan | PlaceName#3706 |
| `chasse.md` | The Crystarium | Cristarium | PlaceName#516 |
| `defis-extremes-arr-heavensward.md` | **Alicorne de jais** (*Nightmare*), le Cratère des tisons (extrême) (*The Bowl of Embers (Extreme)*) ; Hurlœil (extrême) (*The Howling Eye (Extreme)*) ; le Nombril (extrême) (*The Navel (Extreme)*). | **Alicorne de jais** (*Nightmare*), Le Cratère des tisons (extrême) ; Hurlœil (extrême) ; Le Nombril (extrême). | ContentFinderCondition (majuscule, anglais déjà donné) |
| `defis-extremes-arr-heavensward.md` | / 2.2 / le Cratère des tisons (extrême) | / 2.2 / Le Cratère des tisons (extrême) | ContentFinderCondition (majuscule) |
| `defis-extremes-arr-heavensward.md` | / 2.2 / le Nombril (extrême) | / 2.2 / Le Nombril (extrême) | ContentFinderCondition (majuscule) |
| `defis-extremes-arr-heavensward.md` | / 2.3 / l'Arbre du jugement | / 2.3 / L'Arbre du jugement | ContentFinderCondition (majuscule) |
| `defis-extremes-arr-heavensward.md` | / 2.4 / l'Amphithéâtre d'Akh Afah | / 2.4 / L'Amphithéâtre d'Akh Afah | ContentFinderCondition (majuscule) |
| `defis-extremes-arr-heavensward.md` | / 3.2 / le règne de Thordan | / 3.2 / Le règne de Thordan | ContentFinderCondition#91 (majuscule) |
| `defis-extremes-arr-heavensward.md` | / 3.3 / l'ire de Nidhogg | / 3.3 / L'ire de Nidhogg | ContentFinderCondition#170 (majuscule) |
| `defis-extremes-arr-heavensward.md` | Idyllshire (X:7.5 Y:6.1) | Idyllée (*Idyllshire*) (X:7.5 Y:6.1) | PlaceName#2082 |
| `defis-extremes-arr-heavensward.md` | The Whorleater (Extreme) | Le Briseur de marées (extrême) | ContentFinderCondition#73 |
| `defis-extremes-arr-heavensward.md` | Walking Atlas | aventurier improvisé guide | ENpcResident#1017656 |
| `defis-extremes-arr-heavensward.md` | Wandering Minstrel | ménestrel errant | ENpcResident#1000533 |
| `defis-extremes-endwalker-dawntrail.md` | / 6.1 / le Répons final | / 6.1 / Le Répons final | ContentFinderCondition (majuscule) |
| `defis-extremes-endwalker-dawntrail.md` | Smithy - Tuliyollal - 99 Guardian Arkveld Certificates | forgeron itinérant (*smithy*) - Tuliyollal - 99 certificats Gardien (*Guardian Arkveld Certificates*) | ENpcResident#1054473, Item#47101 |
| `defis-extremes-endwalker-dawntrail.md` | Tonawawtan Boy | petit Tonawawta | ENpcResident#1058935 |
| `defis-extremes-endwalker-dawntrail.md` | quête : Singingway, Vieille Sharlayan (X:11.5 | quête : Singingway, Vieille Sharlayan (*Old Sharlayan*) (X:11.5 | PlaceName#3706 |
| `defis-extremes-stormblood-shadowbringers.md` | / 4.0 / la Crique aux tributs | / 4.0 / La Crique aux tributs | ContentFinderCondition (majuscule) |
| `defis-extremes-stormblood-shadowbringers.md` | / 4.2 / la Clairière de Jade | / 4.2 / La Clairière de Jade | ContentFinderCondition (majuscule) |
| `defis-extremes-stormblood-shadowbringers.md` | / 4.4 / le Nid des Lamentations | / 4.4 / Le Nid des Lamentations | ContentFinderCondition (majuscule) |
| `defis-extremes-stormblood-shadowbringers.md` | / 4.45 / l'Îlot des Amertumes | / 4.45 / L'Îlot des Amertumes | ContentFinderCondition (majuscule) |
| `defis-extremes-stormblood-shadowbringers.md` | / 5.0 / la Valse du Monarque | / 5.0 / La Valse du Monarque | ContentFinderCondition (majuscule) |
| `defis-extremes-stormblood-shadowbringers.md` | News Hawker | crieur de journaux | ENpcResident#1026860 |
| `defis-extremes-stormblood-shadowbringers.md` | The Lochs | Les Lacs | PlaceName#2408 |
| `defis-extremes-stormblood-shadowbringers.md` | Warmachina Fanatic | maquettiste des Forges | ENpcResident#1032764 |
| `defis-extremes.md` | (le Cauchemar, *Nightmare*, n'est pas requis) | (l'Alicorne de jais, *Nightmare*, n'est pas requise) | Mount#22 |
| `defis-extremes.md` | Les défis dits « Ballade du ménestrel » (*Minstrel's Ballad*) sont aussi des défis extrêmes. | Les défis dont le nom anglais commence par *The Minstrel's Ballad* (en français, le nom seul : Le règne de Thordan, L'ire de Nidhogg...) sont aussi des défis extrêmes. | ContentFinderCondition#91, #170 |
| `donjons-et-donjons-sans-fond.md` | (*Another…*, donjons alternatifs) | (*Variant Dungeons*, *Criterion Dungeons* ; en jeu « donjons à embranchements » et « donjons alternatifs ») | JournalGenre#108, JournalGenre#306 |
| `donjons-et-donjons-sans-fond.md` | (Palais des morts, Heaven-on-High, Eureka Orthos, Pilgrim's Traverse) : des sacs donnent la monture au hasard ; les sacs de Pilgrim's Traverse permettent aussi un achat avec 99 reliques `[R]` | (Palais des morts (*The Palace of the Dead*), Pilier des Cieux (*Heaven-on-High*), Eurêka Orthos (*Eureka Orthos*), Sanctuaire des pèlerins (*Pilgrim's Traverse*)) : des sacs donnent la monture au hasard ; au Sanctuaire des pèlerins, on peut aussi l'acheter avec 99 gemmes des pèlerins `[R]` | DeepDungeon#1, #2, #4, ContentFinderCondition#897, Item#46263 |
| `donjons-et-donjons-sans-fond.md` | / 7.35 / 99 First Light Relics ; Pilgrim's Traverse - sac de la Lumière originelle / | / 7.35 / 99 gemmes des pèlerins ; Sanctuaire des pèlerins - sac de la Lumière originelle / | Item#46263, DeepDungeon#4 |
| `donjons-et-donjons-sans-fond.md` | / 7.35 / 99 First Light Relics ; Pilgrim's Traverse - sac de la Lumière originelle /⏎/ **Protecteur | / 7.35 / 99 gemmes des pèlerins (*First Light Relics*) ; Sanctuaire des pèlerins - sac de la Lumière originelle `[?]` /⏎/ **Protecteur | Item#46263, DeepDungeon#4 |
| `donjons-et-donjons-sans-fond.md` | / Ala Mhigo (*Ala Mhigo*) / | / Ala Mhigo / | ContentFinderCondition#247 (FR = EN) |
| `donjons-et-donjons-sans-fond.md` | / Eureka Orthos - Gold Sack / | / Eurêka Orthos - trésor étrange de grade III (*Gold-tinged Sack*) / | ContentFinderCondition#897, Item#38947 |
| `donjons-et-donjons-sans-fond.md` | / Heaven-on-High - Platinum Sack / | / Pilier des Cieux - trésor énigmatique de grade III (*Platinum-haloed Sack*) / | DeepDungeon#2, Item#23225 |
| `donjons-et-donjons-sans-fond.md` | / Pilgrim's Traverse - Silver Sack / | / Sanctuaire des pèlerins - Silver Sack `[?]` / | DeepDungeon#4 |
| `donjons-et-donjons-sans-fond.md` | / The Palace of the Dead - Gold Sack / | / Palais des morts - trésor mystérieux de grade IV (*Gold-trimmed Sack*) / | DeepDungeon#1, Item#16173 |
| `donjons-et-donjons-sans-fond.md` | E-Una-Kotor - Quarrymill (South Shroud) - 10 Gelmorran Potsherds | E-Una-Kotor - Moulin de la Carrière (*Quarrymill*) (Forêt du sud (*South Shroud*)) - 10 tessons de poterie gelmorraine (*Gelmorran Potsherds*) | PlaceName#129, PlaceName#56, Item#15422 |
| `donjons-et-donjons-sans-fond.md` | Trisassant - Old Sharlayan - 100 Aloalo Coins | Trisassant - Vieille Sharlayan - 100 pièces d'or de l'île d'Aloalo (*Aloalo Coins*) | PlaceName#3706, Item#41079 |
| `donjons-et-donjons-sans-fond.md` | Trisassant - Old Sharlayan - 100 Corvosi Manuscripts | Trisassant - Vieille Sharlayan - 100 écrits corvosiens (*Corvosi Manuscripts*) | PlaceName#3706, Item#49125 |
| `donjons-et-donjons-sans-fond.md` | Trisassant - Old Sharlayan - 100 Pieces of Corvosi Brass | Trisassant - Vieille Sharlayan - 100 pièces en laiton corvosiennes (*Pieces of Corvosi Brass*) | PlaceName#3706, Item#50847 |
| `donjons-et-donjons-sans-fond.md` | Trisassant - Old Sharlayan - 100 Shishu Coins | Trisassant - Vieille Sharlayan - 100 tsûhô de Shishû (*Shishu Coins*) | PlaceName#3706, Item#39885 |
| `donjons-et-donjons-sans-fond.md` | Trisassant - Old Sharlayan - 100 Sil'dihn Silvers | Trisassant - Vieille Sharlayan - 100 pièces d'argent sildiennes (*Sil'dihn Silvers*) | PlaceName#3706, Item#38534 |
| `donjons-et-donjons-sans-fond.md` | chez **Trisassant**, Vieille Sharlayan `[R]` | chez **Trisassant**, Vieille Sharlayan (*Old Sharlayan*) `[R]` | PlaceName#3706 |
| `epopee-et-quetes.md` | (rang 5 de livraisons personnalisées, niveau 70 | (rang 5 de commandes spéciales, niveau 70 | ContentType#25 |
| `epopee-et-quetes.md` | / Livraisons personnalisées : rang 5 avec Ehll Tou | / Commandes spéciales (*Custom Deliveries*) : rang 5 avec Ehll Tou | ContentType#25 |
| `epopee-et-quetes.md` | offre aussi la boussole d'éther / | offre aussi la boussole éthéréenne (*Aether Compass*) / | EventItem#2001886 |
| `eureka-bozja-occult-crescent.md` | / Dalriada - Final Boss Chest ; | / Assaut sur le Dalriada (*The Dalriada*) - Final Boss Chest ; | DynamicEvent#32 |
| `eureka-bozja-occult-crescent.md` | / lapin du bonheur (*Happy Bunny*) Lockbox - Eurêka Pyros | / coffre (*Lockbox*) du lapin du bonheur (*Happy Bunny*) - Eurêka Pyros | ENpcResident#1042437 |
| `eureka-bozja-occult-crescent.md` | / lapin du bonheur Lockbox - Eurêka Hydatos | / coffre du lapin du bonheur - Eurêka Hydatos | ENpcResident#1042437 |
| `eureka-bozja-occult-crescent.md` | 500 Arcane Amulets | 500 talismans de la Magie (*Arcane Amulets*) | Item#51977 |
| `eureka-bozja-occult-crescent.md` | 99 Chunks of Sanguinite | 99 gemmes mystiques de la Force (*Chunks of Sanguinite*) | Item#47868 |
| `eureka-bozja-occult-crescent.md` | Anemos Lockbox | Coffre verrouillé d'Anemos | Item#22508 |
| `eureka-bozja-occult-crescent.md` | Eureka Hydatos | Eurêka Hydatos | PlaceName#2545 |
| `eureka-bozja-occult-crescent.md` | Eureka Pyros | Eurêka Pyros | PlaceName#2530 |
| `eureka-bozja-occult-crescent.md` | Expedition Antiquarian | numismate de l'expédition | ENpcResident#1053614 |
| `eureka-bozja-occult-crescent.md` | Happy Bunny | lapin du bonheur | ENpcResident#1042437 |
| `eureka-bozja-occult-crescent.md` | Les **opérations de terrain** sont | Les **missions d'exploration** (*Field Operations*) sont | Addon#2307 |
| `eureka-bozja-occult-crescent.md` | North Horn | Île de Lunule septentrionale | PlaceName#5577 |
| `eureka-bozja-occult-crescent.md` | South Horn | Île de Lunule méridionale | PlaceName#4932 |
| `eureka-bozja-occult-crescent.md` | Southern Front Lockbox | Coffre verrouillé du Front sud de Bozja | Item#31357 |
| `eureka-bozja-occult-crescent.md` | The Forked Tower: Magic | Tour fourchue de la Magie | DynamicEvent#64 |
| `eureka-bozja-occult-crescent.md` | The Forked Tower: Magic (Extreme) | Tour fourchue de la Magie (extrême) | DynamicEvent#65 |
| `eureka-bozja-occult-crescent.md` | viennent des opérations de terrain (Eurêka | viennent des missions d'exploration (Eurêka | Addon#2307 |
| `evenements-saisonniers.md` | (Starlight, All Saints' Wake, etc.) | (fête des étoiles, Veillée des saints, etc.) | JournalGenre#249, #248 |
| `evenements-saisonniers.md` | (patch 7.58, Starlight Celebration 2026) | (patch 7.58, fête des étoiles 2026) | JournalGenre#249 |
| `evenements-saisonniers.md` | / 3.07 / All Saints' Wake (2015) | / 3.07 / Veillée des saints (*All Saints' Wake*) (2015) | JournalGenre#248 |
| `evenements-saisonniers.md` | / 4.2 / Valentione's Day (2018) | / 4.2 / Valention (2018) | JournalGenre#240 |
| `evenements-saisonniers.md` | / 4.2 / Valentione's Day (2018) ; boutique en ligne (Station Mog) /⏎/ **Fauteuil demi-cœur gauche | / 4.2 / Valention (*Valentione's Day*) (2018) ; boutique en ligne (Station Mog) /⏎/ **Fauteuil demi-cœur gauche | JournalGenre#240 |
| `evenements-saisonniers.md` | / 410 MGF (Fall Guys collaboration) / | / 410 points de Célébrité du Gold Saucer (*MGF*) (Fall Guys collaboration) / | Item#41629 |
| `evenements-saisonniers.md` | / All Saints' Wake (2019) | / Veillée des saints (2019) | JournalGenre#248 |
| `evenements-saisonniers.md` | / All Saints' Wake (2025) | / Veillée des saints (2025) | JournalGenre#248 |
| `evenements-saisonniers.md` | / Hatching-tide (2017) | / Chasse aux Prœufs (*Hatching-tide*) (2017) | JournalGenre#244 |
| `evenements-saisonniers.md` | / Little Ladies' Day & Hatching-tide (2024) | / Fête des demoiselles & chasse aux Prœufs (*Little Ladies' Day & Hatching-tide*) (2024) | JournalGenre#243 |
| `evenements-saisonniers.md` | / Moogle Treasure Trove Event / | / Collection Mog Mog (*Moogle Treasure Trove*) / | Addon#15909 |
| `evenements-saisonniers.md` | / Moonfire Faire (2021) | / Feux de la Mort (*Moonfire Faire*) (2021) | JournalGenre#246 |
| `evenements-saisonniers.md` | / Moonfire Faire (2026) | / Feux de la Mort (2026) | JournalGenre#246 |
| `evenements-saisonniers.md` | / The Rising (2023) | / Fête de la Commémoration (*The Rising*) (2023) | JournalGenre#247 |
| `evenements-saisonniers.md` | / The Starlight Celebration (2017) | / Fête des étoiles (*The Starlight Celebration*) (2017) | JournalGenre#249 |
| `evenements-saisonniers.md` | / The Starlight Celebration (2020) | / Fête des étoiles (2020) | JournalGenre#249 |
| `evenements-saisonniers.md` | / The Starlight Celebration (2022) | / Fête des étoiles (2022) | JournalGenre#249 |
| `evenements-saisonniers.md` | / The Starlight Celebration (2026) | / Fête des étoiles (2026) | JournalGenre#249 |
| `felicite-insulaire.md` | (Sanctuary Rank 10) | (rang de félicité (*Sanctuary Rank*) 10) | Addon#14252 |
| `felicite-insulaire.md` | (Sanctuary Rank 12) | (rang de félicité 12) | Addon#14252 |
| `felicite-insulaire.md` | (Sanctuary Rank 16) | (rang de félicité 16) | Addon#14252 |
| `felicite-insulaire.md` | (Sanctuary Rank 20) | (rang de félicité 20) | Addon#14252 |
| `felicite-insulaire.md` | 200 Vegetal Vouchers | 200 certificats végétaux (*Vegetal Vouchers*) | Item#41709 |
| `felicite-insulaire.md` | Sanctuary Materiel Container | Malle-surprise insulaire | Item#41667 |
| `felicite-insulaire.md` | par rang d'île ou avec des conteneurs de matériel. | par rang d'île ou avec des malles-surprises insulaires. | Item#41667 |
| `gil-et-divers.md` | / At level 30 or above, speak with the ménestrel errant (*Wandering Minstrel*) in Noscea orientale (*Eastern La Noscea*) (Final Fantasy XIV 1.0) / | / À partir du niveau 30, parler au ménestrel errant (*wandering minstrel*) en Noscea orientale (*Eastern La Noscea*) (Final Fantasy XIV 1.0) / | ENpcResident#1000533, PlaceName#32 (grammaire) |
| `gil-et-divers.md` | 1 Espoille d'expédition en fonte (*Iron Voyage Spoil*) (Sea of Clouds Sector 24) | 1 espoille d'expédition en fonte (*Iron Voyage Spoil*) (Mer de nuages - secteur 24 (*Sea of Clouds - Sector 24*)) | AirshipExplorationPoint#24 |
| `gil-et-divers.md` | 1 butin de voyage de fer (*Iron Voyage Spoil*) auprès de la négociante d'espoilles (négociante d'espoilles, `[O]`) | 1 espoille d'expédition en fonte auprès de la négociante d'espoilles `[O]` | Item#15112 |
| `gil-et-divers.md` | Eastern La Noscea | Noscea orientale | PlaceName#32 |
| `gil-et-divers.md` | Iron Voyage Spoil | Espoille d'expédition en fonte | Item#15112 |
| `gil-et-divers.md` | Neon - Solution Nine - 7,500,000 | Neon - Solution Neuf (*Solution Nine*) - 7,500,000 | PlaceName#4503 |
| `gil-et-divers.md` | Spoils Collector | négociante d'espoilles | ENpcResident#1016261 |
| `gil-et-divers.md` | Wandering Minstrel | ménestrel errant | ENpcResident#1000533 |
| `gold-saucer.md` | - **Réalistes** : Adamantoise (200 000 PGS) | - **Réalistes** : Adamankhélone (200 000 PGS) | Mount (Adamantoise) |
| `gold-saucer.md` | / 430 MGC / | / 430 devises du Gold Saucer (DGS, *MGC*) / | Item#52322, Addon#17822 |
| `gold-saucer.md` | Keybound Square | Square des clavistes | PlaceName#4962 |
| `gold-saucer.md` | Les points **PGS** (*Manderville Gold Saucer Points*, *MGP*) viennent du Triple Triad, | Les points du Gold Saucer, ou **PGS** (*Manderville Gold Saucer Points*, *MGP*), viennent de la Triple Triade (*Triple Triad*), | Addon#3667, Addon#9529 |
| `gold-saucer.md` | MGC Trader | préposé aux lots | ENpcResident#1058753 |
| `gold-saucer.md` | Sabotender Emperador | Pampa emperador | Mount#180 |
| `gold-saucer.md` | des mini-jeux de la Gold Saucer. On accède à la Gold Saucer par | des mini-jeux du Gold Saucer. On accède au Gold Saucer par | HowTo#201 (genre) |
| `gold-saucer.md` | s'achète avec 430 « MGC » : un marchand préposé aux lots (*MGC Trader*), place Square des clavistes (*Keybound Square*) | s'achète avec 430 devises du Gold Saucer : préposé aux lots (*MGC trader*), Square des clavistes (*Keybound Square*) | ENpcResident#1058753, PlaceName#4962 |
| `gold-saucer.md` | s'achètent à la Gold Saucer avec des points Gold Saucer (PGS) ou une monnaie spéciale (MGC) | s'achètent au Gold Saucer avec des points du Gold Saucer (PGS) ou une monnaie spéciale (devises du Gold Saucer, DGS) | HowTo#201, Addon#3667, Item#52322, Addon#17822 |
| `gold-saucer.md` | titre: "Montures de la Gold Saucer (points PGS)" | titre: "Montures du Gold Saucer (points PGS)" | HowTo#201 (genre) |
| `gold-saucer.md` | une quête (« Brave New World ») dans la source | une quête (« Créatures ennemies ») dans la source | Quest#69571 |
| `hauts-faits.md` | (Requires Achievement "Adepte des bêtes V (*A Beast in the Hand V*)") | (demande le haut fait « Adepte des bêtes V » (*A Beast in the Hand V*)) | Achievement#4032 |
| `hauts-faits.md` | (« Tank You… », « A Life of Adventure… ») | (« … philanthrope », « … du corps et de l'esprit ») | Achievement#1955, Achievement#2277 |
| `hauts-faits.md` | A Beast in the Hand V | Adepte des bêtes V | Achievement#4032 |
| `hauts-faits.md` | Bentbranch Meadows | Ranch de Brancharquée | PlaceName#94 |
| `hauts-faits.md` | Kornago Merchant | marchand du cornago | ENpcResident#1059342 |
| `hauts-faits.md` | Old Gridania | Vieille Gridania | PlaceName#53 |
| `jcj.md` | - Les saisons du Festin sont | - Les saisons de The Feast sont | Completion#2153 |
| `jcj.md` | de l'ancien *Feast* (saisons 3 à 20) | de l'ancien mode The Feast (saisons 3 à 20) | Completion#2153 |
| `jcj.md` | saisons du Festin (anciennes) | saisons de The Feast (anciennes) | Completion#2153 |
| `jcj.md` | titre: "Montures du JcJ (Front, Festin, séries JcJ)" | titre: "Montures du JcJ (Front, The Feast, séries JcJ)" | Completion#2153 (FR = EN) |
| `parrainage-et-collector.md` | - 8 pennes de chocobo doré /⏎/ **Gémellia** | - 8 pennes de chocobo doré (*Gold Chocobo Feathers*) /⏎/ **Gémellia** | Item#12994 |
| `parrainage-et-collector.md` | / Ceremony of Eternal Bonding (Gold/Platinum) / | / Cérémonie du lien éternel (*Ceremony of Eternal Bonding*) (Gold/Platinum) / | Addon#1615 |
| `parrainage-et-collector.md` | Calamity Salvager | consigneur | ENpcResident#1006004 |
| `parrainage-et-collector.md` | Fly the Falcon Mount Campaign ; Moogle Treasure Trove Event | Fly the Falcon Mount Campaign ; Collection Mog Mog (*Moogle Treasure Trove*) | Addon#15909 |
| `parrainage-et-collector.md` | La monture de cérémonie (Ceremony of Eternal Bonding) est | La monture de la cérémonie du lien éternel est | Addon#1615 |
| `parrainage-et-collector.md` | campagne Twitch, cérémonie de mariage. | campagne Twitch, cérémonie du lien éternel (le mariage du jeu). | Addon#1615 |
| `plusieurs-places.md` | (Sanctuary Rank 20) | (rang de félicité 20) | Addon#14252 |
| `plusieurs-places.md` | / Ceremony of Eternal Bonding (Gold/Platinum) / | / Cérémonie du lien éternel (*Ceremony of Eternal Bonding*) (Gold/Platinum) / | Addon#1615 |
| `plusieurs-places.md` | Calamity Salvager | consigneur | ENpcResident#1006004 |
| `plusieurs-places.md` | choisir « **monter en passager** » (*Ride Pillion*) puis le numéro de siège `[R]` (libellé français non vérifié `[?]`). | choisir « **Monter à plusieurs** » (*Ride Pillion*) puis le numéro de siège `[R]` (libellé français `[O]`). | Addon#779 |
| `premier-chocobo.md` | au palefrenier (*stable hand*) | au palefrenier (*chocobokeep*) | ENpcResident#1000136 |
| `premier-chocobo.md` | ouvrir le guide des montures (menu Personnage) et glisser son icône sur une barre d'actions `[M]` (libellé exact du menu non vérifié). | ouvrir l'Encyclopédie des montures (*Mount Guide*, menu Personnage) et glisser son icône sur une barre d'actions `[M]`. | Addon#8300 |
| `premier-chocobo.md` | « À chacun sa monture » (Le meilleur ami de l'homme (*My Little Chocobo*), niveau 20) | « À chacun sa monture » (*My Little Chocobo*, niveau 20) | Quest#66236, #66237, #66238 (correction : « Le meilleur ami de l'homme » est le haut fait Achievement#590, pas la quête) |
| `quetes-tribales.md` | (Lakeland) - 18 Hammered Frogments | (Grand-Lac (*Lakeland*)) - 18 médailles naines (*Hammered Frogments*) | PlaceName#2953, Item#28188 |
| `quetes-tribales.md` | (Les Marges (*The Fringes*)) - 18 Ananta Dreamstaves | (Les Marges (*The Fringes*)) - 18 barrettes béatifiques anantas (*Ananta Dreamstaves*) | Item#21935 |
| `quetes-tribales.md` | (Les Marges) - 18 Ananta Dreamstaves | (Les Marges) - 18 barrettes béatifiques anantas | Item#21935 |
| `quetes-tribales.md` | (The Rak'tika Greatwood) - 18 Qitari Compliments | (Rak'tika (*The Rak'tika Greatwood*)) - 18 pièces-châtaignes qitari (*Qitari Compliments*) | PlaceName#2957, Item#28187 |
| `quetes-tribales.md` | - 12 Sango kojin (*Kojin Sango*) | - 12 sango kojin (*Kojin Sango*) | Item#21081 (casse) |
| `quetes-tribales.md` | - 18 Fae Fancies | - 18 cristaux illusoires pixies (*Fae Fancies*) | Item#28186 |
| `quetes-tribales.md` | - 18 Loporrit Carats | - 18 carotus (*Loporrit Carats*) | Item#38952 |
| `quetes-tribales.md` | - 18 Nanook mamool ja (*Mamool Ja Nanook*) | - 18 nanook mamool ja (*Mamool Ja Nanook*) | Item#48084 (casse) |
| `quetes-tribales.md` | - 18 Omicron Omnitokens | - 18 omicoins (*Omicron Omnitokens*) | Item#37854 |
| `quetes-tribales.md` | - 18 Pelu Pelplumes | - 18 pluplumes pelupelu (*Pelu Pelplumes*) | Item#44472 |
| `quetes-tribales.md` | - 18 Seiko arkasodara (*Arkasodara Pana*) | - 18 seiko arkasodaras (*Arkasodara Pana*) | Item#36657 (casse) |
| `quetes-tribales.md` | - 20 Koban namazu (*Namazu Koban*) | - 20 koban namazu (*Namazu Koban*) | Item#22525 (casse) |
| `quetes-tribales.md` | / Mogmul Mogbelly - Bahrr Lehs | / Mogmul (*Mogmul Mogbelly*) - Bahrr Lehs | ENpcResident#1017172 |
| `quetes-tribales.md` | / Vath Stickpeddler - Loth ast Vath | / Camelot (*Vath Stickpeddler*) - Loth ast Vath | ENpcResident#1016650 |
| `quetes-tribales.md` | 789th Order Dig | Carrière du 789e ordre | PlaceName#944 |
| `quetes-tribales.md` | A-4 Research | Camp de base A-4 | PlaceName#4041 |
| `quetes-tribales.md` | Amalj'aa Vendor | vendeur amalj'aa | ENpcResident#1005554 |
| `quetes-tribales.md` | Arkasodara Pana | Seiko arkasodara | Item#36657 |
| `quetes-tribales.md` | Dock Poga | Embarcadère de Poga | PlaceName#4595 |
| `quetes-tribales.md` | East Shroud | Forêt de l'est | PlaceName#55 |
| `quetes-tribales.md` | Hoper's Hold | Berceau des espoirs | PlaceName#4290 |
| `quetes-tribales.md` | Hopl's Stopple | Plateau de Hopl | PlaceName#3472 |
| `quetes-tribales.md` | Ixali Vendor | vendeur ixal | ENpcResident#1009205 |
| `quetes-tribales.md` | Kobold Vendor | vendeur kobold | ENpcResident#1008909 |
| `quetes-tribales.md` | Kojin Sango | Sango kojin | Item#21081 |
| `quetes-tribales.md` | Le texte de la dernière colonne reste en anglais (nom du marchand, lieu, prix, rang entre parenthèses). | Dans la dernière colonne, le rang demandé est entre parenthèses ; noms de marchands, de lieux et de monnaies : XIVAPI `[O]`. | ENpcResident, PlaceName, Item |
| `quetes-tribales.md` | Little Solace | Le Refuge | PlaceName#113 |
| `quetes-tribales.md` | Mamool Ja Nanook | Nanook mamool ja | Item#48084 |
| `quetes-tribales.md` | Namazu Koban | Koban namazu | Item#22525 |
| `quetes-tribales.md` | North Shroud | Forêt du nord | PlaceName#57 |
| `quetes-tribales.md` | Novv's Nursery | Couvée de Novv | PlaceName#945 |
| `quetes-tribales.md` | Ok' Gundu Nakki | Île Nakki | PlaceName#2240 |
| `quetes-tribales.md` | Outer La Noscea | Noscea extérieure | PlaceName#350 |
| `quetes-tribales.md` | Rarkorgor - Shelter (Urqopacha) - 18 Yok Huy Wards | Rarkorgor - Relais des Cimes (*Shelter*) (Urqopacha) - 18 cuirasses yok huy (*Yok Huy Wards*) | PlaceName#4961, Item#46178 |
| `quetes-tribales.md` | Ring of Ash | Camp de la Ligue des cendres | PlaceName#482 |
| `quetes-tribales.md` | Sahagin Vendor | vendeur sahuagin | ENpcResident#1008907 |
| `quetes-tribales.md` | Southern Thanalan | Thanalan méridional | PlaceName#45 |
| `quetes-tribales.md` | Sylphic Vendor | vendeur sylphe | ENpcResident#1005569 |
| `quetes-tribales.md` | The Azim Steppe | Steppe d'Azim | PlaceName#2411 |
| `quetes-tribales.md` | The Churning Mists | L'Écume des cieux de Dravania | PlaceName#2002 |
| `quetes-tribales.md` | The Dravanian Forelands | Avant-pays dravanien | PlaceName#2000 |
| `quetes-tribales.md` | The Fringes | Les Marges | PlaceName#2406 |
| `quetes-tribales.md` | The Ruby Sea | Mer de Rubis | PlaceName#2409 |
| `quetes-tribales.md` | The Sea of Clouds | L'Écume des cieux d'Abalathia | PlaceName#2100 |
| `quetes-tribales.md` | Ultima Thule | Ultima Thulé | PlaceName#3712 |
| `quetes-tribales.md` | Watts's Anvil | Garage Watts | PlaceName#3574 |
| `quetes-tribales.md` | Western La Noscea | Noscea occidentale | PlaceName#33 |
| `raids-sadiques.md` | Alexander - The Burden of the Father (Savage) | Alexander - Le Fardeau du Père (sadique) | ContentFinderCondition#119 |
| `raids-sadiques.md` | Alexander - The Soul of the Creator (Savage) | Alexander - L'Âme du Créateur (sadique) | ContentFinderCondition#193 |
| `raids-sadiques.md` | Uah'shepya - Solution Nine - 75 Demi-matéria du vortex obscur (*Clouddark Demimateria II*) ; La Tour de Ténèbres (chaotique) (*The Cloud of Darkness (Chaotic)*) / | Uah'shepya - Solution Neuf - 75 demi-matérias du vortex obscur (*Clouddark Demimateria II*) ; La Tour de Ténèbres (chaotique) / | PlaceName#4503, Item#44869 |
| `raids-sadiques.md` | Uah'shepya - Solution Nine - 99 Demi-matéria de la nuée obscure (*Clouddark Demimateria I*) | Uah'shepya - Solution Neuf (*Solution Nine*) - 99 demi-matérias de la nuée obscure (*Clouddark Demimateria I*) | PlaceName#4503, Item#44868 |
| `raids-sadiques.md` | chez Uah'shepya (Solution Nine) avec des demi-matérias « Clouddark » (99 ou 75) | chez Uah'shepya (Solution Neuf) avec des demi-matérias de la nuée obscure ou du vortex obscur (99 ou 75) | PlaceName#4503, Item#44868, Item#44869 |
| `realistes.md` | (par exemple la Starlight Celebration) | (par exemple la fête des étoiles, *Starlight Celebration*) | JournalGenre#249 |
| `realistes.md` | - **Gold Saucer** : Adamantoise (200 000 PGS) | - **Gold Saucer** : Adamankhélone (200 000 PGS) | Mount (Adamantoise) |
| `realistes.md` | de Khloe, la Gold Saucer, l'artisanat | de Khloe, le Gold Saucer, l'artisanat | HowTo#201 (genre) |
| `station-mog.md` | SDS Fenrir | SLE Fenrir | Mount#71 |
| `vitesse-de-monture.md` | - Quartiers résidentiels, Idyllshire et L'Étendue | - Quartiers résidentiels, Idyllée (*Idyllshire*) et L'Étendue | PlaceName#2082 |
| `vitesse-de-monture.md` | / Antiquaire de l'expédition (Île | / Numismate de l'expédition (*expedition antiquarian*) (Île | ENpcResident#1053614 |
| `vitesse-de-monture.md` | / Intendant de la Résistance de chaque zone / | / Tacticienne (*Resistance quartermaster*) de chaque zone / | ENpcResident#1034202 |
| `vitesse-de-monture.md` | / Responsable de la Chasse de sa grande compagnie | / Responsable de la Chasse (*Hunt billmaster*) de sa grande compagnie | ENpcResident#1001379 |
| `vitesse-de-monture.md` | North Horn | Île de Lunule septentrionale | PlaceName#5577 |
| `vitesse-de-monture.md` | Rhalgr's Reach | L'Étendue de Rhalgr | PlaceName#2403 |
| `vitesse-de-monture.md` | SDS Fenrir | SLE Fenrir | Mount#71 |
| `vitesse-de-monture.md` | South Horn | Île de Lunule méridionale | PlaceName#4932 |
| `vitesse-de-monture.md` | The Forgotten Knight | Le Chevalier oublié | PlaceName#1651 |
| `vitesse-de-monture.md` | courants d'éther | vents éthérés | MainCommand#67 |
| `vitesse-de-monture.md` | une fenêtre « vitesse de monture » qui donne le cran actif de chaque zone `[R]` (libellé français non vérifié `[M]`). | une fenêtre « Vitesse des montures » (*Mount Speed*) qui donne le cran actif de chaque zone `[R]` (libellé français `[O]`). | MainCommand#75, Addon#3150 |
| `voler-et-plonger.md` | courants d'éther (aether currents) | vents éthérés | MainCommand#67 |
| `voler-et-plonger.md` | une boussole d'éther (menu Devoirs > Collection) | une boussole éthéréenne (*Aether Compass*, menu Devoirs > Collection) | EventItem#2001886 |

## quetes-tribales {#quetes-tribales}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `fonctionnement.md` | In Pursuit of the Past | Le dragon du Vigile de Pierre | Quest#66488 |
| `fonctionnement.md` | la page du wiki dit *Bloodsworn* pour le dernier rang | Assermenté★ (*Bloodsworn*) | BeastReputationRank#8 (AlliedNames, lu par l'API XIVAPI v2) |
| `liste-arr-hw-sb.md` | *A Bad Bladder* (niveau 1 selon la source : divergence), FR « Qui sème le vent récolte des plumes » | « Qui sème le vent récolte des plumes » (*A Bad Bladder*) (niveau 1 selon la source : divergence) | Quest#67022 |
| `liste-arr-hw-sb.md` | *Brooding Broodmother* (60), « Les garde-frontières de la Velodyna » | « Les garde-frontières de la Velodyna » (*Brooding Broodmother*) (60) | Quest#68572 |
| `liste-arr-hw-sb.md` | *Heaven-sent* (60), « Kami miniature » | « Kami miniature » (*Heaven-sent*) (60) | Quest#68509 |
| `liste-arr-hw-sb.md` | *Highway Robbery* (41), FR « Un mystérieux vol de salpêtre » | « Un mystérieux vol de salpêtre » (*Highway Robbery*) (41) | Quest#66856 |
| `liste-arr-hw-sb.md` | *One Size Fits All* (60), « Tenue de fête exigée » | « Tenue de fête exigée » (*One Size Fits All*) (60) | Quest#68633 |
| `liste-arr-hw-sb.md` | *Peace for Thanalan* (43), FR « La révolte des cendres » | « La révolte des cendres » (*Peace for Thanalan*) (43) | Quest#66753 |
| `liste-arr-hw-sb.md` | *Seeking Solace* (42), FR « Un tour au Refuge » | « Un tour au Refuge » (*Seeking Solace*) (42) | Quest#66788 |
| `liste-arr-hw-sb.md` | *The Naming of Vath* (50), « Le Vathe sans nom » | « Le Vathe sans nom » (*The Naming of Vath*) (50) | Quest#67791 |
| `liste-arr-hw-sb.md` | *They Came from the Deep* (44), FR « La menace des profondeurs » | « La menace des profondeurs » (*They Came from the Deep*) (44) | Quest#66910 |
| `liste-arr-hw-sb.md` | *Three Beaks to the Wind* (50), « À plumes et à fleurs » | « À plumes et à fleurs » (*Three Beaks to the Wind*) (50) | Quest#67700 |
| `liste-arr-hw-sb.md` | *Tricks and Stones* (50), « Les Mogdernisateurs célestes » | « Les Mogdernisateurs célestes » (*Tricks and Stones*) (50) | Quest#67856 |
| `liste-arr-hw-sb.md` | 789th Order Dig | Carrière du 789e ordre | PlaceName#944 |
| `liste-arr-hw-sb.md` | Avant-pays dravanien | Avant-pays dravanien (*The Dravanian Forelands*) | PlaceName#2000 |
| `liste-arr-hw-sb.md` | East Shroud | Forêt de l'est | PlaceName#55 |
| `liste-arr-hw-sb.md` | Gnathes (Vath) | Gnathes (*Vath*) | BeastTribe#7 |
| `liste-arr-hw-sb.md` | Les noms de zones restent en anglais (noms français non lus). | Noms français de zones, de lieux et de PNJ lus dans les données du jeu. `[O]` | PlaceName, ENpcResident |
| `liste-arr-hw-sb.md` | Limsa Lominsa - Le Tillac | Limsa Lominsa - Le Tillac (*Limsa Lominsa Upper Decks*) | PlaceName#28 |
| `liste-arr-hw-sb.md` | Little Solace | Le Refuge | PlaceName#113 |
| `liste-arr-hw-sb.md` | Mogs célestes (Moogles) | Mogs célestes (*Moogles*) | BeastTribe#8 |
| `liste-arr-hw-sb.md` | Moogles | Mogs célestes | BeastTribe#8 |
| `liste-arr-hw-sb.md` | New Gridania | Nouvelle Gridania | PlaceName#52 |
| `liste-arr-hw-sb.md` | North Shroud | Forêt du nord | PlaceName#57 |
| `liste-arr-hw-sb.md` | Novv's Nursery | Couvée de Novv | PlaceName#945 |
| `liste-arr-hw-sb.md` | Ok' Gundu Nakki | Île Nakki | PlaceName#2240 |
| `liste-arr-hw-sb.md` | Outer La Noscea | Noscea extérieure | PlaceName#350 |
| `liste-arr-hw-sb.md` | Ring of Ash | Camp de la Ligue des cendres | PlaceName#482 |
| `liste-arr-hw-sb.md` | Sea of Clouds | L'Écume des cieux d'Abalathia | PlaceName#2100 |
| `liste-arr-hw-sb.md` | Seething Stonemason | maçon en colère | ENpcResident#1017328 |
| `liste-arr-hw-sb.md` | Seigetsu the Enlightened | Seigetsu (*Seigetsu the Enlightened*) | ENpcResident#1025700 (donneur de Quest#68633) |
| `liste-arr-hw-sb.md` | Southern Thanalan | Thanalan méridional | PlaceName#45 |
| `liste-arr-hw-sb.md` | Swift | Swift Ryder (*Swift*) | ENpcResident#1004576 (donneur de Quest#66753) |
| `liste-arr-hw-sb.md` | The Azim Steppe | Steppe d'Azim | PlaceName#2411 |
| `liste-arr-hw-sb.md` | The Churning Mists | L'Écume des cieux de Dravania | PlaceName#2002 |
| `liste-arr-hw-sb.md` | The Fringes | Les Marges | PlaceName#2406 |
| `liste-arr-hw-sb.md` | The Ruby Sea | Mer de Rubis | PlaceName#2409 |
| `liste-arr-hw-sb.md` | The Sea of Clouds | L'Écume des cieux d'Abalathia | PlaceName#2100 |
| `liste-arr-hw-sb.md` | Ul'dah - Faubourg de Nald | Ul'dah - Faubourg de Nald (*Ul'dah - Steps of Nald*) | PlaceName#40 |
| `liste-arr-hw-sb.md` | Vath Storyteller | conteur des Vathes | ENpcResident#1011928 |
| `liste-arr-hw-sb.md` | Vexed Villager | pêcheur inquiet (*Vexed Villager*) | ENpcResident#1024221 (donneur de Quest#68509) |
| `liste-arr-hw-sb.md` | Western La Noscea | Noscea occidentale | PlaceName#33 |
| `liste-shb-ew-dt.md` | *An Intrepid New Enterprise* (90), « Commerce d'un nouveau genre » | « Commerce d'un nouveau genre » (*An Intrepid New Enterprise*) (90) | Quest#70729 |
| `liste-shb-ew-dt.md` | *Cultivating Hope* (90), « Un champ d'espoir » | « Un champ d'espoir » (*Cultivating Hope*) (90) | Quest#70791 |
| `liste-shb-ew-dt.md` | *Frosty Neighbors* (90), « Les esprits des neiges » | « Les esprits des neiges » (*Frosty Neighbors*) (90) | Quest#70866 |
| `liste-shb-ew-dt.md` | *Hippos Born to Run* (80), « Hippos dans la poussière » | « Hippos dans la poussière » (*Hippos Born to Run*) (80) | Quest#70081 |
| `liste-shb-ew-dt.md` | *It's Dwarfin' Time* (70), « Révolution motorisée » | « Révolution motorisée » (*It's Dwarfin' Time*) (70) | Quest#69432 |
| `liste-shb-ew-dt.md` | *Manic Pixie Dream Realm* (70), « Entre rêve et réalité » | « Entre rêve et réalité » (*Manic Pixie Dream Realm*) (70) | Quest#69219 |
| `liste-shb-ew-dt.md` | *Must Be Dreaming(way)* (80), « Rêves partis ! » | « Rêves partis ! » (*Must Be Dreaming(way)*) (80) | Quest#70217 |
| `liste-shb-ew-dt.md` | *The Café at the End of the Universe* (80) ; titre FR stylisé (« яÉmιni§c∈ηcε 0001 : t∈Rяe§ fεrTiL∑s ») | « яÉmιni§c∈ηcε 0001 : t∈Rяe§ fεrTiL∑s » (*The Café at the End of the Universe*) (80) ; titre français stylisé dans le jeu | Quest#70137 |
| `liste-shb-ew-dt.md` | *The Stewards of Note* (70), « Qui qui qui sont les Qitari ? » | « Qui qui qui sont les Qitari ? » (*The Stewards of Note*) (70) | Quest#69330 |
| `liste-shb-ew-dt.md` | A-4 Research | Camp de base A-4 | PlaceName#4041 |
| `liste-shb-ew-dt.md` | Affable Townsdwarf | Nain insouciant (*Affable Townsdwarf*) | ENpcResident#1033717 (donneur de Quest#69432) |
| `liste-shb-ew-dt.md` | Concerned Mother | mère inquiète (*Concerned Mother*) | ENpcResident#1032720 (donneur de Quest#69330) |
| `liste-shb-ew-dt.md` | Crystarium | Cristarium (*The Crystarium*) | PlaceName#516 |
| `liste-shb-ew-dt.md` | Dock Poga | Embarcadère de Poga | PlaceName#4595 |
| `liste-shb-ew-dt.md` | Hoper's Hold | Berceau des espoirs | PlaceName#4290 |
| `liste-shb-ew-dt.md` | Hopl's Stopple | Plateau de Hopl | PlaceName#3472 |
| `liste-shb-ew-dt.md` | Lakeland | Grand-Lac | PlaceName#2953 |
| `liste-shb-ew-dt.md` | Les noms de zones et de PNJ ne sont pas traduits (non lus). | Noms français de zones, de lieux et de PNJ lus dans les données du jeu. `[O]` | PlaceName, ENpcResident |
| `liste-shb-ew-dt.md` | Pelupelu vêtue de bleu | Pelupelu vêtue de bleu (*Blue-garbed Pelu*) | ENpcResident#1051712 (donneur de Quest#70729) |
| `liste-shb-ew-dt.md` | Pink Pixie | Pixie rose | ENpcResident#1031839 |
| `liste-shb-ew-dt.md` | Rak'tika Greatwood | Rak'tika (*The Rak'tika Greatwood*) | PlaceName#2957 |
| `liste-shb-ew-dt.md` | Ultima Thule | Ultima Thulé | PlaceName#3712 |
| `liste-shb-ew-dt.md` | Vieille Sharlayan | Vieille Sharlayan (*Old Sharlayan*) | PlaceName#3706 |
| `liste-shb-ew-dt.md` | Watts's Anvil | Garage Watts | PlaceName#3574 |
| `liste-shb-ew-dt.md` | Worlar's Echo | L'Écho de Worlar | PlaceName#4562 |
| `recompenses-et-priorites.md` | Ananta | Anantas | BeastTribe#10 |
| `recompenses-et-priorites.md` | Arkasodara | Arkasodaras | BeastTribe#15 |
| `recompenses-et-priorites.md` | Bomb Palanquin | Balancelle bombo | Mount#27 |
| `recompenses-et-priorites.md` | Branchbearer | Sylveplume (*Branchbearer*) | Mount#381 |
| `recompenses-et-priorites.md` | Cavalry Drake | Draconide de cavalerie | Mount#19 |
| `recompenses-et-priorites.md` | Cavalry Elbst | Elbst de cavalerie | Mount#26 |
| `recompenses-et-priorites.md` | Direwolf | Loup sinistre (*Direwolf*) | Mount#35 |
| `recompenses-et-priorites.md` | Démon marin (*Sea Devil*) [remplacement automatique : Item#4910, un poisson] | Démon des mers mécanique (*Wind-up Sea Devil*) | Companion#127 |
| `recompenses-et-priorites.md` | Hippo Cart | Hippochar | Mount#287 |
| `recompenses-et-priorites.md` | Kobolder | Poupée kobolde n°2 (*Wind-up Kobolder*) | Companion#126 |
| `recompenses-et-priorites.md` | Kojin | Kojin verts | BeastTribe#9 |
| `recompenses-et-priorites.md` | Laurel Goobbue | Goobbue couronné | Mount#20 |
| `recompenses-et-priorites.md` | Loporrit | Loporrites | BeastTribe#17 |
| `recompenses-et-priorites.md` | Moogles | Mogs célestes | BeastTribe#8 |
| `recompenses-et-priorites.md` | Moogles | Mogs célestes (*Moogles*) | BeastTribe#8 |
| `recompenses-et-priorites.md` | Moon-hopper | Bondisseur lunaire (*Moon-hopper*) | Mount#285 |
| `recompenses-et-priorites.md` | Ohl Deeh | Ohl Deeh miniature (*Wind-up Ohl Deeh*) | Companion#235 |
| `recompenses-et-priorites.md` | Sworn | Assermenté (*Sworn*) | BeastReputationRank#7 (API) |
| `recompenses-et-priorites.md` | True Griffin | Vrai griffon | Mount#148 |
| `recompenses-et-priorites.md` | Vath | Gnathes (*Vath*) | BeastTribe#7 |
| `recompenses-et-priorites.md` | Wind-up Amalj'aa | Amalj'aa mécanique | Item#6984 |
| `recompenses-et-priorites.md` | Wind-up Dragonet | Mini-dragonnet | Item#15435 |
| `recompenses-et-priorites.md` | Wind-up Founder | Poupée du maître fondateur | Item#8578 |
| `recompenses-et-priorites.md` | Wind-up Kobold | Poupée kobolde | Item#7556 |
| `recompenses-et-priorites.md` | Wind-up Kojin | Kojin mécanique | Item#21056 |
| `recompenses-et-priorites.md` | Wind-up Sahagin | Pantin sahuagin | Item#7557 |
| `recompenses-et-priorites.md` | Wind-up Sylph | Sylphe nain | Item#6211 |
| `recompenses-et-priorites.md` | Wind-up Violet | Poupée de méchant Sylphe | Item#8577 |
| `recompenses-et-priorites.md` | jetons (*Allagan Tomestones*) | mémoquartz allagois (*Allagan Tomestones*) | Addon#3500 |
| `recompenses-et-priorites.md` | rang Trusted | rang Estimé (*Trusted*) | BeastReputationRank#4 (API) |
| `recompenses-et-priorites.md` | ventures | jetons de tâche (*Ventures*) | Item#21072 |
| `recompenses-et-priorites.md` | « Deliverance » | « Livraison et contribution » (*Deliverance*) | Quest#67105 |

## raids {#raids}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `liste-raids-a-8-anciens.md` | Alexander — Créateur | Alexander : le Créateur | WeeklyBingoText#23 |
| `liste-raids-a-8-anciens.md` | Alexander — Fils (Midas) | Alexander : le Fils | WeeklyBingoText#22 |
| `liste-raids-a-8-anciens.md` | Alexander — Père (Gordias) | Alexander : le Père | WeeklyBingoText#21 |
| `liste-raids-a-8-anciens.md` | Cratère des tisons … en version brutale | Le Cratère des tisons (brutal) (*The Bowl of Embers (Hard)*) | ContentFinderCondition#59 |
| `liste-raids-a-8-anciens.md` | Fissure interdimensionnelle | Fissure interdimensionnelle (*The Interdimensional Rift*) | PlaceName#2284 |
| `liste-raids-a-8-anciens.md` | Hurlœil … en version brutale | Hurlœil (brutal) (*The Howling Eye (Hard)*) | ContentFinderCondition#61 |
| `liste-raids-a-8-anciens.md` | Idyllée | Idyllée (*Idyllshire*) | PlaceName#2082 |
| `liste-raids-a-8-anciens.md` | Nombril en version brutale | Le Nombril (brutal) (*The Navel (Hard)*) | ContentFinderCondition#60 |
| `liste-raids-a-8-anciens.md` | mission aléatoire « raids normaux » | Mission aléatoire : raids normaux (*Duty Roulette: Normal Raids*) | ContentRoulette#17 |
| `liste-raids-a-8-recents.md` | Le Grand Vide | Le Grand Vide (*The Empty*) | PlaceName#3143 |
| `liste-raids-a-8-recents.md` | Solution Neuf | Solution Neuf (*Solution Nine*) | PlaceName#4503 |
| `liste-raids-a-8-recents.md` | Vieille Sharlayan | Vieille Sharlayan (*Old Sharlayan*) | PlaceName#3706 |
| `liste-raids-a-8-recents.md` | homme au chapeau de cow-boy (Metem) | homme au chapeau de cow-boy (*Stylish Stranger*, c'est-à-dire Metem) | ENpcResident#1049786 (donneur de Quest#70496) |
| `liste-raids-alliance.md` | Domaine divin - Aglaé | Domaine divin - Aglaé (*Aglaia*) | ContentFinderCondition#866 |
| `liste-raids-alliance.md` | Domaine divin - Euphrosyne | Domaine divin - Euphrosyne (*Euphrosyne*) | ContentFinderCondition#911 |
| `liste-raids-alliance.md` | Domaine divin - Thalie | Domaine divin - Thalie (*Thaleia*) | ContentFinderCondition#962 |
| `liste-raids-alliance.md` | Echoes of Vana'diel (nom FR de la série non vérifié) | Échos de Vana'diel (*Echoes of Vana'diel*) | JournalGenre#33 |
| `liste-raids-alliance.md` | Jeuno - La première perambulation | Jeuno - La première perambulation (*Jeuno: The First Walk*) | ContentFinderCondition#1015 |
| `liste-raids-alliance.md` | La Tour de Cristal (Crystal Tower) | La Tour de Cristal [anglais donné à la première mention, plus haut] | JournalGenre#18 |
| `liste-raids-alliance.md` | La Tour de Ténèbres (chaotique) | La Tour de Ténèbres (chaotique) (*The Cloud of Darkness (Chaotic)*) | ContentFinderCondition#1010 |
| `liste-raids-alliance.md` | La base militaire des Pantins | La base militaire des Pantins (*The Puppets' Bunker*) | ContentFinderCondition#736 |
| `liste-raids-alliance.md` | La réplique de l'usine désaffectée | La réplique de l'usine désaffectée (*The Copied Factory*) | ContentFinderCondition#700 |
| `liste-raids-alliance.md` | La tour de la Contingence | La tour de la Contingence (*The Tower at Paradigm's Breach*) | ContentFinderCondition#779 |
| `liste-raids-alliance.md` | Les noms des séries en français ne sont pas tous vérifiés | Les noms des séries en français sont ceux des catégories du journal de quêtes | JournalGenre#18,21,24,27,31,33 |
| `liste-raids-alliance.md` | Myths of the Realm (nom FR de la série non vérifié) | Le Mythe éorzéen (*Myths of the Realm*) | JournalGenre#31 |
| `liste-raids-alliance.md` | Omphalos | Omphalos (*The Omphalos*) | PlaceName#4031 |
| `liste-raids-alliance.md` | Return to Ivalice (nom FR de la série non vérifié) | Retour à Ivalice (*Return to Ivalice*) | JournalGenre#24 |
| `liste-raids-alliance.md` | San d'Oria - La deuxième perambulation | San d'Oria - La deuxième perambulation (*San d'Oria: The Second Walk*) | ContentFinderCondition#1058 |
| `liste-raids-alliance.md` | Shadow of Mhach (nom FR de la série non vérifié) | Ombre de Mhach (*The Shadow of Mhach*) | JournalGenre#21 ; JournalCategory#21 |
| `liste-raids-alliance.md` | Tour de Cristal | Tour de Cristal (*Crystal Tower*) | JournalGenre#18 |
| `liste-raids-alliance.md` | Vieille Sharlayan | Vieille Sharlayan (*Old Sharlayan*) | PlaceName#3706 |
| `liste-raids-alliance.md` | Windurst - La troisième perambulation | Windurst - La troisième perambulation (*Windurst: The Third Walk*) | ContentFinderCondition#1117 |
| `liste-raids-alliance.md` | l'Arche du néant | L'Arche du néant (*The Void Ark*) | ContentFinderCondition#120 |
| `liste-raids-alliance.md` | la Cité défendue de Mhach | La Cité défendue de Mhach (*The Weeping City of Mhach*) | ContentFinderCondition#168 |
| `liste-raids-alliance.md` | la Cité royale de Rabanastre | La Cité royale de Rabanastre (*The Royal City of Rabanastre*) | ContentFinderCondition#281 |
| `liste-raids-alliance.md` | la Tour de Cristal - Dédale antique | La Tour de Cristal - Dédale antique (*The Labyrinth of the Ancients*) | ContentFinderCondition#92 |
| `liste-raids-alliance.md` | la Tour de Cristal - Monde des Ténèbres | La Tour de Cristal - Monde des Ténèbres (*The World of Darkness*) | ContentFinderCondition#111 |
| `liste-raids-alliance.md` | la Tour de Cristal - Tour de Syrcus | La Tour de Cristal - Tour de Syrcus (*Syrcus Tower*) | ContentFinderCondition#102 |
| `liste-raids-alliance.md` | le Monastère d'Orbonne | Le Monastère d'Orbonne (*The Orbonne Monastery*) | ContentFinderCondition#636 |
| `liste-raids-alliance.md` | le Phare de Ridorana | Le Phare de Ridorana (*The Ridorana Lighthouse*) | ContentFinderCondition#550 |
| `liste-raids-alliance.md` | marchand inquiet | marchand inquiet (*Unquiet Trader*) | ENpcResident#1016125 (donneur de Quest#67740) |
| `liste-raids-alliance.md` | messager hoobigo | messager hoobigo (*Hoobigo Messenger*) | ENpcResident#1045165 / 1051950 (donneur de Quest#70769) |
| `liste-raids-alliance.md` | ménestrel errant | ménestrel errant (*Wandering Minstrel*) | ENpcResident#1000533 |
| `liste-raids-alliance.md` | nain colporteur de rumeurs | Nain colporteur de rumeurs (*Gossipy Dwarf*) | ENpcResident#1031577 |
| `liste-raids-alliance.md` | élève de Baldesion | membre des Élèves de Baldesion (*Fresh-faced Student*) | ENpcResident#1042267 (donneur de Quest#70072) |
| `raids-alliance.md` | la Tour de Cristal | la Tour de Cristal (*Crystal Tower*) | JournalGenre#18 |
| `raids-alliance.md` | mission aléatoire « raids en alliance » | Mission aléatoire : raids en alliance (*Duty Roulette: Alliance Raids*) | ContentRoulette#15 |
| `raids-normaux-fonctionnement.md` | mission aléatoire des raids normaux | Mission aléatoire : raids normaux (*Duty Roulette: Normal Raids*) | ContentRoulette#17 |
| `raids-normaux-fonctionnement.md` | « Sans restriction » | « Sans restriction » (*Unrestricted Party*) | Addon#10008 |
| `sadique-et-fatal.md` | La Tour de Ténèbres | La Tour de Ténèbres (chaotique) (*The Cloud of Darkness (Chaotic)*) | ContentFinderCondition#1010 |
| `sadique-et-fatal.md` | liste des fatals en français seul | anglais ajouté à chaque nom | ContentFinderCondition#280,539,694,788,908,1006,1094 |
| `sadique-et-fatal.md` | ménestrel errant | ménestrel errant (*Wandering Minstrel*) | ENpcResident#1000533 |

## reconstruction-doma {#reconstruction-doma}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `carrefour.md` | Idyllshire | Idyllée | PlaceName#2082 |
| `carrefour.md` | Revenant's Toll | Glas des revenants | PlaceName#411 |
| `carrefour.md` | le quartier de Doma | le Quartier enclavé de Doma (*The Doman Enclave*) | PlaceName#2813 |
| `carrefour.md` | panier de dons | corbeille à dons (*Donation Basket*) | Addon#8825 ; EObjName#2009567 |
| `deblocage.md` | Quartier enclavé de Doma | Quartier enclavé de Doma (*The Doman Enclave*) | PlaceName#2813 |
| `deblocage.md` | Short Arms of the Law | À malin, malin et demi | Quest#65636 |
| `deblocage.md` | cidre | Cidre carmin (*Crimson Cider*) | Item#22436 (récompense de Quest#68622) |
| `deblocage.md` | guilde d'aventuriers domienne | Clan des aventuriers de Doma (*Doman Adventurers' Guild*) | JournalGenre#98 |
| `deblocage.md` | oden | Oden | Item#22434 |
| `deblocage.md` | panier de dons | corbeille à dons (*Donation Basket*) | Addon#8825 |
| `deblocage.md` | pièces d'argent allagoises | Pièces d'argent allagoises (*Allagan Silver Piece*) | Item#5825 |
| `deblocage.md` | poireaux sautés | Sauté de poireaux gyrabaniens (*Sauteed Green Leeks*) | Item#22437 |
| `dons-hebdomadaires.md` | Eurêka | Eurêka (*Eureka*) | ContentType#26 |
| `dons-hebdomadaires.md` | boîte de récupération | Coffre de retrait (*Rescind Donation*) | Addon#11584 |
| `dons-hebdomadaires.md` | demi-matérias claires | Demi-matérias de la clarté (*Clear Demimateria*) | Item#8142-8144 |
| `dons-hebdomadaires.md` | panier | corbeille | Addon#8825 |
| `dons-hebdomadaires.md` | panier de dons | corbeille à dons (*Donation Basket*) | Addon#8825 |
| `dons-hebdomadaires.md` | pièces d'argent allagoises | Pièces d'argent allagoises (*Allagan Silver Piece*) | Item#5825 |
| `etapes.md` | Bio-Doma I | Œuvres de charité I | Achievement#2080 |
| `etapes.md` | Casernes de l'enclave | Caserne du Mimawarigumi (*The Enclave Barracks*) | PlaceName#2856 |
| `etapes.md` | La Cour (*The Yard*) | Ateliers de Shokunin-machi (*The Yard*) | PlaceName#2853 |
| `etapes.md` | Le Domaine de l'enclave | Rizières de Den'en-chi (*The Enclave Demesne*) | PlaceName#2854 |
| `etapes.md` | Le Jardin unique (*The One Garden*) | Jardins de Muniteien (*The One Garden*) | PlaceName#2858 |
| `etapes.md` | Les Dix-Mille Étals (*Ten Thousand Stalls*) | Marché Yorozu-ichiba (*The Ten Thousand Stalls*) | PlaceName#2852 |
| `etapes.md` | Lighting the Way | Les lumières de l'enclave | Quest#68689 |
| `etapes.md` | Noms de quartiers : français non vérifié, anglais du wiki. `[?]` | Noms de quartiers : français lu dans les données du jeu (`PlaceName`) `[O]`, anglais du wiki. | PlaceName#2852-2858 |
| `etapes.md` | Philanthrope (*Philanthropist*) | le titre Philanthrope (*Philanthropist*) [c'est un titre, pas un haut fait] | Title#403 |
| `etapes.md` | Philanthropist | Philanthrope | Title#403 |
| `etapes.md` | Rissai-juku | École Rissai-juku (*Rissai-juku*) | PlaceName#2855 |
| `etapes.md` | Tour de guet | Phare Monomito (*The Watchtower*) | PlaceName#2857 |
| `etapes.md` | haori « Yanxian Merchant's » | Haori de marchand yanxien (*Yanxian Merchant's Haori*) | Item#24288 |

## recyclage {#recyclage}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `carrefour.md` | livraisons d'expert | prises de guerre (*Expert Delivery*) | Addon#4574 ; HowTo#90 |
| `carrefour.md` | réduction éthérée | éthérolyse (*Aetherial Reduction*) | Addon#2161 ; GeneralAction#21 |
| `deblocage.md` | Ul'dah - Faubourg de Thal | Ul'dah - Faubourg de Thal (*Ul'dah - Steps of Thal*) | PlaceName#41 |
| `deblocage.md` | « Le maître des matérias » | « Le maître des matérias » (*Life, Materia and Everything*) | Quest#65808 (prérequis de Quest#65688) |
| `differences.md` | Livraisons d'expert | Prises de guerre (*Expert Delivery*) | Addon#4574 ; HowTo#90 |
| `differences.md` | Réduction éthérée | Éthérolyse (*Aetherial Reduction*) | Addon#2161 ; GeneralAction#21 ; HowTo#212 |
| `differences.md` | réduction éthérée | éthérolyse | Addon#2161 |
| `differences.md` | réduction éthérée / livraisons d'expert (resume) | éthérolyse / prises de guerre | Addon#2161 ; Addon#4574 |
| `differences.md` | réduction éthérée / livraisons d'expert (titre) | éthérolyse / prises de guerre | Addon#2161 ; Addon#4574 |
| `quoi-recycler.md` | Bacon Broth | Bouillon au lard | Item#9335 |
| `quoi-recycler.md` | Tinker's Calm | Potion de minutie | Item#10086 |
| `quoi-recycler.md` | sable fin | Sable fin (*Fine Sand*) | Item#5267 |

## restauration-ishgard {#restauration-ishgard}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `assignats-recompenses.md` | Azurée | Azurée (*The Firmament*) | PlaceName#3435 |
| `assignats-recompenses.md` | Castle in the Sky | Légende de la reconstruction | Achievement#2526 |
| `assignats-recompenses.md` | Diadème | Diadème (*The Diadem*) | PlaceName#1647 ; ContentFinderCondition#753 |
| `assignats-recompenses.md` | Pteranodon | Ptéranodon (*Pteranodon*) | Mount#216 |
| `assignats-recompenses.md` | assignat d'Azurée | assignat d'Azurée (*Skybuilders' Scrip*) | Item#28063 |
| `assignats-recompenses.md` | compte (accord) | comptent | — |
| `assignats-recompenses.md` | corne de karakul albinos | Cor karakul albinos (*Albino Karakul Horn*) | Item#28125 |
| `assignats-recompenses.md` | outils Skysteel | outils de Cielacier (*Skysteel tools*) | Completion#4020 ; ENpcResident#1032900 |
| `assignats-recompenses.md` | score « skyward » | points d'azur (*Skyward Score*) | Addon#13231 |
| `assignats-recompenses.md` | scène d'étiquette de bal | manuel de la série L'Étiquette éorzéenne (*Ballroom Etiquette*), volume non identifié `[?]` | Item#12040 et suivants (préfixe de série) |
| `carrefour.md` | Diadème | Diadème (*The Diadem*) | PlaceName#1647 ; ContentFinderCondition#753 |
| `carrefour.md` | Fêtes | festes (*Fêtes*) | Completion#4034 ; Addon#13212 |
| `conseils.md` | Diadème | Diadème (*The Diadem*) | PlaceName#1647 ; ContentFinderCondition#753 |
| `conseils.md` | outils Skysteel | outils de Cielacier (*Skysteel tools*) | Completion#4020 ; ENpcResident#1032900 |
| `deblocage.md` | Diadème | Diadème (*The Diadem*) | PlaceName#1647 ; ContentFinderCondition#753 |
| `deblocage.md` | Foundation (Ishgard) | Ishgard - L'Assise (*Foundation*) | PlaceName#2300 |
| `deblocage.md` | Foundation, à Ishgard (resume) | Ishgard - L'Assise (*Foundation*) | PlaceName#2300 |
| `deblocage.md` | Recruitment Notice | annonce de recrutement (*Recruitment Notice*) | EObjName#2010850 (donneur de Quest#69208) |
| `deblocage.md` | Recruitment Notice (resume) | annonce de recrutement (*Recruitment Notice*) | EObjName#2010850 (donneur de Quest#69208) |
| `diademe.md` | Azurée | Azurée (*The Firmament*) | PlaceName#3435 |
| `diademe.md` | outils Skysteel | outils de Cielacier (*Skysteel tools*) | Completion#4020 ; ENpcResident#1032900 |
| `fetes.md` | A Twist of Fête | Les poseurs à la feste | Fate#1712 |
| `fetes.md` | Azurée | Azurée (*The Firmament*) | PlaceName#3435 |
| `fetes.md` | Fêtes | festes (*Fêtes*) | Completion#4034 ; Addon#13212 |
| `fetes.md` | Fêtes (titre) | festes | Completion#4034 ; Addon#13212 |
| `fetes.md` | Les noms français des fêtes ne sont pas vérifiés `[?]`. | Les noms français des festes sont ceux des aléas du jeu (feuille `Fate`) `[O]`. | Fate#1712-1716 |
| `fetes.md` | Made of Softer Stuff | La fabrique à peluches | Fate#1713 |
| `fetes.md` | Presents of Mind | À chacun son cadeau | Fate#1716 |
| `fetes.md` | Shear-a-Yak | Y a qu'à tondre ! | Fate#1714 |
| `fetes.md` | Toy Hunter | La chasse au jouet | Fate#1715 |
| `fetes.md` | fêtes | festes | Completion#4034 |
| `fetes.md` | fêtes (resume) | festes | Completion#4034 |
| `fonctionnement.md` | Azurée | Azurée (*The Firmament*) | PlaceName#3435 |
| `fonctionnement.md` | Diadème | Diadème (*The Diadem*) | PlaceName#1647 ; ContentFinderCondition#753 |
| `fonctionnement.md` | points de « score skyward » | points d'azur (*Skyward Score*) | Addon#13231 |

## roulettes {#roulettes}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `bonus-de-role-en-demande.md` | insignes de compagnie | sceaux de compagnie (*Company Seals*) | Addon#831 ; Addon#4648 |
| `bonus-de-role-en-demande.md` | « en demande » | « en demande » (dans le jeu : Bonus de rôle recherché, *Adventurer in Need*) | Addon#10997-10999 |
| `lesquelles-faire-selon-niveau.md` | L'Hypogée de Tam-Tara | L'Hypogée de Tam-Tara (*The Tam-Tara Deepcroft*) | ContentFinderCondition#2 |
| `lesquelles-faire-selon-niveau.md` | insignes | sceaux de compagnie (*Company Seals*) | Addon#831 ; Addon#4648 |
| `liste-des-roulettes.md` | L'Hypogée de Tam-Tara | L'Hypogée de Tam-Tara (*The Tam-Tara Deepcroft*) | ContentFinderCondition#2 |
| `liste-des-roulettes.md` | Le Praetorium | Le Praetorium (*The Praetorium*) | ContentFinderCondition#16 |
| `liste-des-roulettes.md` | Porta Decumana | Porta Decumana (*The Porta Decumana*) | ContentFinderCondition#830 |
| `liste-des-roulettes.md` | la Tour de Cristal | la Tour de Cristal (*Crystal Tower*) | JournalGenre#18 |
| `liste-des-roulettes.md` | « gain de niveaux limité » | « Nv. restreint en “mission aléatoire : gain de niveaux” » (*Limited Leveling Roulette*) | Addon#13030 |
| `liste-des-roulettes.md` | « rejoindre en cours » | « Accepter les missions en cours » (*Join Party in Progress*) | Addon#2519 |
| `recompenses-quotidiennes.md` | Agrégats éruptifs et versatiles inactifs (*Agrégat éruptif inactif (*Cracked Novacluster*) / Prismaticluster*) [remplacement automatique imbriqué] | Agrégat éruptif inactif (*Cracked Novacluster*) et Agrégat versatile inactif (*Cracked Prismaticluster*) | Item#43944 ; Item#43942 |
| `recompenses-quotidiennes.md` | Challenge quotidien Front | Challenge quotidien : Front (*Daily Challenge: Frontline*) | ContentRoulette#7 |
| `recompenses-quotidiennes.md` | Cracked Novacluster | Agrégat éruptif inactif | Item#43944 |
| `recompenses-quotidiennes.md` | Insignes (en-tête de colonne) | Sceaux | Addon#831 ; Addon#4648 |
| `recompenses-quotidiennes.md` | insignes | sceaux | Addon#831 ; Addon#4648 |
| `recompenses-quotidiennes.md` | insignes (resume) | sceaux de compagnie | Addon#831 ; Addon#4648 |
| `recompenses-quotidiennes.md` | insignes de grande compagnie | sceaux de compagnie (*Company Seals*) | Addon#831 ; Addon#4648 |
| `recompenses-quotidiennes.md` | marques de loup | marques de loup (*Wolf Marks*) | Item#25 ; Addon#4726 |
| `reinitialisation.md` | Aventures imaginaires de Khloe | Aventures imaginaires de Khloe (*Wondrous Tails*) | Addon#5600 |
| `reinitialisation.md` | Carnet d'objectifs | Carnet d'objectifs (*Challenge Log*) | Addon#8150 ; MainCommand#60 |
| `reinitialisation.md` | Méga Cactpot | Méga Cactpot (*Jumbo Cactpot*) | Addon#9272 |

## servants {#servants}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `classes-et-equipement.md` | jetons de tâche | jetons de tâche (*Ventures*) | Item#21072 ; Addon#5755 |
| `classes-et-equipement.md` | vocateur | PNJ nommé « Servants » (*Retainer Vocate*) | ENpcResident#1000233 |
| `deblocage-et-nombre.md` | vocateur de servants | PNJ nommé « Servants » (*Retainer Vocate*) | ENpcResident#1000233, 1001963, 1003275 |
| `deblocage-et-nombre.md` | « Chevalier servant » (*An Ill-conceived Venture*), version Gridania, Limsa Lominsa ou Ul'dah | « Chevalier servant (Gridania) », « Chevalier servant (Limsa Lominsa) », « Chevalier servant (Ul'dah) » (*An Ill-conceived Venture*) | Quest#66968 ; Quest#66969 ; Quest#66970 |
| `deblocage-et-nombre.md` | « aventurier dans l'embarras » | aventurier dans l'embarras (*Troubled Adventurer*) | ENpcResident#1008950, 1005412, 1008798 (donneurs) |
| `stockage-et-ventes.md` | l'hôtel des ventes (*Market Board*) | le tableau des ventes (*Market Board*) | EObjName#2000073 ; Completion#1212 [« Hôtel des ventes » est le lieu, PlaceName#730 *Auction House*] |
| `stockage-et-ventes.md` | sonnette | sonnette (*Summoning Bell*) | EObjName#2000072 |
| `taches.md` | « Chevalier servant » | « Chevalier servant (Gridania / Limsa Lominsa / Ul'dah) » (*An Ill-conceived Venture*) | Quest#66968-66970 |
| `taches.md` | « Voir le rapport » | « Voir le rapport de la tâche terminée » (*View venture report*) | Addon#2385 |

## teintures {#teintures}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `deblocage-et-appliquer.md` | Actions et traits | Actions et traits (*Actions & Traits*) | MainCommand#3 |
| `deblocage-et-appliquer.md` | Vesper Bay | Baie des Vêpres | PlaceName |
| `deblocage-et-appliquer.md` | Thanalan occidental | Thanalan occidental (*Western Thanalan*) | PlaceName#42 |
| `deblocage-et-appliquer.md` | Vesper Bay (resume) | Baie des Vêpres (*Vesper Bay*) | PlaceName#274 |
| `deblocage-et-appliquer.md` | jus d'orange | Jus d'orange (*Orange Juice*) | Item#4745 |
| `types-et-prix.md` | Azurée (*Firmament*) | Azurée (*The Firmament*) | PlaceName#3435 |
| `types-et-prix.md` | Blanc pur | Blanc immaculé (*Pure White*) | Stain#101 |
| `types-et-prix.md` | Calamity Salvagers | consigneurs (*Calamity Salvagers*) | ENpcResident#1006004-1006006 |
| `types-et-prix.md` | Exploration cosmique | Exploration cosmique (*Cosmic Exploration*) | Addon#3849 |
| `types-et-prix.md` | Firmament | Azurée | PlaceName#3435 |
| `types-et-prix.md` | Horrendous Hoarder | Marchandréa | ENpcResident#1043463 |
| `types-et-prix.md` | Noms français des PNJ et monnaies : non vérifiés | Noms français des PNJ, des monnaies et des teintures lus dans les données du jeu | ENpcResident, Item, Stain |
| `types-et-prix.md` | Teinture additionnelle n°1 (*Wide Spectrum #1*) | Teinture additionnelle n°1 (*Wide Spectrum #1 Dye*) | Item#52255 |
| `types-et-prix.md` | Teinture additionnelle n°2 | Teinture additionnelle n°2 (*Wide Spectrum #2 Dye*) | Item#52256 |
| `types-et-prix.md` | Teinture standard (*Standard Spectrum*) | Teinture standard (*Standard Spectrum Dye*) | Item#52254 |
| `types-et-prix.md` | assignats insulaires azur | assignats insulaires azur (*Seafarer's Cowries*) | Item#37549 |
| `types-et-prix.md` | bons de Bâtisseur | assignats d'Azurée (*Skybuilders' Scrips*) [monnaie d'Enie d'après restauration-ishgard/assignats-recompenses.md] | Item#28063 ; Addon#5758 |
| `types-et-prix.md` | cosmocrédits | crédits cosmiques | Item#45690 |
| `types-et-prix.md` | cosmocrédits | crédits cosmiques (*Cosmocredits*) | Item#45690 |
| `types-et-prix.md` | loteries cosmiques | Roue de la fortune cosmique (*Cosmic Fortune*) | PlaceName#2568 ; Addon#16915 |
| `types-et-prix.md` | noir profond | Noir de jais (*Jet Black*) | Stain#102 |
| `types-et-prix.md` | sanctuaire insulaire | Félicité insulaire (*Island Sanctuary*) | ContentType#36 ; PlaceName#2566 |

## zones-exploration {#zones-exploration}

| Note | Avant | Après | Feuille du jeu |
|---|---|---|---|
| `carrefour.md` | Eurêka | Eurêka (*Eureka*) | ContentType#26 ; Addon#2305 |
| `carrefour.md` | Front sud de Bozja | Front sud de Bozja (*The Bozjan Southern Front*) | ContentFinderCondition#735 |
| `carrefour.md` | Hauts plateaux de Zadnor | Hauts plateaux de Zadnor (*Zadnor*) | ContentFinderCondition#778 |
| `carrefour.md` | opération de terrain (*field operation*) | mission d'exploration (*Field Operation*) | Addon#2307 |
| `carrefour.md` | « opérations de terrain » (resume) | « missions d'exploration » | Addon#2307 |
| `carrefour.md` | Île de Lunule | Île de Lunule (*Occult Crescent*) | ContentType#38 |
| `choisir.md` | Eurêka | Eurêka (*Eureka*) | ContentType#26 |
| `choisir.md` | opération de terrain | mission d'exploration (*Field Operation*) | Addon#2307 |
| `choisir.md` | Île de Lunule | Île de Lunule (*Occult Crescent*) | ContentType#38 |
| `comparatif.md` | Eurêka | Eurêka (*Eureka*) | ContentType#26 |
| `comparatif.md` | opérations de terrain | missions d'exploration (*Field Operations*) | Addon#2307 |
| `comparatif.md` | raid d'Ivalice | raids de Retour à Ivalice (*Return to Ivalice*) | JournalGenre#24 |
| `comparatif.md` | recherche d'équipe (Party Finder) | recherche d'équipe (*Party Finder*) | Addon#2201 |
| `comparatif.md` | Île de Lunule | Île de Lunule (*Occult Crescent*) | ContentType#38 |

## Noms introuvables dans les feuilles {#introuvables}

Laissés tels quels dans les notes, avec `[?]` quand la note les présentait comme un nom du jeu.

| Note | Nom | Recherche faite |
|---|---|---|
| `chasse/deblocage.md` | intitulé du filtre « chasse » de la fenêtre Recommandations | Addon/MainCommand « Recommendations » trouvé (Recommandations), mais pas l'intitulé du filtre : mention `[?]` conservée |
| `defis/lancer-en-recherche-equipe.md` | nom de la catégorie des défis dans la Recherche d'équipe | Addon#8608 / ContentType#4 « Trials » = « Défis », sans preuve que ce soit le libellé de la catégorie de la Recherche d'équipe : mention `[?]` conservée |
| `bozja/rang-et-faits-d-armes.md` | commandant de la Résistance (PNJ de promotion de rang) | ENpcResident « Resistance commander » = deux lignes (officier mhigois #1026958, officier d'état-major #1033961) : impossible de trancher, glose laissée telle quelle |
| `exploration-cosmique/missions.md` | exotablet | lookup « exotablet », « tablet », Addon « exo » : aucune ligne dans les feuilles |
| `ile-de-lunule/carrefour.md` | Triangle des Ombres (Shades' Triangle) | lookup « Shades' Triangle », -f « Triangle des Ombres » : aucune ligne ; glose française non confirmée |
| `ile-de-lunule/recompenses.md` | Phantom Armor | lookup « Phantom Armor » : aucune ligne (les pièces lues s'appellent « … de naufragé du croissant », *Arcanaut's*, Item#47758 ; lien non établi) |
| `ile-de-lunule/recompenses.md` | Occult Accessories | lookup Item « Occult » : aucun nom de catégorie correspondant |
| `jardinage/arrosage-et-delais.md` | Tend Crop (« Soigner ») | lookup « Tend Crop », « Tend », Addon 6410-6424 (jardinage) : libellé absent des feuilles ; glose « Soigner » non confirmée |
| `mascottes/par-mode-d-obtention.md` | Creuset | lookup -f "Creuset" (aucun contenu JcJ ou zone de ce nom), "Crystalline Conflict" (FR identique), "The Feast" (FR identique) |
| `montures/artisanat-recolte-assignats.md` | Mech Pilot Reward | lookup "Mech Pilot" : seule une phrase d interface (Addon#16981), pas de nom |
| `montures/donjons-et-donjons-sans-fond.md` | sac de la Lumière originelle | lookup -f "Sac de la Lumière", -f "Lumière originelle", Item "Sack", Item "First Light" : aucun sac du Sanctuaire des pèlerins dans Item |
| `montures/donjons-et-donjons-sans-fond.md` | Silver Sack (Pilgrim's Traverse) | Item "Sack" : seuls les sacs -trimmed, -haloed, -tinged existent |
| `restauration-ishgard/assignats-recompenses.md` | scène d'étiquette de bal (Ballroom Etiquette - ?) | Item « Ballroom Etiquette » : plusieurs dizaines de volumes « L'Étiquette éorzéenne : … » ; la note ne dit pas lequel coûte 1 800 assignats |
| `restauration-ishgard/carrefour.md` | Skyrise Celebration | toutes les feuilles (« Skyrise » : seulement Orchestrion#463 et Item#33303/33905) ; nom de page du wiki, pas de nom français lu |
| `restauration-ishgard/fetes.md` | Skyrise Celebration | toutes les feuilles ; nom de page du wiki, pas de nom français lu |
| `servants/taches.md` | Tâche ciblée (type de tâche de servant, glose française sans anglais dans la note) | Addon (« venture », « exploration », « exploration rapide », « tâche ciblée ») : aucun libellé trouvé ; feuille RetainerTaskRandom / RetainerTask non téléchargée |
| `servants/taches.md` | Exploration (type de tâche de servant, glose française sans anglais dans la note) | Addon (« venture », « exploration », « exploration rapide », « tâche ciblée ») : aucun libellé trouvé ; feuille RetainerTaskRandom / RetainerTask non téléchargée |
| `servants/taches.md` | Exploration rapide (type de tâche de servant, glose française sans anglais dans la note) | Addon (« venture », « exploration », « exploration rapide », « tâche ciblée ») : aucun libellé trouvé ; feuille RetainerTaskRandom / RetainerTask non téléchargée |
| `teintures/deblocage-et-appliquer.md` | marchand-réparateur (Merchant & Mender) | ENpcResident « merchant & mender » : homonymes « quincaillier », « quincaillière », « bazardeur » ; la feuille ne dit pas lequel est à la Baie des Vêpres ; glose de la note gardée avec [?] |
| `teintures/types-et-prix.md` | Teintures tous usages (General-purpose … Dye) | Item « General-purpose » : les noms français n'ont pas de mot pour « general-purpose » (ex. Item#13115 « Teinture noir de jais » contre Item#8733 « Teinture noir de jais extra ») ; glose gardée |
