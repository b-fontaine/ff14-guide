// Aides côté serveur (rendu statique) : chemins, libellés, données.
import meta from '../data/meta.json';
import chapitres from '../data/chapitres.json';
import parcours from '../data/parcours.json';
import jobs from '../data/jobs.json';
import vol from '../data/vol.json';
import guides from '../data/guides.json';
import collections from '../data/collections.json';
import cartes from '../data/cartes.json';
import cesoir from '../data/cesoir.json';
import equipement from '../data/equipement.json';
import { rolesVisibles } from './equipement';
import donneesInstances from '../data/instances.json';
import { instancesVisibles, type Instance } from './instances';
import { marques } from './noms';
import { existsSync } from 'node:fs';
import { join } from 'node:path';

// Typé à la main : tant que instances.json est vide, le type déduit du fichier serait `never`.
// Les fiches en brouillon ne sont construites qu'avec JOBS_BROUILLONS=1 (jamais envoyé au navigateur).
const instances = instancesVisibles(donneesInstances as unknown as Instance[], process.env.JOBS_BROUILLONS);

export { meta, chapitres, parcours, jobs, vol, guides, collections, cesoir, equipement, instances };
export type { Instance };

/** Noms à masquer dans les pages : ceux que marquent les fiches construites (lib/noms.ts). */
export const MARQUES = marques(instances, meta.extensions);

/**
 * Vrai quand la construction doit aussi produire les rôles de la rubrique Équipement en brouillon
 * (EQUIPEMENT_BROUILLONS=1 : développement, contrôles, aperçus ; jamais la publication). Lu à la construction
 * seulement, comme BROUILLONS (lib/maitrise.ts) pour les jobs.
 */
export const EQUIPEMENT_BROUILLONS: boolean = process.env.EQUIPEMENT_BROUILLONS === '1';

export type RoleEquipement = (typeof equipement.roles)[keyof typeof equipement.roles];

/** Les rôles de la rubrique Équipement que cette construction publie : la seule règle, pour toutes les pages. */
export function rolesEquipement(): [string, RoleEquipement][] {
  return rolesVisibles(equipement.roles as Record<string, RoleEquipement>, EQUIPEMENT_BROUILLONS);
}

export type Quete = (typeof parcours.items)[number]['quetes'][number] & { epopee?: boolean };
export type Item = (typeof parcours.items)[number];
export type Job = (typeof jobs)[number];
export type Zone = (typeof vol)[number];
export type Guide = (typeof guides)[number];
export type EntreeCollection = (typeof collections.entrees)[number];
export type FamilleCollection = (typeof collections.familles)[number];

export const NOM_SITE = 'Une heure en Éorzéa';

/** Préfixe un chemin interne avec la base du site (racine ou sous-chemin). */
export function u(chemin = ''): string {
  const base = import.meta.env.BASE_URL.endsWith('/') ? import.meta.env.BASE_URL : import.meta.env.BASE_URL + '/';
  return base + chemin.replace(/^\/+/, '');
}

export const PRIORITES = {
  epopee: { titre: "Exigé par l'épopée", court: 'Épopée', intro: "Rare, mais bloquant : l'histoire principale vous demandera de l'avoir fait." },
  essentiel: { titre: 'Essentiel', court: 'Essentiel', intro: 'À ouvrir dès que possible.' },
  utile: { titre: 'Utile', court: 'Utile', intro: 'Pratique ou plaisant, à faire quand vous avez un moment.' },
  facultatif: { titre: 'Facultatif', court: 'Facultatif', intro: 'Pour plus tard, si le cœur vous en dit.' },
} as const;
export type Priorite = keyof typeof PRIORITES;
export const ORDRE_PRIORITES = Object.keys(PRIORITES) as Priorite[];

export const ROLES: Record<string, { titre: string; note: string }> = {
  tank: { titre: 'Tank', note: 'roles/tank/carrefour' },
  soigneur: { titre: 'Soigneur', note: 'roles/soigneur/carrefour' },
  'dps-melee': { titre: 'DPS de mêlée', note: 'roles/dps-melee/carrefour' },
  'dps-distance-physique': { titre: 'DPS à distance physique', note: 'roles/dps-distance-physique/carrefour' },
  'dps-magique': { titre: 'DPS magique', note: 'roles/dps-magique/carrefour' },
};

export const chapitreParId = new Map(chapitres.map((c) => [c.id, c]));

export function nomChapitre(id: number): string {
  const c = chapitreParId.get(id);
  return c ? `${c.id}. ${c.nom}` : '';
}

const MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'];
export function dateFr(iso: string): string {
  const [a, m, j] = iso.split('-').map(Number);
  return `${j === 1 ? '1er' : j} ${MOIS[m - 1]} ${a}`;
}

export function coords(x: number | null | undefined, y: number | null | undefined): string | null {
  if (x == null || y == null) return null;
  return `X: ${x.toFixed(1)} Y: ${y.toFixed(1)}`;
}

/** Prépare le HTML d'une note : liens internes sous la base, retours à la ligne conservés. */
export function htmlNote(html: string): string {
  return html
    .replace(/href="\/notes\//g, `href="${u('notes/')}`)
    .replace(/<p>([\s\S]*?)<\/p>/g, (_m, corps: string) => `<p>${corps.trim().replace(/\n/g, '<br>\n')}</p>`)
    .replace(
      /<span class="fiab" data-f="([ORVM?])">[ORVM?]<\/span>/g,
      (_m, f: string) =>
        `<span class="fiab" data-f="${f}" title="${LIBELLE_FIAB[f]}"><span aria-hidden="true">${f}</span><span class="visuellement-cache">(fiabilité : ${LIBELLE_FIAB[f].toLowerCase()})</span></span>`,
    )
    .replace(/<table>/g, '<div class="table-defile" tabindex="0" role="region" aria-label="Tableau"><table>')
    .replace(/<\/table>/g, '</table></div>');
}

export function titreSujet(sujet: string): string {
  const c = guides.find((g) => g.sujet === sujet && g.carrefour);
  return (c?.titre ?? sujet).replace(/\s+—\s+(carrefour|sommaire)$/i, '');
}

export const guideParResume = new Map(guides.map((g) => [g.resume, g]));

export const DOMAINES: Record<string, string> = {
  guides: 'Guides par situation',
  roles: 'Rôles et combat',
  glossaire: 'Vocabulaire',
};

export const LIBELLE_FIAB: Record<string, string> = {
  O: 'Source officielle',
  R: 'Source tierce de référence',
  V: 'Recoupé par deux sources',
  M: 'Non revérifié',
  '?': 'Incertain',
};

/** Un repère posé sur une carte, en pourcentage de l'image. `fait` : valeur `data-fait` de la case liée. */
export type PointCarte = { px: number; py: number; nom: string; n?: number; fait?: string; xy?: string };

const CARTES = cartes as Record<string, { fichier: string; lieu: string }>;

/** Vrai si la carte est connue et son image présente dans public/cartes/ à la construction. */
export function cartePrete(id: string | null | undefined): boolean {
  if (!id || !(id in CARTES)) return false;
  return existsSync(join(process.cwd(), 'public', 'cartes', CARTES[id].fichier));
}

export function urlCarte(id: string): string {
  return u('cartes/' + CARTES[id].fichier);
}

/** Adresse du recadrage d'une salle, ou null si le fichier manque dans public/cartes/ à la construction. */
export function urlSalle(fichier: string): string | null {
  return existsSync(join(process.cwd(), 'public', 'cartes', fichier)) ? u('cartes/' + fichier) : null;
}
