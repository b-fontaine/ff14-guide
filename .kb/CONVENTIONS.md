# Conventions de la base de connaissances FF14

Base destinée aux joueurs occasionnels (« FF14 pour les papas ») et à une IA qui y cherche des réponses.
État du jeu décrit : **patch 7.58** (Dawntrail, niveau max 100), rédigé le **2026-12-06**. Evercold (8.0) sort le 2027-02-23.

## Arborescence

```
sources/            compilations brutes par thème (ce qui a été lu, avec URL et date)
  game/<theme>.md
  api/<theme>.md
.kb/
  game/             notes de jeu
    <domaine>/<slug>.md
    index/<theme>.yaml
  api/              notes techniques
    <domaine>/<slug>.md
    index/<theme>.yaml
  index.yaml        index racine : liste les familles d'index (généré)
```

Domaines de `.kb/game` : `guides`, `extensions`, `roles`, `jobs/<job>`, `artisanat`, `recolte`, `systemes`, `vol`, `reliques`, `instances/<instance>`, `monde`, `glossaire`.
Domaine `instances` : une note `carrefour.md` par instance (donjon, défi, raid) ; la fiche du guide de combat vit dans `tools/instances/<slug>.yaml`, voir `tools/instances/README.md`.
Domaines de `.kb/api` : `donnees`, `personnage`, `editeur`, `synchronisation`.

## Une note = une idée (zettelkasten)

- Une note répond à **une** question. Viser 15 à 60 lignes ; au-delà, découper.
- La note se comprend seule : elle rappelle son contexte en une phrase.
- Les notes se relient par `[[id]]`. Chaque note a au moins un lien entrant et un lien sortant.
- Les notes « carrefour » (`type: carrefour`) ne contiennent que des liens commentés vers les notes d'un sujet.

## Identifiant et fichier

`id` = chemin sous `.kb/` sans extension, avec des points : `.kb/game/jobs/paladin/rotation.md` → `game.jobs.paladin.rotation`.
Slugs en minuscules ASCII, mots séparés par `-`, en français.

## En-tête

```yaml
---
id: game.jobs.paladin.rotation
titre: Paladin — rotation conseillée
type: fiche            # fiche | pas-a-pas | carrefour | reference | glossaire
resume: Une phrase qui répond déjà à la question.
tags: [paladin, tank, rotation]
publics: [reprise, niveau-max]   # essai | reprise | extension | niveau-max | enfants | tous
patch: "7.58"
maj: 2026-12-06
fiabilite: R           # étiquette dominante de la note
perime_apres: 2027-02-19   # facultatif : tout ce que la 8.0 rendra faux
sources:
  - sources/game/jobs-tanks.md#paladin
  - https://fr.finalfantasyxiv.com/jobguide/paladin/
liens: [game.roles.tank, game.jobs.paladin.competences]
---
```

`liens` reprend tous les `[[id]]` du corps.

## Étiquettes de fiabilité (à propager fait par fait)

| Étiquette | Signification |
|---|---|
| `[O]` | Source officielle Square Enix lue (Guide des jobs FR, Lodestone, notes de patch) |
| `[R]` | Source tierce de référence (The Balance, Icy Veins, Console Games Wiki, Gamer Escape, presse) |
| `[V]` | Recoupé par au moins deux sources indépendantes |
| `[M]` | Connaissance du modèle, non revérifiée : à vérifier avant d'en faire un fait |
| `[?]` | Incertain ou sources divergentes : ne pas présenter comme un fait |

Une coordonnée, un nom de quête, un PNJ ou un prix sans source lue porte `[M]` ou `[?]`. Ne jamais inventer.

## Langue et noms

- Français. Noms d'actions : **français officiel** suivi de l'anglais en italique, ex. Combat acharné (*Fight or Flight*).
- Quêtes, PNJ, donjons : nom français si connu de source, sinon anglais (forme des bases de données), jamais traduit à la main.
- Coordonnées : `X:7.3 Y:6.0`.
- Ton : on parle à un parent qui joue une heure le soir. Pas de jargon de raid sans l'expliquer ; renvoyer au glossaire.
- Pas de spoiler d'histoire : un nom révélateur est marqué `SPOILER`.

