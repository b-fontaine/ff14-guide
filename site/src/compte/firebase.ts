// Compte facultatif : tout ce qui parle à Firebase Authentication.
// Ce module n'est chargé que par import dynamique, depuis la page /compte/ : ailleurs, le site ne fait
// aucune requête vers Google, même pour un joueur connecté (l'en-tête ne lit que le marqueur local).

import { initializeApp } from 'firebase/app';
import {
  initializeAuth,
  browserLocalPersistence,
  browserPopupRedirectResolver,
  connectAuthEmulator,
  onAuthStateChanged,
  sendSignInLinkToEmail,
  isSignInWithEmailLink,
  signInWithEmailLink,
  signInWithPopup,
  reauthenticateWithPopup,
  GoogleAuthProvider,
  deleteUser,
  signOut,
  type User,
} from 'firebase/auth';
import { CLE_MARQUEUR, CLE_EMAIL_LIEN, CLE_SUITE_LIEN } from '../lib/compte';

const env = import.meta.env;
// Pas de collecte automatique de données par le SDK (option de firebase/app).
const app = initializeApp(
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
const auth = initializeAuth(app, { persistence: browserLocalPersistence });
// Écrit en toutes lettres pour que la construction remplace la valeur et retire ce code hors émulateur.
if (import.meta.env.PUBLIC_FIREBASE_EMULATEUR === '1') {
  connectAuthEmulator(auth, 'http://127.0.0.1:9099', { disableWarnings: true });
}
auth.languageCode = 'fr';

export const EMULATEUR = import.meta.env.PUBLIC_FIREBASE_EMULATEUR === '1';

export type Moyen = 'google' | 'lien';
export type Compte = { email: string; moyens: Moyen[]; cree: string | null; derniere: string | null };

function lire(u: User): Compte {
  const moyens = new Set<Moyen>();
  for (const p of u.providerData) {
    if (p.providerId === 'google.com') moyens.add('google');
    else if (p.providerId === 'password') moyens.add('lien');
  }
  return { email: u.email ?? '', moyens: [...moyens], cree: u.metadata.creationTime ?? null, derniere: u.metadata.lastSignInTime ?? null };
}

function stocker(cle: string, valeur: string | null) {
  try {
    if (valeur === null) localStorage.removeItem(cle);
    else localStorage.setItem(cle, valeur);
  } catch {
    /* stockage indisponible */
  }
}

function marquer(connecte: boolean) {
  stocker(CLE_MARQUEUR, connecte ? '1' : null);
  document.documentElement.dataset.compte = connecte ? 'oui' : 'non';
  window.dispatchEvent(new CustomEvent('ff14g:compte', { detail: connecte }));
}

/** Suit l'état de connexion ; garde le marqueur local (lu par l'en-tête) à jour. */
export function suivre(rappel: (c: Compte | null) => void): () => void {
  return onAuthStateChanged(auth, (u) => {
    marquer(!!u);
    rappel(u ? lire(u) : null);
  });
}

export function compteActuel(): Compte | null {
  return auth.currentUser ? lire(auth.currentUser) : null;
}

// --- Lien par e-mail --------------------------------------------------------------

function adresseRetour(suite?: string): string {
  const u = new URL(window.location.href);
  u.search = '';
  u.hash = '';
  if (suite) u.searchParams.set('suite', suite);
  return u.href;
}

/**
 * Envoie un lien de connexion. `suite` : ce que la page fera au retour (« supprimer »).
 * L'adresse et la suite sont mémorisées sur CET appareil : au retour, la suite n'est suivie que si elle y a été demandée.
 */
export async function envoyerLien(email: string, suite?: string): Promise<void> {
  await sendSignInLinkToEmail(auth, email, { url: adresseRetour(suite), handleCodeInApp: true });
  stocker(CLE_EMAIL_LIEN, email);
  stocker(CLE_SUITE_LIEN, suite ?? null);
}

/** `lien` (adresse de la page à l'arrivée) est-il un lien de connexion ? */
export function estLienConnexion(lien: string): boolean {
  return isSignInWithEmailLink(auth, lien);
}

/** Adresse saisie sur cet appareil avant l'envoi du lien, s'il y en a une. */
export function emailMemorise(): string | null {
  try {
    return localStorage.getItem(CLE_EMAIL_LIEN);
  } catch {
    return null;
  }
}

/** Termine la connexion avec le lien capturé à l'arrivée sur la page. */
export async function terminerLien(email: string, lien: string): Promise<void> {
  await signInWithEmailLink(auth, email, lien);
  oublierMemo();
}

/** Efface l'adresse et la suite mémorisées pour un lien. */
export function oublierMemo(): void {
  stocker(CLE_EMAIL_LIEN, null);
  stocker(CLE_SUITE_LIEN, null);
}

// --- Google -----------------------------------------------------------------------

function fournisseurGoogle(): GoogleAuthProvider {
  const p = new GoogleAuthProvider();
  p.setCustomParameters({ prompt: 'select_account' });
  return p;
}

export async function connexionGoogle(): Promise<void> {
  await signInWithPopup(auth, fournisseurGoogle(), browserPopupRedirectResolver);
}

// --- Fin de session et suppression ------------------------------------------------

export async function deconnexion(): Promise<void> {
  await signOut(auth);
  oublierMemo();
  marquer(false);
}

/** Supprime le compte. Peut échouer avec auth/requires-recent-login : voir reconnecterGoogle. */
export async function supprimer(): Promise<void> {
  const u = auth.currentUser;
  if (!u) throw Object.assign(new Error('non connecté'), { code: 'ff14g/non-connecte' });
  await deleteUser(u);
  oublierMemo();
  marquer(false);
}

/** Reconnexion récente par Google, demandée par Firebase avant une suppression. */
export async function reconnecterGoogle(): Promise<void> {
  const u = auth.currentUser;
  if (!u) throw Object.assign(new Error('non connecté'), { code: 'ff14g/non-connecte' });
  await reauthenticateWithPopup(u, fournisseurGoogle(), browserPopupRedirectResolver);
}

// --- Messages d'erreur ----------------------------------------------------------------

const MESSAGES: Record<string, string> = {
  'auth/invalid-email': "Cette adresse e-mail n'est pas valide. Vérifiez-la, puis réessayez.",
  'auth/missing-email': 'Indiquez votre adresse e-mail.',
  'auth/network-request-failed': 'La connexion à Internet a échoué. Vérifiez votre réseau, puis réessayez.',
  'auth/too-many-requests': 'Trop de tentatives en peu de temps. Attendez quelques minutes, puis réessayez.',
  'auth/quota-exceeded': "Le site a envoyé trop de liens aujourd'hui. Réessayez demain, ou utilisez Google.",
  'auth/expired-action-code': 'Ce lien a expiré. Demandez-en un nouveau ci-dessous.',
  'auth/invalid-action-code': 'Ce lien ne fonctionne plus : il a déjà servi ou il est trop ancien. Demandez-en un nouveau ci-dessous.',
  'auth/popup-blocked':
    "Votre navigateur a bloqué la fenêtre de connexion Google. Autorisez les fenêtres pour ce site, ou recevez plutôt un lien par e-mail.",
  'auth/popup-closed-by-user': 'La fenêtre Google a été fermée avant la fin. Recommencez quand vous voulez.',
  'auth/cancelled-popup-request': 'Une autre fenêtre de connexion était déjà ouverte. Terminez-la, ou recommencez.',
  'auth/user-cancelled': 'Connexion annulée. Recommencez quand vous voulez.',
  'auth/user-disabled': "Ce compte a été désactivé. Écrivez au responsable du site (voir la page Confidentialité).",
  'auth/user-not-found': "Ce compte n'existe plus. Vous pouvez en créer un nouveau.",
  'auth/user-mismatch': "Ce compte Google n'est pas celui qui est connecté. Choisissez la même adresse e-mail.",
  'auth/user-token-expired': 'Votre session a expiré. Reconnectez-vous.',
  'auth/account-exists-with-different-credential':
    'Un compte existe déjà avec cette adresse, par un autre moyen de connexion. Utilisez le lien par e-mail.',
  'auth/operation-not-allowed': "Ce moyen de connexion n'est pas activé sur le site. Essayez l'autre moyen.",
  'auth/unauthorized-domain': "La connexion n'est pas autorisée depuis cette adresse du site. Écrivez au responsable du site.",
  'auth/unauthorized-continue-uri': "La connexion n'est pas autorisée depuis cette adresse du site. Écrivez au responsable du site.",
  'auth/invalid-continue-uri': "La connexion n'est pas autorisée depuis cette adresse du site. Écrivez au responsable du site.",
  'auth/web-storage-unsupported':
    "Votre navigateur bloque le stockage local, nécessaire pour rester connecté. Autorisez-le pour ce site, ou quittez la navigation privée.",
  'ff14g/non-connecte': "Vous n'êtes plus connecté. Rechargez la page.",
};

export function codeErreur(e: unknown): string {
  return typeof e === 'object' && e && 'code' in e ? String((e as { code: unknown }).code) : '';
}

export function messageErreur(e: unknown): string {
  return MESSAGES[codeErreur(e)] ?? "Une erreur inattendue s'est produite. Réessayez dans un moment ; si cela continue, écrivez au responsable du site.";
}
