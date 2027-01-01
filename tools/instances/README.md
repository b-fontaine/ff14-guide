# Fiches d'instance

Une fiche `tools/instances/<slug>.yaml` est la partie éditoriale d'un guide de donjon, de défi ou de raid : comment le débloquer, par où passer, quels boss, quelles phases de combat et que faire à chacune. `tools/instances.py` lit les fiches (`lire`, `chemins_fiches`) et les valide (`valider`). Les noms, niveaux, PNJ, lieux et coordonnées des quêtes viennent des données du jeu, pas de la fiche.

## Format d'une fiche

Les positions sont des pourcentages (0 à 100) : de l'image de la carte pour `trajet` et `salle`, du recadrage de la salle pour `schema`.

```yaml
brouillon: true                   # tant que le propriétaire n'a pas relu
slug: cratere-des-tisons          # = nom du fichier sans extension
type: defi                        # donjon | defi | raid
titre_revelateur: false           # facultatif ; true = le nom de la mission dévoile l'histoire (voir « Noms qui dévoilent l'histoire »)
patch: "7.58"
maj: 2026-12-30
difficultes:                      # ordre = ordre d'affichage ; la première est la référence
  normal:                         # normal | brutal | extreme | irreel | sadique
    mission: 56                   # row_id de ContentFinderCondition
    renforts: true                # facultatif
    autre_instance: false         # facultatif ; true = rien de commun avec la première difficulté
    carte: "w1d1/03"              # facultatif : carte d'un étage, à la place de celle que le jeu donne à la mission
    deblocage:                    # étapes dans l'ordre, chacune « quete » ou « texte »
      - {texte: "…", fiab: R, source: "sources/game/instances-lot-1.md#tisons"}
      - {quete: 66584}            # row_id de Quest : nom, PNJ, lieu, coordonnées viennent du jeu
    trajet:                       # facultatif (donjons)
      points: [[90.0, 15.5], [77.9, 19.3]]
      consignes: {tank: "…", soin: "…", dps: "…", tous: "…"}   # chaque clé facultative
      fiab: R
      source: "sources/game/instances-lot-1.md#sastasha"
    boss:
      - id: ifrit
        nom: {fr: "Ifrit", en: "Ifrit"}
        revelateur: false         # facultatif ; true = le nom de ce boss dévoile l'histoire
        salle: {x: 50.0, y: 50.0, cote: 9.3}   # facultatif : centre et côté du recadrage carré ; cote ≥ 8
                                  # salle.carte, facultatif : la carte d'un autre étage pour ce recadrage
        point: 11                 # facultatif (donjons) : indice dans trajet.points
        passage: false            # facultatif ; true = rencontre sans boss (voir « Passages sans boss »)
        phases: [souffle, eruption, clou]       # ou : parties: [{titre: "…", phases: […]}]
phases:
  souffle:
    titre: "Le souffle"
    quand: "Dès le début"
    fiab: R
    source: "sources/game/instances-lot-1.md#tisons"
    schema:
      boss: {x: 50, y: 40}
      dangers:                    # forme : cercle | cone | bande | anneau
        - {forme: cone, x: 50, y: 40, angle: 0, ouverture: 70, rayon: 35}   # angle 0 = nord, sens horaire
        - {forme: cercle, x: 60, y: 60, r: 8}
        - {forme: bande, x1: 50, y1: 5, x2: 50, y2: 95, largeur: 18}
        - {forme: anneau, x: 50, y: 50, r_int: 15, r_ext: 40}
      surs: [{x: 20, y: 50, r: 10}]
      objets: [{x: 50, y: 80, etiquette: "clou"}]
      fleches: [[45, 55, 50, 75]]
      roles: {tank: [[50, 28]], soin: [[70, 58]], dps: [[45, 55], [55, 55]]}
      equipes: {A: [[12, 24]], B: [[12, 49]], C: [[12, 74]]}   # facultatif (raid en alliance) : places des équipes
    consignes:                    # les trois rôles, ou « tous » seul
      tank: {long: "…", court: "…"}
      soin: {long: "…", court: "…"}
      dps:  {long: "…", court: "…"}
    equipes:                      # facultatif (raid en alliance) : la tâche propre à chaque équipe, les trois ou rien
      A: {long: "Prenez le couloir de gauche.", court: "couloir de gauche"}
      B: {long: "Prenez le couloir du milieu.", court: "couloir du milieu"}
      C: {long: "Prenez le couloir de droite.", court: "couloir de droite"}
```

Les phases sont définies une fois, sous `phases`, et citées par leur identifiant : un boss peut les partager avec une autre difficulté.

## Raids en alliance (24 joueurs)

Un raid en alliance réunit trois équipes de 8, nommées A, B et C par le jeu. Rien n'est à écrire dans la fiche pour le dire : l'effectif vient des données du jeu (`joueurs` = effectif d'une équipe × `equipes`, le nombre d'équipes de la mission), et la page affiche « 24 joueurs (3 équipes de 8) ». Trois champs facultatifs servent à ces raids ; une fiche qui ne s'en sert pas ne change pas.

