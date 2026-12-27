// Compte facultatif : configuration lue à la construction (variables PUBLIC_*).
// La validation (configuration complète, responsable du site nommé) est faite dans astro.config.mjs.

const env = import.meta.env;

export const COMPTE_ACTIF = Boolean(
  env.PUBLIC_FIREBASE_API_KEY && env.PUBLIC_FIREBASE_AUTH_DOMAIN && env.PUBLIC_FIREBASE_PROJECT_ID && env.PUBLIC_FIREBASE_APP_ID,
);

/** Responsable du site et adresse de contact (obligatoires quand le compte est activé). */
export const EDITEUR = {
  nom: (env.PUBLIC_EDITEUR_NOM ?? '').trim(),
  contact: (env.PUBLIC_EDITEUR_CONTACT ?? '').trim(),
};

/** Lien utilisable pour le contact : adresse e-mail (mailto:) ou adresse web. */
export function lienContact(contact: string): string {
  if (/^https?:\/\//i.test(contact) || /^mailto:/i.test(contact)) return contact;
  return contact.includes('@') ? `mailto:${contact}` : contact;
}

/** Texte affiché pour le contact, sans le préfixe mailto:. */
export function texteContact(contact: string): string {
  return contact.replace(/^mailto:/i, '');
}

/** Clés du stockage local liées au compte (communes à l'en-tête et à la page de compte). */
export { CLE_MARQUEUR, CLE_FAIT_COMPTE } from './coches';
export const CLE_EMAIL_LIEN = 'ff14g:compte-email';
/** Action demandée sur cet appareil au retour d'un lien (« supprimer »). */
export const CLE_SUITE_LIEN = 'ff14g:compte-suite';
