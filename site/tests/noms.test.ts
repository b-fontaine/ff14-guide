import { test } from 'node:test';
import assert from 'node:assert/strict';
import { basculer, libelleBascule, libelleBoss, libelleTitre, lireChoix, marques, marquesDeLaPage, masquerPage, neutraliser, nomsAffiches } from '../src/lib/noms.ts';
import type { Instance } from '../src/lib/instances.ts';

// Noms inventés : aucun test ne cite un vrai nom du jeu qui dévoilerait l'histoire.
const boss = (fr: string, en: string, plus = {}) => ({ id: fr, nom: { fr, en }, passage: false, revelateur: false, point: null, salle: null, parties: [], ...plus });
const quete = (fr: string, en: string) => ({ quete: { fr, en } });
const diff = (cle: string, fr: string, en: string, plus = {}) => ({
  cle, nom: { fr, en }, ouverture: { niv: 100, chapitre: 14, epopee: 14, coche: null, quetes: 1 }, deblocage: [], boss: [], ...plus,
});
const fiche = (plus = {}) =>
  ({
    slug: 'essai',
    type: 'defi',
    niv: 100,
    nom: { fr: "l'Éveil de Zorg", en: 'The Waking of Zorg' },
    titre_revelateur: true,
    difficultes: [
      diff('normal', "l'Éveil de Zorg", 'The Waking of Zorg', { deblocage: [quete('Retrouvailles', 'Reunion'), { texte: 'Parlez.' }], boss: [boss('reine Zorgua', 'Queen Zorgua')] }),
      diff('extreme', "l'Éveil de Zorg (extrême)", 'The Minstrel’s Zorg', { deblocage: [quete('Chant', 'Song')] }),
    ],
    ...plus,
  }) as unknown as Instance;
const M = marques([fiche()]);
const MB = marques([fiche({ titre_revelateur: false, difficultes: [diff('normal', 'x', 'x', { boss: [boss('premier', 'First'), boss('reine Zorgua', 'Queen Zorgua', { revelateur: true })] })] })]);

// --- Affiché ou masqué
const P = (chapitre: number, regle = true) => ({ chapitre, regle });
test('sans profil réglé : masqué, même si le profil par défaut vaut le dernier chapitre', () => assert.equal(nomsAffiches(undefined, P(15, false), 14), false));
test('profil avant le chapitre, ou en train de le jouer : masqué', () => {
  assert.equal(nomsAffiches(undefined, P(13), 14), false);
  assert.equal(nomsAffiches(undefined, P(14), 14), false);
});
test('profil après le chapitre : affiché', () => assert.equal(nomsAffiches(undefined, P(15), 14), true));
test('chapitre inconnu (0) : jamais affiché d\'office', () => assert.equal(nomsAffiches(undefined, P(15), 0), false));
test('le choix du joueur l\'emporte sur le profil', () => {
  assert.equal(nomsAffiches(true, P(15, false), 14), true);
  assert.equal(nomsAffiches(false, P(15), 14), false);
});
test('basculer puis rebasculer ne laisse aucun choix : le profil décide de nouveau', () => {
  const c = basculer({ autre: true }, 'essai', P(3), 14);
  assert.deepEqual(c, { autre: true, essai: true });
  assert.deepEqual(basculer(c, 'essai', P(3), 14), { autre: true });
});
test('remasquer un nom que le profil affiche est retenu', () => {
  const c = basculer({}, 'essai', P(15), 14);
  assert.deepEqual(c, { essai: false });
  assert.deepEqual(basculer(c, 'essai', P(15), 14), {});
});
test('choix illisible ou de forme inattendue : ignoré', () => {
  assert.deepEqual(lireChoix(null), {});
  assert.deepEqual(lireChoix('{'), {});
  assert.deepEqual(lireChoix('[1]'), {});
  assert.deepEqual(lireChoix('null'), {});
  assert.deepEqual(lireChoix('{"a":true,"b":"x","c":false}'), { a: true, c: false });
});
test('libellé du bouton', () => {
  assert.equal(libelleBascule(false, false), 'Afficher le nom');
  assert.equal(libelleBascule(true, false), 'Masquer le nom');
  assert.equal(libelleBascule(false, true), 'Afficher les noms');
});

