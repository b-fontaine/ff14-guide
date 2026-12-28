---
id: game.systemes.roulettes.recompenses-quotidiennes
titre: "Récompense quotidienne des missions aléatoires"
type: reference
resume: "La première mission aléatoire de chaque catégorie, chaque jour, donne de l'XP (sous le niveau maximum) ou des mémoquartz (au niveau maximum), plus gils et sceaux de compagnie."
tags: ["roulettes", "recompenses", "memoquartz", "xp"]
publics: ["reprise", "extension", "niveau-max", "tous"]
patch: "7.58"
maj: 2026-12-29
fiabilite: R
perime_apres: 2027-02-19
sources:
  - sources/game/systemes-c.md#roulettes
  - sources/game/audit-systemes.md
liens: ["game.systemes.roulettes.bonus-de-role-en-demande", "game.systemes.roulettes.liste-des-roulettes", "game.systemes.roulettes.reinitialisation", "game.systemes.roulettes.carrefour"]
---

Chaque mission aléatoire a une récompense quotidienne, une seule fois par jour et par catégorie `[R]`. Ce qui est versé dépend du niveau du job au moment de l'inscription `[R]`.

## Sous le niveau maximum
- De l'XP bonus (calculée au moment du tirage, selon le niveau du job et du contenu), des gils, des sceaux de compagnie (*Company Seals*) (certaines missions aléatoires) `[R]`.
- Agrégat éruptif inactif (*Cracked Novacluster*) et Agrégat versatile inactif (*Cracked Prismaticluster*) pour « gain de niveaux » et « raids en alliance » en bonus de rôle, seulement à moins de 10 niveaux du maximum `[R]`.
- Les gils et sceaux varient avec le niveau : les valeurs ci-dessous sont celles d'un job niveau 90 `[R]`.

## Au niveau maximum : mémoquartz
| Mission aléatoire | Poétiques | Non plafonnés | Plafonnés | Gils | Sceaux |
|---|---|---|---|---|---|
| Expert | — | 60 | 40 | 7 200 | — |
| Donjons supérieurs | — | 100 | 15 | 7 200 | — |
| Donjons avancés | 100 | 120 | — | 7 050 | — |
| Gain de niveaux | — | 100 | 20 | 7 770 | 839 |
| Défis | — | 60 | 15 | 12 000 | — |
| Épopée | 350 | 100 | 50 | 9 000 | — |
| Raids en alliance | 120 | 120 | 50 | 12 000 | — |
| Raids normaux | 80 | 60 | 20 | 12 000 | — |
| Mentor | — | 30 | 10 | 7 050 | — |
| Opérations de guilde | — | — | — | 1 120 | 530 |

`[R]` (wiki, colonnes « sans plafond » et « plafonné » ; je les lis comme mathématiques et mnémoniques : le plafond hebdomadaire de 900 mnémoniques depuis la 7.56 vient du dossier interne `[R]`). Les mémoquartz de haut niveau ne sont versés qu'aux joueurs de niveau maximum `[R]`.

## Détails
- Le type de mémoquartz change à chaque patch majeur pair (x.0, x.2, x.4) `[R]`.
- Le Challenge quotidien : Front (*Daily Challenge: Frontline*) donne 600 XP JcJ, 1 500 XP de série et 1 000 marques de loup (*Wolf Marks*), hors périmètre `[R]`.
- Piège : on ne gagne le bonus qu'une fois par jour par catégorie ; une seconde « donjons avancés » le même jour ne le redonne pas, mais le bonus de rôle, lui, si `[R]` (voir [[game.systemes.roulettes.bonus-de-role-en-demande]]).

Voir aussi : [[game.systemes.roulettes.liste-des-roulettes]], [[game.systemes.roulettes.reinitialisation]], [[game.systemes.roulettes.carrefour]].
