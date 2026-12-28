// Règles Firestore des coches, jouées contre l'émulateur : task regles:test.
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
    projectId: 'demo-ff14-guide',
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

// Un document d'alice déjà présent, posé en contournant les règles.
async function documentExistant() {
  await env.withSecurityRulesDisabled(async (contexte) => {
    await setDoc(doc(contexte.firestore(), 'coches/alice'), { ids: ['p:1'], maj: new Date(0) });
  });
}

describe('règles Firestore des coches', () => {
  it('un joueur crée et lit son document', async () => {
    const ref = doc(alice(), 'coches/alice');
    await assertSucceeds(setDoc(ref, { ids: ['p:1'], maj: serverTimestamp() }));
    await assertSucceeds(getDoc(ref));
  });

  it('un joueur ajoute et retire une coche', async () => {
    const ref = doc(alice(), 'coches/alice');
    await assertSucceeds(setDoc(ref, { ids: arrayUnion('p:1'), maj: serverTimestamp() }, { merge: true }));
    await assertSucceeds(setDoc(ref, { ids: arrayUnion('p:2'), maj: serverTimestamp() }, { merge: true }));
    await assertSucceeds(setDoc(ref, { ids: arrayRemove('p:1'), maj: serverTimestamp() }, { merge: true }));
  });

  it('un joueur supprime son document', async () => {
    await documentExistant();
    await assertSucceeds(deleteDoc(doc(alice(), 'coches/alice')));
  });

  it("un joueur ne lit pas le document d'un autre", async () => {
    await documentExistant();
    await assertFails(getDoc(doc(bob(), 'coches/alice')));
  });

  it("un joueur n'écrit pas le document d'un autre", async () => {
    await assertFails(setDoc(doc(bob(), 'coches/alice'), { ids: [], maj: serverTimestamp() }));
  });

  it("un visiteur non connecté ne lit ni n'écrit", async () => {
    await documentExistant();
    await assertFails(getDoc(doc(visiteur(), 'coches/alice')));
    await assertFails(setDoc(doc(visiteur(), 'coches/alice'), { ids: [], maj: serverTimestamp() }));
  });

  it('un champ en trop est refusé', async () => {
    await assertFails(setDoc(doc(alice(), 'coches/alice'), { ids: [], maj: serverTimestamp(), autre: 1 }));
  });

  it('ids doit être une liste', async () => {
    await assertFails(setDoc(doc(alice(), 'coches/alice'), { ids: 'p:1', maj: serverTimestamp() }));
  });

  it('plus de 5 000 identifiants est refusé', async () => {
    const ids = (n: number) => Array.from({ length: n }, (_, i) => `p:${i}`);
    const ref = doc(alice(), 'coches/alice');
    await assertFails(setDoc(ref, { ids: ids(5001), maj: serverTimestamp() }));
    await assertSucceeds(setDoc(ref, { ids: ids(5000), maj: serverTimestamp() }));
  });

  it('maj doit être la date du serveur', async () => {
    await assertFails(setDoc(doc(alice(), 'coches/alice'), { ids: [], maj: new Date(0) }));
  });

  it('le reste de la base est fermé', async () => {
    await assertFails(getDoc(doc(alice(), 'autre/x')));
  });
});