// --- Libellés neutres
test('titre neutre : type et niveau', () => assert.equal(libelleTitre(fiche()), 'Défi de niveau 100 (nom masqué)'));
test('boss neutre : sa place parmi les boss, les passages à part', () => {
  const b = { passage: false }, p = { passage: true };
  assert.equal(libelleBoss([b], 0), 'Boss');
  assert.equal(libelleBoss([p, b], 1), 'Boss');
  assert.deepEqual([0, 1, 2, 3].map((i) => libelleBoss([b, p, b, b], i)), ['Premier boss', 'Passage', 'Boss 2', 'Dernier boss']);
});

// --- Marques
test('fiche sans drapeau : aucune marque, la page est rendue telle quelle', () => {
  const m = marques([fiche({ titre_revelateur: false })]);
  assert.deepEqual(m, []);
  const html = "<p title='x'>l&#39;Éveil de Zorg<br>";
  assert.equal(masquerPage(html, m), html);
});

test('nom de boss tout en minuscules, donc nom commun : cherché dans la page de sa fiche, pas ailleurs', () => {
  const m = marques([fiche({ titre_revelateur: false, difficultes: [diff('normal', 'x', 'x', { boss: [boss('gardien', 'Zorgon', { revelateur: true })] })] })]);
  assert.equal(neutraliser('Le Gardien charge', marquesDeLaPage(m, '/base/instances/essai/')), 'Le [nom masqué] charge');
  const ailleurs = marquesDeLaPage(m, '/base/instances/autre/');
  assert.equal(neutraliser('Le Gardien charge', ailleurs), 'Le Gardien charge');
  assert.equal(neutraliser('Battre Zorgon', ailleurs), 'Battre [nom masqué]');
});

// --- Texte simple
test('texte entier : libellé complet, article compris', () => {
  assert.equal(neutraliser("L'Éveil de Zorg", M), 'Défi de niveau 100 (nom masqué)');
  assert.equal(neutraliser('The Waking of Zorg', M), 'Défi de niveau 100 (nom masqué)');
});
test('nom dans une phrase, avec une apostrophe typographique ou un suffixe de difficulté', () => {
  assert.equal(neutraliser('Finir l’Éveil de Zorg ce soir', M), 'Finir l’[nom masqué] ce soir');
  assert.equal(neutraliser("L'Éveil de Zorg (extrême)", M), "L'[nom masqué] (extrême)");
});
test('mot plus long ou autre casse : pas touché', () => {
  assert.equal(neutraliser('Éveil de Zorgon', M), 'Éveil de Zorgon');
  assert.equal(neutraliser('éveil de zorg', M), 'éveil de zorg');
});
test('nom en minuscule dans les données : trouvé avec sa majuscule', () => assert.equal(neutraliser('Reine Zorgua attaque', MB), '[nom masqué] attaque'));
test('nom de quête : masqué seul ou entre guillemets, pas comme mot courant', () => {
  assert.equal(neutraliser('Retrouvailles', M), 'Quête (nom masqué)');
  assert.equal(neutraliser('Terminer « Retrouvailles » avant', M), 'Terminer « [nom masqué] » avant');
  assert.equal(neutraliser('Retrouvailles entre amis', M), 'Retrouvailles entre amis');
});
test('nom de quête qui commence par un article, ou donné entre parenthèses', () => {
  const m = marquesDeLaPage(marques([fiche({ difficultes: [diff('normal', 'x', 'x', { deblocage: [quete("L'épreuve des vents", 'Song')] })] })]), '/notes/');
  assert.equal(neutraliser("Finir « L'épreuve des vents » (Song)", m), 'Finir « [nom masqué] » ([nom masqué])');
  assert.equal(neutraliser("L'épreuve des vents", m), 'Quête (nom masqué)');
});
test('nom de plusieurs mots sans majuscule : masqué partout', () => {
  const m = marquesDeLaPage(marques([fiche({ difficultes: [diff('normal', 'la tour oubliée', 'x')] })]), '/parcours/');
  assert.equal(neutraliser('Entrer dans la tour oubliée', m), 'Entrer dans la [nom masqué]');
});
test('le titre seul ne marque pas les boss, un boss seul ne marque pas le titre', () => {
  assert.equal(neutraliser('reine Zorgua', M), 'reine Zorgua');
  assert.equal(neutraliser("L'Éveil de Zorg", MB), "L'Éveil de Zorg");
});

