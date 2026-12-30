import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  aProposer, comptes, filtrer, masquee, prix, prochaine, sansAccent, trier,
  type Entree, type Exigence, type Filtre,
} from '../src/lib/collections.ts';

function e(id: string, o: Partial<Entree> = {}): Entree {
  return { id, type: 'monture', fr: id, en: id, famille: 'f1', palier: 1, cout: null,
    exigence: { niv: 10, ch: 1, essai: false }, spoiler: false, fiab: 'R', ...o };
}
const toutes = () => true;
const aucune = () => false;
const ids = (l: Entree[]) => l.map((x) => x.id);

test('aProposer : ignore les cochées, les paliers 3+ et les exigences nulles ou hors de portée', () => {
  const l = [
    e('a'), e('coche'), e('p3', { palier: 3 }), e('sans', { exigence: null }),
    e('loin', { exigence: { niv: 90, ch: 9, essai: false } }),
  ];
  const portee = (x: Exigence) => x.niv < 50;
  assert.deepEqual(ids(aProposer(l, new Set(['coche']), portee, 'tous')), ['a']);
});

test('aProposer : tri par palier, coût (sans coût = 0), nom français', () => {
  const l = [
    e('z', { palier: 2 }),
    e('cher', { cout: { n: 500, monnaie: 'gils' } }),
    e('b'),
    e('a'),
    e('bon', { cout: { n: 100, monnaie: 'gils' } }),
  ];
  assert.deepEqual(ids(aProposer(l, new Set(), toutes, 'tous')), ['a', 'b', 'bon', 'cher', 'z']);
});

test('aProposer : au plus max (défaut 10)', () => {
  const l = Array.from({ length: 15 }, (_, i) => e(`m${String(i).padStart(2, '0')}`));
  assert.equal(aProposer(l, new Set(), toutes, 'tous').length, 10);
  assert.equal(aProposer(l, new Set(), toutes, 'tous', 3).length, 3);
});

test('aProposer : filtre par type', () => {
  const l = [e('m'), e('p', { type: 'mascotte' })];
  assert.deepEqual(ids(aProposer(l, new Set(), toutes, 'mascotte')), ['p']);
});

test('aProposer : renvoie [] quand tout est coché', () => {
  const l = [e('a'), e('b')];
  assert.deepEqual(aProposer(l, new Set(['a', 'b']), toutes, 'tous'), []);
});

test('aProposer : une portée qui accepte tout ne renvoie jamais une exigence nulle', () => {
  const l = [e('sans', { exigence: null }), e('avec')];
  assert.deepEqual(ids(aProposer(l, new Set(), () => true, 'tous')), ['avec']);
});

test('comptes : par famille et type, une famille sans entrée du type est absente', () => {
  const l = [
    e('a', { famille: 'f1' }), e('b', { famille: 'f1' }),
    e('c', { famille: 'f2', type: 'mascotte' }),
  ];
  const faits = new Set(['a', 'c']);
  const tous = comptes(l, faits, 'tous');
  assert.deepEqual(tous.get('f1'), { fait: 1, total: 2 });
  assert.deepEqual(tous.get('f2'), { fait: 1, total: 1 });
  const montures = comptes(l, faits, 'monture');
  assert.deepEqual(montures.get('f1'), { fait: 1, total: 2 });
  assert.equal(montures.has('f2'), false);
});

test('prochaine : la moins chère des manquantes à portée de la famille', () => {
  const l = [
    e('cher', { cout: { n: 900, monnaie: 'gils' } }),
    e('bon', { cout: { n: 100, monnaie: 'gils' } }),
    e('autre', { famille: 'f2' }),
    e('coche'),
    e('hors', { exigence: { niv: 99, ch: 1, essai: false }, cout: { n: 1, monnaie: 'gils' } }),
  ];
  const r = prochaine(l, new Set(['coche']), (x) => x.niv < 50, 'f1', 'tous');
  assert.equal(r?.id, 'bon');
});

test('prochaine : sans exigence connue, jamais ; null si rien', () => {
  const l = [e('sans', { exigence: null })];
  assert.equal(prochaine(l, new Set(), toutes, 'f1', 'tous'), null);
  assert.equal(prochaine([e('a')], new Set(), aucune, 'f1', 'tous'), null);
});

const f0: Filtre = { texte: '', manquantes: false, type: 'tous', famille: '', seul: false };

test('filtrer : texte sans accent ni casse, dans fr et en', () => {
  const l = [e('1', { fr: 'Adamankhélone', en: 'Adamantoise' }), e('2', { fr: 'Autre', en: 'Other' })];
  assert.deepEqual(ids(filtrer(l, { ...f0, texte: 'adamankhelone' }, new Set())), ['1']);
  assert.deepEqual(ids(filtrer(l, { ...f0, texte: ' OTHER ' }, new Set())), ['2']);
});

