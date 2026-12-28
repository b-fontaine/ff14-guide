---
id: game.systemes.mascottes.ce-que-c-est
titre: 'Mascottes : ce que c''est'
type: fiche
resume: Une mascotte est un compagnon décoratif invoqué dans le monde ouvert, une à la fois ; elle ne change pas la force du personnage.
tags:
- mascotte
- minion
- collection
publics:
- tous
- enfants
fiabilite: R
perime_apres: '2027-02-19'
sources:
- sources/game/complements.md#mascottes
- sources/game/audit-systemes.md
maj: '2026-12-29'
patch: '7.58'
liens:
- api.donnees.xivapi.exemples-recette-monture-mascotte-courant
- api.personnage.collections.ffxiv-collect-api
- api.personnage.lodestone-scraping.carrefour
- game.systemes.chasse.carrefour
- game.systemes.gold-saucer.verminion-et-mahjong
- game.systemes.mascottes.carrefour
- game.systemes.mascottes.ou-en-obtenir-facilement
- game.systemes.mascottes.par-mode-d-obtention
---
Contexte : les mascottes (*minions*) sont de petits compagnons décoratifs de Final Fantasy XIV ; cette note fait partie du sujet [[game.systemes.mascottes.carrefour]].

## En une phrase
Une mascotte est un petit animal ou personnage qui trotte derrière vous : elle ne change rien à la force de votre personnage `[R]`. Elles existent depuis A Realm Reborn (2.0) `[R]`.

## Comment ça marche
- **Obtenir** : on utilise l'objet « mascotte » correspondant ; elle est alors débloquée pour de bon sur le personnage `[R]`.
- **Invoquer** : depuis l'« Encyclopédie des mascottes » (*Minion Guide*) du menu Personnage `[O]` ; une seule mascotte à la fois `[R]`.
- **Où** : seulement dans le monde ouvert, jamais dans une zone instanciée (donjon, défi...) `[R]`. Pas non plus en monture ni avec un accessoire de mode (*Fashion Accessory*) `[R]`.
- **Comportement** : « indépendante » (suit et se promène quand on s'arrête), « obéissante » (suit et reste près de vous) ou « immobile » (reste sur place et disparaît quand on s'éloigne) `[R]`.
- **Petites mises en scène** : certaines mascottes réagissent à celles des autres joueurs ; le bébé chacal (*Wolf Pup*) et le joli coeurl (*Coeurl Kitten*) se chamaillent, par exemple `[R]`.

## Ce qu'elles font quand même
- Quelques-unes servent à faire apparaître des marques d'élite de la chasse (*Elite Marks*) `[R]` : [[game.systemes.chasse.carrefour]].
- Au Gold Saucer, elles servent de pions dans le jeu de plateau Choc des mascottes (*Lord of Verminion*, patch 3.1) `[R]` : [[game.systemes.gold-saucer.verminion-et-mahjong]].

## Combien y en a-t-il
La liste de Console Games Wiki compte **587 mascottes** ; 539 peuvent encore s'obtenir et 48 ne le peuvent plus ; parmi les 539, 52 passent par la boutique en ligne `[R]` (comptage de la page lue le 2026-12-06, patch 7.58). Où en obtenir : [[game.systemes.mascottes.ou-en-obtenir-facilement]] et [[game.systemes.mascottes.par-mode-d-obtention]].

## Pour un développeur
Le jeu les range dans la feuille `Companion` (nom dans `Singular`) : [[api.donnees.xivapi.exemples-recette-monture-mascotte-courant]]. FFXIV Collect expose `/api/minions` : [[api.personnage.collections.ffxiv-collect-api]]. La page `/minion/` du Lodestone n'existe pas si le personnage n'en a aucune : [[api.personnage.lodestone-scraping.carrefour]].
