import { test } from 'node:test';
import assert from 'node:assert/strict';
import { condition, ecrireRecherche, etatPastille, instancesVisibles, lireEtat, majuscule, nomAnglais } from '../src/lib/instances.ts';

const D = ['normal', 'brutal', 'extreme'];
test('adresse vide : première difficulté, vue Lire, tank', () =>
  assert.deepEqual(lireEtat('', D, null), { d: 'normal', vue: 'lire', role: 'tank' }));
test('adresse complète', () =>
  assert.deepEqual(lireEtat('?d=extreme&vue=rappel', D, 'soin'), { d: 'extreme', vue: 'rappel', role: 'soin' }));
test('valeurs inconnues ignorées', () =>
  assert.deepEqual(lireEtat('?d=fatal&vue=x', D, 'mage'), { d: 'normal', vue: 'lire', role: 'tank' }));
test('aller-retour', () => assert.equal(ecrireRecherche({ d: 'extreme', vue: 'rappel', role: 'dps' }, D), '?d=extreme&vue=rappel'));
test('état par défaut : adresse nue', () => assert.equal(ecrireRecherche({ d: 'normal', vue: 'lire', role: 'dps' }, D), ''));

const O = { niv: 50, chapitre: 2, epopee: null, coche: 'p:mission-20004', quetes: 1 };
test('coche faite : ouverte', () => assert.equal(etatPastille(O, { niveau: 60, chapitre: 5, regle: true }, new Set(['p:mission-20004'])), 'ouverte'));
test('niveau insuffisant : à débloquer', () => assert.equal(etatPastille(O, { niveau: 30, chapitre: 5, regle: true }, new Set()), 'a-debloquer'));
test('coche absente : à débloquer', () => assert.equal(etatPastille(O, { niveau: 60, chapitre: 5, regle: true }, new Set()), 'a-debloquer'));
test('épopée dépassée : ouverte', () => assert.equal(etatPastille({ ...O, coche: null, epopee: 2 }, { niveau: 60, chapitre: 3, regle: true }, new Set()), 'ouverte'));
test('chapitre en cours : neutre', () => assert.equal(etatPastille({ ...O, coche: null, epopee: 2 }, { niveau: 60, chapitre: 2, regle: true }, new Set()), 'neutre'));
test('ni coche ni épopée : neutre', () => assert.equal(etatPastille({ ...O, coche: null }, { niveau: 60, chapitre: 5, regle: true }, new Set()), 'neutre'));
test('profil non réglé : jamais à débloquer', () => assert.equal(etatPastille(O, { niveau: 100, chapitre: 15, regle: false }, new Set()), 'neutre'));
test('condition', () => assert.equal(condition({ niv: 50, il: 70, ouverture: O }), 'niv. 50 · IL 70 · 1 quête'));
test('condition sans IL ni quête', () => assert.equal(condition({ niv: 15, il: 0, ouverture: { ...O, quetes: 0 } }), 'niv. 15'));
test('condition au pluriel', () => assert.equal(condition({ niv: 15, il: 0, ouverture: { ...O, quetes: 2 } }), 'niv. 15 · 2 quêtes'));
test('majuscule initiale', () => {
  assert.equal(majuscule('faust'), 'Faust');
  assert.equal(majuscule('ancien capitaine Madison'), 'Ancien capitaine Madison');
  assert.equal(majuscule('élégie'), 'Élégie');
  assert.equal(majuscule(''), '');
});
test('nom anglais affiché seulement s\'il diffère', () => {
  assert.equal(nomAnglais({ fr: 'Sastasha', en: 'Sastasha' }), null);
  assert.equal(nomAnglais({ fr: 'faust', en: 'Faust' }), null);
  assert.equal(nomAnglais({ fr: '', en: '' }), null);
  assert.equal(nomAnglais({ fr: 'le Cratère des Tisons', en: 'The Bowl of Embers' }), 'The Bowl of Embers');
});

test('instances visibles : brouillons écartés sauf JOBS_BROUILLONS=1, comme les jobs', () => {
  const liste = [{ slug: 'a', brouillon: false }, { slug: 'b', brouillon: true }];
  assert.deepEqual(instancesVisibles(liste, undefined).map((i) => i.slug), ['a']);
  for (const valeur of ['0', 'oui', 'true', ' 1']) assert.deepEqual(instancesVisibles(liste, valeur).map((i) => i.slug), ['a']);
  assert.deepEqual(instancesVisibles(liste, '1').map((i) => i.slug), ['a', 'b']);
  assert.deepEqual(instancesVisibles([{ slug: 'b', brouillon: true }], undefined), []);
});
