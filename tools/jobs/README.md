# Fiches de job

Une fiche `tools/jobs/<job>.yaml` est la partie éditoriale d'un guide de job : elle choisit, classe et commente les actions du jeu. `tools/maitrise.py` la complète avec les données du jeu (noms, niveaux, icônes, recharges), la valide et produit, pour chaque palier de niveau (50, 60, 70, 80, 90, 100), les sorts à afficher et les phases de la rotation. `familles.yaml` déclare, par rôle, les colonnes de l'aide-mémoire.

## Format d'une fiche

```yaml
brouillon: true
sources: [game.jobs.astromancien.rotation]      # identifiants de notes de la base, au moins un
mode_d_emploi:
  - {titre: "À quoi sert l'Astromancien", texte: "…"}
titres_familles: {bonus: "Kardia, Eukrasia et jauge"}   # facultatif : titre d'une colonne pour ce job seulement
actions:                                         # clé = identifiant utilisé par les phases
  Dignité essentielle:                           # une action du jeu : la clé est son nom officiel
    famille: soin-cible
    priorite: moment
    fait: "…"
    quand: "…"
    par_palier: {50: {quand: "…"}}               # facultatif : variante de fait, quand, pastille ou position (autre clé refusée)
    pastille: "carte"                            # facultatif : remplace la recharge affichée
    position: cote                               # facultatif : cote | derriere, pour un coup à donner de côté ou par derrière
    occupe_gcd: true                             # facultatif : aptitude selon le jeu, mais qui prend la place d'un coup
    memo: true                                   # défaut true ; false = page du job seulement
  Malfaisance:
    lignee: [Malfaisance, Malfaisance II, Malfaisance III, Malfaisance IV, Malfaisance en chute]
    famille: degats
    …
  Tirage astral / ombral:
    groupe: [Tirage astral, Tirage ombral]
    …
paliers:
  100:
    phases:
      - id: ouverture
        titre: "Ouverture"
        note: "…"
        source: "https://… ou game.jobs.astromancien.rotation"
        nature: composee                         # publiee | composee | derivee
        memo: true                               # défaut false ; true = affichée sur l'aide-mémoire, 4 au plus par palier
        avant: [Étoile terrestre]
        pas:
          - {gcd: Malfaisance, entre: [Vitesse de la lumière]}
          - {repete: "× 8"}
          - libre: "si allumée"                  # facultatif : cadre en pointillé autour de pas qui ne sont pas fixes
            pas:
              - {gcd: Malfaisance}
```

Une entrée d'`actions` est soit une action seule (clé = nom officiel), soit une `lignee` (à un palier, c'est la dernière action apprise de la liste qui s'affiche, avec son nom et son icône), soit un `groupe` (libellé = la clé, icône de la première action apprise). Le tempo d'un groupe (GCD ou aptitude), donc sa pastille et sa place dans une frise, est celui de sa première action apprise au palier : un groupe qui mêle GCD et aptitudes est jugé sur elle. Les phases désignent des entrées par leur clé.

Les colonnes sont celles du rôle (`familles.yaml`) : leur identifiant et leur ordre ne changent pas d'un job à l'autre. Quand le titre d'une colonne ne convient pas à un job (« Cartes et bonus » pour le Sage, qui n'a pas de cartes), `titres_familles` le remplace pour ce job seul : clé = identifiant de la famille, valeur = titre affiché. Une famille inconnue ou un titre vide est refusé ; sans ce champ, les titres du rôle s'affichent.

La pastille se résout dans cet ordre : `par_palier[palier].pastille`, puis `pastille` de l'entrée, puis la valeur calculée (« GCD » ou la recharge du jeu). Les recharges du jeu ignorent les traits (ex. 60 s dans les données, 40 s à partir du niveau 94) : corriger au palier concerné.

Dans une phase, chaque pas `{gcd, entre}` est vérifié au palier : `gcd` doit être une action de GCD (sort ou technique), chaque élément d'`entre` une aptitude, et `entre` ne compte pas plus de deux éléments. `avant` n'est pas contraint.

