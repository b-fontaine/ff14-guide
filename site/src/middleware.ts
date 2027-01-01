// Masque, dans toute page construite, les noms d'instance qui dévoilent l'histoire : aucune page n'a à s'en charger,
// et un nom cité demain par une note ou par le parcours l'est aussi. Sans nom marqué, la page sort telle quelle.
import { defineMiddleware } from 'astro:middleware';
import { MARQUES } from './lib/site';
import { marquesDeLaPage, masquerPage } from './lib/noms';

export const onRequest = defineMiddleware(async (contexte, next) => {
  const reponse = await next();
  if (!MARQUES.length || !reponse.headers.get('content-type')?.includes('text/html')) return reponse;
  const liste = marquesDeLaPage(MARQUES, `${contexte.url.pathname.replace(/\/$/, '')}/`);
  const html = masquerPage(await reponse.text(), liste, (nom) =>
    console.warn(`AVERT ${contexte.url.pathname} : « ${nom} » est coupé par une balise et reste lisible`));
  return new Response(html, { status: reponse.status, headers: reponse.headers });
});
