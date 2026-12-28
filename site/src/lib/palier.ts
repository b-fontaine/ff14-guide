// Palier de niveau choisi pour un job (navigateur). Le choix est gardé par job dans localStorage.
import { lireProfil, EVT_PROFIL } from './profil';

// Même liste que PALIERS de maitrise.ts, qui ne peut pas être importé ici (il lit le disque).
const PALIERS = [50, 60, 70, 80, 90, 100];
const cle = (job: string) => `ff14g:palier:${job}`;

/** Plus haut palier inférieur ou égal au niveau ; 50 sous 50 ; 100 sans niveau. */
export function palierPourNiveau(niveau: number | null): number {
  if (niveau === null) return 100;
  return PALIERS.filter((p) => p <= niveau).pop() ?? 50;
}

function choixGarde(job: string): number | null {
  try {
    const v = Number(localStorage.getItem(cle(job)));
    return PALIERS.includes(v) ? v : null;
  } catch {
    return null;
  }
}

/** Choix du joueur, sinon palier de son niveau, sinon 100 (profil jamais réglé, ou stockage indisponible). */
export function lirePalier(job: string): number {
  const garde = choixGarde(job);
  if (garde !== null) return garde;
  try {
    const p = lireProfil();
    return p.regle ? palierPourNiveau(p.niveau) : 100;
  } catch {
    return 100;
  }
}

export function choisirPalier(job: string, palier: number): void {
  try {
    localStorage.setItem(cle(job), String(palier));
  } catch {
    /* stockage indisponible : le choix vaut pour la page */
  }
}

/**
 * Branche le sélecteur : pose `data-palier-actif` sur la racine, cache les sections `[data-palier]` des autres
 * paliers, met `aria-pressed` sur les boutons `[data-palier-bouton]` et écoute leurs clics.
 */
export function brancherPaliers(racine: HTMLElement, job: string, apresChangement?: () => void): void {
  const boutons = [...racine.querySelectorAll<HTMLButtonElement>('[data-palier-bouton]')];
  const appliquer = (palier: number) => {
    racine.dataset.palierActif = String(palier);
    for (const s of racine.querySelectorAll<HTMLElement>('[data-palier]')) s.hidden = Number(s.dataset.palier) !== palier;
    for (const b of boutons) b.setAttribute('aria-pressed', String(Number(b.dataset.palierBouton) === palier));
  };
  for (const zone of racine.querySelectorAll<HTMLElement>('[data-paliers]')) zone.hidden = false;
  appliquer(lirePalier(job));
  apresChangement?.();
  for (const b of boutons) {
    b.addEventListener('click', () => {
      const palier = Number(b.dataset.palierBouton);
      choisirPalier(job, palier);
      appliquer(palier);
      apresChangement?.();
    });
  }
  // Le profil change (autre onglet, formulaire) : sans choix manuel, le palier suit le niveau.
  window.addEventListener(EVT_PROFIL, () => {
    appliquer(lirePalier(job));
    apresChangement?.();
  });
}
