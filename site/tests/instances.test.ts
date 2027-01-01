import { test } from 'node:test';
import assert from 'node:assert/strict';
import { condition, ecrireRecherche, effectif, etatPastille, instancesVisibles, libelleOnglet, libelleReperes, lireEtat, majuscule, nomAnglais, textesSalle, titrePage } from '../src/lib/instances.ts';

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

test('effectif : une équipe, le nombre seul ; une alliance, le total et les équipes', () => {
  assert.equal(effectif({ joueurs: 4, equipes: 1 }), '4 joueurs');
  assert.equal(effectif({ joueurs: 8, equipes: 1 }), '8 joueurs');
  assert.equal(effectif({ joueurs: 24, equipes: 3 }), '24 joueurs (3 équipes de 8)');
  // le jeu ne donne pas toujours l'effectif d'une équipe : pas d'« équipes de 0 »
  assert.equal(effectif({ joueurs: 0, equipes: 6 }), '0 joueurs');
  assert.equal(effectif({ joueurs: 7, equipes: 2 }), '7 joueurs');
});

test('onglet d\'un boss d\'un seul tenant : son rang et son nom', () => {
  assert.equal(libelleOnglet({ rang: 2, partie: 0, parties: 1, nom: 'ifrit', titre: null }), '2 · Ifrit');
});
test('onglets d\'un boss en plusieurs parties : ni le même numéro, ni le même nom', () => {
  const o = (partie: number, titre: string | null) => libelleOnglet({ rang: 3, partie, parties: 3, nom: 'scylla', titre });
  assert.equal(o(0, 'L\'essentiel'), '3a · Scylla — L\'essentiel');
  assert.equal(o(1, 'Le combat'), '3b · Le combat');
  assert.equal(o(2, null), '3c · Partie 3');
  assert.equal(o(0, null), '3a · Scylla — Partie 1');
  // une partie qui porte le nom du boss : le nom n'est pas répété, et les deux onglets restent distincts
  const f = (partie: number, titre: string) => libelleOnglet({ rang: 3, partie, parties: 2, nom: 'Ferdiad', titre });
  assert.deepEqual([f(0, 'Avant : la salle aux murs'), f(1, 'Ferdiad')], ['3a · Ferdiad — Avant : la salle aux murs', '3b · Ferdiad']);
  assert.equal(f(0, 'Ferdiad'), '3a · Ferdiad');
});

test('textes d\'une salle : un boss a sa salle, un passage est un lieu', () => {
  const boss = textesSalle({ nom: { fr: 'ifrit' }, passage: false });
  assert.equal(boss.alt, 'La salle de Ifrit sur la carte du jeu');
  assert.match(boss.legende, /schémas de ce boss/);
  const passage = textesSalle({ nom: { fr: 'le couloir des Lamentations' }, passage: true });
  assert.equal(passage.alt, 'Le passage « le couloir des Lamentations » sur la carte du jeu');
  assert.doesNotMatch(passage.alt + passage.legende, /boss/);
});

test('textes d\'une salle dont le nom dévoile l\'histoire : le nom n\'y est pas', () => {
  assert.equal(textesSalle({ nom: { fr: 'Zorg' }, passage: false, revelateur: true }).alt, 'La salle de ce boss sur la carte du jeu');
  assert.equal(textesSalle({ nom: { fr: 'Zorg' }, passage: true, revelateur: true }).alt, 'Ce passage sur la carte du jeu');
});

test('repères de la carte : des boss, ou des étapes s\'il y a un passage', () => {
  assert.equal(libelleReperes(0, [{ passage: true }]), '');
  assert.equal(libelleReperes(2, [{ passage: false }, { passage: false }]), ', 2 boss numérotés');
  assert.equal(libelleReperes(3, [{ passage: true }, { passage: false }, { passage: false }]), ', 3 étapes numérotées (boss et passages)');
  // un passage que la carte ne situe pas : les numéros affichés restent ceux d'étapes
  assert.equal(libelleReperes(2, [{ passage: true }, { passage: false }, { passage: false }]), ', 2 étapes numérotées (boss et passages)');
});

test('titre de l\'onglet : il suit la difficulté affichée', () => {
  const T = 'Le Cratère des Tisons — Une heure en Éorzéa';
  assert.equal(titrePage(T, 'Le Cratère des Tisons', 'Le Cratère des Tisons (extrême)'), 'Le Cratère des Tisons (extrême) — Une heure en Éorzéa');
  assert.equal(titrePage(T, 'Le Cratère des Tisons', 'Le Cratère des Tisons'), T);
  assert.equal(titrePage('Autre titre', 'Le Cratère des Tisons', 'X'), 'Autre titre');
  assert.equal(titrePage(T, '', 'X'), T);
});
