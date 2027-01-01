// Noms qui dévoilent l'histoire : les affiche ou les masque, selon le choix du joueur pour la fiche, sinon son profil.
// La page arrive masquée (lib/noms.ts) ; ce script ne fait que montrer. Un clone d'un nom masqué suit la même règle.
import { CLE_NOMS, EVT_NOMS, basculer, libelleBascule, lireChoix, nomsAffiches, type Choix } from '../lib/noms';
import { EVT_MESSAGE, EVT_PROFIL, lireProfil } from '../lib/profil';

function lire(): Choix {
  try {
    return lireChoix(localStorage.getItem(CLE_NOMS));
  } catch {
    return {};
  }
}
let choix = lire();

const affiches = (slug: string, ch: number) => nomsAffiches(choix[slug], lireProfil(), ch);
const enfant = (el: HTMLElement, sel: string) => el.querySelector<HTMLElement>(`:scope > ${sel}`);

/** Les noms d'une fiche sont-ils montrés ? `el` porte data-nom (la fiche) et data-nom-ch (le chapitre à dépasser). */
export const nomsVisibles = (el: HTMLElement): boolean => affiches(el.dataset.nom!, Number(el.dataset.nomCh));

function rendre() {
  for (const el of document.querySelectorAll<HTMLElement>('.nom-cache[data-nom]')) {
    const visible = nomsVisibles(el);
    const neutre = enfant(el, '[data-nom-neutre]');
    // toggleAttribute : une étiquette de schéma est un élément SVG, sans propriété hidden.
    neutre?.toggleAttribute('hidden', visible);
    if (neutre instanceof HTMLButtonElement) neutre.disabled = false;
    enfant(el, '[data-nom-reel]')!.toggleAttribute('hidden', !visible);
  }
  for (const b of document.querySelectorAll<HTMLButtonElement>('[data-nom-bascule]')) {
    b.hidden = false;
    b.textContent = libelleBascule(nomsVisibles(b), b.dataset.nomPluriel !== undefined);
  }
  window.dispatchEvent(new Event(EVT_NOMS));
}

document.addEventListener('click', (e) => {
  const b = (e.target as HTMLElement).closest<HTMLElement>('[data-nom-bascule], [data-nom-afficher]');
  const porteur = b?.closest<HTMLElement>('[data-nom]');
  if (!b || !porteur) return;
  choix = basculer(choix, porteur.dataset.nom!, lireProfil(), Number(porteur.dataset.nomCh));
  try {
    localStorage.setItem(CLE_NOMS, JSON.stringify(choix));
  } catch {
    /* stockage indisponible : le choix vaut pour la page */
  }
  rendre();
  // Le bouton posé à la place du nom vient de disparaître : le focus passe au nom.
  if (b.hidden) {
    const reel = enfant(porteur, '[data-nom-reel]')!;
    reel.tabIndex = -1;
    reel.focus();
  }
  const message = nomsVisibles(porteur) ? 'Noms affichés pour cette fiche.' : 'Noms masqués pour cette fiche.';
  window.dispatchEvent(new CustomEvent(EVT_MESSAGE, { detail: message }));
});
window.addEventListener(EVT_PROFIL, rendre);
// Un autre onglet a changé un choix.
window.addEventListener('storage', (e) => {
  if (e.key !== null && e.key !== CLE_NOMS) return;
  choix = lire();
  rendre();
});
rendre();
