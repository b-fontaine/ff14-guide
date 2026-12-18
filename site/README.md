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

(`npm run data` lance la seconde commande depuis `site/`.) Puis reconstruire le site.

## Organisation

- `src/pages/` : accueil, parcours, épopée, jobs, vol, guides (`notes/`), à propos.
- `src/components/` : quête, contenu du parcours, formulaire de profil, cristal SVG.
- `src/lib/site.ts` : données et libellés (construction) ; `src/lib/profil.ts` : profil, portée et cases cochées (navigateur).
- `src/styles/global.css` : palette (thèmes sombre et clair), typographie, composants communs.
