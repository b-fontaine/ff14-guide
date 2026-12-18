# Vérification de cohérence entre notes de `.kb/game/`

Date : 2026-12-06 — données de référence : XIVAPI v2, version `a6763f1ad063eb10` (patch 7.58).

## Rapport de vérification : incohérences entre notes de `.kb/game/`

Les chemins sont relatifs à `/home/bfontaine/github/ff14-guide/.kb/game/`. Aucun fichier n'a été modifié. Les données de référence viennent de XIVAPI v2 (version `a6763f1ad063eb10`, patch 7.58), interrogé le 2026-12-06. Je donne la feuille et l'identifiant de chaque valeur utilisée. `tools/kb_check.py` sort à « 0 erreur » : il ne détecte aucun des constats ci-dessous.

### Verdict
**Statut** : ÉCHEC (FAIL) sur la cohérence entre lots. **Confiance** : haute. **Bloquants** : 12 (constats 1 à 12).

### Constats (les plus importants d'abord)
Format : `fichier:ligne` | ce qui est écrit | référence | correction | certitude

1. `glossaire/lexique/contenus-et-interface.md:20` | « Soutien de mission \| *Duty Support* » | Addon 14804 (en: Duty Support, fr: « Renforts ») ; `systemes/donjons/renforts-adjuration.md:18` | « \| Renforts \| *Duty Support* \| Contenu avec PNJ \| » | sûr
2. Même terme maison dans les notes non repassées : `roles/entrainement/soutien-de-mission-et-escouades.md:3,5,15` ; `roles/entrainement/progresser-sans-pression.md:19` ; `roles/soigneur/jobs-pour-debuter.md:24` ; `extensions/a-realm-reborn/parcours.md:18,26-27` ; `extensions/heavensward/parcours.md:24` ; `extensions/stormblood/parcours.md:27` ; `extensions/shadowbringers/parcours.md:28` ; `extensions/endwalker/parcours.md:28-29` ; `extensions/dawntrail/parcours.md:26-27` ; `guides/debuter/priorites-epopee.md:23` ; `guides/debuter/routine-une-heure.md:22` ; `guides/essai-gratuit/ce-que-l-on-peut-faire.md:24` ; `guides/enfants/jouer-a-deux.md:28` | « Soutien de mission » | Addon 14804 | remplacer par « Renforts » ; dans `renforts-adjuration.md:16`, supprimer « Le terme courant est « soutien de mission » » | sûr
3. `systemes/donjons/renforts-adjuration.md:24` | Adjuration « Débloquée à la fin de l'épopée de Shadowbringers » | la même ligne la dit valable pour les « donjons d'épopée de niveau 71 et plus » ; `extensions/shadowbringers/parcours.md:29` l'utilise pendant l'épopée | « Débloquée dès le début de l'épopée de Shadowbringers (premier donjon de niveau 71). » | sûr
4. `extensions/shadowbringers/carrefour.md:16`, `extensions/shadowbringers/parcours.md:29`, `extensions/shadowbringers/deblocages.md:42` | « Soutien de confiance (Trust) » | Addon 12700 « Adjuration » ; `renforts-adjuration.md:23` | « Adjuration (*Trust*) ». À la ligne 42 de `deblocages.md`, retirer le lien de l'Adjuration vers les livraisons personnalisées | sûr
5. `systemes/gold-saucer/deblocage-et-points.md:26` | « journal de défis (*Challenge Log*, voir [[game.systemes.defis.carrefour]]) » | Addon 8150 « Carnet d'objectifs » ; `systemes/carnets-hebdomadaires/carnet-d-objectifs.md:16`. Le lien vise les défis (*trials*) | « Carnet d'objectifs (*Challenge Log*, voir [[game.systemes.carnets-hebdomadaires.carnet-d-objectifs]]) » | sûr
6. `systemes/escouades/debloquer.md:22`, `systemes/grandes-compagnies/logement-et-sous-lieutenant.md:31`, `systemes/grandes-compagnies/grades-et-promotions.md:30` | « carnet de défis », avec un lien vers `game.systemes.defis.carrefour` | même référence | « Carnet d'objectifs » ; lien [[game.systemes.carnets-hebdomadaires.carnet-d-objectifs]] | sûr
7. `guides/debuter/routine-une-heure.md:25`, `guides/reprise/premiere-session.md:27`, `guides/niveau-max/routine-hebdomadaire.md:26`, `systemes/escouades/recruter.md:17,22,23,36`, `artisanat/general/leveling-rapide.md:26` (note repassée) | « Carnet de défis » | Addon 8150 | « Carnet d'objectifs » | sûr
8. `guides/debuter/routine-une-heure.md:25` | pour un débutant : « Chaque semaine : les Wondrous Tails […] donnent de l'expérience » | `systemes/carnets-hebdomadaires/carnet-de-khloe.md:19` : niveau 60 ; Quest 67928, ClassJobLevel 60 | « Chaque semaine : le Carnet d'objectifs (dès le niveau 15) donne de l'expérience en plus ; les Aventures imaginaires de Khloe s'ajoutent au niveau 60. » | sûr
9. `systemes/montures/voler-et-plonger.md:24` | vol dans ARR : « **sources divergentes** […] le vol s'ouvre en suivant l'épopée jusqu'à Heavensward » | `vol/a-realm-reborn/deblocage.md:32-34` (`[O]`, notes de patch 5.3) | « Zones d'A Realm Reborn : depuis le patch 5.3, le vol s'obtient en finissant « L'ultime passe d'armes » (*The Ultimate Weapon*, épopée niveau 50) ; aucun courant éthéré. Voir [[game.vol.a-realm-reborn.deblocage]]. » | sûr
10. `jobs/barde/competences-1-50.md:32,36` et `jobs/barde/competences-51-100.md:43,48` (notes repassées) | « Péon martial (*Army's Paeon*) » | Action 116 (fr: « Péan martial ») ; `jobs/barde/deblocage.md:56` est correct | « Péan martial ». À la ligne 36 : « …à ne pas confondre avec le Péan martial (*Army's Paeon*) » | sûr
11. `jobs/mage-blanc/rotation.md:24,28,35,40` | « Médica III », « Médica II », « Chatoiement III » | `jobs/mage-blanc/competences-51-100.md:44` ; Action 133 « Extra Médica » | « Méga Médica », « Extra Médica », « Méga Chatoiement » | sûr
12. `jobs/erudit/rotation.md:35` | « Bactérie II + Ruine » | Action 178 « Extra Bactérie » ; `jobs/erudit/competences-1-50.md` (niveau 26) | « Extra Bactérie + Ruine » | sûr
13. `guides/debuter/cite-de-depart.md:22` | Limsa : « Maraudeur, Arcaniste, Pirate (Rogue) », présentées comme classes de départ | ClassJob 29 (fr: « surineur ») ; `jobs/ninja/deblocage.md:40-44` : le Surineur passe par sa guilde | « \| Limsa Lominsa (mer) \| Maraudeur, Arcaniste \| » et ajouter : « Le Surineur (*Rogue*) ne se choisit pas à la création : guilde des surineurs de Limsa Lominsa, après une première classe. » | nom : sûr ; classe absente de la création : probable
14. `jobs/astromancien/carrefour.md:18` | « se débloque par la quête *What's Your Sign* » | `jobs/astromancien/deblocage.md` : la quête du job est « L'appel des étoiles » (*Stairway to the Heavens*, id 67548) ; *What's Your Sign* (id 67659) en est le préalable | « se débloque par « L'appel des étoiles » (*Stairway to the Heavens*), après « Premiers pas à la guilde des astromanciens » (*What's Your Sign*), à Ishgard » | sûr
15. `glossaire/lexique/contenus-et-interface.md:23` | « Donjon ultime \| *Deep Dungeon* » | ContentType 21 « Donjons sans fond » ; dossier `systemes/donjons-sans-fond/` | « Donjon sans fond » | sûr
16. `glossaire/lexique/progression-et-economie.md:23` | « Commode à glamours » | `systemes/mirages/commode-et-plaques.md:5,18` (« Commode à mirages ») ; Addon 12707 « Mirages » | « Commode à mirages » | probable
17. `glossaire/lexique/contenus-et-interface.md:18` (et 12 autres notes) | « Recherche de mission \| *Duty Finder* » | Addon 2500 « Outil de mission » ; `renforts-adjuration.md:22` | « Outil de mission » | sûr
18. `glossaire/lexique/contenus-et-interface.md:26` et tout le dossier `systemes/quetes-tribales/` | « Tribu alliée » | Addon 5750/5777 « Peuples alliés » ; ContentType 13 « Quêtes des peuples alliés » | au minimum, ajouter au glossaire « Peuples alliés (nom de l'interface) » ; la base entière utilise « tribus » | à trancher (choix éditorial)
19. `glossaire/lexique/contenus-et-interface.md:24` | « ALEA » | ContentType 8 « ALÉA » | « ALÉA » | sûr (mineur)
20. `reliques/armes-anima/reconditioned-sharpened.md:18` | « 5 *Blue Crafters' Scrip Tokens* (125 assignats violets) » | Item 12839 « Avoir d'artisan (bleu) » ; Item 33913 « Assignat mauve d'artisan » | « 5 avoirs d'artisan (bleu) (*Blue Crafters' Scrip Token*, 125 assignats mauves) » | sûr
21. `reliques/outils/anciens.md:17`, `reliques/outils/splendorous.md:5,19`, `reliques/outils/skysteel.md:19` | « assignats d'artisan violets » | Item 33913 ; `artisanat/general/assignats-artisan.md` | « assignats mauves d'artisan » | sûr
22. `index/*.yaml` (159 entrées sur 832) | les résumés de l'index divergent du `resume:` des notes. Exemples : `index/artisanat-forgeron.yaml:15` « avec une classe de départ niveau 10 » contre `artisanat/forgeron/deblocage.md:5` « sans condition » ; `index/artisanat-general.yaml:34,40,46` « violets » ; `index/artisanat-general.yaml:43` « âme spécialisée » contre « cristal spécialisé » | le front-matter des notes | resynchroniser l'index à partir des notes, puis relancer `uv run tools/kb_index.py` pour les familles | sûr
23. `guides/debuter/hall-of-the-novice.md:3,16`, `guides/essai-gratuit/premiers-pas.md:27` ; `roles/entrainement/hall-of-the-novice.md:15` (« Salle des novices `[?]` non vérifié ») | nom anglais seul, ou nom français non confirmé | PlaceName 147 et Addon 8614 : « Salle des novices » | « Salle des novices (*Hall of the Novice*) `[O]` » | sûr
24. `jobs/mage-bleu/contenus-dedies.md:19` | « **Mascarade** […] nom français non confirmé `[M]` » | ContentType 27 et Addon 8832 : « La Grande Mascarade » | « **La Grande Mascarade** (*Masked Carnivale*) `[O]` » | sûr
25. `systemes/carnets-hebdomadaires/rendez-vous-hebdomadaires.md:24,30`, `systemes/roulettes/reinitialisation.md:25`, `systemes/gold-saucer/cactpot.md:3,5,23` | « Jumbo Cactpot » ; à la ligne 30 : noms FR des quêtes « non lus `[?]` » | Addon 9272 « Méga Cactpot » ; `cactpot.md:17,24` donne déjà les noms FR `[O]` | « Méga Cactpot » ; ligne 30 : « « À la découverte du Mini Cactpot » et « À la découverte du Méga Cactpot » `[O]` » | sûr
26. `systemes/carnets-hebdomadaires/rendez-vous-hebdomadaires.md:24`, `systemes/roulettes/reinitialisation.md:25` | tirage « samedi, 19:00 GMT (Europe) » `[R]` | `systemes/gold-saucer/cactpot.md:26` : heure européenne inconnue `[?]` | aligner les trois notes sur la même source | à trancher
27. `extensions/a-realm-reborn/deblocages.md:43` | reliques ARR via les « épreuves *A Relic Reborn: The Chimera* et *The Hydra* » | `reliques/armes-zodiaque/zenith.md:16-18` : The Ultimate Weapon, Nedrick, Gerolt, Amdapor Keep | « Reliques : armes du Zodiaque, après *The Ultimate Weapon* (Nedrick Ironheart puis Gerolt) ; voir [[game.reliques.armes-zodiaque.carrefour]]. » | probable
28. `extensions/dawntrail/deblocages.md:20` | Pictomancien : « quête non relevée `[?]` » | `jobs/pictomancien/deblocage.md` | « Pictomancien : « Entretien d'ébauche » (*The Joy of Pictomancy*), mage embêté, Vieille Gridania X:8.1 Y:10.3 ; un job de combat niveau 80 ; départ niveau 80. » | sûr
29. `extensions/dawntrail/deblocages.md` (pas de ligne : rubrique absente) et `extensions/dawntrail/parcours.md` | aucune mention des quêtes de rôle de Dawntrail | les `jobs/*/deblocage.md` : 6 quêtes par rôle, niveaux 90-100, après la quête id 70353 | ajouter : « Quêtes de rôle (90 à 100, 6 par rôle, Tuliyollal) : tank Loazenikwe X:13.0 Y:15.1 ; soigneur Nyipine X:12.1 Y:15.0 ; mêlée Shashepya X:11.9 Y:15.0 ; distance physique Raholl Ja X:12.6 Y:15.1 ; magique Tsuuhe X:12.8 Y:14.9. » Aucune note ne les dit absentes : c'est un oubli, pas une contradiction | sûr
30. `extensions/dawntrail/deblocages.md:19` | Rôdeur vipère : « Worried Weaver, Ul'dah Steps of Nald X:9.3 Y:9.2 » | `jobs/rodeur-vipere/deblocage.md` : « couturier embarrassé », Faubourg de Nald X:9.4 Y:9.3 | « « Une vipère rôde » (*Enter the Viper*), couturier embarrassé, Ul'dah - Faubourg de Nald X:9.4 Y:9.3 » | sûr (mineur)
31. `extensions/endwalker/deblocages.md:21` | trois délégués seulement (tank X:7.6 Y:9.7 ; Ala Mhigo X:7.5 Y:9.6 ; Doma X:7.6 Y:9.4) | `jobs/*/deblocage.md` : Gridania X:7.7 Y:9.8 ; Ala Mhigo X:7.6 Y:9.6 ; Doma X:7.7 Y:9.4 ; Limsa (mêlée) X:7.7 Y:9.6 ; Ishgard (magique) X:7.9 Y:9.4 | corriger les coordonnées et ajouter les deux délégués manquants | sûr
32. `extensions/endwalker/deblocages.md:22` | Sage « X:9.4 Y:12.9 » ; Faucheur « X:13 Y:9 » | `jobs/sage/deblocage.md` X:9.4 Y:13.0 ; `jobs/faucheur/deblocage.md` serviteur inquiet, X:12.9 Y:8.6 | reprendre les valeurs des notes de déblocage | sûr (mineur)
33. `extensions/heavensward/deblocages.md:18`, `extensions/stormblood/deblocages.md:18`, `extensions/shadowbringers/deblocages.md:19` | « Quêtes et PNJ non relevés `[?]` » | les notes `jobs/*/deblocage.md` les donnent toutes `[O]` | remplacer par la quête, le PNJ et les coordonnées de chaque job | sûr
34. `extensions/dawntrail/reperes.md:23` | 5 zones listées | `vol/dawntrail/carrefour.md` : 6 zones, dont Living Memory | « …, Heritage Found, plus une zone de fin d'épopée (SPOILER). » (même formule que pour Shadowbringers) | probable
35. `extensions/endwalker/parcours.md:5` (et l'index) | « donjons aux niveaux 81, 83, 87, 89 et 90 » | le corps de la même note (ligne 22, Vanaspati au 85) ; `systemes/donjons/liste-endwalker.md` | « 81, 83, 85, 87, 89 et 90 » | sûr
36. `systemes/grandes-compagnies/grades-et-promotions.md:30`, `logement-et-sous-lieutenant.md:31` | « Un carnet oublié » présenté comme condition du grade de sous-lieutenant | `systemes/escouades/debloquer.md:22` en fait une condition des escouades, pas du grade | à vérifier en jeu (feuille GrandCompanyRank) ; sans doute à déplacer vers les escouades seulement | à trancher
37. `systemes/escouades/debloquer.md:22`, `logement-et-sous-lieutenant.md:31` | I'tolwann : « Limsa Lominsa, Pont supérieur X:11.5 Y:10.9 » | `artisanat/general/leveling-rapide.md:26` `[O]` : « Limsa Lominsa - Le Tillac X:11.5 Y:11.0 » | « Limsa Lominsa - Le Tillac X:11.5 Y:11.0 » | sûr (mineur)
38. `guides/essai-gratuit/jobs-disponibles.md:32`, `extensions/dawntrail/deblocages.md:21`, `systemes/montures/epopee-et-quetes.md:46,50` | « Beastmaster » | ClassJob 43 (fr: « dresseur ») ; `jobs/beastmaster/*` | « Dresseur (*Beastmaster*) » | sûr
39. `systemes/bozja/rang-et-faits-d-armes.md:19`, `systemes/bozja/carrefour.md:20`, `systemes/bozja/actions-oubliees.md:3` | « actions perdues » | Addon 13882 « Actions oubliées » ; `actions-oubliees.md:15` | « actions oubliées » | sûr
40. `guides/debuter/routine-une-heure.md:22`, `guides/reprise/premiere-session.md:5,23` | « roulette Leveling » | ContentRoulette 1 « Mission aléatoire : gain de niveaux » | « roulette « gain de niveaux » » | sûr
41. `guides/niveau-max/routine-hebdomadaire.md:26,34`, `guides/reprise/premiere-session.md:27`, `extensions/heavensward/deblocages.md:41` | « Wondrous Tails » dans le texte français | Addon 5600 « Aventures imaginaires de Khloe » | « Aventures imaginaires de Khloe » | sûr (mineur)
42. `jobs/erudit/a-garder.md:28` | « Protraction (*Protraction*) » | Action 25867 « Loi de la protraction » ; competences, niveau 86 | « Loi de la protraction » | sûr (mineur)
43. `jobs/samourai/deblocage.md:58` | « Guren » | Action 7496 « Hissatsu : Guren » | « Hissatsu : Guren » | sûr (mineur)
44. `guides/debuter/hall-of-the-novice.md:22` | « Réservé aux classes et jobs d'ARR et Heavensward » | `guides/reprise/premiere-session.md:30` dit l'entraînement tactique ouvert à tous les jobs (les deux notes sont compatibles mais aucune n'est sourcée `[O]`) | préciser « entraînement de base » contre « entraînement tactique » dans les deux notes | à trancher
45. 40 notes (`systemes/chocobo-compagnon/*`, `systemes/montures/*`, `jobs/faucheur/*`, `jobs/samourai/*`, `jobs/rodeur-vipere/*`) | `perime_apres: 2027-02-22` | `CONVENTIONS.md:50` : `2027-02-19` (184 autres notes) | `perime_apres: 2027-02-19` | sûr (métadonnée)
46. `systemes/carnets-hebdomadaires/rendez-vous-hebdomadaires.md:24`, `carnet-de-khloe-recompenses.md`, `systemes/montures/gold-saucer.md`, `guides/enfants/contenus-adaptes.md` | « MGP » | Item 29 « Point du Gold Saucer » ; le dossier `systemes/gold-saucer/` dit « PGS » | « PGS » | sûr (mineur)

### Pistes vérifiées sans contradiction
- **Quêtes de rôle de Dawntrail** : aucune note ne les dit absentes. Le seul problème est l'oubli du constat 29. Les « 4 chaînes » de Shadowbringers (`extensions/shadowbringers/deblocages.md:33`) sont exactes : mêlée et distance physique partagent Lue-Reeq (id 68809).
- **Niveaux de départ des jobs** (Heavensward 30, Stormblood 50, Shadowbringers 60, Endwalker 70, Dawntrail 80) : cohérents entre les carrefours, `extensions/*/deblocages.md` et les notes de déblocage.
- **Essai gratuit** : niveau 80, 18 jobs et exclusions identiques partout.
- **Heures de réinitialisation** (15:00 UTC chaque jour, mardi 08:00 UTC) : cohérentes.
- **Prix du logement, plafonds de mémoquartz** (2 000 en stock, 900 Mnemonics par semaine), **allocations** (12 quêtes de peuples alliés par jour, 3 par peuple ; 12 livraisons par semaine, 6 par client) : cohérents.
- **Courants éthérés** (9 par zone, 15 pour Dawntrail) et **dates d'Evercold** (2027-02-23, accès anticipé 2027-02-19) : cohérents.
- **Habileté et Savoir-faire** : confirmés par BaseParam 70 et 73.
- **Noms d'actions** : la confrontation automatique « FR (*EN*) » et « niveau + nom » entre rotations et tables de compétences ne trouve rien d'autre que les constats 10 à 12, 42 et 43.

### Jugement d'ensemble
1. Zones fiables : `jobs/*/deblocage.md`, les tables de compétences (sauf le Péan martial du Barde), `artisanat/`, `recolte/`, `vol/` et les listes `systemes/donjons|defis|raids/liste-*` concordent entre elles et avec XIVAPI.
2. Zone la plus à risque : la terminologie des lots `guides/`, `extensions/`, `roles/entrainement/` et `glossaire/`. Renforts, Adjuration, Carnet d'objectifs, Outil de mission, donjons sans fond et Méga Cactpot y sont traduits « maison », et le glossaire lui-même propage l'erreur.
3. `extensions/*/deblocages.md` est en retard sur les notes corrigées : quêtes « non relevées » alors qu'elles le sont ailleurs, coordonnées approximatives, rubriques manquantes (quêtes de rôle de Dawntrail).
4. L'index `index/*.yaml` est désynchronisé (159 résumés). La recherche peut donc encore renvoyer des affirmations déjà corrigées dans les notes.
5. Il reste peu d'erreurs factuelles de fond (Adjuration, vol dans ARR, débutant envoyé aux Aventures imaginaires avant le niveau 60, Surineur). Elles sont toutes dans des notes non repassées et se corrigent en une passe ciblée.

### Recommandation
Demander des corrections (REQUEST_CHANGES) : appliquer les constats 1 à 12, puis resynchroniser l'index (constat 22) avant toute nouvelle passe.

## Annexe : listes complètes `fichier:ligne`

Relevé par `grep` dans les notes Markdown de `.kb/game/` le 2026-12-06 (fichiers `.yaml` d'index et de familles exclus). Chemins relatifs à `.kb/game/`.

### Constat 2 : « Soutien de mission » (y compris « Soutien de confiance »)
- `extensions/a-realm-reborn/conseils.md:20`
- `extensions/a-realm-reborn/parcours.md:18`
- `extensions/a-realm-reborn/parcours.md:26`
- `extensions/a-realm-reborn/parcours.md:27`
- `extensions/dawntrail/parcours.md:26`
- `extensions/dawntrail/parcours.md:27`
- `extensions/endwalker/parcours.md:28`
- `extensions/endwalker/parcours.md:29`
- `extensions/heavensward/carrefour.md:18`
- `extensions/heavensward/parcours.md:24`
- `extensions/shadowbringers/carrefour.md:17`
- `extensions/shadowbringers/conseils.md:29`
- `extensions/shadowbringers/deblocages.md:42`
- `extensions/shadowbringers/parcours.md:28`
- `extensions/shadowbringers/parcours.md:29`
- `extensions/stormblood/parcours.md:27`
- `glossaire/lexique/contenus-et-interface.md:20`
- `guides/debuter/priorites-epopee.md:23`
- `guides/debuter/routine-une-heure.md:22`
- `guides/enfants/jouer-a-deux.md:28`
- `guides/essai-gratuit/ce-que-l-on-peut-faire.md:24`
- `roles/entrainement/carrefour.md:5`
- `roles/entrainement/progresser-sans-pression.md:19`
- `roles/entrainement/soutien-de-mission-et-escouades.md:15`
- `roles/entrainement/soutien-de-mission-et-escouades.md:3`
- `roles/entrainement/soutien-de-mission-et-escouades.md:5`
- `roles/soigneur/jobs-pour-debuter.md:24`

### Constat 17 : « recherche de mission »
- `extensions/endwalker/parcours.md:29`
- `glossaire/lexique/carrefour.md:21`
- `glossaire/lexique/contenus-et-interface.md:18`
- `glossaire/lexique/contenus-et-interface.md:5`
- `guides/debuter/reglages-interface.md:26`
- `guides/essai-gratuit/ce-que-l-on-peut-faire.md:24`
- `guides/niveau-max/contenus-niveau-100.md:24`
- `roles/entrainement/carrefour.md:22`
- `roles/entrainement/hall-of-the-novice.md:21`
- `roles/entrainement/progresser-sans-pression.md:20`
- `roles/entrainement/soutien-de-mission-et-escouades.md:21`
- `roles/tank/attentes.md:23`

### Constat 18 : « tribu(s) alliée(s) » / « quêtes tribales »
- `artisanat/general/leveling-rapide.md:17`
- `artisanat/general/leveling-rapide.md:28`
- `artisanat/general/leveling-rapide.md:5`
- `extensions/a-realm-reborn/carrefour.md:13`
- `extensions/a-realm-reborn/carrefour.md:24`
- `extensions/a-realm-reborn/deblocages.md:13`
- `extensions/a-realm-reborn/deblocages.md:31`
- `extensions/a-realm-reborn/deblocages.md:40`
- `extensions/a-realm-reborn/deblocages.md:5`
- `extensions/dawntrail/carrefour.md:15`
- `extensions/dawntrail/carrefour.md:26`
- `extensions/dawntrail/deblocages.md:14`
- `extensions/dawntrail/deblocages.md:29`
- `extensions/dawntrail/deblocages.md:35`
- `extensions/endwalker/carrefour.md:16`
- `extensions/endwalker/carrefour.md:27`
- `extensions/endwalker/deblocages.md:15`
- `extensions/endwalker/deblocages.md:23`
- `extensions/heavensward/carrefour.md:13`
- `extensions/heavensward/carrefour.md:24`
- `extensions/heavensward/deblocages.md:13`
- `extensions/heavensward/deblocages.md:26`
- `extensions/heavensward/deblocages.md:32`
- `extensions/shadowbringers/deblocages.md:14`
- `extensions/shadowbringers/deblocages.md:27`
- `extensions/shadowbringers/deblocages.md:28`
- `extensions/stormblood/deblocages.md:13`
- `extensions/stormblood/deblocages.md:26`
- `extensions/stormblood/deblocages.md:32`
- `glossaire/lexique/contenus-et-interface.md:26`
- `guides/niveau-max/routine-hebdomadaire.md:23`
- `recolte/general/leveling-rapide.md:13`
- `recolte/general/leveling-rapide.md:24`
- `systemes/carnets-hebdomadaires/carnet-d-objectifs.md:13`
- `systemes/carnets-hebdomadaires/carnet-d-objectifs.md:39`
- `systemes/montures/carrefour.md:14`
- `systemes/montures/carrefour.md:30`
- `systemes/montures/quetes-tribales.md:15`
- `systemes/montures/quetes-tribales.md:17`
- `systemes/montures/quetes-tribales.md:2`
- `systemes/montures/quetes-tribales.md:3`
- `systemes/montures/quetes-tribales.md:47`
- `systemes/montures/quetes-tribales.md:5`
- `systemes/montures/quetes-tribales.md:6`
- `systemes/montures/realistes.md:16`
- `systemes/montures/realistes.md:25`
- `systemes/quetes-tribales/carrefour.md:11`
- `systemes/quetes-tribales/carrefour.md:12`
- `systemes/quetes-tribales/carrefour.md:14`
- `systemes/quetes-tribales/carrefour.md:16`
- `systemes/quetes-tribales/carrefour.md:17`
- `systemes/quetes-tribales/carrefour.md:18`
- `systemes/quetes-tribales/carrefour.md:19`
- `systemes/quetes-tribales/carrefour.md:2`
- `systemes/quetes-tribales/carrefour.md:3`
- `systemes/quetes-tribales/carrefour.md:5`
- `systemes/quetes-tribales/carrefour.md:6`
- `systemes/quetes-tribales/fonctionnement.md:11`
- `systemes/quetes-tribales/fonctionnement.md:12`
- `systemes/quetes-tribales/fonctionnement.md:14`
- `systemes/quetes-tribales/fonctionnement.md:2`
- `systemes/quetes-tribales/fonctionnement.md:22`
- `systemes/quetes-tribales/fonctionnement.md:3`
- `systemes/quetes-tribales/fonctionnement.md:31`
- `systemes/quetes-tribales/fonctionnement.md:5`
- `systemes/quetes-tribales/fonctionnement.md:6`
- `systemes/quetes-tribales/liste-arr-hw-sb.md:11`
- `systemes/quetes-tribales/liste-arr-hw-sb.md:12`
- `systemes/quetes-tribales/liste-arr-hw-sb.md:2`
- `systemes/quetes-tribales/liste-arr-hw-sb.md:3`
- `systemes/quetes-tribales/liste-arr-hw-sb.md:45`
- `systemes/quetes-tribales/liste-arr-hw-sb.md:6`
- `systemes/quetes-tribales/liste-shb-ew-dt.md:11`
- `systemes/quetes-tribales/liste-shb-ew-dt.md:12`
- `systemes/quetes-tribales/liste-shb-ew-dt.md:2`
- `systemes/quetes-tribales/liste-shb-ew-dt.md:3`
- `systemes/quetes-tribales/liste-shb-ew-dt.md:39`
- `systemes/quetes-tribales/liste-shb-ew-dt.md:6`
- `systemes/quetes-tribales/recompenses-et-priorites.md:11`
- `systemes/quetes-tribales/recompenses-et-priorites.md:12`
- `systemes/quetes-tribales/recompenses-et-priorites.md:2`
- `systemes/quetes-tribales/recompenses-et-priorites.md:3`
- `systemes/quetes-tribales/recompenses-et-priorites.md:32`
- `systemes/quetes-tribales/recompenses-et-priorites.md:6`
- `systemes/servants/taches.md:14`
- `systemes/servants/taches.md:19`
- `systemes/teintures/types-et-prix.md:15`
- `systemes/teintures/types-et-prix.md:24`

### Constat 38 : « Beastmaster » sans « Dresseur » sur la même ligne
- `extensions/dawntrail/deblocages.md:21`
- `extensions/evercold/modes-reborn-evolved.md:22`
- `guides/essai-gratuit/jobs-disponibles.md:32`
- `guides/essai-gratuit/jobs-disponibles.md:5`
- `jobs/beastmaster/apprendre-les-actions.md:14`
- `jobs/beastmaster/conseils-occasionnel.md:14`
- `jobs/beastmaster/contenus-dedies.md:14`
- `jobs/beastmaster/deblocage.md:14`
- `jobs/beastmaster/deblocage.md:54`
- `jobs/beastmaster/fonctionnement.md:14`
- `systemes/montures/epopee-et-quetes.md:46`
- `systemes/montures/epopee-et-quetes.md:50`

### Constat 41 : « Wondrous Tails »
- `extensions/heavensward/deblocages.md:41`
- `guides/debuter/routine-une-heure.md:25`
- `guides/niveau-max/routine-hebdomadaire.md:26`
- `guides/niveau-max/routine-hebdomadaire.md:34`
- `guides/reprise/premiere-session.md:28`
- `systemes/carnets-hebdomadaires/carnet-de-khloe.md:16`
- `systemes/carnets-hebdomadaires/carnet-de-khloe.md:3`
- `systemes/montures/aventures-imaginaires.md:17`

### Constat 46 : « MGP »
- `guides/enfants/contenus-adaptes.md:20`
- `systemes/carnets-hebdomadaires/carnet-de-khloe.md:16`
- `systemes/carnets-hebdomadaires/carnet-de-khloe-recompenses.md:22`
- `systemes/carnets-hebdomadaires/carnet-de-khloe-recompenses.md:23`
- `systemes/carnets-hebdomadaires/carnet-de-khloe-recompenses.md:24`
- `systemes/carnets-hebdomadaires/carnet-de-khloe-recompenses.md:26`
- `systemes/carnets-hebdomadaires/carnet-de-khloe-recompenses.md:5`
- `systemes/carnets-hebdomadaires/rendez-vous-hebdomadaires.md:24`
- `systemes/carnets-hebdomadaires/rendez-vous-hebdomadaires.md:25`
- `systemes/estheticien/coiffures-a-debloquer.md:19`
- `systemes/gold-saucer/carrefour.md:16`
- `systemes/gold-saucer/deblocage-et-points.md:14`
- `systemes/gold-saucer/deblocage-et-points.md:5`
- `systemes/mirages/belles-tenues-facilement.md:21`
- `systemes/montures/gold-saucer.md:17`
- `systemes/montures/gold-saucer.md:23`
- `systemes/montures/gold-saucer.md:24`
- `systemes/montures/gold-saucer.md:25`
- `systemes/montures/gold-saucer.md:26`
- `systemes/montures/gold-saucer.md:27`
- `systemes/montures/gold-saucer.md:28`
- `systemes/montures/gold-saucer.md:29`
- `systemes/montures/gold-saucer.md:30`
- `systemes/montures/plusieurs-places.md:42`

## Corrections appliquées (2026-12-06)

Noms officiels relus dans XIVAPI v2 (`language=fr`, version `a6763f1ad063eb10`) avant écriture : `Addon` 14804, 12700, 8150, 2500, 5600, 12707, 9272, 8614, 8832, 13882, 5750, 5777 ; `ContentType` 8, 13, 21, 27 ; `Item` 29, 12839, 12841, 33913 ; `ClassJob` 1 à 7, 26, 29, 43 ; `Action` 116, 133, 178, 3561, 7496, 25867 ; `ContentRoulette` 1 ; `PlaceName` 147 ; `Quest` 66024, 66025, 67548, 67659 ; `DawnContent` (premier donjon d'Adjuration : Holminster, niveau 71) ; `GrandCompanyRank` 9. Les lignes du rapport ont été retrouvées par texte. Environ 190 notes touchées en tout, plus une quinzaine d'index YAML édités à la main (titres, descriptions, mots-clés, questions) ; `kb_index.py` a ensuite resynchronisé 249 résumés d'index.

| Constat | État | Fichiers | Détail |
|---|---|---|---|
| 1 | fait | 1 | Glossaire : « Renforts » (*Duty Support*) `[O]`, ajout d'Adjuration (*Trust*). |
| 2 | fait | 21 | « Soutien de mission » remplacé par « Renforts » partout (notes, titres, résumés, tags) ; le slug `soutien-de-mission-et-escouades` est conservé, son titre devient « Renforts et escouades ». L'équivalent courant n'est consigné que dans le glossaire. |
| 3 | fait | 1 | Adjuration dès le premier donjon de niveau 71 (Holminster) `[O]` (`DawnContent`). |
| 4 | fait | 3 | « Adjuration (*Trust*) » ; lien vers les livraisons personnalisées retiré de la ligne Adjuration. |
| 5 | fait | 3 | « Carnet d'objectifs », lien vers `carnet-d-objectifs` (`liens` mis à jour). |
| 6 | fait | 3 | Idem ; lien `defis.carrefour` retiré. |
| 7 | fait | 5 | « Carnet d'objectifs ». |
| 8 | fait | 2 | Débutant : Carnet d'objectifs dès le niveau 15, Aventures imaginaires de Khloe au niveau 60 (`routine-une-heure`, `premiere-session`). |
| 9 | fait | 1 | Vol ARR : « L'ultime passe d'armes » `[O]` (patch 5.3), lien vers le carrefour `vol.a-realm-reborn`. |
| 10 | fait | 1 | Déjà corrigé dans les tables ; seul « Péan » isolé (`barde/rotation.md`) est devenu « Péan martial ». Aucune confusion avec « Péon du Contemplateur » ailleurs. |
| 11 | fait | 1 | `mage-blanc/rotation.md` : Méga Médica, Extra Médica, Méga Chatoiement. |
| 12 | fait | 1 | « Extra Bactérie ». |
| 13 | fait | 1 | Limsa : Maraudeur, Arcaniste. Noms de classes `[O]` ; absence du Surineur à la création `[M]` (non lisible dans les données). |
| 14 | fait | 1 | Astromancien : « L'appel des étoiles » après « Premiers pas à la guilde des astromanciens ». |
| 15, 16, 19 | fait | 2 | Glossaire : Donjon sans fond, Commode à mirages, ALÉA. |
| 17 | fait | 13 | « Outil de mission » (y compris *Duty Finder* seul dans `verminion-et-mahjong`). |
| 18 | fait | environ 45 + 4 index | « Peuples alliés (anciennement tribus) » dans titres, résumés, glossaire et index ; texte en « peuples alliés ». Dossier `quetes-tribales` et slugs conservés. Le titre de quête « Deux tribus, une déesse » est laissé tel quel. Aussi « sociétés alliées » remplacé. |
| 20, 21 | fait | 5 | « Avoirs d'artisan (bleu) » (Item 12839, 12841) et « assignats mauves d'artisan » (Item 33913) ; ligne ajoutée dans `assignats-artisan`. |
| 22 | non fait (consigne) | 0 | `kb_index.py` a tourné en fin de passe (249 résumés resynchronisés). |
| 23 | fait | 5 | « Salle des novices (*Hall of the Novice*) `[O]` ». |
| 24 | fait | 4 | « La Grande Mascarade » `[O]`. |
| 25 | fait | 5 | « Méga Cactpot » ; noms FR des deux quêtes `[O]` (Quest 66024, 66025). |
| 26 | fait, `[?]` | 3 | Les données ne donnent pas l'heure européenne du tirage : les trois notes disent « heure européenne non confirmée `[?]` ». |
| 27 | fait | 1 | Reliques ARR : armes du Zodiaque après *The Ultimate Weapon* `[R]`. |
| 28, 29, 30 | fait | 1 | `extensions/dawntrail/deblocages.md` : Pictomancien, Rôdeur vipère corrigés, rubrique « Quêtes de rôle (90 à 100) » ajoutée `[O]`. |
| 31, 32 | fait | 1 | `extensions/endwalker/deblocages.md` : cinq délégués avec coordonnées des notes de job, Sage X:9.4 Y:13.0, Faucheur X:12.9 Y:8.6 `[O]`. |
| 33 | fait | 3 | Heavensward, Stormblood, Shadowbringers : tableaux quête FR + EN, PNJ, lieu, coordonnées, niveau `[O]` ; quêtes de rôle de Shadowbringers ajoutées. Ajout d'un tableau équivalent pour Dawntrail (Dresseur compris). |
| 34 | fait | 1 | Dawntrail : 6 zones, la sixième marquée SPOILER ; résumé « six zones ». |
| 35 | fait | 1 | « 81, 83, 85, 87, 89 et 90 ». |
| 36 | tranché | 3 | La quête de grade (id 66667) n'exige que la quête précédente de la compagnie `[O]` : « Un carnet oublié » retiré des conditions du grade, conservé comme condition des escouades `[R]`. |
| 37 | fait | 2 | « Limsa Lominsa - Le Tillac X:11.5 Y:11.0 » ; « Upper Decks » et « Ponts supérieurs » remplacés par Le Tillac (7 notes d'artisanat et de débutant). |
| 38 | fait | 4 | « Dresseur (*Beastmaster*) ». |
| 39 | fait | 3 | « actions oubliées » (titre de `actions-oubliees` compris ; l'équivalent courant retiré de la note). |
| 40 | fait | 2 | « mission aléatoire « gain de niveaux » ». Plus 3 notes pour « roulette de leveling ». |
| 41 | fait | 4 + 12 | « Aventures imaginaires de Khloe » ; « carnet de Khloe » remplacé aussi dans les notes mascottes, cartes aux trésors et carnets hebdomadaires. |
| 42 | fait | 2 | « Loi de la protraction » (`erudit/a-garder.md`, `rotation.md`). |
| 43 | sans objet | 0 | `samourai/deblocage.md` dit déjà « Hissatsu : Guren ». |
| 44 | `[?]` | 3 | Entraînement de base (jobs ARR et Heavensward) et entraînement tactique (tous jobs) : même formulation `[?]` dans les trois notes (aucune donnée du jeu lue). |
| 45 | non fait (consigne) | 0 | À faire par script. |
| 46 | fait | 9 | « PGS » ; les « cartes MGP » de Khloe sont des « coupons du Gold Saucer » (Item 14971, 16784, 22522) `[O]`. |
| Généralisation | fait | environ 90 | « roulette(s) » devenu « mission(s) aléatoire(s) » (61 notes, ids et noms de quêtes préservés) ; « ALEA » devenu « ALÉA » (24 notes). |
| Colonne « Action offerte » | rien à supprimer | 0 | 30 tables en ont une ; aucune n'est vide (au moins une action chacune, 1 sur 26 pour le Mage bleu). Les jobs sans action (Pictomancien, Rôdeur vipère, Dresseur) n'ont déjà plus la colonne. |

Fin de passe : `uv run tools/kb_index.py && uv run tools/kb_check.py` donne 0 erreur, 0 avertissement.
