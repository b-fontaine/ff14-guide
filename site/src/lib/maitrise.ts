// Aides côté serveur (rendu statique) pour les pages « apprendre à jouer un job ».
import maitrise from '../data/maitrise.json';
import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { guides, u } from './site';

/** Vrai quand la construction doit aussi produire les jobs dont la fiche est en brouillon (jamais envoyé au navigateur). */
export const BROUILLONS: boolean = process.env.JOBS_BROUILLONS === '1';

export type Tempo = 'gcd' | 'entre';
export type Sort = {
  cle: string;
  nom: string;
  icone: number;
  tempo: Tempo;
  pastille: string;
  famille: string;
  priorite: string;
  fait: string;
  quand: string;
  memo: boolean;
  officiel: string | null;
  role: boolean;
  niv: number;
};
export type Autre = {
  nom: string;
  icone: number;
  tempo: Tempo;
  pastille: string;
  officiel: string | null;
  role: boolean;
  niv: number;
};
export type Pas = { gcd?: string; entre?: string[]; repete?: string };
export type Phase = {
  id: string;
  titre: string;
  note: string;
  source: string;
  nature: 'publiee' | 'composee' | 'derivee';
  memo: boolean;
  avant: string[];
  pas: Pas[];
};
export type PalierGuide = { sorts: Sort[]; autres: Autre[]; phases: Phase[] };
export type Guide = {
  brouillon: boolean;
  sources: string[];
  mode_d_emploi: { titre: string; texte: string }[];
  familles: { id: string; titre: string }[];
  paliers: Record<string, PalierGuide>;
};

export const PALIERS = [50, 60, 70, 80, 90, 100] as const;

/** Priorités d'un sort, dans l'ordre d'affichage : identifiant → libellé. */
export const PRIORITES: Record<string, string> = {
  toujours: 'Toujours',
  pret: "Dès que c'est prêt",
  moment: 'Au bon moment',
  urgence: 'Urgence',
};

const tous = maitrise as unknown as Record<string, Guide>;
export const guidesJobs: Record<string, Guide> = Object.fromEntries(
  Object.entries(tous).filter(([, g]) => BROUILLONS || !g.brouillon),
);

const num = (n: number) => String(n).padStart(6, '0');

/** Vrai si l'icône a été copiée dans public/icones/ avant la construction. */
export function iconePrete(n: number): boolean {
  return existsSync(join(process.cwd(), 'public', 'icones', `${num(n)}.webp`));
}

export function urlIcone(n: number): string {
  return u(`icones/${num(n)}.webp`);
}

/** Deux lettres pour un carré de remplacement : « Dignité essentielle » donne « Di ». */
export function initiales(nom: string): string {
  const [premier = '', ...reste] = [...nom.trim()];
  return premier.toLocaleUpperCase('fr') + reste.join('').slice(0, 1).toLocaleLowerCase('fr');
}

const guideParId = new Map(guides.map((g) => [g.id, g]));

/**
 * Libellé d'une source de fiche : une note de la base (son titre et le lien vers elle, s'il existe une page),
 * ou l'adresse d'un guide (son nom de domaine et le lien).
 */
export function libelleSource(source: string): { texte: string; href: string } {
  if (/^https?:\/\//.test(source)) {
    return { texte: new URL(source).hostname.replace(/^www\./, ''), href: source };
  }
  const note = guideParId.get(source);
  if (note) {
    return { texte: note.titre.replace(/\s+—\s+(carrefour|sommaire)$/i, ''), href: u(`notes/${note.chemin}/`) };
  }
  // Note de la base sans page sur le site (ex. les notes de jobs) : pas de lien.
  const fin = source.split('.').pop() ?? source;
  return { texte: `la base du guide (${fin.replace(/-/g, ' ')})`, href: '' };
}

export type ColonneSorts = {
  id: string;
  titre: string;
  priorites: { id: string; libelle: string; sorts: Sort[] }[];
};

/**
 * Sorts d'un palier rangés par famille (dans l'ordre de la fiche) puis par priorité (dans l'ordre de PRIORITES).
 * `memo` ne garde que les sorts de l'aide-mémoire. Une famille sans sort à afficher n'est pas rendue.
 */
export function sortsParFamille(guide: Guide, palier: string, { memo = false } = {}): ColonneSorts[] {
  const sorts = guide.paliers[palier].sorts.filter((s) => !memo || s.memo);
  return guide.familles
    .map((f) => ({
      ...f,
      priorites: Object.entries(PRIORITES)
        .map(([pid, libelle]) => ({ id: pid, libelle, sorts: sorts.filter((s) => s.famille === f.id && s.priorite === pid) }))
        .filter((g) => g.sorts.length > 0),
    }))
    .filter((f) => f.priorites.length > 0);
}
