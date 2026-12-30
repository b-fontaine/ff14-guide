import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  CLE_FAIT,
  CLE_FAIT_COMPTE,
  CLE_MARQUEUR,
  MSG_ECRITURE,
  MSG_LECTURE,
  creerCoches,
  nettoyerIds,
  type Distant,
} from '../src/lib/coches.ts';

type Differe<T> = { promesse: Promise<T>; resoudre: (v: T) => void; rejeter: (e?: unknown) => void };
function differe<T>(): Differe<T> {
  let resoudre!: (v: T) => void;
  let rejeter!: (e?: unknown) => void;
  const promesse = new Promise<T>((ok, ko) => {
    resoudre = ok;
    rejeter = ko;
  });
  return { promesse, resoudre, rejeter };
}

/** Laisse passer les micro-tâches en attente. */
const laisser = () => new Promise<void>((ok) => setImmediate(ok));

function faussStockage(initial: Record<string, string> = {}) {
  const m = new Map(Object.entries(initial));
  return {
    m,
    getItem: (k: string) => m.get(k) ?? null,
    setItem: (k: string, v: string) => void m.set(k, v),
    removeItem: (k: string) => void m.delete(k),
  };
}

type Appel = { type: 'lire' } | { type: 'ajouter'; ids: string[] } | { type: 'retirer'; id: string };
/** Chaque appel rend une promesse que le test résout ou rejette à la main. */
function faussDistant() {
  const appels: Appel[] = [];
  const attentes: Differe<any>[] = [];
  const nouveau = <T>(a: Appel) => {
    const d = differe<T>();
    appels.push(a);
    attentes.push(d);
    return d.promesse;
  };
  const distant: Distant = {
    lire: () => nouveau({ type: 'lire' }),
    ajouter: (ids) => nouveau({ type: 'ajouter', ids }),
    retirer: (id) => nouveau({ type: 'retirer', id }),
  };
  return { distant, appels, attentes };
}

function monter(stock: Record<string, string>, avecCompte = true) {
  const stockage = faussStockage(stock);
  const d = faussDistant();
  const messages: string[] = [];
  let changements = 0;
  let chargements = 0;
  const coches = creerCoches({
    stockage,
    charger: avecCompte
      ? async () => {
          chargements++;
          return d.distant;
        }
      : null,
    changement: () => void changements++,
    message: (t) => void messages.push(t),
  });
  return { stockage, d, messages, coches, changements: () => changements, chargements: () => chargements };
}

const compte = (ids: string[], uid = 'u') => JSON.stringify({ uid, ids });
const enCompte = (ids: string[] = [], locaux: string[] = []) =>
  monter({ [CLE_MARQUEUR]: '1', [CLE_FAIT_COMPTE]: compte(ids), [CLE_FAIT]: JSON.stringify(locaux) });

test('local : marquer écrit ff14g:fait et ne charge rien', async () => {
  const t = monter({});
  await t.coches.marquer('p:1', true);
  assert.equal(t.stockage.m.get(CLE_FAIT), '["p:1"]');
  assert.equal(t.chargements(), 0);
  assert.equal(t.coches.source(), 'local');
});

test('sans compte construit : le marqueur est ignoré', () => {
  const t = monter({ [CLE_MARQUEUR]: '1' }, false);
  assert.equal(t.coches.source(), 'local');
});

test("compte : la copie s'affiche avant la lecture", () => {
  const t = enCompte(['a']);
  assert.equal(t.coches.source(), 'compte');
  assert.ok(t.coches.faits().has('a'));
});

test('compte : la lecture remplace la copie', async () => {
  const t = enCompte(['a']);
  const fin = t.coches.synchroniser();
  await laisser();
  t.d.attentes[0].resoudre({ uid: 'u', ids: ['b'] });
  await fin;
  assert.deepEqual([...t.coches.faits()], ['b']);
  assert.equal(t.stockage.m.get(CLE_FAIT_COMPTE), compte(['b']));
  assert.equal(t.coches.synchronise(), true);
});

