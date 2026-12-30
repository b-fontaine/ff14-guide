// État d'une page d'instance (difficulté, vue, rôle) et des pastilles du sommaire : fonctions pures, sans DOM ni stockage.
import type { Role, Schema } from './schema.ts';
import type { Quete } from './site.ts';

export const CLE_ROLE = 'ff14g:role';
/** Émis sur window quand le script a recalculé l'état des pastilles. */
export const EVT_PASTILLES = 'ff14g:pastilles';

// Forme de instances.json (fonction `assembler` de tools/instances.py, plus `brouillon` et `extension` de site_data.py).
export type Fiab = 'O' | 'R' | 'V' | 'M' | '?';
export type Consigne = { long: string; court: string };
export type PhaseInstance = {
  id: string;
  titre: string;
  quand: string;
  fiab: Fiab;
  /** Absente de la première difficulté (et pas `autre_instance`) : propre à cette difficulté. */
  propre: boolean;
  schema: Schema | null;
  /** Les trois rôles, ou `tous` seul. */
  consignes: Partial<Record<Role | 'tous', Consigne>>;
};
export type Boss = {
  id: string;
  nom: { fr: string; en: string };
  /** Indice dans `trajet.points`, ou null. */
  point: number | null;
  /** `fichier` : recadrage sous public/cartes/ (« salles/… »), null sans carte ; `salle` null si aucune source ne situe le boss. */
  salle: { carte: string | null; x: number; y: number; cote: number; fichier: string | null } | null;
  /** Une seule partie sans titre quand la fiche donne `phases`. */
  parties: { titre: string | null; phases: PhaseInstance[] }[];
};
export type EtapeDeblocage = { texte: string; fiab: Fiab } | { quete: Quete };
export type Difficulte = {
  cle: string;
  difficile: boolean;
  autre_instance: boolean;
  renforts: boolean;
  nom: { fr: string; en: string };
  niv: number;
  niv_sync: number;
  il: number;
  joueurs: number;
  carte: string | null;
  ouverture: Ouverture;
  deblocage: EtapeDeblocage[];
  trajet: { points: [number, number][]; consignes: Partial<Record<Role | 'tous', string>>; fiab: Fiab } | null;
  boss: Boss[];
};
export type Instance = {
  slug: string;
  type: 'donjon' | 'defi' | 'raid';
  nom: { fr: string; en: string };
  ext: number;
  extension: string;
  niv: number;
  patch: string;
  maj: string;
  brouillon: boolean;
  difficultes: Difficulte[];
};

export const LIBELLE_TYPE: Record<Instance['type'], string> = { donjon: 'Donjon', defi: 'Défi', raid: 'Raid' };
export const LIBELLE_DIFFICULTE: Record<string, string> = {
  normal: 'Normal',
  brutal: 'Brutal',
  extreme: 'Extrême',
  irreel: 'Irréel',
  sadique: 'Sadique',
};

/**
 * Instances à construire : celles en brouillon seulement si `brouillons` (process.env.JOBS_BROUILLONS) vaut « 1 ».
 * Même règle que les jobs (maitrise.ts) ; instances.json contient toujours toutes les fiches.
 */
export function instancesVisibles<T extends { brouillon: boolean }>(liste: T[], brouillons: string | undefined): T[] {
  return liste.filter((i) => !i.brouillon || brouillons === '1');
}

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

/** Majuscule initiale, pour l'affichage (les données gardent la casse du jeu). */
export function majuscule(t: string): string {
  return t.charAt(0).toUpperCase() + t.slice(1);
}

/** Le nom anglais à afficher à côté du français, ou null s'il est vide ou le même, à la casse près. */
export function nomAnglais(nom: { fr: string; en: string }): string | null {
  return nom.en && nom.en.localeCompare(nom.fr, 'fr', { sensitivity: 'accent' }) !== 0 ? nom.en : null;
}