test('filtrer : sans correspondance renvoie []', () => {
  assert.deepEqual(filtrer([e('1')], { ...f0, texte: 'zzz' }, new Set()), []);
});

test('filtrer : manquantes, type, famille, seul', () => {
  const l = [
    e('a'), e('b'), e('c', { type: 'mascotte' }), e('d', { famille: 'f2' }),
    e('e', { palier: 3 }), e('f', { palier: 4 }),
  ];
  const faits = new Set(['a']);
  assert.deepEqual(ids(filtrer(l, { ...f0, manquantes: true }, faits)), ['b', 'c', 'd', 'e', 'f']);
  assert.deepEqual(ids(filtrer(l, { ...f0, type: 'mascotte' }, faits)), ['c']);
  assert.deepEqual(ids(filtrer(l, { ...f0, famille: 'f2' }, faits)), ['d']);
  assert.deepEqual(ids(filtrer(l, { ...f0, seul: true }, faits)), ['a', 'b', 'c', 'd', 'e']);
  assert.equal(filtrer(l, f0, faits).length, 6);
});

test('trier : palier puis nom, nom, famille puis nom ; copie sans modifier', () => {
  const l = [
    e('x', { fr: 'Zèbre', palier: 1, famille: 'b' }),
    e('y', { fr: 'Éléphant', palier: 2, famille: 'a' }),
    e('z', { fr: 'Abeille', palier: 2, famille: 'b' }),
  ];
  const avant = ids(l);
  assert.deepEqual(ids(trier(l, 'palier')), ['x', 'z', 'y']);
  assert.deepEqual(ids(trier(l, 'nom')), ['z', 'y', 'x']);
  assert.deepEqual(ids(trier(l, 'famille')), ['y', 'z', 'x']);
  assert.notEqual(trier(l, 'nom'), l);
  assert.deepEqual(ids(l), avant);
});

test('masquee : spoiler et exigence nulle ou chapitre au-delà', () => {
  assert.equal(masquee(e('a'), 0), false);
  assert.equal(masquee(e('a', { spoiler: true, exigence: null }), 5), true);
  assert.equal(masquee(e('a', { spoiler: true, exigence: { niv: 1, ch: 3, essai: false } }), 2), true);
  assert.equal(masquee(e('a', { spoiler: true, exigence: { niv: 1, ch: 3, essai: false } }), 3), false);
  assert.equal(masquee(e('a', { spoiler: false, exigence: null }), 0), false);
});

test('prix : séparateur de milliers et monnaie', () => {
  assert.equal(prix({ n: 200000, monnaie: 'PGS' }).replace(/\s/g, ' '), '200 000 PGS');
  assert.equal(prix({ n: 50, monnaie: 'gils' }).replace(/\s/g, ' '), '50 gils');
});

test('sansAccent : minuscules, sans diacritiques, bords nettoyés', () => {
  assert.equal(sansAccent('  Adamankhélone Ça '), 'adamankhelone ca');
});

test("aProposer : une entrée d'étiquette « ? » n'est jamais proposée", () => {
  const l = [e('incertaine', { fiab: '?' }), e('sure', { fiab: 'M' })];
  assert.deepEqual(ids(aProposer(l, new Set(), toutes, 'tous')), ['sure']);
});

test("prochaine : une entrée d'étiquette « ? » n'est jamais conseillée", () => {
  assert.equal(prochaine([e('incertaine', { fiab: '?' })], new Set(), toutes, 'f1', 'tous'), null);
  const r = prochaine([e('a', { fiab: '?' }), e('b')], new Set(), toutes, 'f1', 'tous');
  assert.equal(r?.id, 'b');
});

test('prochaine : jamais une entrée de palier supérieur à 3', () => {
  assert.equal(prochaine([e('dure', { palier: 4 }), e('fermee', { palier: 5 })], new Set(), toutes, 'f1', 'tous'), null);
  const l = [e('p5', { palier: 5 }), e('p3', { palier: 3, cout: { n: 900, monnaie: 'gils' } })];
  assert.equal(prochaine(l, new Set(), toutes, 'f1', 'tous')?.id, 'p3');
});

test('sansAccent : ligatures œ et æ dépliées', () => {
  assert.equal(sansAccent('Œuf de Pâques'), 'oeuf de paques');
  assert.equal(sansAccent('Cæsar'), 'caesar');
  const l = [e('1', { fr: 'Bébé œuf' })];
  assert.deepEqual(ids(filtrer(l, { ...f0, texte: 'oeuf' }, new Set())), ['1']);
});
