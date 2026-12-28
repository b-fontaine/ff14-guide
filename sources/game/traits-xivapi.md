# Sources — traits des jobs de combat (XIVAPI v2)

Textes officiels des traits des 21 jobs de combat, lus pour écrire les notes `.kb/game/jobs/<job>/traits-par-niveau.md`.

## Sources lues

1. **XIVAPI v2, table `TraitTransient`** (texte français des traits, donnée officielle du jeu) — `https://v2.xivapi.com/api/sheet/TraitTransient?rows=<ids>&language=fr&fields=Description` — lu le 2026-12-28. Version des données renvoyée par l'API : `a6763f1ad063eb10`, nommée `7.58x1` et `latest` par `https://v2.xivapi.com/api/version` ; schéma `exdschema@2:rev:e773c41a90aed788cf4c1c48469fa85618ef01fb`. Patch couvert : 7.58.
2. **Identifiants, niveaux et noms des traits** : lignes `T…` de `sources/game/actions-xivapi/<job>.csv` et, pour les traits de rôle, de `sources/game/actions-xivapi/role-*.csv` (déjà dans le dépôt).
3. **Table `Action` du jeu** (cache local `data/cache/actions.json`, tiré de XIVAPI v2 par `tools/cache_jeu.py`, non commité) : charges, recharge et temps de lancement de base d'une action, c'est-à-dire avant tout trait. Exemples lus : Ricochet 2 charges, Tacticien 120 s, Iaijutsu 1,8 s.

## Méthode et limites

- 374 traits distincts lus (408 lignes dans les notes, les traits de rôle étant répétés dans chaque job du rôle).
- XIVAPI ne rend la description d'une action qu'au niveau 100 (`Description`, `@as(html)` et `@as(raw)` donnent le même texte, essayé sur les actions 9 et 7535). Quand un trait dit seulement « augmente à » ou « allonge à », la valeur d'avant n'est donc lisible que si la table `Action` la porte (charges, recharge, temps de lancement) ou si un trait antérieur la cite. Sinon les notes écrivent « valeur d'avant non donnée par le jeu » : rien n'est déduit.
- La règle « un contenu ramené à un palier ne garde que les traits appris à ce niveau ou avant » n'a pas été relue dans une source officielle : elle est étiquetée `[M]` dans les notes.
- Les traits des niveaux 15, 22 et 30 listés pour l'Érudit viennent de la classe Arcaniste ; la table `Action` réserve Infusion d'éther à l'Arcaniste et à l'Invocateur.

## Valeurs d'avant que le jeu ne donne pas

Durées, pourcentages et maximums (hors puissances) :

- Schiltron (*Sheltron*), durée avant le niveau 74 (Paladin).
- Intervention (*Intervention*), durée avant le niveau 82 (Paladin).
- Rétorsion (*Reprisal*), durée avant le niveau 98 (rôle).
- Exaltation naissante (*Nascent Flash*), durée avant le niveau 82 (Guerrier).
- Ombre vivante (*Living Shadow*), puissance des attaques de l'estime avant le niveau 88 (Chevalier noir).
- Extra Ruine (*Ruin II*), puissance avant le niveau 54 (Érudit).
- Loi de la guerre (*Art of War*), puissance avant le niveau 54 (Érudit).
- Toxikon, puissance avant le niveau 72 (Sage).
- Physis II, durée du bonus de 10 % aux soins reçus avant le niveau 98 (Sage).
- Fraternité (*Brotherhood*), chances d'ouverture de chakra de Fraternité méditative avant le niveau 88 (Moine).
- Second souffle (*Second Wind*), puissance avant le niveau 94 (rôle).
- Restreinte (*Feint*), durée avant le niveau 98 (rôle).
- Saut (*Jump*), puissance avant le niveau 54 (Chevalier dragon).
- Percée véritable (*True Thrust*), puissance avant le niveau 76 (Chevalier dragon).
- Percée vorpale (*Vorpal Thrust*), puissance avant le niveau 76 (Chevalier dragon).
- Griffe perçante (*Piercing Talon*), puissance avant le niveau 76 (Chevalier dragon).
- Éventration (*Disembowel*), puissance avant le niveau 76 (Chevalier dragon).
- Fléau du dragon (*Drakesbane*), puissance avant le niveau 86 (Chevalier dragon).
- Geirskögul, puissance avant le niveau 90 (Chevalier dragon).
- Naströnd, puissance avant le niveau 90 (Chevalier dragon).
- Ninki gagné par un combo de Lame éolienne (*Aeolian Edge*) ou de Perce-armure (*Armor Crush*) avant le niveau 78 (Ninja).
- Bhavacakra sous l'effet Meisui, puissance avant le niveau 88 (Ninja).
- Fûgetsu et Fûka, effet avant le niveau 78 (Samouraï).
- Esprit ophidien (les degrés accordés par Réminiscence), maximum avant le niveau 96 (Rôdeur vipère).
- Troubadour (*Troubadour*), réduction des dégâts avant le niveau 98 (Barde).
- Flambée (*Wildfire*), puissance ajoutée par technique d'arme avant le niveau 78 (Machiniste).
- Tacticien (*Tactician*), réduction des dégâts avant le niveau 98 (Machiniste).
- Samba protectrice (*Shield Samba*), réduction des dégâts avant le niveau 98 (Danseur).
- Polyglotte, degré maximal avant le niveau 80 (Mage noir).
- Embrouillement (*Addle*), durée avant le niveau 98 (rôle).
- VerFoudre (*Verthunder*) et VerVent (*Veraero*), puissance avant le niveau 62 (Mage rouge).
- Déplacement (*Displacement*) et Engagement (*Engagement*), puissance avant le niveau 72 (Mage rouge).
- Ce que Cartouche de sang (*Bloodfest*) donne du niveau 76 au niveau 87 (Pistosabreur).