- **Consignes par équipe** : `equipes`, dans une phase, à côté de `consignes`. À n'écrire que pour une phase où les équipes n'ont pas la même tâche (un couloir, un ennemi, une dalle par équipe, un ordre de passage). Les consignes par rôle restent obligatoires et disent ce qui vaut pour tous ; `equipes` ne dit que ce qui change d'une équipe à l'autre, sans le répéter dans le texte des rôles. La page montre les trois équipes à la fois, sous la consigne du rôle (« Selon votre équipe » en vue Lire, trois lignes A, B, C en vue Rappel) : il n'y a pas de réglage d'équipe, parce qu'un joueur ne connaît sa lettre qu'une fois entré et qu'elle change à chaque passage.
- **Places des équipes dans un schéma** : `schema.equipes`, des losanges marqués A, B, C, distincts des jetons ronds des rôles (T, S, D). On peut n'y placer que les équipes qu'une source situe. Ne plus écrire les équipes en `objets` étiquetés « A », « B », « C ».
- **Repère du boss** : dans une mission à plusieurs équipes, `schema.boss` s'affiche avec une couronne au lieu de la lettre « B », qui serait prise pour l'équipe B. C'est automatique (nombre d'équipes de la mission) ; les missions à 4 et à 8 gardent la lettre.

## Passages sans boss

Une rencontre qui n'est pas un boss (une salle d'ennemis, un couloir à mécanique entre deux boss) se décrit comme une entrée de la liste `boss`, avec `passage: true`. Son `nom` est alors celui du lieu ou de la rencontre (« le couloir des Lamentations »), pas celui d'un ennemi ; `salle`, `point`, `phases` et `parties` s'emploient comme pour un boss. La page la numérote à sa place dans l'ordre du parcours, la marque « Passage sans boss », et ne parle ni de « sa salle » ni de « ce boss » ; la carte annonce des « étapes » au lieu de « boss » dès qu'une fiche a un passage.

## Noms qui dévoilent l'histoire

Deux champs facultatifs, indépendants ; une fiche qui ne s'en sert pas ne change pas.

```yaml
titre_revelateur: true            # en tête de fiche : le nom de la mission, dans toutes ses difficultés
# …
      - id: dernier
        nom: {fr: "…", en: "…"}
        revelateur: true          # sous le nom du boss, à répéter dans chaque difficulté où il paraît
```

