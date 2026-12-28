---
id: game.systemes.cartes-aux-tresors.dechiffrer-et-creuser
titre: "Déchiffrer, localiser et creuser une carte"
type: pas-a-pas
resume: "Déchiffrer la carte, trouver la zone sur la carte du monde, creuser (excavation), battre les monstres gardiens, ouvrir le coffre."
tags: ["cartes-aux-tresors", "dechiffrer", "creuser", "coffre", "pas-a-pas"]
publics: ["reprise", "extension", "tous"]
patch: "7.58"
maj: 2026-12-29
fiabilite: R
sources:
  - sources/game/systemes-c.md#cartes-aux-tresors
  - sources/game/audit-systemes.md
liens: ["game.systemes.cartes-aux-tresors.grades-de-cartes", "game.systemes.cartes-aux-tresors.gains-et-groupe", "game.systemes.cartes-aux-tresors.carrefour"]
---

Déroulé d'une chasse au trésor `[R]`.

1. **Déchiffrer** : utiliser l'action « Déchiffrage » (*Decipher*) sur la vieille carte ; elle devient un objet clé (une seule carte déchiffrée à la fois) `[O]`.
2. **Localiser** : ouvrir la carte déchiffrée ; elle donne la zone générale. Comparer à la carte du monde pour trouver l'endroit.
3. **Creuser** : sur place, utiliser l'action « Excavation » (*Dig*) : un coffre piégé apparaît `[O]`.
4. **Piège** : l'ouvrir déclenche un piège qui attire un ou plusieurs monstres (icône spéciale). Les battre dans le temps imparti ; sinon le coffre disparaît et la carte est perdue.
5. **Butin** : ouvrir le coffre. Chaque membre du groupe reçoit sa part ; XP, gils et mémoquartz sont répartis entre eux.

## Précautions `[R]`
- La carte est perdue dès que le piège est déclenché.
- On peut garder jusqu'à 3 copies d'un type : 1 déchiffrée, 1 dans l'inventaire, 1 dans la sacoche chocobo (*Chocobo Saddlebag*).
- Le niveau conseillé dépend du grade (voir [[game.systemes.cartes-aux-tresors.grades-de-cartes]]).

Voir aussi : [[game.systemes.cartes-aux-tresors.gains-et-groupe]], [[game.systemes.cartes-aux-tresors.carrefour]].
