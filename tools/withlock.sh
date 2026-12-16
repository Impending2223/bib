#!/bin/sh
# Run a command holding the tree lock, so that merges, combines and builds never overlap (rules/running.md, S13).
#   tools/withlock.sh ./bib merge --auto inbox/PATCH.yaml
# The lock file lives in .git, outside the tree; flock waits for the holder to finish.
exec flock "$(git -C "$(dirname "$0")/.." rev-parse --git-common-dir)/tree.lock" "$@"
