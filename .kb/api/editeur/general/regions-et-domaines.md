---
id: api.editeur.general.regions-et-domaines
titre: Domaines régionaux du Lodestone et de l'éditeur
type: fiche
resume: Le Lodestone a un sous-domaine par langue (na, eu, fr, de, jp) et les chemins sont identiques ; les balises hreflang et le texte varient.
tags: [regions, domaines, hreflang, langues]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: O
perime_apres: 2027-02-19
sources: [sources/api/personnage-editeur.md#editeur-general, sources/api/personnage-editeur.md#personnage-lodestone-scraping]
liens: [api.editeur.conditions-utilisation.regles-de-prudence, api.synchronisation.general.detection-patch-et-reprise, api.editeur.general.carrefour]
---
- `https://<région>.finalfantasyxiv.com/lodestone/…` avec `<région>` = `na` (en-US), `eu` (en-GB), `fr`, `de`, `jp` [O]. Chaque page déclare les autres versions par `<link rel="alternate" hreflang=…>`.
- Mêmes ID de personnage, de compagnie libre ; seules les chaînes changent. Les actualités diffèrent selon la région (annonces locales).
- `www.finalfantasyxiv.com` sert le site vitrine (`/jobguide/`, `/uiguide/`, `/crafting_gathering_guide/`, `/evercold/`) ; `/jobguide/` racine → 404, il faut un job précis [O].
- `robots.txt` : 404 sur tous ces hôtes ([[api.editeur.conditions-utilisation.regles-de-prudence]]).
- Formats de date : le Lodestone calcule l'affichage en JavaScript (`data-epoch`) ; dans le HTML brut, lire l'epoch, pas le texte [O].
- Les ID de médias portent le numéro de patch (`?n7.58`) : voir [[api.synchronisation.general.detection-patch-et-reprise]].

Retour : [[api.editeur.general.carrefour]].