`occupe_gcd: true` déclare une action que le jeu classe en aptitude mais qui prend la place d'un coup : les signes et les ninjutsu du Ninja, dont l'infobulle dit « partage le temps de recharge des techniques d'arme ». L'entrée est alors traitée comme une action de GCD à tous les paliers : acceptée en `gcd`, refusée en `entre`, pastille de la couleur des GCD. À n'écrire que si l'infobulle le confirme. Le champ est refusé sur une entrée dont toutes les actions sont déjà des actions de GCD (il ne servirait à rien), et sa valeur doit être `true` ou `false`.

Un pas peut se passer de `gcd` : `{entre: [Combat acharné, Imperator]}` dessine des aptitudes lancées avant le premier GCD de la phase (une rafale qui s'ouvre par ses bonus). Les mêmes contrôles s'appliquent à `entre`. Un pas `{repete: "…"}` est un texte libre posé sur la frise : « × 8 », « en boucle », « 3 coups de remplissage ».

Un pas `{libre: "…", pas: […]}` entoure d'un cadre en pointillé des pas qui ne sont pas fixes, avec son étiquette au-dessus. Il sert à trois choses, que l'étiquette distingue :

- un coup qui ne part que sous condition : `libre: "si allumée"` autour du seul coup concerné ;
- deux coups au choix : `libre: "au choix"` (ou la règle en deux mots, « selon le mana ») autour des deux coups, séparés par un `{repete: "ou"}` ;
- une suite dont l'ordre est libre : `libre: "ordre libre"` autour de toute la suite.

`pas` contient des pas ordinaires (`gcd`, `entre`, `repete`), avec les mêmes contrôles ; il lui faut au moins une action, et un cadre ne contient pas d'autre cadre. L'étiquette est obligatoire et tient en 20 caractères : le cadre s'élargit pour elle, et la place manque sur l'aide-mémoire en 1080p. Une aptitude qui ne dépend pas de la condition reste hors du cadre, dans un pas sans `gcd` placé juste après. Quand une frise a un cadre, la légende ajoute « En pointillé : ce qui n'est pas fixe, l'étiquette dit pourquoi. » Sur l'aide-mémoire, la largeur du bandeau se partage selon le nombre de pas, ceux des cadres compris ; dans un bandeau qui a un cadre, aucune frise ne reçoit moins que sa propre largeur.

Une jauge n'a pas de champ : son coût se lit dans l'infobulle officielle et s'écrit dans la `pastille` de l'action (« 50 de jauge »), sa règle dans le mode d'emploi. De même pour une action à charges (« 30 s ×2 ») ou une action de suite dont la recharge du jeu n'a pas de sens (« suite » au lieu de « 1 s »).

`position` marque un coup qui frappe plus fort de côté (`cote`) ou par derrière (`derriere`) : la frise écrit « côté » ou « derrière » sous son icône, la liste des sorts ajoute une pastille « de côté » ou « par derrière ». C'est une propriété de l'action, pas d'un pas de frise ; toute autre valeur est refusée. Sans le champ, rien ne change. Quand la position ne vaut qu'à certains paliers (une `lignee` dont une seule forme a un positionnel : Attaque sournoise, puis Kunai explosifs au niveau 92), elle s'écrit dans `par_palier` : celle du palier l'emporte sur celle de l'entrée, et un palier qui n'en donne pas prend celle de l'entrée. Pour qu'un palier reste sans marque, ne pas en mettre sur l'entrée : seulement dans les paliers concernés.

Priorités : `toujours`, `pret`, `moment`, `urgence`. Les noms se comparent sans tenir compte de la casse, de l'apostrophe typographique ni des espaces insécables ; entre deux actions de même nom, on retient celle dont `joueur` est vrai, puis le plus petit identifiant ; l'homonyme écarté n'apparaît jamais. Le nom affiché d'une action seule ou d'une lignée est le nom officiel du jeu ; la clé de la fiche ne sert de libellé que pour un `groupe`, et reste l'identifiant des phases.

## Ce que le format ne décrit pas encore

Les vingt et un jobs de combat ont une fiche, relue par le propriétaire et publiée. Ce qui suit garde, job par job, ce que l'écriture a appris du format. Trois manques relevés en écrivant les quatorze dernières fiches ont été comblés depuis : l'aptitude qui prend la place d'un coup (`occupe_gcd`), le pas sous condition, au choix ou d'ordre libre (`libre`), la position qui change selon le palier (`par_palier`). Les sept premières fiches publiées (Astromancien, Paladin, Pictomancien, Rôdeur vipère, Machiniste, Sage, Chevalier noir) ne s'en servent pas : y recourir demande une relecture du propriétaire.

Restent du texte, par décision : les jauges et leurs seuils, les effets à entretenir (dégâts sur la durée, bonus de combo), les boutons qui se transforment (pastilles, `lignee`, `groupe`).

### Paladin

Fiche écrite et publiée (`paladin.yaml`, premier tank). Ce que l'essai a donné :

- **Combo à trois coups.** Trois `gcd` alignés : bien exprimé.
- **Effets à dépenser.** La boucle hors rafale se dessine en « ordre conseillé » (combo, Absolution, Oraison, Sépulcre, Esprit saint) ; l'échéance « avant la prochaine Autorité royale » reste dans la `note` et les `quand`. La frise montre un ordre valable, pas la liberté de placement.
- **Rafale toutes les 60 s.** Une phase titrée « Toutes les 60 s ». Elle s'ouvre par deux aptitudes : c'est ce qui a demandé le pas sans `gcd`. « Trois coups de remplissage » passe par `repete`.
- **Multi-cibles.** Une phase « Plusieurs ennemis » ; le seuil qui change avec le niveau s'écrit dans `par_palier` et dans la note.
- **Ouverture.** Non dessinée : la base n'en donne que le principe (l'ouverture du guide n'est publiée qu'en image). Une phrase dans la note de la rafale.
- **Jauge de serment.** Par la `pastille` et le mode d'emploi, sans champ.
- **Colonnes.** Cinq familles pour le tank : dégâts en continu, rafale, se protéger, protéger le groupe, tenir les ennemis. Une seule colonne de dégâts (15 sorts) faisait défiler l'aide-mémoire en 1080p : une colonne ne tient qu'une dizaine de sorts à 14 px.
- **Défensifs.** Pas de frise : ils se placent devant un gros coup, pas dans une rotation. Les colonnes « Se protéger » et « Protéger le groupe », rangées par priorité, suffisent.
- **Boutons qui se transforment.** Oraison, Sépulcre et les trois Lames ont leur entrée (`memo: false`) pour que la frise montre leur icône ; l'aide-mémoire ne garde que le premier de chaque chaîne.

