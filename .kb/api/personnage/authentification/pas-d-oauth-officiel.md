---
id: api.personnage.authentification.pas-d-oauth-officiel
titre: 'Square Enix : pas d''OAuth public ni d''API de personnage'
type: fiche
resume: La connexion Square Enix n'est utilisable que par les services de l'éditeur ; aucune inscription de client OAuth tiers n'a été trouvée.
tags: [oauth, authentification, square-enix, station-mog]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#personnage-authentification, sources/api/personnage-editeur.md#conditions-utilisation]
liens: [api.donnees.xivapi.carrefour, api.personnage.authentification.jamais-identifiants, api.personnage.authentification.carrefour]
---
Constats du 2026-12-06 :

- La Station Mog redirige (HTTP 302) vers `secure.square-enix.com/oauth/oa/oauthauth` avec un `client_id` propre au service (`ffxiv_mog`) : c'est un OAuth **interne** de l'éditeur [O]. Rien n'indique qu'un site tiers puisse y enregistrer un client.
- Le lien de connexion du Lodestone mène à la connexion Square Enix ; les pages de compte (ex. `/lodestone/my/…`) répondent 403 sans session [O].
- Les pages de support lues (règles, notices) ne mentionnent ni portail développeur, ni clé d'API, ni OAuth pour tiers [O]. Une absence de mention ne prouve pas l'inexistence : étiquette `[?]` pour « il n'existe aucun programme privé ».
- XIVAPI ne fournit plus de données de personnage depuis fin 2023 (constat A11 du rapport de recherche) : [[api.donnees.xivapi.carrefour]].
- L'application officielle FINAL FANTASY XIV Companion existe (le Lodestone annonce ses mises à jour) mais aucune API publique n'est documentée `[?]`.

Conséquence : le guide propose « Entrez votre nom et votre monde », jamais « Connectez-vous avec Square Enix ». Conduite à tenir : [[api.personnage.authentification.jamais-identifiants]].

Retour : [[api.personnage.authentification.carrefour]].
