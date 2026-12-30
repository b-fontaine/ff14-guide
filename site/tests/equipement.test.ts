import { test } from 'node:test';
import assert from 'node:assert/strict';
import {
  CLE_EQUIPEMENT,
  actionsEnCinqMinutes,
  ecrireIl,
  estPerime,
  idDeAncre,
  lireIl,
  marcheEchelle,
  marcheVivacite,
  materiasPour,
  nombreFr,
  partMateria,
  rolesVisibles,
  effetsDuRole,
} from '../src/lib/equipement.ts';

function memoire(initial: Record<string, string> = {}) {
  const m = new Map(Object.entries(initial));
  return {
    m,
    getItem: (k: string) => m.get(k) ?? null,
    setItem: (k: string, v: string) => void m.set(k, v),
    removeItem: (k: string) => void m.delete(k),
  };
}

/** Stockage bloqué : chaque accès lève, comme un navigateur qui refuse le stockage. */
function stockageQuiEchoue() {
  const echec = (): never => {
    throw new Error('stockage indisponible');
  };
  return { getItem: echec, setItem: echec, removeItem: echec };
}

test('marcheEchelle : prochaine marche à viser', () => {
  const echelle = [{}, { min: 750 }, { min: 780 }, {}, {}];
  assert.equal(marcheEchelle(742, echelle), 1);
  assert.equal(marcheEchelle(750, echelle), 2);
  assert.equal(marcheEchelle(779, echelle), 2);
  assert.equal(marcheEchelle(780, echelle), 3);
  assert.equal(marcheEchelle(null, echelle), null);
});

test('marcheEchelle : une marche sans seuil vaut null comme absent', () => {
  const echelle = [{ min: null }, { min: 750 }, { min: 780 }, { min: null }, { min: null }];
  assert.equal(marcheEchelle(742, echelle), 1);
  assert.equal(marcheEchelle(750, echelle), 2);
  assert.equal(marcheEchelle(779, echelle), 2);
  assert.equal(marcheEchelle(780, echelle), 3);
  assert.equal(marcheEchelle(null, echelle), null);
});

test('marcheEchelle : un niveau d’objet hors bornes ne vise aucune marche', () => {
  const echelle = [{}, { min: 750 }, { min: 780 }, {}, {}];
  assert.equal(marcheEchelle(500, echelle), null);
  assert.equal(marcheEchelle(801, echelle), null);
  assert.equal(marcheEchelle(NaN, echelle), null);
});

test('ecrireIl : valeurs hors bornes ou illisibles', () => {
  for (const v of ['', 'abc', 689, 801, null]) assert.equal(ecrireIl(memoire(), v), null);
});

test('ecrireIl : accepte un nombre ou un texte numérique, arrondit', () => {
  assert.equal(ecrireIl(memoire(), '742'), 742);
  assert.equal(ecrireIl(memoire(), 742.4), 742);
  assert.equal(ecrireIl(memoire(), 690), 690);
  assert.equal(ecrireIl(memoire(), 800), 800);
});

test('lireIl et ecrireIl : aller-retour dans la clé du site', () => {
  const s = memoire();
  assert.equal(lireIl(s), null);
  assert.equal(ecrireIl(s, 742), 742);
  assert.equal(CLE_EQUIPEMENT, 'ff14g:equipement');
  assert.deepEqual(JSON.parse(s.m.get(CLE_EQUIPEMENT)!), { il: 742 });
  assert.equal(lireIl(s), 742);
});

test('ecrireIl : une valeur invalide retire la clé', () => {
  const s = memoire();
  ecrireIl(s, 742);
  assert.equal(ecrireIl(s, 'abc'), null);
  assert.equal(s.m.has(CLE_EQUIPEMENT), false);
});

test('lireIl : contenu illisible, non objet ou hors bornes', () => {
  for (const brut of ['pas du json', '742', 'null', '[742]', '{"il":"742"}', '{"il":689}', '{"il":801}', '{"il":742.5}', '{}']) {
    assert.equal(lireIl(memoire({ [CLE_EQUIPEMENT]: brut })), null, brut);
  }
});

test('stockage qui échoue : pas d’exception', () => {
  assert.equal(lireIl(stockageQuiEchoue()), null);
  assert.equal(ecrireIl(stockageQuiEchoue(), 742), 742);
  assert.equal(ecrireIl(stockageQuiEchoue(), 'abc'), null);
});

