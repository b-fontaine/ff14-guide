import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  MAX_ETAPES,
  MAX_LIGNES,
  aDebloquer,
  cibleDeblocage,
  deblocageACocher,
  etapes,
  lignes,
  ouverte,
  palier,
  parQuoiCommencer,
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
  assert.deepEqual(r, { visibles: ['b', 'c'], faites: 1, aPortee: 3, plusTard: 1, carnet: [] });
  const tout = etapes(['a', 'b', 'c'], fiches, new Set(['a', 'b', 'c']), portee);
  assert.deepEqual(tout.visibles, []);
  assert.deepEqual(etapes([], fiches, new Set(), portee), { visibles: [], faites: 0, aPortee: 0, plusTard: 0, carnet: [] });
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

test('deblocageACocher : un seul ouvreur, sinon rien', () => {
  assert.equal(deblocageACocher(rdv('x', { ouvre: ['p:a'] }), new Set()), 'p:a');
  assert.equal(deblocageACocher(rdv('x', { ouvre: ['p:a'] }), new Set(['p:a'])), null);
  assert.equal(deblocageACocher(rdv('x', { ouvre: [] }), new Set()), null);
  // Plusieurs ouvreurs (peuples alliés) : on ne sait pas lequel le joueur a ouvert.
  assert.equal(deblocageACocher(rdv('x', { ouvre: ['p:a', 'p:b'] }), new Set()), null);
});

test("cibleDeblocage : l'entrée, ou la catégorie commune à plusieurs", () => {
  const cat = (id: string) => ({ 'p:a': 'allies', 'p:b': 'allies', 'p:c': 'depart' } as Record<string, string>)[id];
  assert.deepEqual(cibleDeblocage(['p:a'], cat), { sorte: 'item', id: 'p:a' });
  assert.deepEqual(cibleDeblocage(['p:a', 'p:b'], cat), { sorte: 'categorie', id: 'allies' });
  assert.equal(cibleDeblocage(['p:a', 'p:c'], cat), null);
  assert.equal(cibleDeblocage(['p:inconnu'], cat), null);
  assert.equal(cibleDeblocage(['p:a', 'p:inconnu'], cat), null);
  assert.equal(cibleDeblocage([], cat), null);
});

test('etapes : les étapes au carnet ne sont pas montrées mais restent comptées', () => {
  const fiches = new Map<string, Etape>([
    ['a', { id: 'a', niv: 1, ch: 0, essai: false }],
    ['b', { id: 'b', niv: 1, ch: 0, essai: false }],
    ['c', { id: 'c', niv: 99, ch: 0, essai: false }],
  ]);
  const portee = (e: { niv: number }) => e.niv < 50;
  const auCarnet = new Map([['a', 'Ligne A'], ['c', 'Ligne C']]);
  assert.deepEqual(etapes(['a', 'b', 'c'], fiches, new Set(), portee, auCarnet), {
    visibles: ['b'], faites: 0, aPortee: 2, plusTard: 1, carnet: ['Ligne A'],
  });
  // Cochée, l'étape au carnet compte parmi les faites et ne renvoie plus au carnet.
  assert.deepEqual(etapes(['a', 'b'], fiches, new Set(['a', 'b']), portee, auCarnet), {
    visibles: [], faites: 2, aPortee: 2, plusTard: 0, carnet: [],
  });
  // Deux étapes ouvertes par la même ligne : son titre une seule fois.
  const meme = new Map([['a', 'Ligne'], ['b', 'Ligne']]);
  assert.deepEqual(etapes(['a', 'b'], fiches, new Set(), portee, meme).carnet, ['Ligne']);
});

test('parQuoiCommencer', () => {
  const ouverte1 = rdv('o1', { titre: 'Ouverte' });
  const fermee = rdv('f', { titre: 'À débloquer', ouvre: ['p:f'] });
  const base = { faitesCeSoir: new Set<string>(), faits: new Set<string>(), etape: null, soirJoue: false };
  // Une ligne ouverte passe avant une ligne encore à débloquer.
  assert.equal(parQuoiCommencer({ ...base, duJour: [fermee, ouverte1] }), 'Pour commencer : Ouverte.');
  assert.equal(parQuoiCommencer({ ...base, duJour: [fermee] }), 'Pour commencer : À débloquer.');
  assert.equal(parQuoiCommencer({ ...base, duJour: [fermee], faits: new Set(['p:f']) }), 'Pour commencer : À débloquer.');
  assert.equal(
    parQuoiCommencer({ ...base, duJour: [ouverte1], etape: 'Étape' }),
    'Pour commencer : Ouverte. Ensuite : Étape.',
  );
  assert.equal(parQuoiCommencer({ ...base, duJour: [ouverte1], faitesCeSoir: new Set(['o1']), etape: 'Étape' }), 'Pour commencer : Étape.');
  // Rien à proposer : « tout est fait » seulement si le joueur a coché quelque chose ce soir.
  assert.equal(parQuoiCommencer({ ...base, duJour: [] }), "Rien à proposer ici pour l'instant.");
  assert.equal(parQuoiCommencer({ ...base, duJour: [], soirJoue: true }), 'Tout est fait pour ce soir.');
  assert.equal(parQuoiCommencer({ ...base, duJour: [ouverte1], faitesCeSoir: new Set(['o1']), soirJoue: true }), 'Tout est fait pour ce soir.');
});
