// Calculs de la page des montures et mascottes : fonctions pures, sans accès au navigateur ni au disque.
// La portée du joueur (niveau, chapitre) est passée en fonction par le script de la page.

export type Exigence = { niv: number; ch: number; essai: boolean };
export type Entree = {
  id: string;
  type: 'monture' | 'mascotte';
  fr: string;
  en: string;
  famille: string;
  palier: number;
  cout: { n: number; monnaie: string } | null;
  exigence: Exigence | null;
  spoiler: boolean;
  /** Étiquette de fiabilité de la note : une entrée « ? » n'est jamais proposée. */
  fiab: string;
};
export type Type = 'tous' | 'monture' | 'mascotte';
export type Filtre = { texte: string; manquantes: boolean; type: Type; famille: string; seul: boolean };

export function sansAccent(s: string): string {
  return s
    .normalize('NFD')
    .replace(/\p{Diacritic}/gu, '')
    .toLowerCase()
    .replace(/œ/g, 'oe')
    .replace(/æ/g, 'ae')
    .trim();
}

const duType = (e: Entree, type: Type) => type === 'tous' || e.type === type;
const nom = (a: Entree, b: Entree) => a.fr.localeCompare(b.fr, 'fr');
const cout = (e: Entree) => e.cout?.n ?? 0;
const sure = (e: Entree) => e.fiab !== '?';

export function aProposer(
  entrees: Entree[],
  faits: Set<string>,
  portee: (e: Exigence) => boolean,
  type: Type,
  max = 10,
): Entree[] {
  return entrees
    .filter((e) => duType(e, type) && !faits.has(e.id) && sure(e) && e.palier <= 2 && e.exigence !== null && portee(e.exigence))
    .sort((a, b) => a.palier - b.palier || cout(a) - cout(b) || nom(a, b))
    .slice(0, max);
}

export function comptes(entrees: Entree[], faits: Set<string>, type: Type): Map<string, { fait: number; total: number }> {
  const m = new Map<string, { fait: number; total: number }>();
  for (const e of entrees) {
    if (!duType(e, type)) continue;
    const c = m.get(e.famille) ?? { fait: 0, total: 0 };
    c.total += 1;
    if (faits.has(e.id)) c.fait += 1;
    m.set(e.famille, c);
  }
  return m;
}

export function prochaine(
  entrees: Entree[],
  faits: Set<string>,
  portee: (e: Exigence) => boolean,
  famille: string,
  type: Type,
): Entree | null {
  const l = entrees
    .filter(
      (e) =>
        e.famille === famille && duType(e, type) && !faits.has(e.id) && sure(e) && e.palier <= 3 &&
        e.exigence !== null && portee(e.exigence),
    )
    .sort((a, b) => cout(a) - cout(b) || nom(a, b));
  return l[0] ?? null;
}

export function filtrer(entrees: Entree[], f: Filtre, faits: Set<string>): Entree[] {
  const t = sansAccent(f.texte);
  return entrees.filter(
    (e) =>
      duType(e, f.type) &&
      (!f.manquantes || !faits.has(e.id)) &&
      (f.famille === '' || e.famille === f.famille) &&
      (!f.seul || e.palier <= 3) &&
      (t === '' || sansAccent(e.fr).includes(t) || sansAccent(e.en).includes(t)),
  );
}

export function trier(entrees: Entree[], cle: 'palier' | 'nom' | 'famille'): Entree[] {
  const copie = [...entrees];
  if (cle === 'nom') return copie.sort(nom);
  if (cle === 'palier') return copie.sort((a, b) => a.palier - b.palier || nom(a, b));
  return copie.sort((a, b) => a.famille.localeCompare(b.famille, 'fr') || nom(a, b));
}

export function masquee(e: Entree, chapitre: number): boolean {
  return e.spoiler && (e.exigence === null || e.exigence.ch > chapitre);
}

export function prix(c: { n: number; monnaie: string }): string {
  return `${c.n.toLocaleString('fr-FR')} ${c.monnaie}`;
}
