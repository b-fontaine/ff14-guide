# Fiches d'instance

Une fiche `tools/instances/<slug>.yaml` est la partie éditoriale d'un guide de donjon, de défi ou de raid : comment le débloquer, par où passer, quels boss, quelles phases de combat et que faire à chacune. `tools/instances.py` lit les fiches (`lire`, `chemins_fiches`) et les valide (`valider`). Les noms, niveaux, PNJ, lieux et coordonnées des quêtes viennent des données du jeu, pas de la fiche.

## Format d'une fiche

Les positions sont des pourcentages (0 à 100) : de l'image de la carte pour `trajet` et `salle`, du recadrage de la salle pour `schema`.

```yaml
brouillon: true                   # tant que le propriétaire n'a pas relu
slug: cratere-des-tisons          # = nom du fichier sans extension
type: defi                        # donjon | defi | raid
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
        salle: {x: 50.0, y: 50.0, cote: 9.3}   # facultatif : centre et côté du recadrage carré ; cote ≥ 8
                                  # salle.carte, facultatif : la carte d'un autre étage pour ce recadrage
        point: 11                 # facultatif (donjons) : indice dans trajet.points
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
    consignes:                    # les trois rôles, ou « tous » seul
      tank: {long: "…", court: "…"}
      soin: {long: "…", court: "…"}
      dps:  {long: "…", court: "…"}
```

Les phases sont définies une fois, sous `phases`, et citées par leur identifiant : un boss peut les partager avec une autre difficulté.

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
- `brouillon`, s'il est présent, est un booléen.

## Ce que `assembler` produit

`assembler` (dans `tools/instances.py`, appelé par `tools/site_data.py`) joint une fiche validée aux données du jeu (missions de `data/cache/missions.json`, quêtes de déblocage prêtes à afficher, coches du parcours, chapitre d'épopée) et produit son entrée de `site/src/data/instances.json`. Une `carte` d'étage n'est acceptée que si elle est du même territoire que la carte du jeu (même préfixe avant `/`) ; sinon elle est ignorée, avec un avertissement. Une difficulté dont la mission est inconnue du jeu est omise, avec un avertissement ; une fiche dont aucune difficulté n'est connue n'est pas produite.

## `brouillon`

`brouillon: true` marque une fiche que le propriétaire n'a pas relue : elle se valide comme les autres mais n'est pas publiée tant que le champ est là. Le retirer (ou le mettre à `false`) est le geste de publication.