Les coups de remplissage sont libres alors qu'un combo se joue dans l'ordre : un cadre `libre` peut maintenant le montrer ; la fiche publiée ne s'en sert pas.

### Machiniste

Fiche écrite, relue par le propriétaire et publiée (`machiniste.yaml`, premier DPS à distance physique), sans changement de format. Les colonnes du rôle sont sous la clé `dps-distance-physique` de `familles.yaml` (la clé que `site_data.py` donne au Barde, au Machiniste et au Danseur) : dégâts en continu, gros coups à recharge, jauges, rafale de 2 minutes, groupe et survie.

- **Combo et remplacements.** Trois `gcd` alignés ; les tirs « chauffés », Ancre aérienne, la Reine, Double échec et Échec et mat sont des `lignee`.
- **Deux jauges.** Coût dans la `pastille` (« 50 de chaleur », « 50+ de batterie »), gain dans `fait`, règle dans le mode d'emploi. La colonne « Jauges » tient lieu de rappel sur l'aide-mémoire.
- **Surchauffe.** Un pas `{entre: [Hypercharge]}` puis cinq pas `{gcd: Tir ardent, entre: [une aptitude]}`. Deux choses restent du texte : le GCD de 1,5 s (la frise espace tous les GCD de la même façon ; les données du jeu donnent 2,5 s, corrigé par la `pastille`) et la limite d'une seule aptitude entre deux tirs (le contrôle en accepte deux).
- **Outils à recharge propre.** Ils s'intercalent dans le combo dès qu'ils sont prêts : la frise de la boucle ne montre que le combo, les outils sont dans leur colonne, rangés sous « dès que c'est prêt ». Même limite que les effets à dépenser du Paladin.
- **Charges et traits.** Les infobulles décrivent le niveau 100 : le nombre de charges (« 20 s ×2 ») et les recharges réduites par un trait se corrigent dans `par_palier`.
- **Action hors barres.** Excavation n'est pas une action « de joueur » dans les données (elle remplace Tronçonneuses rotatives) : une entrée de fiche l'accepte quand même, avec son icône.
- **Aptitude qui occupe le GCD.** Lance-flammes est une aptitude dans les données mais prend la place des tirs pendant 10 s : elle reste hors frise, dans sa colonne et dans la note « Plusieurs ennemis ». `occupe_gcd` existe depuis ; la fiche publiée ne s'en sert pas.
- **Automate.** Il agit seul : une entrée, pas de frise.

