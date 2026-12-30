B=$(git merge-base HEAD origin/main)
ids(){ git grep -hoE "^ *- id: cal\.[A-Za-z0-9._-]+" $1 -- lists/cal | sed 's/.*id: //' | sort -u; }
ids $B > /tmp/claude-0/s/530152238032/scratchpad/main/i-base; ids origin/main > /tmp/claude-0/s/530152238032/scratchpad/main/i-main; ids HEAD > /tmp/claude-0/s/530152238032/scratchpad/main/i-mine
cd /tmp/claude-0/s/530152238032/scratchpad/main
comm -23 i-main i-base > n-main; comm -23 i-mine i-base > n-mine; wc -l n-main n-mine; comm -12 n-main n-mine > n-clash; wc -l n-clash; head -30 n-clash
