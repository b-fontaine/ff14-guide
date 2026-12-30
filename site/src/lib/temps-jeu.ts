// Jour de jeu et semaine de jeu. Module pur, tout en UTC : rien ne dépend du fuseau de la machine.
// Les heures de remise à zéro viennent du catalogue, jamais d'ici.

export type Horaires = { jour_utc: number; semaine: { jour: number; heure_utc: number } };

const HEURE = 3_600_000;
const JOUR = 24 * HEURE;

/** 'AAAA-MM-JJ' (UTC) d'un instant. */
function dateUtc(ms: number): string {
  return new Date(ms).toISOString().slice(0, 10);
}

function msDuJour(jour: string): number {
  return Date.parse(`${jour}T00:00:00Z`);
}

/** Début (en ms) du jour de jeu qui contient l'instant. */
function debutJour(instant: Date, h: Horaires): number {
  return Math.floor((instant.getTime() - h.jour_utc * HEURE) / JOUR) * JOUR + h.jour_utc * HEURE;
}

/** Début (en ms) de la semaine de jeu qui contient l'instant. */
function debutSemaine(instant: Date, h: Horaires): number {
  const decalage = h.semaine.jour * JOUR + h.semaine.heure_utc * HEURE;
  // Le 1er janvier 1970 est un jeudi : le premier dimanche, le 4 janvier, tombe 3 jours après.
  const origine = 3 * JOUR;
  const semaine = 7 * JOUR;
  return Math.floor((instant.getTime() - origine - decalage) / semaine) * semaine + origine + decalage;
}

/** Jour de jeu : la date UTC du début du jour de jeu. */
export function jourDeJeu(instant: Date, h: Horaires): string {
  return dateUtc(debutJour(instant, h));
}

/** Semaine de jeu : la date UTC du jour où elle a commencé. */
export function semaineDeJeu(instant: Date, h: Horaires): string {
  return dateUtc(debutSemaine(instant, h));
}

export function prochainJour(instant: Date, h: Horaires): Date {
  return new Date(debutJour(instant, h) + JOUR);
}

export function prochaineSemaine(instant: Date, h: Horaires): Date {
  return new Date(debutSemaine(instant, h) + 7 * JOUR);
}

function suite(fin: string, n: number, pas: number): string[] {
  const fin_ms = msDuJour(fin);
  return Array.from({ length: n }, (_, i) => dateUtc(fin_ms - (n - 1 - i) * pas));
}

/** n jours croissants, le dernier étant `jour`. */
export function joursJusqua(jour: string, n: number): string[] {
  return suite(jour, n, JOUR);
}

/** n débuts de semaine croissants, le dernier étant `semaine`. */
export function semainesJusqua(semaine: string, n: number): string[] {
  return suite(semaine, n, 7 * JOUR);
}

/** 0 = dimanche … 6 = samedi. */
export function jourDeSemaine(jour: string): number {
  return new Date(msDuJour(jour)).getUTCDay();
}

/** Nombre de jours de `a` à `b` (positif si `b` est après `a`). */
export function ecartJours(a: string, b: string): number {
  return Math.round((msDuJour(b) - msDuJour(a)) / JOUR);
}
