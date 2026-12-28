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
