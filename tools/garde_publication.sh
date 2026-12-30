#!/bin/sh
# Lancé par firebase.json (hosting.predeploy) avant toute publication : refuse site/dist s'il manque,
# s'il vient d'une construction pour l'émulateur (task compte:emulateurs), ou s'il contient un job en brouillon
# sans JOBS_BROUILLONS=1 (aperçus et contrôles seulement).
dist="${1:-site/dist}"
if [ ! -f "$dist/index.html" ]; then
  echo "Publication refusée : $dist est vide. Construisez d'abord le site : task build" >&2
  exit 1
fi
if [ -e "$dist/.emulateur" ] || grep -rqsF '127.0.0.1:9099' "$dist"; then
  echo "Publication refusée : $dist est une construction pour l'émulateur Firebase (projet fictif, responsable de démonstration)." >&2
  echo "Reconstruisez avec la vraie configuration de site/.env : task build, puis relancez la publication (ou task deploy)." >&2
  exit 1
fi
# Un job en brouillon (page marquée <meta name="ff14g-brouillon">) n'est admis que dans un aperçu ou un contrôle,
# lancés avec JOBS_BROUILLONS=1 ; la publication en ligne ne la pose jamais.
if [ "${JOBS_BROUILLONS:-}" != "1" ]; then
  brouillons=$(grep -rlsF --include='*.html' 'name="ff14g-brouillon"' "$dist")
  if [ -n "$brouillons" ]; then
    echo "Publication refusée : $dist contient un job en brouillon, non relu :" >&2
    echo "$brouillons" | sed 's/^/  /' >&2
    echo "Reconstruisez sans JOBS_BROUILLONS : task build, puis relancez la publication (ou task deploy)." >&2
    exit 1
  fi
fi
# Un rôle en brouillon de la rubrique Équipement vit dans les données générées (equipement.json, clé « brouillons »),
# pas dans une page marquée : un fichier généré avec EQUIPEMENT_BROUILLONS=1 puis laissé sur disque est refusé ici.
if [ "${EQUIPEMENT_BROUILLONS:-}" != "1" ]; then
  equipement="$(dirname "$dist")/src/data/equipement.json"
  # Fichier introuvable, illisible ou sans clé « brouillons » (génération ancienne) : refusé comme un brouillon.
  if ! python3 -c 'import json,sys; sys.exit(0 if json.load(open(sys.argv[1])).get("brouillons") == [] else 1)' "$equipement" 2>/dev/null; then
    echo "Publication refusée : $equipement est absent, ancien, ou contient un rôle en brouillon (Équipement), non relu." >&2
    echo "Régénérez sans EQUIPEMENT_BROUILLONS : task data:force, puis task build, puis relancez la publication (ou task deploy)." >&2
    exit 1
  fi
fi
