---
id: api.synchronisation.general.regle-de-debit
titre: Règle de débit côté client et conduite sur 429
type: reference
resume: 'Règle unique pour toutes les sources externes : 1 requête par seconde par hôte, une seule en vol, et sur 429 ou 5xx arrêt de l''hôte puis reprise espacée (1, 2, 4... minutes, plafond 1 heure).'
tags: [debit, rate-limit, '429', reprise, regle]
publics: [tous]
patch: '7.58'
maj: 2026-12-06
fiabilite: M
sources:
  - sources/api/donnees.md#verification-api-2026-12-06
  - sources/api/donnees.md#universalis
liens: [api.synchronisation.general.carrefour, api.synchronisation.general.frequences-et-cache, api.synchronisation.general.detection-patch-et-reprise, api.donnees.universalis.limites-de-debit, api.editeur.conditions-utilisation.regles-de-prudence, api.personnage.lodestone-scraping.requetes-et-regions]
---
Cette note est la **seule** à fixer la règle de débit et la conduite sur 429 ; les autres notes y renvoient. C'est un choix de prudence `[M]`, pas une limite publiée par un éditeur.

## Débit

- **1 requête par seconde et par hôte** (Lodestone, XIVAPI, Universalis, FFXIV Collect, FFLogs...), **une seule requête en vol**, quelle que soit la source `[M]`.
- Aucun hôte testé ne publie de limite chiffrée lisible : XIVAPI n'en documente aucune ; le Lodestone n'en annonce pas `[?]`.
- Universalis : le chiffre « de l'ordre de 25 requêtes par seconde » vient de la mémoire du modèle et **n'est pas vérifié** `[M]` ; la page https://docs.universalis.app/ répond 200 mais est rendue par JavaScript, donc illisible par curl (revérifié le 2026-12-06). Ne pas s'en servir pour dimensionner.
- Le 429 observé chez Universalis venait d'une **rafale de 80 requêtes lancées 40 par 40**, pas d'un rythme d'1 requête par seconde `[V]` : voir [[api.donnees.universalis.limites-de-debit]].
- Regrouper plutôt que répéter : plusieurs identifiants par requête (Universalis ne traite que les 100 premiers, les suivants sont ignorés sans erreur `[V]`).

## Conduite sur 429 (et sur 5xx)

1. Arrêter **tout** appel vers cet hôte, pas seulement la requête fautive.
2. Si l'en-tête `Retry-After` est présent, attendre ce délai ; aucun hôte testé n'en a renvoyé `[V]`.
3. Sinon, attente croissante : 1, 2, 4, 8... minutes, **plafonnée à 1 heure**.
4. Reprendre par **une seule** requête ; si elle réussit, revenir à 1 requête par seconde ; si elle échoue, doubler l'attente.
5. Après 5 échecs de suite, marquer la source « indisponible », conserver les anciennes données et réessayer au cycle suivant.
6. Un 403 n'est pas un 429 : le mémoriser et ne pas insister ([[api.synchronisation.general.detection-patch-et-reprise]]).

Cadence de relecture par type de donnée : [[api.synchronisation.general.frequences-et-cache]]. Prudence côté Lodestone : [[api.editeur.conditions-utilisation.regles-de-prudence]], [[api.personnage.lodestone-scraping.requetes-et-regions]].

Retour : [[api.synchronisation.general.carrefour]].
