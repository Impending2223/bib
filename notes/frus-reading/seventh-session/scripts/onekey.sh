#!/bin/sh
# onekey.sh OLD NEW [OLD NEW ...]: one person's old row out, its tag to the FRUS key (run under withlock)
while [ $# -gt 1 ]; do o=$1; n=$2; shift 2
 F=$(grep -rlE "name:$o([],: ]|\$)" lists inbox/*.yaml); [ -n "$F" ] && sed -i -E "s/name:$o([],: ]|\$)/name:$n\1/g" $F
 sed -i -E "/^ *$o:/d" sources/people.yaml sources/polities.yaml; echo "$o -> $n: $(echo $F | wc -w) files"; done
