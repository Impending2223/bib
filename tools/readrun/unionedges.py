"""unionedges.py BYWORK TREEFILE: appends to sources/witnesses/by-work/BYWORK.yaml the edges of a readers' tree's copy (set aside
before `bringin.py`, which refuses a by-work file the main tree holds already) that are not in it: same `at` and `of` is the same edge."""
import sys, yaml
f = f'/home/user/bib/sources/witnesses/by-work/{sys.argv[1]}.yaml'
q = lambda v: v if str((yaml.safe_load('k: ' + v) if ': ' not in v and ' #' not in v else {'k': None})['k']) == v else "'" + v.replace("'", "''") + "'"
have = {(str(x['at']), x['of']) for x in yaml.safe_load(open(f)) or []}; n = 0
with open(f, 'a') as out:
    for x in yaml.safe_load(open(sys.argv[2])) or []:
        if (str(x['at']), x['of']) in have: continue
        have.add((str(x['at']), x['of'])); n += 1
        out.write(f"- at: {q(str(x['at']))}\n" + ''.join(f'  {k}: {q(str(v))}\n' for k, v in x.items() if k != 'at'))
yaml.safe_load(open(f)); print(n, 'edges appended')
