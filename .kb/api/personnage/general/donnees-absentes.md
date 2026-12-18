---
id: api.personnage.general.donnees-absentes
titre: Ce que le Lodestone public ne dit pas du personnage
type: fiche
resume: "Quêtes achevées, monnaies et servants n'ont aucune page publique, mais le propriétaire connecté les voit ; l'inventaire et le vol par zone ne sont lisibles nulle part."
tags: [lodestone, limites, quetes, vol, inventaire]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: O
sources:
  - sources/api/personnage-editeur.md#personnage-general
  - sources/api/lodestone-pages-privees.md#sections
liens: [api.editeur.station-mog.acces-interdit, api.personnage.collections.ffxiv-collect-limites, api.personnage.general.carrefour, api.personnage.general.donnees-disponibles, api.personnage.pages-privees.carrefour, api.personnage.pages-privees.relier-aux-donnees-du-jeu]
---
Vu sans session, le profil d'un personnage n'expose ni sa progression ni ses avoirs `[O]`. Une première version de cette note en concluait que ces données étaient illisibles hors du jeu : c'est faux pour le propriétaire du personnage (observé le 2026-12-06).

**Lisible par le propriétaire connecté** ([[api.personnage.pages-privees.carrefour]]) `[O]` :

- les **quêtes achevées**, datées : épopée, quêtes de job, de rôle, annexes ;
- les **monnaies** : gils, sceaux, mémoquartz, PGS, insignes, gemmes bicolores ;
- la **réputation** auprès des peuples alliés ;
- les **servants** (ventes), l'Adjuration, le Gold Saucer, les cartes de Triple Triade, les rouleaux d'orchestrion.

**Lisible nulle part hors du jeu** `[O]` :

- l'**inventaire** et le contenu des coffres ;
- le **vol débloqué** par zone (à déduire des quêtes pour la part qui en dépend) ;
- les quêtes **en cours** et les objectifs de la semaine ;
- les données du compte (abonnement, temps de jeu), derrière la Station Mog, jamais à automatiser ([[api.editeur.station-mog.acces-interdit]]).

Comment s'en sortir, par ordre de préférence :

1. **Lire les pages réservées** avec la session du joueur, ouverte par lui, puis relier les quêtes aux données du jeu ([[api.personnage.pages-privees.relier-aux-donnees-du-jeu]]).
2. **Demander au joueur** ce qui reste : questionnaire court ou cases à cocher.
3. **Déduire avec prudence** : un niveau de job élevé laisse penser que des quêtes sont faites, sans le prouver `[M]`. Un haut fait public peut prouver un jalon `[?]`.
4. **Suivi manuel** : les listes de FFXIV Collect se complètent à la main ([[api.personnage.collections.ffxiv-collect-limites]]).

Ne jamais présenter une déduction comme un fait de personnage : elle porte l'étiquette `[?]` dans l'interface.

Retour : [[api.personnage.general.carrefour]] ; pages publiques : [[api.personnage.general.donnees-disponibles]].
