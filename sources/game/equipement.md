# Sources — équipement : statistiques, marches, plafond par pièce, paliers de vitesse des tanks

Consulté le 2026-12-30. État du jeu : patch 7.58. Pages relues pour la rubrique Équipement (lot 1, rôle de tank), en reprenant une à une les adresses de l'annexe « Relevés du 2026-12-30 » de `docs/superpowers/specs/2026-12-30-rubrique-equipement-design.md`.
Mode de lecture : The Balance et Allagan Studies par un outil de résumé (WebFetch, pas de HTML brut : chiffres relus par question ciblée) ; Console Games Wiki en HTML brut par `curl`, converti en texte. Faits reformulés, sans recopier les guides ; citations limitées à quelques mots.

## Sources lues

| Source | URL | Patch affiché, date | Lecture |
|---|---|---|---|
| The Balance, Paladin Basic Guide | https://www.thebalanceffxiv.com/jobs/tanks/paladin/basic-guide/ | 7.4, mis à jour le 2025-12-17 | lue |
| The Balance, Paladin Best in Slot | https://www.thebalanceffxiv.com/jobs/tanks/paladin/best-in-slot/ | 7.4, 2025-12-17 | lue ; les ensembles sont sur xivgear.app, aucun chiffre sur la page |
| The Balance, Warrior Basic Guide | https://www.thebalanceffxiv.com/jobs/tanks/warrior/basic-guide/ | 7.4, 2025-12-27 | lue |
| The Balance, Warrior Best in Slot | https://www.thebalanceffxiv.com/jobs/tanks/warrior/best-in-slot/ | 7.55, 2026-08-27 | lue ; seul le titre de l'ensemble est lisible |
| The Balance, Dark Knight Basic Guide | https://www.thebalanceffxiv.com/jobs/tanks/dark-knight/basic-guide/ | 7.5, 2026-08-14 | lue |
| The Balance, Dark Knight Best in Slot | https://www.thebalanceffxiv.com/jobs/tanks/dark-knight/best-in-slot/ | 7.5, 2026-08-14 | lue ; titres des ensembles et une phrase |
| The Balance, Gunbreaker Basic Guide | https://www.thebalanceffxiv.com/jobs/tanks/gunbreaker/basic-guide/ | 7.4, 2025-12-17 | lue |
| The Balance, Gunbreaker Best in Slot | https://www.thebalanceffxiv.com/jobs/tanks/gunbreaker/best-in-slot/ | 7.4, 2025-12-17 | lue ; seuls les titres des ensembles sont lisibles |
| Allagan Studies, Critical Hit | https://www.akhmorning.com/allagan-studies/stats/crit/ | page « 7.0 », sans date | lue |
| Allagan Studies, Direct Hit | https://www.akhmorning.com/allagan-studies/stats/dh/ | page « 7.0 », sans date | lue |
| Allagan Studies, Parameters | https://www.akhmorning.com/allagan-studies/how-to-be-a-math-wizard/shadowbringers/parameters/ | Shadowbringers (5.x), sans date | lue ; aucune valeur chiffrée par niveau |
| Allagan Studies, Functions | https://www.akhmorning.com/allagan-studies/how-to-be-a-math-wizard/shadowbringers/functions/ | Shadowbringers (5.x), sans date | lue |
| Allagan Studies, Speed | https://www.akhmorning.com/allagan-studies/how-to-be-a-math-wizard/shadowbringers/speed/ | Shadowbringers (5.x), pied de page « 2010 - 2024 » | lue ; crochets de la dernière formule mal équilibrés |
| Allagan Studies, Damage and Healing | https://www.akhmorning.com/allagan-studies/how-to-be-a-math-wizard/shadowbringers/damage-and-healing/ | Shadowbringers (5.x), sans date | lue |
| Console Games Wiki, Materia | https://ffxiv.consolegameswiki.com/wiki/Materia | page modifiée le 2026-04-26 | lue en entier (`curl`) |
| Console Games Wiki, Attributes | https://ffxiv.consolegameswiki.com/wiki/Attributes | page modifiée le 2026-10-13 | lue en entier (`curl`) |
| XIVAPI v2, feuille `BaseParam` | https://v2.xivapi.com/api/sheet/BaseParam?rows=22,27,44,45,46,19&language=fr&fields=Name | version de données `a6763f1ad063eb10` | lue |
| Icy Veins | — | — | non relue : l'annexe la dit illisible (HTTP 403), rien n'en est repris |
| xivgear.app, page de calcul *Skill Speed* | https://math.xivgear.app/math/sks | lue le 2026-12-30 | ouverte dans un navigateur, sans compte ; table « Show By Tier », job WAR, niveaux 100 puis 90 |
| xivgear, code source (dépôt `xiv-gear-planner/gear-planner`) | https://github.com/xiv-gear-planner/gear-planner — fichiers `packages/xivmath/src/xivmath.ts` et `packages/xivmath/src/xivconstants.ts` | branche `main`, commit `bbb59d0` du 2026-12-22 | lus le 2026-12-30 par `gh api` |

