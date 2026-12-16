"""Settle as distinct (`./bib resolve ID --take keep`) every duplicate flag that one merged, audited patch
left: the entries whose only conflicts are `kind: duplicate` written by that patch. Field conflicts are
left for the session. Run under the tree lock, after `./bib merge --auto` (rules/running.md, S13, S14).
    tools/withlock.sh python3 tools/keepdups.py PATCHNAME"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tools.bib import store
from tools.bib.merge import resolve


def flagged(series, name):
    """Ids whose conflicts are all duplicate flags from patch `name` (with or without its date prefix)."""
    import re
    names = {name, re.sub(r'^\d{4}-\d{2}-\d{2}-', '', name)}
    out = []
    for lst in series.lists.values():
        for _s, e in lst.entries():
            cs = e.get('conflict') or []
            if cs and all('field' not in c and c.get('kind') == 'duplicate'
                          and str(c.get('from', '')).removesuffix('.yaml') in names for c in cs):
                out.append(e['id'])
    return out


if __name__ == '__main__':
    name = sys.argv[1].removesuffix('.yaml').split('/')[-1]
    series = store.Series()
    ids = flagged(series, name)
    touched, save = {}, series.save_section
    series.save_section = lambda sec: touched.__setitem__(id(sec), sec)   # each section written once, at the end
    for i in ids:
        resolve(series, i, 'keep')
    for sec in touched.values():
        save(sec)
    print(f"{len(ids)} duplicate flags settled as distinct ({name})")
