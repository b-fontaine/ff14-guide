---
id: api.personnage.lodestone-scraping.parseurs
titre: 'Parseurs du Lodestone : nodestone, godestone, NetStone'
type: reference
resume: nodestone (TypeScript, sans licence) et NetStone (C#, MIT) sont récents ; godestone (Go) n'est plus poussé depuis novembre 2024 ; les sélecteurs sont à jour de septembre 2026.
tags: [nodestone, godestone, netstone, xivapi, maintenance]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
perime_apres: '2027-02-19'
sources: [sources/api/personnage-editeur.md#personnage-lodestone-scraping]
liens: [api.personnage.lodestone-scraping.selecteurs, api.synchronisation.general.detection-patch-et-reprise, api.personnage.lodestone-scraping.carrefour]
---
Source XIVAPI v2 (page « logiciels », constat A12) et API GitHub lues le 2026-12-06. Aucun n'est une API Square Enix.

| Projet | Langage | Licence | Dernier push | Remarque |
|---|---|---|---|---|
| xivapi/nodestone | TypeScript | **aucune déclarée** | 2026-04-13 | serveur Express (port 8080) ou bibliothèque ; 6 tickets ouverts |
| xivapi/godestone | Go | MIT | 2024-11-23 | dernière étiquette v2.10.0 ; peu actif |
| xivapi/NetStone | C# | MIT | 2026-10-07 | dernière version publiée v1.3.1 (2024-11-15) |
| xivapi/lodestone-css-selectors | JSON | Unlicense | 2026-09-23 | v0.52.1 ; ajout du Dresseur (*Beastmaster*) le 2026-09-23 |

Aucun dépôt n'est archivé [O].

Conseils :
- Sans licence, nodestone ne donne pas le droit de réutiliser son code : préférer un parseur maison basé sur les sélecteurs (Unlicense) ou NetStone/godestone `[M]`.
- Une dernière version publiée ancienne (NetStone) ne dit pas que les sélecteurs sont périmés : tester contre une page réelle ([[api.personnage.lodestone-scraping.selecteurs]]).
- Pour nodestone auto-hébergé, ajouter le dépôt de sélecteurs à la main avant `yarn install` (constat A12).
- Le Lodestone change son HTML sans préavis : prévoir un test de fumée dans la synchronisation ([[api.synchronisation.general.detection-patch-et-reprise]]).

Retour : [[api.personnage.lodestone-scraping.carrefour]].
