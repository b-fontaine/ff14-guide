// Page d'instance : difficulté, vue et rôle (adresse et stockage local) ; sommaire : état des pastilles.
import { CLE_ROLE, EVT_PASTILLES, ecrireRecherche, etatPastille, lireEtat, type EtatPage, type Ouverture } from '../lib/instances';
import { EVT_FAIT, EVT_PROFIL, lireFaits, lireProfil } from '../lib/profil';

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

  const rendre = () => {
    document.documentElement.dataset.roleChoisi = etat.role;
    page.dataset.d = etat.d;
    page.dataset.vue = etat.vue;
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
