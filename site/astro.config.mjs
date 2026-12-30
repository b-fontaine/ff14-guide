// @ts-check
import { defineConfig } from 'astro/config';
import { loadEnv } from 'vite';
import { fileURLToPath } from 'node:url';
import { writeFileSync } from 'node:fs';

// Chemin de publication : « / » par défaut, ou un sous-chemin (ex. BASE_PATH=/ff14/ npm run build).
const base = process.env.BASE_PATH || '/';
const racine = fileURLToPath(new URL('.', import.meta.url));

/**
 * Compte facultatif (Firebase Authentication).
 * Les pages /compte/ et /confidentialite/ n'existent que si la configuration Firebase est fournie
 * (variables PUBLIC_FIREBASE_*, dans site/.env ou l'environnement). Sans elle, le site reste sans compte.
 * @returns {import('astro').AstroIntegration}
 */
function compteFacultatif() {
  let emulateur = false;
  return {
    name: 'compte-facultatif',
    hooks: {
      'astro:config:setup': ({ command, injectRoute, updateConfig, logger }) => {
        const env = loadEnv(command === 'dev' ? 'development' : 'production', racine, 'PUBLIC_');
        const firebase = ['PUBLIC_FIREBASE_API_KEY', 'PUBLIC_FIREBASE_AUTH_DOMAIN', 'PUBLIC_FIREBASE_PROJECT_ID', 'PUBLIC_FIREBASE_APP_ID'];
        const presentes = firebase.filter((n) => env[n]?.trim());
        // L'accès au compte (en-tête, coches, historique) passe par des alias : sans compte, ils pointent vers des modules
        // vides, et aucun script du compte n'est compilé dans le site.
        const alias = (/** @type {string} */ entete, /** @type {string} */ coches, /** @type {string} */ journal) =>
          updateConfig({
            vite: {
              resolve: {
                alias: {
                  '@compte/entete': fileURLToPath(new URL(entete, import.meta.url)),
                  '@compte/coches': fileURLToPath(new URL(coches, import.meta.url)),
                  '@compte/journal': fileURLToPath(new URL(journal, import.meta.url)),
                },
              },
            },
          });
        if (presentes.length === 0) {
          alias('./src/compte/Vide.astro', './src/compte/CochesVide.ts', './src/compte/JournalVide.ts');
          return;
        }
        const echec = (/** @type {string} */ m) => {
          throw new Error(`Compte facultatif : ${m} Voir site/README.md, section « Compte facultatif ».`);
        };
        if (presentes.length < firebase.length) {
          echec(`configuration Firebase incomplète, il manque ${firebase.filter((n) => !presentes.includes(n)).join(', ')}.`);
        }
        const editeur = ['PUBLIC_EDITEUR_NOM', 'PUBLIC_EDITEUR_CONTACT'].filter((n) => !env[n]?.trim());
        if (editeur.length) {
          echec(
            `la configuration Firebase est fournie, mais pas ${editeur.join(' ni ')}. ` +
              'La page de confidentialité doit nommer le responsable du site et donner une adresse de contact.',
          );
        }
        if (env.PUBLIC_FIREBASE_EMULATEUR === '1' && !env.PUBLIC_FIREBASE_PROJECT_ID.startsWith('demo-')) {
          echec("l'émulateur ne s'utilise qu'avec un identifiant de projet commençant par « demo- ».");
        }
        emulateur = env.PUBLIC_FIREBASE_EMULATEUR === '1';
        alias('./src/compte/CompteEntete.astro', './src/compte/coches-distant.ts', './src/compte/journal-distant.ts');
        injectRoute({ pattern: '/compte', entrypoint: new URL('./src/compte/pages/compte.astro', import.meta.url) });
        injectRoute({ pattern: '/confidentialite', entrypoint: new URL('./src/compte/pages/confidentialite.astro', import.meta.url) });
        logger.info(`compte facultatif activé (projet ${env.PUBLIC_FIREBASE_PROJECT_ID}${env.PUBLIC_FIREBASE_EMULATEUR === '1' ? ', émulateur' : ''})`);
      },
      // Construction pour l'émulateur : un témoin dans dist/ que le predeploy de firebase.json refuse de publier.
      'astro:build:done': ({ dir }) => {
        if (emulateur) writeFileSync(new URL('.emulateur', dir), "Construction pour l'émulateur Firebase : ne pas publier.\n");
      },
    },
  };
}

export default defineConfig({
  site: process.env.SITE_URL || undefined,
  base,
  trailingSlash: 'always',
  output: 'static',
  build: { format: 'directory' },
  devToolbar: { enabled: false },
  integrations: [compteFacultatif()],
});
