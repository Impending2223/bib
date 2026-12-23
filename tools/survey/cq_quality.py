import os
"""quality.py [DATE...]: PDF pages whose OCR is poor (share of words that no other page of the corpus holds, or few words)."""
import re,glob,collections,sys,os,json
S=os.environ['CQ_DIR'] + '/cq/ocr'
P={f:re.findall(r"[A-Za-z]{2,}",open(f).read().lower()) for f in glob.glob(S+'/*/pages/*.txt')}
df=collections.Counter(w for ws in P.values() for w in set(ws))
def bad(date):
    out=[]
    for f in sorted(glob.glob(f'{S}/{date}/pages/*.txt')):
        ws=P[f]; n=int(os.path.basename(f)[:4])
        if len(ws)<60 : out.append((n,'few words')); continue
        s=sum(1 for w in ws if df[w]<4)/len(ws)
        if s>0.12: out.append((n,round(s,2)))
    return out
if __name__=='__main__':
    for d in (sys.argv[1:] or sorted(x.split('/')[-2] for x in glob.glob(S+'/*/meta.json'))): print(d,bad(d))
