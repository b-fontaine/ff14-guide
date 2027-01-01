// Page d'instance : difficulté, vue et rôle (adresse et stockage local), titre de l'onglet ; sommaire : état des pastilles.
import { CLE_ROLE, EVT_PASTILLES, ecrireRecherche, etatPastille, lireEtat, titrePage, type EtatPage, type Ouverture } from '../lib/instances';
import { EVT_NOMS } from '../lib/noms';
import { EVT_FAIT, EVT_PROFIL, lireFaits, lireProfil } from '../lib/profil';
import { nomsVisibles } from './noms';

function roleStocke(): string | null {
  try {
    return localStorage.getItem(CLE_ROLE);
  } catch {
    return null;
  }
}

const page = document.querySelector<HTMLElement>('[data-instance]');
if (page) {
  const difficultes = (page.dataset.difficultes ?? '').split(',').filter(Boolean);
  let etat: EtatPage = lireEtat(location.search, difficultes, roleStocke());
  const boutons = [...document.querySelectorAll<HTMLElement>('[data-regle]')];
  // Noms par difficulté, présents seulement s'ils diffèrent ou si la page les masque : le titre de l'onglet suit alors
  // la difficulté affichée. Masqués, ils sont dans data-noms-reels, et le titre servi est neutre (data-titre-neutre).
  let titres: Record<string, string> = {};
  try {
    titres = JSON.parse(page.dataset.titres ?? page.dataset.nomsReels ?? '{}') as Record<string, string>;
  } catch {
    /* attribut illisible : le titre reste celui de la page */
  }
  const titreInitial = document.title;

  const rendre = () => {
    document.documentElement.dataset.roleChoisi = etat.role;
    page.dataset.d = etat.d;
    page.dataset.vue = etat.vue;
    const neutre = page.dataset.titreNeutre;
    if (neutre && !nomsVisibles(page)) document.title = titreInitial;
    else if (titres[etat.d]) document.title = titrePage(titreInitial, neutre ?? titres[difficultes[0]] ?? '', titres[etat.d]);
    for (const b of boutons) {
      b.setAttribute('aria-pressed', String(etat[b.dataset.regle as 'role' | 'd' | 'vue'] === b.dataset.valeur));
    }
  };

  for (const b of boutons) {
    b.addEventListener('click', () => {
      const regle = b.dataset.regle as 'role' | 'd' | 'vue';
      etat = lireEtat(
        ecrireRecherche({ ...etat, [regle]: b.dataset.valeur }, difficultes),
        difficultes,
        regle === 'role' ? (b.dataset.valeur ?? null) : etat.role,
      );
      if (regle === 'role') {
        try {
          localStorage.setItem(CLE_ROLE, etat.role);
        } catch {
          /* stockage indisponible : le rôle vaut pour la page */
        }
      } else {
        history.replaceState(null, '', location.pathname + ecrireRecherche(etat, difficultes) + location.hash);
      }
      rendre();
    });
  }
  window.addEventListener(EVT_NOMS, rendre);
  rendre();
}

const pastilles = [...document.querySelectorAll<HTMLElement>('[data-pastille]')];
if (pastilles.length) {
  const rendrePastilles = () => {
    const p = lireProfil();
    const faits = lireFaits();
    for (const el of pastilles) {
      try {
        el.dataset.etat = etatPastille(JSON.parse(el.dataset.ouverture ?? '') as Ouverture, p, faits);
      } catch {
        el.dataset.etat = 'neutre';
      }
    }
    window.dispatchEvent(new Event(EVT_PASTILLES));
  };
  window.addEventListener(EVT_PROFIL, rendrePastilles);
  window.addEventListener(EVT_FAIT, rendrePastilles);
  rendrePastilles();
}
