// Aides côté serveur (rendu statique) pour les pages « apprendre à jouer un job ».
import maitrise from '../data/maitrise.json';
import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { guides, u } from './site';

/** Vrai quand la construction doit aussi produire les jobs dont la fiche est en brouillon (jamais envoyé au navigateur). */
export const BROUILLONS: boolean = process.env.JOBS_BROUILLONS === '1';

export type Tempo = 'gcd' | 'entre';
export type Position = 'cote' | 'derriere';
/** Coup à donner de côté ou par derrière : libellé court (frise) et long (liste des sorts). */
export const POSITIONS: Record<Position, { court: string; long: string }> = {
  cote: { court: 'côté', long: 'de côté' },
  derriere: { court: 'derrière', long: 'par derrière' },
};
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
  position?: Position;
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
/** Un pas de frise. `libre` : cadre en pointillé autour de pas qui ne sont pas fixes, avec son étiquette. */
export type Pas = { gcd?: string; entre?: string[]; repete?: string; libre?: string; pas?: Pas[] };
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
/** Les pas d'une phase, ceux des cadres `libre` compris, à plat. */
export function pasAPlat(pas: Pas[]): Pas[] {
  return pas.flatMap((p) => (p.libre ? pasAPlat(p.pas ?? []) : [p]));
}

/** Vrai si une des phases dessine un cadre `libre` : la légende l'explique alors. */
export function aUnPasLibre(phases: Phase[]): boolean {
  return phases.some((ph) => ph.pas.some((p) => p.libre));
}

export const LEGENDE_FRISE = 'En bas : sorts liés au GCD. Au-dessus : actions à glisser entre deux GCD.';
export const LEGENDE_LIBRE = "En pointillé : ce qui n'est pas fixe, l'étiquette dit pourquoi.";

export type PalierGuide = { sorts: Sort[]; autres: Autre[]; phases: Phase[] };
/** Note de la base citée par la fiche : son titre et les adresses http(s) de son en-tête (résolus par site_data.py). */
export type NoteCitee = { titre: string; externes: string[] };
export type Guide = {
  brouillon: boolean;
  sources: string[];
  notes: Record<string, NoteCitee>;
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

/** Une source de fiche est une adresse quand elle commence par http(s). */
export const estAdresse = (source: string) => /^https?:\/\//.test(source);

/**
 * Libellé d'une source de fiche : l'adresse d'un guide (son nom de domaine et le lien), ou une note de la base (son
 * titre, avec le lien vers sa page quand le site la publie).
 */
export function libelleSource(guide: Guide, source: string): { texte: string; href: string; note: boolean } {
  if (estAdresse(source)) {
    return { texte: new URL(source).hostname.replace(/^www\./, ''), href: source, note: false };
  }
  const page = guideParId.get(source);
  if (page) {
    return { texte: page.titre.replace(/\s+—\s+(carrefour|sommaire)$/i, ''), href: u(`notes/${page.chemin}/`), note: true };
  }
  // Note de la base sans page sur le site (ex. les notes de jobs) : son titre, sans lien.
  return { texte: guide.notes[source]?.titre ?? source, href: '', note: true };
}

/** Adresses externes citées par les notes `ids`, sans doublon, dans l'ordre. */
export function adressesExternes(guide: Guide, ids: string[]): string[] {
  return [...new Set(ids.flatMap((id) => guide.notes[id]?.externes ?? []))];
}

/** Adresse lisible : domaine et chemin, sans « www. » ni barre finale. */
export function adresseCourte(adresse: string): string {
  const url = new URL(adresse);
  return (url.hostname.replace(/^www\./, '') + url.pathname).replace(/\/$/, '');
}

/** « a », « a et b », « a, b et c ». */
export function enumerer(elements: string[]): string {
  if (elements.length < 2) return elements.join('');
  return `${elements.slice(0, -1).join(', ')} et ${elements[elements.length - 1]}`;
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
