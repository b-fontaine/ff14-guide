<a id="sources"></a>
# Sources — API données (lot api.donnees)

Rédigé le 2026-12-06, patch du jeu 7.58. « Testé » = requête réellement envoyée depuis ce poste le 2026-12-06 ; « lu » = page ou dépôt consulté.
Les extraits de réponse cités dans les notes viennent de ces essais.

## xivapi
- Constats A10, A11, A12 de `sources/recherche/2026-12-06-rapport-deep-research.md` (XIVAPI v2 réécriture, pas de Lodestone, parseurs).
- https://v2.xivapi.com/api/openapi.json — testé et lu (2026-12-06), version serveur « 1-48c1413 », titre « boilmaster ». Endpoints : `GET /version`, `/sheet`, `/sheet/{sheet}`, `/sheet/{sheet}/{row}`, `/search`, `/asset`, `/asset/map/{territory}/{index}`, `/docs` (page Scalar). Paramètres : `version`, `language`, `schema`, `fields`, `transient`, `rows`, `after`, `limit`, `query`, `sheets`, `cursor`, `path`, `format`.
- https://v2.xivapi.com/docs/guides/search/ (lu via WebFetch) : clauses `[champ][op][valeur]`, `=` `~` `>=` `>` `<=` `<`, `+` obligatoire, `-` exclu, groupes `( )`, suffixe de langue `Name@ja`, `sheets` séparés par virgule, `cursor`, pas de limite maximale documentée, aucune mention de limite de débit. Les pages `https://xivapi.com/docs/...` redirigent (301) vers `https://v2.xivapi.com/api/docs`.
- https://v2.xivapi.com/docs/software/ (lu) : liste des logiciels, clients Swift/Java communautaires, pas de limite de débit, recommande une bibliothèque locale (Lumina, ironworks) si l'on a une installation du jeu.
- https://github.com/ackwell/boilmaster (lu) : Rust 1.85+, `cargo run --release`, config `boilmaster.toml`, variables `BM_...`, image `ghcr.io/ackwell/boilmaster:latest`, ~100 Go de volume `persist`, licence AGPL-3.0, identifiants admin à changer (`http.admin.auth.*`).
- Tests : `/version` (liste 7.0 à 7.58, `latest` = 7.58x1, clé `a6763f1ad063eb10`), schéma `exdschema@2:rev:e773c41a…`. Quête 70789, objet 4551, action 7531, recette 1118, montures, mascottes (Companion), AetherCurrent / AetherCurrentCompFlgSet, assets png/webp/jpg, carte s1d1/00 (JPEG 2048x2048), pagination `after` / `rows` / `cursor`, versions inconnues (400), feuille inconnue (404), 60 requêtes en 20 parallèles : toutes 200, aucun en-tête de limite de débit visible.
- v1 : `https://xivapi.com/item/4551` répond 200 avec un JSON d'erreur « XIVAPI V1 DEPRECATION » renvoyant vers `https://v2.xivapi.com/docs/migrate` (testé).

## garland-tools
- https://www.garlandtools.org/db/doc/{type}/{lang}/{version}/{id}.json — testé : `item/en/3/4551`, `item/en/3/5106`, `npc/en/2/1000239`, `node/en/2/153`, `quest/fr/2/70789`, `core/en/3/data`. En-tête CORS `access-control-allow-origin: *`.
- https://www.garlandtools.org/api/search.php?text=potion&lang=fr — testé (tableau de résultats `type`, `id`, `obj`).
- `core/en/3/data.json` : `patch.current` valait « 7.5 » le 2026-12-06 (en retard sur 7.58). Quête 70789 : nom FR identique à XIVAPI.
- https://github.com/ufx/GarlandTools (API GitHub) : MIT, dernier push 2023-10-18. Pas de documentation d'API officielle trouvée ; chemins `fishing/...` non trouvés (404 avec `fishing/en/2/1`).

