// Accès aux coches du joueur dans Cloud Firestore (document coches/{uid}, champs ids et maj).
// Remplacé par CochesVide.ts quand le site est construit sans compte (alias @compte/coches).

import { creerDistant } from './distant';

export const distant = creerDistant('coches');
