---
id: game.jobs.mage-blanc.a-garder
titre: "Mage blanc — actions à réserver à une situation précise"
type: fiche
resume: "Bénédiction, Tempérance, Indulgence plénière, Tintinnabule, Aquavoile, Vie et Secours se gardent pour un moment précis."
tags: [mage-blanc, urgence, mitigation, résurrection]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: R
perime_apres: 2027-02-19
sources:
  - sources/game/jobs-soigneurs.md#mage-blanc
  - https://www.thebalanceffxiv.com/jobs/healers/white-mage/basic-guide/
  - https://www.thebalanceffxiv.com/jobs/healers/white-mage/leveling-guide/
liens: [game.jobs.mage-blanc.a-lancer-des-que-possible, game.jobs.mage-blanc.rotation]
---

Contexte : actions du Mage blanc à ne pas lancer « à vide ». Pour celles qui se lancent à chaque recharge, voir [[game.jobs.mage-blanc.a-lancer-des-que-possible]].

| Action | Quand | Sur qui / où | Erreur à éviter | Fiab. |
|---|---|---|---|---|
| Bénédiction (*Benediction*, 50, 180 s) | Cible tombée très bas, ou planifiée avant un gros dégât | Un allié (souvent le tank) | La garder « au cas où » toute la partie : il faut la planifier | `[R]` |
| Tétragramme (*Tetragrammaton*, 60) | Soin d'urgence hors GCD | Tank ou allié bas | La gaspiller sur 90 % de PV : utile aussi sur trash, 2 charges | `[R]` |
| Tempérance (*Temperance*, 80, 120 s) | Gros dégâts de groupe, ou début d'un pull dangereux | Groupe proche | La lancer après les dégâts | `[R]` |
| Indulgence plénière (*Plenary Indulgence*, 70) | Juste avant un soin de zone GCD | Groupe | Oublier de la suivre d'un Médica ou Offrande de ravissement | `[R]` |
| Asile (*Asylum*, 52, 90 s) | Planifié sous le tank ou le groupe | Zone au sol | La poser là où personne ne reste | `[R]` |
| Aquavoile (*Aquaveil*, 86) | Attaque lourde sur un tank | Tank | La lancer sans dégât annoncé | `[R]` |
| Tintinnabule (*Liturgy of the Bell*, 90) | À poser avant des dégâts de zone répétés ; l'effet final soigne à l'expiration | Groupe | La relancer trop tôt : ses soins finaux partent à l'expiration ; attention, des soins de zone en chevauchement annulent les incantations de Miracle | `[R]` |
| Vie (*Raise*, 12) + Magie prompte (*Swiftcast*, 18) | Résurrection immédiate | Allié KO | Lancer Vie en incantation de 8 s sans Magie prompte en combat, ou sans Sponte quand le mana est juste | `[R]` |
| Secours (*Rescue*, 48, 120 s) | Sortir un allié d'une zone ou d'un piège | Un allié en combat | L'utiliser sans prévenir : l'allié est tiré vers vous | `[R]` |
| Sérénité (*Repose*, 8) | Presque jamais en donjon | Un ennemi | S'en servir : le sommeil casse au premier coup | `[R]` The Balance (SCH : « Skip Repose ») |

## Règles générales
- Garder une urgence ne signifie pas rester sans rien lancer : voir [[game.jobs.mage-blanc.rotation]].
- Si un allié meurt : Magie prompte, puis Vie ; Sponte si le mana est bas. `[R]`
- Une fois la fenêtre passée, ne gardez rien « pour plus tard » en fin de donjon.
