---
id: game.vol.general.boussole-et-menu
titre: "Boussole éthéréenne et fenêtre des vents éthérés"
type: fiche
resume: "La boussole éthéréenne (*Aether Compass*) est dans Missions > Objets précieux et indique le vent éthéré le plus proche ; la fenêtre Déplacements > Vents éthérés montre l'avancement de la zone."
tags: [vol, boussole, aether-compass, menu, vents-etheres, courants-ethere]
publics: [reprise, extension, niveau-max]
patch: "7.58"
maj: 2026-12-28
fiabilite: V
perime_apres: 2027-02-19
sources:
  - sources/game/vol-1.md#general
  - https://ffxiv.consolegameswiki.com/wiki/Aether_Compass
  - https://ffxiv.consolegameswiki.com/wiki/Aether_Currents
  - https://v2.xivapi.com/ (EventItem 2001886, Addon 2445/2448)
  - sources/game/audit-vol.md#menus
liens: [game.vol.general.principe, game.vol.general.conseils, game.vol.heavensward.carrefour]
---
## La boussole éthéréenne (*Aether Compass*)

- Elle est donnée par la quête d'épopée « Les chevaliers de l'Azur » (*Divine Intervention*), niveau 50, au Manoir des Fortemps, PNJ : majordome des Fortemps (*House Fortemps steward*), avec le sifflet de chocobo noir. `[V]` (Console Games Wiki + données du jeu). Position exacte du PNJ : non vérifiée.
- Nom français du jeu : Boussole éthéréenne. Sa description dit qu'elle « permet de découvrir les vents éthérés soufflant à proximité ». `[O]`
- **Où la trouver** : menu principal, rubrique « Missions » (*Duty*), ligne « Objets précieux » (*Collection*). `[O]` (données du jeu, feuille `MainCommand`.) La description de l'objet le confirme : « Cet objet a été déplacé dans les “Objets précieux” ». `[O]`
- On l'**utilise** pour obtenir la direction et la distance du vent de terrain le plus proche : l'ouvrir depuis les Objets précieux ou la glisser sur une barre d'action. `[R]`
- Si rien n'est à portée, le jeu répond « La boussole ne détecte aucun vent éthéré... ». `[O]`
- Depuis le patch 6.0 elle est rangée dans les Objets précieux ; on ne peut plus la perdre. Avant, c'était un objet clé de l'inventaire. `[R]`
- Elle ne montre **que** les vents de terrain, pas ceux donnés par des quêtes.

## La fenêtre de suivi

- **Où la trouver** : menu principal, rubrique « Déplacements » (*Travel*), ligne « Vents éthérés » (*Aether Currents*). `[O]` (feuille `MainCommand` ; le jeu la décrit ainsi : « Permet de voir les vents éthérés avec lesquels vous vous êtes harmonisé(e) ».)
- Elle liste la zone en cours et le nombre de vents déjà pris. `[R]` Console Games Wiki.
- Quand on touche un vent sur le terrain, le jeu affiche « Vents éthérés découverts » ; un de ses messages rappelle qu'on peut vérifier son avancement « dans la rubrique Vents éthérés du menu principal ». `[O]`
- Vocabulaire : le jeu dit qu'on « s'harmonise » avec un vent éthéré ; d'anciens guides disent « courant éthéré » pour la même chose.

Ces libellés ont été lus dans les données du jeu (patch 7.58, en français), pas contrôlés à l'écran : l'ordre des lignes dans chaque rubrique et l'aspect du menu à la manette restent à vérifier en jeu `[?]`.

Principe général : [[game.vol.general.principe]]. Conseils d'utilisation : [[game.vol.general.conseils]]. Premiers vents, Heavensward : [[game.vol.heavensward.carrefour]].