test("compte : la liste locale n'est jamais modifiée", async () => {
  const t = enCompte(['a'], ['l']);
  const avant = t.stockage.m.get(CLE_FAIT);
  const m = t.coches.marquer('x', true);
  await laisser();
  t.d.attentes[0].resoudre(undefined);
  await m;
  const fin = t.coches.synchroniser();
  await laisser();
  t.d.attentes[1].resoudre({ uid: 'u', ids: ['a', 'x'] });
  await fin;
  assert.equal(t.stockage.m.get(CLE_FAIT), avant);
});

test('compte : une coche faite pendant la lecture survit', async () => {
  const t = enCompte([]);
  const fin = t.coches.synchroniser();
  await laisser();
  const m = t.coches.marquer('x', true);
  await laisser();
  t.d.attentes[0].resoudre({ uid: 'u', ids: [] });
  await fin;
  assert.ok(t.coches.faits().has('x'));
  assert.equal(t.stockage.m.get(CLE_FAIT_COMPTE), compte(['x']));
  t.d.attentes[1].resoudre(undefined);
  await m;
});

test('compte : une coche refusée pendant la lecture ne revient pas cochée', async () => {
  const t = enCompte([]);
  const fin = t.coches.synchroniser();
  await laisser();
  const m = t.coches.marquer('p:1', true);
  await laisser();
  t.d.attentes[1].rejeter(new Error('non connecté'));
  await m;
  t.d.attentes[0].resoudre({ uid: 'u', ids: [] });
  await fin;
  assert.equal(t.coches.faits().has('p:1'), false);
  assert.equal(t.stockage.m.get(CLE_FAIT_COMPTE), compte([]));
});

test('compte : session perdue, retour au local', async () => {
  const t = enCompte(['a'], ['l']);
  const fin = t.coches.synchroniser();
  await laisser();
  t.d.attentes[0].resoudre(null);
  await fin;
  assert.equal(t.stockage.m.has(CLE_MARQUEUR), false);
  assert.equal(t.stockage.m.has(CLE_FAIT_COMPTE), false);
  assert.equal(t.coches.source(), 'local');
  assert.deepEqual([...t.coches.faits()], ['l']);
});

test('compte : lecture en échec, la copie reste', async () => {
  const t = enCompte(['a']);
  const fin = t.coches.synchroniser();
  await laisser();
  t.d.attentes[0].rejeter(new Error('réseau'));
  await fin;
  assert.deepEqual([...t.coches.faits()], ['a']);
  assert.deepEqual(t.messages, [MSG_LECTURE]);
  assert.equal(t.coches.synchronise(), false);
});

test('compte : écriture en échec, la coche revient', async () => {
  const t = enCompte([]);
  const m = t.coches.marquer('x', true);
  assert.ok(t.coches.faits().has('x'));
  await laisser();
  const avant = t.changements();
  t.d.attentes[0].rejeter(new Error('refusé'));
  await m;
  assert.equal(t.coches.faits().has('x'), false);
  assert.deepEqual(t.messages, [MSG_ECRITURE]);
  assert.ok(t.changements() > avant);
  assert.equal(t.stockage.m.get(CLE_FAIT_COMPTE), compte([]));
});

test('compte : coche puis décoche, la première échoue', async () => {
  const t = enCompte([]);
  const m1 = t.coches.marquer('x', true);
  const m2 = t.coches.marquer('x', false);
  await laisser();
  assert.deepEqual(t.d.appels, [{ type: 'ajouter', ids: ['x'] }]);
  t.d.attentes[0].rejeter(new Error('refusé'));
  await m1;
  await laisser();
  assert.deepEqual(t.d.appels[1], { type: 'retirer', id: 'x' });
  assert.equal(t.d.appels.length, 2);
  t.d.attentes[1].resoudre(undefined);
  await m2;
  assert.equal(t.coches.faits().has('x'), false);
});

test('compte : copie illisible', () => {
  for (const copie of ['{', '{"uid":"u"}']) {
    const t = monter({ [CLE_MARQUEUR]: '1', [CLE_FAIT_COMPTE]: copie });
    assert.equal(t.coches.faits().size, 0);
  }
});

