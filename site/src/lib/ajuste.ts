// Ajustement du texte à la place disponible (aide-mémoire plein écran).

/**
 * Pose sur `zone` la variable CSS `--z` la plus grande, entre `min` et `max`, pour laquelle ni la zone ni aucune de ses
 * `.boite` ne déborde (seul ce que `--z` fait varier est testé). Recherche par dichotomie en 12 pas ; rend la valeur posée.
 */
export function ajuster(zone: HTMLElement, min = 0.5, max = 2.5): number {
  const deborde = () =>
    zone.scrollHeight > zone.clientHeight + 1 ||
    zone.scrollWidth > zone.clientWidth + 1 ||
    [...zone.querySelectorAll<HTMLElement>('.boite')].some((b) => b.scrollHeight > b.clientHeight + 1 || b.scrollWidth > b.clientWidth + 1);
  let bas = min;
  let haut = max;
  for (let i = 0; i < 12; i++) {
    const milieu = (bas + haut) / 2;
    zone.style.setProperty('--z', String(milieu));
    if (deborde()) haut = milieu;
    else bas = milieu;
  }
  zone.style.setProperty('--z', String(bas));
  return bas;
}

/** Plus petite taille de police (px) d'un texte visible sous `racine` ; avec `filtre`, des seuls textes contenus dans un élément qui y répond. */
export function plusPetiteTaille(racine: HTMLElement, filtre?: string): number {
  let min = Infinity;
  const marcheur = document.createTreeWalker(racine, NodeFilter.SHOW_TEXT);
  for (let n = marcheur.nextNode(); n; n = marcheur.nextNode()) {
    const el = n.parentElement;
    if (!el || !n.textContent?.trim() || !el.getClientRects().length) continue;
    if (filtre && !el.closest(filtre)) continue;
    min = Math.min(min, parseFloat(getComputedStyle(el).fontSize));
  }
  return min;
}
