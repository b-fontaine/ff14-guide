// Initialisation de Firebase partagée par la page de compte (firebase.ts) et l'accès à la base (distant.ts : coches, historique).
// Chargé seulement par import dynamique : le site ne contacte Google que sur /compte/ et sur les pages qui se servent des coches.

import { initializeApp } from 'firebase/app';
import { initializeAuth, browserLocalPersistence, connectAuthEmulator } from 'firebase/auth';
import { CLE_MARQUEUR, CLE_FAIT_COMPTE } from '../lib/coches';
import { CLE_JOURNAL_COMPTE } from '../lib/journal';

const env = import.meta.env;
// Pas de collecte automatique de données par le SDK (option de firebase/app).
export const app = initializeApp(
  {
    apiKey: env.PUBLIC_FIREBASE_API_KEY,
    authDomain: env.PUBLIC_FIREBASE_AUTH_DOMAIN,
    projectId: env.PUBLIC_FIREBASE_PROJECT_ID,
    appId: env.PUBLIC_FIREBASE_APP_ID,
  },
  { automaticDataCollectionEnabled: false },
);

// Session gardée dans le stockage local du navigateur. Le module des fenêtres de connexion (Google)
// n'est passé qu'au moment d'un clic : rien n'est préchargé à l'ouverture de la page.
export const auth = initializeAuth(app, { persistence: browserLocalPersistence });
// Écrit en toutes lettres pour que la construction remplace la valeur et retire ce code hors émulateur.
if (import.meta.env.PUBLIC_FIREBASE_EMULATEUR === '1') {
  connectAuthEmulator(auth, 'http://127.0.0.1:9099', { disableWarnings: true });
}
auth.languageCode = 'fr';

export const EMULATEUR = import.meta.env.PUBLIC_FIREBASE_EMULATEUR === '1';

/** Tient le marqueur local à jour ; déconnecté, efface aussi les copies des coches et de l'historique du compte. */
export function marquer(connecte: boolean): void {
  try {
    if (connecte) localStorage.setItem(CLE_MARQUEUR, '1');
    else {
      localStorage.removeItem(CLE_MARQUEUR);
      localStorage.removeItem(CLE_FAIT_COMPTE);
      localStorage.removeItem(CLE_JOURNAL_COMPTE);
    }
  } catch {
    /* stockage indisponible */
  }
  document.documentElement.dataset.compte = connecte ? 'oui' : 'non';
  window.dispatchEvent(new CustomEvent('ff14g:compte', { detail: connecte }));
}
