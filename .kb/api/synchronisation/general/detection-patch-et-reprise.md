---
id: api.synchronisation.general.detection-patch-et-reprise
titre: Détecter un patch et reprendre sur erreur
type: pas-a-pas
resume: Surveiller le bandeau de version de la base de données d'Éorzéa et le flux d'actualités ; au changement, invalider les caches ; sur erreur, reprendre depuis la file selon la règle unique de débit.
tags: [patch, detection, reprise, erreurs]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
perime_apres: '2027-02-19'
sources: [sources/api/personnage-editeur.md#synchronisation-general, sources/api/personnage-editeur.md#editeur-base-de-donnees-eorzea, sources/api/personnage-editeur.md#editeur-lodestone]
liens: [api.synchronisation.general.regle-de-debit, api.editeur.lodestone.flux-atom, api.synchronisation.general.frequences-et-cache, api.donnees.datamining.carrefour, api.editeur.lodestone.api-non-officielles-news, api.synchronisation.general.carrefour]
---
**Détecter un patch** (3 signaux, déjà observés au 2026-12-06 sur 7.58) :
1. Le bandeau « Version : mise à jour 7.58 » de `/lodestone/playguide/db/search/?q=…` (`.db-content__title--version`) [O].
2. Le suffixe `?n7.58` des URL d'images du Lodestone (`itemicon/…png?n7.58`) [O].
3. Une entrée « Mise à jour de FINAL FANTASY XIV (<date>) » dans le flux ([[api.editeur.lodestone.flux-atom]]).

```python
import re, requests
html = requests.get("https://fr.finalfantasyxiv.com/lodestone/playguide/db/search/?q=coeurl",
                    headers={"User-Agent": "ff14-guide/0.1"}, timeout=15).text
patch = re.search(r"mise à jour (\d+\.\d+)", html).group(1)   # "7.58"
```
(code exécuté le 2026-12-06 : renvoie « 7.58 » [V] ; à 8.0, la forme du bandeau est à revérifier.)

Au changement : enregistrer `patch_courant`, marquer toutes les lectures `lecture.patch_jeu` différentes comme « à rafraîchir », relancer à débit lent ([[api.synchronisation.general.frequences-et-cache]]). Evercold (8.0) sort le 2027-02-23 : prévoir une relecture complète des fiches `game.*` liées aux données ([[api.donnees.datamining.carrefour]]).

**Reprendre sur erreur** :
- File persistante `(type, clé, échéance, essais)` dans la base ; une tâche réussie met à jour la ligne `lecture` ;
- 5xx, délai dépassé, 429 : conduite unique de [[api.synchronisation.general.regle-de-debit]] (arrêt de l'hôte, attente croissante 1, 2, 4… minutes, plafond 1 heure, reprise par une seule requête) ;
- 403 : statut valable, mémorisé ; 404 sur `/mount/` ou `/minion/` : liste vide ;
- sélecteurs cassés (champ attendu absent) : conserver l'ancienne valeur, marquer « périmé », alerter ;
- maintenance annoncée (champs `start`/`end` de [[api.editeur.lodestone.api-non-officielles-news]]) : suspendre la source pendant la fenêtre.

Retour : [[api.synchronisation.general.carrefour]].
