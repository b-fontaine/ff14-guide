#!/bin/sh
# Lancé par firebase.json (hosting.predeploy) avant toute publication : refuse site/dist s'il manque
# ou s'il vient d'une construction pour l'émulateur (task compte:emulateurs).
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
