// Suppression du compte et de ses documents en base (coches, historique) : séquence pure, sans Firebase
// (testée dans tests/suppression.test.ts).

import type { Distant } from './coches';

export type Etapes = {
  /** Accès à chaque document du compte en base (lire, ajouter) et suppression du document. */
  distants: Array<Pick<Distant, 'lire' | 'ajouter'> & { supprimer(): Promise<void> }>;
  /** Vrai si la connexion est assez récente pour que Firebase accepte la suppression du compte. */
  connexionRecente: () => Promise<boolean>;
  /** Supprime le compte lui-même. */
  supprimerCompte: () => Promise<void>;
};

/**
 * Vrai si la connexion (`authTime`) date de moins de `seuilMs` au moment où le jeton a été émis (`issuedAtTime`).
 * Les deux dates viennent du serveur : l'horloge de l'appareil n'entre pas en compte. Une date absente ou illisible
 * rend vrai : `deleteUser` tranche alors, et les coches sont remises s'il refuse.
 */
export function estConnexionRecente(authTime: string | undefined, issuedAtTime: string | undefined, seuilMs: number): boolean {
  const connexion = Date.parse(authTime ?? '');
  const emission = Date.parse(issuedAtTime ?? '');
  if (Number.isNaN(connexion) || Number.isNaN(emission)) return true;
  return emission - connexion < seuilMs;
}

/** Erreur de code `auth/requires-recent-login`, levée avant de toucher aux coches. */
export function erreurReconnexion(): Error & { code: string } {
  return Object.assign(new Error('connexion trop ancienne'), { code: 'auth/requires-recent-login' });
}

/**
 * Lit tous les documents, les efface un à un, puis supprime le compte. Si un document ne peut pas être effacé,
 * ceux déjà effacés sont remis et le compte reste ; si le compte ne peut pas être supprimé, tous sont remis.
 * Les remises se font au mieux : l'erreur d'origine est toujours relancée.
 */
export async function supprimerCompteEtCoches(e: Etapes): Promise<void> {
  if (!(await e.connexionRecente())) throw erreurReconnexion();
  const lus: string[][] = [];
  for (const d of e.distants) {
    const r = await d.lire();
    if (!r) throw Object.assign(new Error('non connecté'), { code: 'ff14g/non-connecte' });
    lus.push(r.ids);
  }
  let effaces = 0;
  try {
    for (const d of e.distants) {
      await d.supprimer();
      effaces++;
    }
    await e.supprimerCompte();
  } catch (erreur) {
    for (let i = 0; i < effaces; i++) {
      if (lus[i].length === 0) continue;
      try {
        await e.distants[i].ajouter(lus[i]);
      } catch {
        /* la remise a échoué : l'erreur d'origine prime */
      }
    }
    throw erreur;
  }
}
