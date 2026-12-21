# Site « Une heure en Éorzéa »

Guide de Final Fantasy XIV pour joueurs occasionnels. Site statique Astro, sans framework d'interface,
sans appel réseau à l'exécution. Le profil et les cases cochées restent dans le `localStorage` du navigateur.

## Installer et lancer

Depuis la racine du dépôt, avec [Task](https://taskfile.dev) : `task dev`, `task build`, `task preview`, `task verify` (`task` seul liste tout). Ou à la main :

```bash
cd site
npm install
npm run dev        # http://localhost:4321/
```

## Construire

```bash
npm run build      # sortie dans site/dist/
npm run preview    # sert dist/ en local
```

Le site se publie à la racine d'un domaine par défaut. Pour un sous-chemin :

```bash
BASE_PATH=/ff14/ npm run build
```

`SITE_URL` (facultatif) renseigne l'adresse publique complète. Pour couper la télémétrie d'Astro pendant
la construction : `ASTRO_TELEMETRY_DISABLED=1`.

## Régénérer les données

Les fichiers `src/data/*.json` sont produits par un script : ne pas les modifier à la main.
Depuis la racine du dépôt :

```bash
python3 tools/cache_jeu.py     # met en cache les tables du jeu (XIVAPI v2), si besoin
uv run tools/site_data.py      # écrit site/src/data/*.json
```

`task cartes` (ou `uv run tools/cartes.py`) copie les cartes des zones dans `public/cartes/`, dossier ignoré par git ; `task build` le fait aussi.

(`npm run data` lance la seconde commande depuis `site/`.) Puis reconstruire le site.

## Organisation

- `src/pages/` : accueil, parcours, épopée, jobs, vol, guides (`notes/`), à propos.
- `src/components/` : quête, contenu du parcours, formulaire de profil, cristal SVG.
- `src/lib/site.ts` : données et libellés (construction) ; `src/lib/profil.ts` : profil, portée et cases cochées (navigateur).
- `src/styles/global.css` : palette (thèmes sombre et clair), typographie, composants communs.

## Publier sur Firebase Hosting

La configuration est dans `firebase.json`, à la racine du dépôt : elle sert `site/dist`, redirige vers les adresses
avec barre oblique finale, met en cache longue durée les fichiers de `/_astro/` (leur nom change à chaque
construction) et cinq minutes le reste, et ajoute quatre en-têtes de sécurité.

Sans compte, pour voir le site servi avec cette configuration :

```bash
task firebase:serve        # http://127.0.0.1:5000/
```

Première mise en ligne, une seule fois :

1. Créer un projet dans la console Firebase (https://console.firebase.google.com/) et noter son identifiant.
2. `task firebase:login` : connecte l'outil Firebase à votre compte Google.
3. `task firebase:project -- identifiant-du-projet` : écrit `.firebaserc`, à commiter.

Ensuite :

```bash
task deploy:preview        # adresse provisoire de 7 jours, sans toucher au site en ligne
task deploy                # contrôle complet (task verify), demande confirmation, puis publie
```

L'outil Firebase est lancé par `npx firebase-tools@16`, sans installation globale ; il demande Node 22 ou plus.

Non configuré ici : nom de domaine personnalisé, déploiement automatique depuis GitHub, politique de sécurité
du contenu (CSP). Le site contient un script en ligne (choix du thème avant affichage) : une CSP stricte
devra l'autoriser.