## Index YAML

Beaucoup de petits fichiers (au plus ~40 entrées chacun), un par thème ou par question type.

```yaml
theme: paladin
titre: Paladin
description: Tout ce qui concerne le job Paladin.
mots_cles: [paladin, PLD, tank, gladiateur]
questions:
  - Comment débloquer le Paladin ?
  - Quelle rotation jouer en Paladin ?
notes:
  - id: game.jobs.paladin.rotation
    chemin: .kb/game/jobs/paladin/rotation.md
    resume: Rotation mono-cible, rafale de 60 s, adaptation par niveau.
voir_aussi: [roles-tank, materias]
```

`voir_aussi` cite d'autres index par leur `theme`. Le nom du fichier commence par sa famille (`job-`, `systeme-`, `vol-`…).
`tools/kb_index.py` génère `.kb/<base>/familles/<famille>.yaml` (la liste des index d'une famille) et `.kb/index.yaml` (la liste des familles) : ne pas les éditer à la main.

## Sources

Chaque fichier de `sources/` compile ce qui a été lu sur un thème : pour chaque source, URL, date de consultation, patch couvert, puis les faits extraits (reformulés, sans recopier de longs passages). Les notes pointent vers ces fichiers par ancre.

## Validation

`uv run tools/kb_check.py` vérifie en-têtes, identifiants, liens `[[...]]`, sources locales et couverture des index.

## Carrefours

Chaque sujet a un dossier et une note `carrefour.md` dont l'identifiant est fixé par `.kb/registre-carrefours.yaml`
(`game.jobs.paladin.carrefour` → `.kb/game/jobs/paladin/carrefour.md`). Les autres notes du sujet vivent dans le même dossier.
Une note ne lie que des notes de son propre lot ou des carrefours du registre.

## Rédiger un lot

1. Lire ce fichier, le registre, et les passages utiles de `sources/ffxiv-base-de-connaissances.md` et `sources/recherche/`.
2. Rechercher (WebSearch, WebFetch). Sources par ordre de préférence : Guide des jobs et Lodestone FR (`fr.finalfantasyxiv.com`),
   notes de patch, The Balance, Console Games Wiki (`ffxiv.consolegameswiki.com`), Gamer Escape, Icy Veins (souvent illisible par fetch).
   Vérifier le patch de chaque page ; écarter ce qui est antérieur à 7.0 pour les rotations.
   Noms français officiels, niveaux, PNJ, coordonnées : lire les données du jeu dans XIVAPI v2 (`language=fr`), pas un wiki.
   Lire le Console Games Wiki avec `curl` : WebFetch tronque à 100 000 caractères et résume. Icy Veins renvoie 403.
   Guide officiel des métiers : `fr.finalfantasyxiv.com/crafting_gathering_guide/<métier>/` (`/jobguide/` ne vaut que pour les jobs de combat).
   Coordonnées : arrondir au dixième le plus proche, ne jamais tronquer. Pas de remplacement global d'un nom sans relire chaque occurrence.
3. Écrire `sources/<base>/<lot>.md` : sources lues (URL, date, patch) et faits extraits, avec ancres par sujet.
4. Écrire les notes : un carrefour par sujet du lot, puis les notes atomiques qu'il relie.
5. Écrire les index du lot dans `.kb/<base>/index/` : un par sujet, plus un par question transversale si utile.
   Ne pas toucher à `.kb/index.yaml`.
6. Lancer `uv run tools/kb_check.py` et corriger toutes les erreurs portant sur les fichiers du lot
   (les erreurs « lien vers note inexistante » visant un carrefour d'un autre lot sont attendues).
7. Ne pas commiter. Ne modifier aucun fichier hors du lot.

Ne jamais inventer une coordonnée, un PNJ, un nom de quête, un prix ou un nom français : sans source lue, étiqueter `[M]` ou `[?]`,
ou écrire « non vérifié ». Mieux vaut une note courte et sûre qu'une note complète et fausse.
