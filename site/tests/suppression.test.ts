import { test } from 'node:test';
import assert from 'node:assert/strict';
import { estConnexionRecente, supprimerCompteEtCoches, type Etapes } from '../src/lib/suppression.ts';

function montage(opts: { recente?: boolean; lire?: Awaited<ReturnType<Etapes['distant']['lire']>>; echecCompte?: unknown; echecRemise?: boolean; echecDoc?: boolean } = {}) {
  const journal: string[] = [];
  const etapes: Etapes = {
    distant: {
      async lire() {
        journal.push('lire');
        return opts.lire === undefined ? { uid: 'u', ids: ['a', 'b'] } : opts.lire;
      },
      async ajouter(ids) {
        journal.push(`ajouter:${ids.join(',')}`);
        if (opts.echecRemise) throw new Error('réseau');
      },
      async supprimer() {
        journal.push('supprimer-doc');
        if (opts.echecDoc) throw Object.assign(new Error('doc'), { code: 'doc/echec' });
      },
    },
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

test('cas normal : document supprimé puis compte supprimé, dans cet ordre', async () => {
  const { journal, etapes } = montage();
  await supprimerCompteEtCoches(etapes);
  assert.deepEqual(journal, ['lire', 'supprimer-doc', 'supprimer-compte']);
});

test('le compte refuse : les coches sont remises et l\'erreur d\'origine remonte', async () => {
  const origine = Object.assign(new Error('refus'), { code: 'auth/requires-recent-login' });
  const { journal, etapes } = montage({ echecCompte: origine });
  await assert.rejects(supprimerCompteEtCoches(etapes), (e) => e === origine);
  assert.deepEqual(journal, ['lire', 'supprimer-doc', 'supprimer-compte', 'ajouter:a,b']);
});

test('le compte refuse et la remise échoue : l\'erreur d\'origine remonte quand même', async () => {
  const origine = Object.assign(new Error('refus'), { code: 'auth/requires-recent-login' });
  const { etapes } = montage({ echecCompte: origine, echecRemise: true });
  await assert.rejects(supprimerCompteEtCoches(etapes), (e) => e === origine);
});

test('la suppression du document échoue : le compte n\'est pas supprimé', async () => {
  const { journal, etapes } = montage({ echecDoc: true });
  await assert.rejects(supprimerCompteEtCoches(etapes), { code: 'doc/echec' });
  assert.deepEqual(journal, ['lire', 'supprimer-doc']);
});

test('plus de session : erreur ff14g/non-connecte, rien n\'est supprimé', async () => {
  const { journal, etapes } = montage({ lire: null });
  await assert.rejects(supprimerCompteEtCoches(etapes), { code: 'ff14g/non-connecte' });
  assert.deepEqual(journal, ['lire']);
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
