// Compte facultatif : connexion, déconnexion et suppression du compte (Firebase Authentication).
// Ce module n'est chargé que par import dynamique, depuis la page /compte/. Les pages de coches ne chargent que
// app.ts et l'accès à la base (coches-distant.ts, journal-distant.ts) ; l'en-tête ne lit que le marqueur local.

import {
  browserPopupRedirectResolver,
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
import { CLE_EMAIL_LIEN, CLE_SUITE_LIEN } from '../lib/compte';
import { app, auth, EMULATEUR, marquer } from './app';
import { distant as coches } from './coches-distant';
import { distant as journal } from './journal-distant';
import { estConnexionRecente, supprimerCompteEtCoches } from '../lib/suppression';

export { EMULATEUR };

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

// Firebase exige une connexion de moins de 5 minutes pour supprimer un compte ; 4 minutes laissent une marge.
const CONNEXION_RECENTE_MS = 4 * 60 * 1000;

/** Supprime le compte, ses coches et son historique. Peut échouer avec auth/requires-recent-login : voir reconnecterGoogle. */
export async function supprimer(): Promise<void> {
  const u = auth.currentUser;
  if (!u) throw Object.assign(new Error('non connecté'), { code: 'ff14g/non-connecte' });
  await supprimerCompteEtCoches({
    distants: [coches, journal],
    // Jeton rafraîchi : issuedAtTime est l'heure du serveur au moment présent.
    connexionRecente: async () => {
      const r = await u.getIdTokenResult(true);
      return estConnexionRecente(r.authTime, r.issuedAtTime, CONNEXION_RECENTE_MS);
    },
    supprimerCompte: () => deleteUser(u),
  });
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
