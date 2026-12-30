import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  MAX_ETAPES,
  MAX_LIGNES,
  aDebloquer,
  etapes,
  lignes,
  ouverte,
  palier,
  plafond,
  proposees,
  titreExtension,
  type Etape,
  type RendezVous,
} from '../src/lib/ce-soir.ts';

function rdv(id: string, surcharge: Partial<RendezVous> = {}): RendezVous {
  return {
    id,
    titre: id,
    rythme: 'jour',
    niv: 1,
    niv_max: null,
    ch: 0,
    essai: false,
    ouvre: [],
    fenetre: null,
    phrase: '',
    note: null,
    ...surcharge,
  };
}

const dix = Array.from({ length: 10 }, (_, i) => rdv(`r${i + 1}`));
const catalogue = [...dix, rdv('haut', { niv: 90 }), rdv('bas', { niv: 1, niv_max: 60 })];
const ids = (l: RendezVous[]) => l.map((r) => r.id);

test('constantes', () => {
  assert.equal(MAX_LIGNES, 8);
  assert.equal(MAX_ETAPES, 2);
});

test('proposees garde le contenu à portée et au niveau', () => {
  assert.deepEqual(ids(proposees(catalogue, 63, (e) => e.niv <= 63)), ids(dix));
});

test('proposees avec une portée toujours fausse', () => {
  assert.deepEqual(proposees(catalogue, 63, () => false), []);
});

test('lignes sans choix : les huit premières', () => {
  assert.deepEqual(ids(lignes(dix, null)), ids(dix.slice(0, 8)));
});

test('lignes suit l\'ordre du catalogue et ignore les inconnus', () => {
  assert.deepEqual(ids(lignes(dix, ['r9', 'inconnu', 'r1'])), ['r1', 'r9']);
});

test('lignes limite à huit', () => {
  assert.equal(lignes(dix, ids(dix)).length, 8);
});

test('lignes avec un choix vide : aucune', () => {
  assert.deepEqual(lignes(dix, []), []);
});

test('aDebloquer', () => {
  assert.equal(aDebloquer(rdv('x', { ouvre: [] }), new Set()), null);
  assert.equal(aDebloquer(rdv('x', { ouvre: ['p:a', 'p:b'] }), new Set(['p:b'])), null);
  assert.equal(aDebloquer(rdv('x', { ouvre: ['p:a', 'p:b'] }), new Set()), 'p:a');
});

test('ouverte : fenêtre par-dessus le samedi', () => {
  const r = rdv('x', { fenetre: { du: 5, au: 1 } });
  for (const j of [5, 6, 0, 1]) assert.equal(ouverte(r, j), true, `jour ${j}`);
  for (const j of [2, 3, 4]) assert.equal(ouverte(r, j), false, `jour ${j}`);
});

test('ouverte : fenêtre simple et absente', () => {
  const r = rdv('x', { fenetre: { du: 2, au: 4 } });
  assert.equal(ouverte(r, 3), true);
  assert.equal(ouverte(r, 5), false);
  for (let j = 0; j < 7; j++) assert.equal(ouverte(rdv('y'), j), true);
});

test('etapes', () => {
  const fiches = new Map<string, Etape>([
    ['a', { id: 'a', niv: 1, ch: 0, essai: false }],
    ['b', { id: 'b', niv: 1, ch: 0, essai: false }],
    ['c', { id: 'c', niv: 1, ch: 0, essai: false }],
    ['d', { id: 'd', niv: 99, ch: 0, essai: false }],
  ]);
  const portee = (e: { niv: number }) => e.niv < 50;
  const r = etapes(['a', 'b', 'c', 'd', 'inconnu'], fiches, new Set(['a']), portee);
  assert.deepEqual(r, { visibles: ['b', 'c'], faites: 1, aPortee: 3, plusTard: 1 });
  const tout = etapes(['a', 'b', 'c'], fiches, new Set(['a', 'b', 'c']), portee);
  assert.deepEqual(tout.visibles, []);
  assert.deepEqual(etapes([], fiches, new Set(), portee), { visibles: [], faites: 0, aPortee: 0, plusTard: 0 });
});

test('palier et plafond', () => {
  const paliers = [
    { niv_min: 51, niv_max: 60 },
    { niv_min: 61, niv_max: 70 },
  ];
  assert.deepEqual(palier(paliers, 63), paliers[1]);
  assert.equal(palier(paliers, 105), null);
  const p = [50, 60, 70, 80, 90, 100];
  assert.equal(plafond(p, 63), 70);
  assert.equal(plafond(p, 70), 80);
  assert.equal(plafond(p, 100), null);
});

test('titreExtension', () => {
  const ext = ['A Realm Reborn', 'Heavensward', 'Stormblood', 'Shadowbringers', 'Endwalker', 'Dawntrail'];
  assert.deepEqual(titreExtension(2, ext), { verbe: 'Préparer', nom: 'Shadowbringers' });
  assert.deepEqual(titreExtension(5, ext), { verbe: 'Terminer', nom: 'Dawntrail' });
  assert.deepEqual(titreExtension(0, ext), { verbe: 'Préparer', nom: 'Heavensward' });
});
