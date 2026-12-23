#!/bin/sh
# Entry point for the tools. ./bib --help, or see CLAUDE.md.
# Waits its turn: at most five commands run at once on this machine.
D="$(dirname "$0")"
while :; do
  for i in 1 2 3 4 5; do
    exec 9>"/home/user/readings/slots/$i"
    if flock -n 9; then exec python3 "$D/tools/bibcli.py" "$@"; fi
  done
  sleep 0.5
done
