---
id: game.jobs.erudit.quetes-de-job
titre: Érudit — quêtes de job et de rôle
type: fiche
resume: Tableau des quêtes de job du Érudit avec niveau, PNJ, lieu et action offerte, puis les chaînes de quêtes de rôle.
tags:
- erudit
- quetes-de-job
- quetes-de-role
publics:
- tous
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources:
- sources/game/jobs-soigneurs.md#erudit
- https://fr.finalfantasyxiv.com/jobguide/scholar/
- sources/ffxiv-base-de-connaissances.md#34-quetes-de-role-endwalker
- sources/game/jobs-soigneurs.md#verification-xivapi-du-2026-12-06
- https://v2.xivapi.com/api/sheet/Quest/66633
- https://v2.xivapi.com/api/sheet/ClassJob/28
- https://v2.xivapi.com/api/sheet/Quest/65987
- https://v2.xivapi.com/api/sheet/Quest/65988
- sources/game/complements.md#actions-offertes
liens:
- game.jobs.erudit.carrefour
- game.jobs.erudit.deblocage
---
Contexte : quêtes de job (et de rôle) du Érudit, déplacées hors de [[game.jobs.erudit.deblocage]] pour garder cette note courte. Données du jeu relues dans XIVAPI v2 le 2026-12-06 `[O]`.

## Quêtes de job

19 quêtes `[O]`, de 30 à 80. Les noms français et anglais viennent des données ; la colonne « Action offerte » est la récompense d'action lue dans la quête (champ `ActionReward` de XIVAPI v2, relu le 2026-12-06 `[O]`), « — » quand la quête n'offre aucune action. Un lieu « (intérieur) » est donné sur la carte intérieure.

| Niv. | Quête | PNJ | Lieu | Action offerte |
|---|---|---|---|---|
| 30 | Le maraudeur intellectuel (*Forgotten but Not Gone*) | Murie | Limsa Lominsa - L'Entrepont X:4.5 Y:11.3 | Traité du réconfort (*Adloquium*) |
| 30 | Fée déguisée (*A Faerie Tale Come True*) | Thubyrgeim | Limsa Lominsa - L'Entrepont X:4.7 Y:11.5 | — |
| 35 | Excursion réminiscente (*The Last Remnants*) | Alka Zolka | Limsa Lominsa - Le Tillac X:11.2 Y:6.2 | Traité du soulagement (*Succor*) |
| 40 | La chasse au tomberry (*The Consequences of Anger*) | Alka Zolka | Limsa Lominsa - Le Tillac X:11.2 Y:6.2 | — |
| 45 | Une restauration vestimentaire (*In the Image of the Ancients*) | Alka Zolka | Limsa Lominsa - Le Tillac X:11.2 Y:6.2 | — |
| 45 | M*É*S*H (*For Your Fellow Man*) | Alka Zolka | Limsa Lominsa - Le Tillac X:11.2 Y:6.2 | Loi de revivification (*Lustrate*) |
| 50 | Le passé caché de Nym (*The Beast Within*) | Alka Zolka | Limsa Lominsa - Le Tillac X:11.2 Y:6.2 | Dogme de survie (*Sacred Soil*) |
| 50 | Une lettre inattendue (*The Green Death*) | Alka Zolka | Limsa Lominsa - Le Tillac X:11.2 Y:6.2 | — |
| 52 | Gare au gardien ! (*Quarantine*) | Surito Carito | Haute-Noscea X:25.6 Y:22.3 | Traité de la persévérance (*Indomitability*) |
| 54 | Le secret de la lèpre du tomberry (*False Friends*) | Surito Carito | Haute-Noscea X:25.6 Y:22.3 | Loi de l'ébullition (*Broil*) |
| 56 | Mets tomberry, légionnaire ! (*Ooh Rah*) | Surito Carito | Haute-Noscea X:25.6 Y:22.3 | Stratagème du déploiement (*Deployment Tactics*) |
| 58 | Documentation glacée (*Unseen*) | Surito Carito | Haute-Noscea X:25.6 Y:22.3 | Stratagème de l'urgence (*Emergency Tactics*) |
| 60 | Éradication érudite (*Forward, the Royal Marines*) | Surito Carito | Haute-Noscea X:25.6 Y:22.3 | Dissipation |
| 60 | La grande vadrouille du tomberry (*The Vanishing Act*) | Alka Zolka | Limsa Lominsa - Le Tillac X:11.2 Y:6.2 | — |
| 63 | Des sentes pas si tranquilles (*A Safe Place to Hide*) | Surito Carito | Haute-Noscea X:25.6 Y:22.3 | — |
| 65 | Pour le souvenir d'un père (*In Loving Memory*) | Alka Zolka | Forêt du sud X:17.1 Y:28.8 | — |
| 68 | La chasse à la fée (*The Chase*) | Alka Zolka | Forêt du sud X:17.1 Y:28.8 | — |
| 70 | L'espoir en héritage (*Our Unsung Heroes*) | Alka Zolka | Forêt du sud X:17.1 Y:28.8 | Pacte d'éther (*Aetherpact*) |
| 80 | Remède dimensionnel (*True Beauty*) | Alka Zolka | Limsa Lominsa - Le Tillac X:11.2 Y:6.2 | — |

