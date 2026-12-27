// Profil du joueur et cases cochées, gardés dans le navigateur (localStorage). Pour un joueur connecté, les coches
// sont aussi lues et écrites dans la base du compte (Cloud Firestore), par import dynamique de @compte/coches.

import chapitres from '../data/chapitres.json';
import meta from '../data/meta.json';
import { libelleChapitre } from './chapitres';
import { COMPTE_ACTIF } from './compte';
import { CLE_FAIT, CLE_FAIT_COMPTE, CLE_MARQUEUR, creerCoches, stockageTardif } from './coches';

const NIV_MIN_CHAPITRE = new Map(chapitres.map((c) => [c.id, c.niv_min]));

export type Profil ={ niveau: number; chapitre: number; essai: boolean; regle: boolean };
export type Exigence = { niv: number; ch: number; essai: boolean };
export type Etat = 'portee' | 'bientot' | 'loin' | 'complet';

const CLE_PROFIL = 'ff14g:profil';
export const EVT_PROFIL = 'ff14g:profil';
export const EVT_FAIT = 'ff14g:fait';
export const EVT_MESSAGE = 'ff14g:message';

/** Sans réglage : tout le catalogue est considéré comme à portée, trié par priorité. */
export const PROFIL_DEFAUT: Profil = { niveau: 100, chapitre: 15, essai: false, regle: false };
export const ESSAI = {
  niv_max: meta.essai.niv_max,
  ch_max: Math.max(...chapitres.filter((c) => c.essai).map((c) => c.id)),
};

function lireJson<T>(cle: string): T | null {
  try {
    const v = localStorage.getItem(cle);
    return v ? (JSON.parse(v) as T) : null;
  } catch {
    return null;
  }
}

function borne(n: unknown, min: number, max: number, def: number): number {
  const v = Math.round(Number(n));
  return Number.isFinite(v) ? Math.min(max, Math.max(min, v)) : def;
}

export function normaliser(p: Partial<Profil>): Profil {
  const essai = !!p.essai;
  return {
    niveau: borne(p.niveau, 1, essai ? ESSAI.niv_max : 100, 1),
    chapitre: borne(p.chapitre, 0, essai ? ESSAI.ch_max : 15, 0),
    essai,
    regle: p.regle !== false,
  };
}

export function lireProfil(): Profil {
  const p = lireJson<Partial<Profil>>(CLE_PROFIL);
  return p ? normaliser(p) : { ...PROFIL_DEFAUT };
}

export function ecrireProfil(p: Profil | null): Profil {
  try {
    if (p) localStorage.setItem(CLE_PROFIL, JSON.stringify(p));
    else localStorage.removeItem(CLE_PROFIL);
  } catch {
    /* stockage indisponible : le profil vaut pour la page */
  }
  const nouveau = p ?? { ...PROFIL_DEFAUT };
  window.dispatchEvent(new CustomEvent(EVT_PROFIL, { detail: nouveau }));
  return nouveau;
}

export const coches = creerCoches({
  stockage: stockageTardif(() => localStorage),
  charger: COMPTE_ACTIF ? () => import('@compte/coches').then((m) => m.distant) : null,
  changement: () => window.dispatchEvent(new CustomEvent(EVT_FAIT, { detail: null })),
  message: (texte) => window.dispatchEvent(new CustomEvent(EVT_MESSAGE, { detail: texte })),
});
export const lireFaits = (): Set<string> => coches.faits();
export const estFait = (id: string): boolean => coches.faits().has(id);
export function marquerFait(id: string, fait: boolean): void {
  void coches.marquer(id, fait);
}

// Un autre onglet a changé quelque chose : on relit.
window.addEventListener('storage', (e) => {
  if (e.key === null || e.key === CLE_FAIT || e.key === CLE_FAIT_COMPTE || e.key === CLE_MARQUEUR) {
    coches.relire(e.key);
  } else if (e.key === CLE_PROFIL) {
    window.dispatchEvent(new CustomEvent(EVT_PROFIL, { detail: lireProfil() }));
  }
});
// Connexion ou déconnexion dans cette page.
window.addEventListener('ff14g:compte', () => coches.relire(CLE_MARQUEUR));

export function exigence(el: HTMLElement): Exigence {
  return { niv: Number(el.dataset.niv ?? 1), ch: Number(el.dataset.ch ?? 0), essai: el.dataset.essai !== '0' };
}

export function aPortee(e: Exigence, p: Profil): boolean {
  return e.niv <= p.niveau && e.ch <= p.chapitre && (!p.essai || e.essai);
}

/** Ce qui s'ouvre dans les 5 prochains niveaux ou au chapitre suivant. */
export function bientot(e: Exigence, p: Profil): boolean {
  if (!p.regle || aPortee(e, p) || (p.essai && !e.essai)) return false;
  const plus5 = Math.min(100, p.niveau + 5);
  // 1) les 5 prochains niveaux, sans avancer dans l'épopée (ou d'un chapitre au plus)
  if (e.niv <= plus5 && e.ch <= p.chapitre + 1) return true;
  // 2) ce que le chapitre suivant ouvre, au niveau où ce chapitre se joue
  const suivant = NIV_MIN_CHAPITRE.get(p.chapitre + 1);
  return suivant !== undefined && e.ch === p.chapitre + 1 && e.niv <= Math.max(plus5, suivant);
}

export function etat(e: Exigence, p: Profil): Etat {
  if (aPortee(e, p)) return 'portee';
  if (p.essai && !e.essai) return 'complet';
  return bientot(e, p) ? 'bientot' : 'loin';
}

/** Raison lisible pour laquelle un contenu n'est pas encore à portée. */
export function raison(e: Exigence, p: Profil): string {
  const r: string[] = [];
  if (p.essai && !e.essai) return 'Jeu complet requis';
  if (e.niv > p.niveau) r.push(`niveau ${e.niv}`);
  if (e.ch > p.chapitre) r.push(`épopée : ${libelleChapitre(e.ch)}`);
  return r.length ? 'Demande ' + r.join(' et ') : '';
}

export function resumeProfil(p: Profil): string {
  if (!p.regle) return 'Profil à régler';
  const ch = p.chapitre === 0 ? 'épopée pas commencée' : libelleChapitre(p.chapitre);
  return `Niv. ${p.niveau} · ${ch}${p.essai ? ' · essai' : ''}`;
}
