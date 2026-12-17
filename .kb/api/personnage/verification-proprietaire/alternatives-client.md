---
id: api.personnage.verification-proprietaire.alternatives-client
titre: 'Plugins Dalamud et ACT : alternatives interdites'
type: fiche
resume: 'Lire l''état du personnage depuis le client du jeu (Dalamud, ACT) enfreint le Contrat d''utilisateur : à ne pas recommander.'
tags: [dalamud, act, plugins, interdit, conditions-utilisation]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#personnage-verification-proprietaire, sources/api/personnage-editeur.md#editeur-conditions-utilisation]
liens: [api.personnage.general.donnees-absentes, api.editeur.conditions-utilisation.contrat-utilisateur, api.personnage.verification-proprietaire.carrefour]
---
Des outils lisent la mémoire ou le trafic du client pour obtenir des données que le Lodestone n'expose pas (quêtes, inventaire, position) : plugins **Dalamud**, analyseurs de journaux comme **ACT** `[M]`.

Pourquoi ne pas les recommander, avec les textes :
- Contrat d'utilisateur FR, clause 2.1 : interdit les logiciels d'automatisation, de piratage ou de modification non autorisés ; clause 2.5 : interdit d'intercepter ou d'extraire des informations du Jeu avec des logiciels tiers non autorisés [O].
- Naoki Yoshida (forum officiel, 2025-01-24) : « The use of third-party tools is prohibited by the FINAL FANTASY XIV User Agreement » ; l'éditeur promet une position ferme [O].
- Sanctions possibles : suspension ou bannissement du compte (Politique de sanction de comptes) [O].
- La presse évoque une tolérance de fait pour certains outils d'analyse : simple observation de presse, pas une règle `[R]`.

Ce que fait le guide : ne propose, n'héberge et ne décrit aucun plugin client ; si le joueur en parle, il rappelle la règle et renvoie vers la saisie manuelle ([[api.personnage.general.donnees-absentes]]).

Voir [[api.editeur.conditions-utilisation.contrat-utilisateur]]. Retour : [[api.personnage.verification-proprietaire.carrefour]].
