---
id: api.editeur.base-de-donnees-eorzea.structure-url
titre: 'Base de données d''Éorzéa : structure des URL et identifiants'
type: reference
resume: Les fiches vivent sous `/lodestone/playguide/db/<type>/<hachage>/` ; le hachage de 11 caractères n'est pas l'ID du jeu.
tags: [base-de-donnees, url, identifiant, categories]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
perime_apres: '2027-02-19'
sources: [sources/api/personnage-editeur.md#editeur-base-de-donnees-eorzea]
liens: [api.synchronisation.general.schema-et-identifiants, api.editeur.base-de-donnees-eorzea.carrefour, api.editeur.base-de-donnees-eorzea.infobulles-et-recherche]
---
Lu le 2026-12-06 sur `https://fr.finalfantasyxiv.com/lodestone/playguide/db/` (patch 7.58).

- **Types** : `item`, `quest`, `duty`, `recipe`, `gathering`, `achievement`, plus `text_command` [O].
- **Liste par catégorie** : `/playguide/db/item/?category2=1` (jusqu'à `category5` pour affiner) [O].
- **Fiche** : `/playguide/db/item/4d03fbe2414/` (exemple : une cloche de monture). L'identifiant est un **hachage hexadécimal de 11 caractères** [O]. Ce n'est pas l'ID numérique du jeu (celui de XIVAPI) ; la correspondance se fait par le nom ou par un lien `[?]`.
- **Version** : le bandeau « Version : mise à jour 7.58 » (`.db-content__title--version`) donne le patch de la base [O] ; `?patch=latest` filtre le contenu récent.
- **Images** : URL de la forme `…/itemicon/<xx>/<hachage>.png?n7.58`.

Pour stocker : clé = (type, hachage) plus nom, jamais un ID inventé ([[api.synchronisation.general.schema-et-identifiants]]).

Retour : [[api.editeur.base-de-donnees-eorzea.carrefour]] ; recherche : [[api.editeur.base-de-donnees-eorzea.infobulles-et-recherche]].
