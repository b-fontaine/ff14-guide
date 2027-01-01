# Site « Une heure en Éorzéa »

Guide de Final Fantasy XIV pour joueurs occasionnels. Site statique Astro, sans framework d'interface,
sans appel réseau à l'exécution pour un visiteur non connecté (voir « Compte facultatif » plus bas).
Sans compte, le profil, les cases cochées et l'historique des soirs restent dans le `localStorage` du navigateur ; avec un compte, les cases
cochées et l'historique sont gardés dans Cloud Firestore, le profil restant dans le navigateur.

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

La page `/collections/` demande en plus quatre tables du jeu dans `data/cache/` (`montures.json`, `mascottes.json`,
`lieux-noms.json`, `pnj-noms.json`), que `cache_jeu.py` télécharge ; ses choix éditoriaux sont dans
`tools/collections_catalogue.yaml`, résolus par `tools/montures_mascottes.py` dans `src/data/collections.json`, et les
calculs (portée, prochaine, filtres) dans `src/lib/collections.ts`.

(`npm run data` lance la seconde commande depuis `site/`.) Puis reconstruire le site.

`cache_jeu.py` écrit aussi `data/cache/missions-aleatoires.json` (noms français des missions aléatoires, lus dans le jeu ; `data/` est ignoré par git) ; `site_data.py` s'en sert avec la section `ce_soir` de `tools/site_catalogue.yaml` pour écrire `src/data/cesoir.json`, qui alimente la page `/ce-soir/`.

`task cartes` (ou `uv run tools/cartes.py`) copie les cartes des zones dans `public/cartes/`, dossier ignoré par git ; `task build` le fait aussi.

`task icones` (ou `uv run tools/icones.py`) copie de la même façon les icônes des actions dans `public/icones/`, dossier ignoré par git, depuis le cache `data/cache/icones` ; `task build` le fait aussi, via `icones:strict` qui échoue s'il en manque une. `icones:dev`, utilisé par `task dev`, y ajoute les icônes des jobs en brouillon.

`maitrise.json` (dans `src/data/`, généré par `tools/site_data.py` comme les autres) porte les fiches des jobs, tirées de `tools/jobs/*.yaml` et des actions du jeu ; il alimente la page `/jobs/<job>/` et l'aide-mémoire plein écran `/jobs/<job>/aide-memoire/`. Pour écrire une fiche, voir `tools/jobs/README.md`.

`instances.json` (même origine) porte les guides des donjons, défis et raids, tirés de `tools/instances/*.yaml` et des données du jeu (noms, niveaux, quêtes de déblocage, cartes) ; il alimente le sommaire `/instances/` et la page `/instances/<slug>/`. Pour ajouter une instance : écrire la fiche `tools/instances/<slug>.yaml` (format dans `tools/instances/README.md`), avec `brouillon: true` ; noter ce qu'on a lu dans `sources/` (chaque texte de la fiche cite une ancre `sources/….md#ancre`) ; ajouter la note `.kb/game/instances/<slug>/carrefour.md` et son identifiant dans `.kb/registre-carrefours.yaml` ; puis `JOBS_BROUILLONS=1 task build` (ou `task dev`). `tools/site_data.py` s'arrête sur une fiche invalide. Les recadrages des salles de boss sont faits par `tools/cartes.py` (lancé par `task cartes` et `task build`) : il lit `src/data/instances.json`, découpe dans la carte d'origine, gardée dans `data/cache/cartes`, le carré `salle` (centre et côté en pourcentages de la carte) de chaque boss, et l'écrit dans `public/cartes/`. Les cartes et salles que seules des instances en brouillon citent (marquées `brouillon` dans `cartes.json`) ne sont copiées qu'avec `JOBS_BROUILLONS=1`, que pose `cartes:dev`, utilisé par `task dev`. Un boss sans `salle` n'a pas de recadrage : ses schémas s'affichent sans fond de carte.

