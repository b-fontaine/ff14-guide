// Accès à l'historique des soirs du joueur dans Cloud Firestore (document journal/{uid}, champs ids et maj).
// Remplacé par JournalVide.ts quand le site est construit sans compte (alias @compte/journal).

import { creerDistant } from './distant';

export const distant = creerDistant('journal');
