---
id: api.personnage.lodestone-scraping.requetes-et-regions
titre: 'Requêtes vers le Lodestone : en-têtes, régions, mobile, débit'
type: fiche
resume: Utiliser un User-Agent honnête, le domaine de langue voulu, un User-Agent mobile pour les noms de montures et mascottes, et au plus une requête par seconde.
tags: [user-agent, regions, mobile, infobulles, debit]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
perime_apres: '2027-02-19'
sources: [sources/api/personnage-editeur.md#personnage-lodestone-scraping]
liens: [api.synchronisation.general.regle-de-debit, api.personnage.lodestone-scraping.selecteurs, api.synchronisation.general.frequences-et-cache, api.personnage.lodestone-scraping.carrefour]
---
Observations du 2026-12-06 (curl, sans cookie) :

**Régions.** `na`, `eu`, `fr`, `de`, `jp` `.finalfantasyxiv.com` servent les mêmes personnages (même ID, même monde) dans la langue du domaine. Le domaine nu `finalfantasyxiv.com` ne répond pas [O]. Choisir `fr` pour des textes français, sachant que les regex des sélecteurs visent l'anglais ([[api.personnage.lodestone-scraping.selecteurs]]).

**User-Agent.** La page répond 200 avec un navigateur, `curl` ou un User-Agent vide [O], mais la réponse varie selon le User-Agent (`vary: User-Agent`). Annoncer un nom honnête (`ff14-guide/0.1 (contact)`) pour la lecture simple ; ne pas se faire passer pour un navigateur.

**Montures et mascottes.** Avec un User-Agent de bureau, `/mount/` donne des icônes seules (82 Ko) et le nom vient d'une infobulle `/mount/tooltip/<hash>` à charger une par une. Avec le User-Agent mobile de `meta.json`, la même page (22 Ko) contient directement `.mount__name` [V : README des sélecteurs + test]. Même logique pour `/minion/`.
Un User-Agent mobile est ici un moyen technique d'obtenir le même contenu public, pas un contournement d'accès.

**Infobulles.** `…/equipment/tooltip/<n>` (équipement), `…/mount/tooltip/<hash>` : fragments HTML d'1 à 2 Ko.

**Cache et débit.** `cache-control: public, max-age=0, s-maxage=60` côté CDN ; aucun ETag ni Last-Modified [O]. Aucune limite de débit publiée `[?]`. Règle de prudence : celle de [[api.synchronisation.general.regle-de-debit]] (1 requête/s par hôte, une seule en vol, arrêt immédiat si 429/5xx) ; cadence de relecture : [[api.synchronisation.general.frequences-et-cache]].

Retour : [[api.personnage.lodestone-scraping.carrefour]].
