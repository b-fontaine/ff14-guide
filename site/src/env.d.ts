interface ImportMetaEnv {
  // Compte facultatif (Firebase Authentication) : voir README, section « Compte facultatif ».
  readonly PUBLIC_FIREBASE_API_KEY?: string;
  readonly PUBLIC_FIREBASE_AUTH_DOMAIN?: string;
  readonly PUBLIC_FIREBASE_PROJECT_ID?: string;
  readonly PUBLIC_FIREBASE_APP_ID?: string;
  readonly PUBLIC_FIREBASE_EMULATEUR?: string;
  readonly PUBLIC_EDITEUR_NOM?: string;
  readonly PUBLIC_EDITEUR_CONTACT?: string;
}

interface ImportMeta {
  readonly env: ImportMetaEnv;
}
