# Coches synchronisées avec le compte — plan de réalisation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**But :** un joueur connecté retrouve ses cases cochées partout où il se connecte ; rien ne change pour un visiteur sans compte.

**Architecture :** toute la logique (choix de la source, copie du compte, retour en arrière) vit dans un module sans DOM ni Firebase, `site/src/lib/coches.ts`, testé seul. `profil.ts` garde son interface et lui délègue. L'accès à Firestore est un module du dossier `site/src/compte/`, chargé par import dynamique à travers un alias qui pointe vers un module vide quand le site est construit sans compte.

**Outils :** Astro 7, TypeScript, `firebase` 13.5.1 (`firebase/firestore/lite`), tests JavaScript par `node --test` (Node 24 en CI, exécute le TypeScript sans outil), `@firebase/rules-unit-testing` et l'émulateur Firestore pour les règles, Taskfile.

**Conception :** `docs/superpowers/specs/2026-12-27-synchro-coches-design.md` — à lire avant de commencer.

## Contraintes générales

- Français partout : code, commentaires, messages de commit, textes du site. Commits finis par `Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>` (ou le modèle qui a écrit).
- Un visiteur sans compte ne charge aucun code Firebase et ne fait aucun appel réseau.
- Le site construit sans les `PUBLIC_FIREBASE_*` ne contient aucun code Firebase : `grep -rIlE 'firebase|googleapis|identitytoolkit' site/dist` ne trouve rien.
- Pour un joueur connecté, Firebase n'est contacté que sur `/compte/` et sur les pages qui se servent des coches (parcours, vol, jobs, accueil).
- La liste locale `ff14g:fait` n'est jamais modifiée tant que le joueur est connecté.
- La copie du compte vit sous `ff14g:fait-compte`, au format `{"uid": "...", "ids": ["..."]}`. Elle est effacée à la déconnexion et à la suppression du compte.
- Base : collection `coches`, document `coches/{uid}`, champs `ids` (liste de chaînes) et `maj` (date du serveur). Au plus 5 000 identifiants.
- Aucun code côté serveur (pas de Cloud Functions).
- `site/src/data/*.json` est généré : ne pas l'éditer.
- Textes sur Firebase dans la page Confidentialité : n'écrire que ce qui a été lu sur la page « Firebase : confidentialité et sécurité », et mettre `LU_LE` à jour.
- Ne jamais lancer `task deploy`, `task regles:deploy` ni pousser : la mise en ligne appartient au propriétaire.

## Décisions prises par ce plan (la conception les laissait au réalisateur)

