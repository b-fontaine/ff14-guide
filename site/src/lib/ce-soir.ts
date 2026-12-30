// Choix des lignes et des étapes de la page « Ce soir ».
// Module pur : la portée (le contenu est-il accessible au profil ?) est passée en paramètre.

export const MAX_LIGNES = 8;
export const MAX_ETAPES = 2;

export type Portee = (e: { niv: number; ch: number; essai: boolean }) => boolean;

export type RendezVous = {
  id: string;
  titre: string;
  rythme: 'jour' | 'semaine';
  niv: number;
  niv_max: number | null;
  ch: number;
  essai: boolean;
  /** Identifiants de coche dont l'un suffit à ouvrir le rendez-vous. */
  ouvre: string[];
  /** Jours de semaine (0 = dimanche … 6 = samedi), bornes comprises ; peut passer par-dessus le samedi. */
  fenetre: { du: number; au: number } | null;
  phrase: string;
  note: string | null;
};

export type Etape = { id: string; niv: number; ch: number; essai: boolean };

/** Rendez-vous à portée du profil, et dont le plafond de niveau n'est pas dépassé. */
export function proposees(rdv: RendezVous[], niveau: number, portee: Portee): RendezVous[] {
  return rdv.filter((r) => portee(r) && (r.niv_max === null || niveau <= r.niv_max));
}

/** Lignes affichées : les premières proposées sans choix, sinon les proposées choisies (ordre du catalogue). */
export function lignes(proposees: RendezVous[], choix: string[] | null): RendezVous[] {
  const retenues = choix === null ? proposees : proposees.filter((r) => choix.includes(r.id));
  return retenues.slice(0, MAX_LIGNES);
}

/** Première coche à faire pour ouvrir le rendez-vous ; `null` s'il est ouvert ou sans condition. */
export function aDebloquer(r: RendezVous, faits: Set<string>): string | null {
  if (r.ouvre.length === 0 || r.ouvre.some((id) => faits.has(id))) return null;
  return r.ouvre[0];
}

/** Le rendez-vous est-il ouvert ce jour de la semaine (0 = dimanche) ? */
export function ouverte(r: RendezVous, jourSemaine: number): boolean {
  if (r.fenetre === null) return true;
  const { du, au } = r.fenetre;
  return du <= au ? jourSemaine >= du && jourSemaine <= au : jourSemaine >= du || jourSemaine <= au;
}

/** Étapes à montrer : les `MAX_ETAPES` premières à portée et non cochées. */
export function etapes(
  ids: string[],
  fiches: Map<string, Etape>,
  faits: Set<string>,
  portee: Portee,
): { visibles: string[]; faites: number; aPortee: number; plusTard: number } {
  const connues = ids.filter((id) => fiches.has(id));
  const accessibles = connues.filter((id) => portee(fiches.get(id)!));
  return {
    visibles: accessibles.filter((id) => !faits.has(id)).slice(0, MAX_ETAPES),
    faites: accessibles.filter((id) => faits.has(id)).length,
    aPortee: accessibles.length,
    plusTard: connues.length - accessibles.length,
  };
}

/** Palier contenant le niveau, `null` si aucun. */
export function palier<T extends { niv_min: number; niv_max: number }>(paliers: T[], niveau: number): T | null {
  return paliers.find((p) => niveau >= p.niv_min && niveau <= p.niv_max) ?? null;
}

/** Prochain plafond strictement au-dessus du niveau ; `null` au dernier plafond. */
export function plafond(plafonds: number[], niveau: number): number | null {
  return plafonds.find((p) => p > niveau) ?? null;
}

/** « Préparer » la suivante s'il y en a une, sinon « Terminer » l'extension en cours. */
export function titreExtension(
  ext: number,
  extensions: string[],
): { verbe: 'Préparer' | 'Terminer'; nom: string } {
  return ext + 1 < extensions.length
    ? { verbe: 'Préparer', nom: extensions[ext + 1] }
    : { verbe: 'Terminer', nom: extensions[ext] };
}
