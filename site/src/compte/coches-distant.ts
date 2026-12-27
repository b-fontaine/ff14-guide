// Accès aux coches du joueur dans Cloud Firestore (document coches/{uid}, champs ids et maj).
// Remplacé par CochesVide.ts quand le site est construit sans compte (alias @compte/coches).

import { getFirestore, connectFirestoreEmulator, doc, getDoc, setDoc, deleteDoc, arrayUnion, arrayRemove, serverTimestamp } from 'firebase/firestore/lite';
import { app, auth, marquer } from './app';
import { nettoyerIds, type Distant } from '../lib/coches';

const db = getFirestore(app);
// Écrit en toutes lettres pour que la construction remplace la valeur et retire ce code hors émulateur.
if (import.meta.env.PUBLIC_FIREBASE_EMULATEUR === '1') {
  connectFirestoreEmulator(db, '127.0.0.1', 8080);
}

// Attend que Firebase ait relu la session : un clic juste après l'arrivée sur la page ne doit pas passer pour « non connecté ».
async function reference() {
  await auth.authStateReady();
  const u = auth.currentUser;
  if (!u) throw Object.assign(new Error('non connecté'), { code: 'ff14g/non-connecte' });
  return doc(db, 'coches', u.uid);
}

export const distant: Distant & { supprimer(): Promise<void> } = {
  async lire() {
    await auth.authStateReady();
    const u = auth.currentUser;
    if (!u) {
      marquer(false);
      return null;
    }
    const instantane = await getDoc(doc(db, 'coches', u.uid));
    return { uid: u.uid, ids: nettoyerIds(instantane.data()?.ids) };
  },
  async ajouter(ids) {
    if (ids.length === 0) return;
    const ref = await reference();
    await setDoc(ref, { ids: arrayUnion(...ids), maj: serverTimestamp() }, { merge: true });
  },
  async retirer(id) {
    await setDoc(await reference(), { ids: arrayRemove(id), maj: serverTimestamp() }, { merge: true });
  },
  async supprimer() {
    await deleteDoc(await reference());
  },
};
