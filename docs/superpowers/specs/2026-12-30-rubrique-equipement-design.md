# Rubrique « Équipement » — conception

Date : 2026-12-30. État : à valider.

Maquette de référence (privée, cliquable, exemple du tank) : <https://claude.ai/artifact/NonfELjFmdcwgsW6u4YwFH>. Sa source est copiée à côté de ce document : `2026-12-30-rubrique-equipement-maquette.dc.html` (les textes y sont lisibles tels quels, les données par job sont dans le script en fin de fichier). Elle fixe le contenu, l'ordre et les trois images ; le site reprend ses propres composants et son `global.css`, pas le code de la maquette. **En cas d'écart, ce document l'emporte sur la maquette.**

## Intention

Le site « Une heure en Éorzéa » dit comment débloquer les choses, pas comment s'équiper. La base contient pourtant la matière : les paliers d'équipement au niveau 100, une note `statistiques-materias.md` pour 21 jobs sur 23, le système des matérias. Rien de tout cela n'est sur le site, et les explications du « pourquoi » (ce que fait chaque statistique, pourquoi telle priorité) n'existent qu'en `[M]`.

On veut **une rubrique qui mène un joueur occasionnel de « quoi viser ensuite » à « je comprends ce que je règle »**, sans l'obliger à tout lire : chaque étape suffit à elle seule.

## Buts

Décidés par le propriétaire du site les 2026-12-29 et 2026-12-30 :

- **Trois temps, dans l'ordre** : 1. quoi faire ensuite ; 2. quelles statistiques comptent et pourquoi, avec les priorités et les plafonds ; 3. comment les optimiser.
- **Un ensemble cohérent, pédagogique et visuel** : le même langage d'images d'une page à l'autre.
- **Le « pourquoi » ne repose pas sur un seul outil** : une calculatrice peut exister, mais d'autres images expliquent le fonctionnement.
- **Par rôle d'abord** : les priorités sont données par rôle ; un job reçoit sa fiche quand sa note est relue.
- **Le temps 2 a un bloc par job** : ordre des statistiques et palier de vitesse à viser, avec la source.
- **Rien n'est développé avant validation de cette conception.**

## Hors périmètre

- Les listes d'équipement idéal pièce par pièce (« BiS ») et la simulation d'un équipement complet : on renvoie à xivgear.app.
- Artisans et récolteurs : leurs notes existent, leur rubrique viendra à part.
- Le JcJ, le sertissage avancé en détail (un encart « pour aller plus loin » suffit).
- Les vrais plafonds de statistique par pièce, tirés des données du jeu (voir « Lots suivants »).
- La synchronisation du niveau d'objet saisi avec le compte.
- L'équipement d'Evercold (8.0) : rien n'est écrit avant sa sortie.

## À éviter absolument

- Un chiffre `[M]` ou `[?]` affiché comme un fait.
- Un chiffre sans source ni date de patch visibles sur la page.
- Un appel réseau ajouté par la rubrique, ou une icône, capture ou police de Square Enix.
- Du jargon non expliqué : « GCD », « BiS », « overmeld », « cap » ne paraissent pas sans leur traduction (« délai entre deux actions », « palier », « plafond »).
- Une page qui laisse croire qu'il faut optimiser pour jouer : chaque temps s'ouvre sur « L'essentiel », qui dit quand on peut s'arrêter.
- Un nom français inventé (statistique, matéria, repas, action).
- Une rubrique qui affiche encore les paliers de la 7.x comme actuels après la sortie de la 8.0.

## Contraintes

