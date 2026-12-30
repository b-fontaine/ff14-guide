import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  entreeJour,
  entreeNiveau,
  entreeSemaine,
  entreeSoir,
  lireJournal,
  niveauxGagnes,
  perimees,
  regulariteJour,
  regulariteSemaine,
  serie,
  soireesDuMois,
  tenus,
} from '../src/lib/journal.ts';

const brut = ['J2026-12-28|mini-cactpot', 'J2026-12-28|@soir', 'J2026-12-28|@niv=62', 'J2026-12-28|@niv=63',
  'J2026-12-29|@soir', 'S2026-12-29|khloe', 'sans-barre', 'J2026-13-45|x', 'J2026-12-29|@niv=abc', 'X2026-12-29|y'];

test('lit les quatre sortes d’entrées et ignore le reste', () => {
  const j = lireJournal(brut);
  assert.deepEqual([...j.jours.get('2026-12-28')!], ['mini-cactpot']);
  assert.deepEqual([...j.semaines.get('2026-12-29')!], ['khloe']);
  assert.deepEqual([...j.soirs].sort(), ['2026-12-28', '2026-12-29']);
  assert.equal(j.niveaux.get('2026-12-28'), 63);
  assert.equal(j.niveaux.has('2026-12-29'), false);
  assert.equal(j.jours.has('2026-13-45'), false);
});

test('aller-retour des entrées', () => {
  assert.equal(entreeJour('2026-12-29', 'mini-cactpot'), 'J2026-12-29|mini-cactpot');
  assert.equal(entreeSemaine('2026-12-29', 'khloe'), 'S2026-12-29|khloe');
  assert.equal(entreeSoir('2026-12-29'), 'J2026-12-29|@soir');
  assert.equal(entreeNiveau('2026-12-29', 63), 'J2026-12-29|@niv=63');
});

test('série : tient si le dernier soir est aujourd’hui ou hier', () => {
  const s = new Set(['2026-12-20', '2026-12-21', '2026-12-22', '2026-12-26', '2026-12-27', '2026-12-28']);
  assert.deepEqual(serie(s, '2026-12-28'), { courante: 3, record: 3 });
  assert.deepEqual(serie(s, '2026-12-29'), { courante: 3, record: 3 });
  assert.deepEqual(serie(s, '2026-12-30'), { courante: 0, record: 3 });
  assert.deepEqual(serie(new Set(), '2026-12-30'), { courante: 0, record: 0 });
});

test('niveaux gagnés : plus haut de la période moins plus haut d’avant, jamais négatif', () => {
  const n = new Map([['2026-11-30', 58], ['2026-12-10', 61], ['2026-12-28', 63]]);
  assert.equal(niveauxGagnes(n, '2026-12-01', '2026-12-31'), 5);
  assert.equal(niveauxGagnes(new Map([['2026-11-30', 70], ['2026-12-10', 61]]), '2026-12-01', '2026-12-31'), 0);
  assert.equal(niveauxGagnes(new Map([['2026-12-10', 61], ['2026-12-28', 63]]), '2026-12-01', '2026-12-31'), 2); // sans relevé avant : écart dans la période
  assert.equal(niveauxGagnes(new Map(), '2026-12-01', '2026-12-31'), 0);
});

test('régularité', () => {
  const j = lireJournal(brut);
  assert.deepEqual(regulariteJour(j, 'mini-cactpot', ['2026-12-27', '2026-12-28', '2026-12-29']), { faits: 1, soirs: 2 });
  assert.deepEqual(regulariteSemaine(j, 'khloe', ['2026-12-22', '2026-12-29']), [false, true]);
  assert.equal(tenus(j, ['khloe', 'carnet-objectifs'], '2026-12-29'), 1);
  assert.equal(soireesDuMois(j.soirs, '2026-12'), 2);
});

test('purge : plus de 400 jours, vingt au plus', () => {
  assert.deepEqual(perimees(['J2025-11-24|a', 'J2025-11-25|a', 'S2025-01-07|k'], '2026-12-30'), ['J2025-11-24|a', 'S2025-01-07|k']);
  const vieux = Array.from({ length: 30 }, (_, i) => `J2020-01-01|r${i}`);
  assert.equal(perimees(vieux, '2026-12-30').length, 20);
});

test('niveau le plus bas du jour : « +1 niveau » compte dès le premier soir', () => {
  const j = lireJournal(['J2026-12-29|@niv=63', 'J2026-12-29|@niv=64']);
  assert.equal(j.niveaux.get('2026-12-29'), 64);
  assert.equal(j.niveauxBas.get('2026-12-29'), 63);
  assert.equal(niveauxGagnes(j.niveaux, '2026-12-01', '2026-12-31', j.niveauxBas), 1);
  // Un relevé d'avant la période l'emporte sur le plus bas du premier jour.
  const k = lireJournal(['J2026-11-30|@niv=60', 'J2026-12-29|@niv=63', 'J2026-12-29|@niv=64']);
  assert.equal(niveauxGagnes(k.niveaux, '2026-12-01', '2026-12-31', k.niveauxBas), 4);
});

test('niveau hors de 1 à 999 : entrée ignorée', () => {
  const j = lireJournal(['J2026-12-29|@niv=99999', 'J2026-12-28|@niv=0', `J2026-12-27|@niv=${'9'.repeat(300)}`]);
  assert.equal(j.niveaux.size, 0);
  assert.equal(j.niveauxBas.size, 0);
});

test('série : un soir postérieur à aujourd’hui (horloge fausse) est ignoré', () => {
  const s = new Set(['2026-12-27', '2026-12-28', '2027-01-05']);
  assert.deepEqual(serie(s, '2026-12-28'), { courante: 2, record: 2 });
  assert.deepEqual(serie(new Set(['2027-01-05']), '2026-12-28'), { courante: 0, record: 0 });
});