Une fiche de job ou d'instance marquée `brouillon: true` n'est construite (page, aide-mémoire, icônes, cartes) que si la variable `JOBS_BROUILLONS=1` est posée ; `src/data` contient toujours toutes les fiches, le tri se fait à la construction (`src/lib/maitrise.ts`, `src/lib/instances.ts`) : `task dev`, les contrôles et les aperçus la posent, la publication ne la pose jamais. Attention : l'aperçu d'une pull request est une adresse publique provisoire (7 jours), ouverte à qui la connaît ; il montre les jobs en brouillon, avec leur bandeau « Brouillon, non relu » (pages non indexées). Les pages d'un brouillon portent le marqueur `<meta name="ff14g-brouillon">` : la garde de publication (`tools/garde_publication.sh`) refuse un `site/dist` qui en contient un, sauf si `JOBS_BROUILLONS=1` est posée (aperçus) ; `task deploy` refuse de démarrer si la variable est définie. Les rôles en brouillon de la rubrique Équipement suivent la même règle avec `EQUIPEMENT_BROUILLONS=1` : `src/data/equipement.json` contient tous les rôles, chacun avec son drapeau `brouillon`, et la construction ne produit la page d'un rôle en brouillon qu'avec la variable ; cette page porte le même marqueur, que la garde refuse.

La rubrique Équipement (`/equipement/`, une page par rôle) suit le même principe que les fiches de jobs. Ses choix éditoriaux sont dans `tools/equipement.yaml` : chaque affirmation y cite une note de `.kb/` et en recopie l'extrait, que `tools/equipement.py` vérifie (étiquette `[O]`, `[R]` ou `[V]` obligatoire). `tools/site_data.py` écrit `src/data/equipement.json`, d'après ce fichier, la base et les tables du jeu (`parametres.json`, `objets-equipement.json`, téléchargées par `tools/cache_jeu.py`) ; les effets chiffrés et les paliers de Vivacité y sont calculés à la construction. Pour voir un rôle en brouillon en local, lancer `task dev` (qui pose `EQUIPEMENT_BROUILLONS=1`) ; les données ne dépendent pas de la variable, seule la construction filtre. Pour ajouter un rôle : relire les notes de la base, ajouter le rôle au YAML avec `brouillon: true`, vérifier avec `task verify`, puis attendre la relecture du propriétaire, seul à retirer `brouillon`.

