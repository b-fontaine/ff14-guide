# Fiches de job

Une fiche `tools/jobs/<job>.yaml` est la partie éditoriale d'un guide de job : elle choisit, classe et commente les actions du jeu. `tools/maitrise.py` la complète avec les données du jeu (noms, niveaux, icônes, recharges), la valide et produit, pour chaque palier de niveau (50, 60, 70, 80, 90, 100), les sorts à afficher et les phases de la rotation. `familles.yaml` déclare, par rôle, les colonnes de l'aide-mémoire.

## Format d'une fiche

```yaml
brouillon: true
sources: [game.jobs.astromancien.rotation]      # identifiants de notes de la base, au moins un
mode_d_emploi:
  - {titre: "À quoi sert l'Astromancien", texte: "…"}
actions:                                         # clé = identifiant utilisé par les phases
  Dignité essentielle:                           # une action du jeu : la clé est son nom officiel
    famille: soin-cible
    priorite: moment
    fait: "…"
    quand: "…"
    par_palier: {50: {quand: "…"}}               # facultatif : variante de fait, quand ou pastille (autre clé refusée)
    pastille: "carte"                            # facultatif : remplace la recharge affichée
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
```

Une entrée d'`actions` est soit une action seule (clé = nom officiel), soit une `lignee` (à un palier, c'est la dernière action apprise de la liste qui s'affiche, avec son nom et son icône), soit un `groupe` (libellé = la clé, icône de la première action apprise). Le tempo d'un groupe (GCD ou aptitude), donc sa pastille et sa place dans une frise, est celui de sa première action apprise au palier : un groupe qui mêle GCD et aptitudes est jugé sur elle. Les phases désignent des entrées par leur clé.

La pastille se résout dans cet ordre : `par_palier[palier].pastille`, puis `pastille` de l'entrée, puis la valeur calculée (« GCD » ou la recharge du jeu). Les recharges du jeu ignorent les traits (ex. 60 s dans les données, 40 s à partir du niveau 94) : corriger au palier concerné.

Dans une phase, chaque pas `{gcd, entre}` est vérifié au palier : `gcd` doit être une action de GCD (sort ou technique), chaque élément d'`entre` une aptitude, et `entre` ne compte pas plus de deux éléments. `avant` n'est pas contraint.

Priorités : `toujours`, `pret`, `moment`, `urgence`. Les noms se comparent sans tenir compte de la casse, de l'apostrophe typographique ni des espaces insécables ; entre deux actions de même nom, on retient celle dont `joueur` est vrai, puis le plus petit identifiant ; l'homonyme écarté n'apparaît jamais. Le nom affiché d'une action seule ou d'une lignée est le nom officiel du jeu ; la clé de la fiche ne sert de libellé que pour un `groupe`, et reste l'identifiant des phases.

## Ce que le format ne décrit pas encore

Essai sur papier, d'après `.kb/game/jobs/paladin/rotation.md` (tank) et `.kb/game/jobs/samourai/rotation.md` (DPS de mêlée). Aucun code n'est étendu : ce sont des écarts à décider avant d'écrire ces fiches.

### Paladin

- **Combo à trois coups.** Lame rapide, Lame déchaînée, Autorité royale s'enchaînent dans un ordre fixe ; la frise `{gcd, entre}` les aligne bien, mais ne dit pas que Autorité royale ouvre une fenêtre de sorts à dépenser.
- **Effets à dépenser.** Esprit saint instantané (Puissance divine), Absolution, Oraison, Sépulcre « à dépenser avant la prochaine Autorité royale » : c'est une règle de priorité de remplissage, pas une suite de pas. La fiche ne peut l'écrire que dans une `note`.
- **Rafale toutes les 60 s.** Une phase `repete` dit « × 8 », pas « toutes les 60 s » ni « les trois GCD de remplissage, Sépulcre en priorité ».
- **Multi-cibles.** Un seuil par nombre de cibles (à partir de 2, de 3, selon le niveau) n'a pas de place : la frise est mono-cible.
- **Ouverture.** Le pull à distance avec une incantation lancée avant le pull n'a pas de notion de temps avant le début.
- **Jauges et ressources.** La fiche n'a aucun champ pour les jauges.

Familles qu'il faudrait pour un tank : dégâts, mitigation personnelle, mitigation du groupe, gestion de la menace (provocation, renvoi), utilitaire.

### Samouraï

- **Combos à embranchements.** Trois combos (Gekkô, Kasha, Yukikaze) partent du même premier coup ; le choix entre eux dépend de règles de priorité (sous Meikyô Shisui ou non, Fûgetsu avant Fûka). Une suite de `gcd` est linéaire.
- **Sceaux.** Trois sceaux déclenchent Midare Setsugekka puis Kaeshi : Setsugekka. Un décompte de jauge n'est pas exprimable.
- **Kenki.** « Dépenser avec Shinten dès 25, ne jamais atteindre 100 » est une jauge avec des seuils.
- **Règle des 15 s sur Higanbana.** Condition sur la durée restante d'un effet ; la fiche ne sait que la décrire en texte.
- **Fenêtre de 120 s.** Ikishôten, Sen'ei, Ôgi : Namikiri se calent sur une fenêtre, comme la rafale du Paladin.
- **Positionnels.** Par derrière, de côté : une indication sur le pas, pas un sort.
- **Remplacement de nom selon le niveau.** Hakaze devient Gyôfû au niveau 92 : la `lignee` le couvre.

Familles qu'il faudrait pour un DPS : dégâts à enchaîner (combos), jauge et ressource, rafale et buffs, mobilité et positionnement, défensif et utilitaire.
