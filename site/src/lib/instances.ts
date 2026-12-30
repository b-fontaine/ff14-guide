// État d'une page d'instance (difficulté, vue, rôle) et des pastilles du sommaire : fonctions pures, sans DOM ni stockage.
import type { Role } from './schema.ts';

export const CLE_ROLE = 'ff14g:role';

export type Vue = 'lire' | 'rappel';
export type EtatPage = { d: string; vue: Vue; role: Role };

const ROLES: Role[] = ['tank', 'soin', 'dps'];
const VUES: Vue[] = ['lire', 'rappel'];

/** Difficulté et vue viennent de l'adresse, le rôle du stockage local ; toute valeur inconnue retombe sur le défaut. */
export function lireEtat(recherche: string, difficultes: string[], roleStocke: string | null): EtatPage {
  const q = new URLSearchParams(recherche);
  const d = q.get('d');
  const vue = q.get('vue');
  return {
    d: d !== null && difficultes.includes(d) ? d : difficultes[0],
    vue: VUES.find((v) => v === vue) ?? 'lire',
    role: ROLES.find((r) => r === roleStocke) ?? 'tank',
  };
}

/** Le rôle n'est jamais dans l'adresse ; l'état par défaut donne une adresse nue. */
export function ecrireRecherche(e: EtatPage, difficultes: string[]): string {
  const q = new URLSearchParams();
  if (e.d !== difficultes[0]) q.set('d', e.d);
  if (e.vue !== 'lire') q.set('vue', e.vue);
  const s = q.toString();
  return s ? `?${s}` : '';
}

export type Ouverture = { niv: number; chapitre: number; epopee: number | null; coche: string | null; quetes: number };
export type EtatPastille = 'ouverte' | 'a-debloquer' | 'neutre';

export function etatPastille(
  o: Ouverture,
  p: { niveau: number; chapitre: number; regle: boolean },
  faits: Set<string>,
): EtatPastille {
  const cochee = o.coche !== null && faits.has(o.coche);
  if (cochee) return 'ouverte';
  if (p.regle && (p.niveau < o.niv || p.chapitre < o.chapitre)) return 'a-debloquer';
  if (o.epopee !== null && p.regle && p.chapitre > o.epopee) return 'ouverte';
  if (o.coche !== null && p.regle) return 'a-debloquer';
  return 'neutre';
}

export function condition(d: { niv: number; il: number; ouverture: Ouverture }): string {
  const parts = [`niv. ${d.niv}`];
  if (d.il) parts.push(`IL ${d.il}`);
  const n = d.ouverture.quetes;
  if (n) parts.push(`${n} quête${n > 1 ? 's' : ''}`);
  return parts.join(' · ');
}
