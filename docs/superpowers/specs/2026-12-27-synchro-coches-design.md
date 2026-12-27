# Coches synchronisées avec le compte — conception

Date : 2026-12-27. État : à valider.

## Intention

Les cases cochées du site « Une heure en Éorzéa » vivent dans le `localStorage` du navigateur : elles ne suivent pas le joueur sur un autre appareil et disparaissent s'il efface les données du site. Le compte facultatif (Firebase Authentication) est en ligne depuis le 2026-12-27 mais ne garde rien.

On veut qu'**un joueur connecté retrouve ses coches partout où il se connecte**, sans rien changer pour celui qui n'a pas de compte.

## Buts

Décidés par le propriétaire du site le 2026-12-27 :

- **Connecté** : la base de données est la référence. À l'arrivée sur une page, le site lit la base et coche ou décoche les cases en conséquence. Chaque coche ou décoche met la base à jour.
- **Non connecté** : fonctionnement actuel, coches dans le `localStorage`, aucun appel réseau.
- **Reprise** : le site peut proposer de reprendre dans le compte les coches du navigateur.
- **Deux listes séparées** : les coches du compte et celles du navigateur ne se mélangent pas. À la déconnexion, le navigateur réaffiche ses coches locales d'avant la connexion ; celles du compte ne restent pas visibles.

## Hors périmètre

- Le profil (niveau, chapitre, essai gratuit) : il reste dans le navigateur, connecté ou non. Étape suivante éventuelle.
- Le suivi en direct entre deux appareils ouverts en même temps : chacun se met d'accord à la page suivante ou au rechargement.
- Le travail hors ligne : pas de file d'attente d'écritures.
- Tout code côté serveur (Cloud Functions) : le projet reste sur la formule gratuite.
- Les filtres du parcours (`ff14g:filtres-parcours`) et le thème : ils restent locaux.

## À éviter absolument

- Un visiteur sans compte dont le navigateur contacte Firebase ou charge du code Firebase.
- Un site construit sans configuration Firebase qui contient du code Firebase (le contrôle de `controles.yml` doit rester vert).
- Un joueur qui peut lire ou écrire les coches d'un autre.
- Des coches du compte qui restent lisibles dans le navigateur après la déconnexion.
- Une case qui reste cochée à l'écran alors que la base a refusé l'écriture.
- Un compte supprimé dont les coches restent en base.
- Une page Confidentialité qui dit encore que le compte ne garde que l'adresse e-mail.

## Contraintes

- Le site est statique (Astro, `output: 'static'`), hébergé sur Firebase Hosting. Tout se passe dans le navigateur.
- Le compte est facultatif à la construction : sans les quatre `PUBLIC_FIREBASE_*`, ni page de compte ni code Firebase. Le mécanisme existant est un alias Vite (`@compte/entete` pointe vers `Vide.astro` sans compte), posé dans `site/astro.config.mjs`.
- Toutes les lectures et écritures de coches passent déjà par `site/src/lib/profil.ts` (`lireFaits`, `estFait`, `marquerFait`, événement `ff14g:fait`). Pour les coches, les pages ne touchent jamais le stockage directement : `Base.astro` coche les cases de toutes les pages (parcours, vol, jobs), et `index.astro`, `parcours.astro` et `vol.astro` lisent l'état par `estFait`. (`parcours.astro` écrit bien dans le `localStorage`, mais seulement ses filtres, hors périmètre.)
- L'état « connecté » est connu sans Firebase par le marqueur local `ff14g:compte` (`'1'`), écrit par `site/src/compte/firebase.ts`.
- La règle actuelle « aucun appel réseau hors de `/compte/` » est écrite dans `CLAUDE.md`, `site/README.md` et la page Confidentialité. Cette conception la remplace par : **aucun appel réseau pour un visiteur non connecté ; pour un joueur connecté, Firebase est contacté sur `/compte/` et sur les pages qui affichent des coches**.
- Le SDK installé (`firebase` 13.5.1) fournit la version allégée de Firestore, `firebase/firestore/lite`, avec `getDoc`, `setDoc`, `updateDoc`, `deleteDoc`, `arrayUnion`, `arrayRemove`, `serverTimestamp` et `connectFirestoreEmulator` (vérifié dans `node_modules/@firebase/firestore/dist/lite/index.d.ts`).

