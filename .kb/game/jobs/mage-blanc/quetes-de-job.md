---
id: game.jobs.mage-blanc.quetes-de-job
titre: Mage blanc — quêtes de job et de rôle
type: fiche
resume: Tableau des quêtes de job du Mage blanc avec niveau, PNJ, lieu et action offerte, puis les chaînes de quêtes de rôle.
tags:
- mage-blanc
- quetes-de-job
- quetes-de-role
publics:
- tous
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources:
- sources/game/jobs-soigneurs.md#mage-blanc
- https://fr.finalfantasyxiv.com/jobguide/whitemage/
- sources/ffxiv-base-de-connaissances.md#34-quetes-de-role-endwalker
- sources/game/jobs-soigneurs.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66615
- https://v2.xivapi.com/api/sheet/ClassJob/24
- https://v2.xivapi.com/api/sheet/Quest/65718
- https://v2.xivapi.com/api/sheet/Quest/65669
- sources/game/complements.md#actions-offertes
liens:
- game.jobs.mage-blanc.carrefour
- game.jobs.mage-blanc.deblocage
---
Contexte : quêtes de job (et de rôle) du Mage blanc, déplacées hors de [[game.jobs.mage-blanc.deblocage]] pour garder cette note courte. Données du jeu relues dans XIVAPI v2 le 2026-12-06 `[O]`.

## Quêtes de job

19 quêtes `[O]`, de 30 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 30 | L'héritage d'un grand homme (*Seer Folly*) | E-Sumi-Yan | Vieille Gridania X:6.1 Y:10.7 | Présence d'esprit (*Presence of Mind*) |
| 35 | La colère est une souffrance (*Only You Can Prevent Forest Ire*) | Raya-O-Senna | Forêt du sud X:18.7 Y:27.1 | Récup (*Regen*) |
| 40 | La vanité est une faiblesse (*O Brother, Where Art Thou*) | Raya-O-Senna | Forêt du sud X:18.7 Y:27.1 | Méga Soin (*Cure III*) |
| 45 | Sur les traces du pèlerin (*Following in His Footsteps*) | Raya-O-Senna | Forêt du sud X:18.7 Y:27.1 | — |
| 45 | Un acte impardonnable (*Yearn for the Urn*) | Raya-O-Senna | Forêt du sud X:18.7 Y:27.1 | Miracle (*Holy*) |
| 50 | Devoir de guérison (*Heart of the Forest*) | Raya-O-Senna | Forêt du sud X:18.7 Y:27.1 | Bénédiction (*Benediction*) |
| 50 | Un voyage inattendu (*Taint Misbehaving*) | Raya-O-Senna | Forêt du sud X:18.7 Y:27.1 | — |
| 52 | Créatures sous influence (*A Journey of Purification*) | Eschiva | Forêt du nord X:20.6 Y:25.3 | Asile (*Asylum*) |
| 54 | La traqueuse de dragons (*The Girl with the Dragon Tissue*) | Eschiva | Hautes terres du Coerthas central X:25.7 Y:17.4 | Méga Terre (*Stone III*) |
| 56 | Le pouvoir de guérison (*The Dark Blight Writhes*) | Eschiva | Hautes terres du Coerthas occidental X:31.9 Y:35.6 | Assises (*Assize*) |
| 58 | La paria aoranne (*In the Wake of Death*) | Eschiva | Avant-pays dravanien X:32.3 Y:23.1 | Sponte (*Thin Air*) |
| 58 | Le dilemme des Padjals (*Trials of the Padjals*) | Eschiva | Avant-pays dravanien X:9.0 Y:38.1 | — |
| 60 | Soigner le monde (*Hands of Healing*) | Raya-O-Senna | Forêt du sud X:18.7 Y:27.1 | Tétragramme (*Tetragrammaton*) |
| 60 | Le bruissement des Confins est (*Unease in East End*) | Raya-O-Senna | Forêt du sud X:18.7 Y:27.1 | — |
| 63 | Un aimant à problèmes (*An Aura for Trouble*) | Sylphie | Les Marges X:9.0 Y:12.0 | — |
| 65 | Fatale puissance (*A Beacon for Bad Things*) | Sylphie | Les Marges X:9.0 Y:12.0 | — |
| 68 | La règle de Gridania (*The Problem with Padjals*) | Sylphie | Les Marges X:9.0 Y:12.0 | — |
| 70 | Le trésor d'une Padjale (*What She Always Wanted*) | Sylphie | Les Marges X:8.4 Y:29.0 | Indulgence plénière (*Plenary Indulgence*) |
| 80 | Où l'élémentalisme puise sa source (*Whence the Healing Springs*) | Raya-O-Senna | Forêt du sud X:18.7 Y:27.1 | — |

La quête d'arme de reliques de ce job (Restauration du Thyrse / *A Relic Reborn (Thyrus)*, niveau 50, Gerolt) appartient aux reliques et n'est pas détaillée ici.

## Quêtes de rôle (soigneur)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Giott, Cristarium X:10.7 Y:15.5 (id `68803`). Enchaînement : Giott l'invincible (*Traditions and Travails*) → Le pouvoir de Sophrosyne (*Affronts and Allies*) → Expérimentations thérapeutiques (*The Scientific Method*) → Magie ancestrale (*The Lost and the Found*) → Le secret des galeries naines (*Never to Return*) → Fière exilée (*The Soul of Temperance*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire d'Ala Mhigo (*Ala Mhigan delegate*), Radz-at-Han X:7.6 Y:9.6 (id `69644`). Enchaînement : Paix à deux vitesses (*Far from Free*) → Le spectre de l'Exécutrice (*The Butcher's Blade*) → Le héros sans arme (*A New Battleground*) → Ressouder les cœurs (*Laying the Past to Rest*) → Une piste mortuaire (*Trail of Skulls*) → Acceptation (*The Gift of Mercy*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Nyipine, Tuliyollal X:12.1 Y:15.0 (id `70360`). Enchaînement : Les fruits du scorpion (*In the Sting of Things*) → Le remède vénéneux (*Causing Problems on Purpose*) → Vivre avec le venin (*Living among the Deadly*) → Une cure de virulence (*Taste of a Toxin Paradise*) → L'empoisonneuse incomprise (*Downed by the River*) → Les deux faces du scorpion (*An Antidote for Anarchy*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

Retour : [[game.jobs.mage-blanc.deblocage]] ; sujet : [[game.jobs.mage-blanc.carrefour]].