Puissances : pour toute action citée par un trait « Actions améliorées », « Magie curative améliorée » ou équivalent, la puissance d'avant le premier trait qui la cite n'est pas donnée ; les notes listent ces actions job par job.

## Traits lus, par job

## paladin

Paladin : 20 traits de job (ids 207, 209, 246, 260, 261, 262, 263, 264, 317, 412, 413, 414, 415, 416, 504, 564, 565, 566, 650, 665) et 2 trait(s) de rôle tank (ids 639, 640).

## guerrier

Guerrier : 19 traits de job (ids 157, 218, 249, 265, 266, 267, 268, 269, 318, 417, 418, 419, 420, 421, 505, 567, 568, 569, 654) et 2 trait(s) de rôle tank (ids 639, 640).

## chevalier-noir

Chevalier noir : 13 traits de job (ids 158, 159, 271, 319, 422, 423, 506, 511, 570, 571, 572, 573, 663) et 2 trait(s) de rôle tank (ids 639, 640).

## pistosabreur

Pistosabreur : 14 traits de job (ids 257, 258, 259, 320, 424, 425, 426, 427, 507, 574, 575, 576, 666, 667) et 2 trait(s) de rôle tank (ids 639, 640).

## mage-blanc

Mage blanc : 21 traits de job (ids 23, 25, 26, 179, 180, 181, 182, 196, 307, 308, 309, 310, 487, 488, 489, 490, 623, 624, 625, 626, 651) et 1 trait(s) de rôle soigneur (ids 644).

## erudit

Érudit : 19 traits de job (ids 66, 69, 184, 214, 217, 311, 312, 313, 324, 466, 467, 491, 492, 493, 494, 627, 628, 629, 656) et 1 trait(s) de rôle soigneur (ids 644).

## astromancien

Astromancien : 20 traits de job (ids 122, 124, 125, 186, 187, 188, 189, 314, 315, 316, 497, 498, 499, 500, 631, 632, 633, 634, 635, 673) et 1 trait(s) de rôle soigneur (ids 644).

## sage

Sage : 16 traits de job (ids 368, 369, 370, 371, 372, 373, 374, 375, 376, 377, 378, 510, 636, 637, 638, 669) et 1 trait(s) de rôle soigneur (ids 644).

## moine

Moine : 19 traits de job (ids 160, 245, 364, 365, 366, 367, 428, 429, 430, 431, 432, 433, 512, 513, 518, 577, 578, 579, 660) et 2 trait(s) de rôle DPS de mêlée (ids 641, 642).

## chevalier-dragon

Chevalier dragon : 13 traits de job (ids 163, 247, 275, 434, 435, 437, 438, 508, 580, 581, 582, 583, 653) et 2 trait(s) de rôle DPS de mêlée (ids 641, 642).

## ninja

Ninja : 19 traits de job (ids 90, 93, 165, 166, 250, 279, 280, 439, 440, 441, 515, 516, 522, 584, 585, 586, 587, 588, 661) et 2 trait(s) de rôle DPS de mêlée (ids 641, 642).

## samourai

Samouraï : 15 traits de job (ids 208, 215, 277, 278, 443, 514, 519, 520, 521, 589, 590, 591, 592, 593, 655) et 2 trait(s) de rôle DPS de mêlée (ids 641, 642).

## faucheur

Faucheur : 14 traits de job (ids 379, 380, 381, 382, 383, 384, 385, 386, 387, 523, 594, 596, 597, 657) et 2 trait(s) de rôle DPS de mêlée (ids 641, 642).

## rodeur-vipere

Rôdeur vipère : 13 traits de job (ids 524, 525, 526, 527, 528, 529, 530, 531, 532, 533, 534, 674, 675) et 2 trait(s) de rôle DPS de mêlée (ids 641, 642).

## barde

Barde : 22 traits de job (ids 17, 18, 20, 168, 169, 282, 283, 284, 285, 286, 287, 444, 445, 446, 447, 448, 598, 599, 600, 601, 602, 668) et 1 trait(s) de rôle DPS physique à distance (ids 642).

## machiniste

Machiniste : 21 traits de job (ids 117, 119, 288, 289, 290, 291, 292, 293, 294, 449, 450, 451, 452, 517, 603, 604, 605, 606, 607, 608, 658) et 1 trait(s) de rôle DPS physique à distance (ids 642).

## danseur

Danseur : 16 traits de job (ids 251, 252, 253, 254, 255, 256, 453, 454, 455, 456, 457, 609, 610, 611, 612, 662) et 1 trait(s) de rôle DPS physique à distance (ids 642).

## mage-noir

Mage noir : 23 traits de job (ids 29, 31, 32, 171, 172, 174, 295, 296, 297, 322, 458, 459, 460, 461, 462, 463, 465, 509, 613, 614, 615, 616, 659) et 2 trait(s) de rôle DPS magique (ids 643, 644).

## invocateur

Invocateur : 25 traits de job (ids 66, 69, 178, 217, 466, 467, 468, 469, 470, 471, 473, 474, 475, 476, 477, 478, 479, 480, 481, 502, 503, 617, 618, 619, 664) et 2 trait(s) de rôle DPS magique (ids 643, 644).

## mage-rouge

Mage rouge : 15 traits de job (ids 195, 200, 201, 216, 303, 304, 306, 482, 483, 484, 485, 620, 621, 622, 652) et 2 trait(s) de rôle DPS magique (ids 643, 644).

## pictomancien

Pictomancien : 16 traits de job (ids 537, 538, 539, 540, 541, 542, 543, 544, 545, 546, 670, 671, 672, 676, 677, 678) et 2 trait(s) de rôle DPS magique (ids 643, 644).
