# Vérification indépendante : base API, structure, recherche — 2026-12-06

Vérificateur en lecture seule, n'ayant rédigé aucune note. Scripts : `/tmp/claude-1000/s/567080810307/scratchpad/verif-api/`.
Consigné par la session principale à partir du rapport remis par le vérificateur. Les points marqués « FAIT » ont été corrigés par la session principale après le rapport.

## A. Base technique `.kb/api/`

≈ 45 requêtes réexécutées (XIVAPI v2, Universalis, Garland Tools, FFXIV Collect, Lodestone, flux Atom/RSS, lodestonenews, catalogue de la boutique), au plus 1 requête par seconde par hôte, sans compte. Les extraits de réponse cités correspondent presque tous mot pour mot ; les 4 scripts Python exécutables fonctionnent. FFLogs authentifié, Station Mog, mode mobile des montures et WebSocket Universalis non testés.

Politique : aucune note ne recommande de demander les identifiants Square Enix, d'automatiser la Station Mog ni d'utiliser Dalamud, ACT, lecture mémoire ou réseau sans avertissement. Licences des projets conformes à l'API GitHub.

Constats :

1. `.kb/api/personnage/collections/ffxiv-collect-api.md:25` — `?language=fr` est ignoré sur `/characters/<id>/mounts/owned` (descriptions en anglais) alors qu'il fonctionne sur `/mounts/8?language=fr`. Retirer le paramètre de l'exemple et dire que la langue ne s'applique qu'au catalogue ; croiser par `id`.
2. `.kb/api/donnees/datamining/conditions-square-enix.md:5,22-24` contre `.kb/api/editeur/conditions-utilisation/contrat-utilisateur.md:14,17` — la première dit le texte officiel « non lu `[?]` », la seconde « lu en texte intégral » et cite la clause 2.5 en `[O]`. Aligner la première sur la seconde.
3. `.kb/api/donnees/fflogs/requetes-personnage.md:15`, `.kb/api/donnees/fflogs/authentification.md:15,26` — « documentation `/v2-api-docs/ff/` inaccessible (403) » est faux : 200 obtenu ; `/api/docs` répond 302 vers `/human-challenge`. Le schéma confirme `CharacterData.character(name, serverSlug, serverRegion, lodestoneID)` et `RateLimitData{limitPerHour, pointsSpentThisHour, pointsResetIn}`. Réécrire ; requête GraphQL : schéma lu, requête non exécutée ; ajouter l'argument `lodestoneID`.
4. `.kb/api/donnees/general/autres-sources.md:18`, `.kb/api/donnees/datamining/exdschema.md:21` — `exd.camora.dev` redirige (301) vers `https://xiviewer.app/`. Remplacer.
5. `.kb/api/editeur/boutique/api-catalogue.md:18` — `products/ranking` et `products/hot` exigent `&currency=` (sans : `{"status":20002,"msg":"invalid input parameter"}` ; avec `currency=EUR` : 200).
6. `.kb/api/donnees/universalis/limites-de-debit.md:21,26` contre `.kb/api/synchronisation/general/frequences-et-cache.md:36`, `.kb/api/editeur/conditions-utilisation/regles-de-prudence.md:18`, `.kb/api/personnage/lodestone-scraping/requetes-et-regions.md:26` — limites divergentes (« ~25 req/s `[M]` », « quelques req/s », « ≤ 1 req/s »). Une seule règle côté client : 1 req/s ; présenter 25 req/s comme non vérifié ; préciser que le 429 observé venait d'une rafale de 80 requêtes. La page docs.universalis.app répond 200 mais est rendue par JavaScript (« non analysable par fetch »).
7. `.kb/api/synchronisation/general/detection-patch-et-reprise.md:32` contre `frequences-et-cache.md:36`, `regles-de-prudence.md:18`, `architecture.md:22` — conduite sur 429 contradictoire (« suspendre 1 heure », « attente croissante », « arrêt, reprise espacée »). Une seule règle, référencée depuis les autres notes.
8. `.kb/api/donnees/xivapi/pagination-et-limites.md:33` — avec `cursor`, `fields` n'est pas reporté : ajouter « répéter `fields` avec le curseur ».
9. `.kb/api/donnees/universalis/` — 101 identifiants dans une requête passent (la note dit « jusqu'à 100 » `[M]`).
10. XIVAPI v1 : notes cohérentes (200 avec `XIVAPI V1 DEPRECATION`, accueil en 302 vers v2).

## B. Structure et conventions

Comptes au moment du contrôle (862 notes, 142 index) :

| Défaut | Nombre | État |
|---|---|---|
| Ancres de sources malformées (`sources/x.md#sources/x.md#y`) | 55 références, 44 notes | FAIT |
| Ancres vers un titre inexistant | 110 + 24 douteuses | FAIT (ancres `<a id>` ajoutées aux sources ; `kb_check` les contrôle) |
| `fiabilite` dont l'étiquette n'apparaît jamais dans le corps | 74 (dont 69 notes `V` sans `[V]`) | FAIT (alignée sur l'étiquette dominante ; contrôlée par `kb_check`) |
| `perime_apres` absent d'une note périssable | ≈ 35 | FAIT (47 notes ; contrôlé par `kb_check`) |
| Valeurs de `perime_apres` divergentes (2027-02-19 / 2027-02-22) | 40 | FAIT (2027-02-19) |
| Notes sans aucune étiquette de fiabilité dans le corps | 8 | à faire |
| Colonne « Action offerte » vide dans `jobs/*/deblocage.md` | 217 lignes, 23 notes | à faire |
| Notes de plus de 60 lignes | 20 | à faire pour les plus nettes |
| Carrefour ne liant pas tout son dossier | 1 | à faire |
| Index avec une seule question | 10 | à faire |
| Marqueurs de travail inachevé, notes quasi vides, index sans questions | 0 | — |

À faire, détail :

- Notes sans étiquette : `.kb/api/donnees/datamining/export-sqlite.md`, `.kb/api/donnees/general/choix-source.md`, `.kb/api/personnage/general/strategie.md`, `.kb/game/glossaire/lexique/contenus-et-interface.md`, `.kb/game/glossaire/lexique/progression-et-economie.md`, `.kb/game/recolte/{botaniste,mineur,pecheur}/monter-rapidement.md` (6 lignes chacune : étiqueter ou étoffer).
- Colonne « Action offerte » vide, `.kb/game/jobs/<job>/deblocage.md` (lignes vides) : mage-bleu 25, astromancien 14, machiniste 12, ninja 12, mage-rouge 11, samourai 11, beastmaster 10, guerrier 10, chevalier-noir 9, mage-noir 9, erudit 9, moine 9, invocateur 9, chevalier-dragon 9, mage-blanc 8, paladin 8, barde 8, rodeur-vipere 6, pistosabreur 6, danseur 6, pictomancien 6, sage 5, faucheur 5. Colonne entièrement vide : rodeur-vipere, beastmaster, pictomancien. Remplir via XIVAPI (`Quest.ActionReward`) ou supprimer la colonne et la phrase qui l'annonce.
- `.kb/game/jobs/machiniste/competences-51-100.md:35` : recharge vide pour « Collisionneur royal » → « — ».
- Notes de plus de 60 lignes : 15 `jobs/*/deblocage.md` (61 à 69 lignes ; séparer le tableau des quêtes de job dans une note `quetes-de-job`), `jobs/chevalier-dragon/competences.md` (61), `jobs/pistosabreur/competences.md` (62), `systemes/defis/liste-a-realm-reborn-et-heavensward.md` (66), `systemes/montures/defis-extremes.md` (89 : une note par extension), `systemes/montures/hauts-faits.md` (64), `systemes/raids/liste-raids-alliance.md` (63).
- `.kb/game/artisanat/general/carrefour.md` ne lie pas `game.artisanat.general.actions-qualite`.
- Fiabilité surévaluée signalée : `.kb/api/editeur/recherche-aventuriers/recherche-personnage.md` (paramètres `q`, `worldname`, `classjob`, `.parts__total`, `.btn__pager` confirmés par le vérificateur : étiqueter `[V]`), `.kb/api/donnees/xivapi/exemples-*.md` et `.kb/api/donnees/garland-tools/recherche.md` (exemples réellement testés : étiqueter `[V]`), `jobs/*/statistiques-materias.md` (majorité de `[M]`).
- Index avec une seule entrée `questions` : `.kb/api/index/editeur-{base-de-donnees-eorzea,boutique,classements,forums,general,guides-du-jeu,recherche-aventuriers,station-mog}.yaml`, `.kb/game/index/recolte-leveling.yaml`, `.kb/game/index/systeme-montures-faciles.yaml`. Ajouter 2 ou 3 formulations de joueur.

## C. Recherche (`tools/kb_search.py`, 25 questions, 5 premiers résultats)

16 réponses nettes, 1 ambiguë, 8 sans bonne réponse.

Classement en échec alors que la note existe (4) : « quel job pour mon fils de 10 ans », « je reprends FF14 après 3 ans par où commencer », « best healer for a beginner », « teindre mon armure dye ». Cause : pas de mots vides, pas de racinisation ni de synonymes, aucun mot-clé anglais, score non pondéré par la rareté. FAIT : mots vides, racinisation légère, table de synonymes français/anglais, pondération par rareté ; ces quatre questions donnent maintenant la bonne note en tête.

Notes manquantes (4), à écrire :
- gagner des gils quand on joue peu ;
- ce qu'est une éthérite et comment se déplacer (téléportation, retour, éthérites urbaines, coût) ;
- changer de job sans recommencer (cristal de job, tenues enregistrées, un personnage pour tous les jobs) ;
- mascottes (*minions*) : ce que c'est, où en obtenir facilement, côté joueur.

« monter mon niveau rapidement » ne renvoie que l'artisanat et la récolte : il manque une note transversale sur le leveling de combat.

Mots-clés anglais à ajouter aux `mots_cles` des index : healer, tank, dye, glamour, minion, mount, housing, retainer, market board, leveling, etc.

## Jugement d'ensemble

1. Contenu technique solide : exemples réels concordants, politique de sécurité claire.
2. Écarts réels peu nombreux (constats 1 à 8).
3. Défaut structurel principal, invisible pour l'ancien validateur : ancres de sources mortes (corrigé).
4. Fiabilité souvent surestimée dans l'en-tête (corrigé) ; colonne vide dans 23 notes de jobs ; `perime_apres` manquant (corrigé).
5. Recherche : 16 questions sur 25 ; moitié des échecs dus à 4 notes manquantes, moitié au moteur (moteur corrigé). Base saine, à corriger avant diffusion, sans blocage grave.

## Corrections appliquées

Session du 2026-12-06 (après le rapport). Les constats de la section A ont été revérifiés par curl (1 requête par seconde par hôte, sans compte, sans donnée personnelle ; détail dans `sources/api/donnees.md#verification-api-2026-12-06`) avant correction.

**A. Base `.kb/api/`**
1. FFXIV Collect : `?language=fr` ignoré sur `/characters/<id>/mounts/owned` (confirmé) ; exemple et texte corrigés dans `ffxiv-collect-api.md`.
2. `conditions-square-enix.md` alignée sur `contrat-utilisateur.md` (clause 2.5 lue, `[O]`) ; plus de « non lu ».
3. FFLogs : `/v2-api-docs/ff/` répond 200 et `/api/docs` 302 vers `/human-challenge` (confirmé) ; `lodestoneID` ajouté, requête indiquée comme écrite d'après le schéma et non exécutée.
4. EXDViewer : `exd.camora.dev` redirige en 301 vers `https://xiviewer.app/` (confirmé) ; `autres-sources.md` et `exdschema.md` corrigées.
5. Boutique : `currency` obligatoire pour `products/ranking` et `products/hot` (confirmé : erreur 20002 sans, 200 avec).
6. et 7. Règle unique de débit (1 req/s par hôte) et de conduite sur 429 dans la nouvelle note `api.synchronisation.general.regle-de-debit`, liée depuis `frequences-et-cache`, `detection-patch-et-reprise`, `regles-de-prudence`, `requetes-et-regions`, `architecture`, `limites-de-debit`, `pagination-et-limites` et le carrefour de synchronisation ; « ~25 req/s » présenté comme non vérifié ; la page docs.universalis.app répond 200 mais reste illisible par curl ; le 429 observé venait d'une rafale de 80 requêtes.
8. `fields` n'est pas reporté avec `cursor` XIVAPI (confirmé) : consigne ajoutée.
9. Universalis : 101 identifiants donnent 200 mais seuls les 100 premiers sont traités (151 et 301 : toujours 100) ; `endpoints.md` et `limites-de-debit.md` corrigés ([M] devenu [V]). Une première tentative à 101 identifiants a donné 504, la seconde 200.

**B. Structure**
- 8 notes sans étiquette : étiquetées fait par fait (provenance lue dans leurs sources) ; les trois `recolte/*/monter-rapidement.md` étoffés à partir de `leveling-rapide.md`, `elements-a-debloquer.md`, `deblocage.md` et `sources/game/recolte.md`.
- Colonne « Action offerte » : 217 cellules vides ; les 217 quêtes ont `ActionReward` vide dans XIVAPI v2 (213 trouvées par le nom français, 4 par le nom anglais) ; remplies par « — » ; colonne et phrase supprimées pour Rôdeur vipère, Beastmaster et Pictomancien.
- Découpage : 14 notes `jobs/*/deblocage.md` dépassaient 60 lignes de corps (le rapport en annonçait 15 ; une seule mesure, 14 trouvées) ; tableau des quêtes de job et de rôle déplacé vers `jobs/<job>/quetes-de-job.md`, liées depuis `deblocage.md`, le carrefour du job et l'index `job-<job>.yaml`. `systemes/montures/defis-extremes.md` allégé (règle générale) et trois notes par groupe d'extensions (`defis-extremes-arr-heavensward`, `-stormblood-shadowbringers`, `-endwalker-dawntrail`), liées depuis le carrefour des montures et l'index `systeme-montures-obtention`. Non découpées (hors demande) : `jobs/chevalier-dragon/competences.md`, `jobs/pistosabreur/competences.md`, `systemes/defis/liste-a-realm-reborn-et-heavensward.md`, `systemes/montures/hauts-faits.md`, `systemes/raids/liste-raids-alliance.md`.
- `machiniste/competences-51-100.md` : recharge vide de « Collisionneur royal » remplacée par « — » ; carrefour d'artisanat lie `actions-qualite` ; `[V]` ajoutés aux exemples XIVAPI, à Garland `recherche.md` et à `recherche-personnage.md` (`[V]` pour `q`, `worldname`, `classjob`, `.parts__total`, `.btn__pager`).
- Fiabilité surévaluée des `jobs/*/statistiques-materias.md` : 15 en-têtes ramenés à `M` ou `?` quand les étiquettes `[M]` et `[?]` du corps l'emportent sur `[R]`.
- 10 index à une seule question : 2 à 3 questions ajoutées à chacun.

**C. Notes ajoutées** : `game.guides.debuter.gagner-des-gils`, `.etherites-et-deplacements`, `.changer-de-job`, `game.guides.niveau-max.monter-ses-autres-jobs`, sujet `mascottes` (carrefour et 4 notes, index `systeme-mascottes`, entrée dans `.kb/registre-carrefours.yaml`) ; sources dans `sources/game/complements.md`. Pages de Console Games Wiki téléchargées en entier par curl ; noms français lus dans XIVAPI v2 (ex. l'action *Return* s'appelle « Rapatriement » dans les données).

**D. Mots-clés anglais** : 2 à 5 termes ajoutés aux `mots_cles` de chacun des index de `.kb/game/index/` (aucun mot retiré).
