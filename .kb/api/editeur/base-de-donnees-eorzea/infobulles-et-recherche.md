---
id: api.editeur.base-de-donnees-eorzea.infobulles-et-recherche
titre: 'Base de données d''Éorzéa : recherche et infobulles'
type: fiche
resume: La recherche `playguide/db/search/?q=` accepte des filtres (niveau, extension, catégorie) et les infobulles sont des fragments HTML chargés à la demande.
tags: [recherche, infobulles, base-de-donnees]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#editeur-base-de-donnees-eorzea, sources/api/personnage-editeur.md#personnage-lodestone-scraping]
liens: [api.editeur.base-de-donnees-eorzea.carrefour, api.personnage.lodestone-scraping.requetes-et-regions]
---
- **Recherche** : `/lodestone/playguide/db/search/?q=coeurl` → HTTP 200, page lourde (728 Ko) ; résultats liés `/playguide/db/item/<hachage>/` [O]. Paramètres du formulaire : `db_search_category`, `category2` à `category5`, `classjob`, `min_craft_lv`, `max_craft_lv`, `max_item_lv`, `max_gear_lv`, `ex_version`, `difficulty`, etc.
- **Poids** : une fiche d'objet pèse ~490 Ko, un résultat de recherche ~730 Ko : peu de requêtes, jamais en boucle serrée.
- **Infobulles** d'équipement d'un personnage : `/lodestone/character/<id>/equipment/tooltip/<n>` ; de monture : `/mount/tooltip/<hachage>` (nom dans `h4.mount__header__label`, description, objet correspondant) [O].
- Les infobulles contiennent des liens `…/playguide/db/item/<hachage>/` : c'est le pont du personnage vers la base.

Retour : [[api.editeur.base-de-donnees-eorzea.carrefour]] ; lecture de personnage : [[api.personnage.lodestone-scraping.requetes-et-regions]].