### Samouraï

Fiche écrite, relue par le propriétaire et publiée (`samourai.yaml`).

- **Combos à embranchements.** Trois combos (Gekkô, Kasha, Yukikaze) partent du même premier coup et leur ordre est libre : la frise les aligne dans un cadre `libre: "ordre libre"`, le gros coup à trois sceaux reste hors du cadre.
- **Sceaux et Kenki.** Par la `pastille` (« 1 sceau », « 25 Kenki · 60 s ») et le mode d'emploi : un décompte ou un seuil de jauge n'a pas de champ.
- **Effet à entretenir.** Higanbana a sa petite frise et son titre ; la règle fine sur la durée restante n'est pas reprise.
- **Positionnels.** Par `position`, comme pour le Rôdeur vipère.
- **Remplacement de nom selon le niveau.** Hakaze devient Gyôfû au niveau 92 : la `lignee` le couvre.

### Sage

Fiche écrite, relue par le propriétaire et publiée (`sage.yaml`, second soigneur). Les cinq colonnes du soigneur ont tenu ; seul le titre « Cartes et bonus » ne convenait pas : c'est ce qui a demandé `titres_familles`.

- **Sorts transformés par Eukrasia.** Chaque sort eucrasique a son entrée, avec la pastille « après Eukrasia » ; dans une frise, Eukrasia puis le sort transformé sont deux `gcd` qui se suivent. Les données du jeu les marquent hors barre de raccourcis (`joueur` faux) : ils ne sont donc jamais listés d'office, il faut les décrire.
- **Jauges.** Bile de vipère et Croc de vipère passent par la `pastille` (« 1 vésicule · 30 s », « 1 croc ») et le mode d'emploi, sans champ.
- **Soins.** Pas de rotation de soins : une priorité n'est pas une séquence. Une seule frise de protection, « Avant un gros coup sur le groupe », pour montrer qu'une barrière se pose avant.
- **Job qui commence au niveau 70.** Les paliers 50 et 60 existent quand même (donjons synchronisés) ; le mode d'emploi le dit.

Reste mal exprimé : un effet à garder en place (les dégâts sur la durée, toutes les 30 s) n'a qu'un `repete` en texte ; la note d'une phase est coupée à trois lignes sur l'aide-mémoire, il faut donc mettre l'essentiel au début.

### Chevalier noir

