# mem.sh OUT PATTERN: every 5 s while PATTERN runs: free memory and each process's pss
while pgrep -f "^python3 .*$2" >/dev/null; do
 echo "$(date +%H:%M:%S) $(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo) $(for p in $(pgrep -f "^python3 .*$2"); do awk '/^Pss:/{p=$2}/^Rss:/{r=$2}/^Private_Dirty/{d=$2}END{if(r>50000)printf "r%d/p%d/d%d ",r/1024,p/1024,d/1024}' /proc/$p/smaps_rollup 2>/dev/null; done)"; sleep 5; done > $1
