# Sources — API personnage, outils de l'éditeur, synchronisation

Lot rédigé le 2026-12-06 (patch 7.58). Tests réels faits avec `curl` et un User-Agent générique de navigateur, requêtes espacées d'au moins 1 s,
sans cookie, sans compte, sans donnée personnelle. Le personnage de test est le **n° 1** du Lodestone (page publique ; son nom n'est pas reproduit ici).
Un outil de résumé (WebFetch) a servi pour les textes juridiques : citations quasi littérales, pas garanties au mot près.

## personnage-general

- https://fr.finalfantasyxiv.com/lodestone/character/1/ — lu le 2026-12-06, patch 7.58. HTTP 200, 101 Ko, sans compte.
  - Onglets du menu : Profil, Classe/Job (`/class_job/`), Mascottes (`/minion/`), Montures (`/mount/`), Accessoire de visage, Suivre (`/following/`). Un onglet
    sans contenu est rendu en `<li class="disable">` et son URL répond **404** (observé : `/minion/` sur le personnage 1).
  - Le profil contient : race/ethnie/sexe, date de naissance, divinité, compagnie libre (lien `/lodestone/freecompany/<id>/`), classe active et niveau,
    équipement (icônes ; le détail vient d'une infobulle chargée à la demande `/character/1/equipment/tooltip/<n>`), caractéristiques (bloc masquable
    `character__param__list`), texte de présentation (`.character__selfintroduction`).
  - Les URL d'images portent le suffixe `?n7.58` : le numéro de patch du jeu.
- https://fr.finalfantasyxiv.com/lodestone/character/1/achievement/ — **HTTP 403** et le texte « Vous n'avez pas accès à cette page. » : hauts faits non publics pour ce personnage.
- `/character/1/friend/` : 403 aussi, mais cette URL n'est liée nulle part dans la page ; ne rien en conclure.
- `/lodestone/my/setting/profile/` : 403 sans connexion (pages du compte, hors sujet).
- Liste exacte des réglages de confidentialité du Lodestone : **non lue** (la page d'aide n'en parle pas, WebSearch épuisé en fin de session). `[M]`.

## personnage-authentification

- https://secure.square-enix.com/account/app/svc/mogstation/ — HTTP 302 vers `https://secure.square-enix.com/oauth/oa/oauthauth?response_type=code&redirect_uri=…&client_id=ffxiv_mog…` :
  la Station Mog utilise un OAuth **interne** (client `ffxiv_mog`) pour se connecter. Aucun portail développeur ni inscription de client tiers trouvé sur les pages
  officielles lues. Non testé au-delà de la redirection (aucune connexion tentée).
- https://fr.finalfantasyxiv.com/lodestone/account/login/ : lien de connexion du Lodestone (connexion Square Enix) ; non utilisé.
- https://support.na.square-enix.com/rule.php?id=5381&tag=authc (notice du 2021-08-25, via résumé) : le personnel de Square Enix ne demande jamais de mot de passe.
- https://support.eu.square-enix.com/rule.php?id=5384&la=3&tag=users — Contrat d'utilisateur FINAL FANTASY XIV (FR), clause sur les informations de compte : interdit de partager
  son code d'identification et son mot de passe SQUARE ENIX avec quiconque (hors tuteur légal, enfant mineur, SQUARE ENIX).
- Recherche de personnage : `https://fr.finalfantasyxiv.com/lodestone/character/?q=<nom>&worldname=<monde|_dc_<DC>|_region_<n>>` (HTTP 200 ; test avec le personnage 1 : 1 résultat,
  lien `/lodestone/character/<id>/`, classe de départ, niveau, compagnie libre). Autres champs du formulaire : `classjob`, `race_tribe`, `gcid`, `blog_lang`, `order`.
  Régions : `_region_1` Japon, `_region_2` Amérique du Nord, `_region_3` Europe, `_region_4` Océanie.

## personnage-lodestone-scraping

- GitHub API (2026-12-06) :
  - xivapi/nodestone : TypeScript, **aucune licence déclarée**, non archivé, dernier push 2026-04-13, 6 tickets ouverts. Racine `src/` : `core`, `freecompany`, `profile`, `search`, `server.ts`. Branche `master`. README : serveur Express (`yarn run express:start`, port 8080), Docker, ou bibliothèque `yarn add @xivapi/nodestone`.
  - xivapi/godestone : Go, MIT, non archivé, dernier push 2024-11-23, dernière étiquette v2.10.0 (mainteneur peu actif).
  - xivapi/NetStone : C#, MIT, non archivé, dernier push 2026-10-07, dernière version publiée v1.3.1 (2024-11-15).
  - xivapi/lodestone-css-selectors : Unlicense, dernier push 2026-09-23 (ajout des sélecteurs Beastmaster), `meta.json` version 0.52.1. Dossiers : `profile`, `freecompany`, `linkshell`, `cwls`, `pvpteam`, `search`. Fichiers profil : `character`, `attributes`, `gearset`, `classjob`, `achievements`, `minion`, `mount`.
- README des sélecteurs : « Mounts/Minions … need to be scraped using a mobile user agent » ; avec le User-Agent de bureau, les noms sont injectés par AJAX (une requête par élément). `meta.json` fournit `userAgentMobile` (iPhone, Safari 12) et `userAgentDesktop` (`curl/7.73.0`).
- Test comparatif sur `/character/1/mount/` : UA de bureau = 82 Ko, icônes seules, nom par infobulle `/character/1/mount/tooltip/<hash>` (HTML de 1,5 Ko, `h4.mount__header__label`) ; UA mobile = 22 Ko, noms directement dans `.mount__name`. **Confirmé [V]**.
- Les sélecteurs sont écrits pour la version anglaise : `character.json` utilise la regex `LEVEL (?P<Level>\d*)`. Observé : `na` et `eu` affichent « LEVEL 28 », `de` « Stufe 28 », `fr` « Niveau 28 », `jp` « LEVEL 28 » suivi du nom de classe en japonais. Les regex sensibles à la langue cassent hors `na`/`eu`.
- En-têtes de réponse d'une page personnage : `cache-control: public, max-age=0, s-maxage=60`, `vary: User-Agent`, `x-cache` CloudFront, **pas d'ETag ni de Last-Modified**. User-Agent vide ou `curl` : HTTP 200 (non bloqué).
- `robots.txt` : voir la section conditions-utilisation.

## personnage-collections

- https://ffxivcollect.com/api/docs → Postman https://documenter.getpostman.com/view/1779678/TzXzDHM1 (collection JSON lue via l'API publique de Postman, 2026-12-06).
  - « Acceptable Use » : API **réservée à un usage non commercial**, attribution appréciée. Langues `?language=en|fr|de|ja` (testé en `fr` : OK). Recherche par prédicats Ransack `ATTRIBUT_LOCALE_PRÉDICAT=valeur` (eq, lt, lteq, gt, gteq, cont, start, end, in ; ET uniquement).
  - Ressources : achievements, titles, mounts, minions, orchestrions, frames, spells, beasts, emotes, bardings, hairstyles, armoires, outfits, fashions, facewear, triad (cards, npcs, packs, decks), field_records, survey_records, occult_records, leves, relics, tomestones ; personnage : `characters/<id>`, `characters/<id>/<collection>/owned`, `…/missing` ; `users/<id>` (identifiant Discord).
  - Tests : `GET /api/characters/1` 200 (JSON, ETag faible `W/"…"`, `cache-control: max-age=0, private, must-revalidate`) ; `GET /api/mounts?limit=1` 200 ; `GET /api/characters/1/mounts/owned` 200 ; `GET /api/characters/99999999999` 404 ; `GET /api/characters/search?name=…` **404** (pas de recherche par nom) ; `GET /api/` → redirection 301.
  - Objet personnage : `id` (ID Lodestone), `server`, `data_center`, `last_parsed`, `verified`, puis par collection `count`, `total`, `public` (achievements, mounts, minions, emotes, facewear…), plus classements (`rankings`).
- https://ffxivcollect.com/faq (via résumé) : achievements, mounts, minions, facewear, emotes et certains reliques « can be updated automatically based on your Lodestone profile » ; les collections doivent être **publiques** sur le Lodestone ; les hauts faits sont masqués par défaut sur le Lodestone ; le code `ffxivcollect:hidden` placé dans le profil rend le personnage privé ; rendre public exige de « sign in and verify your character » ; classements mis en cache à 00:00, 06:00, 12:00, 18:00 (heure de l'Est).
- https://github.com/skyborn-industries/ffxiv-collect : lien du site ; l'API GitHub répond 301 « Moved Permanently » (dépôt renommé ou déplacé, non vérifié).
- Lalachievements : https://lalachievements.com/ répond **403** (page de vérification Cloudflare « Just a moment… ») : non contournée, donc non lue. Son `robots.txt` (200) contient des « content signals » de Cloudflare, non analysés. Fonctionnement, API et limites : `[?]`.

## personnage-verification-proprietaire

- Texte de présentation d'un personnage : `.character__selfintroduction` sur la page publique (valeur « - » quand vide) — observé. Le sélecteur `BIO` de `profile/character.json` le cible aussi.
- L'édition de la présentation se fait connecté au Lodestone (page du compte) : non testé, `[M]`.
- FFXIV Collect : utilise un marqueur dans le profil (`ffxivcollect:hidden`) pour la confidentialité, preuve que le procédé « mot-clé dans la présentation » est d'usage courant — sa propre vérification de propriétaire n'est pas décrite par la FAQ lue.
- Dalamud / ACT : voir la section conditions-utilisation (message de Naoki Yoshida du 2025-01-24, https://forum.square-enix.com/ffxiv/threads/515102).

## editeur-general

- Pages de menu du Lodestone (2026-12-06) : `/lodestone/news/`, `/topics/`, `/character/`, `/freecompany/`, `/linkshell/`, `/crossworld_linkshell/`, `/pvpteam/`, `/community_finder/`, `/ranking/`, `/playguide/`, `/playguide/db/`, `/worldstatus/`, `/blog/`, `/event/`, `/special/patchnote_log/`, `/special/update_log/`. Toutes HTTP 200 sans compte.
- Hors Lodestone : `/jobguide/` racine = 404, `/jobguide/paladin/` 200, `/jobguide/battle/` 200 ; `/crafting_gathering_guide/` 200 ; `/uiguide/` 200 ; `/evercold/` 200.
- Régions : `na`, `eu`, `fr`, `de`, `jp` `.finalfantasyxiv.com` ; `www.finalfantasyxiv.com/robots.txt` 404 ; `finalfantasyxiv.com` (sans sous-domaine) ne répond pas (code 000).
- Bannière de la page : liens vers Station Mog, boutique, forums, blog officiel.

## editeur-lodestone

- https://fr.finalfantasyxiv.com/lodestone/news/news.xml — flux **Atom** (`application/atom+xml`, déclaré par `<link rel="alternate">`), 20 entrées, champs `title`, `link` (alternate = page, enclosure = image), `id`, `published`, `updated`, `summary`, `category` (valeurs vues : Maintenance, Informations, Mises à jour, État), `content` HTML. `cache-control: public, max-age=0, s-maxage=60`. Le même `<link>` est présent sur `/lodestone/` et `/news/` pour chaque région.
- `/lodestone/news/topics.xml` : flux « À la une » (topics) ; son lien `self` pointe par erreur vers `news.xml` (quirk observé).
- Catégories HTML : `/lodestone/news/category/1` Informations, `/2` Maintenances, `/3` Mises à jour, `/4` Problèmes (titres des pages lues).
- Contenu réel au 2026-12-06 : maintenance du Lodestone du 7 déc. 12 h au 8 déc. 5 h (Paris), liée au transfert du centre de données d'Océanie ; maintenance des Mondes 7-8 déc. ; la dernière « Mise à jour de FINAL FANTASY XIV » est datée du 1er déc.
- https://lodestonenews.com/ — service communautaire (Sera Fae ; code https://github.com/skyborn-industries/lodestone, « unofficial webhook service, REST API, and RSS feed », d'après résumé de recherche). Testé : `GET /news/maintenance` 200 JSON (champs `id`, `url`, `title`, `time`, `start`, `end`), `GET /news/all` 200 (objet `topics`, …), `GET /news/updates?locale=fr` 200 ; `cache-control: max-age=145`. Documentation d'API non lue en détail.
- `/lodestone/special/patchnote_log/` : liste des notes de mise à jour par extension ; chaque « Mise à jour 7.5x » renvoie à `/lodestone/topics/detail/<hash>/`.

## editeur-base-de-donnees-eorzea

- https://fr.finalfantasyxiv.com/lodestone/playguide/db/ — types : `achievement`, `duty`, `gathering`, `item`, `quest`, `recipe`, plus `text_command` ; filtres `?category2=<n>` (jusqu'à `category5`), recherche `/playguide/db/search/?q=…` (champs `db_search_category`, `min_craft_lv`, `max_item_lv`, `ex_version`, `difficulty`, etc.), filtre `?patch=latest`.
- Identifiant d'une fiche : hachage hexadécimal de 11 caractères, ex. `/playguide/db/item/4d03fbe2414/` (Cloche coeurl) ; ce n'est **pas** l'ID numérique du jeu. Page de résultats : bandeau « Version : mise à jour 7.58 » (classe `db-content__title--version`).
- Infobulle d'équipement : `/lodestone/character/<id>/equipment/tooltip/<n>` ; infobulle de monture : `/mount/tooltip/<hash>`.

## editeur-recherche-aventuriers

- `/lodestone/character/?q=&worldname=&classjob=&race_tribe=&gcid=&blog_lang=&order=` ; `/lodestone/freecompany/?q=&worldname=` (200) ; `/lodestone/linkshell/?q=` (200) ; pagination `.btn__pager` ; compteur `.parts__total` (« 1 articles »).
- `lodestone-css-selectors/meta.json` liste les gabarits d'URL (`freecompany/<id>/`, `freecompany/<id>/member/`, `linkshell/<id>/`, `crossworld_linkshell/<id>/`, `pvpteam/<id>/`).
- Les ID de compagnie libre sont de grands entiers (ex. `9236038410806755330`), à stocker en texte ou en entier 64 bits **non signé**.

## editeur-guides-du-jeu

- `/lodestone/playguide/` : `contentsguide/<thème>/` (goldsaucer, frontline, crystallineconflict, deepdungeon…, housing_land, island_sanctuary, rivalwings, datacentertravel, worldvisit), `option_service/…`, `pvpguide/`, `db/`.
- Guide des jobs : `/jobguide/<job>/` (ex. paladin, 232 Ko), `/jobguide/battle/` ; `/crafting_gathering_guide/` ; `/uiguide/`. Aucun flux ni API.

## editeur-classements

- `/lodestone/ranking/` : crucible, crystallineconflict, deepdungeon (1 à 4), `fc/weekly/`, `frontline/weekly/`, `gc/weekly/` ; pages 200 sans compte ; structure `ranking-character__*`, menu de centres de données `ranking__dc*`. Classements hebdomadaires ou périodiques ; usage pour un joueur occasionnel : limité.

## editeur-forums

- https://forum.square-enix.com/ffxiv/ — vBulletin ; `forum.php` 200 ; **flux RSS2** `https://forum.square-enix.com/ffxiv/external.php?type=RSS2` : 200, `etag`, `last-modified`, `<ttl>60</ttl>`, 15 `<item>` (titre, lien, date, description, `content:encoded`). Forums : 12 English, 13 Français (`forums/13-Forums-fran%C3%A7ais`), 14 Deutsch, 512 Japanese. `forum.square-enix.com/robots.txt` → 302 vers `notfound.php`.
- Non testé : filtrage du flux par forum (`forumids=`), authentification.

## editeur-boutique

- https://store.finalfantasyxiv.com/ffxivstore/ → 303 vers `/ffxivstore/en-us/` ; `/ffxivstore/fr-fr` 200 (application Vue rendue côté client) ; pages `new`, `hot`, `sale`, `ranking`, `option`, `category/0`, `about`, `license`.
- L'application lit une **API de catalogue non documentée** : `https://api.store.finalfantasyxiv.com/ffxivcatalog/api/` avec `categories?lang=`, `categories/<id>`, `categories/<id>/sub/<id>`, `products/?lang=&currency=`, `products/ranking`, `products/hot`, `products/<id>` (lus dans `main.min.js`). Testé : `categories?lang=fr-fr` 200 (`cache-control: max-age=60`), `products/?lang=fr-fr&currency=EUR` 200 (champs `id`, `skuId`, `name`, `price`, `priceText`, `salePrice`, `distributionType`, `ranking`…). Aucune authentification.
- Le Lodestone annonce les mises à jour : « Mise à jour de la Boutique en ligne et de la Station Mog (24 nov.) ».

## editeur-station-mog

- Redirection OAuth observée (voir personnage-authentification). Pas de test de connexion. Le Contrat d'utilisateur interdit de partager identifiant et mot de passe (clause comptes).

<a id="conditions-utilisation"></a>
## editeur-conditions-utilisation

- Index « Règles et politiques » : https://support.eu.square-enix.com/rule.php?id=5384&la=3 : Contrat d'utilisateur (`tag=users`), Contrat de licence de logiciel, Politique d'utilisation des matériels (`tag=authc`), Guide du site « The Lodestone » (`tag=playerssite`), Règles du forum, Politique de sanction de comptes (`faqarticle.php?kid=68098`), Activités interdites (`kid=68216`).
- Contrat d'utilisateur FR, lu en entier (texte brut analysé) : clause 2.1 interdit tricheries, bots, logiciels d'automatisation, de piratage ou de modification ; **2.5 « Exploration de données »** : interdit d'intercepter, d'extraire ou de recueillir des informations **du Jeu** à l'aide de logiciels tiers non autorisés ; 2.6 piratage/décompilation ; 2.7 modification de fichiers et œuvres dérivées ; 2.9 compte non cessible, ne peut être utilisé par un autre que soi. Il ne parle pas de scraping du site Lodestone.
- Guide du site « The Lodestone » (13 Ko) : le Lodestone sert à annoncer, animer la communauté et « consulter des profils de personnages » ; il faut respecter le Contrat d'utilisateur ; sanctions : modification/effacement du contenu, restriction d'usage du Lodestone, fermeture du compte. Rien sur l'automatisation ni sur robots.txt.
- Politique d'utilisation des matériels (NA, vigueur 2026-12-03, via résumé) : usage non commercial de captures et vidéos ; mention « © SQUARE ENIX » ; pas de modifications excessives ; retrait immédiat sur demande ; rien sur le scraping ni les outils tiers ; impression 3D et œuvres dérivées d'IA pour objets physiques interdites.
- Message de Naoki Yoshida, 2025-01-24 (forum officiel, thread 515102, lu à moitié car 150 000 caractères) : « The use of third-party tools is prohibited by the FINAL FANTASY XIV User Agreement » ; sanctions, démarches juridiques envisagées contre un outil exposant des identifiants de compte ; ne mentionne pas le scraping.
- Presse (résumé de recherche, non relu) : annonce du 2025-08-27 de Yoshida sur les mods ; l'éditeur interdit tous les outils tiers plutôt que d'en lister des tolérés. `[R]`.
- `robots.txt` : `fr|na|eu|jp|de.finalfantasyxiv.com/robots.txt` → **404** (page d'erreur HTML) ; `www.finalfantasyxiv.com` 404 ; `store.finalfantasyxiv.com` 404 ; `secure.square-enix.com` 404 ; `forum.square-enix.com` 302 vers une page « notfound » ; `lodestone.finalfantasyxiv.com` 301 vers http. Donc **aucune consigne robots** publiée pour ces hôtes.
- Les pages du Lodestone ne montrent pas de limitation de débit explicite ; en cas de surcharge, XIVAPI a vu son trafic bloqué (A11 du rapport de recherche).

## synchronisation-general

Synthèse des sections ci-dessus : `s-maxage=60` côté Lodestone, ETag côté FFXIV Collect et forum, flux Atom avec `updated`, bandeau de version `7.58` dans la base de données, suffixe `?n7.58` des images, ID Lodestone numériques pour les personnages, hachages pour les objets de la base. RGPD : règlement (UE) 2016/679, principes de consentement, minimisation, droit à l'effacement (art. 6, 5, 17) — `[M]`, connaissance générale non revérifiée ici.
