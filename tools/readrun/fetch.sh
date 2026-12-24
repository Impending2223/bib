#!/bin/bash
# fetch.sh DIR ID NAME
d=${READRUN:?the scratchpad folder}/copies/$1; mkdir -p $d
[ -s "$d/$3" ] || curl -sSL -m 600 -o "$d/$3" "https://drive.usercontent.google.com/download?id=$2&export=download&confirm=t"
t=$(file -b "$d/$3"|cut -c1-40); 
if [[ $t == PDF* ]]; then n=$(pdfinfo "$d/$3" 2>/dev/null|awk '/^Pages/{print $2}'); pdftotext -layout "$d/$3" "$d/$3.txt" 2>/dev/null; c=$(wc -c <"$d/$3.txt"); fi
echo "$1/$3 | $t | pages $n | text $c"