Fiche écrite, relue par le propriétaire et publiée (`chevalier-noir.yaml`, second tank), sans changement de format. Les cinq colonnes du tank ont tenu ; la colonne « Rafale (60 s) » devient « Rafale (60 s et 2 min) » par `titres_familles`, pour ce job seul : Delirium de sang et Tranchage-habillage reviennent toutes les 60 s, Ombre vivante toutes les 2 minutes. La page du Paladin garde le titre du rôle.

- **Deux rafales.** Deux phases, « Toutes les 60 s » et « Toutes les 2 minutes » ; seule la seconde est sur l'aide-mémoire quand les deux existent.
- **Ressources.** PM et jauge de sang passent par la `pastille` (« 3000 PM », « 50 de sang ») et le mode d'emploi.
- **Effet qui change avec le niveau.** Avant le niveau 96, Delirium de sang rend Marée de sang gratuite ; ensuite il la remplace par une chaîne de trois coups. Les deux se disent par `par_palier`.

### Pictomancien

Fiche écrite, relue par le propriétaire et publiée (`pictomancien.yaml`, premier DPS magique), sans changement de format. Ce que l'essai a donné :

- **Colonnes.** Cinq familles sous la clé de rôle `dps-magique` (celle de `tools/site_data.py`) : sorts à incantation, instantanés pour bouger, préparer puis déclencher, rafale, protection et utilitaire.
- **Incantation ou instantané.** C'est ce qui compte pour un mage, et la recharge calculée ne le dit pas : la `pastille` porte « incant. 1,5 s » ou « instantané ». Les données du jeu ont le temps d'incantation ; le calculer serait un changement de format, pas encore fait.
- **Esquisses à peindre puis à déclencher.** Une phase « Avant le combat » aligne les trois Picto ; la rafale les rappelle dans `avant`. Les sorts Picto sont des sorts : ils tiennent la place d'un `gcd`.
- **Boutons génériques.** Picto Arme, Imagi Arme, Picto Paysage et Imagi Paysage s'affichent en jeu sous le nom de leur seule esquisse : un `groupe` dont la clé est ce nom (« Imagi Ciel ») et dont la première action porte la bonne icône.
- **Combo sur un seul bouton.** Comme pour le Paladin : chaque sort a son entrée, `memo: false` sauf le premier.
- **Jauge, peintures, charges.** Par la `pastille` (« 50 de jauge », « 1 Peinture blanche », « 40 s ×3 ») et le mode d'emploi.
- **Aptitude au milieu d'une frise.** Le pas sans `gcd` sert aussi après un `repete` (« × 2 », puis Palette soustractive).

Reste mal exprimé : le cycle des quatre animaux et de leurs symboles (texte seulement) ; le fait qu'un sort devient instantané sous condition (Gouttes arc-en-ciel). La liberté de placement des Imagi dans la boucle n'est dite que par la note : un cadre `libre` pourrait la montrer, la fiche publiée ne s'en sert pas.

### Rôdeur vipère

Fiche écrite, relue par le propriétaire et publiée (`rodeur-vipere.yaml`, premier DPS de mêlée ; clé de rôle `dps-melee`). Ce que l'essai a donné :

- **Colonnes.** Cinq familles pour la mêlée : combos, jauge et charges, rafale, plusieurs ennemis, bouger et se protéger. Les titres sont ceux du rôle, pas du job : les Anneaux se rangent sous « Jauge et charges ».
- **Positionnels.** Le champ `position`, ajouté pour ce job.
- **Combo à embranchements.** Pas de champ : le cycle est fixe et le jeu allume le bon bouton. La frise dessine deux combos à la suite (finale de côté, puis par derrière) et un `repete` « puis les Déchirements ». Quand le choix dépend du joueur ou d'une règle, c'est un cadre `libre`.
- **Aptitudes de suite.** `entre` est ordonné : les deux Morsures après chaque Anneaux s'y écrivent dans l'ordre qui compte, les Cycles après chaque Ère aussi.
- **Boutons qui se transforment.** La plupart des coups ne se posent pas dans la barre de raccourcis : ils remplacent un bouton. Le bouton d'origine sans effet propre (Queue serpentine, Crochets vicieux, Crochets frénétiques) est rangé en tête d'une `lignee` avec le coup qu'il devient, pour ne pas apparaître comme une action oubliée. Chaque coup d'une paire a son entrée pour que la frise montre son icône ; l'aide-mémoire ne garde que le premier (`memo: false` sur l'autre).
- **Jauges.** Par la `pastille` (« 50 de jauge », « 1 Âme ») et le mode d'emploi.
- **Job qui commence au niveau 80.** Les paliers 50 à 70 sont écrits quand même : ils servent en donjon synchronisé vers le bas.

