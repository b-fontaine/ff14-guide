import { test } from 'node:test';
import assert from 'node:assert/strict';
import { CLE_FAIT, CLE_FAIT_COMPTE, CLE_MARQUEUR, creerCoches, type Distant } from '../src/lib/coches.ts';

type Differe = { promesse: Promise<any>; resoudre: (v: any) => void; rejeter: (e?: unknown) => void };

/** Laisse passer les micro-tâches en attente. */
const laisser = () => new Promise<void>((ok) => setImmediate(ok));

function monter(initial: Record<string, string>) {
  const m = new Map(Object.entries(initial));
  const stockage = {
    getItem: (k: string) => m.get(k) ?? null,
    setItem: (k: string, v: string) => void m.set(k, v),
    removeItem: (k: string) => void m.delete(k),
  };
  const attentes: Differe[] = [];
  const appels: string[] = [];
  const nouveau = (nom: string) => {
    let resoudre!: (v: any) => void;
    let rejeter!: (e?: unknown) => void;
    const promesse = new Promise<any>((ok, ko) => {
      resoudre = ok;
      rejeter = ko;
    });
    appels.push(nom);
    attentes.push({ promesse, resoudre, rejeter });
    return promesse;
  };
  const distant: Distant = {
    lire: () => nouveau('lire'),
    ajouter: () => nouveau('ajouter'),
    retirer: () => nouveau('retirer'),
  };
  const messages: string[] = [];
  const coches = creerCoches({
    stockage,
    charger: async () => distant,
    changement: () => {},
    message: (t) => void messages.push(t),
  });
  const deconnecter = () => {
    m.delete(CLE_MARQUEUR);
    coches.relire(CLE_MARQUEUR);
  };
  const reconnecter = () => {
    m.set(CLE_MARQUEUR, '1');
    coches.relire(CLE_MARQUEUR);
  };
  return { m, coches, attentes, appels, messages, deconnecter, reconnecter };
}

const copie = (ids: string[]) => JSON.stringify({ uid: 'u', ids });
const depart = (compte: string[], local: string[]) => ({
  [CLE_MARQUEUR]: '1',
  [CLE_FAIT_COMPTE]: copie(compte),
  [CLE_FAIT]: JSON.stringify(local),
});

test("déconnexion pendant la lecture : la liste locale n'est pas touchée", async () => {
  const t = monter(depart([], ['a']));
  const fin = t.coches.synchroniser();
  await laisser();
  t.deconnecter();
  t.attentes[0].resoudre({ uid: 'u', ids: ['z'] });
  await fin;
  assert.equal(t.m.get(CLE_FAIT), '["a"]');
  assert.deepEqual([...t.coches.faits()], ['a']);
  assert.equal(t.m.get(CLE_FAIT_COMPTE), copie([]));
});

test('déconnexion pendant une écriture qui échoue : ni retour arrière ni message sur la liste locale', async () => {
  const t = monter(depart([], ['l']));
  const m = t.coches.marquer('x', true);
  await laisser();
  t.deconnecter();
  t.attentes[0].rejeter(new Error('refusé'));
  await m;
  assert.deepEqual([...t.coches.faits()], ['l']);
  assert.deepEqual(t.messages, []);
  assert.equal(t.m.get(CLE_FAIT), '["l"]');
});

test("déconnexion pendant la reprise : la liste locale n'est pas touchée", async () => {
  const t = monter(depart([], ['l']));
  const fin = t.coches.synchroniser();
  await laisser();
  t.attentes[0].resoudre({ uid: 'u', ids: [] });
  await fin;
  const r = t.coches.reprendre();
  await laisser();
  t.deconnecter();
  await t.coches.marquer('l', false);
  t.attentes[1].resoudre(undefined);
  await r;
  assert.equal(t.coches.faits().has('l'), false);
  assert.equal(t.m.get(CLE_FAIT), '[]');
});

test("reconnexion pendant une lecture : le résultat de l'ancienne lecture est ignoré", async () => {
  const t = monter(depart([], ['a']));
  const s1 = t.coches.synchroniser();
  await laisser();
  t.deconnecter();
  t.reconnecter();
  const s2 = t.coches.synchroniser();
  await laisser();
  assert.deepEqual(t.appels, ['lire', 'lire']);
  t.attentes[0].resoudre({ uid: 'u', ids: ['z'] });
  await s1;
  assert.equal(t.coches.faits().has('z'), false);
  assert.equal(t.coches.synchronise(), false);
  t.attentes[1].resoudre({ uid: 'u', ids: ['y'] });
  await s2;
  assert.deepEqual([...t.coches.faits()], ['y']);
});
