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

/**
 * Coche à poser quand la ligne est cochée : l'ouvreur s'il est unique et pas encore coché. Avec plusieurs ouvreurs
 * (l'un suffit), on ne sait pas lequel le joueur a ouvert : rien.
 */
export function deblocageACocher(r: RendezVous, faits: Set<string>): string | null {
  return r.ouvre.length === 1 ? aDebloquer(r, faits) : null;
}

/**
 * Où mène « à débloquer » : l'entrée si l'ouvreur est unique, sinon la catégorie commune à tous les ouvreurs.
 * `categorie` rend la catégorie d'une entrée connue, `undefined` sinon.
 */
export function cibleDeblocage(
  ouvre: string[],
  categorie: (id: string) => string | undefined,
): { sorte: 'item' | 'categorie'; id: string } | null {
  const cats = ouvre.map(categorie);
  if (cats.length === 0 || cats.some((c) => c === undefined)) return null;
  if (ouvre.length === 1) return { sorte: 'item', id: ouvre[0] };
  return cats.every((c) => c === cats[0]) ? { sorte: 'categorie', id: cats[0]! } : null;
}

/** Le rendez-vous est-il ouvert ce jour de la semaine (0 = dimanche) ? */
export function ouverte(r: RendezVous, jourSemaine: number): boolean {
  if (r.fenetre === null) return true;
  const { du, au } = r.fenetre;
  return du <= au ? jourSemaine >= du && jourSemaine <= au : jourSemaine >= du || jourSemaine <= au;
}

/**
 * Étapes à montrer : les `MAX_ETAPES` premières à portée et non cochées, hors celles qu'ouvre une ligne du carnet
 * (`auCarnet` : identifiant de l'étape → titre de la ligne). Les compteurs portent sur toutes les étapes ;
 * `carnet` : titres des lignes dont une étape à portée et non cochée n'est pas montrée.
 */
export function etapes(
  ids: string[],
  fiches: Map<string, Etape>,
  faits: Set<string>,
  portee: Portee,
  auCarnet: Map<string, string> = new Map(),
): { visibles: string[]; faites: number; aPortee: number; plusTard: number; carnet: string[] } {
  const connues = ids.filter((id) => fiches.has(id));
  const accessibles = connues.filter((id) => portee(fiches.get(id)!));
  const restantes = accessibles.filter((id) => !faits.has(id));
  return {
    visibles: restantes.filter((id) => !auCarnet.has(id)).slice(0, MAX_ETAPES),
    faites: accessibles.length - restantes.length,
    aPortee: accessibles.length,
    plusTard: connues.length - accessibles.length,
    carnet: [...new Set(restantes.filter((id) => auCarnet.has(id)).map((id) => auCarnet.get(id)!))],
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

/**
 * Phrase de « Par quoi commencer » (gabarits fixes, titres tirés des données). `duJour` : lignes du jour affichées et
 * ouvertes ce jour de la semaine ; une ligne déjà débloquée passe avant une ligne encore « à débloquer ».
 * « Tout est fait » seulement si le soir est joué (quelque chose a été coché ce soir).
 */
export function parQuoiCommencer(o: {
  duJour: RendezVous[];
  faitesCeSoir: Set<string>;
  faits: Set<string>;
  etape: string | null;
  soirJoue: boolean;
}): string {
  const restantes = o.duJour.filter((r) => !o.faitesCeSoir.has(r.id));
  const premier = restantes.find((r) => aDebloquer(r, o.faits) === null) ?? restantes[0];
  if (premier && o.etape) return `Pour commencer : ${premier.titre}. Ensuite : ${o.etape}.`;
  if (premier) return `Pour commencer : ${premier.titre}.`;
  if (o.etape) return `Pour commencer : ${o.etape}.`;
  return o.soirJoue ? 'Tout est fait pour ce soir.' : "Rien à proposer ici pour l'instant.";
}
