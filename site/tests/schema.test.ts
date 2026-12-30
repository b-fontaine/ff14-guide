import { test } from 'node:test';
import assert from 'node:assert/strict';
import { cheminCone, svgSchema, type Schema } from '../src/lib/schema.ts';

const plein: Schema = {
  boss: { x: 50, y: 40 },
  dangers: [
    { forme: 'cone', x: 50, y: 40, angle: 0, ouverture: 70, rayon: 35 },
    { forme: 'cercle', x: 60, y: 60, r: 8 },
    { forme: 'bande', x1: 50, y1: 5, x2: 50, y2: 95, largeur: 18 },
    { forme: 'anneau', x: 50, y: 50, r_int: 15, r_ext: 40 },
  ],
  surs: [{ x: 20, y: 50, r: 10 }],
  objets: [{ x: 50, y: 80, etiquette: 'clou' }],
  fleches: [[45, 55, 50, 75]],
  roles: { tank: [[50, 28]], soin: [[70, 58]], dps: [[45, 55], [55, 55]] },
};

test('cône vers le nord : pointe au boss, arc au-dessus', () => {
  assert.equal(
    cheminCone({ x: 50, y: 40, angle: 0, ouverture: 90, rayon: 20 }),
    'M50 40 L35.86 25.86 A20 20 0 0 1 64.14 25.86 Z',
  );
});

test('un jeton par position, avec son rôle et sa lettre', () => {
  const svg = svgSchema(plein, { fond: null, alt: 'x' });
  assert.equal(svg.match(/data-role="dps"/g)?.length, 2);
  assert.equal(svg.match(/data-role="tank"/g)?.length, 1);
  assert.equal(svg.match(/data-role="soin"/g)?.length, 1);
  assert.match(svg, /<g class="jeton" data-role="dps"><circle[^>]*\/><text[^>]*>D<\/text>/);
  assert.match(svg, /data-role="tank"><circle[^>]*\/><text[^>]*>T</);
  assert.match(svg, /data-role="soin"><circle[^>]*\/><text[^>]*>S</);
});

test('fond présent : une image ; fond absent : un rectangle', () => {
  const avec = svgSchema(plein, { fond: '/cartes/salle.png', alt: 'x' });
  assert.match(avec, /<image [^>]*href="\/cartes\/salle\.png"/);
  assert.doesNotMatch(avec, /schema-sans-fond/);
  const sans = svgSchema(plein, { fond: null, alt: 'x' });
  assert.match(sans, /<rect class="schema-sans-fond"/);
  assert.doesNotMatch(sans, /<image/);
});

test('les quatre formes de danger sont rendues', () => {
  const svg = svgSchema(plein, { fond: null, alt: 'x' });
  assert.equal(svg.match(/class="schema-danger"/g)?.length, 4);
  assert.match(svg, /<circle class="schema-danger" cx="60" cy="60" r="8"/);
  assert.match(svg, /<path class="schema-danger" d="M50 40 L/);
  assert.match(svg, /<path class="schema-danger" d="M41 5 L41 95 L59 95 L59 5 Z"/);
  assert.match(svg, /<path class="schema-danger" fill-rule="evenodd"/);
});

test('le texte alternatif et les étiquettes sont échappés', () => {
  const svg = svgSchema(
    { ...plein, objets: [{ x: 1, y: 2, etiquette: '<b>&"' }] },
    { fond: null, alt: 'a"<b' },
  );
  assert.match(svg, /aria-label="a&quot;&lt;b"/);
  assert.match(svg, />&lt;b&gt;&amp;&quot;</);
  assert.doesNotMatch(svg, /<b>/);
});

test('un schéma sans dangers ni objets reste valide', () => {
  const svg = svgSchema({ roles: { tank: [[50, 50]] } }, { fond: null, alt: 'vide' });
  assert.match(svg, /^<svg class="schema" viewBox="0 0 100 100" role="img" aria-label="vide">/);
  assert.match(svg, /<\/svg>$/);
  assert.doesNotMatch(svg, /schema-danger|schema-objet|schema-boss/);
  assert.equal(svgSchema({}, { fond: null, alt: 'x' }).includes('jeton'), false);
});