test('stockage bloqué', async () => {
  const coche = creerCoches({
    stockage: {
      getItem: () => {
        throw new Error('bloqué');
      },
      setItem: () => {
        throw new Error('bloqué');
      },
      removeItem: () => {
        throw new Error('bloqué');
      },
    },
    charger: null,
    changement: () => {},
    message: () => {},
  });
  assert.equal(coche.faits().size, 0);
  await coche.marquer('a', true);
  assert.ok(coche.faits().has('a'));
  await coche.marquer('a', false);
  assert.equal(coche.faits().has('a'), false);
});

test('nettoyerIds', () => {
  assert.deepEqual(nettoyerIds(['a', 'a', '', 3, null]), ['a']);
  for (const v of [undefined, 'a', {}]) assert.deepEqual(nettoyerIds(v), []);
});

test('aReprendre et reprendre', async () => {
  const t = enCompte(['b'], ['a', 'b']);
  assert.deepEqual(t.coches.aReprendre(), []);
  const fin = t.coches.synchroniser();
  await laisser();
  t.d.attentes[0].resoudre({ uid: 'u', ids: ['b'] });
  await fin;
  assert.deepEqual(t.coches.aReprendre(), ['a']);
  const r = t.coches.reprendre();
  await laisser();
  assert.deepEqual(t.d.appels.slice(1), [{ type: 'ajouter', ids: ['a'] }]);
  t.d.attentes[1].resoudre(undefined);
  await r;
  assert.deepEqual(t.coches.aReprendre(), []);
  assert.equal(t.stockage.m.get(CLE_FAIT), '["a","b"]');
});

test('relire : le marqueur change dans un autre onglet', () => {
  const t = enCompte(['a'], ['l']);
  t.stockage.m.delete(CLE_MARQUEUR);
  const avant = t.changements();
  t.coches.relire(CLE_MARQUEUR);
  assert.equal(t.coches.source(), 'local');
  assert.deepEqual([...t.coches.faits()], ['l']);
  assert.ok(t.changements() > avant);
});

test("compte : deux écritures en échec de suite, l'écran revient à l'état de la base", async () => {
  const t = enCompte([]);
  const m1 = t.coches.marquer('x', true);
  const m2 = t.coches.marquer('x', false);
  await laisser();
  t.d.attentes[0].rejeter(new Error('refusé'));
  await m1;
  await laisser();
  t.d.attentes[1].rejeter(new Error('refusé'));
  await m2;
  assert.equal(t.coches.faits().has('x'), false);
  assert.equal(t.stockage.m.get(CLE_FAIT_COMPTE), compte([]));
});

test('reprendre : un identifiant décoché pendant l\'ajout ne revient pas', async () => {
  const t = enCompte([], ['a']);
  const fin = t.coches.synchroniser();
  await laisser();
  t.d.attentes[0].resoudre({ uid: 'u', ids: [] });
  await fin;
  const r = t.coches.reprendre();
  const m = t.coches.marquer('a', false);
  await laisser();
  t.d.attentes[1].resoudre(undefined);
  await r;
  await laisser();
  t.d.attentes[2].resoudre(undefined);
  await m;
  assert.deepEqual(t.d.appels.slice(1), [
    { type: 'ajouter', ids: ['a'] },
    { type: 'retirer', id: 'a' },
  ]);
  assert.equal(t.coches.faits().has('a'), false);
});

test('compte : deux synchronisations en même temps ne perdent pas une coche faite pendant la lecture', async () => {
  const t = enCompte([]);
  const s1 = t.coches.synchroniser();
  const s2 = t.coches.synchroniser();
  await laisser();
  const m = t.coches.marquer('x', true);
  await laisser();
  const ecriture = t.d.appels.findIndex((a) => a.type === 'ajouter');
  t.d.attentes[ecriture].resoudre(undefined);
  await m;
  t.d.attentes[0].resoudre({ uid: 'u', ids: [] });
  await s1;
  assert.ok(t.coches.faits().has('x'));
  t.d.appels.forEach((a, i) => {
    if (a.type === 'lire' && i !== 0) t.d.attentes[i].resoudre({ uid: 'u', ids: [] });
  });
  await s2;
  assert.ok(t.coches.faits().has('x'));
});