## Approches envisagées

1. **Un document par joueur, lu à l'arrivée sur la page — retenue (choix du propriétaire).** Un document Firestore par compte contient la liste des identifiants cochés. Une lecture à l'arrivée, une écriture par coche qui ajoute ou retire un identifiant. Version allégée de Firestore, donc peu de code en plus. Limite acceptée : deux appareils ouverts en même temps ne se voient qu'à la page suivante.
2. **Le même document, suivi en direct — écartée.** Connexion ouverte, coches visibles aussitôt sur l'autre appareil, hors ligne géré. Demande la version complète de Firestore, nettement plus lourde sur chaque page, et une connexion permanente à Google. Le passage de 1 à 2 reste possible sans changer la forme des données.
3. **Un document par coche — écartée.** Une page coûterait autant de lectures qu'il y a de coches, sans bénéfice.

Realtime Database a été écartée d'emblée : un produit de plus, sans avantage sur Firestore pour une liste par joueur.

## Conception

### Données en base

- Collection `coches`, un document par compte, identifiant du document = identifiant du compte (`uid`).
- Champs : `ids` (liste de chaînes, les identifiants de coches tels que le site les utilise déjà) et `maj` (date du serveur à la dernière écriture).
- Un document absent vaut une liste vide.

### Règles de sécurité

Fichier `firestore.rules` à la racine, référencé par `firebase.json` :

