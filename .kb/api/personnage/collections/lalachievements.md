---
id: api.personnage.collections.lalachievements
titre: 'Lalachievements : état des connaissances'
type: fiche
resume: 'Le site lalachievements.com est protégé par une vérification Cloudflare : son fonctionnement et son API n''ont pas pu être lus, donc restent incertains.'
tags: [lalachievements, hauts-faits, incertain]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: "?"
sources: [sources/api/personnage-editeur.md#personnage-collections]
liens: [api.personnage.general.donnees-disponibles, api.personnage.collections.ffxiv-collect-api, api.personnage.lodestone-scraping.confidentialite-et-erreurs, api.personnage.collections.carrefour]
---
Tentative du 2026-12-06 : `https://lalachievements.com/` répond **403** avec une page « Just a moment… » (vérification anti-robot Cloudflare). Elle n'a pas été contournée, conformément à la règle de ne pas contourner les protections anti-bot. Une recherche web n'a rien donné de plus.

Ce qu'on peut dire `[?]` :
- c'est un service communautaire de suivi des hauts faits, qui dépend a priori de la page publique `/achievement/` du Lodestone ([[api.personnage.general.donnees-disponibles]]) `[M]` ;
- aucune API publique documentée n'a été trouvée ;
- son `robots.txt` est servi (avec des « content signals » Cloudflare, non analysés).

Ne pas bâtir de fonction dessus. Pour les hauts faits, préférer FFXIV Collect ([[api.personnage.collections.ffxiv-collect-api]]) ou la lecture directe, en gardant à l'esprit que les hauts faits sont souvent masqués ([[api.personnage.lodestone-scraping.confidentialite-et-erreurs]]).

Retour : [[api.personnage.collections.carrefour]].
