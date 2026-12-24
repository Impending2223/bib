import sys
root=sys.argv[1]; sys.path.insert(0,root+'/tools')
from bib import lives,store
s=store.load() if hasattr(store,'load') else store.Series()
for w,m in lives.register_problems(s): print(m)
