// Historique des soirs, gardé dans le navigateur (localStorage). Pour un joueur connecté, il est aussi lu et écrit
// dans la base du compte (Cloud Firestore), par import dynamique de @compte/journal. Seconde instance du moteur des
// coches (coches.ts), tenue à jour comme celle de profil.ts.

import { COMPTE_ACTIF } from './compte';
import { CLE_MARQUEUR, creerCoches, stockageTardif } from './coches';
import { CLE_JOURNAL, CLE_JOURNAL_COMPTE, perimees } from './journal';
import { EVT_MESSAGE } from './profil';

export const EVT_JOURNAL = 'ff14g:journal';
export const MSG_LECTURE_JOURNAL =
  "Votre historique n'a pas pu être mis à jour. Vérifiez votre connexion, ou rechargez la page.";
export const MSG_ECRITURE_JOURNAL =
  "Votre historique n'a pas pu être enregistré. Vérifiez votre connexion, ou rechargez la page.";

export const journal = creerCoches({
  stockage: stockageTardif(() => localStorage),
  charger: COMPTE_ACTIF ? () => import('@compte/journal').then((m) => m.distant) : null,
  changement: () => window.dispatchEvent(new CustomEvent(EVT_JOURNAL, { detail: null })),
  message: (texte) => window.dispatchEvent(new CustomEvent(EVT_MESSAGE, { detail: texte })),
  cles: { locale: CLE_JOURNAL, compte: CLE_JOURNAL_COMPTE },
  messages: { lecture: MSG_LECTURE_JOURNAL, ecriture: MSG_ECRITURE_JOURNAL },
});

/** `id` : l'entrée complète, déjà construite (voir les constructeurs de journal.ts). */
export function noter(id: string, fait: boolean): void {
  void journal.marquer(id, fait);
}

/**
 * Retire de l'historique les entrées de plus de 400 jours (au plus `PURGE_MAX` à la fois). Connecté, rien tant que la
 * base n'a pas été lue (hors ligne, chaque écriture serait refusée).
 */
export async function purger(aujourdhui: string): Promise<void> {
  if (journal.source() === 'compte' && !journal.synchronise()) return;
  for (const id of perimees(journal.faits(), aujourdhui)) await journal.marquer(id, false);
}

// Un autre onglet a changé quelque chose : on relit.
window.addEventListener('storage', (e) => {
  if (e.key === null || e.key === CLE_JOURNAL || e.key === CLE_JOURNAL_COMPTE || e.key === CLE_MARQUEUR) {
    journal.relire(e.key);
  }
});
// Connexion ou déconnexion dans cette page.
window.addEventListener('ff14g:compte', () => journal.relire(CLE_MARQUEUR));
