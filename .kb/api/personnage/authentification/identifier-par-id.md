---
id: api.personnage.authentification.identifier-par-id
titre: Trouver l'ID Lodestone d'un personnage par nom et monde
type: pas-a-pas
resume: La recherche `character/?q=<nom>&worldname=<monde>` du Lodestone renvoie l'ID entier du personnage, qui sert ensuite de clé stable.
tags: [id-lodestone, recherche, personnage, exemple]
publics: [tous]
patch: '7.58'
maj: '2026-12-06'
fiabilite: "?"
sources: [sources/api/personnage-editeur.md#personnage-authentification, sources/api/personnage-editeur.md#editeur-recherche-aventuriers]
liens: [api.personnage.general.strategie, api.personnage.verification-proprietaire.code-dans-presentation]
---
Contexte : l'ID Lodestone (entier, visible dans `/lodestone/character/<id>/`) identifie le personnage ; c'est la clé utilisée par FFXIV Collect et par les parseurs.

URL (testée, HTTP 200) : `https://fr.finalfantasyxiv.com/lodestone/character/?q=<nom>&worldname=<monde>`.
`worldname` accepte un monde (`Aegis`), un centre de données (`_dc_Chaos`) ou une région (`_region_3` = Europe).
Chaque résultat est un lien `a.entry__link` (ID dans le `href`), avec nom `.entry__name`, monde `.entry__world`, niveau de la classe affichée.

```python
import re, time, requests
from bs4 import BeautifulSoup
UA = "ff14-guide/0.1 (projet perso, lecture seule)"
r = requests.get("https://fr.finalfantasyxiv.com/lodestone/character/",
                 params={"q": "Nom Du Perso", "worldname": "Aegis"},
                 headers={"User-Agent": UA}, timeout=15)
for a in BeautifulSoup(r.text, "html.parser").select("a.entry__link"):
    print(int(re.search(r"/character/(\d+)/", a["href"]).group(1)))
time.sleep(1.5)
```

Testé le 2026-12-06 (code exécuté, un résultat attendu retrouvé) [V].

Pièges :
- Homonymes sur plusieurs mondes : restreindre au monde, faire confirmer au joueur.
- La recherche porte sur les profils publics ; un personnage absent des résultats peut ne pas être indexé ou avoir changé de nom `[?]`.
- Le nom et le monde peuvent changer (renommage, transfert) ; l'ID reste la clé, sans preuve écrite lue `[M]` : relire nom/monde à chaque rafraîchissement.
- Les noms de monde sont les noms officiels (anglais) quelle que soit la région du site.

Suite : [[api.personnage.general.strategie]] ; preuve de propriété : [[api.personnage.verification-proprietaire.code-dans-presentation]].
