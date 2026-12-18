# FFXIV — Dossier de recherche et guide de reprise détaillé (source pour base de connaissances)

## 0. Métadonnées du document

| Champ | Valeur |
|---|---|
| Objet | Reprise de Final Fantasy XIV Online par un joueur revenant après une longue pause, en cours d'épopée Endwalker |
| Date de rédaction | 2026-12-06 |
| État du jeu décrit | Patch 7.58 (NA/EU : 2026-11-10), extension Dawntrail, niveau max 100 |
| Prochaine échéance | Extension Evercold (8.0) : 2027-02-23, accès anticipé 2027-02-19 |
| Langue | Français ; noms d'actions en français officiel + anglais ; noms de quêtes, donjons et PNJ en anglais (forme utilisée par les bases de données) |
| Profil du joueur | Jobs : Paladin (tank), Astromancien (soigneur), Machiniste (DPS physique à distance). Épopée Shadowbringers terminée, contenus annexes non faits. Pas de logement. Niveau des jobs supposé 80 à 90 |
| Destinataire | Une IA chargée de générer une base de connaissances |

### 0.1 Convention de fiabilité (à conserver dans la base)

Chaque fait porte une étiquette de provenance. Une IA qui réutilise ce document doit propager ces étiquettes.

| Étiquette | Signification | Traitement conseillé |
|---|---|---|
| `[O]` | Source officielle Square Enix lue pendant ce travail (Guide des jobs FR, Lodestone, notes de patch) | Fiable à la date indiquée |
| `[R]` | Rapport de recherche approfondie du 2026-12-05/06, fondé sur des sources tierces (The Balance, Icy Veins, Console Games Wiki, Gamer Escape, presse) | Fiable, à redater si le patch change |
| `[V]` | Vérification complémentaire du 2026-12-06 par recherche web ciblée | Fiable |
| `[M]` | Connaissance générale du modèle rédacteur, non revérifiée pendant ce travail | À vérifier avant d'en faire un fait de la base |
| `[?]` | Incertain, sources divergentes ou absentes | Ne pas présenter comme un fait |

### 0.2 Consignes d'ingestion suggérées

- Découper par titre de niveau 2 et 3 : chaque sous-section est autonome et porte son contexte.
- Indexer les tableaux d'actions par triplet (job, nom FR, nom EN) : les joueurs francophones cherchent avec l'un ou l'autre.
- Attacher à chaque fragment la date `2026-12-06` et le patch `7.58` ; marquer comme périmable tout fragment de la section 2.2 (Evercold) après le 2027-02-19.
- Les sections 3 (jobs) et 5 (mémoquartz, équipement) sont celles que la 8.0 rendra obsolètes en premier.

---

## 1. Processus de recherche

<a id="11"></a>
### 1.1 Demande initiale (2026-12-05)

Le joueur a demandé un document qui lui permette de : (a) maîtriser de nouveau Paladin, Astromancien et Machiniste ; (b) rattraper ce qu'il a pu manquer dans les extensions précédentes, logement compris ; (c) comprendre le fonctionnement des donjons d'Endwalker ; (d) débloquer tout ce qui est utile dans Endwalker. Il a signalé ne plus savoir comment fonctionnent les systèmes hors épopée qui donnent de l'expérience et des objets, et ne pas avoir poussé Shadowbringers au-delà de la fin de l'histoire.

### 1.2 Cadrage décidé avant la recherche

1. **Fraîcheur avant tout.** Les trois jobs ont été refondus plusieurs fois depuis Shadowbringers. Consigne donnée : identifier d'abord le patch en cours, dater chaque information, signaler ce qui a changé depuis la 5.x.
2. **Hiérarchie des sources imposée :** The Balance (guides de jobs communautaires de référence), Icy Veins, Guide des jobs officiel et Lodestone, notes de patch officielles, Console Games Wiki, Gamer Escape.
3. **Pas de complaisance.** Consigne de relever les idées reçues du joueur de retour.
4. **Pas de spoiler d'histoire** pour Endwalker : noms révélateurs signalés.
5. **Huit volets** demandés : jobs ; systèmes hors épopée ; rattrapage Shadowbringers ; rattrapage ARR/HW/SB ; logement ; donjons et défis d'Endwalker ; déblocages d'Endwalker ; feuille de route.

### 1.3 Déroulé

| Étape | Date | Ce qui a été fait | Produit |
|---|---|---|---|
| 1 | 2026-12-05 | Rédaction du brief de recherche (8 volets, consignes de fraîcheur et de sources) et lancement d'une recherche approfondie automatisée | Tâche de recherche |
| 2 | 2026-12-05 → 06 | Exécution de la recherche par un agent dédié : consultation de sources web, synthèse | Rapport « Guide de reprise pour Endwalker (patch 7.58) », plus de 60 sources listées |
| 3 | 2026-12-06 | Relecture critique du rapport : repérage des points marqués « à vérifier » | Liste de 7 lacunes |
| 4 | 2026-12-06 | Vérifications ciblées : lecture des trois pages du Guide des jobs officiel français ; trois recherches web (quêtes de rôle Endwalker, déblocage de Myths of the Realm, emplacement de Stone, Sky, Sea) | Corrections de la section 1.5 |
| 5 | 2026-12-06 | Rédaction de deux livrables : une page web illustrée (guide ergonomique) et le présent dossier | Livrables |

**Limite de traçabilité.** Le détail des requêtes exécutées par l'agent de recherche à l'étape 2 (nombre, formulation, pages écartées) n'est pas disponible : seuls le rapport final et sa liste de sources ont été transmis. Les étapes 1, 3, 4 et 5 sont décrites de première main.

### 1.4 Ce que la recherche a établi contre les hypothèses de départ

| Hypothèse du joueur | Constat | Étiquette |
|---|---|---|
| « Je ne suis pas sûr d'avoir tout débloqué dans Shadowbringers, je n'ai fait que l'histoire » | L'épopée post-Shadowbringers (5.1 à 5.55) est obligatoire pour commencer Endwalker : elle est donc faite. Les manques portent sur les contenus annexes (raids, quêtes de rôle, Bozja, etc.) | `[R]` |
| « Je ne maîtrise plus mes personnages » (sous-entendu : il suffit de se rappeler) | Les rotations 5.x n'existent plus. Il faut réapprendre, pas se souvenir | `[R]` `[O]` |
| Un guide de job trouvé en ligne fera l'affaire | Seuls les guides datés 7.x sont valables. Marqueurs de péremption : Redraw/sceaux/Astrodyne (AST, avant 7.0) ; Lame étripante en combo (PLD, avant 6.3) | `[R]` |
| Avoir une maison est un objectif immédiat | Une maison passe par une loterie et coûte de 3 à 50 millions de gils ; l'appartement (500 000 gils) est la seule option immédiate | `[R]` |

### 1.5 Corrections apportées au rapport par les vérifications du 2026-12-06

| Sujet | Rapport initial | Après vérification | Source |
|---|---|---|---|
| Nom FR de *Expiacion* (PLD 86) | Laissé « Expiacion » | **Expiation** | `[O]` Guide des jobs FR |
| Nom FR de *Intervene* (PLD 66) | « à vérifier » | **Irruption brutale** (à ne pas confondre avec **Intervention** = *Intervention*, niv. 62) | `[O]` |
| Noms FR PLD divers | Anglais ou supposés | Schiltron sacré (*Holy Sheltron*), Couverture (*Cover*), Invincible (*Hallowed Ground*), Voile divin (*Divine Veil*), Passe d'armes (*Passage of Arms*), Clémence (*Clemency*), Cercle du destin (*Circle of Scorn*), Forteresse (*Bulwark*), Portée de bras (*Arm's Length*), Dérobade (*Shirk*) | `[O]` |
| PLD niveau 88 | « Amélioration défensive, à vérifier » | Trait **Voile divin amélioré** | `[O]` |
| AST niveaux 82 à 88 | « à vérifier » | 82 Malfaisance en chute + Extra Gravité ; 85 trait Magie curative améliorée ; 86 Exaltation ; 88 trait Rencontre céleste améliorée | `[O]` |
| Nom FR de *Wildfire* (MCH) | « Flammes ? à vérifier » | **Flambée** (niv. 45, 120 s) ; *Detonator* = Détonateur | `[O]` |
| Nom FR de *Blazing Shot* | « Tir-ardent » | **Tir ardent** (niv. 68) | `[O]` |
| Nom FR de *Chain Saw* | « Tronçonneuse » | **Tronçonneuses rotatives** (niv. 90, 60 s) | `[O]` |
| Noms FR MCH divers | Anglais | Brise-arme (*Dismantle*), Lance-flammes (*Flamethrower*), Collisionneur royal (*Crowned Collider*), Rafale de métal (*Full Metal Field*), Écorche-tête (*Head Graze*) | `[O]` |
| Quêtes de rôle EW : soigneur | « Principalement dans les Lochs » | Départ : *Far from Free*, Ala Mhigan Delegate, Radz-at-Han X:7.5 Y:9.6 | `[V]` |
| Quêtes de rôle EW : DPS physique à distance | « PNJ à vérifier » | Doman Delegate, Radz-at-Han X:7.6 Y:9.4 ; chaîne menée avec Yugiri (Doma) | `[V]` |
| Quêtes de rôle EW : tank | Radz-at-Han sans PNJ | Gridanian Delegate, Radz-at-Han X:7.6 Y:9.7 | `[V]` |
| Myths of the Realm | « PNJ à vérifier » | *A Mission in Mor Dhona*, Fresh-faced Student, Old Sharlayan X:9.1 Y:11.5 ; prérequis épopée *A Brother's Grief* (6.1) ; Aglaia IL 565 | `[O]` `[V]` |
| Stone, Sky, Sea | « Emplacement à vérifier » | Déblocage : *A Striking Opportunity*, Boisterous Bruiser, Idyllshire X:7.3 Y:6.0. Niveau 80 : Kholusia X:23.8 Y:37.8 (The Lawns). Niveau 90 : Sharp-eyed Radiant, Palaka's Stand, Thavnair, après la quête *Endwalker* | `[V]` |

### 1.6 Points restés non vérifiés

