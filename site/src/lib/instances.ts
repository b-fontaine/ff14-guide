// État d'une page d'instance (difficulté, vue, rôle) et des pastilles du sommaire : fonctions pures, sans DOM ni stockage.
import type { Equipe, Role, Schema } from './schema.ts';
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
  /** Raid en alliance : ce que fait chaque équipe quand elle a une tâche propre ; null sinon. */
  equipes: Record<Equipe, Consigne> | null;
};
export type Boss = {
  id: string;
  nom: { fr: string; en: string };
  /** Rencontre sans boss (salle d'ennemis, passage à mécanique) : `nom` est alors celui du lieu. */
  passage: boolean;
  /** Le nom dévoile l'histoire : masqué jusqu'à ce que le joueur l'affiche ou ait passé le chapitre (lib/noms.ts). */
  revelateur: boolean;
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
  /** Effectif total, toutes équipes comprises. */
  joueurs: number;
  /** Nombre d'équipes d'après le jeu : 1 pour un contenu à 4 ou à 8, 3 pour un raid en alliance. */
  equipes: number;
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
  /** Le nom de la mission dévoile l'histoire : même règle que `revelateur` d'un boss. */
  titre_revelateur: boolean;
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

/** « 8 joueurs », ou « 24 joueurs (3 équipes de 8) » quand la mission en compte plusieurs et que le jeu donne leur effectif. */
export function effectif(d: { joueurs: number; equipes: number }): string {
  const base = `${d.joueurs} joueurs`;
  return d.equipes > 1 && d.joueurs > 0 && d.joueurs % d.equipes === 0 ? `${base} (${d.equipes} équipes de ${d.joueurs / d.equipes})` : base;
}

const LETTRES_PARTIES = 'abcdefgh';

/**
 * Libellé d'un onglet de la vue Rappel : « 2 · Nom » pour un boss d'un seul tenant. Quand il a plusieurs parties,
 * chaque onglet a son numéro (« 2a », « 2b »…) et le titre de sa partie, le premier précédé du nom du boss :
 * « 2a · Nom — Titre », « 2b · Titre ». Deux onglets ne portent ainsi ni le même numéro ni le même nom.
 */
export function libelleOnglet(o: { rang: number; partie: number; parties: number; nom: string; titre: string | null }): string {
  const nom = majuscule(o.nom);
  if (o.parties < 2) return `${o.rang} · ${nom}`;
  const numero = `${o.rang}${LETTRES_PARTIES[o.partie] ?? `.${o.partie + 1}`}`;
  const titre = o.titre ?? `Partie ${o.partie + 1}`;
  return `${numero} · ${o.partie === 0 && titre !== nom ? `${nom} — ${titre}` : titre}`;
}

/** Textes qui nomment une rencontre : un boss a « sa salle », un passage est un lieu. */
export function textesSalle(b: { nom: { fr: string }; passage: boolean; revelateur?: boolean }): { alt: string; legende: string } {
  return b.passage
    ? {
        alt: b.revelateur ? 'Ce passage sur la carte du jeu' : `Le passage « ${b.nom.fr} » sur la carte du jeu`,
        legende: 'Ce passage sur la carte du jeu, nord en haut. Il sert de fond aux schémas de ce passage.',
      }
    : {
        alt: `La salle de ${b.revelateur ? 'ce boss' : majuscule(b.nom.fr)} sur la carte du jeu`,
        legende: 'Sa salle sur la carte du jeu, nord en haut. Elle sert de fond aux schémas de ce boss.',
      };
}

/** Ce que la carte numérote (`reperes` d'entre eux y sont placés) : des boss, ou des étapes dès que la liste compte un passage. */
export function libelleReperes(reperes: number, boss: { passage: boolean }[]): string {
  if (!reperes) return '';
  return boss.some((b) => b.passage) ? `, ${reperes} étapes numérotées (boss et passages)` : `, ${reperes} boss numérotés`;
}

/**
 * Titre de l'onglet du navigateur pour la difficulté affichée : le nom de la première difficulté, par lequel le
 * titre commence, y est remplacé par celui de la difficulté choisie. Sans ce début, le titre est rendu tel quel.
 */
export function titrePage(titre: string, nomPremiere: string, nom: string): string {
  return nomPremiere && titre.startsWith(nomPremiere) ? nom + titre.slice(nomPremiere.length) : titre;
}