## teamcraft
- https://github.com/ffxiv-teamcraft/ffxiv-teamcraft (API GitHub) : licence MIT, branche par défaut `staging`, dernier push 2026-12-01, non archivé. Données dans `libs/data/src/lib/json/` (liste des fichiers lue : items, recipes, quests, npcs, nodes, fishing-spots, instances, maps, weathers, etc. ; sous-dossiers `tw`, `ko`, `zh`), et `libs/data/src/lib/extracts`, `handmade`.
- Dernier commit de `quests.json` : 2026-11-15, « sync after latest global patch » ; précédent 2026-09-08 « global 7.56 data ».
- Fichier `quests.json` téléchargé (raw.githubusercontent.com, 2,3 Mo, 5533 entrées) : entrée 70789 avec noms en/ja/de/fr. `weathers.json` : noms des météos en 4 langues. Pas de fichier montures/mascottes dans la liste.

## datamining
- https://v2.xivapi.com/docs/software/ : Lumina, ironworks, Alpha, EXDViewer, Godbert, ResLogger2, Dalamud.
- API GitHub (2026-12-06) : xivapi/ffxiv-datamining (push 2026-12-01, commit « 7.58h1 », pas de licence déclarée, dossiers `csv`, `docs`, `ex`, `research`, `uld`) ; xivdev/EXDSchema (push 2026-10-17) ; NotAdam/Lumina (WTFPL, push 2026-11-25) ; ackwell/ironworks (MIT, push 2026-09-05) ; xivapi/SaintCoinach (WTFPL, push 2025-10-27) ; ufx/SaintCoinach (archivé, 2021-06-14) ; goatcorp/Dalamud (AGPL-3.0, push 2026-12-06) ; CrystallineTools/Thaliak (push 2026-10-13).
- README de ffxiv-datamining : CSV extraits par « XIVData Oxidizer » ; arborescence `csv/{cn,de,en,fr,ja,ko,tc}/<Feuille>.csv`. Testé : `csv/fr/Mount.csv` (en-tête `#,Singular,Plural,...`), `csv/fr/Quest.csv` pèse 34 Mo.
- README de EXDSchema : schémas YAML pour les fichiers Excel (EXH), outil EXDViewer (https://exd.camora.dev), Lumina/ironworks/XIVAPI cités comme moyens d'accès.
- https://support.na.square-enix.com/rule.php?id=5382&tag=authc (lu via WebFetch) : licence d'utilisation des contenus (usage non commercial, révocable, « © SQUARE ENIX », comptes nord-américains) ; la page ne mentionne ni extraction de données ni outils tiers.
- Recherche web : le contrat d'utilisateur FFXIV interdit les outils tiers selon Yoshida (presse) ; un extrait non officiel cite une clause « 2.5 Data Mining ». Texte officiel non lu → `[?]`.
- Script d'import CSV vers SQLite testé (Mount, 1 feuille, langue fr).
- ffxiv-opcodes : non lu, mise en garde fondée sur la nature des données (paquets réseau) → `[M]`.

## universalis
- https://universalis.app/api/v2/ — testé : `/data-centers`, `/worlds`, `/marketable`, `/{dc}/{id}`, `/{dc}/{id1},{id2}`, `/aggregated/{dc}/{id}`, `/history/{dc}/{id}`, `/tax-rates?world=`, `/extra/stats/most-recently-updated`. En-tête `cache-control: public, max-age=300` sur `/marketable`.
- Rafale de 80 requêtes en 40 parallèles : 78 réponses 200, 2 réponses 429 (testé).
- https://github.com/Universalis-FFXIV/Universalis (licence MIT, push 2026-10-24) : `docs/design/api.md` (v1 legacy, v2 courante, v3 en cours), `docs/design/realtime.md` (WebSocket, canaux `listings/add`, `listings/remove`, `sales/add`, `item/update`, format de souscription `canal{propriété=valeur}`, sérialisation BSON, file de 30 messages).
- Les chiffres de limite de débit de la documentation (https://docs.universalis.app/) n'ont pas pu être lus (page rendue en JavaScript) → `[M]` pour tout chiffre précis.
- Champ `buyerName` présent dans `/history` (testé).

## fflogs
- Test : `POST https://www.fflogs.com/oauth/token` avec `grant_type=client_credentials` sans identifiants → 400 « Check the `client_id` parameter ». `https://www.fflogs.com/api/docs` → 403 en accès automatisé (corrigé le 2026-12-06 : 302 vers `/human-challenge`, voir verification-api-2026-12-06).
- Recherche web (2026-12-06) : jeton obtenu par flux « client credentials » (authentification basique client:secret) ; API publique `https://www.fflogs.com/api/v2/client` (GraphQL, données publiques seulement) ; documentation du schéma `https://www.fflogs.com/v2-api-docs/ff/` (annoncée 403 ; corrigé : 200, voir verification-api-2026-12-06). Conditions : https://articles.fflogs.com/help/rpg-logs-api-terms-of-service (403, non lu).
- Aucun appel authentifié effectué (pas d'identifiants).

## meteo
- https://github.com/eorzea-weather/node-eorzea-weather (MIT, v3.2.0, push 2026-12-03) : `src/utils/calculateForecastTarget.ts` (algorithme cité d'après SaintCoinach), `src/chances.ts` (tables par zone). Algorithme réécrit en Python et exécuté (résultat plausible, non comparé au jeu).

## outils-divers
- https://github.com/xivdev/Penumbra (AGPL-3.0) : mods, hors sujet.

<a id="verification-api-2026-12-06"></a>
## verification-api-2026-12-06

Revérification par curl le 2026-12-06 (User-Agent `ff14-guide/0.1`, 1 requête par seconde par hôte, sans compte, sans donnée personnelle) des constats 1 à 9 du rapport `sources/recherche/2026-12-06-verification-api-structure-recherche.md`.

- FFXIV Collect : `GET /api/mounts/8?language=fr` renvoie la description en français ; `GET /api/characters/1/mounts/owned?language=fr` (200, une entrée) et la même requête sans paramètre renvoient la description en anglais : la langue ne s'applique qu'au catalogue.
- `https://exd.camora.dev/` : 301 vers `https://xiviewer.app/`.
- Boutique : `products/ranking?lang=fr-fr` et `products/hot?lang=fr-fr` sans `currency` : `{"msg":"invalid input parameter","status":20002}` ; avec `&currency=EUR` : 200.
- FFLogs : `https://www.fflogs.com/v2-api-docs/ff/` : 200 (page « Graphql schema documentation », pages `characterdata.doc.html`, `ratelimitdata.doc.html` en 200). `CharacterData.character(id, name, serverSlug, serverRegion, lodestoneID)` : `lodestoneID` « utilisable à la place de id » ; `RateLimitData` expose `limitPerHour`, `pointsSpentThisHour`, `pointsResetIn`. `https://www.fflogs.com/api/docs` : 302 vers `https://www.fflogs.com/human-challenge`. Aucune requête GraphQL exécutée.
- XIVAPI v2 : `/search?sheets=Item&query=Name~"Potion"&fields=Name&limit=2` renvoie `next` ; `/search?cursor=<next>&limit=2` renvoie les champs par défaut (`Icon`, `Name`, `Singular`) ; ajouter `&fields=Name` au curseur restreint à `Name`.
- Universalis : `GET /api/v2/Chaos/<101 identifiants>?listings=0&entries=0` : une première tentative a donné 504, la seconde 200 ; `itemIDs` contient 100 entrées (le 101e est ignoré sans erreur) ; 151 et 301 identifiants : 200, toujours 100 entrées. `https://docs.universalis.app/` : 200, page rendue par JavaScript, aucun chiffre de débit lisible par curl.
- Contrat d'utilisateur FR (`rule.php?id=5384&la=3&tag=users`) : 200 ; texte déjà lu en entier, voir `sources/api/personnage-editeur.md#conditions-utilisation`.