La seconde ligne de niveau 30 (*A Faerie Tale Come True*, id `70300`) est une quête annexe qui suit celle du job `[O]`.

La quête d'arme de reliques de ce job (Restauration de l'Omnilex / *A Relic Reborn (Omnilex)*, niveau 50, Gerolt) appartient aux reliques et n'est pas détaillée ici.

## Quêtes de rôle (soigneur)

Elles ouvrent les actions de rôle et se jouent avec n'importe quel job du rôle `[O]`. Chaque chaîne suppose d'avoir avancé dans le scénario principal de l'extension.
- Shadowbringers (70 à 80) `[O]` : 6 quêtes, après la quête du scénario principal id `68837`. Début : Giott, Cristarium X:10.7 Y:15.5 (id `68803`). Enchaînement : Giott l'invincible (*Traditions and Travails*) → Le pouvoir de Sophrosyne (*Affronts and Allies*) → Expérimentations thérapeutiques (*The Scientific Method*) → Magie ancestrale (*The Lost and the Found*) → Le secret des galeries naines (*Never to Return*) → Fière exilée (*The Soul of Temperance*).
- Endwalker (85 à 90) `[O]` : 6 quêtes, après la quête du scénario principal id `69954`. Début : attaché militaire d'Ala Mhigo (*Ala Mhigan delegate*), Radz-at-Han X:7.6 Y:9.6 (id `69644`). Enchaînement : Paix à deux vitesses (*Far from Free*) → Le spectre de l'Exécutrice (*The Butcher's Blade*) → Le héros sans arme (*A New Battleground*) → Ressouder les cœurs (*Laying the Past to Rest*) → Une piste mortuaire (*Trail of Skulls*) → Acceptation (*The Gift of Mercy*). Hors essai gratuit.
- Dawntrail (90 à 100) `[O]` : 6 quêtes, après la quête commune id `70353`, elle-même après la quête du scénario principal id `70418`. Début : Nyipine, Tuliyollal X:12.1 Y:15.0 (id `70360`). Enchaînement : Les fruits du scorpion (*In the Sting of Things*) → Le remède vénéneux (*Causing Problems on Purpose*) → Vivre avec le venin (*Living among the Deadly*) → Une cure de virulence (*Taste of a Toxin Paradise*) → L'empoisonneuse incomprise (*Downed by the River*) → Les deux faces du scorpion (*An Antidote for Anarchy*). Hors essai gratuit.
- Dawntrail : la chaîne existe bien (certaines sources lues la disaient absente, d'autres ne l'avaient pas vérifiée) `[O]`.

Retour : [[game.jobs.erudit.deblocage]] ; sujet : [[game.jobs.erudit.carrefour]].
