// Suppression du compte et des coches en base : séquence pure, sans Firebase (testée dans tests/suppression.test.ts).

import type { Distant } from './coches';

export type Etapes = {
  /** Accès aux coches en base (lire, ajouter) et suppression du document. */
  distant: Pick<Distant, 'lire' | 'ajouter'> & { supprimer(): Promise<void> };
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
 * Efface les coches en base, puis le compte. Si le compte ne peut pas être supprimé, les coches sont remises
 * (au mieux) et l'erreur d'origine est relancée.
 */
export async function supprimerCompteEtCoches(e: Etapes): Promise<void> {
  if (!(await e.connexionRecente())) throw erreurReconnexion();
  const lues = await e.distant.lire();
  if (!lues) throw Object.assign(new Error('non connecté'), { code: 'ff14g/non-connecte' });
  await e.distant.supprimer();
  try {
    await e.supprimerCompte();
  } catch (erreur) {
    try {
      await e.distant.ajouter(lues.ids);
    } catch {
      /* la remise a échoué : l'erreur d'origine prime */
    }
    throw erreur;
  }
}