Reste mal exprimé : sur l'aide-mémoire, un sort représente parfois sa paire (« Crochets d'acier » pour les deux Crochets) et seul son texte le dit.

### Ninja

Fiche écrite, relue par le propriétaire et publiée (`ninja.yaml`). C'est elle qui a demandé `occupe_gcd` et la position par palier.

- **Signes et ninjutsu.** Tous portent `occupe_gcd: true` et se dessinent sur la rangée du bas : Ten, Chi, Jin, puis Suiton, avant les aptitudes de la rafale. Ten, Chi et Jin ont chacun une entrée hors aide-mémoire (`memo: false`) pour que la frise montre leur icône ; l'aide-mémoire garde le `groupe` « Ten, Chi, Jin ». La combinaison reste aussi dans la `pastille` du ninjutsu (« Ten → Chi »).
- **Sous Ten Chi Jin.** Chaque signe lance aussitôt un ninjutsu : la frise dessine les trois ninjutsu obtenus, la note dit quels signes presser.
- **Position par palier.** Attaque sournoise porte `position: derriere` aux paliers 50 à 90 ; Kunai explosifs, qui la remplace au niveau 92, n'en a pas.
- **Deux coups au choix.** Croc ou Griffe de Raijû, dans un cadre `libre: "au choix"`.

Reste mal exprimé : les variantes d'une même combinaison de signes (Jin puis Chi donne aussi Raiton), dites dans le `quand` ; la frise ne dessine une position que sous un coup de la rangée du bas, pas sous une aptitude (Attaque sournoise n'a sa marque que dans la liste des sorts).

### Les autres fiches à cadre

Les cadres `libre` posés dans les fiches publiées avec le Ninja, tous tirés d'une phrase que la note de la frise disait déjà :

- **Sous condition.** Barde (Flèche rayonnante, Morsure de l'ombre : « si allumée »), Danseur (Cascade inversée, Fontaine en cascade et leurs équivalents de zone ; les pas de danse « selon la jauge »), Mage rouge (VerFeu, VerTerre : « sinon À-coup », puisque le sort court part de toute façon), Pistosabreur (Frappe explosive : « si barillet plein »).
- **Au choix.** Guerrier (troisième coup du combo), Mage rouge (VerBrasier ou VerMiracle : « selon le mana »), Mage blanc (les trois lys), Érudit (les trois charges de Flux d'éther : « selon le besoin »), Mage noir (Paradoxe en phase de feu : « où vous voulez »).
- **Ordre libre.** Samouraï (les trois combos), Invocateur (Titan, Garuda, Ifrit), Barde (les deux Morsures ; les gros tirs de la rafale du niveau 100, sauf Trait alpha puis Flèche explosive, dont l'ordre est imposé).

Le Moine déclare Méditation `occupe_gcd` (elle déclenche le GCD) ; elle reste dans `avant`.

Reste mal exprimé dans ces fiches : le choix « charge ou dépense » à chaque posture du Moine (la frise dessine deux tours, un cadre par posture serait plus large que lisible) ; une aptitude sans coup attitré (Chevalier dragon : pas sans `gcd` alternés avec des `repete`) ; une priorité de soins dessinée comme une suite (Mage blanc) ; la durée d'un effet sur la frise (Sans pitié du Pistosabreur) ; une frise qui en contient une autre (Faucheur).