## paladin

The Balance, Basic Guide 7.4 (2025-12-17) [R] :
- Ordre : Dégâts de l'arme (arme seule), Force, Critique, Coup direct, Détermination, Ténacité, Vivacité.
- Matérias : Critique sur toutes les pièces sauf dépassement du plafond ; Coup direct dans les cases restantes ; Détermination parfois dans une case, pour une question de marche (*stat tiering*) ; Ténacité rarement, effet faible.
- Vivacité : jugée inefficace pour le Paladin, à éviter autant que possible. Aucun délai chiffré : la page renvoie à un outil externe pour les paliers. D'où le palier de 2,50 s, le délai de base sans Vivacité ajoutée (lecture déduite, pas une phrase du guide).
- Aucun repas nommé ; seule une potion est citée.
- Best in Slot 7.4 : ensembles hébergés sur xivgear.app, aucun délai ni chiffre lisible sur la page.

## guerrier

The Balance, Basic Guide 7.4 (2025-12-27) [R] :
- Ordre : Dégâts de l'arme, très au-dessus de la caractéristique principale, très au-dessus des sous-statistiques. Sous-statistiques : Critique > Vivacité « de confort » > Coup direct >= Détermination > Ténacité ; la page dit que cet ordre vaut aussi pour les matérias.
- Vivacité : pas évitée exprès, mais jamais prioritaire. Délai jugé souple, de 2,50 à 2,30 s. L'ouverture principale est donnée pour 2,50 s.
- Les ouvertures supposent environ 532 de Vivacité, que la page traduit par un délai de 2,47 s (relevé brut de la page). Tranché le 2026-12-30, voir « recoupement-vivacite » : 532 points donnent 2,47 s avec les constantes du niveau 90, mais 2,48 s au niveau 100. Le chiffre du guide suit la formule du niveau 90 ; il est tenu pour périmé et n'est pas repris comme seuil.
- Certains ensembles ont des matérias particulières qui s'écartent de l'ordre habituel.
- Aucun repas nommé.

The Balance, Best in Slot 7.55 (2026-08-27) [R] : l'ensemble mis en avant s'intitule « 2.50 GCD BIS » (équipement conseillé à 2,50 s) ; son contenu n'est pas lisible dans la page. Le journal des modifications du même jour dit qu'un ensemble à 2,45 a été remplacé par un lien vers toutes les options.

## chevalier-noir

