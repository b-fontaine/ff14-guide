# Guide pour maîtriser un job — conception

Date : 2026-12-28. État : à valider.

## Intention

Le site « Une heure en Éorzéa » dit aujourd'hui comment *débloquer* un job (`site/src/pages/jobs.astro` : niveau, quête, PNJ), pas comment le *jouer*. La base de connaissances contient pourtant, pour chaque job, les actions, la rotation et les conseils (`.kb/game/jobs/<job>/`).

On veut **une page par job qui apprend à le jouer**, et **un aide-mémoire plein écran** que le joueur laisse ouvert sur un second écran pendant qu'il joue, pour prendre en main un nouveau job ou se remettre à niveau pendant un combat.

Public inchangé : un parent qui joue une heure le soir. Français, noms officiels, pas de jargon de raid sans explication.

## Buts

Décidés par le propriétaire du site les 2026-12-27 et 2026-12-28 :

- **Liste des sorts** du job, chacun avec sa vraie icône du jeu, ce qu'il fait en une ligne et quand l'utiliser.
- **Rotation** dessinée en frise comme dans les guides vidéo : les sorts liés au GCD sur la ligne du bas, les actions à glisser entre deux GCD décalées au-dessus.
- **Mode d'emploi du job** : comment il fonctionne, en clair.
- **Aide-mémoire plein écran**, lancé par un bouton depuis la page du job, pensé pour un écran 1080p ou 1440p, qui tient en une vue sans défilement.
- **Par palier de niveau** : 50, 60, 70, 80, 90, 100. La liste des sorts et la rotation changent avec le palier choisi (job en cours de montée, donjon synchronisé).
- **Vraies icônes du jeu**, sous le même régime que les cartes de zone.
- **Job pilote : l'Astromancien.** On construit la mécanique et ce job en entier ; les autres suivent.
- **Rotation composée et relue** : une frise peut être composée à partir de priorités sourcées, et celle d'un palier bas dérivée du niveau 100 en retirant les sorts pas encore appris. Les six paliers ont une rotation.
- **Sorts choisis sur l'aide-mémoire, tous sur la page du job.**
- **Le propriétaire relit le contenu avant publication.**

## Hors périmètre

- Les 22 autres jobs de combat : ils viendront par lots (par rôle) une fois le pilote validé. La mécanique doit les accueillir sans changement de code ; un job sans fiche garde son affichage actuel.
- Artisans, récolteurs, mage bleu, Beastmaster.
- Rotations d'optimisation (raid sadique, ouvertures à la milliseconde, alignement de potions) : on vise un donjon ou un défi normal.
- Un simulateur ou un entraîneur interactif.
- La synchronisation du palier choisi avec le compte.

## À éviter absolument

- Afficher comme un fait une rotation, un ordre d'ouverture ou un effet qu'aucune source lue ne confirme. Une phase sans source n'est pas affichée, et une frise composée ne se présente jamais comme la séquence officielle d'un guide.
- Publier un texte éditorial que le propriétaire n'a pas relu.
- Un nom d'action, un niveau ou une recharge saisis à la main : ils viennent des données du jeu.
- Une fiche qui cite une action que le jeu ne connaît pas, ou pas encore apprise au palier indiqué, et que la construction laisse passer.
- Un appel réseau à l'exécution (les icônes sont copiées à la construction, jamais chargées depuis XIVAPI par le navigateur).
- Une icône du jeu commitée dans le dépôt.
- Un aide-mémoire qui défile, ou dont le texte reste petit alors qu'il y a de la place.
- Du texte du site qui cite `data/` ou une donnée personnelle.

## Contraintes

