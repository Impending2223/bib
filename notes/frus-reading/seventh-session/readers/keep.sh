#!/bin/sh
# keep.sh SHORT : copy the Haiku reader's own patch before the readers' merge
R=/tmp/claude-0/s/530152238032/scratchpad/readers; cp $R/frus-$1-haiku/inbox/*$1-haiku.yaml ${R%/readers}/orig/$(echo $1 | cut -c6-)-haiku.yaml
