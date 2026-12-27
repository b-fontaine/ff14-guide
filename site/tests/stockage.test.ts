import { test } from 'node:test';
import assert from 'node:assert/strict';
import { creerCoches, stockageTardif } from '../src/lib/coches.ts';

const bloque = (): Storage => {
  throw new Error('bloqué');
};

test("stockageTardif : la source n'est pas lue à la création", () => {
  assert.doesNotThrow(() => stockageTardif(bloque));
});

test('stockageTardif : une source qui lève fait lever chaque méthode, et creerCoches reste utilisable', async () => {
  const s = stockageTardif(bloque);
  assert.throws(() => s.getItem('a'));
  assert.throws(() => s.setItem('a', 'b'));
  assert.throws(() => s.removeItem('a'));
  const coches = creerCoches({ stockage: s, charger: null, changement: () => {}, message: () => {} });
  await coches.marquer('x', true);
  assert.ok(coches.faits().has('x'));
});