- **Ce que voit le joueur.** « Défi de niveau 100 (nom masqué) » à la place du titre, « Dernier boss (nom masqué) » à la place du boss, avec un bouton « Afficher le nom » (« Afficher les noms » quand la fiche en masque plusieurs). Le choix vaut pour toute la fiche, il est retenu dans le navigateur, et le même bouton, dans la fiche et au sommaire, remasque. Sur les autres pages, le nom masqué est lui-même un bouton qui l'affiche ; on le remasque depuis la fiche ou le sommaire. Les textes alternatifs et les légendes de carte restent neutres même une fois le nom affiché.
- **Affiché d'office** quand le profil du joueur est réglé et qu'il a dépassé le chapitre d'épopée que demande la première difficulté (`ouverture.chapitre`, calculé). Le chapitre du profil est celui que le joueur est en train de suivre : y être ne suffit pas. Un nom du dernier chapitre connu du site n'est donc jamais affiché d'office, ni celui d'une fiche dont le chapitre est inconnu. Sans profil réglé, tout est masqué.
- **Partout sur le site.** À la construction, chaque page est relue (`site/src/middleware.ts`, `site/src/lib/noms.ts`) : le nom français ou anglais y est remplacé dans les textes, les attributs et le titre de l'onglet, y compris dans les consignes de la fiche, sur les autres fiches, le parcours, « Ce soir » et les notes. Dans une phrase, il devient « [nom masqué] ». Un titre marqué emporte aussi le nom des quêtes de `deblocage`, mais seulement là où ce nom est seul, entre guillemets ou entre parenthèses, pour ne pas masquer des mots courants.
- **Seul le nom entier est reconnu** (article et difficulté entre parenthèses mis à part). Un surnom ou un seul mot du nom resterait lisible : `assembler` avertit quand un texte de la fiche en cite un mot à majuscule ; écrire alors « le boss ». Un nom coupé par une mise en forme (un mot en gras au milieu) n'est pas reconnu non plus : la construction l'affiche en `AVERT`. Les autres indices (titre d'une phase, nom d'une attaque, PNJ d'une quête) sont à relire soi-même.
- **Un nom d'un seul mot sans majuscule** (« gardien ») n'est masqué que dans la page de sa fiche : ailleurs, ce peut être un mot ordinaire. Un mot à majuscule, lui, est masqué partout : marquer « Titan » masquerait aussi le nom du sort « Invocation Titan ».
- **Un nom marqué par plusieurs fiches** suit, dans la page de chacune, le choix fait pour elle ; ailleurs, celui de la fiche du chapitre le plus tardif.
- **Ce qui ne peut pas être masqué** : l'adresse de la page, qui contient le `slug`. Pour une mission révélatrice, choisir un `slug` neutre dès la création de la fiche. Le nom reste aussi dans le code source de la page, caché, comme dans les collections.
- Un boss que la fiche ne nomme pas (« Le boss ») n'a rien à masquer : `valider` refuse `revelateur` dans ce cas.

## Ce que `valider` contrôle

Chaque message commence par l'endroit (`phase souffle : …`, `normal / boss ifrit : …`). `valider` ne lit ni le réseau ni `data/` ; la vérification des sources passe par la fonction `ancre_existe` qu'on lui donne (`ancres_des_sources(racine)` pour les vraies sources).

- `slug` égal au nom du fichier ; `type` parmi `donjon`, `defi`, `raid` ; `patch` et `maj` présents.
- Les clés de `difficultes` sont parmi `normal`, `brutal`, `extreme`, `irreel`, `sadique`. Chaque difficulté a une `mission` entière et au moins un boss.
- Une étape de `deblocage` est soit `{quete}` (un entier), soit `{texte, fiab, source}`.
- `fiab` vaut `O` (officiel), `R` (source tierce), `V` (recoupé), `M` (non revérifié) ou `?` (incertain). Une `source` est de la forme `sources/….md#ancre` et l'ancre doit exister, avec la même règle que `kb_check.py`.
- Toutes les positions sont des nombres entre 0 et 100 inclus. Un danger porte les champs de sa forme ; une forme inconnue est refusée.
- `salle` est facultative : un boss qu'aucune source ne situe n'en a pas (pas de recadrage, schémas sans fond). Présente, elle est `{x, y, cote}` et `salle.cote` vaut 8 au moins : en dessous, le recadrage est trop serré pour qu'on s'y reconnaisse. Le carré doit tenir dans l'image : `x` et `y` restent à `cote / 2` au moins des bords (0 et 100).
- `carte` (d'une difficulté ou d'une `salle`) est facultatif : un identifiant de carte de la forme `w1d1/03`. Il sert aux donjons à plusieurs étages, dont le jeu ne donne à la mission que la carte du premier : `carte` d'une difficulté remplace cette carte pour le trajet et les salles, `salle.carte` pour le recadrage d'un seul boss. Les positions sont alors des pourcentages de cette carte-là.
- `point` d'un boss est un indice de `trajet.points`.
- L'`id` d'un boss et chaque identifiant de phase cité sont des textes.
- Un boss a soit `phases`, soit `parties`, jamais les deux. Une liste de phases (boss ou partie) en compte 8 au plus : au-delà, découper en `parties`.
- Chaque phase citée est définie, et chaque phase définie est citée par un boss (pas de phase orpheline).
- `consignes` : les trois rôles `tank`, `soin`, `dps`, ou `tous` seul. Chacun a un `long` et un `court` ; le `court` tient en 40 caractères (affichage de la vue Rappel).
- `equipes` d'une phase est facultatif. Présent, il porte les trois équipes `A`, `B` et `C`, sans autre clé ; chacune a un `long` et un `court`, et ce `court` tient en 30 caractères (trois lignes de plus dans la vignette de la vue Rappel).
- `schema.equipes` est facultatif : un dictionnaire dont les clés sont parmi `A`, `B`, `C`, chacune une liste de positions `[x, y]`.
- `passage` d'un boss, s'il est présent, est un booléen.
- `brouillon` et `titre_revelateur`, s'ils sont présents, sont des booléens ; `revelateur` d'un boss aussi, et il est refusé sur un boss nommé « Boss » ou « Le boss ».

## Ce que `assembler` produit

`assembler` (dans `tools/instances.py`, appelé par `tools/site_data.py`) joint une fiche validée aux données du jeu (missions de `data/cache/missions.json`, quêtes de déblocage prêtes à afficher, coches du parcours, chapitre d'épopée) et produit son entrée de `site/src/data/instances.json`. Une `carte` d'étage n'est acceptée que si elle est du même territoire que la carte du jeu (même préfixe avant `/`) ; sinon elle est ignorée, avec un avertissement. Une difficulté dont la mission est inconnue du jeu est omise, avec un avertissement ; une fiche dont aucune difficulté n'est connue n'est pas produite. Chaque difficulté porte `joueurs` (effectif total) et `equipes` (nombre d'équipes), lus dans `missions.json` ; une phase qui a des consignes ou des places d'équipe dans une mission à une seule équipe donne un avertissement.

## `brouillon`

`brouillon: true` marque une fiche que le propriétaire n'a pas relue : elle se valide comme les autres mais n'est pas publiée tant que le champ est là. Le retirer (ou le mettre à `false`) est le geste de publication.
