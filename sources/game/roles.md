# Sources — lot « rôles » (rôles, notions de combat, entraînement, lexique)

Compilé le 2026-12-06, patch 7.58. Faits reformulés ; étiquettes de fiabilité selon `.kb/CONVENTIONS.md`.

## sources-lues

| Source | URL / fichier | Consultée | Patch | Remarque |
|---|---|---|---|---|
| Dossier interne, §3.0 Notions communes | sources/ffxiv-base-de-connaissances.md | 2026-12-06 | 7.58 | GCD, oGCD, fenêtres, combos, outils d'entraînement |
| Dossier interne, §3.1.7 à 3.1.10 | idem | 2026-12-06 | 7.58 | Mitigation, rôle tank en donjon, stats, erreurs |
| Dossier interne, §8.1, 8.4, 8.5 | idem | 2026-12-06 | 7.58 | Donjons à 4, vocabulaire des mécaniques, étiquette |
| Dossier interne, §11 | idem | 2026-12-06 | 7.58 | Glossaire FR ↔ EN |
| Dossier interne, actions de rôle tank, soigneur, DPS physique à distance | idem (lignes « Actions de rôle ») | 2026-12-06 | 7.58 | Issues du Guide des jobs FR `[O]` |
| Guide des jobs FR, Moine | https://fr.finalfantasyxiv.com/jobguide/monk/ | 2026-12-06 | 7.58 | Actions de rôle du DPS mêlée `[O]` |
| Guide des jobs FR, Mage noir | https://fr.finalfantasyxiv.com/jobguide/blackmage/ | 2026-12-06 | 7.58 | Actions de rôle du DPS magique `[O]` |
| Guide des jobs FR, Barde | https://fr.finalfantasyxiv.com/jobguide/bard/ | 2026-12-06 | 7.58 | Niveaux et recharges du DPS physique à distance `[O]` |
| Console Games Wiki, Limit Break | https://ffxiv.consolegameswiki.com/wiki/Limit_Break | 2026-12-06 | non daté (cite 7.58) | Jauge de transcendance `[R]`, noms anglais seulement |
| Définitions officielles des rôles | sources/recherche/2026-12-06-rapport-deep-research.md | 2026-12-06 | 7.5x | `[O]` |

Illisible ou non lu : noms français officiels des limit breaks (aucune page FR lue) ; actions de rôle de la 7.58 hors Guide des jobs ; Icy Veins.

## tank
- Rôle : beaucoup de PV, sert de bouclier au groupe `[O]`. Actions de rôle (niveau, recharge) : Rempart 8/90 s, Coup bas 12/25 s, Provocation 15/30 s, Interjection 18/30 s, Rétorsion 22/60 s, Portée de bras 32/120 s, Dérobade 48/120 s `[O]`.
- Pulls : un pack pour jauger le soigneur, puis deux ; monstres dos au groupe ; Provocation reprend l'inimitié `[R]` (§3.1.8).
- Stats : critique > coup direct > détermination, éviter la vivacité (PLD, The Balance 7.4) `[R]`.
- Étiquette : gros pulls si le soigneur suit `[R]` (§8.5).

## soigneur
- Rôle : restaure les PV, atténue, retire les altérations, ressuscite `[O]`. Actions de rôle : Sérénité 8, Guérison 10, Rêve lucide 14/60 s, Magie prompte 18/40 s, Stoïcisme 44/120 s, Secours 48/120 s `[O]`.
- Règle The Balance : le rôle principal d'un soigneur est de faire des dégâts, on soigne quand c'est nécessaire `[R]` (§3.2.1).
- Étiquette : faire des dégâts ; ne pas sacrifier le groupe pour un DPS resté dans les zones `[R]`.

## dps-melee
- Rôle : attaque au contact, repose sur combos et placement `[O]`. Actions de rôle : Second souffle 8/120 s, Fauchage de jambe 10/40 s, Bain de sang 12/90 s, Restreinte 22/90 s, Portée de bras 32/120 s, Vrai Nord 50/45 s (2 charges) `[O]` (Guide Moine).

## dps-distance-physique
- Rôle : dégâts soutenus de loin et soutien aux alliés `[O]`. Actions de rôle : Écorche-jambe 6/30 s, Second souffle 8/120 s, Écorche-pied 10/30 s, Peloton 20/5 s, Écorche-tête 24/30 s, Portée de bras 32/120 s `[O]` (Guide Barde).

## dps-magique
- Rôle : limité dans ses déplacements par les incantations, excelle en dégâts explosifs `[O]`. Actions de rôle : Embrouillement 8/90 s, Sommeil 10, Rêve lucide 14/60 s, Magie prompte 18/40 s, Stoïcisme 44/120 s `[O]` (Guide Mage noir).

## transcendance
- Jauge (limit break) : en donjon à 4 joueurs seule la niveau 1 est possible (1 à 2 barres, 2e barre au boss final) ; à 8, niveau 2 possible (2 à 3 barres) ; trials et raids : 3 barres au départ `[R]` CGW.
- Niveaux 1 et 2 communs au rôle, niveau 3 propre au job. Jobs limités (Mage bleu, Beastmaster) : aucune limit break `[R]`.
- Tank : Shield Wall −20 % 10 s, Stronghold −40 % 12 s, Last Bastion (PLD) −80 % 8 s. Soigneur : Healing Wind 25 % PV, Breath of the Earth 60 %, Pulse of Life (MB) 100 % et relève les KO. Mêlée : Braver, Bladedance (×2,2), Final Heaven (Moine, ×3,5). Physique distance : Big Shot, Desperado (×2,167), Sagittarius Arrow (Barde, ×3,5). Magique : Skyshard, Starstorm (×2,167), Meteor (MN, ×3,5) `[R]`.
- Remplissage : une barre en ~2 min 18 s en groupe complet à 3 barres ; ~6 min 42 s en donjon à 4 `[R]`. Mode Explorer : toutes les LB testables en solo `[R]`.

## combat
- GCD 2,5 s de base ; oGCD entre deux GCD, 2 maximum entre deux GCD de 2,5 s `[R]` The Balance. Buffs à 60/120 s synchronisés en groupe `[R]`. Combo : ordre à respecter, sinon perte du bonus `[M]`.
- Vocabulaire des mécaniques (§8.4) : package, dispersion, tankbuster, dégâts de groupe, regard, projection, liens, tour, ligne, enrage `[R]`, réponses détaillées `[M]`.
- Mitigation : Rempart, Sentinelle, Rétorsion, etc. (§3.1.7) `[R]`.
- Positionnels, dégâts sur la durée, résurrection, effet détaillé des statistiques, materias : connaissance du modèle `[M]`, aucune source lue dans ce lot.

## entrainement
- Mannequins (Striking Dummy) : cités, abords des camps, logements `[R]`.
- Hall of the Novice : niveau 15 `[R]`. Stone, Sky, Sea : quête *A Striking Opportunity*, Boisterous Bruiser, Idyllshire X:7.3 Y:6.0 ; un site par extension ; détruire un mannequin en 3 minutes ; mesure imparfaite `[V]`.
- Soutien de mission : tous les donjons de l'épopée `[R]` (§8.1). Escouades, mode exploration, exigences précises : `[M]`.

## lexique
- Table §11 du dossier (FR ↔ EN) `[R]`. Vocabulaire §8.4 `[R]`.
