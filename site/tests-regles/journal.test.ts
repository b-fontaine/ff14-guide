// Règles Firestore de l'historique des soirs (journal/{uid}), jouées contre l'émulateur : task regles:test.
import { after, afterEach, before, describe, it } from 'node:test';
import { readFileSync } from 'node:fs';
import {
  assertFails,
  assertSucceeds,
  initializeTestEnvironment,
  type RulesTestEnvironment,
} from '@firebase/rules-unit-testing';
import { arrayRemove, arrayUnion, deleteDoc, doc, getDoc, serverTimestamp, setDoc } from 'firebase/firestore';

let env: RulesTestEnvironment;

before(async () => {
  env = await initializeTestEnvironment({
    // Projet distinct de regles.test.ts : les fichiers tournent en parallèle, et clearFirestore vide tout le projet.
    projectId: 'demo-ff14-guide-journal',
    firestore: {
      host: '127.0.0.1',
      port: 8080,
      rules: readFileSync(new URL('../../firestore.rules', import.meta.url), 'utf8'),
    },
  });
});

afterEach(async () => {
  await env.clearFirestore();
});

after(async () => {
  await env.cleanup();
});

const alice = () => env.authenticatedContext('alice').firestore();
const bob = () => env.authenticatedContext('bob').firestore();
const visiteur = () => env.unauthenticatedContext().firestore();
const entrees = (n: number) => Array.from({ length: n }, (_, i) => `J2026-12-29|e${i}`);

// Un historique d'alice déjà présent, posé en contournant les règles.
async function documentExistant() {
  await env.withSecurityRulesDisabled(async (contexte) => {
    await setDoc(doc(contexte.firestore(), 'journal/alice'), { ids: ['J2026-12-29|@soir'], maj: new Date(0) });
  });
}

describe("règles Firestore de l'historique", () => {
  it('un joueur crée et lit son historique', async () => {
    const ref = doc(alice(), 'journal/alice');
    await assertSucceeds(setDoc(ref, { ids: ['J2026-12-29|@soir'], maj: serverTimestamp() }));
    await assertSucceeds(getDoc(ref));
  });

  it('un joueur ajoute et retire une entrée', async () => {
    const ref = doc(alice(), 'journal/alice');
    await assertSucceeds(setDoc(ref, { ids: arrayUnion('J2026-12-29|@soir'), maj: serverTimestamp() }, { merge: true }));
    await assertSucceeds(setDoc(ref, { ids: arrayUnion('J2026-12-29|mini-cactpot'), maj: serverTimestamp() }, { merge: true }));
    await assertSucceeds(setDoc(ref, { ids: arrayRemove('J2026-12-29|@soir'), maj: serverTimestamp() }, { merge: true }));
  });

  it('un joueur supprime son historique', async () => {
    await documentExistant();
    await assertSucceeds(deleteDoc(doc(alice(), 'journal/alice')));
  });

  it("un joueur ne lit pas l'historique d'un autre", async () => {
    await documentExistant();
    await assertFails(getDoc(doc(bob(), 'journal/alice')));
  });

  it("un joueur n'écrit ni ne supprime l'historique d'un autre", async () => {
    await assertFails(setDoc(doc(bob(), 'journal/alice'), { ids: [], maj: serverTimestamp() }));
    await documentExistant();
    await assertFails(setDoc(doc(bob(), 'journal/alice'), { ids: arrayUnion('x'), maj: serverTimestamp() }, { merge: true }));
    await assertFails(deleteDoc(doc(bob(), 'journal/alice')));
  });

  it("un visiteur non connecté ne lit ni n'écrit", async () => {
    await documentExistant();
    await assertFails(getDoc(doc(visiteur(), 'journal/alice')));
    await assertFails(setDoc(doc(visiteur(), 'journal/alice'), { ids: [], maj: serverTimestamp() }));
  });

  it('un champ en trop est refusé', async () => {
    await assertFails(setDoc(doc(alice(), 'journal/alice'), { ids: [], maj: serverTimestamp(), autre: 1 }));
  });

  it('ids doit être une liste', async () => {
    await assertFails(setDoc(doc(alice(), 'journal/alice'), { ids: 'J2026-12-29|@soir', maj: serverTimestamp() }));
  });

  it('plus de 8 000 entrées est refusé', async () => {
    const ref = doc(alice(), 'journal/alice');
    await assertFails(setDoc(ref, { ids: entrees(8001), maj: serverTimestamp() }));
    await assertSucceeds(setDoc(ref, { ids: entrees(8000), maj: serverTimestamp() }));
  });

  it('maj doit être la date du serveur', async () => {
    await assertFails(setDoc(doc(alice(), 'journal/alice'), { ids: [], maj: new Date(0) }));
  });

  it('coches/{uid} garde sa borne de 5 000', async () => {
    const ref = doc(alice(), 'coches/alice');
    await assertFails(setDoc(ref, { ids: entrees(5001), maj: serverTimestamp() }));
    await assertSucceeds(setDoc(ref, { ids: entrees(5000), maj: serverTimestamp() }));
  });
});
