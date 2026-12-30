// Accès à un document du joueur dans Cloud Firestore ({collection}/{uid}, champs ids et maj) : coches ou historique.
// Utilisé par coches-distant.ts et journal-distant.ts, eux-mêmes remplacés par des modules vides quand le site est
// construit sans compte (alias @compte/coches et @compte/journal).

import { getFirestore, connectFirestoreEmulator, doc, getDoc, setDoc, deleteDoc, arrayUnion, arrayRemove, serverTimestamp } from 'firebase/firestore/lite';
import { app, auth, marquer } from './app';
import { nettoyerIds, type Distant } from '../lib/coches';

const db = getFirestore(app);
// Écrit en toutes lettres pour que la construction remplace la valeur et retire ce code hors émulateur.
if (import.meta.env.PUBLIC_FIREBASE_EMULATEUR === '1') {
  connectFirestoreEmulator(db, '127.0.0.1', 8080);
}

export function creerDistant(collection: 'coches' | 'journal'): Distant & { supprimer(): Promise<void> } {
  // Attend que Firebase ait relu la session : un clic juste après l'arrivée sur la page ne doit pas passer pour « non connecté ».
  async function reference() {
    await auth.authStateReady();
    const u = auth.currentUser;
    if (!u) throw Object.assign(new Error('non connecté'), { code: 'ff14g/non-connecte' });
    return doc(db, collection, u.uid);
  }

  return {
    async lire() {
      await auth.authStateReady();
      const u = auth.currentUser;
      if (!u) {
        marquer(false);
        return null;
      }
      const instantane = await getDoc(doc(db, collection, u.uid));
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
}
