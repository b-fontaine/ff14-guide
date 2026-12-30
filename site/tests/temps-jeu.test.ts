import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  ecartJours,
  jourDeJeu,
  jourDeSemaine,
  joursJusqua,
  prochainJour,
  prochaineSemaine,
  semaineDeJeu,
  semainesJusqua,
} from '../src/lib/temps-jeu.ts';

const H = { jour_utc: 15, semaine: { jour: 2, heure_utc: 8 } };
const t = (iso: string) => new Date(iso);

test('le jour de jeu bascule à 15:00 UTC pile', () => {
  assert.equal(jourDeJeu(t('2026-12-29T14:59:59Z'), H), '2026-12-28');
  assert.equal(jourDeJeu(t('2026-12-29T15:00:00Z'), H), '2026-12-29');
  assert.equal(jourDeJeu(t('2026-12-30T00:30:00Z'), H), '2026-12-29'); // 1 h 30 du matin à Paris : même soir
});

test('la semaine bascule le mardi à 08:00 UTC', () => {
  assert.equal(semaineDeJeu(t('2026-12-29T07:59:59Z'), H), '2026-12-22');
  assert.equal(semaineDeJeu(t('2026-12-29T08:00:00Z'), H), '2026-12-29');
  assert.equal(semaineDeJeu(t('2027-01-04T23:00:00Z'), H), '2026-12-29');
});

test('prochaines remises à zéro', () => {
  assert.equal(prochainJour(t('2026-12-29T20:00:00Z'), H).toISOString(), '2026-12-30T15:00:00.000Z');
  assert.equal(prochainJour(t('2026-12-29T15:00:00Z'), H).toISOString(), '2026-12-30T15:00:00.000Z');
  assert.equal(prochaineSemaine(t('2026-12-29T20:00:00Z'), H).toISOString(), '2027-01-05T08:00:00.000Z');
});

test('suites de jours et de semaines, passage d’année compris', () => {
  assert.deepEqual(joursJusqua('2027-01-01', 3), ['2026-12-30', '2026-12-31', '2027-01-01']);
  assert.deepEqual(semainesJusqua('2027-01-05', 2), ['2026-12-29', '2027-01-05']);
  assert.equal(jourDeSemaine('2026-12-29'), 2);
  assert.equal(ecartJours('2026-12-29', '2027-01-01'), 3);
});
