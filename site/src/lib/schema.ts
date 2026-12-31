// Dessin d'un schéma de phase : SVG pur (pourcentages, viewBox 0 0 100 100), sans Astro.
export type Role = 'tank' | 'soin' | 'dps';
/** Les trois équipes d'un raid en alliance. */
export type Equipe = 'A' | 'B' | 'C';
export const EQUIPES: Equipe[] = ['A', 'B', 'C'];

export type Danger =
  | { forme: 'cercle'; x: number; y: number; r: number }
  | { forme: 'cone'; x: number; y: number; angle: number; ouverture: number; rayon: number }
  | { forme: 'bande'; x1: number; y1: number; x2: number; y2: number; largeur: number }
  | { forme: 'anneau'; x: number; y: number; r_int: number; r_ext: number };

export interface Schema {
  boss?: { x: number; y: number };
  dangers?: Danger[];
  surs?: { x: number; y: number; r: number }[];
  objets?: { x: number; y: number; etiquette: string }[];
  fleches?: [number, number, number, number][];
  roles?: Partial<Record<Role, [number, number][]>>;
  /** Places des équipes d'une alliance : des losanges, pour ne pas les prendre pour des rôles (ronds). */
  equipes?: Partial<Record<Equipe, [number, number][]>>;
}

const LETTRES: Record<Role, string> = { tank: 'T', soin: 'S', dps: 'D' };
const R_BOSS = 6.5;
const R_JETON = 4.5;
const DEMI_OBJET = 3.5;
const DEMI_EQUIPE = 5.5;
// Couronne du repère de boss en alliance, autour de (0, 0) : la lettre « B » y désignerait l'équipe B.
const COURONNE = 'M-3.4 2.6 L-3.4 -2.2 L-1.6 -0.2 L0 -3 L1.6 -0.2 L3.4 -2.2 L3.4 2.6 Z';

const n = (v: number): string => String(Number(v.toFixed(2)));

const echapper = (t: string): string =>
  t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

/** Point à `rayon` de (x, y), dans la direction `angle` (0 = nord, sens horaire, en degrés). */
function point(x: number, y: number, angle: number, rayon: number): string {
  const a = (angle * Math.PI) / 180;
  return `${n(x + rayon * Math.sin(a))} ${n(y - rayon * Math.cos(a))}`;
}

export function cheminCone(d: { x: number; y: number; angle: number; ouverture: number; rayon: number }): string {
  const grand = d.ouverture > 180 ? 1 : 0;
  return (
    `M${n(d.x)} ${n(d.y)} L${point(d.x, d.y, d.angle - d.ouverture / 2, d.rayon)} ` +
    `A${n(d.rayon)} ${n(d.rayon)} 0 ${grand} 1 ${point(d.x, d.y, d.angle + d.ouverture / 2, d.rayon)} Z`
  );
}

function cercleChemin(x: number, y: number, r: number): string {
  return `M${n(x - r)} ${n(y)} A${n(r)} ${n(r)} 0 1 1 ${n(x + r)} ${n(y)} A${n(r)} ${n(r)} 0 1 1 ${n(x - r)} ${n(y)} Z`;
}

function dessinerDanger(d: Danger): string {
  switch (d.forme) {
    case 'cercle':
      return `<circle class="schema-danger" cx="${n(d.x)}" cy="${n(d.y)}" r="${n(d.r)}"/>`;
    case 'cone':
      return `<path class="schema-danger" d="${cheminCone(d)}"/>`;
    case 'bande': {
      const dx = d.x2 - d.x1;
      const dy = d.y2 - d.y1;
      const long = Math.hypot(dx, dy) || 1;
      const nx = (-dy / long) * (d.largeur / 2);
      const ny = (dx / long) * (d.largeur / 2);
      const p = (x: number, y: number) => `${n(x)} ${n(y)}`;
      return (
        `<path class="schema-danger" d="M${p(d.x1 + nx, d.y1 + ny)} L${p(d.x2 + nx, d.y2 + ny)} ` +
        `L${p(d.x2 - nx, d.y2 - ny)} L${p(d.x1 - nx, d.y1 - ny)} Z"/>`
      );
    }
    case 'anneau':
      return `<path class="schema-danger" fill-rule="evenodd" d="${cercleChemin(d.x, d.y, d.r_ext)} ${cercleChemin(d.x, d.y, d.r_int)}"/>`;
  }
}

