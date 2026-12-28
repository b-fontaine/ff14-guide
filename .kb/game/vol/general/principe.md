---
id: game.vol.general.principe
titre: "Vents éthérés : le principe du déblocage du vol"
type: fiche
resume: "Dans chaque zone depuis Heavensward, on vole une fois harmonisé avec tous ses vents éthérés : certains sont sur le terrain, d'autres offerts par des quêtes."
tags: [vol, vents-etheres, courants-ethere, aether-currents, principe, monture]
publics: [reprise, extension, niveau-max]
patch: "7.58"
maj: 2026-12-28
fiabilite: V
sources:
  - sources/game/vol-1.md#general
  - sources/game/audit-vol.md#vocabulaire
  - https://ffxiv.consolegameswiki.com/wiki/Aether_Currents
  - https://v2.xivapi.com/ (Addon 2445, Quest 67133 ; 7.58x1)
  - sources/recherche/2026-12-06-verification-faits-de-jeu.md
  - sources/api/lodestone-pages-privees.md#hauts-faits-vol
liens: [game.vol.general.boussole-et-menu, game.vol.general.nombres-par-zone, game.vol.general.conseils, game.vol.a-realm-reborn.carrefour, game.vol.a-realm-reborn.deblocage, game.systemes.montures.carrefour, api.personnage.pages-privees.vol-par-les-hauts-faits]
---
Les **vents éthérés** (*Aether Currents*) sont ce qui autorise le vol dans une zone. C'est le nom que leur donne le jeu en français : la fenêtre s'appelle « Vents éthérés », l'objet à toucher sur le terrain « vent éthéré », et le jeu dit qu'on « s'harmonise » avec lui `[O]` (données du jeu : `Addon` 2445, `EObjName`, `LogMessage` 3711 ; voir sources). Beaucoup de joueurs et d'anciens guides, dont celui-ci jusqu'au 2026-12-28, disent « courants éthérés ».

## Le principe

- Chaque zone depuis Heavensward a sa liste de vents éthérés ; il faut s'harmoniser avec **tous** pour y voler. `[R]` Console Games Wiki.
- **Sur le terrain** : un tourbillon vert qui bourdonne quand on s'approche ; on interagit avec pour s'harmoniser avec lui.
- **Par des quêtes** : certaines quêtes (annexes ou d'épopée) donnent un vent à leur fin ; le jeu ne marque pas toujours laquelle, voir [[game.vol.general.conseils]].
- Quand on s'est harmonisé avec tous les vents d'une zone, le jeu donne le haut fait « Aux quatre vents : <zone> » : c'est la preuve que la zone est finie `[O]` (données du jeu ; lecture sur un profil : [[api.personnage.pages-privees.vol-par-les-hauts-faits]]).
- Les zones d'*A Realm Reborn* n'en ont pas : un seul déblocage par quête, voir [[game.vol.a-realm-reborn.carrefour]].
- Villes, instances et quartiers résidentiels : pas de vol (non listés parmi les zones où le vol est permis, voir [[game.vol.a-realm-reborn.deblocage]]) `[M]`.

## Ce qu'il faut avant

1. Le vol lui-même s'obtient en finissant la quête d'épopée « L'ultime passe d'armes » (*The Ultimate Weapon*) (voir [[game.vol.a-realm-reborn.deblocage]]). `[V]`
2. La **boussole éthéréenne** vient de la quête d'épopée « Les chevaliers de l'Azur » (*Divine Intervention*) (niveau 50, début d'Heavensward) ; voir [[game.vol.general.boussole-et-menu]]. `[V]`
3. Une monture volante : depuis Shadowbringers (5.0), toutes les montures volent. `[R]`

Les montures : [[game.systemes.montures.carrefour]]. Nombre de vents par zone : [[game.vol.general.nombres-par-zone]].
