import json,re,collections,random,sys
import os
S=os.environ['WORK'];r=json.load(open(S+'/r2.json'))
def final(g):
    p=re.split(r'(?i)\*{0,2}re-ruled[^:]{0,60}:\*{0,2}',g)
    return p[-1].strip() if len(p)>1 and p[-1].strip() else g.strip()
RES=re.compile(r'(?i)cal\.\d{4}|\balready\b|(?<!not )(?<!not yet )\bentered\b|(?<!not )\bcited\b|\bsettled\b|in the calendar|\bfolded\b|\bjoined (to|into|in)\b|\bmerged\b|^added|\bNow entered|told (in|under|at|with|there)|^in as|^in cal|add-words|election block|not events? of their own: (every|the entries)|the indicators tables|approval table|executive roster|\bin the patch|already')
SPAN=re.compile(r'(?i)(outside|before|after|beyond|predates|past)[^.;]{0,30}\bspan\b|outside (R1|C3)|out of the (brief|span)[^.;]{0,20}(before|after)|before (Jan\. 1, )?1960|after (Jan\. (19|20), )?19(69|70)')
VALID=re.compile(r'(?i)later (account|judg|recollection|view|comment|commentary|reflection)|retrospect|historian\'s|author\'s (own )?(judg|comment|view|reading|analysis|opinion)|covering (note|paper|letter|memo)|transmittal|\b(a )?meal\b|\bweather\b|C16|\bgloss\b|C11|cut short|\bsports?\b(?! writer)|entertainment|\bRenmin\b.{0,40}(workshop|commune)|not borne out|does not (treat|give|support)|not (on|in) the page')
KINDS=[ # key, regex, rule
 ('private',r'(?i)private|social|family|personal|health|drink|trivia|courtship|household|\boff the job','C5 [f2e4]'),
 ('minor',r'(?i)\bminor\b|below the (level|calendar)|too (small|minor|slight)|routine|ceremon|courtesy|incidental|passing|detail\b|marginal|not significant|of no moment|lacking substance','C10 [956b]'),
 ('brief',r'(?i)out of (the )?(brief|scope)|outside (the )?(brief|scope)|no bearing|not (Washington|U\.?S\.?|American)|outside R18|no thread|not in scope','C3 [a8f3]'),
 ('kind',r'(?i)correspondent|internal|editorial|\bcolumns?\b|prank|no business|reporter|not events?\b|not say (it|they) w|no public|private citizen|no act\b|not an (act|event)|no event|mere|remark|analysis|attitude|mood|figure|statistic|forecast|\bopinion\b|journalism|press|\bcomment|\bplan\b|condition|no decision|no action|only (referred|mentioned|a mention)|rhetoric|background|general|a view\b|assessment|no word on|not shown','C5 [f2e4]'),
 ('local',r'(?i)\blocal\b|commemorat|provinc|anniversar','C5 [f2e4]'),
 ('repeat',r'(?i)repetition|repeats|\bsame\b|adds (nothing|no)|duplicat|as above|covered','C10 [956b]'),
 ('draft',r'(?i)\bdraft|preparation|not sent|unsent|passed-over paper','C10 [956b]'),
 ('nodate',r'(?i)undated|no (day|date|month)|(day|date|month)s? (is |are )?not (given|stated|known)|year only|only the year|no exact','C6 [286c]'),
 ('notdone',r'(?i)not entered|not (yet )?read in|this run|next (reader|run|pass|batch)|want of room|not reached|left for|later (pass|run|batch)|not written|not yet|for the audit|second reader|waiting|reader\'s|other run|not this one|not read whole','C31 [b1dd]'),
 ('lead',r'(?i)\blead','C32 [03a9]'),
]
YR=re.compile(r'(?<![\d,])(19[5-7]\d)(?![\d,])')
def years(s): return [int(y) for y in YR.findall(s)]
MON=r'(Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)[a-z]*\.?'
def inspan(x):
    for s in (x['dt'],x['m']):
        y=years(s)
        if y:
            if any(1960<=v<=1969 for v in y): return True
            if 1970 in y and re.search(r'Nov[a-z.]* [^;]{0,12}1970|Jan[a-z.]* [^;]{0,8}1970|1970-(01|11)',s): return True
            if any(v in (1972,1976) for v in y): return None
            return False
    return None
stat=collections.Counter();keep=[];resolved=[]
for x in r:
    prose=x['g'] is None
    full=x['m'] if prose else x['g']
    g=final(full)
    if RES.search(g): stat['resolved']+=1; resolved.append(x); continue
    if SPAN.search(g): stat['span']+=1; continue
    if VALID.search(g): stat['valid']+=1; continue
    if inspan(x) is False: stat['span-date']+=1; continue
    hits=[(k,rule) for k,rx,rule in KINDS if re.search(rx,g)]
    if not hits:
        stat['noground-prose' if prose else 'noground']+=1; x['g2']=g; 
        continue
    k,rule=hits[0]
    if k=='lead' or k=='notdone':
        pass
    # a date to be had?
    d=x['dt']+' '+x['m']
    hasdate=bool(years(d)) or bool(re.search(MON+r' \d|\b'+MON+r'\b|spring|summer|autumn|fall\b|winter',x['dt']))
    if not hasdate and re.search(r'(?i)^(n\.?d\.?|—|-|undated|\?)?$',x['dt'].strip()): stat['nodate-nodate']+=1; continue
    if prose and not hasdate: stat['prose-nodate']+=1; continue
    x.update(kind=k,rule=rule,gr=g); keep.append(x); stat['keep-'+k+('-prose' if prose else '')]+=1
json.dump(keep,open(S+'/keep.json','w'),ensure_ascii=False)
json.dump(resolved,open(S+'/resolved.json','w'),ensure_ascii=False)
if __name__=='__main__':
    for k,v in sorted(stat.items()): print(k,v)
    print(len(keep))
    for p in ('noground','noground-prose'):
        s=[x for x in r if x.get('g2') is not None and (x['g'] is None)==(p=='noground-prose')]
        c=collections.Counter(re.sub(r'\d+','#',x['g2'].lower())[:80] for x in s)
        print('##',p,c.most_common(5) if p=='noground-prose' else c.most_common(60))
        for x in random.sample(s,min(8,len(s))): print('  *',x['f'][18:40],x['g2'][:200])
