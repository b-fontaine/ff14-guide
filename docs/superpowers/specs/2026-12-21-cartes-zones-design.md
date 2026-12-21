# Cartes des zones sur le site — conception

Date : 2026-12-21. État : à valider.

## Intention

Le site « Une heure en Éorzéa » affiche des coordonnées (`X: 23.2 Y: 16.6`) pour les PNJ de départ des quêtes et pour les courants éthérés. Un parent qui joue une heure le soir doit aujourd'hui ouvrir la carte en jeu pour savoir où cela se trouve. On veut qu'il voie, sur le site, **le point posé sur la vraie carte de la zone**.

## Buts

- Chaque coordonnée affichée par le site peut être vue sur la carte de sa zone, avec un repère au bon endroit.
- Sur la page vol, tous les courants de terrain d'une zone se voient d'un coup sur une seule carte, numérotés comme dans la liste.
- Le site reste autonome : aucune requête vers un tiers à l'affichage.
- Une page ne pèse pas plus lourd tant qu'on n'a pas demandé à voir une carte.

## Hors périmètre

- Icônes d'éthérite, noms de lieux lisibles, calques du jeu (la carte brute n'en a pas).
- Zoom, déplacement, itinéraire.
- Cartes de donjons et zones à plusieurs étages au-delà de ce que le jeu désigne pour le point (une carte par point, celle que donne le jeu).
- Remplacer le bouton « copier les coordonnées », qui reste tel quel.

## À éviter absolument

- Une donnée personnelle du joueur dans une image, un nom de fichier ou un JSON du site.
- Un repère mal placé présenté comme sûr : un point dont on ne connaît pas la carte n'a pas de bouton carte.
- Des images du jeu commitées dans le dépôt git.
- Toute recette (publicité, dons) sur le site : la tolérance de Square Enix repose sur le non-commercial.

## Contraintes

- Les cartes sont des images de Square Enix. Décision du propriétaire du site (2026-12-21) : la règle « aucune image de Square Enix » est levée **pour les cartes de zone seulement**, le site étant non commercial et portant la mention « © SQUARE ENIX ». Logos, icônes, captures et polices restent interdits.
- `site/src/data/*.json` est généré, jamais édité à la main.
- Noms, lieux et coordonnées viennent des données du jeu ; rien n'est inventé.
- `data/` est ignoré par git.

## Approches envisagées

1. **Copier les cartes dans le site — retenue.** Un outil les télécharge une fois depuis XIVAPI v2, les réduit, et le site les sert lui-même. Le site reste sans appel réseau et ne dépend pas de la disponibilité de XIVAPI. Coût : quelques Mo d'hébergement en plus (67 ko par carte en WebP 1024 px, mesuré sur le Thanalan occidental ; 75 lieux de quêtes plus les zones de vol).
2. **Charger les cartes depuis XIVAPI à l'affichage — écartée.** Aucune image dans le site, mais il faudrait lever la règle « aucun appel réseau à l'exécution », le navigateur du visiteur contacterait un tiers, chaque carte pèserait 570 ko et disparaîtrait en cas de panne de XIVAPI.
3. **Lien vers un site de cartes externe — écartée.** Ne montre pas nos points.

Choix fait par le propriétaire du site : approche 1.

## Ce qui a été vérifié

- `GET https://v2.xivapi.com/api/asset/map/w1f1/00` renvoie un JPEG 2048x2048 de 571 ko (2026-12-21).
- La feuille `Quest` donne `IssuerLocation.Map.Id` (`w1f1/00`), `SizeFactor` (100), `OffsetX`, `OffsetY`.
- Placement : avec `c = SizeFactor / 100`, la position en fraction de l'image vaut `(coordonnée − 1) × c / 41`, sur chaque axe. C'est l'inverse de la formule de `tools/guide_perso.py` (ligne 116) ; les décalages `OffsetX/Y` sont déjà compris dans la coordonnée affichée. Contrôlé à l'œil : Totonowa (`X: 23.2 Y: 16.6`) tombe dans Horizon.

## Conception

### Données

- `tools/guide_perso.py` (`lire_lieux`) garde en plus, pour chaque quête, l'identifiant de carte et le `SizeFactor`. Les entrées du cache `data/cache/quetes-lieux.json` qui n'ont pas ces champs sont relues.
- `tools/cache_jeu.py` garde, pour chaque zone de vol de `courants.json`, la carte de son territoire (`Territory.Map.Id`, `SizeFactor`). Les coordonnées des courants de terrain viennent de la base (`.kb/game/vol/`) et se placent avec le `SizeFactor` de la zone.
- `tools/site_data.py` écrit un nouveau `site/src/data/cartes.json` : pour chaque carte utilisée, son identifiant, le nom du fichier image et son facteur. Chaque quête et chaque zone de vol porte l'identifiant de sa carte, ou rien si le jeu n'en donne pas.

### Images