- Site statique Astro ; `site/src/data/*.json` est généré par `tools/site_data.py` et jamais édité à la main.
- Les phrases éditoriales ne disent que ce que la base confirme : **toute affirmation de la rubrique doit d'abord exister dans une note de `.kb/`**, avec son étiquette.
- La base décrit le patch 7.58 au 2026-12-06 ; Evercold sort le 2027-02-23 et refond l'équipement. Les notes concernées portent `perime_apres: 2027-02-19`.
- Les noms français officiels se lisent dans XIVAPI v2 (`language=fr`).
- État des notes `statistiques-materias.md` sur `main` au 2026-12-30 : 6 en `R`, 9 en `M`, 6 en `?`. Tanks : Paladin, Guerrier, Chevalier noir en `R` ; Pistosabreur en `?` (son guide ne donne pas d'ordre de statistiques).
- Un précédent existe pour ce genre de contenu : les guides de job (`tools/jobs/<job>.yaml`, validés et complétés par `tools/maitrise.py`, appelés depuis `site_data.py`, rendus par `site/src/pages/jobs/[job].astro`). La rubrique suit le même schéma.

## Approches envisagées

1. **Une rubrique dédiée en trois temps, tirée d'un fichier éditorial validé — retenue (choix du propriétaire : « un mélange accessible des trois »).** Elle réunit les trois pistes présentées le 2026-12-29 : l'échelle des paliers, le bloc par job, l'atelier d'explications. Un seul parcours, un sélecteur de rôle, des images communes.
2. **Enrichir seulement les pages de job existantes — écartée.** Pas de point d'entrée pour celui qui veut juste savoir quoi viser, et impossible de commencer par rôle.
3. **Des notes de guide seules, rendues sous `/notes/` — écartée.** Le texte y est, mais aucune image manipulable : le « pourquoi » resterait une liste.
4. **Les 23 jobs dès le départ — écartée par le propriétaire.** Quinze notes à relire pour des valeurs qui changent huit semaines plus tard.

## Conception

### Pages

- `/equipement/` : la rubrique. En-tête, sélecteur de rôle, les trois temps. Entrée « Équipement » dans la navigation de `Base.astro`, entre « Jobs » et « Vol ».
- Les trois temps sont trois sections de la même page, présentées en onglets quand JavaScript est actif (un seul visible, bouton « suite » en bas), **empilées et toutes lisibles sans JavaScript**. Chaque temps a une ancre (`#viser`, `#comprendre`, `#regler`) pour les liens. *(Mon choix : une seule page par rôle garde le parcours visible d'un coup d'œil, comme dans la maquette.)*
- Un rôle = une adresse : `/equipement/tank/`, etc. `/equipement/` affiche le temps 1, commun à tous, et invite à choisir un rôle pour les temps 2 et 3. Seuls les rôles publiés sont proposés ; pas de page vide « à venir ».
- Liens croisés : la page d'un job (`/jobs/<job>/`) renvoie vers la fiche de son rôle ; le bloc par job renvoie vers la page du job.

### Temps 1 — Quoi faire ensuite

- Un champ « Votre niveau d'objet moyen » (690 à 800), gardé dans le navigateur sous une clé à part (`ff14g:equipement`), jamais envoyé au compte. Sans saisie, l'échelle s'affiche entière, sans marche mise en avant.
- L'échelle des paliers, tirée de `game.guides.niveau-max.equipement-par-paliers` : équipement d'épopée et de donjons ; mémoquartz Mathematics (750 à 760, sans plafond) ; mémoquartz Mnemonics (780 à 790, 900 par semaine) ; raids normaux ; matérias. Chaque marche porte un état : fait, prochaine marche, ensuite, facultatif.
- Règle de la marche mise en avant, déduite des deux fourchettes de la note : sous 750, la prochaine marche est Mathematics ; de 750 à 779, Mnemonics ; à 780 et plus, l'essentiel est fait et les marches suivantes sont proposées, pas prescrites. La marche « épopée et donjons » n'a pas de chiffre : elle est « faite » dès qu'un niveau d'objet est saisi.
- « Raids normaux » et « matérias » portent l'état « facultatif ». C'est un conseil du site, validé par le propriétaire sur la maquette, et la page le formule comme tel (« notre conseil »), car la note ne l'étiquette que `[M]`.
- Un bloc « L'essentiel » dont la phrase dépend de la marche atteinte.
- Le bandeau Evercold (ne rien acheter avec des gils, dépenser les mémoquartz de poétique).
- Le temps 1 ne dépend pas du rôle.

### Temps 2 — Ce qui compte, et pourquoi

Dans l'ordre :

1. **L'essentiel** : le niveau d'objet d'abord, puis la statistique de tête du rôle.
2. **L'ordre du rôle** : cinq cartes au plus, chacune avec une phrase « ce que ça fait ». C'est ce que les jobs relus du rôle ont en commun ; ce qui diverge est mis « à part » et renvoyé au bloc par job. Pour le tank : Critique, Coup direct, Détermination, Ténacité (rarement), et la Vivacité à part.
3. **Selon votre job** : un sélecteur des jobs du rôle. Pour le job choisi : son ordre, avec une précision par ligne ; le ou les paliers de vitesse à viser, les points de vivacité nécessaires et leur équivalent en matérias ; la raison en une phrase ; la source, son patch et sa date ; l'étiquette de fiabilité. **La fiabilité se juge par affirmation, pas par note** : chaque champ d'une fiche (ordre, paliers) cite sa source et porte sa propre étiquette. Un champ sans source fiable est remplacé par celui du rôle, et la fiche porte alors « À relire ». Exemple du premier lot : le Pistosabreur affiche ses trois paliers de vitesse, sourcés, et l'ordre du rôle à la place du sien, que son guide ne donne pas.
4. **Pourquoi : ce qu'une seule matéria vous donne** : pour chaque statistique, l'effet de 54 points, en clair.
5. **L'escalier** : image manipulable des marches de vivacité, de 2,50 à 2,40 s (curseur, délai obtenu, points manquants, actions gagnées en cinq minutes). Un délai plus court cité par un guide (2,30 s pour le Guerrier) reste du texte. L'équivalent en matérias se compte **depuis la valeur du curseur** (« il vous manque 86 points, soit 2 matérias »), jamais depuis zéro : les pièces portent parfois déjà de la vivacité. La fiche du job donne le total de points à atteindre, sans le convertir en matérias. Les paliers conseillés pour le job choisi y sont marqués. Une phrase rattache le critique à la même règle.
6. **D'où viennent ces chiffres** : sources, nature des formules, patch.

Le texte du bloc 3 distingue les deux plafonds : le **palier de vitesse**, propre au job, et le **plafond par pièce**, commun à tous et traité au temps 3.

### Temps 3 — Comment optimiser

1. **L'essentiel** : la statistique de tête dans chaque case normale, sauf valeur en rouge.
2. **La jauge qui déborde** : image manipulable d'une pièce, trois matérias à essayer, part gagnée et part perdue. Au premier lot, **les valeurs sont une illustration, annoncée comme telle** ; la règle enseignée est celle du jeu (« la valeur passe au rouge »).
3. **Le geste, pas à pas** : cinq étapes (pièce la plus haute d'abord, matéria de tête, statistique suivante si rouge, sertisseur PNJ et son coût, repas facultatif).
4. **Pour aller plus loin** : sertissage avancé, simulation d'un équipement complet.

### Les trois images communes

| Image | Ce qu'elle enseigne | Où |
|---|---|---|
| L'échelle | on avance marche par marche, et on peut s'arrêter | temps 1 |
| L'escalier | les points ne comptent que par marches (arrondi vers le bas) | temps 2 |
| La jauge qui déborde | une pièce a un maximum par statistique | temps 3 |

Chacune a un équivalent texte (`aria-label` ou tableau) et reste lisible sans JavaScript : l'escalier devient un tableau des marches, la jauge trois cas figés.

### Données : d'où vient chaque chose

- **Fichier éditorial** `tools/equipement.yaml` : l'échelle, et par rôle l'ordre, les phrases, les fiches de job (ordre, paliers visés, raison, source, date). Chaque entrée cite l'identifiant de la note de la base qui la confirme, comme les fiches de job.
- **Validation et calcul** `tools/equipement.py`, appelé par `site_data.py`, qui écrit `site/src/data/equipement.json`. Il refuse :
  - une entrée sans note source, ou dont la note n'existe pas ;
  - un champ de fiche de job (ordre, paliers) dont l'affirmation source, dans la note, n'est étiquetée ni `O`, ni `R`, ni `V` ;
  - un nom de statistique, de matéria ou de repas absent des données du jeu.
- **Noms français** : `tools/cache_jeu.py` télécharge en plus ce qu'il faut pour nommer les statistiques (`BaseParam`), les matérias et les repas cités (`Item`). Le choix des champs est laissé à l'implémenteur, d'après `.kb/api/donnees/xivapi/`.
- **Calculs faits à la construction, pas dans le navigateur** : la table des marches de vivacité (seuil en points pour chaque délai de 2,50 à 2,40 s) et « ce que donnent 54 points » sont calculées en Python à partir des formules, testées, et écrites dans le JSON. Le navigateur ne fait que lire la table. *(Mon choix : une seule mise en œuvre de la formule, testable, et un site qui reste correct sans JavaScript.)*
- **Code du navigateur** : fonctions pures dans `site/src/lib/equipement.ts` (marche pour un niveau d'objet, marche pour une vivacité, part gagnée et perdue), testées par `task test:site`.

### La base d'abord

Avant toute page, la base reçoit ce que la maquette affiche et qu'elle ne contient pas, sources compilées dans `sources/` :

- **L'ordre des statistiques par rôle** : une note par rôle publié (`game.roles.tank.statistiques` au premier lot), qui résume ce que les notes de job relues ont en commun et renvoie à elles. Sa fiabilité est celle de ses sources.
- **Ce que fait chaque statistique** : `game.roles.notions-de-combat.statistiques` passe de `M` à une note sourcée (formules Allagan Studies, page Attributes du Console Games Wiki).
- **Les marches** : une note sur l'arrondi et les paliers (une marche de critique tous les 14 points environ, une marche de vivacité tous les 85 environ).
- **Le plafond par pièce** : une note sur la règle du maximum par statistique et de la valeur en rouge (Console Games Wiki, page Materia). Valeurs des matérias XI (+18) et XII (+54).
- **Les paliers de vitesse des tanks** : ajout aux quatre notes `statistiques-materias` des tanks, d'après les guides The Balance relus le 2026-12-30 (Paladin 2,50 s ; Guerrier 2,50 s, jouable jusqu'à 2,30 s ; Chevalier noir 2,50 s ou 2,46 s ; Pistosabreur 2,50, 2,45 ou 2,40 s).
- **Lexique** : « palier de vitesse », « plafond », « marche », avec l'anglais.

### Fiabilité affichée

- Trois étiquettes visibles : « Source officielle », « Source tierce relue », « À relire ». Elles traduisent `O`, `R`/`V`, `M`/`?`.
- Les formules sont celles de la communauté (Allagan Studies), non publiées par l'éditeur, et leur auteur ne les a pas revérifiées pour Dawntrail : la page le dit.
- **Contrôle avant publication** : les seuils de vivacité calculés sont recoupés avec une source indépendante (xivgear.app) pour au moins trois marches. L'implémenteur le fait dans un navigateur, en réglant la vivacité d'un équipement de tank de niveau 100 et en lisant le délai affiché ; il consigne les valeurs lues et la date dans `sources/`, et rend compte au propriétaire avant de construire la page. Le guide du Guerrier cite « 532 pour 2,47 s », ce qui contredit le calcul (2,48 s) et correspond à la formule du niveau 90 : ce point doit être tranché. **Si le recoupement échoue ou ne peut pas être fait, la rubrique affiche les délais visés sans nombre de points**, et l'escalier sans graduation chiffrée ; la table calculée reste dans l'outil et ses tests, mais n'est pas écrite dans le JSON.
- **Relecture du propriétaire** : chaque rôle porte dans le fichier éditorial un drapeau `brouillon`, comme les fiches de job. Un rôle en brouillon n'est pas construit sur le site public. Le propriétaire le lève après avoir relu les phrases.

### Evercold

- `equipement.json` porte la date `perime_apres` des notes dont il dépend.
- Passé cette date, la page affiche en tête un bandeau « Cette rubrique décrit l'équipement d'avant Evercold » (comparaison de dates dans le navigateur, sans réseau), et `site_data.py` le signale à la construction.
- Ce qui est écrit pour durer : les trois images, les explications, le format du fichier éditorial. Ce qui sera à refaire : l'échelle, les valeurs, les paliers.

### Tests et contrôles

- `task test` : validation du fichier éditorial (cas refusés ci-dessus), table des marches (valeurs attendues fixées dans le test), effets de 54 points.
- `task test:site` : fonctions de `site/src/lib/equipement.ts`.
- `task verify` reste vert ; `kb_check.py` finit sur `0 erreur(s)`.
- Contrôle de rendu des trois temps, avec et sans JavaScript, largeur de téléphone comprise.

## Relevés du 2026-12-30

Lus pendant la conception, pas encore dans `sources/` ni dans la base : le premier lot commence par les y consigner, en relisant chaque page.

**Guides The Balance** (`https://www.thebalanceffxiv.com/jobs/tanks/<job>/basic-guide/` et `/best-in-slot/`) :

| Job | Patch, date | Palier de vitesse | Ordre |
|---|---|---|---|
| Paladin | 7.4, 2025-12-17 | non chiffré : vivacité jugée inefficace, à éviter sans sacrifier le niveau d'objet (d'où 2,50 s) | Critique, Coup direct (cases restantes), Détermination (parfois une case, pour une marche), Ténacité (rarement) |
| Guerrier | guide 7.4, 2025-12-27 ; équipement 7.55, 2026-08-27 | équipement conseillé à 2,50 s ; jouable de 2,50 à 2,30 s | Critique > Vivacité de confort > Coup direct >= Détermination > Ténacité |
| Chevalier noir | 7.5, 2026-08-14 | 2,50 s en cas de doute ; 2,46 s en variante de confort ; plage 2,40 à 2,50 s | niveau d'objet, Critique, Vivacité jusqu'au palier, Coup direct, Détermination (quelques cases), Ténacité (rarement) |
| Pistosabreur | 7.4, 2025-12-17 | 2,50, 2,45 et 2,40 s gardent Sans pitié aligné ; 2,45 s demande une connexion rapide | non donné |

Aucun de ces guides ne nomme de repas. Les pages Icy Veins correspondantes refusent la lecture automatique.

**Formules, Allagan Studies** (`https://www.akhmorning.com/allagan-studies/`, pages `stats/crit/`, `how-to-be-a-math-wizard/shadowbringers/` : `parameters/`, `functions/`, `speed/`, `damage-and-healing/`). Pages écrites pour Shadowbringers ; l'auteur se dit confiant pour Dawntrail sans l'avoir vérifié.

- Niveau 100 : SUB = 420, DIV = 2780. MAIN non trouvé (la détermination ne se calcule donc pas en valeur absolue, seulement en écart).
- Chances de critique (%) : ⌊200 × (CRIT − SUB) / DIV + 50⌋ / 10. Multiplicateur de critique : ⌊200 × (CRIT − SUB) / DIV + 1400⌋ / 1000.
- Chances de coup direct (%) : ⌊550 × (CD − SUB) / DIV⌋ / 10 ; bonus fixe de 25 %.
- Détermination : ⌊130 × (DET − MAIN) / DIV + 1000⌋ / 1000. Ténacité : ⌊100 × (TEN − SUB) / DIV + 1000⌋ / 1000, appliquée aux dégâts infligés et, inversée, aux dégâts reçus.
- Vitesse : f = ⌊130 × (VIT − SUB) / DIV + 1000⌋ ; délai = ⌊⌊(2000 − f) × 2500 / 1000⌋ / 10⌋ / 100 pour un délai de base de 2,5 s, sans hâte.
- Une marche de critique tous les 13,9 points (2780 / 200), soit 13 ou 14.

**Calculs faits à partir de ces formules** (les miens, à recouper) : premier point de vivacité de chaque délai : 2,49 s à 442 ; 2,48 à 527 ; 2,47 à 613 ; 2,46 à 698 ; 2,45 à 784 ; 2,44 à 870 ; 2,43 à 955 ; 2,42 à 1 041 ; 2,41 à 1 126 ; 2,40 à 1 212. Effet de 54 points : critique +0,3 à 0,4 % de chances ; coup direct +1 % ; détermination +0,2 à 0,3 % ; ténacité +0,1 à 0,2 %.

**Console Games Wiki** : page `Materia` : matérias de combat XI à +18 et XII à +54 ; chaque pièce a un maximum par statistique, géré séparément ; la valeur s'affiche en rouge dans la fenêtre de sertissage quand tout ou partie de la matéria n'aurait pas d'effet ; le grade XII ne va pas au-delà de la première case de sertissage avancé. Page `Attributes` : bonus de coup direct fixe à 25 % ; ténacité réservée au tank.

## Lots

1. **Le socle et le tank** : notes de la base, fichier éditorial, outil de validation, page, trois images, rôle de tank complet. Le temps 1 sert déjà tous les rôles.
2. **Un lot par rôle restant** (soigneur, mêlée, distance, magie) : relecture des notes du rôle, ajout au fichier éditorial. Pas de code nouveau attendu.

Lots suivants possibles, non engagés : vrais plafonds par pièce tirés des données du jeu ; refonte après la 8.0.

## Laissé à l'implémenteur

- Le format exact de `tools/equipement.yaml` et de `equipement.json`.
- Les tables et champs XIVAPI à ajouter au cache.
- Le découpage en composants Astro et le détail du style, dans l'esprit de la maquette et de `global.css`.
- La forme du repli sans JavaScript, tant que tout le contenu reste lisible.
- Le libellé exact des phrases, sous réserve qu'elles ne disent que ce que la base confirme et qu'elles soient relues par le propriétaire.
