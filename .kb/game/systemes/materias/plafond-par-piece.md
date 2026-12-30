---
id: game.systemes.materias.plafond-par-piece
titre: "Matérias : le plafond par pièce"
type: fiche
resume: "Chaque pièce a un maximum par statistique ; au-delà, la valeur passe au rouge au sertissage et le surplus est perdu. Matérias XI : +18, XII : +54."
tags: [materias, plafond, sertissage, overcap, budget, grades]
publics: [niveau-max, tous]
patch: "7.58"
maj: 2026-12-30
fiabilite: R
perime_apres: 2027-02-19
sources:
  - sources/game/equipement.md#materia
  - https://ffxiv.consolegameswiki.com/wiki/Materia
liens: [game.systemes.materias.carrefour, game.systemes.materias.bases, game.systemes.materias.sertissage-avance, game.roles.tank.statistiques]
---

Contexte : sertir une matéria ajoute des points à une statistique de la pièce ([[game.systemes.materias.bases]]). Mais une pièce ne peut pas tout recevoir.

**Un maximum par statistique et par pièce.** Chaque pièce a un maximum pour chaque sous-statistique, qui dépend de son type et de son niveau d'objet ; ce maximum est compté séparément pour chaque statistique. `[R]` (Console Games Wiki, *Materia*, relu le 2026-12-30)

**La valeur en rouge.** Dans la fenêtre de sertissage, une valeur qui passe au rouge signale que tout ou partie de la matéria choisie n'aura aucun effet : la statistique a atteint son maximum sur cette pièce. `[R]` (Console Games Wiki, *Materia*, relu le 2026-12-30)

**Pourquoi ça arrive souvent.** La plupart des pièces portent deux sous-statistiques, dont une déjà à son maximum : y sertir la même statistique ne sert à rien. On complète la seconde, ou on en ajoute une autre. `[R]` (Console Games Wiki, *Materia*). C'est le sens du « sauf dépassement » des guides de tank : Critique partout, sauf si elle passe au rouge `[R]` (The Balance, Paladin et Chevalier noir, relus le 2026-12-30).

**Les valeurs actuelles.** Matérias de combat de grade XI : +18 ; grade XII : +54, les mêmes pour chaque statistique (Critique, Coups nets, Détermination, Vivacité, Célérité, Ténacité, Piété). Les deux grades vont sur l'équipement de niveau 91 à 100 (niveau d'objet 690 et plus) ; le XII ne va que dans la première case de sertissage avancé. `[R]` (Console Games Wiki, *Materia*, relu le 2026-12-30). Sertissage avancé : [[game.systemes.materias.sertissage-avance]].

**Conseil.** Regarder le chiffre avant de valider : s'il est rouge, choisir une autre statistique. `[M]`

**En donjon synchronisé** sous le niveau d'objet de la pièce, les matérias serties sont désactivées. `[R]`

Valeurs propres à Dawntrail : la 8.0 ajoutera d'autres grades `[M]`. Rôle : [[game.roles.tank.statistiques]]. Sommaire : [[game.systemes.materias.carrefour]].
