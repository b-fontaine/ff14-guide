#!/bin/sh
# Lancé par firebase.json (hosting.predeploy) avant toute publication : refuse site/dist s'il manque,
# s'il vient d'une construction pour l'émulateur (task compte:emulateurs), ou s'il contient une page en brouillon
# (job de JOBS_BROUILLONS=1 ou rôle de la rubrique Équipement d'EQUIPEMENT_BROUILLONS=1) sans JOBS_BROUILLONS=1
# (aperçus et contrôles seulement). Ne fait que lire site/dist.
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
# Une page en brouillon (marquée <meta name="ff14g-brouillon">) : job en brouillon ou rôle en brouillon de la
# rubrique Équipement. Elle n'est admise que dans un aperçu ou un contrôle, lancés avec JOBS_BROUILLONS=1 (les aperçus
# posent aussi EQUIPEMENT_BROUILLONS=1) ; la publication en ligne ne pose jamais ces variables.
if [ "${JOBS_BROUILLONS:-}" != "1" ]; then
  brouillons=$(grep -rlsF --include='*.html' 'name="ff14g-brouillon"' "$dist")
  if [ -n "$brouillons" ]; then
    echo "Publication refusée : $dist contient une page en brouillon (job ou rôle de la rubrique Équipement), non relue :" >&2
    echo "$brouillons" | sed 's/^/  /' >&2
    echo "Reconstruisez sans JOBS_BROUILLONS ni EQUIPEMENT_BROUILLONS : task build, puis relancez la publication (ou task deploy)." >&2
    exit 1
  fi
fi
