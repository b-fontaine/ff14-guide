// Logique des cases cochées : liste locale (localStorage) ou liste du compte (copie locale + base).
// Module pur : ni Firebase, ni DOM. L'accès à la base est fourni par `charger`.

export const CLE_FAIT = 'ff14g:fait';
export const CLE_FAIT_COMPTE = 'ff14g:fait-compte';
export const CLE_MARQUEUR = 'ff14g:compte';

export const MSG_LECTURE = "Vos coches n'ont pas pu être mises à jour. Vérifiez votre connexion, ou rechargez la page.";
export const MSG_ECRITURE = "La coche n'a pas pu être enregistrée. Vérifiez votre connexion, ou rechargez la page.";

export type Stockage = Pick<Storage, 'getItem' | 'setItem' | 'removeItem'>;
/** Accès à la base. `lire` rend null s'il n'y a plus de session. */
export type Distant = {
  lire(): Promise<{ uid: string; ids: string[] } | null>;
  ajouter(ids: string[]): Promise<void>;
  retirer(id: string): Promise<void>;
};
export type Options = {
  stockage: Stockage;
  /** Charge l'accès à la base ; null quand le site est construit sans compte. */
  charger: (() => Promise<Distant | null>) | null;
  /** Appelé après tout changement de la liste affichée. */
  changement: () => void;
  /** Message court à montrer au joueur. */
  message: (texte: string) => void;
  /** Clés de stockage de la liste : locale, et copie du compte. Défaut : celles des coches. */
  cles?: { locale: string; compte: string };
  /** Messages montrés au joueur. Défaut : ceux des coches. */
  messages?: { lecture: string; ecriture: string };
};
export type Coches = {
  source(): 'local' | 'compte';
  faits(): Set<string>;
  marquer(id: string, fait: boolean): Promise<void>;
  /** Arrivée sur une page : lit la base si la source est le compte. Sans effet en local. */
  synchroniser(): Promise<void>;
  /** Vrai une fois la base lue avec succès depuis le chargement de la page. */
  synchronise(): boolean;
  /** Coches locales absentes du compte (vide en local ou avant synchronisation). */
  aReprendre(): string[];
  /** Ajoute au compte les coches de aReprendre(), en une écriture. */
  reprendre(): Promise<void>;
  /** Un autre onglet a changé `cle` (null : tout). Relit et rappelle `changement` si besoin. */
  relire(cle: string | null): void;
};

export function nettoyerIds(v: unknown): string[] {
  if (!Array.isArray(v)) return [];
  return [...new Set(v.filter((x): x is string => typeof x === 'string' && x !== ''))];
}

/** Stockage dont la source n'est lue qu'à l'appel : un accès bloqué lève dans les `try` de l'appelant, pas au chargement. */
export function stockageTardif(source: () => Storage): Stockage {
  return {
    getItem: (cle) => source().getItem(cle),
    setItem: (cle, valeur) => source().setItem(cle, valeur),
    removeItem: (cle) => source().removeItem(cle),
  };
}