test('compte vide : les coches locales restent à reprendre après la lecture', async () => {
  const t = monter({ [CLE_MARQUEUR]: '1', [CLE_FAIT_COMPTE]: compte([]), [CLE_FAIT]: JSON.stringify(['a']) });
  const fin = t.coches.synchroniser();
  await laisser();
  t.d.attentes[0].resoudre({ uid: 'u', ids: [] });
  await fin;
  assert.equal(t.coches.synchronise(), true);
  assert.equal(t.coches.faits().size, 0);
  assert.deepEqual(t.coches.aReprendre(), ['a']);
});

// --- Seconde liste : le moteur accepte d'autres clés et d'autres messages ---

const CLES_JOURNAL = { locale: 'ff14g:journal', compte: 'ff14g:journal-compte' };

function monterDeux(stock: Record<string, string> = {}, avecCompte = false) {
  const stockage = faussStockage(stock);
  const d = faussDistant();
  const messages: string[] = [];
  const messagesJournal: string[] = [];
  let changementsJournal = 0;
  const charger = avecCompte ? async () => d.distant : null;
  const defaut = creerCoches({ stockage, charger, changement: () => {}, message: (t) => void messages.push(t) });
  const journal = creerCoches({
    stockage,
    charger,
    changement: () => void changementsJournal++,
    message: (t) => void messagesJournal.push(t),
    cles: CLES_JOURNAL,
    messages: { lecture: 'lecture journal', ecriture: 'écriture journal' },
  });
  return { stockage, d, defaut, journal, messages, messagesJournal, changementsJournal: () => changementsJournal };
}

test('autres clés : chaque instance écrit et lit sous ses propres clés', async () => {
  const t = monterDeux();
  await t.journal.marquer('a', true);
  assert.equal(t.stockage.m.has(CLE_FAIT), false);
  assert.deepEqual(JSON.parse(t.stockage.m.get('ff14g:journal')!), ['a']);
  assert.equal(t.defaut.faits().size, 0);

  await t.defaut.marquer('b', true);
  assert.deepEqual(JSON.parse(t.stockage.m.get(CLE_FAIT)!), ['b']);
  assert.deepEqual([...t.journal.faits()], ['a']);
});

test('autres clés : en mode compte, la copie locale est écrite sous la clé du compte de la seconde liste', async () => {
  const t = monterDeux({ [CLE_MARQUEUR]: '1', 'ff14g:journal-compte': compte([], 'u') }, true);
  const m = t.journal.marquer('a', true);
  await laisser();
  t.d.attentes[0].resoudre(undefined);
  await m;
  assert.deepEqual(JSON.parse(t.stockage.m.get('ff14g:journal-compte')!), { uid: 'u', ids: ['a'] });
  assert.equal(t.stockage.m.has(CLE_FAIT_COMPTE), false);
});

test('autres clés : relire ne réagit qu’aux clés de l’instance', () => {
  const t = monterDeux();
  t.journal.faits();
  const avant = t.changementsJournal();
  t.journal.relire(CLE_FAIT);
  assert.equal(t.changementsJournal(), avant);
  t.journal.relire('ff14g:journal');
  assert.equal(t.changementsJournal(), avant + 1);
});

test('autres messages : un refus d’écriture émet le message propre à l’instance', async () => {
  const t = monterDeux({ [CLE_MARQUEUR]: '1', 'ff14g:journal-compte': compte([], 'u') }, true);
  const m = t.journal.marquer('a', true);
  await laisser();
  t.d.attentes[0].rejeter(new Error('refus'));
  await m;
  assert.deepEqual(t.messagesJournal, ['écriture journal']);
  assert.deepEqual(t.messages, []);
});
