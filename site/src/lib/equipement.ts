// Fonctions pures de la rubrique Équipement : niveau d'objet du joueur, marches, matérias.
// Module pur : ni DOM, ni Astro, ni données générées. Le stockage est passé en paramètre.

import type { Stockage } from './coches.ts';

export const CLE_EQUIPEMENT = 'ff14g:equipement';

export const IL_MIN = 690;
export const IL_MAX = 800;

const ilValide = (v: unknown): v is number => typeof v === 'number' && Number.isInteger(v) && v >= IL_MIN && v <= IL_MAX;

/** Niveau d'objet mémorisé, ou null s'il manque, est illisible ou sort des bornes. */
export function lireIl(stockage: Stockage): number | null {
  try {
    const brut = stockage.getItem(CLE_EQUIPEMENT);
    if (!brut) return null;
    const v: unknown = JSON.parse(brut);
    if (typeof v !== 'object' || v === null || Array.isArray(v)) return null;
    const il = (v as { il?: unknown }).il;
    return ilValide(il) ? il : null;
  } catch {
    return null;
  }
}

/** Valide et mémorise le niveau d'objet (entier de 690 à 800). Rend la valeur retenue, ou null (clé retirée). */
export function ecrireIl(stockage: Stockage, valeur: unknown): number | null {
  let il: number | null = null;
  if (typeof valeur === 'number' || (typeof valeur === 'string' && valeur.trim() !== '')) {
    const n = Math.round(Number(valeur));
    if (ilValide(n)) il = n;
  }
  try {
    if (il === null) stockage.removeItem(CLE_EQUIPEMENT);
    else stockage.setItem(CLE_EQUIPEMENT, JSON.stringify({ il }));
  } catch {
    /* stockage indisponible : la valeur vaut pour la page */
  }
  return il;
}

/** Indice de la prochaine marche à viser : la première dont le seuil dépasse `il`, sinon celle qui suit la dernière marche à seuil. */
export function marcheEchelle(il: number | null, echelle: { min?: number | null }[]): number | null {
  if (il === null || !ilValide(il)) return null;
  let derniere = -1;
  for (let i = 0; i < echelle.length; i++) {
    const min = echelle[i].min;
    if (typeof min !== 'number') continue;
    if (min > il) return i;
    derniere = i;
  }
  return derniere + 1;
}

/** Marche de vivacité atteinte, son délai entre deux actions et les points qui manquent pour la suivante (null si aucune). */
export function marcheVivacite(
  marches: { delai: number; seuil?: number }[],
  vivacite: number,
): { rang: number; delai: number; manque: number | null } {
  let rang = 0;
  for (let i = 1; i < marches.length; i++) {
    const seuil = marches[i].seuil;
    if (typeof seuil === 'number' && vivacite >= seuil) rang = i;
  }
  const suivante = marches[rang + 1]?.seuil;
  return {
    rang,
    delai: marches[rang].delai,
    manque: typeof suivante === 'number' ? suivante - vivacite : null,
  };
}

/** Nombre d'actions lancées en cinq minutes (300 s) avec ce délai. */
export function actionsEnCinqMinutes(delai: number): number {
  return Math.floor(300 / delai);
}

/** Nombre de matérias nécessaires pour couvrir ces points (arrondi supérieur). */
export function materiasPour(points: number, parMateria: number): number {
  return points <= 0 ? 0 : Math.ceil(points / parMateria);
}

/** Part des points qui compte (jusqu'au plafond) et part perdue au-delà. */
export function partMateria(base: number, max: number, points: number): { gagne: number; perdu: number } {
  const gagne = Math.min(points, Math.max(0, max - base));
  return { gagne, perdu: points - gagne };
}

/** Vrai à partir du lendemain de la date (jour calendaire, heure locale). */
export function estPerime(perimeApres: string, aujourdHui: Date): boolean {
  const [a, m, j] = perimeApres.split('-').map(Number);
  const lendemain = new Date(a, m - 1, j + 1);
  return aujourdHui.getTime() >= lendemain.getTime();
}

/** Nombre écrit à la française, avec `decimales` chiffres après la virgule (2,50 ; 1 212). */
export function nombreFr(n: number, decimales = 0): string {
  return n.toLocaleString('fr-FR', { minimumFractionDigits: decimales, maximumFractionDigits: decimales });
}

/**
 * Rôles que la construction publie : ceux qui ne sont pas en brouillon, et tous si `brouillons` est vrai
 * (EQUIPEMENT_BROUILLONS=1, comme JOBS_BROUILLONS pour les jobs). Un drapeau absent compte comme un brouillon.
 */
export function rolesVisibles<R extends { brouillon?: boolean }>(
  roles: Record<string, R>,
  brouillons: boolean,
): [string, R][] {
  return Object.entries(roles).filter(([, r]) => brouillons || r.brouillon === false);
}

/** Effets de la matéria à montrer sur la page d'un rôle : ceux sans réserve, et ceux réservés à ce rôle (`roles`). */
export function effetsDuRole<E extends { roles?: string[] }>(effets: E[], role: string): E[] {
  return effets.filter((e) => !e.roles || e.roles.includes(role));
}

/** Identifiant visé par une ancre (« #comprendre »), décodé ; null si l'ancre est vide ou mal encodée. */
export function idDeAncre(hash: string): string | null {
  try {
    return decodeURIComponent(hash.replace(/^#/, '')) || null;
  } catch {
    return null;
  }
}
