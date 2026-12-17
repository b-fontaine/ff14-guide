---
id: api.personnage.pages-privees.fraicheur
titre: "Fraîcheur des pages réservées : des dates de mise à jour très inégales"
type: fiche
resume: "Devises, Gold Saucer, Triple Triade, JcJ et servants affichent leur date de mise à jour ; elle peut dater de plusieurs années alors que le joueur joue encore."
tags: [lodestone, fraicheur, cache, devises, gold-saucer]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: O
sources:
  - sources/api/lodestone-pages-privees.md#fraicheur
liens: [api.personnage.pages-privees.carrefour, api.personnage.pages-privees.sections, api.synchronisation.general.carrefour]
---
Cinq pages réservées portent une date de mise à jour, dans `.heading__icon__update`, sous forme d'horodatage Unix passé à `ldst_strftime(…)` `[O]` : `currency/`, `goldsaucer/`, `goldsaucer/tripletriad/`, `pvp/`, `retainer/`.

Sur le personnage observé, qui jouait le jour même `[O]` :

| Page | Âge de la mise à jour |
|---|---|
| devises | quelques heures |
| profil JcJ | quelques semaines |
| Gold Saucer | plus de trois ans |
| Triple Triade | plus de cinq ans |

La règle n'est pas connue `[?]`. Hypothèse non vérifiée : une section ne se rafraîchit que lorsque le joueur touche au contenu concerné en jeu `[M]`.

La liste des quêtes n'affiche pas de date de mise à jour, mais contenait des quêtes achevées le jour même `[O]`.

Conséquences pour une application :
- lire et afficher la date de mise à jour de chaque section, jamais la date de lecture ;
- ne pas présenter comme actuel un solde dont la mise à jour est ancienne ;
- pour les règles générales de cache, voir [[api.synchronisation.general.carrefour]].

Liste des pages : [[api.personnage.pages-privees.sections]]. Retour : [[api.personnage.pages-privees.carrefour]].
