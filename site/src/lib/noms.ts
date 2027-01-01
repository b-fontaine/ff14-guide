// Noms d'instance, de boss et de quête qui dévoilent l'histoire : ce qui est masqué, où, et quand on le montre.
// Fonctions pures, sans DOM ni stockage. `masquerPage` est appelée à la construction (src/middleware.ts), le reste par
// les pages et par scripts/noms.ts. Une fiche marque ses noms avec `titre_revelateur` et `revelateur`
// (tools/instances/README.md, « Noms qui dévoilent l'histoire »).
import { LIBELLE_TYPE, type Instance } from './instances.ts';

export const CLE_NOMS = 'ff14g:noms-affiches';
/** Émis sur window quand les noms d'une fiche viennent d'être affichés ou masqués. */
export const EVT_NOMS = 'ff14g:noms';

/** Remplace un nom cité au milieu d'un texte ; un texte qui n'est que le nom prend le libellé de sa marque. */
const DANS_UN_TEXTE = '[nom masqué]';

// --- Affiché ou masqué

/** Choix du joueur par fiche ; une fiche absente suit le profil. */
export type Choix = Record<string, boolean>;
type Avancee = { chapitre: number; regle: boolean };

/**
 * Le choix du joueur d'abord ; sinon, affiché quand un profil réglé a dépassé le chapitre. `profil.chapitre` est le
 * chapitre en cours : y être ne suffit pas. Un chapitre inconnu (0) n'affiche jamais rien d'office.
 */
export function nomsAffiches(choix: boolean | undefined, p: Avancee, chapitre: number): boolean {
  return choix ?? (p.regle && chapitre > 0 && p.chapitre > chapitre);
}

/** Seul un écart avec le profil est retenu : revenir à ce que dit le profil efface le choix. */
export function basculer(choix: Choix, slug: string, p: Avancee, chapitre: number): Choix {
  const { [slug]: actuel, ...autres } = choix;
  const voulu = !nomsAffiches(actuel, p, chapitre);
  return voulu === nomsAffiches(undefined, p, chapitre) ? autres : { ...autres, [slug]: voulu };
}

export function lireChoix(stocke: string | null): Choix {
  try {
    const v: unknown = JSON.parse(stocke ?? '{}');
    if (typeof v !== 'object' || v === null || Array.isArray(v)) return {};
    return Object.fromEntries(Object.entries(v).filter((e): e is [string, boolean] => typeof e[1] === 'boolean'));
  } catch {
    return {};
  }
}

export function libelleBascule(affiches: boolean, plusieurs: boolean): string {
  return `${affiches ? 'Masquer' : 'Afficher'} ${plusieurs ? 'les noms' : 'le nom'}`;
}

// --- Libellés neutres

export function libelleTitre(i: Pick<Instance, 'type' | 'niv'>): string {
  return `${LIBELLE_TYPE[i.type]} de niveau ${i.niv} (nom masqué)`;
}

/** « Premier boss », « Boss 2 », « Dernier boss » : la place d'un boss, sans compter les passages. */
export function libelleBoss(liste: { passage: boolean }[], i: number): string {
  if (liste[i].passage) return 'Passage';
  const total = liste.filter((b) => !b.passage).length;
  const rang = liste.slice(0, i + 1).filter((b) => !b.passage).length;
  if (total === 1) return 'Boss';
  return rang === total ? 'Dernier boss' : rang === 1 ? 'Premier boss' : `Boss ${rang}`;
}

/** Le chapitre à dépasser : celui que demande la première difficulté, la rencontre telle que l'histoire la donne. */
export function chapitreRevelateur(i: Pick<Instance, 'difficultes'>): number {
  return i.difficultes[0].ouverture.chapitre;
}

/** Nombre de noms que le bouton de la page d'une fiche affiche (titre et boss marqués). */
export function nombreDeNoms(i: Pick<Instance, 'titre_revelateur' | 'difficultes'>): number {
  const boss = new Set(i.difficultes.flatMap((d) => d.boss.filter((b) => b.revelateur).map((b) => b.nom.fr)));
  return boss.size + (i.titre_revelateur ? 1 : 0);
}

