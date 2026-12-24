# finishx.sh MESSAGEFILE NAME...: fold the named runs' witness files (the inbox holds other sessions' too), then seed, conflicts and register side by side, commit, push
cd /home/user/bib; S=${READS:?the working folder}; H=/home/user/bib/tools/docreads
python3 $H/childfollows.py | grep -v "^ "
M="$1"; shift; F=(); for n in "$@"; do F+=(inbox/witnesses/*-$n-*.yaml); done; echo "${F[@]}"; for f in "${F[@]}"; do [ -f "$f" ] && { python3 $H/dedupwit.py "$f"; python3 -I tools/witnesses/fold.py "$f" | tail -1; }; done
python3 -I tools/vis/seed.py 2>&1 | tail -2 & ./bib conflicts | tail -1 & python3 $H/reg.py /home/user/bib & wait
git add -A -- . $EXCL; git diff --cached | grep -cE "^\+ +conflict:$"; git commit -qF "$M"; git push -q 2>&1 | tail -1; git log --oneline -1; git status --short | head -3
echo done
