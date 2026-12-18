---
id: api.donnees.universalis.websocket
titre: "Universalis — flux temps réel (WebSocket)"
type: fiche
resume: "Universalis diffuse les annonces et ventes en temps réel par WebSocket, messages BSON, avec abonnement par canal filtré (listings/add{world=…,item=…}) ; non testé ici."
tags: [universalis, websocket, temps-reel, bson]
publics: [tous]
patch: "7.58"
maj: 2026-12-06
fiabilite: "R"
sources:
  - sources/api/donnees.md#universalis
  - https://github.com/Universalis-FFXIV/Universalis
liens: [api.donnees.universalis.carrefour, api.donnees.universalis.exemples, api.donnees.universalis.limites-de-debit]
---
Source : documentation d'architecture du dépôt `Universalis-FFXIV/Universalis` (`docs/design/realtime.md`, MIT, lue le 2026-12-06) `[R]`. **Aucune connexion WebSocket n'a été testée** `[?]`.

## Principe

- Le serveur accepte des connexions WebSocket ; l'adresse exacte (`wss://universalis.app/api/ws`, de mémoire `[M]`) est à vérifier dans la documentation officielle.
- Après connexion, le client envoie un message d'abonnement (`subscribe`) ; `unsubscribe` annule.
- Format d'abonnement : `canal{propriété=valeur,propriété=valeur}`, par exemple `listings/add{world=74,item=5}`, `sales/add`, `item/update`.
- Les canaux sont hiérarchiques : `listings` couvre `listings/add` et `listings/remove`.
- Canaux : `item/update` (monde, objet, annonces, ventes), `listings/add`, `listings/remove` (identifiants retirés), `sales/add`.
- Les messages sont sérialisés en **BSON** (binaire) ; chaque client a une file de 30 messages et les plus anciens sont jetés si le client est trop lent.

## Utilité pour un guide occasionnel

Faible : un guide n'a pas besoin de suivre le marché seconde par seconde. Les requêtes REST mises en cache ([[api.donnees.universalis.exemples]]) suffisent. Le WebSocket sert à des outils d'alerte de prix. Limites générales : [[api.donnees.universalis.limites-de-debit]]. Retour : [[api.donnees.universalis.carrefour]].