// --- Marques : les noms à masquer, avec la fiche qui les marque

/** `commun` : un seul mot sans majuscule, qui peut être un mot ordinaire (« gardien ») hors de la page de sa fiche. */
export type Marque = { slug: string; ch: number; libelle: string; nom: string; quete: boolean; commun: boolean };

/**
 * Un titre marqué emporte le nom de la mission dans chaque difficulté et celui des quêtes qui la débloquent, sauf
 * `ordinaires` : la quête qui ouvre une extension en porte le nom, qui est partout. Un nom marqué par plusieurs fiches
 * donne une marque par fiche ; `marquesDeLaPage` choisit.
 */
export function marques(instances: Instance[], ordinaires: string[] = []): Marque[] {
  const vues = new Map<string, Marque>();
  for (const i of instances) {
    const fiche = { slug: i.slug, ch: chapitreRevelateur(i) };
    const marquer = (noms: { fr: string; en: string }, libelle: string, quete = false) => {
      for (const n of [noms.fr, noms.en]) {
        // Le nom d'une quête, cherché entre guillemets, garde son article.
        const nom = quete ? n : n && sansArticle(n);
        const cle = `${i.slug} ${nom}`;
        if (nom && !vues.has(cle) && !(quete && ordinaires.includes(nom))) vues.set(cle, { ...fiche, libelle, nom, quete, commun: !quete && !/\s/.test(nom) && nom === nom.toLowerCase() });
      }
    };
    for (const d of i.difficultes) {
      if (i.titre_revelateur) marquer(d.nom, libelleTitre(i));
      for (const b of d.boss) if (b.revelateur) marquer(b.nom, `${b.passage ? 'Passage' : 'Boss'} (nom masqué)`);
    }
    if (i.titre_revelateur) {
      for (const e of i.difficultes.flatMap((d) => d.deblocage)) if ('quete' in e) marquer(e.quete, 'Quête (nom masqué)', true);
    }
  }
  // Le plus long d'abord : un nom de mission qui contient celui d'un boss est masqué en entier.
  return [...vues.values()].sort((a, b) => b.nom.length - a.nom.length);
}

/**
 * Les marques à appliquer à une page, une par nom : celle de la fiche dans sa propre page, ailleurs celle du chapitre
 * le plus tardif (0, inconnu, passe après tous). Un nom commun n'est cherché que dans la page de sa fiche.
 */
export function marquesDeLaPage(liste: Marque[], chemin: string): Marque[] {
  const ici = (m: Marque) => chemin.includes(`/instances/${m.slug}/`);
  const poids = (m: Marque) => (ici(m) ? Infinity : m.ch || Number.MAX_SAFE_INTEGER);
  const parNom = new Map<string, Marque>();
  for (const m of liste) {
    if (m.commun && !ici(m)) continue;
    const retenue = parNom.get(m.nom);
    if (!retenue || poids(m) > poids(retenue)) parNom.set(m.nom, m);
  }
  return [...parNom.values()].sort((a, b) => b.nom.length - a.nom.length);
}