- Site statique Astro ; `site/src/data/*.json` est généré par `tools/site_data.py` et jamais édité à la main.
- Les noms, niveaux, types, recharges, icônes et descriptions viennent des tables du jeu (XIVAPI v2, `language=fr`), lues par le site dans `data/cache/` comme le reste (voir « Mes choix »).
- Les phrases de conseil sont éditoriales : n'y écrire que ce que la base confirme, et faire relire tout ajout (règle du `CLAUDE.md`).
- La base décrit le patch 7.58 au 2026-12-06 ; Evercold 8.0 sort le 2027-02-23. Les pages affichent le patch décrit.
- Étiquettes de fiabilité : une rotation tirée d'un guide tiers est `[R]` ; un `[M]` ou un `[?]` n'est jamais présenté comme un fait.
- `task verify` doit rester vert.

## Approches

Trois façons de stocker la rotation et les conseils ont été envisagées.

1. **Afficher les notes de la base telles quelles.** Écartée : pas d'icônes dans la rotation, pas de filtre par palier, rien de lisible sur un second écran.
2. **Tout dans la base** : une note `aide-memoire.md` par job, avec des tableaux à format imposé lus par le site. Une seule source, contrôlée par `kb_check.py`, mais il faut lire du Markdown comme une donnée (fragile) et ajouter des règles de format aux conventions. Le plan des notes varie déjà d'un job à l'autre (`competences.md` chez le Paladin, `competences-1-50.md` et `competences-51-100.md` chez l'Astromancien).
3. **Une fiche structurée par job, à côté du catalogue** : `tools/jobs/<job>.yaml`, éditoriale, que le générateur complète et contrôle avec les données du jeu. **Retenue par le propriétaire.** Les erreurs de nom ou de niveau sont bloquées à la construction et l'on reste dans le fonctionnement actuel du site (`site_catalogue.yaml`). Contrepartie acceptée : la rotation existe en prose dans la base et en liste dans la fiche ; chaque fiche cite ses notes d'origine.

## Ce qui est décidé

### La fiche d'un job

`tools/jobs/<job>.yaml` (identifiant du job = celui de `jobs.json`, par exemple `astromancien`). Elle ne contient que l'éditorial et désigne les actions par leur nom français officiel. Forme indicative, que le constructeur peut ajuster :

```yaml
sources: [game.jobs.astromancien.rotation, game.jobs.astromancien.a-garder, game.jobs.astromancien.a-lancer-des-que-possible]
mode_d_emploi:            # voir « Page du job »
  - titre: "Les cartes"
    texte: "…"
actions:
  Dignité essentielle:
    famille: soin-cible   # degats | soin-cible | soin-groupe | bonus | utilitaire
    priorite: moment      # toujours | pret | moment | urgence
    fait: "Soin d'autant plus fort que la cible est basse."
    quand: "Tank entre 30 et 50 % de PV."
paliers:
  100:
    phases:
      - id: ouverture
        titre: "Ouverture"
        note: "Étoile terrestre posée avant le combat."
        source: "https://…"          # obligatoire, voir plus bas
        avant: [Étoile terrestre]
        pas:
          - {gcd: Malfaisance en chute, entre: [Vitesse de la lumière]}
          - {gcd: Conjonction supérieure III, entre: [Divination, La Balance]}
      - id: rafale
        titre: "Toutes les 2 minutes"
        pas: […]
```

### Ce qui compte comme source d'une rotation

Décidé le 2026-12-28. Le champ `source` d'une phase désigne ce sur quoi elle s'appuie : l'adresse d'un guide, ou l'identifiant d'une note de la base. Trois cas sont admis :

- **séquence publiée** : l'ordre est donné tel quel par la source ;
- **séquence composée** : l'ordre est rédigé à partir de priorités sourcées (« Divination à chaque recharge », « garder La Balance pour Divination ») ;
- **séquence dérivée** : celle d'un palier bas, obtenue en retirant du niveau 100 les sorts pas encore appris et en appliquant le tableau « par palier » de la note de rotation.

La fiche dit lequel (`nature: publiee | composee | derivee`). Une frise composée ou dérivée est étiquetée `[R]` et porte à l'écran la mention « ordre conseillé, d'après … ». Les six paliers de l'Astromancien ont une rotation.

### Sorts de l'aide-mémoire, sorts de la page

Décidé le 2026-12-28. La page du job montre **toutes** les actions apprises au palier, y compris les actions de rôle. L'aide-mémoire ne montre que celles que la fiche retient (environ 25 au niveau 100), pour rester lisible en 1080p. Une action de la fiche peut regrouper plusieurs actions du jeu sous un libellé (« Tirage astral / ombral »). À chaque construction, le générateur **liste** (sans échouer) les actions apprises à un palier et absentes de l'aide-mémoire, pour qu'un oubli se voie.

### Relecture et livraisons

Décidé le 2026-12-28. Deux livraisons :

1. **La mécanique**, avec la fiche de l'Astromancien marquée « brouillon ». Un job en brouillon est construit en local et dans l'aperçu d'une pull request, avec un bandeau « brouillon, non relu », mais **n'est pas publié** : le site en ligne garde pour lui l'affichage actuel.
2. **Le contenu** : le propriétaire relit les textes et les rotations de l'Astromancien, les corrections sont faites, la marque « brouillon » est retirée, et le job est publié.

### Contrôles à la construction

Le générateur ajoute pour chaque action l'identifiant, le niveau, le type, la recharge, l'incantation et l'icône, et **refuse de construire** si :

- une action nommée n'existe pas dans les données du jeu pour ce job ou son rôle ;
- une action d'une phase n'est pas apprise au palier où elle figure ;
- une action d'une phase n'a pas d'entrée dans `actions` (donc pas de description) ;
- une phase n'a pas de `source` ou de `nature`, ou une fiche pas de `sources`.

Une action est affichée à un palier si son niveau d'apprentissage est inférieur ou égal au palier. Quand une action en remplace une autre (Malfaisance → Malfaisance en chute), seule la plus récente apprise au palier est affichée ; la fiche déclare ces filiations si les données du jeu ne suffisent pas à les déduire.

### L'aide-mémoire plein écran

Maquette validée le 2026-12-28 (vue « 1 », sorts par famille puis par priorité) :

```
┌──────────────────────────────────────────────────────────────────────────────────────┐
│ Astromancien  Soigneur                                   [50][60][70][80][90][100]  │
├───────────────────────────────────────────────────┬──────────────────────────────────┤
│ OUVERTURE                                         │ TOUTES LES 2 MINUTES             │
│      ▫   ▫▫   ▫▫   ▫▫          ← entre deux GCD   │    ▫▫   ▫▫                       │
│ ▫ │ ■   ■    ■    ■    ■   ■   ← GCD              │  ■    ■    ■                     │
├──────────────┬──────────────┬──────────────┬──────────────┬────────────────────────┤
│ DÉGÂTS       │ SOIGNER UNE  │ SOIGNER LE   │ CARTES ET    │ UTILITAIRE             │
│              │ CIBLE        │ GROUPE       │ BONUS        │                        │
│ Toujours ─── │ Au bon mom.─ │ Dès que prêt │ Dès que prêt │ Dès que prêt ───       │
│ ■ Nom  [GCD] │ ■ Nom [40 s] │ ■ Nom [60 s] │ ■ Nom [120s] │ ■ Nom [90 s]           │
│   ce que ça  │   …          │ Au bon mom.─ │   …          │ Urgence ───            │
│   fait       │ Urgence ───  │ ■ …          │              │ ■ …                    │
│   quand      │ ■ …          │ Urgence ───  │              │                        │
└──────────────┴──────────────┴──────────────┴──────────────┴────────────────────────┘
```

- **Bandeau du haut** : les frises de rotation du palier. Sur la ligne du bas, les sorts liés au GCD ; décalées au-dessus, entre deux GCD, les actions à glisser entre eux ; à gauche d'un trait, ce qui se lance avant le combat. Une courte légende le rappelle.
- **Cinq colonnes de sorts par famille.** Dans chaque colonne, les sorts sont séparés par priorité, dans cet ordre : « Toujours », « Dès que c'est prêt », « Au bon moment », « Urgence ». Un groupe vide n'est pas affiché.
- **Chaque sort** : icône, nom français, pastille de recharge (« GCD », « 60 s », « carte »…), ce qu'il fait, quand l'utiliser (dans une couleur distincte).
- **Texte ajusté à la place disponible** : la liste des sorts prend la plus grande taille de texte qui tient sans débordement, recalculée quand la fenêtre change de taille ou que le palier change. Le tout tient en une vue en 1920×1080 comme en 2560×1440, sans défilement.
- **Fond sombre**, quel que soit le thème du site : c'est un écran regardé du coin de l'œil à côté du jeu.
- **Sélecteur de palier** en haut à droite.

La maquette de référence (HTML, avec le contenu illustratif de l'Astromancien) est dans le dossier principal du dépôt, hors git : `.superpowers/brainstorm/235969-1798410891/content/aide-memoire-v3.html`, vue 1.

### La page du job

Une page `/jobs/<job>/`, atteinte depuis la carte du job dans `/jobs/`. Elle contient, dans cet ordre :

1. le bouton « Aide-mémoire plein écran » ;
2. le mode d'emploi ;
3. la rotation, phase par phase, en frise, avec sa note ;
4. la liste des sorts, avec le sélecteur de palier.

Sur cette page, où l'on a le temps de lire, chaque sort montre en plus la description officielle de son infobulle, lue dans les données du jeu.

### Les icônes

Même régime que les cartes de zone : un outil les télécharge une fois depuis XIVAPI, les garde dans `data/cache/`, et les copie dans un dossier de `site/public/` ignoré par git. Le navigateur ne contacte jamais XIVAPI. Le `CLAUDE.md` est amendé : l'exception « cartes de zone » devient « cartes de zone et icônes d'actions », aux mêmes conditions (site non commercial, sans publicité ni dons).

## Mes choix (à corriger si besoin)

Ce qui suit n'a pas été décidé par le propriétaire : ce sont mes propositions, avec leur raison.

- **Source de vérité des actions : le cache du jeu.** `tools/cache_jeu.py` est étendu aux tables d'actions (nom, niveau, type, recharge, incantation, icône, description, job) et le site les lit dans `data/cache/`, comme les quêtes. Les CSV de `sources/game/actions-xivapi/` restent des sources de la base et ne sont pas lus par le site. Raison : `task patch` rafraîchit alors les jobs avec le reste après la 8.0.
- **Familles par rôle.** Les colonnes de l'aide-mémoire sont déclarées par rôle (soigneur : dégâts, soigner une cible, soigner le groupe, cartes et bonus, utilitaire ; tank et DPS auront les leurs), entre trois et cinq colonnes. Pour le pilote, seul le jeu du soigneur est écrit.
- **Frise : ce que le schéma prévoit dès maintenant.** Une suite de pas `{gcd, entre}`, un bloc « avant le combat », et un marqueur de répétition (« × 8 », « … »). Les combos à embranchements, les déclenchements aléatoires et les jauges ne sont pas modélisés pour le pilote. Avant de figer le schéma, le constructeur l'essaie sur papier avec la rotation d'un tank et d'un DPS de mêlée tirées de la base (`.kb/game/jobs/paladin/rotation.md`, un DPS au choix) et note ce qui manquerait ; une retouche du code au premier lot suivant est acceptée.
- **Textes selon le palier.** `fait` et `quand` valent pour tous les paliers par défaut ; une action peut donner une variante pour un palier quand la phrase y serait fausse (« Enchaîner avec Signe solaire » n'a pas de sens avant le niveau 100). La description officielle de l'infobulle, qui est celle du niveau 100, n'est affichée sur la page du job qu'au palier 100.
- **Phases de l'aide-mémoire.** Le bandeau montre les phases que la fiche marque pour lui, quatre au plus, et partage sa largeur selon leur longueur ; la page du job les montre toutes. Pour l'Astromancien : ouverture, toutes les 2 minutes, plusieurs ennemis.

- **Mode d'emploi** : quatre à six courts paragraphes titrés, rédigés dans la fiche à partir des notes `carrefour.md`, `specificites.md` et de la « version minimum viable » de `rotation.md` : à quoi sert le job, sa ressource ou sa jauge, la version simple qui suffit en donjon, les erreurs fréquentes. Raison : c'est ce que la base sait déjà dire, et la « version minimum viable » est le cœur du public visé.
- **Palier par défaut** : le plus haut palier inférieur ou égal au niveau du profil du joueur (`site/src/lib/profil.ts`), 100 sans profil ; un joueur sous le niveau 50 voit le palier 50. Le choix manuel est gardé dans le navigateur, par job. Raison : le site connaît déjà le niveau.
- **Les six paliers ne sont pas tous obligatoires pour les jobs suivants** : une fiche peut n'en décrire que certains ; un palier sans rotation reprend la liste des sorts (toujours calculable) et n'affiche pas de frise. Le pilote, lui, décrit les six.
- **Adresse de l'aide-mémoire** : `/jobs/<job>/aide-memoire/`, une page sans en-tête ni pied de site. Le bouton l'ouvre dans un nouvel onglet et demande le plein écran au navigateur ; une touche ou un bouton discret permet d'y entrer et d'en sortir. Raison : un onglet se déplace sur le second écran, une fenêtre modale non.
- **Fiabilité visible** : la page du job cite le patch décrit et les guides d'origine de la rotation ; l'aide-mémoire porte une ligne discrète « d'après … , patch 7.58 ». Raison : la règle du dépôt sur les sources tierces.
- **Descriptions officielles** : lues dans la table `ActionTransient` (champ `Description`, `language=fr`) par `tools/cache_jeu.py`. Si le texte contient des balises du jeu, elles sont retirées ; si le résultat est illisible, la description officielle est omise pour ce sort.
- **Cartes de l'Astromancien** : les cartes (La Balance, L'Épieu…) sont des actions comme les autres dans la fiche, bien que le jeu les marque `IsPlayerAction=false` ; le générateur ne les écarte pas. Les traits ne sont pas affichés.
- **Tests** : des tests dans `tools/tests/` pour les quatre refus de construction et pour le filtre par palier ; pas de test de rendu.
- **Ouverture de l'Astromancien** : la base ne contient pas son ordre exact. Le constructeur cherche une séquence publiée (The Balance), la consigne dans `sources/` et dans la note de rotation avec son étiquette, puis l'écrit dans la fiche ; à défaut, il la compose à partir des priorités de la base et la marque `composee`. Les textes, les recharges et l'ordre de la maquette sont illustratifs et ne font pas foi (elle donne par exemple Magie prompte à 40 s, à vérifier dans les données du jeu).

## Laissé au constructeur

- Le découpage du code (composants Astro, fonctions de `site_data.py`, nom et forme du JSON généré, nom de l'outil des icônes et du dossier public).
- La forme exacte du YAML, tant que les quatre refus de construction tiennent.
- La méthode d'ajustement du texte, tant que le résultat tient en une vue aux deux résolutions.
- L'intégration au `Taskfile.yml` (icônes copiées par `task build`, variante stricte pour `task verify` et la publication, comme pour les cartes) et à l'intégration continue.
- La mise à jour de `site/README.md`, du tableau « Organisation » du `CLAUDE.md` et de la page « À propos » si elle décrit ce que le site emprunte au jeu.

## Réussite

- Première livraison : `/jobs/astromancien/` et son aide-mémoire existent en local et en aperçu, en brouillon, avec de vraies icônes, pour les six paliers ; le site en ligne est inchangé pour ce job.
- Seconde livraison : après relecture du propriétaire, l'Astromancien est publié.
- L'aide-mémoire tient en une vue, sans défilement, en 1920×1080 et en 2560×1440, avec un texte qui remplit la place.
- Changer de palier change la liste des sorts et la rotation.
- Une faute de nom d'action dans la fiche fait échouer la construction avec un message qui la désigne.
- Aucun appel réseau à l'exécution ; aucune icône dans git ; `task verify` vert.
- Ajouter un deuxième job ne demande qu'une nouvelle fiche YAML.