- **Tests JavaScript :** `node --test`, sans dépendance. `coches.ts` n'importe donc ni JSON, ni Astro, ni `import.meta.env`, et n'emploie que du TypeScript effaçable (pas d'`enum`, pas de propriétés de paramètre).
- **Suppression du compte :** lire la liste, supprimer le document, supprimer le compte ; si la suppression du compte échoue, récrire le document avec la liste lue, puis relancer l'erreur.
- **Messages d'échec :** le « toast » existant de `Base.astro` (`role="status"`, `aria-live="polite"`).
- **Tests des règles :** une tâche `task regles:test`, lancée aussi dans `controles.yml`. Elle ne fait pas partie de `task verify` (elle demande Java).

## Points de vigilance

Cas que la conception implique sans les détailler ; chacun a son test dans la tâche indiquée.

1. **Copie du compte illisible** (`ff14g:fait-compte` qui n'est pas du JSON, ou sans liste `ids`) : traitée comme vide, sans erreur. → tâche 1.
2. **Coche puis décoche rapide de la même case** alors que la première écriture échoue : l'écran finit sur ce que le joueur a demandé en dernier si la dernière écriture réussit ; un retour en arrière tardif ne ressuscite pas un état périmé. → tâche 1.
3. **Stockage du navigateur bloqué** (`localStorage` qui lève une erreur) : les coches marchent pour la page, sans plantage. → tâche 1.
4. **Document mal formé en base** (`ids` absent ou pas une liste, éléments qui ne sont pas des chaînes) : lu comme une liste vide ou nettoyée. → tâche 1 (`nettoyerIds`).
5. **Site servi sous un sous-dossier** (`BASE_PATH=/sous-dossier/`) : le lien de la ligne « compte vide » passe par `u()`. → tâche 4.

## Fichiers

| Fichier | Rôle |
|---|---|
| `site/src/lib/coches.ts` (créé) | logique des coches : source, copie du compte, synchronisation, retour en arrière |
| `site/tests/coches.test.ts` (créé) | tests de cette logique |
| `firestore.rules` (créé), `site/tests-regles/regles.test.ts` (créé) | règles de sécurité et leurs tests |
| `firebase.json`, `Taskfile.yml`, `.github/workflows/controles.yml` | émulateur Firestore, tâches `test:site`, `regles:test`, `regles:deploy` |
| `site/src/compte/app.ts` (créé) | application Firebase et authentification partagées, marqueur local |
| `site/src/compte/firebase.ts` | importe `app.ts` ; la suppression efface les coches |
| `site/src/compte/coches-distant.ts`, `site/src/compte/CochesVide.ts` (créés) | accès Firestore, et son remplaçant vide |
| `site/astro.config.mjs`, `site/tsconfig.json` | alias `@compte/coches` |
| `site/src/lib/compte.ts` | clé `CLE_FAIT_COMPTE` |
| `site/src/lib/profil.ts` | délègue les coches à `coches.ts` |
| `site/src/layouts/Base.astro`, `site/src/styles/global.css` | synchronisation à l'arrivée, messages, ligne « compte vide » |
| `site/src/compte/pages/compte.astro` | bloc « Vos coches », reprise, textes |
| `site/src/compte/pages/confidentialite.astro`, `site/src/compte/CompteEntete.astro`, `CLAUDE.md`, `site/README.md` | textes et règles |

---

### Tâche 1 : logique des coches

**Fichiers :**
- Créer : `site/src/lib/coches.ts`, `site/tests/coches.test.ts`
- Modifier : `Taskfile.yml` (tâche `test:site`, ajoutée à `verify` après `test`)

**Interfaces :**
- Consomme : rien.
- Produit, dans `site/src/lib/coches.ts` :

```ts
export const CLE_FAIT = 'ff14g:fait';
export const CLE_FAIT_COMPTE = 'ff14g:fait-compte';
export const CLE_MARQUEUR = 'ff14g:compte';

export type Stockage = Pick<Storage, 'getItem' | 'setItem' | 'removeItem'>;
/** Accès à la base. `lire` rend null s'il n'y a plus de session. */
export type Distant = {
  lire(): Promise<{ uid: string; ids: string[] } | null>;
  ajouter(ids: string[]): Promise<void>;
  retirer(id: string): Promise<void>;
};
export type Options = {
  stockage: Stockage;
  /** Charge l'accès à la base ; null quand le site est construit sans compte. */
  charger: (() => Promise<Distant | null>) | null;
  /** Appelé après tout changement de la liste affichée. */
  changement: () => void;
  /** Message court à montrer au joueur. */
  message: (texte: string) => void;
};
export type Coches = {
  source(): 'local' | 'compte';
  faits(): Set<string>;
  marquer(id: string, fait: boolean): Promise<void>;
  /** Arrivée sur une page : lit la base si la source est le compte. Sans effet en local. */
  synchroniser(): Promise<void>;
  /** Vrai une fois la base lue avec succès depuis le chargement de la page. */
  synchronise(): boolean;
  /** Coches locales absentes du compte (vide en local ou avant synchronisation). */
  aReprendre(): string[];
  /** Ajoute au compte les coches de aReprendre(), en une écriture. */
  reprendre(): Promise<void>;
  /** Un autre onglet a changé `cle` (null : tout). Relit et rappelle `changement` si besoin. */
  relire(cle: string | null): void;
};
export function nettoyerIds(v: unknown): string[];
export function creerCoches(o: Options): Coches;

export const MSG_LECTURE = "Vos coches n'ont pas pu être mises à jour. Vérifiez votre connexion.";
export const MSG_ECRITURE = "La coche n'a pas pu être enregistrée. Vérifiez votre connexion.";
```

Comportement à respecter (la conception, section « Dans le navigateur », fait foi) :

- `source()` vaut `'compte'` si `charger` n'est pas null et que `stockage.getItem(CLE_MARQUEUR) === '1'`, sinon `'local'`. Elle est réévaluée par `relire`.
- En local : `faits()` lit `CLE_FAIT` (liste JSON), `marquer` l'écrit ; aucun appel à `charger`.
- En compte : `faits()` part de la copie `CLE_FAIT_COMPTE` ; `marquer` change la liste et la copie tout de suite, appelle `changement`, puis écrit en base (`ajouter([id])` ou `retirer(id)`).
- Les écritures en base partent une par une, dans l'ordre des demandes.
- Écriture échouée : `message(MSG_ECRITURE)`, et la coche revient à son état d'avant **seulement si** aucune demande plus récente ne porte sur le même identifiant.
- `synchroniser` : `lire()` rend null → `removeItem(CLE_MARQUEUR)`, `removeItem(CLE_FAIT_COMPTE)`, la source devient `'local'`, `changement()`. Rend une liste → elle remplace la liste et la copie (avec l'`uid`), puis les coches demandées par le joueur pendant la lecture sont réappliquées par-dessus, `changement()`. Lève une erreur → la copie reste affichée, `message(MSG_LECTURE)`, `synchronise()` reste faux.
- `nettoyerIds` : rend les chaînes non vides d'un tableau, sans doublon ; tout autre valeur donne `[]`.

- [ ] **Étape 1 : écrire les tests qui échouent** dans `site/tests/coches.test.ts` (`node:test`, `node:assert/strict`, import `../src/lib/coches.ts`). Un faux stockage (`Map`) et un faux `Distant` dont chaque appel rend une promesse que le test résout ou rejette à la main. Tests, un par ligne :

| Nom | Vérifie |
|---|---|
| `local : marquer écrit ff14g:fait et ne charge rien` | `stockage` contient `'["p:1"]'` ; `charger` jamais appelé |
| `sans compte construit : le marqueur est ignoré` | `charger: null`, marqueur `'1'` → `source() === 'local'` |
| `compte : la copie s'affiche avant la lecture` | copie `{"uid":"u","ids":["a"]}` → `faits().has('a')` avant `synchroniser` |
| `compte : la lecture remplace la copie` | `lire` rend `{uid:'u', ids:['b']}` → `faits()` vaut `{b}`, copie récrite, `synchronise()` vrai |
| `compte : la liste locale n'est jamais modifiée` | après `marquer` et `synchroniser`, `CLE_FAIT` inchangée |
| `compte : une coche faite pendant la lecture survit` | `marquer('x', true)` avant la résolution de `lire` (qui rend `[]`) → `faits().has('x')` |
| `compte : session perdue, retour au local` | `lire` rend null → marqueur et copie retirés, `source() === 'local'`, `faits()` vaut la liste locale |
| `compte : lecture en échec, la copie reste` | `lire` rejette → `faits()` inchangé, `message` reçoit `MSG_LECTURE`, `synchronise()` faux |
| `compte : écriture en échec, la coche revient` | `ajouter` rejette → `faits().has('x')` faux, `message` reçoit `MSG_ECRITURE`, `changement` rappelé |
| `compte : coche puis décoche, la première échoue` | `marquer('x', true)` puis `marquer('x', false)` ; `ajouter` rejette, `retirer` réussit → `faits().has('x')` faux, une seule écriture en cours à la fois |
| `compte : copie illisible` | `CLE_FAIT_COMPTE` vaut `'{'` puis `'{"uid":"u"}'` → `faits().size === 0`, pas d'erreur |
| `stockage bloqué` | `getItem`/`setItem` lèvent → `marquer` puis `faits()` cohérents, pas d'erreur |
| `nettoyerIds` | `['a', 'a', '', 3, null]` → `['a']` ; `undefined`, `'a'`, `{}` → `[]` |
| `aReprendre et reprendre` | local `['a','b']`, compte `['b']` → `aReprendre()` vaut `['a']` ; `reprendre()` appelle `ajouter(['a'])` une fois, puis `aReprendre()` est vide et `CLE_FAIT` inchangée |
| `relire : le marqueur change dans un autre onglet` | marqueur retiré puis `relire(CLE_MARQUEUR)` → `source() === 'local'`, `changement` rappelé |

- [ ] **Étape 2 : vérifier qu'ils échouent**

Lancer : `node --test "site/tests/*.test.ts"`
Attendu : échec, module `coches.ts` introuvable.

- [ ] **Étape 3 : écrire `site/src/lib/coches.ts`** selon l'interface et le comportement ci-dessus.

- [ ] **Étape 4 : vérifier qu'ils passent**

Lancer : `node --test "site/tests/*.test.ts"`
Attendu : 15 tests réussis, 0 échec.

- [ ] **Étape 5 : ajouter au `Taskfile.yml`** la tâche `test:site` (`desc: Lance les tests JavaScript du site`, commande `node --test "site/tests/*.test.ts"`) et l'appeler dans `verify` juste après `test`.

Lancer : `task test:site`
Attendu : 15 tests réussis.

- [ ] **Étape 6 : commit**

```bash
git add site/src/lib/coches.ts site/tests/coches.test.ts Taskfile.yml
git commit -m "Ajoute la logique des coches du compte et ses tests"
```

---

### Tâche 2 : règles de sécurité et émulateur Firestore

**Fichiers :**
- Créer : `firestore.rules`, `site/tests-regles/regles.test.ts`
- Modifier : `firebase.json`, `Taskfile.yml`, `.github/workflows/controles.yml`, `site/package.json` (dépendance de développement `@firebase/rules-unit-testing`)

**Interfaces :**
- Consomme : rien.
- Produit : document `coches/{uid}` avec `ids` et `maj` ; émulateur Firestore sur `127.0.0.1:8080` ; tâches `regles:test` et `regles:deploy`.

- [ ] **Étape 1 : installer** `@firebase/rules-unit-testing` en dépendance de développement (`npm --prefix site install -D @firebase/rules-unit-testing`), dans la version compatible avec `firebase` 13 (lire l'avertissement de dépendance d'`npm`).

- [ ] **Étape 2 : déclarer l'émulateur** dans `firebase.json` : bloc `"firestore": { "rules": "firestore.rules" }` et, dans `emulators`, `"firestore": { "host": "127.0.0.1", "port": 8080 }`.

- [ ] **Étape 3 : écrire les tests qui échouent** dans `site/tests-regles/regles.test.ts` (`node:test`, `initializeTestEnvironment` avec le projet `demo-ff14-guide` et le fichier `firestore.rules`, `assertSucceeds` / `assertFails`) :

| Nom | Vérifie |
|---|---|
| `un joueur crée et lit son document` | `alice` écrit `coches/alice` `{ids: ['p:1'], maj: serverTimestamp()}` puis le lit : réussit |
| `un joueur ajoute et retire une coche` | `setDoc` avec `merge` et `arrayUnion`, puis `arrayRemove` : réussit |
| `un joueur supprime son document` | réussit |
| `un joueur ne lit pas le document d'un autre` | `bob` lit `coches/alice` : refusé |
| `un joueur n'écrit pas le document d'un autre` | refusé |
| `un visiteur non connecté ne lit ni n'écrit` | refusé |
| `un champ en trop est refusé` | `{ids: [], maj: serverTimestamp(), autre: 1}` : refusé |
| `ids doit être une liste` | `{ids: 'p:1', maj: serverTimestamp()}` : refusé |
| `plus de 5 000 identifiants est refusé` | liste de 5 001 chaînes : refusé ; 5 000 : réussit |
| `maj doit être la date du serveur` | `maj: new Date(0)` : refusé |
| `le reste de la base est fermé` | `alice` lit `autre/x` : refusé |

- [ ] **Étape 4 : ajouter la tâche `regles:test`** au `Taskfile.yml` (`desc: "Teste les règles Firestore contre l'émulateur (demande Java 11 ou plus)"`, `deps: [install]`) :

```
{{.FIREBASE}} emulators:exec --only firestore --project {{.PROJET_DEMO}} 'node --test "site/tests-regles/*.test.ts"'
```

Lancer : `task regles:test`
Attendu : échec (fichier `firestore.rules` absent ou tout refusé).

- [ ] **Étape 5 : écrire `firestore.rules`** : `rules_version = '2'` ; sur `coches/{uid}`, lecture et suppression si `request.auth != null && request.auth.uid == uid` ; création et modification à la même condition, plus `request.resource.data.keys().hasOnly(['ids', 'maj'])`, `ids is list`, `ids.size() <= 5000`, `maj == request.time`. Rien d'autre n'est ouvert.

- [ ] **Étape 6 : vérifier que les tests passent**

Lancer : `task regles:test`
Attendu : 11 tests réussis, 0 échec.

- [ ] **Étape 7 : brancher l'outillage.**
  - `Taskfile.yml` : `compte:emulateurs` lance `--only auth,firestore,hosting` ; `compte:auth` lance `--only auth,firestore` (mettre leurs `desc` à jour) ; nouvelle tâche `regles:deploy` (`desc: Publie les règles Firestore du projet`, `prompt: Publier les règles de sécurité Firestore ?`, même `preconditions` sur `.firebaserc` que `deploy`, commande `{{.FIREBASE}} deploy --only firestore:rules`).
  - `controles.yml` : une étape `Règles Firestore` après `Contrôle complet`, qui lance `task regles:test`.

Lancer : `task --list | grep -E 'regles|test:site'`
Attendu : `regles:deploy`, `regles:test`, `test:site` listées.

- [ ] **Étape 8 : commit**

```bash
git add firestore.rules firebase.json Taskfile.yml .github/workflows/controles.yml site/package.json site/package-lock.json site/tests-regles
git commit -m "Ajoute les règles Firestore des coches et leurs tests"
```

---

### Tâche 3 : accès à Firebase partagé et accès aux coches en base

**Fichiers :**
- Créer : `site/src/compte/app.ts`, `site/src/compte/coches-distant.ts`, `site/src/compte/CochesVide.ts`
- Modifier : `site/src/compte/firebase.ts`, `site/src/lib/compte.ts`, `site/astro.config.mjs`, `site/tsconfig.json`

**Interfaces :**
- Consomme : type `Distant` et `nettoyerIds` de `site/src/lib/coches.ts` (tâche 1) ; règles et émulateur de la tâche 2.
- Produit :

```ts
// site/src/lib/compte.ts
export { CLE_MARQUEUR, CLE_FAIT_COMPTE } from './coches'; // une seule définition, dans coches.ts (CLE_MARQUEUR n'est plus défini ici)

// site/src/compte/app.ts
export const app: FirebaseApp;
export const auth: Auth;
export const EMULATEUR: boolean;
/** Tient le marqueur local à jour ; déconnecté, efface aussi la copie des coches du compte. */
export function marquer(connecte: boolean): void;

// site/src/compte/coches-distant.ts  et  site/src/compte/CochesVide.ts (qui exporte `distant = null`)
export const distant: (Distant & { supprimer(): Promise<void> }) | null;
```

- Alias `@compte/coches` : vers `coches-distant.ts` quand le compte est activé, vers `CochesVide.ts` sinon (même mécanisme que `@compte/entete` dans `astro.config.mjs` ; déclarer le chemin dans `tsconfig.json`).

Comportement :

- `app.ts` reprend de `firebase.ts`, sans rien changer, l'initialisation de l'application (`automaticDataCollectionEnabled: false`), `initializeAuth` avec `browserLocalPersistence`, le branchement de l'émulateur d'authentification, `languageCode = 'fr'` et `marquer`. Il n'importe pas `browserPopupRedirectResolver`. `firebase.ts` importe `app`, `auth`, `EMULATEUR`, `marquer` depuis `app.ts` et garde ses exports actuels.
- `marquer(false)` retire aussi `CLE_FAIT_COMPTE`.
- `coches-distant.ts` : `getFirestore(app)` de `firebase/firestore/lite` ; en émulateur (`import.meta.env.PUBLIC_FIREBASE_EMULATEUR === '1'`, écrit en toutes lettres comme dans `firebase.ts`), `connectFirestoreEmulator(db, '127.0.0.1', 8080)`.
  - `lire()` : attend `auth.authStateReady()` ; sans utilisateur, appelle `marquer(false)` et rend `null` ; sinon lit `coches/{uid}` et rend `{ uid, ids: nettoyerIds(données?.ids) }` (document absent : liste vide).
  - `ajouter(ids)` : `setDoc(ref, { ids: arrayUnion(...ids), maj: serverTimestamp() }, { merge: true })`. Liste vide : ne fait rien.
  - `retirer(id)` : même forme avec `arrayRemove(id)`.
  - `supprimer()` : `deleteDoc(ref)`.
  - Sans utilisateur, `ajouter`, `retirer` et `supprimer` lèvent l'erreur de code `ff14g/non-connecte` déjà employée par `firebase.ts`.
- `firebase.ts`, `supprimer()` : lit les coches (`distant.lire()`), supprime le document, puis `deleteUser`. Si `deleteUser` échoue, récrit le document avec la liste lue (`ajouter`), puis relance l'erreur d'origine (dont `auth/requires-recent-login`, que la page gère déjà).

- [ ] **Étape 1 : constater l'état de départ.**

Lancer : `task build && test -e site/dist/compte && du -sh site/dist/_astro`
Attendu : la construction réussit (elle emploie `site/.env`, donc avec compte) et la page Compte existe. Noter la taille de `_astro` pour la tâche 7.

- [ ] **Étape 2 : écrire `app.ts`, `coches-distant.ts`, `CochesVide.ts`, l'alias, et adapter `firebase.ts` et `compte.ts`** selon l'interface et le comportement ci-dessus.

- [ ] **Étape 3 : vérifier la construction sans compte.**

Lancer :
```bash
cd site && PUBLIC_FIREBASE_API_KEY= PUBLIC_FIREBASE_AUTH_DOMAIN= PUBLIC_FIREBASE_PROJECT_ID= PUBLIC_FIREBASE_APP_ID= npm run build && cd .. && ! grep -rIlE 'firebase|googleapis|identitytoolkit' site/dist && test ! -e site/dist/compte && echo "sans compte : propre"
```
Attendu : `sans compte : propre`. (Si `site/.env` l'emporte sur les variables vides, le renommer le temps de la commande et le remettre.)

- [ ] **Étape 4 : vérifier la construction avec compte.**

Lancer : `task build && test -e site/dist/compte && node --test "site/tests/*.test.ts"`
Attendu : la construction réussit, la page Compte existe, les 15 tests passent. Rien n'importe encore `@compte/coches` : `grep -rIl 'firestore' site/dist` peut ne rien trouver, sauf dans le code de la page Compte (suppression).

- [ ] **Étape 5 : vérifier que la page Compte marche toujours**, avec les émulateurs : `task compte:emulateurs`, ouvrir `http://127.0.0.1:5000/compte/`, se connecter par lien (le lien s'affiche dans le terminal des émulateurs), vérifier la vue « Vous êtes connecté », se déconnecter. Écrire dans le rapport ce qui a été vu. Si l'on ne dispose pas d'un navigateur, le dire dans le rapport : le pilote fera ce contrôle.

- [ ] **Étape 6 : commit**

```bash
git add site/src/compte site/src/lib/compte.ts site/astro.config.mjs site/tsconfig.json
git commit -m "Partage l'accès à Firebase et ajoute l'accès aux coches en base"
```

---

### Tâche 4 : brancher les coches du compte sur les pages

**Fichiers :**
- Modifier : `site/src/lib/profil.ts`, `site/src/layouts/Base.astro`, `site/src/styles/global.css`

**Interfaces :**
- Consomme : `creerCoches`, `CLE_*`, type `Coches` (tâche 1) ; `distant` par `import('@compte/coches')` (tâche 3) ; `COMPTE_ACTIF` de `site/src/lib/compte.ts` ; `u()` de `site/src/lib/site.ts`.
- Produit, dans `site/src/lib/profil.ts` (les exports actuels `lireFaits`, `estFait`, `marquerFait`, `EVT_FAIT` gardent leur signature) :

```ts
export const EVT_MESSAGE = 'ff14g:message'; // CustomEvent<string>
export const coches: Coches;                // l'instance du site
```

Comportement :

- `profil.ts` crée une seule instance : `stockage: localStorage`, `charger: COMPTE_ACTIF ? () => import('@compte/coches').then((m) => m.distant) : null`, `changement` émet `EVT_FAIT` (détail `null`), `message` émet `EVT_MESSAGE`. `lireFaits`, `estFait`, `marquerFait` délèguent. La variable `faits` et l'écriture directe de `ff14g:fait` disparaissent de `profil.ts`.
- L'écouteur `storage` de `profil.ts` appelle `coches.relire(e.key)` pour `CLE_FAIT`, `CLE_FAIT_COMPTE`, `CLE_MARQUEUR` et `null`. Un écouteur de l'événement `ff14g:compte` (connexion ou déconnexion dans la page) appelle `coches.relire(CLE_MARQUEUR)`.
- `Base.astro` : après le premier `appliquerFaits()`, si la page contient `[data-fait], [data-fait-cible], [data-fait-id]`, appeler `coches.synchroniser()`. Écouter `EVT_MESSAGE` et passer le texte à `annoncer`.
- Ligne « compte vide », rendue dans `Base.astro` seulement si `COMPTE_ACTIF`, au début de `<main>`, cachée par défaut :

```html
<p class="reprise-coches" data-reprise-coches hidden>
  <span data-reprise-texte></span>
  <a href={u('compte/')}>Les ajouter à votre compte</a>
</p>
```

  Elle est montrée quand, à la fois : `coches.source() === 'compte'`, `coches.synchronise()`, `coches.faits().size === 0`, `coches.aReprendre().length > 0`, et la page contient au moins un `input[data-fait]`. Texte : « Ce navigateur contient 17 cases cochées sans compte. » ; au singulier, « Ce navigateur contient 1 case cochée sans compte. ». Réévaluée à chaque `EVT_FAIT`. Style discret, dans les couleurs existantes de `global.css` (pas de nouvelle couleur).

- [ ] **Étape 1 : écrire le test qui échoue** (le seul que `node --test` peut porter ici) dans `site/tests/coches.test.ts` :

| Nom | Vérifie |
|---|---|
| `compte vide : les coches locales restent à reprendre après la lecture` | local `['a']`, `lire` rend `{uid:'u', ids:[]}` → `synchronise()` vrai, `faits().size === 0`, `aReprendre()` vaut `['a']` |

Lancer : `node --test "site/tests/*.test.ts"` — s'il passe déjà, la tâche 1 couvrait le cas : le garder et continuer.

- [ ] **Étape 2 : modifier `profil.ts`, `Base.astro`, `global.css`** selon le comportement ci-dessus.

- [ ] **Étape 3 : vérifier les constructions.**

Lancer : la commande « sans compte » de la tâche 3, étape 3.
Attendu : `sans compte : propre`.

Lancer : `BASE_PATH=/sous-dossier/ task build && grep -o 'href="[^"]*compte/"' site/dist/parcours/index.html | sort -u`
Attendu : tous les liens commencent par `/sous-dossier/compte/`. Puis `task build` pour revenir à la racine.

- [ ] **Étape 4 : vérifier dans le navigateur**, avec `task compte:emulateurs` (interface des émulateurs : `http://127.0.0.1:4000/`). Si l'on ne dispose pas d'un navigateur, le dire dans le rapport : le pilote fera ces contrôles.
  1. Sans compte : cocher deux cases du parcours, recharger : elles restent. Onglet réseau : aucune requête hors de `127.0.0.1:5000`.
  2. Se connecter sur `/compte/`, revenir au parcours : les cases sont vides et la ligne « Ce navigateur contient 2 cases cochées sans compte. » s'affiche.
  3. Cocher une case : le document `coches/<uid>` apparaît dans l'émulateur avec cet identifiant ; la ligne disparaît. Recharger : la case est cochée.
  4. Dans une fenêtre privée, se connecter au même compte : la case est cochée.
  5. Arrêter les émulateurs, cocher une case : elle se décoche et le message « La coche n'a pas pu être enregistrée. Vérifiez votre connexion. » s'affiche.
  6. Relancer, se déconnecter sur `/compte/`, revenir au parcours : les deux cases locales de l'étape 1 sont cochées, celle du compte ne l'est pas.
  7. Une page de guide (`/notes/…`), connecté : aucune requête vers `127.0.0.1:8080` ni `:9099`.

- [ ] **Étape 5 : commit**

```bash
git add site/src/lib/profil.ts site/src/layouts/Base.astro site/src/styles/global.css site/tests/coches.test.ts
git commit -m "Synchronise les coches avec le compte sur les pages"
```

---

### Tâche 5 : page Compte — vos coches, reprise, suppression

**Fichiers :**
- Modifier : `site/src/compte/pages/compte.astro`

**Interfaces :**
- Consomme : `coches` et `EVT_FAIT` de `site/src/lib/profil.ts` (tâche 4) ; `supprimer()` de `firebase.ts` (tâche 3).
- Produit : rien pour les tâches suivantes.

Comportement :

- Vue « connecté », entre la fiche et le bloc de suppression, un bloc :

```
Vos coches
Votre compte garde 42 cases cochées.
Ce navigateur en contient 17 autres, cochées sans compte.
[ Les ajouter à mon compte ]
```

  - Première ligne toujours présente une fois la base lue (« Votre compte ne garde encore aucune case cochée. » à zéro, « 1 case cochée » au singulier). Avant la lecture : « Lecture de vos coches… ».
  - Deuxième ligne et bouton seulement si `coches.aReprendre().length > 0` (singulier : « Ce navigateur en contient 1 autre, cochée sans compte. »).
  - Le bouton appelle `coches.reprendre()`, désactivé pendant l'appel ; en cas d'échec, le message d'erreur de la page (`signaler`) reçoit `MSG_ECRITURE`.
  - Le bloc se redessine à chaque `EVT_FAIT`. La page appelle `coches.synchroniser()` quand la vue « connecté » s'affiche.
- Trois textes changent :
  - vue déconnectée, la puce « Il ne garde pas votre profil » devient une puce `data-oui` : « **Il garde vos cases cochées**, pour les retrouver sur un autre appareil. Votre niveau et votre chapitre restent dans ce navigateur. » ;
  - vue connectée, la note devient : « Vos cases cochées sont gardées avec votre compte. Votre profil (niveau, chapitre) reste dans ce navigateur. » ;
  - bloc de suppression : « La suppression est définitive. Vos cases cochées en ligne sont effacées tout de suite. Firebase retire votre adresse e-mail et votre identifiant de ses systèmes, sauvegardes comprises, sous 180 jours au plus. Votre profil et les cases cochées sans compte, gardés dans ce navigateur, ne sont pas touchés. »
  - sous la liste de la vue déconnectée, « Seule votre adresse e-mail est demandée. » reste vrai et ne change pas.

- [ ] **Étape 1 : modifier `compte.astro`** selon le comportement ci-dessus.

- [ ] **Étape 2 : vérifier la construction.**

Lancer : `task build && node --test "site/tests/*.test.ts"`
Attendu : construction réussie, tests réussis.

- [ ] **Étape 3 : vérifier dans le navigateur**, avec `task compte:emulateurs` (sans navigateur : le dire, le pilote le fera).
  1. Sans compte, cocher trois cases. Se connecter : le bloc affiche « Votre compte ne garde encore aucune case cochée. », « Ce navigateur en contient 3 autres… » et le bouton.
  2. Cliquer le bouton : le compte passe à 3, la deuxième ligne et le bouton disparaissent ; le document de l'émulateur contient les trois identifiants.
  3. Supprimer le compte : le document `coches/<uid>` disparaît de l'émulateur, la vue « Votre compte est supprimé » s'affiche, le parcours réaffiche les trois cases locales.
  4. Lecteur d'écran ou arbre d'accessibilité : le bloc a un titre, le bouton un nom.

- [ ] **Étape 4 : commit**

```bash
git add site/src/compte/pages/compte.astro
git commit -m "Affiche les coches du compte et propose de reprendre celles du navigateur"
```

---

### Tâche 6 : textes, règles du dépôt et page Confidentialité

**Fichiers :**
- Modifier : `site/src/compte/pages/confidentialite.astro`, `site/src/compte/CompteEntete.astro`, `site/src/compte/firebase.ts` (commentaire d'en-tête), `CLAUDE.md`, `site/README.md`

**Interfaces :**
- Consomme : le comportement des tâches 3 à 5.
- Produit : rien.

- [ ] **Étape 1 : lire la source.** Ouvrir la page « Firebase : confidentialité et sécurité » (`https://firebase.google.com/support/privacy`) et relever ce qu'elle dit de Cloud Firestore : rôle de Google, lieu de traitement, durée de conservation après suppression. Noter les phrases relevées dans le rapport. Ce que la page ne dit pas n'est pas écrit sur le site.

- [ ] **Étape 2 : récrire les passages de `confidentialite.astro`** qui deviennent faux, et mettre `LU_LE` à la date de lecture :
  - ce que le compte contient : l'adresse e-mail **et la liste des cases cochées** ; le profil reste dans le navigateur ;
  - quand Firebase est contacté : sur la page Compte, et, pour un joueur connecté seulement, sur les pages qui se servent des coches (accueil, parcours, vol, jobs), à l'arrivée et à chaque coche ; un visiteur sans compte ne contacte jamais Firebase ;
  - qui héberge : Cloud Firestore, base située à Paris (`europe-west9`) — **n'écrire le lieu que si le propriétaire a confirmé avoir créé la base à cet endroit ; sinon laisser la phrase en attente et le signaler dans le rapport comme bloquant pour la mise en ligne** ;
  - combien de temps : les coches en ligne tant que le compte existe ; effacées à la suppression du compte ; ce que Firebase dit de ses sauvegardes, si la page le dit ;
  - ce qui reste dans le navigateur : ajouter la copie des coches du compte, effacée à la déconnexion et à la suppression ;
  - supprimer le compte : la suppression efface aussi les coches en ligne.
  - La phrase « Ces lignes ne sont pas un avis juridique. » reste.

- [ ] **Étape 3 : mettre à jour les règles écrites.**
  - `CLAUDE.md`, ligne « Le site est public » : remplacer la fin sur les appels réseau par : aucun appel réseau à l'exécution pour un visiteur non connecté ; pour un joueur connecté, Firebase (Authentication et Firestore) est contacté sur `/compte/` et sur les pages qui se servent des coches ; l'en-tête ne lit que le marqueur local. Ajouter `task test:site` et `task regles:test` à la liste des tâches.
  - `site/README.md` : première phrase et section « Aucun appel réseau hors de la page de compte » (titre et contenu) ; section « À faire dans la console Firebase » : créer la base Firestore à Paris en mode production, publier les règles par `task regles:deploy` avant de publier le site, ajouter Cloud Firestore API à la clé d'API si elle est restreinte ; émulateur Firestore (port 8080) dans « Essayer avec les émulateurs » ; `task test:site` et `task regles:test` ; l'ordre de mise en ligne (règles et base d'abord, site ensuite).
  - Commentaires de `firebase.ts` et de `CompteEntete.astro` qui affirment « hors de /compte/, aucune requête » : les aligner sur la nouvelle règle.

- [ ] **Étape 4 : vérifier.**

Lancer : `task build && grep -rn -i -E "ne les enregistre pas|Il ne garde pas votre profil|seulement sur la page ./compte/." site/src CLAUDE.md site/README.md`
Attendu : construction réussie ; `grep` ne trouve rien.

- [ ] **Étape 5 : commit**

```bash
git add site/src/compte CLAUDE.md site/README.md
git commit -m "Met à jour la page Confidentialité et les règles pour les coches du compte"
```

---

### Tâche 7 : contrôle d'ensemble

**Fichiers :** aucun, sauf correction.

- [ ] **Étape 1 : contrôle complet.**

Lancer : `task verify && task regles:test`
Attendu : tests Python, 16 tests JavaScript, `kb_check` sur `0 erreur(s)`, construction réussie ; 11 tests de règles réussis.

- [ ] **Étape 2 : site sans compte.**

Lancer : la commande « sans compte » de la tâche 3, étape 3, puis `sh tools/garde_publication.sh site/dist`.
Attendu : `sans compte : propre`, la garde accepte.

- [ ] **Étape 3 : poids ajouté.** Comparer la taille de `site/dist/_astro` avant (branche `main`) et après, et celle du fichier qui porte Firestore. Noter les deux chiffres dans le rapport.

- [ ] **Étape 4 : parcours complet dans le navigateur** (pilote), avec `task compte:emulateurs` : rejouer les sept contrôles de la tâche 4 et les quatre de la tâche 5 d'une traite, en 375 px de large pour le bloc « Vos coches » et la ligne « compte vide », console sans erreur.

- [ ] **Étape 5 : rechercher les restes.**

Lancer : `git diff main --stat && grep -rn -E 'TODO|FIXME|test\.skip|\.only\(' site/src site/tests site/tests-regles firestore.rules`
Attendu : `grep` ne trouve rien.

---

## Mise en ligne (propriétaire, après relecture de la branche)

Dans cet ordre, car la fusion dans `main` publie le site :

1. Console Firebase > Firestore Database : créer la base, mode production, Paris (`europe-west9`).
2. `task regles:deploy`.
3. Google Cloud > Identifiants : ajouter Cloud Firestore API à la clé d'API si elle est restreinte par API.
4. `task deploy:preview`, puis essayer sur l'adresse d'aperçu : se connecter, cocher, recharger, vérifier dans la console Firebase que le document existe.
5. Fusionner la branche.
