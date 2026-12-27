// Ajustement du texte à la place disponible (aide-mémoire plein écran).

/**
 * Pose sur `zone` la variable CSS `--z` la plus grande, entre `min` et `max`, pour laquelle ni `scene` ni aucune
 * `.boite` de `zone` ne déborde. Recherche par dichotomie en 12 pas ; rend la valeur posée.
 */
export function ajuster(zone: HTMLElement, scene: HTMLElement, min = 0.5, max = 2.5): number {
  const deborde = () =>
    scene.scrollHeight > scene.clientHeight + 1 ||
    scene.scrollWidth > scene.clientWidth + 1 ||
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