/** Le nom sans son article ni la difficulté entre parenthèses, que les textes ne reprennent pas toujours. */
function sansArticle(nom: string): string {
  return nom.replace(/\s*\([^)]*\)$/, '').replace(/^(?:l['’]|les? |la |the )/i, '');
}

// Les motifs servent sur du texte simple comme sur du HTML, où Astro écrit « ' », « " » et « & » en entités.
const APOSTROPHE = "(?:['’]|&#39;)";
const ESPACE = '(?:\\s|&nbsp;)+';
const ARTICLE = new RegExp(`^(?:l${APOSTROPHE}|(?:les?|la|the)\\s+)`, 'i');
const OUVRANT = '(?<=(?:[«“"(]|&#34;|&quot;)(?:\\s|&nbsp;)*)';
const FERMANT = '(?=(?:\\s|&nbsp;)*(?:[»”")]|&#34;|&quot;))';

function motifNom(nom: string): string {
  const corps = nom
    .replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
    .replace(/&/g, '&(?:amp;|#38;)?')
    .replace(/['’]/g, APOSTROPHE)
    .replace(/[-–—]/g, '[-–—]')
    .replace(/\s+/g, ESPACE);
  // « reine Untel » ou « Reine Untel » : l'initiale varie avec la phrase. Un nom d'un seul mot écrit avec une majuscule
  // la garde : « Aire » n'est pas « une aire ».
  const c = nom[0];
  const [bas, haut] = [c.toLowerCase(), c.toUpperCase()];
  return bas !== haut && (c === bas || /\s/.test(nom)) ? `[${bas}${haut}]${corps.slice(1)}` : corps;
}

type Recherche = { partout: RegExp; seuls: RegExp };
const recherches = new WeakMap<Marque[], Recherche>();

function recherche(liste: Marque[]): Recherche {
  let r = recherches.get(liste);
  if (!r) {
    const un = (m: Marque) => `(${motifNom(m.nom)})`;
    const bornes = (m: Marque) => (m.quete ? `${OUVRANT}${un(m)}${FERMANT}` : `(?<![\\p{L}\\p{N}])${un(m)}(?![\\p{L}\\p{N}])`);
    r = {
      partout: new RegExp(liste.map(bornes).join('|'), 'gu'),
      seuls: new RegExp(`^(?:${liste.map(un).join('|')})$`, 'u'),
    };
    recherches.set(liste, r);
  }
  return r;
}

/** Remplace chaque nom marqué de `texte` ; `entier` : le texte n'est que ce nom (article et espaces autour admis). */
function remplacer(texte: string, liste: Marque[], rendre: (m: Marque, nom: string, entier: boolean) => string): string {
  const { seuls, partout } = recherche(liste);
  const coeur = texte.trim();
  const t = seuls.exec(coeur) ?? seuls.exec(coeur.replace(ARTICLE, ''));
  const marque = (groupes: (string | undefined)[]) => liste[groupes.findIndex((g) => g !== undefined)];
  if (t) {
    const debut = texte.indexOf(coeur);
    return texte.slice(0, debut) + rendre(marque(t.slice(1)), coeur, true) + texte.slice(debut + coeur.length);
  }
  return texte.replace(partout, (nom: string, ...reste: unknown[]) => rendre(marque(reste.slice(0, liste.length) as string[]), nom, false));
}

/** Pour un attribut, un titre d'onglet, une donnée de script : le libellé à la place du nom, sans retour possible. */
export function neutraliser(texte: string, liste: Marque[]): string {
  if (!liste.length) return texte;
  return remplacer(texte, liste, (m, _nom, entier) => (entier ? m.libelle : DANS_UN_TEXTE));
}

// --- Page HTML

// Un script ou un style d'un seul tenant : son contenu peut ressembler à des balises.
const JETON = /<!--[\s\S]*?-->|<(script|style)\b[\s\S]*?<\/\1\s*>|<(?:!|\/?[a-zA-Z])(?:"[^"]*"|'[^']*'|[^'">])*>|[^<]+|</g;
const ATTRIBUT = /([^\s=/>"'<]+)=(?:"([^"]*)"|'([^']*)')/g;
const SANS_FERMETURE = new Set(['area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr']);
/** Adresses et identifiants (les changer casserait la page), et noms réels que le script de la page remet lui-même. */
const ATTRIBUTS_GARDES = /^(?:href|src|srcset|id|for|class|style|data-noms-reels|data-nom)$/i;
/** Balises qui ne coupent pas une phrase, pour reconnaître un nom à cheval sur plusieurs. */
const EN_LIGNE = new Set(['a', 'abbr', 'b', 'em', 'i', 'mark', 'small', 'span', 'strong', 'sub', 'sup', 'u']);
const TEXTE_SEUL = new Set(['title', 'option', 'textarea', 'desc']);
const SANS_BOUTON = new Set(['a', 'button', 'label', 'summary']);

type Contexte = { nom: string; garde: boolean; plat: boolean; svg: boolean; inerte: boolean; anglais: boolean };

/**
 * Masque les noms marqués dans le HTML d'une page : le libellé est visible, le nom reste dans un élément caché que
 * scripts/noms.ts montre ensuite. Un nom mis hors d'un lien ou d'un bouton devient lui-même le bouton qui l'affiche.
 * Sans marque, rend la page telle quelle. `signaler` reçoit chaque nom resté lisible parce qu'une balise le coupe.
 */
export function masquerPage(html: string, liste: Marque[], signaler?: (nom: string) => void): string {
  if (!liste.length) return html;
  let lisible = '';
  // Le nom anglais qui suit de près son nom français ne répète pas le libellé.
  let precedent: Marque | null = null;
  const pile: Contexte[] = [{ nom: '', garde: false, plat: false, svg: false, inerte: false, anglais: false }];
  const sortie = html.replace(JETON, (jeton: string, brut?: string) => {
    const c = pile[pile.length - 1];
    if (brut || jeton.startsWith('<!')) return jeton;
    const balise = /^<(\/?)([a-zA-Z][^\s/>]*)/.exec(jeton);
    if (!balise) {
      if (c.garde || jeton === '<') return jeton;
      let trouvee: Marque | null = null;
      let libelle = '';
      const rendu = masquerTexte(jeton, liste, c, precedent, (m, entier) => {
        trouvee = entier ? m : null;
        libelle = '…';
      });
      lisible += libelle || jeton;
      if (jeton.trim()) precedent = trouvee;
      return rendu;
    }
    const nom = balise[2].toLowerCase();
    if (!EN_LIGNE.has(nom)) lisible += '\n\n';
    if (balise[1]) {
      const i = pile.findLastIndex((x) => x.nom === nom);
      if (i > 0) pile.length = i;
      return jeton;
    }
    if (!SANS_FERMETURE.has(nom) && !jeton.endsWith('/>')) {
      pile.push({
        nom,
        garde: c.garde || / data-nom-reel(?:="")? hidden[\s=>]/.test(jeton),
        plat: c.plat || TEXTE_SEUL.has(nom),
        svg: c.svg || nom === 'text',
        inerte: c.inerte || SANS_BOUTON.has(nom),
        anglais: / lang="en"/.test(jeton),
      });
    }
    if (c.garde) return jeton;
    return jeton.replace(ATTRIBUT, (tout, attribut: string, double?: string, simple?: string) => {
      const valeur = double ?? simple ?? '';
      const neutre = ATTRIBUTS_GARDES.test(attribut) ? valeur : neutraliser(valeur, liste);
      return neutre === valeur ? tout : tout.replace(valeur, () => neutre);
    });
  });
  if (signaler) for (const bloc of lisible.split('\n\n')) remplacer(bloc, liste, (m) => (signaler(m.nom), ''));
  return sortie;
}

function masquerTexte(texte: string, liste: Marque[], c: Contexte, precedent: Marque | null, vu: (m: Marque, entier: boolean) => void): string {
  return remplacer(texte, liste, (m, nom, entier) => {
    vu(m, entier);
    if (c.plat) return entier ? m.libelle : DANS_UN_TEXTE;
    const libelle = entier ? m.libelle : DANS_UN_TEXTE;
    const porteur = `class="nom-cache" data-nom="${m.slug}" data-nom-ch="${m.ch}"`;
    if (c.svg) return `<tspan ${porteur}><tspan data-nom-neutre>${libelle}</tspan><tspan data-nom-reel hidden>${nom}</tspan></tspan>`;
    const neutre =
      entier && c.anglais && precedent?.slug === m.slug && precedent.libelle === m.libelle
        ? ''
        : c.inerte
          ? `<span class="nom-neutre" data-nom-neutre>${libelle}</span>`
          : `<button type="button" class="nom-neutre" data-nom-neutre data-nom-afficher title="Afficher le nom" disabled>${libelle}</button>`;
    return `<span ${porteur}>${neutre}<span data-nom-reel hidden>${nom}</span></span>`;
  });
}