/** Trait de (x1, y1) à (x2, y2) avec une pointe ouverte au bout. */
function dessinerFleche([x1, y1, x2, y2]: [number, number, number, number]): string {
  const cap = (Math.atan2(x2 - x1, -(y2 - y1)) * 180) / Math.PI;
  const tete = (a: number) => `L${point(x2, y2, a, 2.5)}`;
  return `<path class="schema-fleche" d="M${n(x1)} ${n(y1)} L${n(x2)} ${n(y2)} ${tete(cap + 155)} M${n(x2)} ${n(y2)} ${tete(cap - 155)}"/>`;
}

/**
 * `alliance` : la mission compte plusieurs équipes. Le boss porte alors une couronne au lieu de la lettre « B »,
 * que rien ne distinguerait de l'équipe B.
 */
export function svgSchema(s: Schema, o: { fond: string | null; alt: string; alliance?: boolean }): string {
  const fond = o.fond
    ? `<image href="${echapper(o.fond)}" width="100" height="100" preserveAspectRatio="none"/>`
    : '<rect class="schema-sans-fond" width="100" height="100"/>';
  const dangers = (s.dangers ?? []).map(dessinerDanger).join('');
  const surs = (s.surs ?? [])
    .map((z) => `<circle class="schema-sur" cx="${n(z.x)}" cy="${n(z.y)}" r="${n(z.r)}"/>`)
    .join('');
  const objets = (s.objets ?? [])
    .map(
      (b) =>
        `<rect class="schema-objet" x="${n(b.x - DEMI_OBJET)}" y="${n(b.y - DEMI_OBJET)}" width="${DEMI_OBJET * 2}" height="${DEMI_OBJET * 2}" rx="1"/>` +
        `<text class="schema-etiquette" x="${n(b.x)}" y="${n(b.y + DEMI_OBJET + 3)}">${echapper(b.etiquette)}</text>`,
    )
    .join('');
  const fleches = (s.fleches ?? []).map(dessinerFleche).join('');
  const boss = s.boss
    ? `<circle class="schema-boss" cx="${n(s.boss.x)}" cy="${n(s.boss.y)}" r="${R_BOSS}"/>` +
      (o.alliance
        ? `<path class="schema-couronne" transform="translate(${n(s.boss.x)} ${n(s.boss.y)})" d="${COURONNE}"/>`
        : `<text class="schema-lettre schema-lettre-boss" x="${n(s.boss.x)}" y="${n(s.boss.y)}">B</text>`)
    : '';
  const equipes = EQUIPES.flatMap((e) =>
    (s.equipes?.[e] ?? []).map(
      ([x, y]) =>
        `<g class="repere-equipe" data-equipe="${e}">` +
        `<path d="M${n(x)} ${n(y - DEMI_EQUIPE)} L${n(x + DEMI_EQUIPE)} ${n(y)} L${n(x)} ${n(y + DEMI_EQUIPE)} L${n(x - DEMI_EQUIPE)} ${n(y)} Z"/>` +
        `<text class="schema-lettre" x="${n(x)}" y="${n(y)}">${e}</text></g>`,
    ),
  ).join('');
  const jetons = (Object.keys(LETTRES) as Role[])
    .flatMap((r) =>
      (s.roles?.[r] ?? []).map(
        ([x, y]) =>
          `<g class="jeton" data-role="${r}"><circle cx="${n(x)}" cy="${n(y)}" r="${R_JETON}"/>` +
          `<text class="schema-lettre" x="${n(x)}" y="${n(y)}">${LETTRES[r]}</text></g>`,
      ),
    )
    .join('');
  return (
    `<svg class="schema" viewBox="0 0 100 100" role="img" aria-label="${echapper(o.alt)}">` +
    fond + dangers + surs + objets + fleches + boss + equipes + jetons +
    '</svg>'
  );
}
