---
id: game.jobs.mage-rouge.deblocage
titre: Mage rouge — débloquer le job
type: fiche
resume: 'Mage rouge : quête « Le vagabond rouge », niveau 50, donnée par fillette aux yeux humides à Ul''dah - Faubourg de Thal (X:14.2 Y:11.8) ; le job démarre au niveau 50 ; jouable en essai gratuit.'
tags:
- mage-rouge
- deblocage
publics:
- essai
- reprise
patch: '7.58'
maj: 2026-12-06
fiabilite: O
perime_apres: 2027-02-19
sources:
- sources/game/jobs-magiques.md#mage-rouge
- https://fr.finalfantasyxiv.com/jobguide/redmage/
- https://ffxiv.consolegameswiki.com/wiki/Red_Mage
- sources/game/jobs-magiques.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/68112
- https://v2.xivapi.com/api/sheet/ClassJob/35
- sources/game/complements.md#actions-offertes
liens:
- game.guides.essai-gratuit.carrefour
- game.jobs.mage-rouge.carrefour
---

Contexte : Le Mage rouge est un job de magie à distance de *Stormblood* ; il n'a pas de classe de base. Toutes les valeurs marquées `[O]` ont été relues dans les données du jeu (XIVAPI v2, version `a6763f1ad063eb10`, patch 7.58, 2026-12-06).

## Quête qui débloque le job

| Élément | Valeur | Étiquette |
|---|---|---|
| Quête | **Le vagabond rouge** (*Taking the Red*), id `68112` | `[O]` |
| Niveau requis | N'importe quelle classe ou job de combat niveau 50 | `[O]` |
| PNJ | fillette aux yeux humides (*distraught lass*) | `[O]` |
| Lieu | Ul'dah - Faubourg de Thal X:14.2 Y:11.8 (Ul'dah) | `[O]` |
| Quêtes préalables directes | aucun dans la feuille Quest | `[O]` |
| Niveau de départ du job | 50 (feuille ClassJob, `StartingLevel`) | `[O]` |
| Extension | Stormblood (champ Expansion de la quête) | `[O]` |
| Essai gratuit | Oui, jusqu'au niveau 80 ; voir [[game.guides.essai-gratuit.carrefour]] | `[O]` |

**Contradictions tranchées** (en faveur des données du jeu) :
- Le PNJ « Distraught Lass » s'appelle *fillette aux yeux humides* en français ; coordonnées X:14.2 Y:11.8 (la source : X:14.1 Y:11.7) `[O]`. Aucun prérequis de scénario lisible dans XIVAPI `[?]`.
- Essai gratuit : le doute de l'ancienne note est levé, le Mage rouge figure dans la liste des 18 jobs de l'essai `[O]`.
- Condition de scénario principal : la feuille Quest ne liste aucune quête préalable pour ce job ; toute condition de scénario citée par le wiki reste `[R]`, non confirmée `[?]`.

## Quêtes de job

13 quêtes `[O]`, de 50 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 50 | Le vagabond rouge (*Taking the Red*) | fillette aux yeux humides (*distraught lass*) | Ul'dah - Faubourg de Thal X:14.2 Y:11.8 | — |
| 50 | Théorie et pratique (*The Crimson Duelist*) | X'rhun Tia | Thanalan central X:19.6 Y:20.6 | — |
| 52 | Piéger le piège (*A Rewarding Struggle*) | X'rhun Tia | Thanalan oriental X:11.6 Y:22.1 | — |
| 54 | Cargaison mystère (*Tracking the Cabal*) | X'rhun Tia | Thanalan occidental X:12.0 Y:12.9 | — |
| 56 | Opération remémoration (*A Vermilion Vendetta*) | X'rhun Tia | Noscea occidentale X:27.7 Y:27.7 | — |
| 58 | Diversion musclée (*On Lambard's Trail*) | X'rhun Tia | Noscea occidentale X:27.7 Y:26.1 | — |
| 60 | Un vieux compte à régler (*Stained in Scarlet*) | X'rhun Tia | Thanalan septentrional X:19.6 Y:20.9 | Manafication |
| 60 | Symptômes inquiétants (*The Color of Her Hair*) | X'rhun Tia | Mor Dhona X:22.6 Y:8.0 | — |
| 63 | Le fil rouge de l'histoire (*Traced in Blood*) | X'rhun Tia | Idyllée X:6.0 Y:5.3 | — |
| 65 | L'ironie du sang (*Nightkin*) | X'rhun Tia | Idyllée X:6.0 Y:5.3 | — |
| 68 | La piste du cauchemar (*Child of Lilith*) | X'rhun Tia | Idyllée X:6.0 Y:5.3 | — |
| 70 | Transmigration démoniaque (*With Heart and Steel*) | X'rhun Tia | Ishgard - Les Contreforts X:10.9 Y:10.5 | VerMiracle (*Verholy*) |
| 80 | La relève de l'Ouragan pourpre (*Succession of Steel*) | Arya | Mor Dhona X:22.6 Y:8.0 | — |

## Quêtes de rôle (DPS magique à distance)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Cerigg, Cristarium X:11.2 Y:15.3 (id `69159`). Enchaînement : Le trou noir du grand pécheur (*Hollow Pursuits*) → Une voix venue du vide (*A Voice from the Void*) → L'éclosion des souvenirs (*Echoes of the Past*) → Une cupidité bien généreuse (*Nyelbert's Lament*) → La valeur n'attend pas le nombre de monstres lapidés (*Taynor's Training Day*) → Un siècle de larmes (*A Tearful Reunion*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire d'Ishgard (*Ishgardian delegate*), Radz-at-Han X:7.9 Y:9.4 (id `69662`). Enchaînement : Ishgard en proie aux tourments (*Our Aching Souls*) → Ni pardon, ni salut (*No Forgiveness, No Deliverance*) → Vengeresse justice (*Only Justice, Only Vengeance*) → Une pieuse résolution (*Wills Unending, Faith Unbending*) → Sous l'égide de Halone (*O Mighty Fury, Guide Us to Victory*) → La voie du renouveau (*Ever March Heavensward*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Tsuuhe, Tuliyollal X:12.8 Y:14.9 (id `70378`). Enchaînement : Un pouvoir insoupçonné (*Power Forgotten*) → Le nouveau justicier au grand cœur (*A Brand of Justice*) → Enquête de popularité (*The Seeds of Popularity*) → Les gens l'appellent l'idole des jeunes (*Floundering Fame*) → Fausses promesses et imposture (*Behind the Helm*) → Le château de cartes s'effondre (*Heroes and Pretenders*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

## Essai gratuit

Jouable `[O]` : le job figure dans la liste des 18 jobs de l'essai, plafonnée au niveau 80 ([[game.guides.essai-gratuit.carrefour]]). Seules les quêtes de job et de rôle jusqu'au niveau 80 sont accessibles.

Voir aussi : [[game.jobs.mage-rouge.carrefour]].
