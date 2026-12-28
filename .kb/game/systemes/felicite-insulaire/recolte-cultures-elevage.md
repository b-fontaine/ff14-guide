---
id: game.systemes.felicite-insulaire.recolte-cultures-elevage
titre: 'Île sanctuaire : récolte, champs et pâturages'
type: fiche
resume: On récolte à la main, on arrose des champs de 48 h et on nourrit des animaux dont la rareté dépend de l'humeur.
tags: [ile-sanctuaire, recolte, cultures, elevage, pature]
publics: [reprise]
patch: '7.58'
maj: '2026-12-29'
fiabilite: R
sources: [sources/game/systemes-d.md#felicite-insulaire, sources/game/audit-systemes.md]
liens: [game.systemes.felicite-insulaire.atelier-et-programme, game.systemes.jardinage.materiel-et-lieux]
---
Les trois sources de ressources de l'île, avant la production des ateliers ([[game.systemes.felicite-insulaire.atelier-et-programme]]). `[R]`

## Récolte
- Chaque nœud donne un exemplaire de chaque ressource qualifiante par tour ; il faut les outils adaptés. Un nœud réapparaît après récolte de 10 autres nœuds : on peut donc enchaîner une boucle de 11. Le stock s'arrête à 999 par ressource. `[R]`

## Champs (rang 2, 4, 7)
- Chaque plante pousse 48 heures réelles et demande de l'eau ; chaque parcelle donne 5 produits. 5, 10 puis 20 parcelles selon le champ (I, II, III). `[R]`
- Automatisation : champ III (rang 7) et Outils de cultivateur taille réduite (*Mammet-sized Cropworker's Tools*, rang 8), payés à Rodolfermier (*Produce Producer*). `[R]`

## Pâturages (rang 2, 4, 7)
- Capture d'animaux avec entraves de taille adaptée (une tentative par entrave). Capacité 5, 10, 20. `[R]`
- Un animal donne toujours un produit commun ; le produit rare dépend de son humeur (appétit, qualité de la nourriture). `[R]`
- Automatisation : pâturage III et Outils de curateur taille réduite (*Mammet-sized Pastureworker's Tools*, rang 8), chez Béberger (*Creature Comforter*). `[R]`

Pour le jardin de maison : [[game.systemes.jardinage.materiel-et-lieux]].
