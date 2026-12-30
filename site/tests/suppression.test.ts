import { test } from 'node:test';
import assert from 'node:assert/strict';
import { estConnexionRecente, supprimerCompteEtCoches, type Etapes } from '../src/lib/suppression.ts';

type Lu = Awaited<ReturnType<Etapes['distants'][number]['lire']>>;
type Doc = { nom: string; ids: string[]; lire?: Lu; echecSuppression?: boolean; echecRemise?: boolean };

function montage(opts: { recente?: boolean; docs?: Doc[]; echecCompte?: unknown } = {}) {
  const journal: string[] = [];
  const docs = opts.docs ?? [
    { nom: 'coches', ids: ['a', 'b'] },
    { nom: 'journal', ids: ['J2026-12-29|@soir'] },
  ];
  const etapes: Etapes = {
    distants: docs.map((d) => ({
      async lire() {
        journal.push(`lire:${d.nom}`);
        return d.lire === undefined ? { uid: 'u', ids: d.ids } : d.lire;
      },
      async ajouter(ids: string[]) {
        journal.push(`ajouter:${d.nom}:${ids.join(',')}`);
        if (d.echecRemise) throw new Error('réseau');
      },
      async supprimer() {
        journal.push(`supprimer:${d.nom}`);
        if (d.echecSuppression) throw Object.assign(new Error('doc'), { code: 'doc/echec' });
      },
    })),
    connexionRecente: async () => opts.recente ?? true,
    supprimerCompte: async () => {
      journal.push('supprimer-compte');
      if (opts.echecCompte) throw opts.echecCompte;
    },
  };
  return { journal, etapes };
}

test('connexion ancienne : rien n\'est lu ni supprimé, erreur de reconnexion', async () => {
  const { journal, etapes } = montage({ recente: false });
  await assert.rejects(supprimerCompteEtCoches(etapes), { code: 'auth/requires-recent-login' });
  assert.deepEqual(journal, []);
});

test('cas normal : les deux documents sont lus, puis supprimés, puis le compte', async () => {
  const { journal, etapes } = montage();
  await supprimerCompteEtCoches(etapes);
  assert.deepEqual(journal, ['lire:coches', 'lire:journal', 'supprimer:coches', 'supprimer:journal', 'supprimer-compte']);
});

test('le compte refuse : les deux documents sont remis et l\'erreur d\'origine remonte', async () => {
  const origine = Object.assign(new Error('refus'), { code: 'auth/requires-recent-login' });
  const { journal, etapes } = montage({ echecCompte: origine });
  await assert.rejects(supprimerCompteEtCoches(etapes), (e) => e === origine);
  assert.deepEqual(journal, [
    'lire:coches',
    'lire:journal',
    'supprimer:coches',
    'supprimer:journal',
    'supprimer-compte',
    'ajouter:coches:a,b',
    'ajouter:journal:J2026-12-29|@soir',
  ]);
});

test('le compte refuse et une remise échoue : l\'autre est remise, l\'erreur d\'origine remonte', async () => {
  const origine = Object.assign(new Error('refus'), { code: 'auth/requires-recent-login' });
  const { journal, etapes } = montage({
    echecCompte: origine,
    docs: [
      { nom: 'coches', ids: ['a'], echecRemise: true },
      { nom: 'journal', ids: ['j'] },
    ],
  });
  await assert.rejects(supprimerCompteEtCoches(etapes), (e) => e === origine);
  assert.ok(journal.includes('ajouter:journal:j'));
});

test('la suppression du premier document échoue : rien n\'est remis, le compte n\'est pas supprimé', async () => {
  const { journal, etapes } = montage({
    docs: [
      { nom: 'coches', ids: ['a'], echecSuppression: true },
      { nom: 'journal', ids: ['j'] },
    ],
  });
  await assert.rejects(supprimerCompteEtCoches(etapes), { code: 'doc/echec' });
  assert.deepEqual(journal, ['lire:coches', 'lire:journal', 'supprimer:coches']);
});

test('la suppression du second document échoue : le premier est remis, le compte n\'est pas supprimé', async () => {
  const { journal, etapes } = montage({
    docs: [
      { nom: 'coches', ids: ['a', 'b'] },
      { nom: 'journal', ids: ['j'], echecSuppression: true },
    ],
  });
  await assert.rejects(supprimerCompteEtCoches(etapes), { code: 'doc/echec' });
  assert.deepEqual(journal, ['lire:coches', 'lire:journal', 'supprimer:coches', 'supprimer:journal', 'ajouter:coches:a,b']);
});

test('document vide : la remise n\'écrit rien pour lui', async () => {
  const origine = new Error('refus');
  const { journal, etapes } = montage({
    echecCompte: origine,
    docs: [
      { nom: 'coches', ids: ['a'] },
      { nom: 'journal', ids: [] },
    ],
  });
  await assert.rejects(supprimerCompteEtCoches(etapes), (e) => e === origine);
  assert.deepEqual(journal.slice(-1), ['ajouter:coches:a']);
});

test('plus de session : erreur ff14g/non-connecte, rien n\'est supprimé', async () => {
  const { journal, etapes } = montage({
    docs: [
      { nom: 'coches', ids: ['a'] },
      { nom: 'journal', ids: [], lire: null },
    ],
  });
  await assert.rejects(supprimerCompteEtCoches(etapes), { code: 'ff14g/non-connecte' });
  assert.deepEqual(journal, ['lire:coches', 'lire:journal']);
});

const SEUIL = 4 * 60 * 1000;
const auth = 'Sat, 28 Dec 2026 10:00:00 GMT';

test('estConnexionRecente : écart de 1 minute entre les deux dates du serveur, récente', () => {
  assert.equal(estConnexionRecente(auth, 'Sat, 28 Dec 2026 10:01:00 GMT', SEUIL), true);
});

test('estConnexionRecente : écart de 10 minutes, ancienne', () => {
  assert.equal(estConnexionRecente(auth, 'Sat, 28 Dec 2026 10:10:00 GMT', SEUIL), false);
});

test('estConnexionRecente : authTime illisible, on laisse Firebase trancher', () => {
  assert.equal(estConnexionRecente('pas une date', 'Sat, 28 Dec 2026 10:10:00 GMT', SEUIL), true);
});

test('estConnexionRecente : issuedAtTime absent, on laisse Firebase trancher', () => {
  assert.equal(estConnexionRecente(auth, undefined, SEUIL), true);
});