test('marcheVivacite : rang, délai et points manquants', () => {
  const m = [
    { delai: 2.5, seuil: 420 },
    { delai: 2.49, seuil: 442 },
    { delai: 2.48, seuil: 527 },
  ];
  assert.deepEqual(marcheVivacite(m, 420), { rang: 0, delai: 2.5, manque: 22 });
  assert.deepEqual(marcheVivacite(m, 300), { rang: 0, delai: 2.5, manque: 142 });
  assert.deepEqual(marcheVivacite(m, 9999), { rang: 2, delai: 2.48, manque: null });
});

test('marcheVivacite : la marche suivante sans seuil ne donne pas de manque', () => {
  const m = [{ delai: 2.5 }, { delai: 2.49, seuil: 442 }, { delai: 2.48 }];
  assert.deepEqual(marcheVivacite(m, 100), { rang: 0, delai: 2.5, manque: 342 });
  assert.deepEqual(marcheVivacite(m, 442), { rang: 1, delai: 2.49, manque: null });
});

test('actionsEnCinqMinutes', () => {
  assert.equal(actionsEnCinqMinutes(2.5), 120);
  assert.equal(actionsEnCinqMinutes(2.46), 121);
});

test('materiasPour : arrondi supérieur', () => {
  assert.equal(materiasPour(86, 54), 2);
  assert.equal(materiasPour(0, 54), 0);
  assert.equal(materiasPour(54, 54), 1);
  assert.equal(materiasPour(55, 54), 2);
});

test('partMateria : ce qui compte et ce qui dépasse le plafond', () => {
  assert.deepEqual(partMateria(270, 300, 54), { gagne: 30, perdu: 24 });
  assert.deepEqual(partMateria(0, 300, 54), { gagne: 54, perdu: 0 });
  assert.deepEqual(partMateria(300, 300, 54), { gagne: 0, perdu: 54 });
  assert.deepEqual(partMateria(310, 300, 54), { gagne: 0, perdu: 54 });
});

test('estPerime : vrai à partir du lendemain de la date', () => {
  assert.equal(estPerime('2027-02-19', new Date('2027-02-19T12:00:00')), false);
  assert.equal(estPerime('2027-02-19', new Date('2027-02-20T00:30:00')), true);
  assert.equal(estPerime('2027-02-19', new Date('2027-02-19T23:59:59')), false);
});

test('nombreFr écrit les délais et les points à la française', () => {
  assert.equal(nombreFr(2.5, 2), '2,50');
  assert.equal(nombreFr(2.46, 2), '2,46');
  assert.equal(nombreFr(0.3, 1), '0,3');
  assert.equal(nombreFr(1212).replace(/\s/g, ' '), '1 212');
  assert.equal(nombreFr(54), '54');
});

test('rolesVisibles : un rôle en brouillon seulement avec les brouillons', () => {
  const roles = {
    tank: { titre: 'Tank', brouillon: true },
    soigneur: { titre: 'Soigneur', brouillon: false },
  };
  assert.deepEqual(rolesVisibles(roles, false).map(([id]) => id), ['soigneur']);
  assert.deepEqual(rolesVisibles(roles, true).map(([id]) => id), ['tank', 'soigneur']);
  assert.deepEqual(rolesVisibles({}, true), []);
});

test('rolesVisibles : un drapeau absent vaut un rôle en brouillon', () => {
  assert.deepEqual(rolesVisibles({ tank: { titre: 'Tank' } }, false), []);
});

test('idDeAncre : identifiant décodé, ou null', () => {
  assert.equal(idDeAncre('#comprendre'), 'comprendre');
  assert.equal(idDeAncre('#selon-votre-job'), 'selon-votre-job');
  assert.equal(idDeAncre('#%C3%A9t%C3%A9'), 'été');
  assert.equal(idDeAncre(''), null);
  assert.equal(idDeAncre('#'), null);
});

test('idDeAncre : une ancre mal encodée ne lève pas', () => {
  assert.equal(idDeAncre('#%E0'), null);
  assert.equal(idDeAncre('#%'), null);
});

test('effetsDuRole : un effet réservé ne paraît que sur la page de son rôle', () => {
  const effets = [{ stat: 'critique' }, { stat: 'tenacite', roles: ['tank'] }];
  assert.deepEqual(effetsDuRole(effets, 'tank').map((e) => e.stat), ['critique', 'tenacite']);
  assert.deepEqual(effetsDuRole(effets, 'soigneur').map((e) => e.stat), ['critique']);
});
