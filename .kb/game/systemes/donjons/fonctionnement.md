---
id: game.systemes.donjons.fonctionnement
titre: "Donjons : comment ça marche (groupe, synchro, IL, étiquette)"
type: fiche
resume: "Un donjon se fait à 4 (tank, soigneur, 2 DPS) via l'Outil de mission ; le niveau est synchronisé vers le bas, l'IL requis compte ; on dit bonjour, on ne se dispute pas."
tags: ["donjons", "synchronisation", "item-level", "etiquette", "outil-de-mission"]
publics: ["essai", "reprise", "extension", "niveau-max", "tous"]
patch: "7.58"
maj: 2026-12-29
fiabilite: R
perime_apres: 2027-02-19
sources:
  - sources/game/systemes-c.md#donjons
  - sources/game/audit-systemes.md
liens: ["game.systemes.donjons.carrefour", "game.roles.tank.carrefour", "game.roles.soigneur.carrefour", "game.systemes.roulettes.carrefour", "game.systemes.donjons.renforts-adjuration", "game.systemes.materias.carrefour", "game.glossaire.lexique.carrefour"]
---

Un donjon est une zone fermée, à parcourir à 4 joueurs pour battre plusieurs boss. C'est le contenu de groupe le plus courant du jeu. Cette note explique la mécanique ; les listes se trouvent dans une note par extension (voir [[game.systemes.donjons.carrefour]]).

## Le groupe
- 4 joueurs : 1 tank, 1 soigneur, 2 DPS `[R]`. Presque tous les donjons ont 3 grandes sections (quelques groupes de monstres, puis un boss) `[R]`.
- Pour un enfant ou un joueur qui reprend : le tank et le soigneur sont très demandés, donc les files d'attente sont courtes avec ces rôles (voir [[game.roles.tank.carrefour]], [[game.roles.soigneur.carrefour]]) `[R]`.

## Synchronisation de niveau et d'IL
- Chaque donjon a un niveau minimum : en dessous, on ne peut pas entrer. Au-dessus, le niveau est ramené au niveau maximum du donjon (Sastasha : 15 à 18, donc un job niveau 30 est ramené à 18) `[R]`.
- À partir du niveau 50, un IL (niveau d'objet) moyen minimum est requis. Certains donjons ont aussi un IL de synchro qui plafonne l'équipement `[R]`. Les deux chiffres sont dans les listes par extension.
- Niveau synchronisé = on perd l'accès aux actions de niveau supérieur ; c'est normal.

## Lancer un donjon
1. Ouvrir l'Outil de mission (*Duty Finder*) `[O]`.
2. Choisir le donjon ou une mission aléatoire (voir [[game.systemes.roulettes.carrefour]]) et s'inscrire avec le rôle voulu.
3. Pour une équipe préparée, utiliser la Recherche d'équipe (*Party Finder*) `[O]`. Les réglages « Sans restriction » (*Unrestricted Party*, désynchronisé) et « Niveau d'objet minimum » (*Minimum IL*) ne servent qu'aux anciens donjons ou aux joueurs avancés `[O]`.
4. Un donjon fini peut être revisité librement en Mode exploration (*Explorer Mode*) `[O]`.
5. Un joueur seul peut utiliser les Renforts (*Duty Support*) ou l'Adjuration (*Trust*) : [[game.systemes.donjons.renforts-adjuration]].

## Récompenses
- Depuis la 6.0 les monstres ordinaires ne donnent plus d'XP : elle est versée à la mort des boss et à la fin du donjon `[R]`.
- Donjons de montée de niveau : à la fin, une pièce d'équipement utilisable qu'on n'a pas encore ; au niveau maximum, de l'équipement plus faible que celui des raids, mais sans limite hebdomadaire, plus des matérias de combat (voir [[game.systemes.materias.carrefour]]) `[R]`.
- Limite anti-triche : 100 entrées de donjon par jour `[R]`.

## Étiquette `[R]`
| Rôle | Attendu |
|---|---|
| Tank | Gros pulls si le soigneur suit ; prévenir une première fois |
| Soigneur | Faire des dégâts quand on ne soigne pas ; ne pas sacrifier le groupe pour un DPS qui reste dans les zones |
| DPS | Utiliser les attaques de zone dès 3 cibles ; ne pas attirer les monstres avant le tank |
| Tous | Saluer en entrant, remercier en sortant ; en cas de doute, demander (les joueurs sont en général aimables avec un débutant) |

Vocabulaire : [[game.glossaire.lexique.carrefour]].
