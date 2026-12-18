---
id: api.personnage.lodestone-scraping.carrefour
titre: Lire le Lodestone par parseur
type: carrefour
resume: Les parseurs xivapi (nodestone, godestone, NetStone) et les sélecteurs CSS partagés permettent de lire les pages publiques du Lodestone.
tags: [scraping, parseurs, lodestone, carrefour]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#personnage-lodestone-scraping]
liens: [api.editeur.conditions-utilisation.carrefour, api.personnage.lodestone-scraping.parseurs, api.personnage.lodestone-scraping.selecteurs, api.personnage.lodestone-scraping.requetes-et-regions, api.personnage.lodestone-scraping.confidentialite-et-erreurs, api.personnage.general.carrefour, api.synchronisation.general.carrefour, api.donnees.xivapi.carrefour]
---
Aucune API officielle : on récupère le HTML et on l'analyse. Rappel des textes à respecter : [[api.editeur.conditions-utilisation.carrefour]].

- [[api.personnage.lodestone-scraping.parseurs]] : nodestone, godestone, NetStone, lodestone-css-selectors, état de maintenance au 2026-12-06.
- [[api.personnage.lodestone-scraping.selecteurs]] : structure des fichiers de sélecteurs, exemple de lecture.
- [[api.personnage.lodestone-scraping.requetes-et-regions]] : User-Agent, régions na/eu/fr/de/jp, pages mobiles, débit.
- [[api.personnage.lodestone-scraping.confidentialite-et-erreurs]] : 403, 404, onglets grisés.

Contexte : [[api.personnage.general.carrefour]] ; stockage : [[api.synchronisation.general.carrefour]] ; XIVAPI : [[api.donnees.xivapi.carrefour]].