The Balance, Basic Guide 7.5 (2026-08-14) [R] :
- Ordre : 1. niveau d'objet, à préférer à de meilleures sous-statistiques ; 2. Critique, sur toutes les pièces sauf si la valeur passe au rouge au sertissage ; 3. Vivacité, si on le souhaite, seulement pour atteindre le délai voulu ; 4. Coup direct dans les cases restantes ; 5. Détermination dans quelques cases, pour une question de marche ; 6. Ténacité rarement.
- Délais : plage courante de 2,40 à 2,50 s. 2,40 et 2,50 s gardent les aptitudes de 60 s parfaitement alignées ; 2,46 s est proposé à qui veut l'essayer ; 2,50 s est la recommandation par défaut. Hors optimisation poussée, le choix de vitesse pèse peu et peut se faire au confort.
- Pour départager le bas de la liste, la page renvoie à xivgear.app.
- Aucun repas nommé ; seule une potion est citée.

The Balance, Best in Slot 7.5 (2026-08-14) [R] : deux ensembles, à 2,50 s et à 2,46 s ; pour celui à 2,50 s, la vitesse se choisit au confort mais cet ensemble est conseillé en général. Aucun chiffre de Vivacité.

## pistosabreur

The Balance, Basic Guide 7.4 (2025-12-17) [R] :
- Aucune priorité de statistiques, aucune mention des matérias, aucun repas.
- Délais et Sans pitié (*No Mercy*) : à 2,50 s, aucun décalage ; à 2,40 s, aucun décalage ; à 2,45 s, aucun décalage seulement avec une latence d'environ 50 ms au plus (ou des extensions tierces), sinon 0,05 s de décalage une fois sur deux ; les autres délais décalent l'effet par rapport aux bonus du groupe (exemple : environ 0,5 s par Sans pitié à 2,42 s).
- Une latence élevée allonge le temps de blocage après chaque action.

The Balance, Best in Slot 7.4 (2025-12-17) [R] : trois ensembles intitulés 2,50, 2,45 et 2,40 ; contenu non lisible dans la page.

## formules

