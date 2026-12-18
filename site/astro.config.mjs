// @ts-check
import { defineConfig } from 'astro/config';

// Chemin de publication : « / » par défaut, ou un sous-chemin (ex. BASE_PATH=/ff14/ npm run build).
const base = process.env.BASE_PATH || '/';

export default defineConfig({
  site: process.env.SITE_URL || undefined,
  base,
  trailingSlash: 'always',
  output: 'static',
  build: { format: 'directory' },
  devToolbar: { enabled: false },
});