export function creerCoches(o: Options): Coches {
  const { stockage, charger } = o;
  const cleLocale = o.cles?.locale ?? CLE_FAIT;
  const cleCompte = o.cles?.compte ?? CLE_FAIT_COMPTE;
  const msgLecture = o.messages?.lecture ?? MSG_LECTURE;
  const msgEcriture = o.messages?.ecriture ?? MSG_ECRITURE;

  const lire = (cle: string): string | null => {
    try {
      return stockage.getItem(cle);
    } catch {
      return null;
    }
  };
  const ecrire = (cle: string, valeur: string): void => {
    try {
      stockage.setItem(cle, valeur);
    } catch {
      /* stockage indisponible : la liste vaut pour la page */
    }
  };
  const retirerCle = (cle: string): void => {
    try {
      stockage.removeItem(cle);
    } catch {
      /* ignoré */
    }
  };
  const json = (cle: string): unknown => {
    try {
      const v = lire(cle);
      return v ? JSON.parse(v) : null;
    } catch {
      return null;
    }
  };

  const lireMode = (): 'local' | 'compte' => (charger && lire(CLE_MARQUEUR) === '1' ? 'compte' : 'local');
  const lireLocale = (): string[] => nettoyerIds(json(cleLocale));
  const lireCopie = (): { uid: string; ids: string[] } => {
    const c = json(cleCompte) as { uid?: unknown; ids?: unknown } | null;
    return { uid: typeof c?.uid === 'string' ? c.uid : '', ids: nettoyerIds(c?.ids) };
  };

  let mode = lireMode();
  let uid = '';
  let liste = new Set<string>();
  // Ce que la base contient d'après la dernière lecture ou la dernière écriture réussie (copie au départ).
  let connu = new Set<string>();
  let chargee = false;
  let lu = false;

  const charge = (): Set<string> => {
    if (!chargee) {
      if (mode === 'compte') {
        const c = lireCopie();
        uid = c.uid;
        liste = new Set(c.ids);
        connu = new Set(c.ids);
      } else {
        liste = new Set(lireLocale());
      }
      chargee = true;
    }
    return liste;
  };

  const enregistrer = (): void => {
    if (mode === 'compte') ecrire(cleCompte, JSON.stringify({ uid, ids: [...liste] }));
    else ecrire(cleLocale, JSON.stringify([...liste]));
  };

  // Demandes du joueur : la plus récente par identifiant, pour ne pas défaire une coche plus récente.
  let numero = 0;
  const derniere = new Map<string, number>();
  // Coches non encore confirmées par la base, et coches faites pendant une lecture : réappliquées par-dessus elle.
  const enCours = new Map<string, boolean>();
  let pendantLecture: Map<string, boolean> | null = null;
  // Change à chaque changement de source : ce qui attend la base d'une source révolue ne touche plus à rien.
  let epoque = 0;
  const changerEpoque = (): void => {
    epoque++;
    enCours.clear();
    derniere.clear();
    pendantLecture = null;
  };

  // Les écritures partent une par une, dans l'ordre des demandes.
  let file: Promise<unknown> = Promise.resolve();
  const enfiler = <T>(tache: () => Promise<T>): Promise<T> => {
    const p = file.then(tache);
    file = p.catch(() => {});
    return p;
  };
  const distant = async (): Promise<Distant> => {
    const d = charger ? await charger() : null;
    if (!d) throw new Error('accès à la base indisponible');
    return d;
  };

  const appliquer = (id: string, fait: boolean): void => {
    if (fait) liste.add(id);
    else liste.delete(id);
  };

  const aReprendre = (): string[] => {
    if (mode !== 'compte' || !lu) return [];
    const compte = charge();
    return lireLocale().filter((id) => !compte.has(id));
  };

  let lectureCourante: Promise<void> | null = null;
  let epoqueLecture = -1;
  const lireBase = async (): Promise<void> => {
    charge();
    const ep = epoque;
    const demandes = new Map<string, boolean>();
    pendantLecture = demandes;
    try {
      const d = await distant();
      if (ep !== epoque) return;
      const r = await d.lire();
      if (ep !== epoque) return;
      if (!r) {
        retirerCle(CLE_MARQUEUR);
        retirerCle(cleCompte);
        mode = 'local';
        changerEpoque();
        chargee = false;
        lu = false;
        charge();
      } else {
        uid = r.uid;
        liste = new Set(nettoyerIds(r.ids));
        connu = new Set(liste);
        for (const [id, fait] of enCours) appliquer(id, fait);
        for (const [id, fait] of demandes) appliquer(id, fait);
        enregistrer();
        lu = true;
      }
      o.changement();
    } catch {
      if (ep === epoque) o.message(msgLecture);
    } finally {
      if (pendantLecture === demandes) pendantLecture = null;
    }
  };

  return {
    source: () => mode,
    faits: charge,
    synchronise: () => lu,

    async marquer(id, fait) {
      charge();
      appliquer(id, fait);
      enregistrer();
      o.changement();
      if (mode !== 'compte') return;

      const ep = epoque;
      const mon = ++numero;
      derniere.set(id, mon);
      enCours.set(id, fait);
      pendantLecture?.set(id, fait);
      try {
        await enfiler(async () => {
          if (ep !== epoque) return;
          const d = await distant();
          if (ep !== epoque) return;
          if (fait) await d.ajouter([id]);
          else await d.retirer(id);
          if (ep !== epoque) return;
          if (fait) connu.add(id);
          else connu.delete(id);
        });
      } catch {
        if (ep !== epoque) return;
        if (derniere.get(id) === mon) {
          appliquer(id, connu.has(id));
          enregistrer();
          // Sinon la lecture en vol réappliquerait la coche refusée.
          pendantLecture?.delete(id);
        }
        o.message(msgEcriture);
        o.changement();
      } finally {
        if (ep === epoque && derniere.get(id) === mon) enCours.delete(id);
      }
    },

    synchroniser() {
      if (mode !== 'compte') return Promise.resolve();
      if (!lectureCourante || epoqueLecture !== epoque) {
        epoqueLecture = epoque;
        const p: Promise<void> = lireBase().finally(() => {
          if (lectureCourante === p) lectureCourante = null;
        });
        lectureCourante = p;
      }
      return lectureCourante;
    },

    aReprendre,

    async reprendre() {
      const ids = aReprendre();
      if (ids.length === 0) return;
      const debut = numero;
      const ep = epoque;
      try {
        await enfiler(async () => {
          if (ep !== epoque) return;
          const d = await distant();
          if (ep !== epoque) return;
          await d.ajouter(ids);
        });
      } catch (erreur) {
        // L'échec d'une session révolue ne concerne plus la page.
        if (ep !== epoque) return;
        throw erreur;
      }
      if (ep !== epoque) return;
      for (const id of ids) {
        connu.add(id);
        // Un identifiant demandé depuis le début de l'ajout garde le dernier mot du joueur.
        if ((derniere.get(id) ?? 0) <= debut) liste.add(id);
      }
      enregistrer();
      o.changement();
    },

    relire(cle) {
      const ancien = mode;
      if (cle === null || cle === CLE_MARQUEUR) mode = lireMode();
      const concerne =
        cle === null ||
        mode !== ancien ||
        (mode === 'local' && cle === cleLocale) ||
        (mode === 'compte' && cle === cleCompte);
      if (!concerne) return;
      const ancienUid = chargee ? uid : '';
      if (mode !== ancien) {
        changerEpoque();
        lu = false;
      }
      chargee = false;
      charge();
      // Un autre compte s'est connecté dans un autre onglet : ce qui attend la base de l'ancien ne touche plus à rien.
      if (mode === 'compte' && mode === ancien && ancienUid !== '' && uid !== '' && uid !== ancienUid) {
        changerEpoque();
        lu = false;
      }
      // Les coches en attente d'une confirmation de la base restent affichées.
      if (mode === 'compte' && enCours.size > 0) {
        for (const [id, fait] of enCours) appliquer(id, fait);
        enregistrer();
      }
      o.changement();
    },
  };
}
