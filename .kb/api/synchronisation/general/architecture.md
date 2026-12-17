---
id: api.synchronisation.general.architecture
titre: Architecture de synchronisation conseillée
type: fiche
resume: Un petit planificateur lit les sources une à une, via un client HTTP poli, normalise le résultat et l'écrit en transaction dans SQLite ; le reste du guide ne lit que la base.
tags: [architecture, planificateur, sqlite, client-http]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: M
sources: [sources/api/personnage-editeur.md#synchronisation-general]
liens: [api.synchronisation.general.regle-de-debit, api.editeur.conditions-utilisation.regles-de-prudence, api.personnage.lodestone-scraping.selecteurs, api.synchronisation.general.schema-et-identifiants, api.personnage.collections.ffxiv-collect-api, api.synchronisation.general.carrefour]
---
Contexte : un guide pour joueurs occasionnels ; peu d'utilisateurs, peu de données ; la simplicité prime. Conception proposée `[M]`, aucune implémentation testée dans son ensemble.

```
 planificateur  ->  client HTTP poli  ->  parseurs  ->  base SQLite
 (cron / tâche)     (UA, 1 req/s, ETag)   (sélecteurs)    (lecture seule pour le guide)
```

1. **Un seul processus** de synchronisation, une file de tâches (type, clé, échéance), une requête à la fois.
2. **Client HTTP unique** : User-Agent honnête, délai entre requêtes, délais d'attente, et la règle de débit et de reprise sur 429 de [[api.synchronisation.general.regle-de-debit]] ([[api.editeur.conditions-utilisation.regles-de-prudence]]).
3. **Parseurs isolés** : un module par page ([[api.personnage.lodestone-scraping.selecteurs]]) ; si les sélecteurs échouent, ne rien écrire et lever une alerte.
4. **Écriture atomique** : une transaction par personnage ; la table `lecture` garde statut, date, patch, hachage du corps ([[api.synchronisation.general.schema-et-identifiants]]).
5. **Le guide ne contacte jamais** les sources lui-même : il lit la base ; si la base est vieille, il affiche « données du <date> ».
6. **Sources interchangeables** : lecture directe du Lodestone, ou FFXIV Collect en secours ([[api.personnage.collections.ffxiv-collect-api]]).
7. **Interrupteur** : un état `sync_active` pour tout arrêter si l'éditeur change ses règles.

SQLite suffit (un fichier, transactions, `ON DELETE CASCADE`) ; Postgres seulement si plusieurs serveurs écrivent.

Retour : [[api.synchronisation.general.carrefour]].