Allagan Studies [R]. Les formules sont celles de la communauté, établies par mesure ; l'éditeur ne les publie pas.
- **Arrondis** : chaque étape des formules est arrondie vers le bas (crochets ⌊ ⌋), d'où des effets qui avancent par marches de 0,1 % (un millième).
- **Niveau 100** : la page *Parameters* ne donne aucune valeur chiffrée. Les exemples de tableur des pages *Critical Hit* et *Direct Hit* utilisent SUB = 420 et DIV = 2780. Valeur MAIN du niveau 100 : non trouvée.
- **Critique** (page *Critical Hit*) : chances (%) = ⌊200 × (CRIT − SUB) / DIV + 50⌋ / 10 ; multiplicateur = (1400 + ⌊200 × (CRIT − SUB) / DIV⌋) / 1000. Au minimum, 5 % de chances et +40 % de dégâts (recoupé par Console Games Wiki, *Attributes*). Une marche tous les 2780 / 200 = 13,9 points au niveau 100, soit tantôt 13, tantôt 14 points.
- **Coup direct** (page *Direct Hit*) : chances (%) = ⌊550 × (CD − SUB) / DIV⌋ / 10 (l'exemple de tableur écrit la même chose en fraction, /1000). Bonus fixe de 25 % (page *Damage and Healing* : multiplicateur 125/100). Une marche tous les 5 ou 6 points environ (2780 / 550).
- **Détermination** (page *Functions*) : f = ⌊130 × (DET − MAIN) / DIV + 1000⌋, en millièmes.
- **Ténacité** (page *Functions*) : f = ⌊100 × (TEN − SUB) / DIV + 1000⌋, en millièmes, sur les dégâts infligés ; sur les dégâts reçus, facteur (2000 − f) / 1000 (page *Damage and Healing*). Elle n'agit sur les soins que pour ceux qu'un tank lance.
- **Vitesse** (pages *Functions* et *Speed*) : f = ⌊130 × (VIT − SUB) / DIV + 1000⌋ ; premier terme du délai = ⌊(2000 − f) × délai de base en ms / 1000⌋, un délai de 2,5 s valant 2500 ms ; les termes de hâte suivent, la dernière formule a des crochets mal équilibrés sur la page. Sans hâte, cela revient au calcul de l'annexe : ⌊⌊(2000 − f) × 2500 / 1000⌋ / 10⌋ / 100.
- **Dawntrail** : les pages *Critical Hit* et *Direct Hit* ont une section « 7.0 » où l'auteur se dit confiant que les valeurs tiennent pour Dawntrail et annonce qu'il les vérifiera : vérification non faite. Les pages *Parameters*, *Functions*, *Speed*, *Damage and Healing* sont écrites pour Shadowbringers et ne parlent pas de Dawntrail.
- Les seuils de Vivacité en points (premier point de chaque délai) sont recoupés plus bas, section « recoupement-vivacite ».

## recoupement-vivacite

Recoupement fait le 2026-12-30 entre le calcul tiré des formules d'Allagan Studies (ci-dessus) et xivgear.app, outil communautaire distinct.

**Lecture dans le navigateur** : page de calcul https://math.xivgear.app/math/sks, ouverte sans compte, rien enregistré. Réglages : table « Show By Tier », job WAR (Guerrier), délai de base 2,5, hâte 0. La page affiche, pour chaque tranche de Vivacité, le délai (*GCD*) correspondant [R].

Niveau 100, tranches lues (Vivacité → délai) :
- 420 à 441 → 2,50 ; 442 à 526 → 2,49 (plusieurs lignes) ; 527 à 612 → 2,48 ; 613 à 697 → 2,47 ; 698 à 783 → 2,46 ; 784 à 869 → 2,45 ; 870 à 954 → 2,44 ; 955 à 1 040 → 2,43 ; 1 041 à 1 125 → 2,42 ; 1 126 à 1 211 → 2,41 ; 1 212 à 1 296 → 2,40.
- Valeurs demandées par le plan : 441 → 2,50 et 442 → 2,49 ; 697 → 2,47 et 698 → 2,46 ; 783 → 2,46 et 784 → 2,45.

Niveau 90, mêmes réglages : 517 à 531 → 2,48 ; 532 à 546 → 2,47.

**Lecture du code source** (dépôt `xiv-gear-planner/gear-planner`, commit `bbb59d0` du 2026-12-22) [R] :
- `packages/xivmath/src/xivmath.ts`, fonction `sksToGcd` : délai = ⌊⌊(1000 − ⌊130 × (VIT − SUB) / DIV⌋) × délai de base⌋ × (100 − hâte) / 1000⌋ / 100, le délai de base valant 2,5. Sans hâte, c'est le même calcul que celui de l'annexe de la conception (écriture différente, résultat identique point par point de 420 à 1 399, vérifié par un petit calcul en fractions exactes).
- `packages/xivmath/src/xivconstants.ts` : niveau 100, `baseSubStat` 420 et `levelDiv` 2780 (commentés « Updated ») ; niveau 90, `baseSubStat` 400 et `levelDiv` 1900.

**Comparaison des dix seuils** (premier point de chaque délai, niveau 100) :

| Délai | Calcul (Allagan Studies) | xivgear, page lue | xivgear, code recalculé |
|---|---|---|---|
| 2,49 s | 442 | 442 | 442 |
| 2,48 s | 527 | 527 | 527 |
| 2,47 s | 613 | 613 | 613 |
| 2,46 s | 698 | 698 | 698 |
| 2,45 s | 784 | 784 | 784 |
| 2,44 s | 870 | 870 | 870 |
| 2,43 s | 955 | 955 | 955 |
| 2,42 s | 1 041 | 1 041 | 1 041 |
| 2,41 s | 1 126 | 1 126 | 1 126 |
| 2,40 s | 1 212 | 1 212 | 1 212 |

Les dix seuils concordent : ils passent `[V]` dans la note `marches-de-statistiques`. Réserve : les deux sources sont communautaires et partagent les mêmes constantes du niveau 100 ; aucune ne vient de l'éditeur.

**Cas du guide du Guerrier** (« 532 pour 2,47 s ») : au niveau 100, 532 points donnent 2,48 s (tranche 527 à 612) ; au niveau 90, 532 est le premier point de 2,47 s. Le chiffre du guide correspond donc à la formule du niveau 90 (SUB 400, DIV 1900) ; il est tenu pour périmé.

## materia

Console Games Wiki, *Materia* (modifiée le 2026-04-26) [R] :
- Grades XI et XII : équipement de niveau 91 à 100, niveau d'objet 690 et plus, apparus en 7.0. Le XI se sertit dans toutes les cases, y compris en sertissage avancé ; le XII seulement dans la première case de sertissage avancé.
- Valeurs : +18 pour le grade XI, +54 pour le grade XII, identiques pour Critique, Coups nets, Détermination, Vivacité, Célérité, Ténacité et Piété.
- Plafond par pièce : chaque pièce a un maximum (un « budget ») par sous-statistique, qui dépend de son type et de son niveau d'objet ; ce maximum est géré séparément pour chaque statistique et affiché dans la fenêtre de sertissage. Exemple de la page : une pièce de torse de niveau d'objet 300 donne au plus +110 d'une même sous-statistique.
- La plupart des pièces portent deux sous-statistiques, dont une déjà à son maximum ; une matéria de la même statistique y est donc perdue, et l'intérêt du sertissage est de compléter la seconde ou d'en ajouter une troisième.
- Quand une valeur passe au rouge dans la fenêtre de sertissage, tout ou partie de la matéria choisie n'aura pas d'effet : la statistique a dépassé son maximum.
- En donjon synchronisé sous le niveau d'objet de la pièce, les matérias serties sont désactivées.

## attributs

Console Games Wiki, *Attributes* (modifiée le 2026-10-13, lue en entier le 2026-12-30) [R] :
- Critique : augmente à la fois la fréquence et la force des coups critiques ; minimum 5 % de chances et +40 % de dégâts ; souvent jugée la sous-statistique la plus importante pour les dégâts.
- Coups nets (*Direct Hit Rate*) : augmente la fréquence des coups nets, qui font 25 % de dégâts en plus, pourcentage fixe. Un coup à la fois critique et net multiplie les deux bonus. Les soins ne sont jamais des coups nets.
- Détermination : augmente dégâts et soins à chaque coup ; effet plus faible par coup que Critique ou Coups nets, mais toujours actif.
- Vivacité : raccourcit le délai et l'incantation des techniques d'arme et des attaques automatiques, pas des aptitudes ni des sorts ; on la monte jusqu'au délai voulu puis on l'évite, parce qu'un délai plus court peut décaler la rotation par rapport aux bonus de 2 minutes.
- Célérité (*Spell Speed*) : raccourcit le délai et l'incantation des sorts, pas des aptitudes ni des techniques d'arme ; même logique de palier que la Vivacité.
- Piété (*Piety*) : augmente la régénération des PM en combat ; ne s'applique que si le rôle est soigneur.
- Ténacité : dégâts infligés, soins et dégâts reçus ; ne s'applique que si le rôle est tank. Jugée peu souhaitable, évitée par les matérias et les ensembles conseillés.

## noms-du-jeu

XIVAPI v2, feuille `BaseParam`, `language=fr`, lue le 2026-12-30 (version de données `a6763f1ad063eb10`) [O] : 22 Coups nets, 27 Critique, 44 Détermination, 45 Vivacité, 46 Célérité, 19 Ténacité. The Balance écrit *Direct Hit* ; le nom du jeu est « Coups nets ». Les anciennes notes de job disent « Coup direct ».
Même source, feuille `Action`, ligne 16138, lue le 2026-12-30 [O] : *No Mercy* s'appelle « Sans pitié ».
