---
id: api.personnage.pages-privees.sections
titre: "Pages du personnage : publiques ou réservées au propriétaire"
type: reference
resume: "Sept pages sont publiques (profil, jobs, mascottes, montures, emotes, hauts faits, classements) ; onze autres, dont quêtes et devises, répondent 404 sans la session du propriétaire."
tags: [lodestone, session, confidentialite, devises, servants]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: O
sources:
  - sources/api/lodestone-pages-privees.md#sections
liens: [api.personnage.pages-privees.carrefour, api.personnage.pages-privees.quetes-achevees, api.personnage.pages-privees.vol-par-les-hauts-faits, api.personnage.pages-privees.fraicheur, api.personnage.general.donnees-disponibles]
---
Chemins sous `/lodestone/character/<id>/`, demandés avec puis sans la session du propriétaire `[O]` :

| Page | Contenu | Sans session |
|---|---|---|
| (racine), `class_job/`, `minion/`, `mount/`, `emote/`, `ranking/` | profil, niveaux, collections, classements | visible |
| `achievement/` | hauts faits | visible si le joueur les laisse publics |
| `quest/` | quêtes achevées, datées | 404 |
| `currency/` | gils, sceaux, jetons de tâche, PGS, insignes, gemmes bicolores, mémoquartz, honneurs, réputation auprès des peuples alliés | 404 |
| `retainer/` | servants : historique des transactions, objets en vente | 404 |
| `buddy/` | compagnons | 404 |
| `trust/` | Adjuration : niveau des compagnons | 404 |
| `goldsaucer/`, `goldsaucer/tripletriad/` | PGS, Méga Cactpot, cartes possédées | 404 |
| `orchestrion/` | rouleaux d'orchestrion | 404 |
| `pvp/` | profil JcJ | 404 |
| `bluemage/`, `mastersbestiary/` | sorts du Mage bleu, bêtes du Dresseur | 404 |

`class_job/` donne aussi le rang du Front sud de Bozja `[O]`.

Une page réservée répond 404 « Impossible de trouver la page. » : un programme ne peut pas la distinguer d'une adresse fausse `[O]`.

Toujours absents, même connecté `[O]` : l'inventaire, le contenu des coffres, le vol débloqué par zone, les objectifs de la semaine. La plupart des déblocages se déduisent des quêtes ([[api.personnage.pages-privees.quetes-achevees]]) ; le vol d'une zone, lui, se lit par son haut fait ([[api.personnage.pages-privees.vol-par-les-hauts-faits]]).

Pages publiques détaillées dans [[api.personnage.general.donnees-disponibles]] ; fraîcheur dans [[api.personnage.pages-privees.fraicheur]] ; retour : [[api.personnage.pages-privees.carrefour]].