| Point | État |
|---|---|
| Nom exact de la première quête de rôle DPS physique à distance d'Endwalker | `[?]` non relevé ; probablement *Laid to Rest* `[M]` |
| Coordonnées de *Delve into Myth* (Eureka Orthos) à Mor Dhona | `[?]` deux valeurs selon les sources : X:34.8 Y:19.2 ou X:21.8 Y:8.1 |
| Bonus d'XP Mentor / joueur de retour jusqu'au niveau 90 | `[?]` 20 % ou 50 % selon deux pages de Console Games Wiki |
| Quête *A Self-improving Man* citée par le rapport pour la commode à glamours | `[?]` attribution douteuse ; la commode et les plaques sont accessibles dans les auberges `[M]` |
| Conditions exactes du vol dans les zones ARR | `[?]` lié à l'avancée de l'épopée ARR ; détail non vérifié |
| Prix du logement | `[R]` Console Games Wiki, pas de page officielle lue |
| Sort des mémoquartz de poétique restants après la 8.0 | `[?]` non annoncé |
| Niveaux de certaines actions de rôle affichés par le Guide officiel pour le Machiniste (ordre inhabituel dans l'extraction) | `[?]` extraction automatique : revérifier en jeu |

---

## 2. État du jeu

### 2.1 Patch en cours

| Élément | Valeur | Étiquette |
|---|---|---|
| Patch actuel | 7.58, déployé le 2026-11-10 en Amérique du Nord et en Europe ; Chine le 2026-12-01 | `[R]` Lodestone, Console Games Wiki |
| Extension | Dawntrail (7.0, juillet 2024), niveau max 100 | `[R]` |
| Dernier patch majeur | 7.5 « Trail to the Heavens », 2026-04-28 ; puis 7.51, 7.55, 7.56, 7.57, 7.58 | `[R]` |
| Nouveauté 7.58 | Matchmaking à l'échelle de la région (NA, EU) ; recherche d'équipe à l'échelle de la région ; la visite de monde suffit pour changer de centre de données logique | `[R]` notes 7.58 |
| Jobs en 7.58 | Aucun ajustement | `[R]` lecture des notes par senseos.gg |
| Dernières retouches de jobs | 7.4 : hausse de puissance des DPS physiques à distance ; Inconscient collectif passe de 5 à 10 s de réduction. 7.5 : retouches de puissance sans changement de rotation. Paladin : aucun changement JcE depuis 7.2 | `[R]` |
| Guides de référence et leur patch | The Balance : Paladin 7.4 (2025-12-17), Astromancien 7.3, Machiniste 7.2. Icy Veins : 7.55 | `[R]` |

<a id="22-evercold-80--annonce-pas-en-jeu"></a>
### 2.2 Evercold (8.0) — annoncé, pas en jeu

| Élément | Valeur | Étiquette |
|---|---|---|
| Sortie | 2027-02-23 ; accès anticipé 2027-02-19 ; d'abord annoncée pour janvier 2027 | `[R]` Lodestone via Gematsu |
| Niveau max | 110 | `[R]` |
| Jobs | Deux modes par job existant : **Reborn** (fondé sur le système actuel) et **Evolved** (rotations simplifiées, moins centrées sur la fenêtre de 2 minutes) | `[R]` Fan Festival 2026, rpgsite, PCGamesN |
| Nouveaux jobs | Bastion (tank) et Zephyr (DPS physique à distance), en mode Evolved uniquement | `[R]` |
| Mémoquartz | Les mémoquartz plafonnés sont remplacés par le système Adventurer Activity (points d'activité hebdomadaires). Les mémoquartz de poétique sont supprimés. Une monnaie générique de mémoquartz allagois subsiste | `[R]` Q&R officielle du Fan Festival de Tokyo, Console Games Wiki, Icy Veins |
| Logement | Deux mises à jour majeures annoncées pour la série 8.x, sans détail | `[R]` |

**Conséquences pratiques.**
1. Dépenser les mémoquartz de poétique avant la maintenance de la 8.0.
2. Ne pas acheter d'équipement de niveau 100 avec des gils.
3. Le mode Reborn reprend le système actuel : l'apprentissage d'aujourd'hui reste valable.
4. Tout ce tableau peut changer d'ici la sortie.

---

## 3. Les trois jobs

### 3.0 Notions communes

| Notion | Définition | Étiquette |
|---|---|---|
| GCD (temps de recharge global) | 2,5 s de base, partagé par les techniques d'arme et les sorts. Règle : ne jamais le laisser inactif | `[R]` The Balance |
| oGCD (aptitude hors GCD) | Action instantanée à recharge propre, placée entre deux GCD (« weaving »). Deux au maximum entre deux GCD de 2,5 s ; une seule entre deux GCD de 1,5 s | `[R]` |
| Fenêtre de 2 minutes | Les buffs de groupe et personnels majeurs sont à 60 ou 120 s de recharge ; le groupe les synchronise | `[R]` |
| Combo | Suite de techniques d'arme à enchaîner dans l'ordre ; rompre le combo perd le bonus | `[M]` |
| Posture de tank | Volonté de fer (*Iron Will*) pour le Paladin : multiplie l'inimitié | `[O]` `[M]` |
| Réduction des statistiques (6.0) | Les valeurs de PV et de dégâts ont été divisées ; la ceinture n'existe plus comme emplacement | `[R]` |
| Actions de rôle | Fixes par job, sans sélection | `[R]` |
| Quêtes de job | S'arrêtent au niveau 80. Dernières : PLD *Worth Fighting For* (Ul'dah), AST *Love, Astrologically* (Ishgard), MCH *Machinists for the Morrow* (Ishgard). Ni Endwalker ni Dawntrail n'ont de quêtes de job, seulement des quêtes de rôle | `[R]` |
| Les quêtes de job 50 à 70 débloquent encore des actions | Vérifier le journal | `[R]` |

**Outils d'entraînement.**

| Outil | Déblocage / lieu | Usage | Étiquette |
|---|---|---|---|
| Mannequins d'entraînement (*Striking Dummy*) | Cités, abords des camps, logements | Répéter une ouverture sans limite de temps | `[R]` |
| Hall of the Novice | Niveau 15 | Bases du rôle, équipement et anneau d'XP de départ | `[R]` |
| Stone, Sky, Sea | Quête *A Striking Opportunity*, Boisterous Bruiser, Idyllshire X:7.3 Y:6.0. Un site par extension, dans la zone voisine de la cité secondaire. Niveau 80 : Soft-faced Bloke, Kholusia X:23.8 Y:37.8. Niveau 90 : Sharp-eyed Radiant, Palaka's Stand, Thavnair (après la quête *Endwalker*). Niveau 100 : The Spire of Trial, Heritage Found X:16.6 Y:8.8 | Détruire un mannequin en 3 minutes. Mesure imparfaite : ne juge ni les mécaniques ni les soins | `[V]` Console Games Wiki, Dot Esports, Pro Game Guides |

---

### 3.1 Paladin (tank)

**Guides de référence :** The Balance, « Paladin Basic Guide » et « Openers », patch 7.4 ; Icy Veins 7.55. `[R]`

#### 3.1.1 Principe

Rotation au GCD lent avec une rafale toutes les 60 s. Deux buffs structurent tout : **Combat acharné** (*Fight or Flight*, 60 s) augmente tous les dégâts, physiques et magiques ; **Requiescat** (60 s ; **Imperator** au niveau 96) ouvre Confiteor et les Lames. Mitigation de groupe parmi les plus fortes du jeu. `[R]`

#### 3.1.2 Jauge

Jauge de serment (*Oath Gauge*) : remplie par les auto-attaques sous Volonté de fer. Coût 50 : Schiltron sacré, Intervention, Couverture. `[R]` `[O]`

#### 3.1.3 Table des actions (Guide des jobs officiel FR, consulté le 2026-12-06)

Noms français, niveaux et recharges : `[O]`. Correspondance anglaise : `[M]` sauf mention du rapport.

| Niv. | Nom FR | Nom EN | Type | Recharge |
|---|---|---|---|---|
| 1 | Lame rapide | Fast Blade | Technique d'arme | 2,5 s |
| 2 | Combat acharné | Fight or Flight | Aptitude | 60 s |
| 4 | Lame déchaînée | Riot Blade | Technique d'arme | 2,5 s |
| 6 | Éclipse totale | Total Eclipse | Technique d'arme | 2,5 s |
| 10 | Coup de bouclier | Shield Bash | Technique d'arme | 2,5 s |
| 10 | Volonté de fer | Iron Will | Aptitude | 2 s |
| 15 | Lancer de bouclier | Shield Lob | Technique d'arme | 2,5 s |
| 26 | Rage de Halone | Rage of Halone | Technique d'arme | 2,5 s |
| 30 | Esprits intérieurs | Spirits Within | Aptitude | 30 s |
| 35 | Schiltron | Sheltron | Aptitude | 5 s |
| 38 | Sentinelle | Sentinel | Aptitude | 120 s |
| 40 | Évidence | Prominence | Technique d'arme | 2,5 s |
| 45 | Couverture | Cover | Aptitude | 120 s |
| 50 | Cercle du destin | Circle of Scorn | Aptitude | 30 s |
| 50 | Invincible | Hallowed Ground | Aptitude | 420 s |
| 52 | Forteresse | Bulwark | Aptitude | 90 s |
| 54 | Lame étripante | Goring Blade | Technique d'arme | 2,5 s |
| 56 | Voile divin | Divine Veil | Aptitude | 90 s |
| 58 | Clémence | Clemency | Sort | 2,5 s |
| 60 | Autorité royale | Royal Authority | Technique d'arme | 2,5 s |
| 62 | Intervention | Intervention | Aptitude | 10 s |
| 64 | Esprit saint | Holy Spirit | Sort | 2,5 s |
| 66 | Irruption brutale | Intervene | Aptitude | 30 s |
| 68 | Requiescat | Requiescat | Aptitude | 60 s |
| 70 | Passe d'armes | Passage of Arms | Aptitude | 120 s |
| 72 | Cercle sacré | Holy Circle | Sort | 2,5 s |
| 76 | Absolution | Atonement | Technique d'arme | 2,5 s |
| 76 | Oraison | Supplication | Technique d'arme | 2,5 s |
| 76 | Sépulcre | Sepulchre | Technique d'arme | 2,5 s |
| 80 | Confiteor | Confiteor | Sort | 2,5 s |
| 82 | Schiltron sacré | Holy Sheltron | Aptitude | 5 s |
| 86 | Expiation | Expiacion | Aptitude | 30 s |
| 90 | Lame de foi | Blade of Faith | Sort | 2,5 s |
| 90 | Lame de vérité | Blade of Truth | Sort | 2,5 s |
| 90 | Lame de vaillance | Blade of Valor | Sort | 2,5 s |
| 92 | Garde extrême | Guardian | Aptitude | 120 s |
| 96 | Imperator | Imperator | Aptitude | 60 s |
| 100 | Lame d'honneur | Blade of Honor | Aptitude | 1 s |

**Actions de rôle (tank)** `[O]` : Rempart (*Rampart*, 8, 90 s) ; Coup bas (*Low Blow*, 12, 25 s) ; Provocation (*Provoke*, 15, 30 s) ; Interjection (*Interject*, 18, 30 s) ; Rétorsion (*Reprisal*, 22, 60 s) ; Portée de bras (*Arm's Length*, 32, 120 s) ; Dérobade (*Shirk*, 48, 120 s).

**Traits de 80 à 100** `[O]` : 80 Requiescat amélioré ; 82 Maîtrise de Schiltron, Intervention améliorée ; 84 Maîtrise de la magie divine II, Actions améliorées ; 86 Maîtrise d'Esprits intérieurs ; 88 Voile divin amélioré ; 92 Maîtrise de Sentinelle ; 94 Actions améliorées II, Rempart amélioré (rôle) ; 96 Maîtrise de Requiescat ; 98 Rétorsion améliorée (rôle) ; 100 Lame de vaillance améliorée.

#### 3.1.4 Ce qui a changé depuis Shadowbringers

| Époque | Fonctionnement | Étiquette |
|---|---|---|
| 5.x | Alternance du combo Rage de Halone / Autorité royale et du combo Lame étripante (dégâts sur la durée) ; série d'Esprit saint incantés sous Requiescat | `[R]` |
| 6.3 | Lame étripante n'est plus un combo de DoT : coup unique débloqué par Combat acharné. Requiescat est instantané et prépare Confiteor. Combat acharné augmente tous les dégâts | `[R]` |
| 7.0 | Autorité royale déclenche la chaîne Absolution → Oraison → Sépulcre et l'effet Puissance divine (*Divine Might*) : un Esprit saint ou un Cercle sacré instantané. Garde extrême remplace Sentinelle (92). Imperator remplace Requiescat (96). Lame d'honneur (100) | `[R]` `[O]` |

#### 3.1.5 Rotation mono-cible

**Remplissage (hors rafale).** Lame rapide → Lame déchaînée → Autorité royale ; puis Absolution → Oraison → Sépulcre, et Esprit saint sous Puissance divine. Règle : dépenser tous les effets obtenus avant la prochaine Autorité royale. `[R]`

**Rafale (toutes les 60 s).** Combat acharné dès qu'il est disponible → Requiescat (Imperator à 96+) → Lame étripante → Confiteor → Lame de foi → Lame de vérité → Lame de vaillance, complétés par les meilleurs GCD de remplissage (Sépulcre en priorité). Placer Cercle du destin, Expiation et deux charges d'Irruption brutale sous Combat acharné. `[R]`

**Ouverture.** Commencer à incanter Esprit saint environ 1,75 s avant le pull (Icy Veins), puis entrer dans la rafale. L'ouverture standard de The Balance est écrite pour le niveau 100. `[R]`

**Adaptation par niveau.**

| Niveau | Différences | Étiquette |
|---|---|---|
| 80 | Confiteor seul après Requiescat, pas de Lames ; Esprits intérieurs au lieu d'Expiation ; Schiltron au lieu de Schiltron sacré | `[R]` `[O]` |
| 82 | Schiltron sacré | `[O]` |
| 86 | Expiation | `[O]` |
| 90 | Les trois Lames s'enchaînent après Confiteor | `[O]` |
| 96 | Imperator remplace Requiescat | `[O]` |
| 100 | Lame d'honneur après Lame de vaillance | `[O]` `[M]` |

#### 3.1.6 Multi-cibles

- Niveau 93 et moins : Éclipse totale → Évidence dès 2 cibles ; Cercle sacré à la place d'Esprit saint dès 2 cibles ; Lame étripante rentable jusqu'à 3 cibles. `[R]` The Balance, Openers 7.4
- Niveau 94 et plus : Évidence à partir de 3 cibles. `[R]`

#### 3.1.7 Mitigation

| Outil | Recharge | Usage | Étiquette |
|---|---|---|---|
| Rempart | 90 s | Gros pull ou tankbuster | `[O]` `[R]` |
| Sentinelle / Garde extrême (92) | 120 s | Idem ; alterner avec Rempart, ne pas tout empiler | `[O]` `[R]` |
| Schiltron sacré | 5 s, 50 de jauge | À chaque pack | `[R]` |
| Forteresse | 90 s | Mitigation personnelle supplémentaire | `[O]` `[M]` |
| Invincible | 420 s | Invulnérabilité : rattrape un pull raté ou un tankbuster | `[O]` `[R]` |
| Voile divin | 90 s | Bouclier de groupe : dégâts de zone | `[O]` `[R]` |
| Passe d'armes | 120 s | −15 % de dégâts pour le groupe placé derrière ; l'activer brièvement avant un gros dégât de groupe | `[R]` The Balance |
| Rétorsion | 60 s | Réduit les dégâts infligés par les ennemis proches | `[O]` `[R]` |
| Intervention / Couverture | 10 s / 120 s | Protéger un allié, notamment l'autre tank | `[O]` `[R]` |
| Clémence | GCD | Soin d'urgence : forte perte de dégâts | `[R]` |

#### 3.1.8 Rôle en donjon et en raid

- Activer Volonté de fer avant le premier pull. `[R]`
- Premier pull : un seul pack pour jauger le soigneur ; ensuite deux packs, d'un mur à l'autre, s'il suit. `[R]`
- Orienter les monstres dos au groupe, cônes vers le mur. `[R]`
- Provocation reprend l'inimitié. En raid à deux tanks : échange par Provocation du second tank, puis Dérobade du premier. `[R]`
- Interjection interrompt une incantation ; Coup bas étourdit ; Portée de bras annule les projections. `[R]`

#### 3.1.9 Statistiques

Critique > Coup direct > Détermination ; éviter la Vivacité. `[R]` The Balance 7.4

#### 3.1.10 Erreurs fréquentes du joueur de retour

- Chercher le combo de Lame étripante : il n'existe plus. `[R]`
- Incanter Esprit saint sans Puissance divine ni Requiescat. `[R]`
- Lancer Requiescat hors de Combat acharné. `[R]`
- Empiler toutes les mitigations sur le même pull et n'avoir rien au suivant. `[R]`
- Utiliser Clémence alors qu'un soigneur est en vie. `[R]`

---

### 3.2 Astromancien (soigneur)

**Guides de référence :** The Balance, « Leveling Guide » (7.3) et « Skills Overview » ; Icy Veins 7.55 ; Console Games Wiki. `[R]`

#### 3.2.1 Principe

Soigneur à régénérations, riche en soins hors GCD. Soutien offensif par les cartes et par **Divination** (buff de dégâts de groupe, 120 s). Règle de The Balance : le rôle principal d'un soigneur est de faire des dégâts ; on soigne quand c'est nécessaire. `[R]`

#### 3.2.2 Système de cartes actuel (7.0, ajusté en 7.01 et 7.05)

| Action | Cartes obtenues | Effets | Étiquette |
|---|---|---|---|
| **Tirage astral** (*Astral Draw*, niv. 30, 55 s) | La Balance ; La Flèche ; La Tour ; Roi des couronnes (dès 70) | Balance : bonus de dégâts, plus fort sur mêlée et tank. Flèche : +10 % de soins reçus. Tour : bouclier de 400 de puissance. Roi : dégâts de zone | `[O]` `[R]` Console Games Wiki |
| **Tirage ombral** (*Umbral Draw*, niv. 30, 55 s) | L'Épieu ; Le Tronc ; L'Aiguière ; Reine des couronnes | Épieu : bonus de dégâts, plus fort sur DPS à distance. Tronc : −10 % de dégâts subis. Aiguière : régénération. Reine : soin de zone de 400 | `[O]` `[R]` |

- Les deux tirages alternent et partagent une recharge de 55 s (60 s avant la 7.01). `[O]` `[R]`
- Chaque tirage rend 20 % de PM. `[R]` Gamer Escape
- Les cartes se jouent avec Atout I, Atout II, Atout III (*Play I/II/III*) et Arcane mineur (*Minor Arcana*, niv. 70). `[O]`
- Aucun hasard depuis la 7.0. Supprimés : sceaux, Astrodyne, *Redraw*, *Sleeve Draw*. `[R]` guide officiel des ajustements
- Le combat commence avec le jeu astral en main ; garder les tirages astraux pour les fenêtres de Divination. `[R]` The Balance
- Ciblage : La Balance sur le meilleur DPS de mêlée (le tank à défaut) ; L'Épieu sur le meilleur DPS à distance (ou soi-même). `[R]`

#### 3.2.3 Table des actions (Guide des jobs officiel FR, consulté le 2026-12-06)

Noms français, niveaux et recharges : `[O]`. Correspondance anglaise : `[M]`.

| Niv. | Nom FR | Nom EN | Type | Recharge |
|---|---|---|---|---|
| 1 | Malfaisance | Malefic | Sort | 2,5 s |
| 2 | Bienfaisance | Benefic | Sort | 2,5 s |
| 4 | Conjonction supérieure | Combust | Sort | 2,5 s |
| 6 | Vitesse de la lumière | Lightspeed | Aptitude | 60 s |
| 10 | Hélios | Helios | Sort | 2,5 s |
| 12 | Ascendant | Ascend | Sort | 2,5 s |
| 15 | Dignité essentielle | Essential Dignity | Aptitude | 40 s |
| 26 | Bienfaisance II | Benefic II | Sort | 2,5 s |
| 30 | Tirage astral / Tirage ombral | Astral Draw / Umbral Draw | Aptitude | 55 s |
| 30 | Atout I, II, III | Play I, II, III | Aptitude | 1 s |
| 34 | Bienfaisance aspectée | Aspected Benefic | Sort | 2,5 s |
| 40 | Hélios aspecté | Aspected Helios | Sort | 2,5 s |
| 45 | Gravité | Gravity | Sort | 2,5 s |
| 46 | Conjonction supérieure II | Combust II | Sort | 2,5 s |
| 50 | Synastrie | Synastry | Aptitude | 120 s |
| 50 | Divination | Divination | Aptitude | 120 s |
| 54 | Malfaisance II | Malefic II | Sort | 2,5 s |
| 58 | Inconscient collectif | Collective Unconscious | Aptitude | 60 s |
| 60 | Opposition céleste | Celestial Opposition | Aptitude | 60 s |
| 62 | Étoile terrestre | Earthly Star | Aptitude | 60 s |
| 62 | Détonation stellaire | Stellar Detonation | Aptitude | 3 s |
| 64 | Malfaisance III | Malefic III | Sort | 2,5 s |
| 70 | Arcane mineur | Minor Arcana | Aptitude | 1 s |
| 72 | Conjonction supérieure III | Combust III | Sort | 2,5 s |
| 72 | Malfaisance IV | Malefic IV | Sort | 2,5 s |
| 74 | Rencontre céleste | Celestial Intersection | Aptitude | 30 s |
| 76 | Horoscope | Horoscope | Aptitude | 60 s |
| 80 | Adepte de la neutralité | Neutral Sect | Aptitude | 120 s |
| 82 | Malfaisance en chute | Fall Malefic | Sort | 2,5 s |
| 82 | Extra Gravité | Gravity II | Sort | 2,5 s |
| 86 | Exaltation | Exaltation | Aptitude | 60 s |
| 90 | Macrocosme | Macrocosmos | Sort | 180 s |
| 90 | Microcosme | Microcosmos | Aptitude | 1 s |
| 92 | Oracle | Oracle | Aptitude | 1 s |
| 96 | Hélios combiné | Helios Conjunction | Sort | 2,5 s |
| 100 | Signe solaire | Sun Sign | Aptitude | 1 s |

**Actions de rôle (soigneur)** `[O]` : Sérénité (*Repose*, 8) ; Guérison (*Esuna*, 10) ; Rêve lucide (*Lucid Dreaming*, 14, 60 s) ; Magie prompte (*Swiftcast*, 18, 40 s) ; Stoïcisme (*Surecast*, 44, 120 s) ; Secours (*Rescue*, 48, 120 s).

**Traits de 78 à 100** `[O]` : 78 Dignité essentielle améliorée ; 82 Maîtrise de Malfaisance IV, Maîtrise de Gravité ; 85 Magie curative améliorée ; 88 Rencontre céleste améliorée ; 92 Divination améliorée ; 94 Actions améliorées, Magie prompte améliorée (rôle) ; 96 Maîtrise d'Hélios aspecté ; 98 Dignité essentielle améliorée II ; 100 Adepte de la neutralité amélioré.

#### 3.2.4 Ce qui a changé depuis Shadowbringers

| Sujet | Avant (5.x) | Maintenant | Étiquette |
|---|---|---|---|
| Sectes | Choix diurne (régénérations) ou nocturne (boucliers) | Supprimé en 6.0. Adepte de la neutralité ajoute des boucliers à Bienfaisance aspectée et Hélios aspecté | `[R]` |
| Cartes | Tirage aléatoire, sceaux, *Redraw*, *Sleeve Draw*, Divination alimentée par les sceaux ; puis Astrodyne en 6.x | Deux tirages déterministes de quatre cartes | `[R]` |
| Vitesse de la lumière | Une utilisation | Charges depuis 7.01 | `[R]` |
| Inconscient collectif | — | Réduction de dégâts de 10 s au lieu de 5 depuis 7.4 | `[R]` |
| Nouveautés Endwalker | — | Exaltation (86), Macrocosme (90) | `[O]` |
| Nouveautés Dawntrail | — | Oracle (92), Hélios combiné (96), Signe solaire (100) | `[O]` |

#### 3.2.5 Gains de 80 à 90, détail

| Niv. | Gain | Effet | Étiquette |
|---|---|---|---|
| 80 | Adepte de la neutralité | +20 % sur les soins GCD ; boucliers sur les soins aspectés | `[R]` The Balance |
| 82 | Malfaisance en chute ; Extra Gravité | Améliorations des sorts de dégâts mono-cible et de zone | `[O]` |
| 85 | Trait Magie curative améliorée | Puissance de soin accrue | `[O]` |
| 86 | Exaltation | −10 % de dégâts subis sur une cible, puis soin de 500 | `[R]` |
| 88 | Trait Rencontre céleste améliorée | Seconde charge | `[O]` `[M]` |
| 90 | Macrocosme / Microcosme | GCD de dégâts de zone ; enregistre les dégâts subis par le groupe et en rend 50 % + 200 de puissance à l'expiration ou sur Microcosme | `[R]` |

#### 3.2.6 Priorité des soins

1. **Hors GCD.** Dignité essentielle (plus puissante sur cible basse : l'utiliser vers 30 à 50 % de PV) ; Rencontre céleste ; Exaltation ; Inconscient collectif (−10 % et régénération) ; Opposition céleste ; Horoscope ; Étoile terrestre (la poser 10 s à l'avance pour qu'elle devienne géante : soin de 540 à 710 de puissance, dégâts de 205 à 310) ; Synastrie. `[R]` The Balance
2. **GCD, si le hors-GCD ne suffit pas.** Bienfaisance aspectée (régénération) sur le tank ; Hélios aspecté ou Hélios combiné pour le groupe ; Hélios ; Bienfaisance II. `[R]`
3. **Dégâts le reste du temps.** Malfaisance + Conjonction supérieure (DoT à renouveler quand il reste moins de 3 s) ; Gravité dès 2 à 3 cibles. `[R]`

#### 3.2.7 Planification

- **Donjon** (applicable dès 90) : alterner deux schémas. Pull A : Macrocosme + Divination + cartes. Pull B : Adepte de la neutralité + Synastrie sur le tank + Bienfaisance aspectée. Poser l'Étoile terrestre dès que le tank s'arrête. `[R]` The Balance
- **Défi** : réserver Inconscient collectif, Étoile terrestre et Macrocosme aux dégâts de groupe annoncés. `[R]`
- **PM** : Rêve lucide dès 7 000 à 8 000 PM ; les tirages rendent des PM. `[R]`
- **Résurrection** : Magie prompte puis Ascendant. `[R]` `[O]`
- **Doom** : selon le combat, retiré par Guérison ou par un soin à 100 %. `[R]` The Balance
- **Secours** : attire un allié vers soi ; à manier avec prudence. `[R]`

#### 3.2.8 Erreurs fréquentes

- Chercher *Redraw* ou les sceaux. `[R]`
- Soigner au GCD alors que des aptitudes sont disponibles. `[R]`
- Poser l'Étoile terrestre au moment du dégât au lieu de 10 s avant. `[R]`
- Arrêter de faire des dégâts en donjon. `[R]`
- Jouer La Balance sur un DPS à distance et L'Épieu sur une mêlée. `[R]`

---

### 3.3 Machiniste (DPS physique à distance)

**Guides de référence :** The Balance, « Leveling Guide » (7.2) et « Advanced Guide » ; Icy Veins 7.55. `[R]`

#### 3.3.1 Principe

DPS entièrement mobile, sans placement, à rafales courtes. `[R]`

| Jauge | Génération | Dépense | Étiquette |
|---|---|---|---|
| Chaleur (*Heat*) | Chaque GCD du combo et certains outils | 50 pour Hypercharge : état de surchauffe, 5 GCD de 1,5 s (Pyro-explosion, puis Tir ardent dès 68). Une seule aptitude entre deux de ces tirs | `[R]` `[O]` |
| Batterie | Ancre aérienne, Tronçonneuses rotatives, fin du combo | 50 à 100 pour l'Automate Reine (80 ; avant : Auto-tourelle Tour). Ne jamais laisser déborder | `[R]` `[O]` |

#### 3.3.2 Table des actions (Guide des jobs officiel FR, consulté le 2026-12-06)

Noms français et recharges : `[O]`. Correspondance anglaise : `[M]`. Niveaux : `[O]`, à revérifier en jeu pour les lignes signalées `[?]` (extraction automatique).

| Niv. | Nom FR | Nom EN | Type | Recharge |
|---|---|---|---|---|
| 1 | Tir scindé | Split Shot | Technique d'arme | 2,5 s |
| 2 | Tir de balle | Slug Shot | Technique d'arme | 2,5 s |
| 4 `[?]` | Tir déchaîné | Hot Shot | Technique d'arme | 40 s |
| 10 | Réassemblage | Reassemble | Aptitude | 55 s |
| 15 | Décharge Gauss | Gauss Round | Aptitude | 30 s |
| 18 | Tir dispersé | Spread Shot | Technique d'arme | 2,5 s |
| 26 | Tir net | Clean Shot | Technique d'arme | 2,5 s |
| 30 | Hypercharge | Hypercharge | Aptitude | 10 s |
| 35 | Pyro-explosion | Heat Blast | Technique d'arme | 1,5 s |
| 40 | Auto-tourelle Tour | Rook Autoturret | Aptitude | 6 s |
| 40 | Surmultiplication de Tour | Rook Overdrive | Aptitude | 15 s |
| 45 | Flambée | Wildfire | Aptitude | 120 s |
| 45 | Détonateur | Detonator | Aptitude | 1 s |
| 50 | Ricochet | Ricochet | Aptitude | 30 s |
| 52 | Arbalète automatique | Auto Crossbow | Technique d'arme | 1,5 s |
| 54 | Tir scindé chauffé | Heated Split Shot | Technique d'arme | 2,5 s |
| 56 | Tacticien | Tactician | Aptitude | 90 s |
| 58 | Foreuse | Drill | Technique d'arme | 20 s |
| 60 | Tir de balle chauffé | Heated Slug Shot | Technique d'arme | 2,5 s |
| 62 | Brise-arme | Dismantle | Aptitude | 120 s |
| 64 | Tir net chauffé | Heated Clean Shot | Technique d'arme | 2,5 s |
| 66 | Stabilisateur de canon | Barrel Stabilizer | Aptitude | 120 s |
| 68 | Tir ardent | Blazing Shot | Technique d'arme | 1,5 s |
| 70 | Lance-flammes | Flamethrower | Aptitude | 60 s |
| 72 | Lance-toxine | Bioblaster | Technique d'arme | 20 s |
| 76 | Ancre aérienne | Air Anchor | Technique d'arme | 40 s |
| 80 | Automate Reine | Automaton Queen | Aptitude | 6 s |
| 80 | Surmultiplication de Reine | Queen Overdrive | Aptitude | 15 s |
| 82 | Fusil à pompe | Scattergun | Technique d'arme | 2,5 s |
| 86 | Collisionneur royal | Crowned Collider | Aptitude (automate) | — |
| 90 | Tronçonneuses rotatives | Chain Saw | Technique d'arme | 60 s |
| 92 | Double échec | Double Check | Aptitude | 30 s |
| 92 | Échec et mat | Checkmate | Aptitude | 30 s |
| 96 | Excavation | Excavator | Technique d'arme | 2,5 s |
| 100 | Rafale de métal | Full Metal Field | Technique d'arme | 2,5 s |

Actions de l'automate (niv. 80) `[O]` : Coup de poing, Roues véloces, Marteau piqueur.

**Actions de rôle (DPS physique à distance)** `[O]` : Écorche-jambe (*Leg Graze*) ; Second souffle (*Second Wind*, 120 s) ; Écorche-pied (*Foot Graze*) ; Peloton (*Peloton*) ; Écorche-tête (*Head Graze*, 30 s) ; Portée de bras (*Arm's Length*, 120 s).

**Traits de 74 à 100** `[O]` : 74 Actions à charges améliorées ; 76 Maîtrise de Tir déchaîné ; 78 Flambée améliorée ; 80 Promotion ; 82 Maîtrise de Tir dispersé ; 84 Réassemblage amélioré, Actions améliorées ; 86 Gambit de la Reine ; 88 Tacticien amélioré ; 92 Maîtrise des actions à charge ; 94 Multiarmes améliorées, Actions améliorées II ; 96 Multiarmes améliorées II ; 98 Tacticien amélioré ; 100 Stabilisateur de canon amélioré.

#### 3.3.3 Outils

GCD puissants à recharge propre, à utiliser dès qu'ils sont disponibles : Foreuse, Ancre aérienne, Tronçonneuses rotatives (90), Excavation (96, à la suite des Tronçonneuses), Rafale de métal (100, à la suite du Stabilisateur de canon). `[R]`

**Réassemblage** : coup critique direct garanti sur la prochaine technique d'arme. Priorité : Foreuse (de 58 à 90 selon The Balance). Une charge se lance avant le pull dès 84 (seconde charge). `[R]`

#### 3.3.4 Flambée et Hypercharge

- Flambée fige les buffs à son lancement et compte chaque GCD porté sur la cible, 6 au maximum. `[R]`
- Toujours l'associer à une Hypercharge, toutes les 2 minutes. `[R]`
- Deux ordres valides (Icy Veins 7.55) : Flambée → 1 GCD → Hypercharge → 5 Tir ardent ; ou Hypercharge → Flambée → 5 Tir ardent → 1 GCD. `[R]`
- Stabilisateur de canon donne une Hypercharge gratuite toutes les 2 minutes depuis la 7.0 (il donnait 50 de chaleur en 5.x) : d'où deux Hypercharges rapprochées à chaque fenêtre. `[R]`
- Hypercharge ajoute 20 de puissance aux GCD en 7.x. `[R]` Icy Veins

#### 3.3.5 Gains de 80 à 100

| Niv. | Gain | Étiquette |
|---|---|---|
| 80 | Automate Reine | `[O]` |
| 82 | Fusil à pompe (zone, remplace Tir dispersé) | `[O]` `[R]` |
| 84 | Seconde charge de Réassemblage | `[O]` `[R]` |
| 86 | Collisionneur royal : coup final automatique de la Reine | `[O]` `[R]` |
| 88 | Tacticien amélioré (recharge de 90 s) | `[O]` `[R]` |
| 90 | Tronçonneuses rotatives (+20 de batterie) | `[O]` `[R]` |
| 92 | Double échec et Échec et mat remplacent Décharge Gauss et Ricochet ; Double échec touche aussi les cibles proches | `[O]` `[R]` |
| 94 | Seconde charge de Foreuse | `[R]` |
| 96 | Excavation | `[O]` |
| 98 | Tacticien à −15 % | `[R]` |
| 100 | Rafale de métal | `[O]` |

#### 3.3.6 Ouverture et alignement

- Principe : Réassemblage avant le pull → outils → Stabilisateur de canon + Flambée + Hypercharge dans les buffs de groupe → Reine dans la fenêtre de 2 minutes. `[R]`
- Niveau 80 : ouverture « Level 80 Rotation Differences » de The Balance ; une seule charge de Réassemblage, pas de Tronçonneuses. `[R]`
- Niveau 90 : outils légèrement retardés ; une Reine par minute impaire. `[R]`

#### 3.3.7 Multi-cibles et utilitaires

- Fusil à pompe (Tir dispersé avant 82) dès 3 cibles. `[R]`
- Sous Hypercharge : Arbalète automatique à la place de Tir ardent. `[R]`
- Lance-toxine si les monstres vivent assez longtemps ; Lance-flammes sur les gros packs. `[R]`
- Tacticien : mitigation de groupe, à utiliser souvent, pulls de donjon compris. Brise-arme : réduit les dégâts infligés par la cible. Écorche-tête : interruption. `[R]`

#### 3.3.8 Changements depuis Shadowbringers

Décharge Gauss et Ricochet à 3 charges ; les tirs sous Hypercharge réduisent leur recharge ; Stabilisateur de canon refondu (7.0) ; Pyro-explosion devient Tir ardent à 68 (7.0) ; Tronçonneuses rotatives (6.0) ; Double échec, Échec et mat, Excavation, Rafale de métal (7.0). La Reine existait déjà en 5.x. `[R]`

#### 3.3.9 Erreurs fréquentes

- Deux aptitudes entre deux Tir ardent : le GCD de 1,5 s n'en laisse passer qu'une. `[R]`
- Lancer Hypercharge alors qu'un outil revient dans les secondes qui suivent. `[R]`
- Laisser la batterie ou la chaleur atteindre 100. `[R]`
- Flambée sans Hypercharge. `[R]`
- Oublier Tacticien. `[R]`

---

<a id="34-quetes-de-role-endwalker"></a>
### 3.4 Quêtes de rôle Endwalker

| Rôle | Jobs | Première quête (niv. 85) | PNJ | Lieu | Suite | Étiquette |
|---|---|---|---|---|---|---|
| Tank | Paladin, Guerrier, Chevalier noir, Pistosabreur | *Shrouded in Peril* | Gridanian Delegate | Radz-at-Han X:7.6 Y:9.7 | Gridania ; … *Hearts True* (89) → *A Path Unveiled* (90) | `[V]` |
| Soigneur | Mage blanc, Érudit, Astromancien, Sage | *Far from Free* | Ala Mhigan Delegate | Radz-at-Han X:7.5 Y:9.6 | Ala Mhigo ; *The Butcher's Blade* (86) → *The Gift of Mercy* (90) | `[V]` `[R]` |
| DPS physique à distance | Barde, Machiniste, Danseur | `[?]` (probablement *Laid to Rest* `[M]`) | Doman Delegate | Radz-at-Han X:7.6 Y:9.4 | Doma, avec Yugiri ; *Home No Longer* (87), *The Devoted Daughter* (88) | `[V]` |
| DPS de mêlée | — | *Storm Clouds Brewing* | Limsa Lominsan Delegate | Radz-at-Han X:7.7 Y:9.6 | Limsa Lominsa | `[V]` |
| DPS magique | — | *Our Aching Souls* | Ishgardian Delegate | Radz-at-Han X:7.8 Y:9.4 | Ishgard | `[V]` |

- Disponibles vers la moitié de l'épopée 6.0. `[V]` Console Games Wiki
- Niveau requis : 85 dans un job du rôle. `[V]`
- Terminer une chaîne permet de teindre l'armure d'artefact Endwalker du rôle. `[V]`
- Les cinq chaînes terminées et la quête *Endwalker* ouvrent la quête maîtresse *Bitter Cold* (6.1). `[V]` Dot Esports
- Les quêtes de rôle d'une extension n'exigent pas celles de l'extension précédente. `[V]` Console Games Wiki
- Fort gain d'XP : à faire pour chaque rôle de niveau 85+. `[R]`

---

## 4. Systèmes hors épopée

### 4.1 Tableau des systèmes

| Système (FR / EN) | Déblocage | Rythme | Apport | Conseil | Étiquette |
|---|---|---|---|---|---|
| Missions aléatoires / Duty Roulette | Automatique selon le contenu débloqué | Quotidien, reset 15 h UTC | XP, mémoquartz, gils sur la première de chaque type | De 80 à 90 : Leveling, Trials, Alliance Raids, Normal Raids, Main Scenario | `[R]` |
| Wondrous Tails | Niv. 60, *Keeping Up with the Aliapohs*, Khloe Aliapoh, Idyllshire | Hebdomadaire | 9 sceaux : grosse récompense d'XP ou objet au choix | Chaque semaine | `[R]` |
| Carnet de défis / Challenge Log | Niv. 15, *Rising to the Challenge*, Limsa Lominsa | Hebdomadaire | XP et gils | Passif | `[R]` |
| ALEA / FATEs | Automatique | Continu | XP ; rangs partagés par zone (ShB, EW, DT) ; gemmes bicolores | Avec le vol débloqué | `[R]` |
| Chasses / The Hunt | EW : *Perfect Specimens*, Northota, Old Sharlayan X:11.7 Y:13.2 | Quotidien + marques élites | Sacs de noix (depuis ShB) | Suivre les trains de rangs A et S | `[R]` |
| Mandats / Levequests | Niv. 10 | Allocations | Surtout artisans et récolteurs | Secondaire | `[R]` |
| Tribus alliées / Allied Societies | Par extension | Quotidien | XP, réputation, montures, matériaux | EW : Arkasodara (Thavnair, combat), Omicron (Ultima Thule, récolte), Loporrits (Mare Lamentorum, artisanat) | `[R]` |
| Livraisons personnalisées / Custom Deliveries | Par PNJ | Hebdomadaire | XP et monnaies d'artisan | Anden (*That's So Anden*) et Margrat (*Of Mothers and Merchants*) après la fin d'Endwalker | `[R]` |
| Donjons ultimes / Deep Dungeons | Palais des morts : niv. 17, *The House That Death Built*, New Gridania X:12.0 Y:13.1. Pilier des Cieux : 60+. Eureka Orthos : 81+. Pilgrim's Traverse : 91+, *Pilgrimage of Light*, Cristarium | Libre | XP solo ou en groupe | Eureka Orthos est rarement la voie la plus rapide de 81 à 90 | `[R]` |
| Exploration / Field Operations | Eureka (70), Bozja et Zadnor (80), Occult Crescent (100) | Libre | XP, reliques | Bozja et Zadnor : leveling de 80 à 90 | `[R]` |
| Gold Saucer | Niv. 15, *It Could Happen to You*, Ul'dah | Hebdomadaire (Fashion Report, Cactpot) | MGP, glamour, montures | Loisir | `[R]` |
| Cartes au trésor | Récolte ou marché | Libre | Gils, matériaux | En groupe | `[R]` |
| Soutien de mission / Duty Support, Trust | Automatique | Libre | Donjons d'épopée avec des PNJ | Apprendre sans file ni pression | `[R]` |
| Unreal | Idyllshire (Painfully Ishgardian Man) | Hebdomadaire | Niveau 100 seulement | Plus tard | `[R]` |
| Recherche d'équipe / Party Finder | Automatique | Libre | Groupes préformés | À l'échelle de la région depuis 7.58 | `[R]` |

### 4.2 Mémoquartz (7.58)

| Type | Plafond | Usage | Pertinence | Étiquette |
|---|---|---|---|---|
| Poétique (*Poetics*) | 2 000 en stock ; pas de plafond hebdomadaire | Équipement de rattrapage : niv. 80 IL 530 (Cryptlurker) ; niv. 90 IL 660 (Credendum) ; matériaux de reliques | Monnaie principale du joueur de 80 à 90. Supprimée en 8.0 | `[R]` |
| Mathematics | Sans plafond hebdomadaire depuis 7.4 | IL 750-760, niveau 100 | Niveau 100 | `[R]` |
| Mnemonics | 900 par semaine depuis 7.56 (2026-09-08) ; 2 000 en stock | IL 780-790 | Niveau 100 | `[R]` notes 7.56 via TwistedVoxel |

### 4.3 Bonus d'XP

| Bonus | Valeur | Condition | Étiquette |
|---|---|---|---|
| Bonus d'arsenal (*Armoury Bonus*) | +100 % sur les monstres jusqu'à 90 ; +50 % de 90 à 100 | Job de combat plus bas que le job le plus haut du personnage | `[R]` |
| Repos | +50 % | Zones de repos, auberge | `[R]` |
| Nourriture | +3 % | Tout plat | `[R]` |
| Road to 90 | +100 % et doublement des autres bonus | Monde « Preferred » | `[R]` |
| Mentor / joueur de retour | 20 % ou 50 % | Jusqu'à 90 | `[?]` |

### 4.4 Leveling de 80 à 90

| Rôle | Méthode | Étiquette |
|---|---|---|
| Tank, soigneur | Épopée + quêtes de rôle EW + roulettes quotidiennes, puis le donjon le plus haut disponible en boucle (files quasi instantanées) | `[R]` |
| DPS | Même base ; file longue, donc Soutien de mission, Bozja et Zadnor, ALEA et chasses EW, Wondrous Tails | `[R]` |
| Stratégie d'ensemble | Monter un job par l'épopée, puis les deux autres en donjon grâce au bonus d'arsenal | `[R]` |

---

## 5. Rattrapage Shadowbringers

**Fait structurant.** L'épopée 5.1 à 5.55 (*Death Unto Dawn*) est un prérequis d'Endwalker. Les contenus ci-dessous dépendent de la quête *Shadowbringers* (Alisaie, The Tempest X:16.5 Y:30.4) ou des quêtes de patch. `[R]`

| Contenu | Départ | Prérequis | Intérêt en 7.58 | Étiquette |
|---|---|---|---|---|
| Quêtes de rôle ShB (tank, soigneur, DPS physique, DPS magique) ; finale *Shadow Walk with Me* → *Safekeeping* | Finale : Glynard, Cristarium X:10.8 Y:15.3 | Les 4 chaînes (niv. 80) | Histoire ; XP pour les jobs sous 80 | `[R]` |
| Eden (raid normal : Gate, Verse, Promise) | *In the Middle of Nowhere*, Cristarium → *Away with the Faerie* → *Fear of the Dark* | *Shadowbringers* | Histoire, glamour, roulette Normal Raids | `[R]` |
| YoRHa: Dark Apocalypse (alliance à 24) | *A Scandal in Komra*, Kholusia | *Shadowbringers* | Histoire, glamour, roulette Alliance | `[R]` |
| The Sorrow of Werlyt (Ruby, Emerald, Diamond Weapon) | Resistance Officer, The Lochs X:11.3 Y:22.5 | Épopée 5.x (*Old Enemies, New Threats*) | Histoire courte ; montures en extrême | `[R]` |
| Armes de la Résistance ; Front de Bozja ; Zadnor | *Hail to the Queen*, Kugane ; puis *A New Playing Field*, Gangos | Épopée 5.x | XP 80+, relique (glamour), Delubrum Reginae | `[R]` |
| Défis extrêmes ShB | Quête annexe après chaque défi normal | Épopée | Montures | `[R]` |
| Tribus : Pixies (Il Mheg, combat), Qitari (Rak'tika, récolte), Nains (Kholusia, artisanat) | Dans la zone | Niv. 70-80 | Montures, glamour ; peu d'XP | `[R]` |
| Restauration d'Ishgard (Firmament) | Ishgard, Foundation | Artisan ou récolteur | Leveling d'artisanat, avec Cosmic Exploration | `[R]` |
| Livraisons personnalisées | Ameliance ; Anden après la fin d'EW | Artisan ou récolteur | Gils, XP | `[R]` |
| Pêche en mer (*Ocean Fishing*) | Limsa Lominsa | Pêcheur | Route « Thavnair Margin » ajoutée en 7.5 | `[R]` |
| Courants éthérés et vol | Chaque zone de Norvrandt | — | Déplacements, ALEA | `[R]` |
| Donjons optionnels, Trusts, New Game+ | Journal → New Game+ | — | Rejouer l'histoire | `[R]` |
| Chasses de Norvrandt | Contrats quotidiens | Rang | Sacs de noix | `[R]` |
| Tales from the Shadows | *One Final Journey*, Mor Dhona, niv. 80 | — | Courts récits | `[R]` |
| Stone, Sky, Sea niveau 80 | Soft-faced Bloke, Kholusia X:23.8 Y:37.8 | *Shadowbringers*, *A Striking Opportunity* | Tester une rotation de niveau 80 | `[V]` |

---

## 6. Rattrapage A Realm Reborn, Heavensward, Stormblood

| Priorité | Déblocage | Détail | Étiquette |
|---|---|---|---|
| Indispensable | Rang de Sous-lieutenant (*Second Lieutenant*) de grande compagnie | Requis pour acheter un logement ; ouvre la gestion des escouades ; s'obtient par les sceaux | `[R]` |
| Indispensable | Glamour | *If I Had a Glamour*, Western Thanalan X:12 Y:14. Commode à glamours et plaques. 7.5 : Armoire élargie (toutes les reliques, certains équipements de donjon) | `[R]` ; quête de la commode `[?]` |
| Indispensable | Teintures | *Color Your World*, niv. 15. 7.5 : fusion des teintures en double | `[R]` |
| Indispensable | Servants (*retainers*) et tâches (*ventures*) | Stockage, vente, collecte | `[R]` |
| Indispensable | Vol dans toutes les zones | Courants éthérés par zone ; ARR lié à l'épopée ARR | `[R]` `[?]` |
| Indispensable | Matérias | Sertissage : *Waking the Spirit*. Extraction : *Forging the Spirit* | `[R]` |
| Utile | Escouades (*Adventurer Squadron*) | XP, objets | `[R]` |
| Utile | Désynthèse | Artisan niveau 30 | `[R]` |
| Utile | Sacoche chocobo, compagnon chocobo, vitesse de monture | Par zone | `[R]` |
| Utile | Raids normaux : Bahamut (*Coil*), Alexander, Omega | Roulette Normal Raids | `[R]` |
| Utile | Raids en alliance : Tour de Cristal (obligatoire dans l'épopée ARR), Shadow of Mhach (HW), Return to Ivalice (SB) | Roulette Alliance | `[R]` |
| Utile | Hildibrand (ARR → HW → SB) | Prérequis des armes Manderville d'Endwalker | `[R]` |
| Utile | Donjons optionnels (quêtes à icône bleue) | Complètent la roulette Leveling | `[R]` |
| Utile | JcJ : Crystalline Conflict, Frontline | Niv. 30 ; récompenses de série | `[R]` |
| Utile | Billets d'éthérite | Sceaux de grande compagnie | `[R]` |
| Utile | Stone, Sky, Sea | *A Striking Opportunity*, Idyllshire X:7.3 Y:6.0 | `[V]` |
| Optionnel | Anciennes reliques (Zodiac, Anima, Eureka) | Glamour | `[R]` |
| Optionnel | Gold Saucer : Triple Triad, courses de chocobos | Loisir | `[R]` |

Note : l'île sanctuaire est un contenu Endwalker (section 9), pas un contenu ancien. `[R]`

---

<a id="7"></a>
## 7. Logement (7.58)

| Type | Prérequis | Coût | Attribution | Démolition | Étiquette |
|---|---|---|---|---|---|
| Appartement | Niveau 50 ; rang de Sous-lieutenant ; un par personnage | 500 000 gils ; 90 locataires par immeuble | Achat direct ; présent dans tous les quartiers depuis 6.3 | Aucune | `[R]` Console Games Wiki, topgamecarry, MeinMMO |
| Chambre privée de compagnie libre | Membre d'une CL ayant une maison | 300 000 gils | Achat direct | 7.58 : renonciation à distance, meubles conservés 35 jours | `[R]` GGRecon (2022), notes 7.58 |
| Maison individuelle | Niveau 50 dans une classe ; rang de Sous-lieutenant ; aucune autre maison ; quartier débloqué par quête | Terrain : petit 3 000 000 à 3 750 000 ; moyen 16 000 000 à 20 000 000 ; grand 40 000 000 à 50 000 000. Permis de construire : 450 000 / 1 000 000 / 3 000 000 | Loterie dans tous les quartiers depuis 6.1 : 5 jours d'inscription (prix payé d'avance, remboursé en cas d'échec), 4 jours de résultats | Oui | `[R]` Console Games Wiki, GGRecon |
| Maison de compagnie libre | CL de rang 6+ ; plus de 4 membres ; droits d'achat ; 30 jours d'ancienneté | Même grille | Loterie | Oui | `[R]` MeinMMO |

- **Quartiers :** La Brumée (*Mist*, Limsa Lominsa), Lavandière (*Lavender Beds*, Gridania), La Coupe (*Goblet*, Ul'dah), Shirogane (Kugane), Empyrée (*Empyreum*, Ishgard ; terrains en vente depuis 6.1). `[R]`
- **Démolition automatique** (réactivée depuis 6.3) : alerte à 30 jours d'inactivité, courriels à 35 et 42 jours, démolition à 45 jours. `[R]` avis officiel « Reclamation of Inactive Housing »
- **7.5 :** limites de meubles relevées (petite maison : 200 → 300 en intérieur ; appartement et chambre : 100 → 150). `[R]`
- **Mondes récents :** le logement peut y ouvrir après le jeu lui-même. `[R]`
- **Recommandation :** appartement dès le rang de Sous-lieutenant ; chambre si une CL active est rejointe ; loterie seulement avec plusieurs millions de gils, sur un petit terrain d'un quartier peu demandé ; attendre les annonces de la 8.x pour viser plus grand. `[R]`

---

<a id="8-donjons-et-defis-dendwalker"></a>
## 8. Donjons et défis d'Endwalker

### 8.1 Fonctionnement

- 4 joueurs : 1 tank, 1 soigneur, 2 DPS ; 2 à 3 packs entre chaque boss ; 3 boss en général. `[R]` `[M]`
- Niveau et niveau d'objet (IL) minimum requis ; synchronisation au-dessus du niveau du donjon. `[R]`
- Soutien de mission pour tous les donjons de l'épopée ; recherche de mission ; recherche d'équipe (région entière en 7.58). `[R]`
- Les donjons de niveau 90 donnent des mémoquartz de poétique. `[R]`

### 8.2 Liste des donjons

Les noms marqués `SPOILER` révèlent des éléments d'intrigue : ne pas les afficher sans avertissement.

| Donjon | Niv. | IL min | Patch | Type | Remarque | Étiquette |
|---|---|---|---|---|---|---|
| The Tower of Zot | 81 | 500 | 6.0 | Épopée | Trois lanceuses de sorts ; lire la forme des zones (cercle, anneau) | `[R]` |
| The Tower of Babil | 83 | 505 | 6.0 | Épopée | 1er boss : magnétisme (même charge = repoussé ; opposées = attiré) | `[R]` |
| Vanaspati | 85 | 510 | 6.0 | Épopée | Zones au sol superposées | `[R]` |
| Ktisis Hyperboreia | 87 | 515 | 6.0 | Épopée | Dernier boss : rayons et reflets | `[R]` |
| The Aitiascope | 89 | 520 | 6.0 | Épopée | Alternance dispersion / regroupement | `[R]` |
| The Dead Ends `SPOILER` | 90 | 540 | 6.0 | Épopée | Dernier donjon de la 6.0 | `[R]` |
| Smileton | 90 | 540 | 6.0 | Optionnel | *Cutting the Cheese*, Old Sharlayan X:11.8 Y:11.4 | `[R]` |
| The Stigma Dreamscape | 90 | 540 | 6.0 | Optionnel | *Where No Loporrit Has Gone Before*, même PNJ | `[R]` |
| Alzadaal's Legacy | 90 | 560 | 6.1 | Épopée | — | `[R]` |
| The Fell Court of Troia `SPOILER` | 90 | 575 | 6.2 | Épopée | — | `[R]` |
| Lapis Manalis | 90 | 590 | 6.3 | Épopée | IL synchronisé à 630 | `[R]` |
| The Aetherfont | 90 | 605 | 6.4 | Épopée | 70 mémoquartz de poétique | `[R]` |
| The Lunar Subterrane `SPOILER` | 90 | 620 | 6.5 | Épopée | 100 mémoquartz de poétique | `[R]` |

**Piège de l'IL.** Les donjons 6.1 à 6.5 demandent 560 à 620. Solution : équipement Credendum IL 660 acheté en poétique au niveau 90. `[R]`

### 8.3 Défis

| Défi | Niveau | Patch | Spoiler | Étiquette |
|---|---|---|---|---|
| The Dark Inside | 83 | 6.0 | Non | `[R]` |
| The Mothercrystal | 89 `[M]` | 6.0 | Oui | `[R]` |
| The Final Day | 90 | 6.0 | Oui | `[R]` |
| Storm's Crown | 90 | 6.2 `[M]` | Oui | `[R]` |
| Mount Ordeals | 90 | 6.3 `[M]` | Oui | `[R]` |
| The Voidcast Dais | 90 | 6.4 `[M]` | Oui | `[R]` |
| The Abyssal Fracture | 90 | 6.5 `[M]` | Oui | `[R]` |

Chaque défi a une version extrême débloquée par une quête annexe ; récompense principale : montures ; à faire en recherche d'équipe au niveau 90. `[R]`

<a id="8.4"></a>
### 8.4 Vocabulaire des mécaniques

| Terme FR | Terme EN | Signification | Réponse |
|---|---|---|---|
| Package | Stack | Marqueur de regroupement | Tous sur la cible |
| Dispersion | Spread | Zone individuelle | Chacun s'écarte |
| Tankbuster | Tankbuster | Coup massif sur le tank | Mitigation ; les autres s'éloignent si c'est une zone |
| Dégâts de groupe | Raidwide | Dégâts inévitables sur tous | Mitigation et soins de groupe |
| Regard | Gaze | Effet si on regarde le boss | Tourner le dos |
| Projection | Knockback | Repousse depuis un point | Se placer, ou Portée de bras / Stoïcisme |
| Liens | Tethers | Fil entre un joueur et une source | S'éloigner ou transmettre, selon le combat |
| Tour | Tower | Cercle à occuper | Y placer le nombre de joueurs requis |
| Ligne | Line stack | Regroupement en file | Tous alignés face au boss |
| Enrage | Enrage | Limite de temps | Dégâts suffisants |

`[R]` pour l'ensemble ; les réponses détaillées sont `[M]`.

### 8.5 Étiquette

| Rôle | Attendu | Étiquette |
|---|---|---|
| Tank | Gros pulls si le soigneur suit ; signaler une première fois | `[R]` |
| Soigneur | Faire des dégâts ; ne pas sacrifier le groupe pour un DPS resté dans les zones | `[R]` |
| DPS | Zone dès 3 cibles ; ne pas attirer les monstres avant le tank | `[R]` |
| Tous | Saluer en entrant, remercier en sortant | `[R]` |

---

<a id="9-deblocages-dendwalker"></a>
## 9. Déblocages d'Endwalker

### 9.1 Pendant l'épopée 6.0

| Déblocage | Quête / PNJ / lieu | Prérequis | Étiquette |
|---|---|---|---|
| Courants éthérés et vol | Labyrinthos, Thavnair, Garlemald, Mare Lamentorum, Elpis, Ultima Thule | Quêtes d'épopée de la zone | `[R]` |
| Quêtes de rôle | Radz-at-Han (section 3.4) | Niv. 85, mi-épopée | `[V]` |
| Sage | *Sage's Path*, Limsa Lominsa Lower Decks X:9.4 Y:12.9 | Un job niv. 70 ; commence au niveau 70 | `[R]` |
| Faucheur (*Reaper*) | *The Killer Instinct*, Ul'dah Steps of Nald X:13 Y:9 | Un job niv. 70 ; commence au niveau 70 | `[R]` |
| Tribus Arkasodara, Loporrits | Thavnair, Mare Lamentorum | Zones ouvertes ; quêtes de départ non vérifiées `[?]` | `[R]` |

### 9.2 Après la quête *Endwalker* (Alphinaud, Ultima Thule X:21.5 Y:21.5)

| Déblocage | Quête / PNJ / lieu | Prérequis | Étiquette |
|---|---|---|---|
| Île sanctuaire (*Island Sanctuary*) | *Seeking Sanctuary*, Clueless Crier, Old Sharlayan X:11.9 Y:11.0 | Fin de la 6.0 | `[R]` |
| Pandæmonium : Asphodelos | *The Crystal from Beyond*, Nemjiji, Old Sharlayan X:9.6 Y:11.9 | IL 565 | `[R]` |
| Pandæmonium : Abyssos | *An Unwelcome Visitor*, Claudien, Labyrinthos X:8.6 Y:27.5 | IL 585 | `[R]` |
| Pandæmonium : Anabaseios | *Eater of Souls*, Ruissenaud, Labyrinthos X:8.6 Y:27.5 | IL 615 | `[R]` |
| Myths of the Realm : Aglaia (6.1) | *A Mission in Mor Dhona*, Fresh-faced Student, Old Sharlayan X:9.1 Y:11.5 (Baldesion Annex) → *The Realm of the Gods*, G'raha Tia, The Omphalos X:6.2 Y:6.3 | Épopée *A Brother's Grief* ; IL 565 ; niv. 90 | `[O]` `[V]` |
| Myths of the Realm : Euphrosyne (6.3) | *A Divine Dilemma* (Krile) → *The Face of an Explorer* → *Return to the Phantom Realm* (Deryk) | Aglaia | `[V]` Console Games Wiki |
| Myths of the Realm : Thaleia (6.5) | *In Heavenly Company* → … → *The Heart of the Myth* (Deryk, Mor Dhona X:23.9 Y:9) | Euphrosyne | `[V]` |
| Hildibrand, suite Endwalker | *The Sleeping Gentleman*, Radz-at-Han | Hildibrand ARR → SB | `[R]` |
| Armes Manderville | *Make It a Manderville*, House Manderville Manservant, Radz-at-Han X:11.8 Y:11.2 ; suites : Gerolt X:12.0 Y:7.1 | Hildibrand EW ; niv. 90 | `[R]` |
| Eureka Orthos | *Delve into Myth*, Mor Dhona | Niv. 81 ; étage 50 du Palais des morts | `[R]` ; coordonnées `[?]` |
| Marques élites EW | *Perfect Specimens*, Northota, Old Sharlayan X:11.7 Y:13.2 | Niv. 90 | `[R]` |
| Donjons à variantes et critères | *A Key to the Past*, Old Sharlayan | Niv. 90 | `[R]` |
| Stone, Sky, Sea niveau 90 | Sharp-eyed Radiant, Palaka's Stand, Thavnair | Fin de la 6.0 ; *A Striking Opportunity* | `[V]` |
| Outils Splendorous | *An Original Improvement*, Cristarium | Artisan ou récolteur niv. 90 | `[R]` |
| Tribu Omicron | Ultima Thule | Fin de la 6.0 | `[R]` |
| Livraisons Anden, Margrat ; Studium | Cristarium ; Old Sharlayan | Fin de la 6.0 | `[R]` |
| Quête maîtresse de rôle | *Bitter Cold*, Radz-at-Han X:7.7 Y:9.4 | Les 5 chaînes de rôle ; *Endwalker* | `[V]` |
| Tataru's Grand Endeavor | Au fil des patchs 6.x | Facultatif, narratif | `[R]` |
| ALEA partagés et gemmes bicolores | Automatique | — | `[R]` |

### 9.3 Équipement par palier

| Niveau | Source | Conseil | Étiquette |
|---|---|---|---|
| 80 à 89 | Épopée, donjons | Ne rien acheter | `[R]` |
| 90 | Credendum IL 660, mémoquartz de poétique | Job principal d'abord, puis les deux autres | `[R]` |
| 90 (glamour) | Pandæmonium, Myths of the Realm | Facultatif | `[R]` |
| 91+ | Équipement de Dawntrail | Remplace tout | `[R]` |

---

## 10. Feuille de route

### 10.1 Première session (2 à 3 h)

1. Refaire les barres d'actions (icônes rouges = actions disparues), afficher les jauges de job et la barre d'incantation ennemie.
2. Astromancien : macros de soin au survol, ciblage au sol de l'Étoile terrestre.
3. Finir les quêtes de job en attente (niveau 70 et moins).
4. Dix minutes de mannequin par job avec l'ouverture de The Balance.
5. Une roulette Leveling en Paladin ou Astromancien.

`[R]`

### 10.2 Première semaine

- Wondrous Tails ; Carnet de défis.
- Roulettes quotidiennes sur deux jobs.
- Rang de Sous-lieutenant ; appartement.
- Épopée jusqu'au niveau 85 ; quêtes de rôle.
- Courants éthérés au fil des zones.

`[R]`

### 10.3 En parallèle de l'épopée

Eden, YoRHa, Werlyt (histoire) ; Hildibrand ; Bozja pour le Machiniste ; après la 6.0 : Pandæmonium, Myths of the Realm, île sanctuaire. Dépenser les mémoquartz de poétique avant le 2027-02-19. `[R]`

### 10.4 Routine

| Rythme | Reset | Activités | Étiquette |
|---|---|---|---|
| Quotidien | 15 h UTC | Roulettes, contrats de chasse, tribus | `[R]` |
| Hebdomadaire | Mardi 8 h UTC | Wondrous Tails, Carnet de défis, Fashion Report ; plafond Mnemonics au niveau 100 | `[R]` |
| Mensuel | — | Entrer dans son logement | `[R]` |

### 10.5 Pièges

| N° | Piège | Parade | Étiquette |
|---|---|---|---|
| 1 | Guides périmés | Exiger une mention de patch 7.x. Signaux d'alerte : *Redraw*, sceaux, Astrodyne (AST) ; Lame étripante en combo (PLD) | `[R]` |
| 2 | Gils dépensés en équipement 80-89 | L'épopée fournit | `[R]` |
| 3 | Mémoquartz de poétique thésaurisés | Dépenser avant la 8.0 | `[R]` |
| 4 | IL insuffisant pour les donjons 6.1 à 6.5 | Credendum au niveau 90 | `[R]` |
| 5 | Fin de l'histoire prise pour fin du contenu | Voir section 9.2 | `[R]` |
| 6 | Soigneur qui ne fait que soigner | Dégâts entre les soins | `[R]` |
| 7 | Surinvestissement avant la 8.0 | Attendre les détails des modes Evolved et de la refonte de l'équipement | `[R]` |

---

## 11. Glossaire FR ↔ EN

| FR | EN | Domaine |
|---|---|---|
| Épopée | Main Scenario Quest (MSQ) | Progression |
| Mission aléatoire | Duty Roulette | Contenu instancié |
| Recherche de mission | Duty Finder | Interface |
| Recherche d'équipe | Party Finder | Interface |
| Soutien de mission | Duty Support | Contenu avec PNJ |
| Défi | Trial | Combat de boss à 8 |
| Raid en alliance | Alliance Raid | 24 joueurs |
| Donjon ultime | Deep Dungeon | Contenu à étages |
| ALEA | FATE | Événement de zone |
| Mandat | Levequest | Quête répétable |
| Tribu alliée | Allied Society (ex Beast Tribe) | Quêtes quotidiennes |
| Mémoquartz | Tomestone | Monnaie |
| Poétique | Poetics | Monnaie |
| Niveau d'objet (IL) | Item Level (iLvl) | Équipement |
| Servant | Retainer | PNJ de stockage |
| Grande compagnie | Grand Company | Faction |
| Sous-lieutenant | Second Lieutenant | Rang |
| Compagnie libre (CL) | Free Company (FC) | Guilde |
| Courant éthéré | Aether Current | Vol |
| Éthérite | Aetheryte | Téléportation |
| Commode à glamours | Glamour Dresser | Apparence |
| Sertissage | Materia Melding | Équipement |
| Technique d'arme | Weaponskill | Action sur GCD |
| Sort | Spell | Action sur GCD |
| Aptitude | Ability | Action hors GCD |
| Inimitié | Enmity (aggro) | Combat |
| Jauge de serment | Oath Gauge | Paladin |
| Chaleur / Batterie | Heat / Battery | Machiniste |
| Bonus d'arsenal | Armoury Bonus | XP |

Les tableaux des sections 3.1.3, 3.2.3 et 3.3.2 complètent ce glossaire pour les actions.

---

## 12. Sources

### 12.1 Lues pendant les vérifications du 2026-12-06

- Guide des jobs officiel FR, Paladin : https://fr.finalfantasyxiv.com/jobguide/paladin/
- Guide des jobs officiel FR, Astromancien : https://fr.finalfantasyxiv.com/jobguide/astrologian/
- Guide des jobs officiel FR, Machiniste : https://fr.finalfantasyxiv.com/jobguide/machinist/
- Console Games Wiki, Endwalker Role Quests : https://consolegameswiki.com/wiki/Endwalker_Role_Quests
- Console Games Wiki, Role Quests : https://ffxiv.consolegameswiki.com/wiki/Role_Quests
- Pro Game Guides, role quests Endwalker : https://progameguides.com/final-fantasy/all-new-role-quests-in-final-fantasy-xiv-endwalker/
- Millenium, lieux des quêtes de rôle : https://us.millenium.gg/guide/25699.html
- TheGamer, quêtes de rôle : https://www.thegamer.com/final-fantasy-14-endwalker-job-role-quest-guide/
- Dot Esports, quête maîtresse : https://dotesports.com/?p=573311
- Lodestone, A Mission in Mor Dhona : https://na.finalfantasyxiv.com/lodestone/playguide/db/quest/8e914168c97
- Console Games Wiki, Myths of the Realm Quests : https://ffxiv.consolegameswiki.com/wiki/Myths_of_the_Realm_Quests
- Console Games Wiki, A Mission in Mor Dhona : https://ffxiv.consolegameswiki.com/wiki/A_Mission_in_Mor_Dhona
- Dot Esports, Aglaia : https://dotesports.com/mmo/news/how-to-unlock-myths-of-the-realms-aglaia-alliance-raid-on-ffxiv
- Twinfinite, Aglaia : https://twinfinite.net/guides/ffxiv-aglaia-alliance-raid-how-unlock/
- Console Games Wiki, Stone, Sky, Sea : https://ffxiv.consolegameswiki.com/wiki/Stone,_Sky,_Sea
- Console Games Wiki, The Lawns : https://ffxiv.consolegameswiki.com/wiki/The_Lawns
- Console Games Wiki, The Spire of Trial : https://ffxiv.consolegameswiki.com/wiki/The_Spire_of_Trial
- Dot Esports, Spire of Trial : https://dotesports.com/ff/news/how-to-unlock-the-spire-of-trial-in-final-fantasy-xiv
- Pro Game Guides, Stone Sky Sea Endwalker : https://progameguides.com/final-fantasy/how-to-unlock-stone-sky-sea-in-final-fantasy-xiv-endwalker/

### 12.2 Sources du rapport de recherche

État du jeu et Evercold
- https://ffxiv.gamerescape.com/wiki/Category:Patches
- https://ffxiv.consolegameswiki.com/wiki/Patch_7.5
- https://ffxiv.consolegameswiki.com/wiki/Evercold
- https://eorzeantavern.com/evercold/
- https://www.gematsu.com/2026/10/final-fantasy-xiv-evercold-expansion-delayed-to-february-23-2027
- https://www.pcgamesn.com/final-fantasy-14/ff14-evercold-guide
- https://www.rpgsite.net/news/20227-final-fantasy-14-new-expansion-evercold-january-2027-release-xiv-fanfest
- https://www.icy-veins.com/ffxiv/news/stop-hoarding-poetics-final-fantasy-xiv-is-removing-them-in-evercold/
- https://www.mmogah.com/news/ffxiv/how-to-prepare-for-ffxiv-evercold
- https://www.gamsgo.com/blog/ffxiv-evercold-guide
- https://aywren.com/2026/03/13/ffxiv-patch-7-5-trail-to-the-heavens-live-letter-breakdown/
- https://novacrystallis.com/2026/03/final-fantasy-xiv-live-letter-91-summary-patch-7-5-revealed/
- https://senseos.gg/guides/final-fantasy-xiv/ffxiv-job-tier-list/
- https://epiccarry.com/blogs/ffxiv-patch-7-5-jobs-tier-list-job-balance-guide/

Paladin
- https://www.thebalanceffxiv.com/jobs/tanks/paladin/
- https://www.thebalanceffxiv.com/jobs/tanks/paladin/basic-guide/
- https://www.thebalanceffxiv.com/jobs/tanks/paladin/openers/
- https://www.icy-veins.com/ffxiv/paladin-guide
- https://www.icy-veins.com/ffxiv/paladin-pve-tank-rotation-openers-abilities
- https://ffxiv.consolegameswiki.com/wiki/Expiacion
- https://onlyfarms.gg/guides/paladin-job-guide-for-ffxiv-dawntrail-7-2-onlyfarms-gg/
- https://finalfantasy.fandom.com/wiki/Paladin_(Final_Fantasy_XIV)
- https://ffxiv.jeuxonline.info/article/15008/analyse-approfondie-jobs-final-fantasy-xiv-dawntrail

Astromancien
- https://www.thebalanceffxiv.com/jobs/healers/astrologian/leveling-guide/
- https://www.thebalanceffxiv.com/jobs/healers/astrologian/skills-overview/
- https://ffxiv.consolegameswiki.com/wiki/Astrologian_Guide
- https://ffxiv.consolegameswiki.com/wiki/Astrologian
- https://ffxiv.gamerescape.com/wiki/Astral_Draw
- https://www.escapistmagazine.com/how-to-play-astrologian-in-ffxiv-dawntrail/
- https://topgamecarry.com/guides/ffxiv-astrologian-job-guide/
- https://na.finalfantasyxiv.com/jobguide/adjustments/
- https://na.finalfantasyxiv.com/lodestone/topics/detail/2a994daba27af962e218bbf8d2a2674bd08966de
- https://na.finalfantasyxiv.com/lodestone/topics/detail/e2da42164b4e6c9967ebb2e41d6321a515d36909

Machiniste
- https://www.thebalanceffxiv.com/jobs/ranged/machinist/leveling-guide/
- https://www.icy-veins.com/ffxiv/machinist-guide
- https://www.icy-veins.com/ffxiv/machinist-pve-dps-rotation-openers-abilities
- https://www.icy-veins.com/ffxiv/machinist-advanced

Progression, déblocages, quêtes
- https://ffxiv.consolegameswiki.com/wiki/Content_Unlock
- https://ffxiv.consolegameswiki.com/wiki/Endwalker_-_Part_3
- https://ffxiv.consolegameswiki.com/wiki/Dungeons
- https://ffxiv.gamerescape.com/wiki/Guide:Shadowbringers_Progression_and_Level_Locked_Content
- https://eorzeantavern.com/ffxiv-quests/endwalker/
- https://www.ffxivinfo.com/dungeons/endwalker
- https://www.mithrie.com/ffxiv/guides/dungeon-unlocks.php
- https://katella.wordpress.com/category/content-unlock/
- https://www.siliconera.com/final-fantasy-xiv-shadowbringers-5-4-patch-guide/
- https://www.gosunoob.com/guides/unlock-death-unto-dawn-patch-5-5-ff14/
- https://us.millenium.gg/news/21722.html?page=3
- https://psnprofiles.com/guide/15911-final-fantasy-xiv-endwalker-gods-revel-lands-tremble-dlc-trophy-guide
- https://na.finalfantasyxiv.com/lodestone/playguide/db/quest/4ed1668d377/
- https://na.finalfantasyxiv.com/lodestone/playguide/db/quest/52a65d1961d/
- https://na.finalfantasyxiv.com/lodestone/playguide/db/quest/92799414083/
- https://na.finalfantasyxiv.com/lodestone/playguide/db/quest/1baea97c99b/
- https://na.finalfantasyxiv.com/lodestone/playguide/db/quest/?category2=6&category3=95
- https://eu.finalfantasyxiv.com/lodestone/playguide/db/quest/?category2=3&category4=70&category3=46

XP, monnaies, logement
- https://ffxiv.consolegameswiki.com/wiki/Experience
- https://ffxiv.consolegameswiki.com/wiki/Allagan_Tomestones
- https://eorzeantavern.com/allagan-tomestones/
- https://eorzeantavern.com/ffxiv-leveling-guide/
- https://topgamecarry.com/guides/ffxiv-tomestones-guide/
- https://simpleboost.com/guides/ffxiv/ffxiv-leveling-guide-2026/
- https://timesaver.gg/blog/ffxiv-tomestones-to-gil
- https://ffxivgillionaire.com/crafter-leveling-guide
- https://senseos.gg/guides/final-fantasy-xiv/ffxiv-housing/

### 12.3 Appréciation des sources

| Source | Nature | Fiabilité | Remarque |
|---|---|---|---|
| Guide des jobs officiel, Lodestone, notes de patch | Officielle | Haute | Référence pour les noms FR, niveaux, recharges |
| The Balance | Communautaire spécialisée | Haute pour les rotations | Chaque guide indique son patch |
| Icy Veins | Éditoriale spécialisée | Haute | Mis à jour 7.55 |
| Console Games Wiki, Gamer Escape | Wikis communautaires | Bonne | Deux pages peuvent se contredire (bonus Mentor) |
| Presse (Gematsu, PCGamesN, rpgsite, Siliconera) | Presse | Bonne pour les annonces | Relaie les annonces officielles |
| Sites de services payants (boost, vente de gils) | Commerciale | À recouper | Utilisés seulement en appoint |
