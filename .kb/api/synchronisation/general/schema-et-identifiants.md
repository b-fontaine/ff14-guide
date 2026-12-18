---
id: api.synchronisation.general.schema-et-identifiants
titre: Schéma SQLite et identifiants stables
type: reference
resume: 'Clés : ID Lodestone du personnage (petit entier), ID de compagnie libre en TEXTE (dépasse l''entier signé 64 bits), hachages de la base de données ; les jalons non lisibles sont déclarés par le joueur.'
tags: [schema, sqlite, identifiants, cle]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: V
sources: [sources/api/personnage-editeur.md#synchronisation-general, sources/api/personnage-editeur.md#editeur-recherche-aventuriers]
liens: [api.personnage.collections.ffxiv-collect-api, api.editeur.base-de-donnees-eorzea.structure-url, api.synchronisation.general.carrefour]
---
Schéma indicatif, exécuté avec `sqlite3` de Python le 2026-12-06 [V] (insertions et suppression en cascade vérifiées).

```sql
PRAGMA foreign_keys = ON;
CREATE TABLE personnage (
  lodestone_id INTEGER PRIMARY KEY, nom TEXT NOT NULL, monde TEXT NOT NULL,
  verifie_le TEXT, consent_le TEXT NOT NULL, maj_le TEXT, supprime_le TEXT);
CREATE TABLE lecture (
  lodestone_id INTEGER NOT NULL REFERENCES personnage ON DELETE CASCADE,
  page TEXT NOT NULL, statut INTEGER NOT NULL, etag TEXT, lu_le TEXT NOT NULL,
  patch_jeu TEXT, hash_corps TEXT, PRIMARY KEY (lodestone_id, page));
CREATE TABLE job_niveau (
  lodestone_id INTEGER NOT NULL REFERENCES personnage ON DELETE CASCADE,
  job TEXT NOT NULL, niveau INTEGER, PRIMARY KEY (lodestone_id, job)); -- NULL = non débloqué
CREATE TABLE possession (
  lodestone_id INTEGER NOT NULL REFERENCES personnage ON DELETE CASCADE,
  type TEXT NOT NULL, ref TEXT NOT NULL, source TEXT NOT NULL,        -- lodestone|ffxivcollect|manuel
  PRIMARY KEY (lodestone_id, type, ref));
CREATE TABLE jalon_declare (                                          -- ce que le Lodestone ne dit pas
  lodestone_id INTEGER NOT NULL REFERENCES personnage ON DELETE CASCADE,
  cle TEXT NOT NULL, valeur TEXT NOT NULL, declare_le TEXT NOT NULL,
  PRIMARY KEY (lodestone_id, cle));
CREATE TABLE actualite (id TEXT PRIMARY KEY, region TEXT NOT NULL, categorie TEXT,
  titre TEXT, publie_le TEXT, debut TEXT, fin TEXT);
CREATE TABLE etat_sync (cle TEXT PRIMARY KEY, valeur TEXT);           -- patch_courant, dernier_flux…
```

Identifiants à connaître :
- Personnage : ID Lodestone, entier ; sert aussi chez FFXIV Collect ([[api.personnage.collections.ffxiv-collect-api]]).
- **Compagnie libre : `9236038410806755330` est plus grand que 9 223 372 036 854 775 807 ; insérer cet entier dans une colonne `INTEGER PRIMARY KEY` de SQLite a donné « datatype mismatch » [V]** : stocker en `TEXT`.
- Actualités : hachage de 40 caractères hexadécimaux dans l'URL `news/detail/<hachage>` [O].
- Base de données d'Éorzéa : (type, hachage de 11 caractères) ; **pas** l'ID numérique du jeu ([[api.editeur.base-de-donnees-eorzea.structure-url]]).
- Noms et mondes changent : ne jamais s'en servir comme clé.

Retour : [[api.synchronisation.general.carrefour]].
