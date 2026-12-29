---
id: game.recolte.general.fonctionnement
titre: Comment fonctionne la récolte
type: reference
resume: On trouve un point de récolte, on y a quelques tentatives (intégrité), chaque tentative donne un objet selon Collecte, avec des nœuds chronométrés à l'heure d'Éorzéa.
tags: [recolte, points-de-recolte, pr, integrite, hq, heure-eorzea]
publics: [essai, reprise, tous]
patch: '7.58'
maj: '2026-12-29'
fiabilite: R
perime_apres: '2027-02-19'
sources: [sources/game/recolte.md#general, sources/game/recolte.md#verification-xivapi-du-2026-12-06, sources/game/audit-recolte.md#recolte]
liens: [game.recolte.botaniste.deblocage, game.recolte.general.actions-communes, game.recolte.general.statistiques-materias, game.recolte.general.tomes-folklore, game.recolte.mineur.deblocage, game.recolte.pecheur.deblocage]
---
La récolte s'ouvre via une guilde (voir [[game.recolte.mineur.deblocage]], [[game.recolte.botaniste.deblocage]], [[game.recolte.pecheur.deblocage]]). Les Disciples de la terre ne combattent guère et n'entrent pas en donjon (sauf expéditions de récolte). `[R]`

**Principes**
- On voit les points de récolte avec la compétence de repérage de la classe (Prospecteur — *Prospect* — pour le Mineur, Forestier — *Triangulate* — pour le Botaniste) [O], jusqu'à 4 niveaux au-dessus du sien. `[R]`
- **PR / GP** (points de récolte, *Gathering Points*) : ressource des actions de récolte, remplace les PM, se régénère, partagée entre les trois classes. `[R]`
- **Collecte** (*Gathering*) : chance d'obtenir l'objet. **Perception** (appelée **Savoir-faire** dans le jeu en français [O]) : chance de bonus (*Gatherer's Boon*, un objet en plus ; nom français non trouvé dans les feuilles lues `[?]`). Voir [[game.recolte.general.statistiques-materias]]. `[R]`
- **Récoltes restantes** (*Integrity*, nom lu dans le jeu `[O]` ; « intégrité » en jargon) : nombre de tentatives par point ; le détail des chiffres n'a pas été lu. `[M]`
- **HQ** (qualité supérieure) : possible sur certains objets, se joue avec les actions de chance ; chiffres non lus. `[M]`
- **Chaîne de récolte** : réussites successives, bonus d'XP croissant ; la base d'XP dépend du niveau de l'objet, pas du point. `[R]`

**Points chronométrés (heure d'Éorzéa)** : 1 heure d'Éorzéa dure environ 2 min 55 s réelles ; la météo change à 0 h, 8 h et 16 h. `[R]`
- **Points intacts** (*Unspoiled* ; le jeu dit « point de récolte intact », « filon de minerai intact »… `[O]` ; « non répertoriés » dans les anciennes notes) : dès le niveau 46 (Science des minéraux / des végétaux, qui devient un effet automatique au niveau 60 [O]) ; durent 2 h d'Éorzéa (3 h pour A Realm Reborn) ; un seul à la fois ; portent les collectionnables depuis 5.4. `[R]`
- **Éphémères** (*Ephemeral*, « filon de minerai éphémère »… `[O]`) : 4 h d'Éorzéa, par grappes de trois, repérés avec Géologie / Dendrologie (*Lay of the Land* / *Arbor Call*) ; donnent des collectionnables pour l'éthérolyse (la « réduction éthérée »). `[R]`
- **Folklore / légendaires** : voir [[game.recolte.general.tomes-folklore]]. Aucun de ces points ne marche en voyage de monde ou de centre de données. `[R]`

Source : https://ffxiv.consolegameswiki.com/wiki/Gathering ; https://ffxiv.consolegameswiki.com/wiki/Unspoiled_Nodes ; https://ffxiv.consolegameswiki.com/wiki/Ephemeral_Nodes. Suite : [[game.recolte.general.actions-communes]].