- lecture, création, modification et suppression de `coches/{uid}` seulement si le demandeur est connecté et que son `uid` est celui du document ;
- à l'écriture : seuls les champs `ids` et `maj`, `ids` est une liste d'au plus 5 000 éléments (le catalogue en compte quelques centaines ; la borne empêche l'abus) ;
- tout le reste de la base est fermé.

Les règles sont testées contre l'émulateur Firestore : un joueur lit et écrit son document, ne lit ni n'écrit celui d'un autre, un visiteur non connecté ne lit rien, un document mal formé est refusé.

### Dans le navigateur

**Deux listes, une seule interface.** `profil.ts` garde la même interface pour les pages. Il choisit sa source au chargement :

- marqueur `ff14g:compte` absent, ou site construit sans compte : liste locale `ff14g:fait`, comportement actuel inchangé ;
- marqueur présent : liste du compte.

**Copie du compte dans le navigateur.** Pour que les cases n'apparaissent pas vides puis cochées d'un coup, le site garde la dernière liste connue du compte sous une clé distincte (`ff14g:fait-compte`, avec l'`uid` du compte). À l'arrivée sur une page, il affiche cette copie tout de suite, puis lit la base et corrige l'affichage si elle diffère. Cette copie est effacée à la déconnexion, à la suppression du compte, et si l'`uid` ne correspond pas au compte connecté. La liste locale `ff14g:fait` n'est jamais modifiée tant que le joueur est connecté.

**Chargement de Firebase.** Un nouveau module du dossier `site/src/compte/` porte l'accès à Firestore. Il est chargé par import dynamique, seulement si le marqueur est présent **et** que la page se sert des coches : celles qui ont des cases (parcours, vol, jobs) et l'accueil, qui n'a pas de case mais écarte de ses suggestions ce qui est déjà coché. Les pages de guide ne chargent rien. Il passe par un alias du même type que `@compte/entete`, qui pointe vers un module vide quand le site est construit sans compte. L'initialisation de l'application Firebase et de l'authentification, aujourd'hui dans `firebase.ts`, doit être partagée entre la page de compte et ce module sans que la page de compte charge Firestore pour rien, ni que les pages de coches chargent le code des fenêtres de connexion.

**Arrivée sur une page, joueur connecté.**

1. Affichage immédiat depuis la copie du compte.
2. Chargement du module, attente de l'état de connexion réel.
3. Si la session n'existe plus (expirée, compte supprimé ailleurs) : effacer le marqueur et la copie, repasser sur la liste locale, réafficher.
4. Sinon : lire le document, remplacer la liste et la copie, émettre `ff14g:fait` pour que les pages se redessinent.
5. Si la lecture échoue (pas de réseau) : garder la copie affichée et prévenir par un message court que les coches n'ont pas pu être mises à jour.

**Coche ou décoche, joueur connecté.**

1. La case change tout de suite à l'écran (liste et copie mises à jour, événement émis).
2. Écriture en base : ajout ou retrait de l'identifiant (`arrayUnion` / `arrayRemove`), date `maj` posée par le serveur, création du document s'il n'existe pas.
3. Si l'écriture échoue : la case revient à son état d'avant et un message court le dit (« La coche n'a pas pu être enregistrée. Vérifiez votre connexion. »).
4. Tant que la première lecture de la base n'est pas revenue, une coche faite par le joueur ne doit pas être écrasée par le résultat de cette lecture.

**Plusieurs onglets.** L'événement `storage` existant est étendu à la copie du compte et au marqueur : un onglet qui voit le marqueur changer (connexion ou déconnexion dans un autre onglet) change de source et se redessine.

### Connexion, déconnexion, suppression

- **Connexion** (sur `/compte/`) : le marqueur est posé ; les pages de coches passent sur la liste du compte à leur prochain chargement.
- **Déconnexion** : la copie du compte est effacée avec le marqueur. Les pages réaffichent la liste locale, intacte.
- **Suppression du compte** : le document `coches/{uid}` est supprimé, puis le compte. Firebase peut refuser la suppression du compte en exigeant une reconnexion récente (`auth/requires-recent-login`, parcours déjà géré par la page). Deux exigences : jamais de compte supprimé avec des coches restées en base ; et si la suppression du compte échoue, les coches du joueur ne sont pas perdues.

### Reprise des coches du navigateur

Sur la page `/compte/`, vue « connecté », quand la liste locale contient des coches absentes du compte :

```
Vos coches
Votre compte garde 42 cases cochées.
Ce navigateur en contient 17 autres, cochées sans compte.
[ Les ajouter à mon compte ]
```

- Le bloc affiche toujours le nombre de coches du compte ; la deuxième ligne et le bouton n'apparaissent que s'il y a des coches locales absentes du compte.
- Le bouton ajoute ces coches au compte (une seule écriture). Il ne décoche jamais rien et ne modifie pas la liste locale.
- L'ajout lui-même ne se fait que sur cette page. Aucune fenêtre ne s'ouvre ailleurs.
- **Compte vide, navigateur avec des coches (décidé par le propriétaire le 2026-12-27).** Le compte est en ligne depuis le 2026-12-27 : à la publication de la synchronisation, un navigateur déjà connecté passera sur la liste du compte, vide, et ses cases apparaîtront décochées. Dans ce cas précis (la base a répondu, le compte n'a aucune coche, la liste locale en a), les pages qui ont des cases affichent une ligne discrète : « Ce navigateur contient 17 cases cochées sans compte. Les ajouter à votre compte », le lien menant à `/compte/`. La ligne disparaît dès que le compte a au moins une coche. Choix du rédacteur : elle n'apparaît pas quand le compte a déjà des coches (le bloc de `/compte/` suffit), pour ne pas insister sur un ordinateur partagé. L'ajout automatique a été écarté : sur un ordinateur partagé, les coches de quelqu'un d'autre entreraient dans le compte.
- Après l'ajout, la deuxième ligne disparaît (il n'y a plus de coche locale absente du compte).

### Textes et règles à mettre à jour

- **Page Confidentialité** : ce que le compte contient (les cases cochées, plus seulement l'adresse) ; Firebase contacté aussi sur les pages de coches pour un joueur connecté ; Cloud Firestore comme service, son lieu d'hébergement (Paris, une fois la base créée et le lieu constaté dans la console) et sa durée de conservation ; la copie du compte dans le navigateur, effacée à la déconnexion ; la suppression du compte efface les coches. Les affirmations sur Firebase viennent de la page « Firebase : confidentialité et sécurité », à relire, avec la date `LU_LE` mise à jour ; rien n'est affirmé sans l'avoir lu.
- **Page Compte** (`compte.astro`) : trois passages disent que le compte ne garde rien (vue déconnectée, vue connectée, bloc de suppression). Ils deviennent : le compte garde vos cases cochées ; le profil reste dans le navigateur ; supprimer le compte efface aussi les coches en ligne.
- **`CLAUDE.md` et `site/README.md`** : la nouvelle règle sur les appels réseau (voir Contraintes), Firestore dans la section du compte, les étapes de console. La même règle est rappelée dans les commentaires de `firebase.ts` et de `CompteEntete.astro` et dans l'aide de l'en-tête : à mettre à jour aussi.
- **`controles.yml`** : le contrôle « sans configuration, aucun code de compte » reste tel quel et doit passer.

### Émulateur et outillage

- `firebase.json` : émulateur Firestore ajouté à côté de celui d'authentification ; les tâches `compte:emulateurs`, `compte:auth` et `compte:dev` le lancent aussi. Le module Firestore se branche sur l'émulateur quand `PUBLIC_FIREBASE_EMULATEUR` vaut `1`, comme l'authentification. La garde de publication (`tools/garde_publication.sh`) continue de refuser une construction d'émulateur grâce au témoin `.emulateur` ; elle n'a pas à changer.
- Une tâche du `Taskfile.yml` publie les règles (`firebase deploy --only firestore:rules`), avec demande de confirmation. La publication automatique (`publication.yml`) continue de ne publier que l'hébergement.

### À faire par le propriétaire dans les consoles (une fois)

1. Console Firebase > Firestore Database : créer la base en mode production, à **Paris (`europe-west9`)**, lieu choisi par le propriétaire le 2026-12-27. **Le lieu ne se change plus ensuite.** Si la console ne propose pas ce lieu, s'arrêter et demander au propriétaire : la page Confidentialité nomme le lieu réellement créé, jamais un lieu supposé.
2. Publier les règles avec la nouvelle tâche, **avant** de publier le site.
3. Google Cloud > Identifiants : si la clé d'API est restreinte par API, y ajouter Cloud Firestore API.

## Ordre de mise en ligne

Règles publiées et base créée d'abord, site ensuite. `PUBLICATION_AUTO` vaut `oui` : la fusion dans `main` publie le site. La base et les règles doivent donc exister avant la fusion ; sinon un joueur connecté verrait le message d'échec de lecture (les coches du navigateur ne seraient pas touchées).

## Vérification attendue

- Tests des règles contre l'émulateur.
- La logique de choix de source, de copie et de retour en arrière est isolée du DOM et de Firebase pour être testée seule.
- Dans le navigateur, avec les émulateurs : sans compte, aucune requête hors du site et coches locales inchangées ; connecté, cocher sur un navigateur puis retrouver la coche dans un autre ; écriture refusée (émulateur coupé) : la case revient et le message s'affiche ; déconnexion : les coches locales d'avant reviennent ; reprise : le compteur et le bouton se comportent comme décrit ; suppression du compte : le document disparaît de l'émulateur.
- `task verify` vert, et le site construit sans configuration ne contient aucun code Firebase.

## Laissé au réalisateur

- Le découpage exact des modules et le nom de l'alias.
- L'outil de test JavaScript : le site n'en a pas aujourd'hui (les tests existants sont en Python, pour `tools/`). Choisir le plus léger qui convient.
- La façon de garantir les deux exigences de la suppression du compte (ordre des opérations, remise en place du document en cas d'échec, ou vérification de la connexion récente avant de commencer).
- L'emplacement et l'apparence des messages courts d'échec, dans le style du site, lisibles par un lecteur d'écran.
- Lancer ou non les tests des règles dans `controles.yml` (l'émulateur demande Java) ; à défaut, une tâche locale documentée.

## Choix faits par le rédacteur, à confirmer à la relecture

- Coches seulement, pas le profil.
- Copie du compte dans le navigateur pour l'affichage immédiat, effacée à la déconnexion.
- Firebase n'est chargé que sur les pages qui se servent des coches (parcours, vol, jobs, accueil), pas sur les pages de guide.
- La reprise est proposée à chaque fois que le navigateur a des coches absentes du compte, pas seulement à la création, et seulement sur `/compte/`.
- Écriture refusée : la case revient en arrière, pas de nouvelle tentative automatique.
- Borne de 5 000 identifiants par document.
- Les règles se publient à la main par une tâche, pas par la publication automatique.