- Nouvel outil `tools/cartes.py` (lancé par `uv run`, dépendance Pillow déclarée dans le script) : lit la liste des cartes utilisées, télécharge celles qui manquent dans `data/cache/cartes/` (JPEG d'origine, une seconde entre deux requêtes), puis écrit une version WebP 1024x1024 dans `site/public/cartes/`.
- `site/public/cartes/` est ajouté à `.gitignore` : les images ne sont jamais commitées, elles sont refaites par l'outil.
- `Taskfile.yml` : une tâche `cartes`, dont dépendent `dev` et `build` ; `task patch` les refait.
- Si une carte ne peut pas être téléchargée, l'outil le signale et la retire de `cartes.json` : le site s'affiche sans bouton carte pour ces points, la construction n'échoue pas.

### Affichage

Quête (composant `Quete.astro`), à côté du bouton de copie existant :

```
Niv. 4   PNJ Totonowa   Lieu Thanalan occidental
[ X: 23.2 Y: 16.6  ⧉ ]   [ Voir sur la carte ]
```

Le bouton ouvre une fenêtre (`<dialog>`, comme celle du profil) :

```
┌ Thanalan occidental ─────────────── [Fermer] ┐
│                                              │
│            (carte de la zone)                │
│                  ◉  ← Totonowa               │
│                                              │
│ Totonowa · X: 23.2 Y: 16.6                   │
│ Carte © SQUARE ENIX                          │
└──────────────────────────────────────────────┘
```

- Une seule fenêtre par page, remplie au clic ; l'image n'est demandée au serveur qu'à ce moment.
- Le repère est un élément HTML posé en pourcentage sur l'image : il reste juste à toute taille d'écran.
- Fermeture par le bouton, la touche Échap ou un clic hors de la fenêtre. L'image a un texte de remplacement (« Carte de … , repère sur … »).

Page vol (`vol.astro`), dans chaque zone, au-dessus de la liste « Sur le terrain » :

```
Sur le terrain 10            [ Voir les 10 courants sur la carte ]
```

La même fenêtre s'ouvre avec dix repères numérotés 1 à 10, comme la liste. Les courants déjà cochés sont affichés atténués. Le bouton de copie de chaque courant reste.

### Textes et règles à mettre à jour

- `CLAUDE.md` : la règle du site devient « aucun logo, icône, capture ou police de Square Enix ; seule exception, les cartes de zone, copiées par `tools/cartes.py` ». Ajouter `tools/cartes.py` et la tâche au tableau et aux commandes.
- `site/src/pages/a-propos.astro` : la phrase « aucune illustration… » est corrigée pour dire que les cartes de zone viennent du jeu, par XIVAPI, © SQUARE ENIX, usage non commercial.
- `.kb/api/donnees/xivapi/icones-et-cartes.md` : la formule de placement remplace la phrase étiquetée `[?]`, avec l'essai du 2026-12-21. Puis `uv run tools/kb_index.py && uv run tools/kb_check.py` (0 erreur).
- `site/README.md` : mention de la tâche `cartes`.

### Contrôles

- `task verify` passe.
- Trois points connus contrôlés à l'œil dans le site construit, sur des cartes de facteurs différents : une ville (facteur 200), une zone ouverte (facteur 100), une zone récente (facteur 95 si le jeu en donne une).
- Aucune requête hors du site dans l'onglet réseau en ouvrant une carte.
- Poids total de `site/public/cartes/` relevé et noté.

## Précisions après relecture

Choix du rédacteur, non discutés avec le propriétaire du site ; à corriger s'ils ne conviennent pas.

- **Une carte par point, pas par zone.** `cartes.json` est indexé par identifiant de carte (`w1f1/00`), commun aux quêtes et au vol ; deux usages de la même carte partagent une image. Une quête utilise la carte de son PNJ (`IssuerLocation.Map`), qui peut être un quartier ou un étage ; une zone de vol utilise la carte principale de son territoire. Les deux peuvent différer pour un même nom de lieu : c'est attendu, on ne cherche pas à les faire coïncider.
- **Coordonnées des courants.** Celles de `.kb/game/vol/` sont des coordonnées de jeu relevées sur la carte principale de la zone. Le contrôle à l'œil porte donc aussi sur une zone de vol entière : ses repères doivent tomber sur la terre ferme, aux endroits décrits par le champ `acces`. Une zone dont les repères tombent visiblement à côté perd son bouton carte et est signalée, plutôt que d'être publiée fausse.
- **Zone de vol sans carte ou sans courant de terrain lu** : pas de bouton carte pour la zone.
- **Publication.** Le site est publié depuis la machine du propriétaire (`task deploy`, `task deploy:preview`), jamais depuis une intégration continue. `tools/cartes.py` prend une option `--strict` qui échoue si une carte attendue manque ; `task verify` (donc `task deploy`) et `task deploy:preview` l'utilisent, `task dev` non. On ne publie donc pas par accident un site sans cartes.
- **Sans réseau** : si toutes les cartes sont déjà dans `data/cache/cartes/`, l'outil ne fait aucune requête.

## Laissé à celui qui construit

- Le style du repère et de la fenêtre, dans la palette existante du site.
- La forme exacte des champs dans les JSON.
- La qualité WebP, tant qu'une carte reste lisible et sous 120 ko environ.
- Le découpage en commits, sur une branche à part de `firebase-hebergement`.
