// Libellés des chapitres de l'épopée, partagés par le rendu statique et le navigateur.
// Un joueur repère un chapitre par son extension et sa partie, pas par un numéro.
import chapitres from '../data/chapitres.json';

const parId = new Map(chapitres.map((c) => [c.id, c]));

/** « Endwalker, histoire principale », « Heavensward, suite 1 ». */
export function libelleChapitre(id: number): string {
  const c = parId.get(id);
  return c ? `${c.extension}, ${c.partie}` : '';
}

/** Nom officiel du chapitre, à afficher en second. */
export function nomOfficiel(id: number): string {
  return parId.get(id)?.nom ?? '';
}

export function niveauxChapitre(id: number): string {
  const c = parId.get(id);
  if (!c) return '';
  return c.niv_min === c.niv_max ? `niv. ${c.niv_min}` : `niv. ${c.niv_min} à ${c.niv_max}`;
}
