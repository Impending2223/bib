import yaml,re,glob,sys
ids={}
for p in glob.glob('inbox/merged/2026-12-23-frus-1967-0[67]-*.yaml'):
    for i in re.findall(r'\bid: (cal\.[\w.\-]+)',open(p).read()): ids[i]=p[-14:-5]
for f in ['lists/cal/196706.yaml','lists/cal/196707.yaml','lists/cal/196705.yaml','lists/cal/196708.yaml']:
    d=yaml.load(open(f),Loader=yaml.CSafeLoader); L=d.get('entries') or d
    for e in L:
        if e.get('id') in ids:
            c=e.get('c') or ''; n=e.get('n') or ''
            if len(c)<45 or c.startswith(('Names','[','Made')) or not n: print('THIN',e['id'],c[:80])
            if e.get('date')=='1967-07-21' and not e.get('time') and not e.get('time_range') and re.search(r'\d{3,4}Z|\d(:\d\d)? [ap]\.m\.',c+n): print('HOUR',e['id'],e.get('time_band'),re.findall(r'.{25}(?:\d{3,4}Z|\d(?::\d\d)? [ap]\.m\.).{15}',c+n)[:2])
