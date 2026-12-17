---
id: api.personnage.lodestone-scraping.confidentialite-et-erreurs
titre: Confidentialité et codes d'erreur des pages personnage
type: fiche
resume: 'Une donnée masquée donne HTTP 403 avec « Vous n''avez pas accès à cette page » ; un onglet vide donne un 404 : ce n''est pas une panne.'
tags: ['403', '404', confidentialite, erreurs]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: "?"
sources: [sources/api/personnage-editeur.md#personnage-general]
liens: [api.personnage.lodestone-scraping.carrefour, api.personnage.general.donnees-disponibles]
---
Constats du 2026-12-06 sur un personnage public :

| Cas | Réponse | Sens |
|---|---|---|
| `/achievement/` masqués | **403**, page avec le texte « Vous n'avez pas accès à cette page. » | le joueur n'a pas rendu ses hauts faits publics |
| `/minion/` sans mascotte | **404** (page d'erreur du Lodestone), onglet « Mascottes » grisé | aucune mascotte visible |
| `/mount/` avec 1 monture | 200 | normal |
| Personnage inexistant ou supprimé | non testé `[?]` | probablement 404 |
| Maintenance du Lodestone | non testé (maintenance annoncée du 7 au 8 déc. 2026) | prévoir une pause |

Règles :
- Traiter 403 comme « donnée privée » : ne pas réessayer en boucle, ne pas contourner ; afficher au joueur une explication et un champ de saisie manuelle.
- Traiter 404 sur `/minion/` ou `/mount/` comme « liste vide », pas comme une erreur.
- Ne rien déduire d'un 403 sur un autre sujet : une URL non liée dans la page (ex. `friend`) peut aussi donner 403.
- Après changement des réglages par le joueur, le Lodestone peut mettre du temps à refléter la nouvelle visibilité [R : FAQ FFXIV Collect].

Retour : [[api.personnage.lodestone-scraping.carrefour]] ; vue d'ensemble des données : [[api.personnage.general.donnees-disponibles]].
