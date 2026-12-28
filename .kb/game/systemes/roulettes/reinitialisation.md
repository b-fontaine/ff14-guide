---
id: game.systemes.roulettes.reinitialisation
titre: "Quand les missions aléatoires se remettent à zéro"
type: fiche
resume: "Les missions aléatoires se réinitialisent chaque jour à 15:00 UTC (16 h ou 17 h à Paris) ; les rendez-vous hebdomadaires le mardi à 08:00 UTC."
tags: ["reset", "heure", "roulettes", "quotidien", "hebdomadaire"]
publics: ["tous"]
patch: "7.58"
maj: 2026-12-29
fiabilite: V
sources:
  - sources/game/systemes-c.md#roulettes
  - sources/game/audit-systemes.md
liens: ["game.systemes.chasse.contrats-et-rangs", "game.systemes.carnets-hebdomadaires.carrefour", "game.systemes.roulettes.recompenses-quotidiennes", "game.systemes.gold-saucer.carrefour", "game.systemes.roulettes.carrefour"]
---

Les récompenses quotidiennes et hebdomadaires ne sont pas à minuit : voici les heures de bascule.

## Quotidien : missions aléatoires, contrats de chasse, etc.
- 15:00 UTC (GMT) `[V]` (Console Games Wiki et dossier interne). En France : 16 h (heure d'hiver) ou 17 h (heure d'été) `[M]`.
- À ce moment les missions aléatoires redonnent leur bonus quotidien.
- Les contrats de chasse quotidiens se renouvellent à la même heure (15:00 UTC) `[R]` : voir [[game.systemes.chasse.contrats-et-rangs]].

## Hebdomadaire
- Mardi, 08:00 UTC (soit 9 h ou 10 h à Paris `[M]`) : Aventures imaginaires de Khloe (*Wondrous Tails*) (nouveau carnet), Carnet d'objectifs (*Challenge Log*), contrats d'élite hebdomadaires `[R]` : voir [[game.systemes.carnets-hebdomadaires.carrefour]] ; les limites de butin de raids se renouvellent aussi à cette heure `[R]`.
- Méga Cactpot (*Jumbo Cactpot*) : tirage le samedi ; l'heure européenne n'est pas confirmée `[?]` (voir [[game.systemes.gold-saucer.carrefour]]).

## Conseil
Planifier son soir : si le reset tombe pendant la séance (16 h ou 17 h), attendre l'heure pour lancer la mission aléatoire « du lendemain » plutôt que de la gaspiller la veille.

Voir aussi : [[game.systemes.roulettes.recompenses-quotidiennes]], [[game.systemes.roulettes.carrefour]].
