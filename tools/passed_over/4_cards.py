import json,re,glob,yaml,collections,math,datetime,unicodedata
import os
S=os.environ['WORK']
exec(open('tools/passed_over/3_grounds.py').read().split("if __name__")[0].replace('print(','(lambda *a:None)(')) if False else None
keep=json.load(open(S+'/keep.json'))
# cards
cards={}
for f in glob.glob('works/*.yaml'):
    d=yaml.load(open(f),Loader=yaml.CSafeLoader)
    for c in d.get('cards',[]):
        cards[c['id']]=c
        for a in c.get('aliases',[]) or []: cards.setdefault(a,c)
def card_of(f):
    t=open(f,errors='replace').read()
    head=t[:1500]
    stem=f.split('/')[-1][:-3]
    s=re.sub(r'^(audit-(\d{4}-\d\d-\d\d-)?)','',stem)
    s2=re.sub(r'(-(sonnet|haiku))$','',s)
    if 'w.'+s2 in cards: return cards['w.'+s2]['id']
    ids=[i for i in re.findall(r'\bw\.[a-z0-9]+(?:-[a-z0-9]+)*',head) if i in cards]
    if ids: return cards[ids[0]]['id']
    pre=[k for k in cards if k.startswith('w.'+s2)]
    if len(pre)==1: return cards[pre[0]]['id']
    ids=collections.Counter(i for i in re.findall(r'\bw\.[a-z0-9]+(?:-[a-z0-9]+)*',t) if i in cards)
    if ids: return cards[ids.most_common(1)[0][0]]['id']
    return ''
F={f:card_of(f) for f in {x['f'] for x in keep}}
json.dump(F,open(S+'/cards.json','w'))