// --- Page HTML
/** Ce qu'on lit avant tout script : sans les éléments cachés ni les balises. */
const lisible = (html: string) => html.replace(/<span data-nom-reel hidden>[\s\S]*?<\/span>/g, '').replace(/<[^>]*>/g, '');
const page = (html: string, m = M) => masquerPage(html, m);

test('texte : libellé visible, nom gardé dans un élément caché, bouton qui le révèle', () => {
  const h = page('<h3>L&#39;Éveil de Zorg</h3>');
  assert.equal(lisible(h), 'Défi de niveau 100 (nom masqué)');
  assert.match(h, /data-nom="essai" data-nom-ch="14"/);
  assert.match(h, /<button type="button"[^>]* data-nom-afficher[^>]* disabled>/);
  assert.match(h, /<span data-nom-reel hidden>L&#39;Éveil de Zorg<\/span>/);
});
test('dans un lien, un bouton, un libellé, un résumé : pas de bouton imbriqué', () => {
  for (const [o, f] of [['<a href="/x/">', '</a>'], ['<button>', '</button>'], ['<label>', '</label>'], ['<summary>', '</summary>']]) {
    const h = page(`${o}<b>Éveil de Zorg</b>${f}`);
    assert.doesNotMatch(h, /data-nom-afficher/);
    assert.equal(lisible(h), 'Défi de niveau 100 (nom masqué)');
  }
});
test('après le lien fermé, le bouton revient', () => assert.match(page('<a href="/">x</a> <img src="a.png"><p>Éveil de Zorg</p>'), /data-nom-afficher/));
test('titre et option : texte neutre, sans balise', () => {
  assert.equal(page('<title>L\'Éveil de Zorg — Site</title>'), "<title>L'[nom masqué] — Site</title>");
  assert.equal(page('<option>Éveil de Zorg</option>'), '<option>Défi de niveau 100 (nom masqué)</option>');
});
test('étiquette d\'un schéma : masquée puis affichable, avec les éléments que SVG admet', () => {
  const h = page('<svg><text x="1">Éveil de Zorg</text></svg>');
  assert.match(h, /<tspan data-nom-neutre>Défi de niveau 100 \(nom masqué\)<\/tspan><tspan data-nom-reel hidden>Éveil de Zorg<\/tspan>/);
  assert.doesNotMatch(h, /<(?:span|button)/);
});
test('attributs : neutralisés, sauf les adresses et les noms réels réservés au script', () => {
  assert.equal(page('<img alt="Carte : Éveil de Zorg" src="/Éveil de Zorg.png">'), '<img alt="Carte : [nom masqué]" src="/Éveil de Zorg.png">');
  const reel = '<div data-noms-reels="{&#34;normal&#34;:&#34;L\'Éveil de Zorg&#34;}"></div>';
  assert.equal(page(reel), reel);
  assert.equal(page('<b data-carte-points="[{&#34;nom&#34;:&#34;Retrouvailles&#34;}]"></b>'), '<b data-carte-points="[{&#34;nom&#34;:&#34;[nom masqué]&#34;}]"></b>');
});
test('un nom déjà caché par la page, un script et un commentaire ne sont pas touchés', () => {
  const h = '<span data-nom-reel hidden>Éveil <i>x</i> Éveil de Zorg</span><script>var a = "Éveil de Zorg" < 2;</script><!-- Éveil de Zorg -->';
  assert.equal(page(h), h);
});
test('la page d\'une fiche marquée porte data-nom : son contenu reste masqué', () => {
  assert.equal(lisible(page('<div data-nom="essai" data-nom-ch="14"><p>Éveil de Zorg</p></div>')), 'Défi de niveau 100 (nom masqué)');
});
test('le nom anglais qui suit le français ne répète pas le libellé', () => {
  const h = page('<p><span>Retrouvailles</span> <span lang="en">Reunion</span></p>');
  assert.equal(lisible(h), 'Quête (nom masqué) ');
  assert.match(h, /<span data-nom-reel hidden>Reunion<\/span>/);
});
test('un nom anglais seul garde un libellé', () => {
  assert.equal(lisible(page('<p>Retrouvailles</p><p>puis</p><span lang="en">Reunion</span>')), 'Quête (nom masqué)puisQuête (nom masqué)');
});
test('data-nom-reel sans hidden (collections) : le nom est visible, donc masqué', () =>
  assert.equal(lisible(page('<span class="c-nom" data-nom-reel><b>Éveil de Zorg</b></span>')), 'Défi de niveau 100 (nom masqué)'));
test('un script qui contient « <lettre » ne découvre pas la suite de la page', () => {
  const h = page('<script>for(let i=0;i<n;i++)f("Éveil de Zorg")</script><p>Éveil de Zorg</p>');
  assert.match(h, /^<script>for\(let i=0;i<n;i\+\+\)f\("Éveil de Zorg"\)<\/script>/);
  assert.equal(lisible(h.slice(h.indexOf('</script>'))), 'Défi de niveau 100 (nom masqué)');
});
test('un nom coupé par une balise est signalé, un nom masqué ou caché ne l\'est pas', () => {
  const vus: string[] = [];
  masquerPage('<p>Éveil <em>de</em> Zorg</p><p>Éveil de Zorg</p><span data-nom-reel hidden>Éveil de Zorg</span>', M, (nom) => vus.push(nom));
  assert.deepEqual(vus, ['Éveil de Zorg']);
  vus.length = 0;
  masquerPage('<ul><li>Éveil de</li><li>Zorg</li></ul>', M, (nom) => vus.push(nom));
  assert.deepEqual(vus, []);
});
test('nom partagé par deux fiches : la sienne dans sa page, la plus tardive ailleurs', () => {
  const f = (slug: string, chapitre: number) =>
    fiche({ slug, titre_revelateur: false, difficultes: [diff('normal', 'x', 'x', { ouverture: { chapitre }, boss: [boss('Zorgua', 'Zorgua', { revelateur: true })] })] });
  const toutes = marques([f('tot', 3), f('tard', 5), f('moyen', 4)]);
  const slugs = (chemin: string) => marquesDeLaPage(toutes, chemin).map((m) => m.slug);
  assert.deepEqual(slugs('/instances/tot/'), ['tot']);
  assert.deepEqual(slugs('/instances/moyen/'), ['moyen']);
  assert.deepEqual(slugs('/parcours/'), ['tard']);
  assert.deepEqual(marquesDeLaPage(marques([f('tot', 3), f('inconnu', 0)]), '/parcours/').map((m) => m.slug), ['inconnu']);
});
test('quête qui porte le nom d\'une extension : jamais masquée', () => {
  const f = fiche({ difficultes: [diff('normal', 'x', 'x', { deblocage: [quete('Vers le nord', 'Heavensward')] })] });
  const m = marques([f], ['Heavensward']);
  assert.equal(neutraliser('Heavensward', m), 'Heavensward');
  assert.equal(neutraliser('Vers le nord', m), 'Quête (nom masqué)');
});
test('nom de plusieurs mots : trouvé avec ou sans majuscule initiale', () => {
  const m = marques([fiche({ titre_revelateur: false, difficultes: [diff('normal', 'x', 'x', { boss: [boss('Reine Zorgua', 'Queen', { revelateur: true })] })] })]);
  assert.equal(neutraliser('La reine Zorgua frappe', m), 'La [nom masqué] frappe');
});
test('masquer deux fois donne la même page', () => {
  const h = page('<h3 title="Éveil de Zorg">L\'Éveil de Zorg</h3><p>Vers « Retrouvailles »</p>');
  assert.equal(page(h), h);
});
