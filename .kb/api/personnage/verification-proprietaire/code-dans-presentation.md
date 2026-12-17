---
id: api.personnage.verification-proprietaire.code-dans-presentation
titre: Vérifier la propriété par un code dans la présentation Lodestone
type: pas-a-pas
resume: Générer un code aléatoire, demander au joueur de le coller dans sa présentation Lodestone, relire `.character__selfintroduction` et comparer.
tags: [verification, code, presentation, pas-a-pas]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: V
sources: [sources/api/personnage-editeur.md#personnage-verification-proprietaire, sources/api/personnage-editeur.md#personnage-lodestone-scraping]
liens: [api.personnage.authentification.identifier-par-id, api.personnage.lodestone-scraping.requetes-et-regions, api.personnage.verification-proprietaire.carrefour]
---
Contexte : le joueur a déjà donné nom et monde ; on a l'ID ([[api.personnage.authentification.identifier-par-id]]).

1. **Générer** un code unique et court, lié à la session, valable ~30 minutes.
2. **Demander** au joueur de l'ajouter dans la zone « Présentation » de son profil Lodestone, de l'enregistrer, puis de revenir. (La modification se fait connecté au Lodestone par le joueur lui-même ; chemin exact des menus non testé `[M]`.)
3. **Relire** la page publique du personnage : `.character__selfintroduction` (vide = « - »).
4. **Comparer** : si le code y figure, la preuve est faite ; stocker `verifie_le` et l'ID, jamais le code.
5. **Inviter à effacer** le code ensuite (il est public).

```python
import secrets
code = "ff14guide-" + secrets.token_hex(4)      # ex. ff14guide-9f2c1a7e

def verifie(char_id, code, get_html):
    from bs4 import BeautifulSoup
    el = BeautifulSoup(get_html(char_id), "html.parser").select_one(".character__selfintroduction")
    return bool(el) and code in el.get_text(" ", strip=True)
```

Lecture de la présentation testée sur une page réelle [V] ; le test positif complet (code collé) n'a pas été fait, faute de compte.

Pièges :
- Le cache du Lodestone (`s-maxage=60`) peut retarder la page d'une minute ([[api.personnage.lodestone-scraping.requetes-et-regions]]).
- Un code trop court ou trop visible peut être copié par un autre joueur : lier le code à une session et à un seul ID.
- Procédé courant : FFXIV Collect utilise lui aussi un marqueur dans la présentation (`ffxivcollect:hidden`) [R].

Retour : [[api.personnage.verification-proprietaire.carrefour]].
