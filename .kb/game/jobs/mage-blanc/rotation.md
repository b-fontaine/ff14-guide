---
id: game.jobs.mage-blanc.rotation
titre: "Mage blanc — priorité de soins et rotation"
type: fiche
resume: "Soins hors GCD d'abord, Lumen en continu, Chatoiement en remplissage ; en donjon : Récup, Offrande de ravissement et Miracle."
tags: [mage-blanc, rotation, priorité, donjon, PM]
publics: [tous]
patch: "7.58"
maj: 2026-12-28
fiabilite: R
perime_apres: 2027-02-19
sources:
  - sources/game/jobs-soigneurs.md#mage-blanc
  - https://www.thebalanceffxiv.com/jobs/healers/white-mage/basic-guide/
  - https://www.thebalanceffxiv.com/jobs/healers/white-mage/leveling-guide/
liens: [game.jobs.mage-blanc.a-garder, game.jobs.mage-blanc.a-lancer-des-que-possible, game.roles.notions-de-combat.carrefour]
---

Contexte : rotation du Mage blanc au niveau 100, puis par palier. Guides : The Balance (White Mage Basic, 7.3 ; Leveling, 7.3) `[R]`. Patch du guide : 7.3, état 7.58.

## Priorité de soins `[R]`
1. **Hors GCD** : Tétragramme (urgence), Faveur divine (tank), Asile et Assises (groupe), Bénédiction (planifiée).
2. **Soins gratuits en PM** : Offrande de réconfort (cible), Offrande de ravissement (zone).
3. **Régénérations et soins en GCD** : Récup (tank), Méga Médica (groupe), Extra Soin en secours, Méga Soin en dernier (cher). Soin (*Cure*) presque jamais.
4. **Dégâts** le reste du temps.

## Dégâts, niveau 100 `[R]`
- **Mono-cible** : Lumen toujours actif ; Méga Chatoiement entre deux ; une aptitude à chaque GCD ; Assises et Présence d'esprit à chaque recharge ; Giga Chatoiement (3 charges) pendant Présence d'esprit.
- **Multi-cibles** : Méga Miracle surtout en donjon, quand plusieurs monstres sont groupés (il les étourdit 4 s `[O]`) ; Offrande de misère est un gain avec plusieurs cibles ; Assises touche tous les ennemis alentour et se lance à chaque recharge, quel que soit leur nombre (pas de seuil dans le jeu `[O]`). Le nombre de cibles à partir duquel Miracle vaut mieux que Chatoiement, en donjon comme en raid, n'est pas confirmé `[?]`.
- **PM** : Rêve lucide vers 80 % ; soins à Lys gratuits ; Sponte pour les soins coûteux et Vie ; la Piété règle la régénération de PM.

## Par palier de niveau `[R]` (The Balance, 7.3)
| Palier | Soins | Dégâts |
|---|---|---|
| 50 | Extra Soin remplace Soin ; Récup sur le tank ; Extra Médica ; Bénédiction près de sa recharge | Miracle si plusieurs ennemis, sinon Terre |
| 60 | Offrande de réconfort remplace Extra Soin (0 PM) ; Asile souvent ; Tétragramme souvent | Assises à chaque recharge ; Miracle contre plusieurs ennemis (seuil non confirmé `[?]`) |
| 70 | Faveur divine à chaque recharge ; Indulgence plénière avec Médica / Méga Soin | Inchangé |
| 80 | Offrande de ravissement et de réconfort ; Tempérance sur les pulls | Lumen + Chatoiement ; Offrandes ajoutent des dégâts via Misery ; Miracle plus utile seulement pour étourdir |
| 90 | Faveur divine à chaque recharge ; Aquavoile pour les coups de tank ; Tintinnabule | Lys plus indispensables, Misery en trash |
| 100 | Méga Médica ; Caresse divine décalée | Giga Chatoiement instantané pendant les buffs ; Magie prompte 40 s |

## Version minimum viable, donjon `[R]`
1. Lumen sur les monstres pendant que le tank rassemble, puis Chatoiement.
2. Récup sur le tank au début de pull ; Faveur divine avant.
3. Offrande de ravissement dès que le groupe est entamé ; Tétragramme si le tank est bas.
4. Miracle (Méga Miracle) quand plusieurs monstres sont groupés autour de vous (seuil exact non confirmé `[?]`) ; Assises à chaque recharge.
5. Rêve lucide quand les PM descendent ; Magie prompte puis Vie pour relever.

Ne vous inquiétez pas des fenêtres de 2 minutes : voir [[game.roles.notions-de-combat.carrefour]]. Actions à réserver : [[game.jobs.mage-blanc.a-garder]]. À lancer vite : [[game.jobs.mage-blanc.a-lancer-des-que-possible]].
