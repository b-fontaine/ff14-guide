// Historique des soirs de jeu et indicateurs de régularité. Module pur : il lit un ensemble de chaînes,
// il ne touche ni au stockage ni au DOM.
//
// Formes d'entrée (séparateur `|`) :
//   J2026-12-29|mini-cactpot   rendez-vous au jour
//   S2026-12-29|khloe          rendez-vous à la semaine (date du mardi de début)
//   J2026-12-29|@soir          soir joué
//   J2026-12-29|@niv=63        niveau du profil relevé ce jour-là

import { ecartJours } from './temps-jeu.ts';

export const CLE_JOURNAL = 'ff14g:journal';
export const CLE_JOURNAL_COMPTE = 'ff14g:journal-compte';
export const CONSERVATION_JOURS = 400;
export const PURGE_MAX = 20;

export type Journal = {
  jours: Map<string, Set<string>>;
  semaines: Map<string, Set<string>>;
  soirs: Set<string>;
  /** Plus haut niveau relevé chaque jour. */
  niveaux: Map<string, number>;
  /** Plus bas niveau relevé chaque jour. */
  niveauxBas: Map<string, number>;
};

export const entreeJour = (jour: string, id: string): string => `J${jour}|${id}`;
export const entreeSemaine = (semaine: string, id: string): string => `S${semaine}|${id}`;
export const entreeSoir = (jour: string): string => `J${jour}|@soir`;
export const entreeNiveau = (jour: string, niveau: number): string => `J${jour}|@niv=${niveau}`;

type Entree =
  | { sorte: 'jour' | 'semaine'; date: string; id: string }
  | { sorte: 'soir'; date: string }
  | { sorte: 'niveau'; date: string; niveau: number };

const MOTIF = /^([JS])(\d{4}-\d{2}-\d{2})\|(.+)$/;
const MOTIF_ID = /^[a-z0-9-]+$/;
const MOTIF_NIVEAU = /^@niv=(\d+)$/;

function dateValide(date: string): boolean {
  const ms = Date.parse(`${date}T00:00:00Z`);
  return !Number.isNaN(ms) && new Date(ms).toISOString().slice(0, 10) === date;
}

function lireEntree(brut: string): Entree | null {
  const m = MOTIF.exec(brut);
  if (!m || !dateValide(m[2])) return null;
  const [, lettre, date, reste] = m;
  if (lettre === 'S') return MOTIF_ID.test(reste) ? { sorte: 'semaine', date, id: reste } : null;
  if (reste === '@soir') return { sorte: 'soir', date };
  const niveau = MOTIF_NIVEAU.exec(reste);
  if (niveau) {
    const n = Number(niveau[1]);
    return n >= 1 && n <= 999 ? { sorte: 'niveau', date, niveau: n } : null;
  }
  return MOTIF_ID.test(reste) ? { sorte: 'jour', date, id: reste } : null;
}

function ajouter(table: Map<string, Set<string>>, cle: string, id: string): void {
  const ids = table.get(cle) ?? new Set<string>();
  ids.add(id);
  table.set(cle, ids);
}

export function lireJournal(ids: Iterable<string>): Journal {
  const j: Journal = { jours: new Map(), semaines: new Map(), soirs: new Set(), niveaux: new Map(), niveauxBas: new Map() };
  for (const brut of ids) {
    const e = lireEntree(brut);
    if (!e) continue;
    if (e.sorte === 'jour') ajouter(j.jours, e.date, e.id);
    else if (e.sorte === 'semaine') ajouter(j.semaines, e.date, e.id);
    else if (e.sorte === 'soir') j.soirs.add(e.date);
    else {
      j.niveaux.set(e.date, Math.max(e.niveau, j.niveaux.get(e.date) ?? 0));
      j.niveauxBas.set(e.date, Math.min(e.niveau, j.niveauxBas.get(e.date) ?? Infinity));
    }
  }
  return j;
}

/**
 * Série de soirs consécutifs : la courante tient si le dernier soir est aujourd'hui ou hier. Les soirs postérieurs à
 * `aujourdhui` (horloge fausse) sont ignorés.
 */
export function serie(soirs: Set<string>, aujourdhui: string): { courante: number; record: number } {
  const tries = [...soirs].filter((s) => s <= aujourdhui).sort();
  let record = 0;
  let longueur = 0;
  for (let i = 0; i < tries.length; i++) {
    longueur = i > 0 && ecartJours(tries[i - 1], tries[i]) === 1 ? longueur + 1 : 1;
    record = Math.max(record, longueur);
  }
  const dernier = tries[tries.length - 1];
  const courante = dernier !== undefined && ecartJours(dernier, aujourdhui) <= 1 ? longueur : 0;
  return { courante, record };
}

/** `mois` : 'AAAA-MM'. */
export function soireesDuMois(soirs: Set<string>, mois: string): number {
  return [...soirs].filter((s) => s.startsWith(`${mois}-`)).length;
}

/**
 * Plus haut niveau relevé dans [debut, fin] moins le plus haut relevé avant `debut` ;
 * sans relevé avant, moins le relevé du premier jour de la période, pris dans `bas` (plus bas du jour) s'il est
 * fourni, sinon dans `niveaux`. Jamais négatif.
 */
export function niveauxGagnes(niveaux: Map<string, number>, debut: string, fin: string, bas?: Map<string, number>): number {
  let avant: number | null = null;
  let haut: number | null = null;
  let premier: { jour: string; niveau: number } | null = null;
  for (const [jour, niveau] of niveaux) {
    if (jour < debut) avant = Math.max(avant ?? 0, niveau);
    else if (jour <= fin) {
      haut = Math.max(haut ?? 0, niveau);
      if (!premier || jour < premier.jour) premier = { jour, niveau };
    }
  }
  if (haut === null || premier === null) return 0;
  return Math.max(0, haut - (avant ?? bas?.get(premier.jour) ?? premier.niveau));
}

/** Sur les jours donnés : combien de fois le rendez-vous est fait, sur combien de soirs joués. */
export function regulariteJour(j: Journal, id: string, jours: string[]): { faits: number; soirs: number } {
  return {
    faits: jours.filter((d) => j.jours.get(d)?.has(id)).length,
    soirs: jours.filter((d) => j.soirs.has(d)).length,
  };
}

export function regulariteSemaine(j: Journal, id: string, semaines: string[]): boolean[] {
  return semaines.map((s) => j.semaines.get(s)?.has(id) ?? false);
}

/** Nombre de rendez-vous hebdomadaires tenus pendant la semaine donnée. */
export function tenus(j: Journal, ids: string[], semaine: string): number {
  const faits = j.semaines.get(semaine);
  return faits ? ids.filter((id) => faits.has(id)).length : 0;
}

/** Entrées de plus de 400 jours (400 exactement : gardée), `PURGE_MAX` au plus. */
export function perimees(ids: Iterable<string>, aujourdhui: string): string[] {
  const sortie: string[] = [];
  for (const brut of ids) {
    const e = lireEntree(brut);
    if (e && ecartJours(e.date, aujourdhui) > CONSERVATION_JOURS) {
      sortie.push(brut);
      if (sortie.length === PURGE_MAX) break;
    }
  }
  return sortie;
}
