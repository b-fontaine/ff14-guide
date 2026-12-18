---
id: api.editeur.lodestone.flux-atom
titre: Flux Atom officiels du Lodestone
type: fiche
resume: '`/lodestone/news/news.xml` (infos, maintenances, mises à jour, état) et `topics.xml` (À la une) sont des flux Atom de 20 entrées, sans ETag, mis en cache 60 s.'
tags: [atom, flux, news, topics]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
sources: [sources/api/personnage-editeur.md#editeur-lodestone]
liens: [api.synchronisation.general.frequences-et-cache, api.editeur.lodestone.carrefour, api.editeur.lodestone.api-non-officielles-news]
---
Testé le 2026-12-06 sur `https://fr.finalfantasyxiv.com/lodestone/` : le `<head>` déclare `<link rel="alternate" type="application/atom+xml" href="/lodestone/news/news.xml">` et `topics.xml`.

- Entrée : `title`, `link rel="alternate"` (page), `link rel="enclosure"` (image), `id`, `published`, `updated`, `summary`, `category term=…`, `content type="html"`. Dates en UTC (`2026-12-04T12:45:00Z`) [O].
- Catégories vues dans `news.xml` : Maintenance, Informations, Mises à jour, État [O]. Pages HTML équivalentes : `/news/category/1` Informations, `/2` Maintenances, `/3` Mises à jour, `/4` Problèmes.
- En-têtes : `cache-control: public, max-age=0, s-maxage=60` ; **pas** d'ETag ni de Last-Modified, et `If-Modified-Since` donne quand même 200 [O]. Utiliser la date `<updated>` du flux pour savoir si quelque chose a changé.
- Particularité : le lien `self` de `topics.xml` pointe vers `news.xml` (erreur d'origine) [O] : ne pas s'y fier.
- Les titres suivent des motifs (« Mise à jour de FINAL FANTASY XIV (1 déc.) », « Maintenance … (7 déc.) ») ; l'heure de maintenance est dans le texte, pas dans un champ.

Cadence conseillée : 1 lecture toutes les 15 à 60 minutes ([[api.synchronisation.general.frequences-et-cache]]).

Retour : [[api.editeur.lodestone.carrefour]] ; JSON déjà analysé : [[api.editeur.lodestone.api-non-officielles-news]].
