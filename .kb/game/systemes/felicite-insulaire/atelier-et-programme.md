---
id: game.systemes.felicite-insulaire.atelier-et-programme
titre: 'Île sanctuaire : l''atelier et le programme hebdomadaire'
type: fiche
resume: Les ateliers fabriquent des objets de 4, 6 ou 8 heures ; on planifie une saison d'une semaine dont 2 jours de repos.
tags: [ile-sanctuaire, atelier, agenda, cauris, assignats, isleworks]
publics: [reprise]
patch: '7.58'
maj: '2026-12-29'
fiabilite: R
sources: [sources/game/systemes-d.md#felicite-insulaire, sources/recherche/2026-12-06-verification-faits-de-jeu.md, sources/game/audit-systemes.md]
liens: [game.systemes.felicite-insulaire.greniers-et-monnaies, game.systemes.felicite-insulaire.routine-minimale]
---
L'atelier est la principale source d'assignats insulaires azur (*Seafarer's Cowries*) `[O]` (voir [[game.systemes.felicite-insulaire.greniers-et-monnaies]]). `[R]` Console Games Wiki, page Island Workshop.

## Cadre
- Une **saison** dure une semaine réelle et commence au reset du mardi (la source dit « 1 h PST » : inexact par rapport à la page Fashion Report ; vérifier en jeu). Elle compte 7 **cycles** d'une journée, dont 5 de production et 2 de repos (par défaut le premier et le dernier ; la page conseille de garder le premier en repos). `[R]` `[?]`
- Nombre d'ateliers : 2 au rang 3, 3 au rang 5, 4 au rang 15 (ateliers I à V, rangs 3, 6, 8, 14, 19 ; bonus de valeur +10 à +40 %). `[R]`
- Un objet prend 4, 6 ou 8 heures et doit finir dans le cycle ; les matériaux sont retirés au lancement : s'ils manquent, le créneau est perdu. On peut planifier la saison courante et la suivante. `[R]`

## Valeur
- Chaque objet a une offre cachée (qui repart de zéro à chaque saison) et une popularité qui change chaque saison ; sur-produire un objet fait baisser sa valeur. `[R]`
- Enchaîner des objets de la même catégorie est « efficace » : deux objets pour le temps et les matériaux d'un, et +1 d'Enthousiasme (*groove*, +1 % de valeur). Répéter le même objet ne donne rien. `[R]`
- Formule : plancher(plancher(base x (1 + (rang de l'atelier - 1)/10) x (1 + groove/100)) x facteur offre-popularité). `[R]`
- Chaque heure d'atelier donne 70 PX d'île. `[R]`

## Programme minimal
1. Mettre le premier cycle de la saison en repos.
2. Copier un agenda communautaire (il est mis à jour chaque saison par des joueurs) sur un atelier ; copier/coller ou préréglage vers les autres.
3. Vérifier « Vérifier les matériaux nécessaires » (*Review Materials*) avant de valider ; se contenter de quelques cycles si on joue peu. `[R]`
Voir aussi [[game.systemes.felicite-insulaire.routine-minimale]].