Tests : `task test:site` (JavaScript du site, `node --test`), `task test` (outils Python), `task regles:test` (règles Firestore contre l'émulateur, demande Java 25 ou plus).

## Organisation

- `src/pages/` : Ce soir, accueil, parcours, épopée, jobs, vol, collections (montures et mascottes), guides (`notes/`), à propos.
- `src/components/` : quête, contenu du parcours, formulaire de profil, cristal SVG.
- `src/compte/` : compte facultatif (pages, accès dans l'en-tête, module Firebase), voir plus bas.
- `src/lib/noms.ts`, `src/middleware.ts`, `src/scripts/noms.ts` : noms d'instance et de boss qui dévoilent l'histoire, masqués dans le HTML de toutes les pages à la construction, puis affichés selon le choix du joueur (`ff14g:noms-affiches`) ou son profil (`tools/instances/README.md`, « Noms qui dévoilent l'histoire »). Sans fiche qui en marque, les pages sortent telles quelles.
- `src/lib/site.ts` : données et libellés (construction) ; `src/lib/profil.ts` : profil, portée et cases cochées (navigateur).
- `src/lib/temps-jeu.ts` (jour et semaine de jeu), `journal.ts` (historique des soirs), `ce-soir.ts` (rendez-vous et tuiles), `suivi.ts` (liaison avec les coches) : modules de la page Ce soir, testés par `node --test`.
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

L'outil Firebase est lancé par `npx firebase-tools@16.0.1` (version figée), sans installation globale ; il demande Node 22 ou plus.

Non configuré ici : nom de domaine personnalisé, déploiement automatique depuis GitHub, politique de sécurité
du contenu (CSP, voir « Compte facultatif »). Le site contient un script en ligne (choix du thème avant affichage) : une CSP stricte
devra l'autoriser.

## Intégration continue

Trois flux GitHub Actions, dans `.github/workflows/` :

| Flux | Quand | Ce qu'il fait |
|---|---|---|
| `controles.yml` | chaque pull request, chaque mise à jour de `main` | `task verify`, index de la base à jour, site sans compte sans aucun code Firebase |
| `apercu.yml` | chaque pull request | publie le site, sans compte, sur une adresse d'aperçu de 7 jours donnée en commentaire |
| `publication.yml` | à la main ; à chaque mise à jour de `main` si elle est activée | contrôle complet, puis mise en ligne |

Les tables et cartes du jeu ne sont pas dans le dépôt : elles sont téléchargées depuis XIVAPI au premier passage,
puis gardées en cache. Après un patch du jeu, changer `CACHE_JEU` dans les trois flux force un nouveau téléchargement.
Les actions sont épinglées par empreinte, avec leur version en commentaire.

Réglages du dépôt (Settings > Secrets and variables > Actions) :

| Nom | Type | Rôle |
|---|---|---|
| `FIREBASE_SERVICE_ACCOUNT` | secret | clé JSON d'un compte de service du projet ; sans lui, pas d'aperçu ni de publication |
| `PUBLICATION_AUTO` | variable | `oui` pour publier à chaque mise à jour de `main` ; absente, seule la publication à la main existe |
| `COMPTE_EN_LIGNE` | variable | `oui` pour publier avec le compte facultatif |
| `PUBLIC_FIREBASE_*`, `PUBLIC_EDITEUR_*` | variables | mêmes valeurs que `site/.env`, lues seulement si le compte est demandé |
| `SITE_URL` | variable | adresse publique du site, facultative |

Compte de service : le créer dans la console Google Cloud du projet avec les rôles indiqués par la documentation de
l'action (https://github.com/FirebaseExtended/action-hosting-deploy/blob/main/docs/service-account.md), dont
« Firebase Hosting Admin ». Cette documentation recommande une authentification sans clé (Workload Identity
Federation) plutôt qu'une clé JSON ; les flux d'ici utilisent la clé. Ne pas lancer `firebase init hosting:github` :
la commande écrirait ses propres flux par-dessus.

L'environnement `production` (Settings > Environments) permet d'exiger une approbation avant chaque mise en ligne.

## Compte facultatif

Un compte Firebase Authentication, sans mot de passe : connexion par Google ou par lien reçu par e-mail, réservée aux
16 ans et plus (case à cocher). Le compte garde l'adresse e-mail et les cases cochées (Cloud Firestore, document
`coches/{uid}`, champs `ids` et `maj`) et l'historique des soirs de la page Ce soir (document `journal/{uid}`, mêmes champs, 8 000 entrées au plus, 400 jours gardés, effacé avec le compte) ; le profil reste dans le navigateur, ainsi que les cases cochées sans compte, que la
page Compte permet d'ajouter au compte sur demande. Pages `/compte/` et `/confidentialite/`, accès discret dans l'en-tête, lien dans le pied de page.

**Rien ne change sans configuration.** Sans les quatre variables `PUBLIC_FIREBASE_*`, la construction ne produit ni les
pages du compte, ni l'accès dans l'en-tête, ni aucun code Firebase (`grep -ri firebase dist` ne trouve rien).

### Variables

Copier `site/.env.template` en `site/.env` (ignoré par git) et remplir, ou passer les variables dans l'environnement :

| Variable | Rôle |
|---|---|
| `PUBLIC_FIREBASE_API_KEY`, `PUBLIC_FIREBASE_AUTH_DOMAIN`, `PUBLIC_FIREBASE_PROJECT_ID`, `PUBLIC_FIREBASE_APP_ID` | Configuration de l'application Web (console Firebase > Paramètres du projet > Vos applications). Publiques : elles finissent dans les pages. |
| `PUBLIC_EDITEUR_NOM`, `PUBLIC_EDITEUR_CONTACT` | Responsable du site et contact (adresse e-mail ou adresse web), affichés sur la page Confidentialité. **Obligatoires** dès que le compte est activé : sinon la construction échoue. |
| `PUBLIC_FIREBASE_EMULATEUR` | `1` : branche le site sur les émulateurs d'authentification (`127.0.0.1:9099`) et Firestore (`127.0.0.1:8080`). Exige un projet `demo-…`. |

Une configuration Firebase incomplète fait aussi échouer la construction, avec la liste de ce qui manque.

### Quand Firebase est contacté

**Un visiteur non connecté ne contacte jamais Firebase.** Pour un joueur connecté, Firebase (Authentication et Cloud
Firestore) est contacté sur `/compte/` et sur les pages qui se servent des coches (accueil, parcours, vol, jobs, collections, Ce soir), à
l'arrivée et à chaque coche ; pas sur les pages de guide. Le code Firebase est chargé par import dynamique. L'accès de
l'en-tête affiche l'état à partir du seul marqueur local `ff14g:compte` (tenu à jour par la page de compte), sans charger
Firebase. La fenêtre Google n'est préparée qu'au clic.

Le navigateur garde une copie des coches du compte (`ff14g:fait-compte`) pour les afficher sans attendre ; elle est
effacée à la déconnexion et à la suppression du compte, qui efface aussi les coches en ligne. La liste locale `ff14g:fait`
n'est pas modifiée tant que le joueur est connecté. Il en va de même pour l'historique des soirs : liste locale `ff14g:journal`
intouchée, copie du compte `ff14g:journal-compte`, document en ligne `journal/{uid}` (règles dans `firestore.rules`, tests dans
`site/tests-regles/`). Le choix des lignes du carnet (`ff14g:lignes-ce-soir`) reste dans le navigateur.

Sécurité du lien par e-mail : le lien (à usage unique) est retiré de la barre d'adresse dès l'arrivée ; une action au retour
(`?suite=supprimer`, reconnexion avant suppression) n'est suivie que si cet appareil l'a demandée (`ff14g:compte-suite`),
et la fenêtre de suppression garde toujours le focus sur « Annuler ».

### Essayer avec les émulateurs, sans compte Google

Les émulateurs demandent Java 25 ou plus. Projet fictif `demo-ff14-guide` : aucun service réel n'est touché.

```bash
task compte:emulateurs     # construit avec l'émulateur, sert http://127.0.0.1:5000/, interface http://127.0.0.1:4000/
# ou, en développement :
task compte:auth           # dans un terminal : émulateurs d'authentification et Firestore
task compte:dev            # dans un autre : site en développement branché dessus
```

Les liens « envoyés » par e-mail s'affichent dans le terminal des émulateurs et dans l'interface (onglet Authentication) ;
les coches se lisent dans l'onglet Firestore ; on peut aussi lire les liens par `GET http://127.0.0.1:9099/emulator/v1/projects/demo-ff14-guide/oobCodes`. La connexion Google
ouvre une fenêtre de l'émulateur où l'on crée un compte fictif. Sans `PUBLIC_EDITEUR_*` dans `site/.env`, ces tâches
utilisent des valeurs marquées « démonstration » : ces constructions restent locales (`task build` et `task deploy`
reconstruisent avec `site/.env`).

### À faire dans la console Firebase (une fois)

1. **Authentication > Commencer**, puis **Méthode de connexion** : n'activer que
   - **E-mail/Mot de passe** avec **Lien envoyé par e-mail (connexion sans mot de passe)**, en laissant la connexion par mot
     de passe désactivée si la console le permet ;
   - **Google** (choisir l'adresse d'assistance affichée sur l'écran de consentement).
2. **Authentication > Paramètres** :
   - **Domaines autorisés** : le domaine public du site (et le domaine personnalisé s'il y en a un). Les domaines `…web.app`
     et `…firebaseapp.com` du projet y sont normalement déjà. **Retirer `localhost`** en production (l'émulateur n'en a pas
     besoin). Pour tester sur une adresse provisoire de `task deploy:preview`, vérifier qu'elle y figure, sinon l'ajouter.
   - **Protection contre l'énumération des adresses e-mail** : l'activer, si elle ne l'est pas déjà.
3. **Paramètres du projet > Vos applications** : créer une application Web et recopier sa configuration dans `site/.env`.
4. **Google Cloud > API et services > Identifiants**, clé d'API de l'application Web : la restreindre par **référent HTTP**
   (domaines du site, plus le domaine d'authentification) et par **API** (celles du compte : Identity Toolkit API et Token
   Service API, plus Cloud Firestore API ; liste à confirmer dans la console). Refaire ensuite le test de connexion. La clé est publique par nature :
   ces restrictions limitent ce qu'on peut faire avec elle.
5. **Authentication > Modèles** : vérifier le **nom public du projet** (affiché dans l'e-mail et sur l'écran Google),
   l'**expéditeur** et la langue (français) de l'e-mail de connexion. Le site demande le français (`auth.languageCode = 'fr'`),
   ce qui n'a pas pu être vérifié avec l'émulateur.
6. **Firestore Database > Créer une base de données** : mode **production**, à **Paris (`europe-west9`)**. Le lieu ne
   se change plus ensuite. Si la console ne propose pas ce lieu, s'arrêter et décider avant de continuer : la page
   Confidentialité doit nommer le lieu réellement créé.
7. **Publier les règles**, avant de publier le site : `task regles:deploy` (demande confirmation). Les tester d'abord avec
   `task regles:test`.
8. **Quotas** (Authentication > Utilisation, et la page des quotas de la documentation) : surveiller le nombre de liens
   envoyés par jour ; au-delà du quota, le site affiche « Le site a envoyé trop de liens aujourd'hui ».

### Ordre de mise en ligne

Base créée et règles publiées d'abord, site ensuite. `PUBLICATION_AUTO` à `oui` publie le site à chaque fusion dans `main`.
Si le site part avant la base et les règles, pour un joueur déjà connecté, toutes les cases apparaissent décochées sur le
parcours, le vol, les jobs, les collections et l'accueil, avec un message d'échec, et la suppression du compte échoue (ses coches du
navigateur, `ff14g:fait`, ne sont pas touchées). Donc, **avant** la fusion dans `main` : base créée (étape 6), règles
publiées (étape 7), clé d'API contrôlée (étape 4) et phrase du lieu de la base complétée dans la page Confidentialité
(`src/compte/pages/confidentialite.astro`).

### Avant la première mise en ligne du compte : tester Google sur une adresse d'aperçu

Constat du 2026-12-21 sur une adresse d'aperçu du projet : les adresses réservées `/__/auth/iframe` et
`/__/auth/handler` sont servies **sans** l'en-tête `X-Frame-Options` de `firebase.json`. Les en-têtes personnalisés ne
s'y appliquent donc pas, et `DENY` ne bloque pas ce cadre. La connexion Google elle-même reste à essayer dans un
navigateur.

`firebase.json` envoie `X-Frame-Options: DENY` sur toutes les adresses. La connexion Google charge un cadre interne
(`/__/auth/iframe`) servi par le domaine d'authentification. La documentation Firebase ne dit pas si les en-têtes
personnalisés s'appliquent aux adresses réservées `/__/` ; l'émulateur ne le montre pas. Donc, obligatoirement :

1. `task deploy:preview`, ouvrir `/compte/` sur l'adresse d'aperçu, se connecter avec Google, se déconnecter.
2. Si la fenêtre Google échoue (cadre refusé dans la console du navigateur) : remplacer, dans `firebase.json`,
   `X-Frame-Options: DENY` par `SAMEORIGIN`, et régler `PUBLIC_FIREBASE_AUTH_DOMAIN` sur le domaine qui sert le site,
   comme le recommande la documentation Firebase (« redirect best practices », option 1), pour que le cadre soit de la
   même origine. Refaire le test.

Ne jamais ajouter `Cross-Origin-Opener-Policy: same-origin` : il casse la fenêtre de connexion.

### Garde-fou de publication

`task compte:emulateurs` laisse dans `site/dist` une construction d'émulateur (témoin `site/dist/.emulateur`). Le
`predeploy` de `firebase.json` lance `tools/garde_publication.sh`, qui refuse toute publication (`firebase deploy`,
`task deploy`, `task deploy:preview`) d'un `site/dist` vide ou construit pour l'émulateur.

### Politique de sécurité du contenu (CSP) : pas encore en place

Politique à viser, en en-tête HTTP dans `firebase.json` (ou en `<meta>` produit par Astro, `security.csp`) :

```
default-src 'self'; script-src 'self' 'sha256-…' https://apis.google.com; style-src 'self';
connect-src 'self' https://identitytoolkit.googleapis.com https://securetoken.googleapis.com https://firestore.googleapis.com;
frame-src https://<domaine d'authentification>; img-src 'self' data:; object-src 'none'; base-uri 'self';
frame-ancestors 'none'
```

(en développement avec l'émulateur, ajouter `http://127.0.0.1:9099` à `connect-src` et `frame-src`).
Pourquoi elle n'est pas en place : Astro 7.5 sait produire une CSP avec les empreintes des scripts en ligne
(`security.csp`), mais elle passe par une balise `<meta>` (qui ignore `frame-ancestors`) et ses empreintes de styles
interdisent les attributs `style="…"` qu'emploie l'accueil (`style="--i: …"`). Il faudrait reprendre ces animations,
puis vérifier la fenêtre Google en production : hors du périmètre de cette étape.

Le texte de la page Confidentialité s'appuie sur https://firebase.google.com/support/privacy (lu le 27 décembre 2026) :
Firebase Authentication traite les données aux États-Unis, Cloud Firestore est un service « global » dont le lieu se choisit à la création de la base, dans la console (instruction au propriétaire, pas citation de la page). Il n'est pas un avis juridique ; à faire relire.

