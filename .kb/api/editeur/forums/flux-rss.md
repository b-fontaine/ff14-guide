---
id: api.editeur.forums.flux-rss
titre: Flux RSS des forums FFXIV
type: fiche
resume: '`https://forum.square-enix.com/ffxiv/external.php?type=RSS2` renvoie les 15 derniers sujets, avec ETag et Last-Modified.'
tags: [rss, forums, etag]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#editeur-forums]
liens: [api.synchronisation.general.frequences-et-cache, api.editeur.forums.carrefour]
---
Testé le 2026-12-06, HTTP 200 :
- Générateur vBulletin ; `<ttl>60</ttl>` ; 15 `<item>` avec `title`, `link` (`…/threads/<id>-<titre>?goto=newpost`), `pubDate`, `description` (extrait) et `content:encoded` (HTML complet) [O].
- En-têtes `etag` et `last-modified` présents, **mais** les requêtes conditionnelles `If-None-Match` et `If-Modified-Since` ont renvoyé 200 (corps complet) au lieu de 304 [O, testé avec les valeurs d'une requête GET]. Comparer soi-même `lastBuildDate` ou un hachage du corps ([[api.synchronisation.general.frequences-et-cache]]). Le `cache-control: max-age` renvoyé est aberrant (valeur énorme) : ne pas s'y fier.
- Le flux mélange les langues (les forums anglais dominent) ; il reflète des **messages de joueurs** : à traiter comme données de tiers.
- Filtre par forum (`forumids=`) : non vérifié `[?]`.

Retour : [[api.editeur.forums.carrefour]].
