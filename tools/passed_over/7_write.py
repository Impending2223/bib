import json,re,glob,collections,csv
import os
S=os.environ['WORK']
exec(open('tools/passed_over/5_calendar.py').read().split("res=[]")[0])
res=json.load(open(S+'/scored.json'));resolved=json.load(open(S+'/resolved.json'))
exec(open('tools/passed_over/4_cards.py').read().split("F={f:")[0].split("keep=json.load")[0])
exec("cards={}\n"+open('tools/passed_over/4_cards.py').read().split("cards={}\n")[1].split("F={f:")[0])
def card_for(f,m):
    if f in ('notes/leads.md',):
        ids=[i for i in re.findall(r'\bw\.[a-z0-9-]+',m) if i in cards]
        return ids[0] if ids else ''
    stem=f.split('/')[-1][:-3]
    if stem.startswith('w.') and stem in cards: return stem
    if stem.startswith('cq-weekly'): return 'w.cq-weekly-report'
    return card_of(f)
FIRST={
    ('notes/book-checks/bernstein-guns-or-butter.md', 535),
    ('notes/book-checks/branch-at-canaans-edge.md', 45),
    ('notes/book-checks/branch-parting-the-waters.md', 128),
    ('notes/book-checks/branch-parting-the-waters.md', 152),
    ('notes/book-checks/branch-parting-the-waters.md', 217),
    ('notes/book-checks/branch-parting-the-waters.md', 236),
    ('notes/book-checks/califano-triumph-and-tragedy-of.md', 111),
    ('notes/book-checks/goldberg-barry-goldwater.md', 126),
    ('notes/book-checks/nixon-rn.md', 144),
    ('notes/book-checks/nixon-six-crises.md', 100),
    ('notes/book-checks/novak-agony-of-the-g.md', 217),
    ('notes/book-checks/obrien-no-final-victories.md', 23),
    ('notes/book-checks/peirce-mountain-states-of-america.md', 103),
    ('notes/book-checks/salinger-with-kennedy.md', 24),
    ('notes/book-checks/schlesinger-journals.md', 148),
    ('notes/book-checks/smith-on-his-own-terms.md', 116),
    ('notes/book-checks/smith-on-his-own-terms.md', 131),
    ('notes/book-checks/smith-on-his-own-terms.md', 255),
    ('notes/book-checks/smith-on-his-own-terms.md', 438),
    ('notes/book-checks/sorensen-counselor.md', 75),
    ('notes/book-checks/sorensen-kennedy.md', 138),
    ('notes/book-checks/taking-charge.md', 60),
    ('notes/book-checks/taking-charge.md', 62),
    ('notes/book-checks/taking-charge.md', 63),
    ('notes/book-checks/taking-charge.md', 77),
    ('notes/book-checks/taking-charge.md', 95),
    ('notes/book-checks/taking-charge.md', 102),
    ('notes/book-checks/taking-charge.md', 110),
    ('notes/book-checks/taylor-swords-and-plowshares.md', 64),
    ('notes/book-checks/thomas-robert-kennedy.md', 157),
    ('notes/book-checks/thomas-robert-kennedy.md', 163),
    ('notes/book-checks/thomas-robert-kennedy.md', 309),
    ('notes/book-checks/thomas-robert-kennedy.md', 327),
    ('notes/book-checks/thomas-robert-kennedy.md', 337),
    ('notes/book-checks/thomas-robert-kennedy.md', 338),
    ('notes/book-checks/thomas-robert-kennedy.md', 340),
    ('notes/book-checks/thomas-robert-kennedy.md', 343),
    ('notes/book-checks/thomas-robert-kennedy.md', 344),
    ('notes/book-checks/thomas-robert-kennedy.md', 377),
    ('notes/book-checks/thomas-robert-kennedy.md', 577),
    ('notes/book-checks/thomas-robert-kennedy.md', 588),
    ('notes/book-checks/thomas-robert-kennedy.md', 589),
    ('notes/book-checks/w.schlesinger-robert-kennedy-and-his.md', 480),
    ('notes/book-checks/w.schlesinger-robert-kennedy-and-his.md', 537),
    ('notes/book-checks/white-making-of-the-president-1965.md', 110),
    ('notes/book-checks/young-two-suns.md', 74),
}
NOTE={
    ('notes/book-checks/salinger-with-kennedy.md', 24): "John Jr.'s birth and Joseph Kennedy's stroke are in (cal.1960-11-25.white-house, cal.1961-12-19.transition-and-staff); what is left is Patrick Kennedy's death",
    ('notes/book-checks/branch-parting-the-waters.md', 217): "cal.1963-08-13.king tells Hoover's summary of the tap",
    ('notes/book-checks/smith-on-his-own-terms.md', 438): 'cal.1967-12-19.press-and-broadcasting tells the talk at one dinner',
}
HANDIN={
    ('notes/book-checks/branch-at-canaans-edge.md', 64): 'cal.1968-04-04.king-memphis-11',
    ('notes/book-checks/humphrey-education-of-a-public-1976.md', 95): 'cal.1964-06-17.civil-rights-bill-4',
    ('notes/book-checks/mann-walls-of-jericho.md', 157): 'cal.1964-06-17.civil-rights-bill-4',
    ('notes/book-checks/solberg-hubert-humphrey.md', 118): 'cal.1964-06-17.civil-rights-bill-4',
    ('notes/book-checks/mcnamara-in-retrospect.md', 218): 'cal.1967-07.defense-2',
    ('notes/book-checks/kallina-kennedy-v-nixon.md', 169): 'cal.1960-11-04.elections-1960-nixon-3',
    ('notes/book-checks/novak-agony-of-the-g.md', 218): 'cal.1964-05.elections-1964-primaries-10',
    ('notes/book-checks/smith-on-his-own-terms.md', 452): 'cal.1968-06-16.governors',
    ('notes/book-checks/smith-on-his-own-terms.md', 440): 'cal.1967-06.elections-1968-6',
    ('notes/book-checks/smith-on-his-own-terms.md', 216): 'cal.1961-05.elections-1964',
    ('notes/book-checks/smith-on-his-own-terms.md', 201): 'cal.1960-07-26.elections-1960-rockefeller-2',
    ('notes/book-checks/smith-on-his-own-terms.md', 233): 'cal.1962-02-01.elections-1964',
    ('notes/book-checks/taking-charge.md', 84): 'cal.1964-03-07.press-and-broadcasting',
    ('notes/book-checks/taking-charge.md', 91): 'cal.1964-03-23.labor',
    ('notes/book-checks/taking-charge.md', 99): 'cal.1964-04-22.railroads-3',
    ('notes/book-checks/nixon-rn.md', 98): 'cal.1961-09-25.elections-1962',
    ('notes/book-checks/solberg-hubert-humphrey.md', 371): 'cal.1965-08-28.vietnam-support',
    ('notes/book-checks/humphrey-education-of-a-public-1976.md', 115): 'cal.1966-05-27.transition-and-staff',
    ('notes/book-checks/smith-on-his-own-terms.md', 224): 'cal.1961-11-19.elections-1964',
    ('notes/book-checks/branch-parting-the-waters.md', 119): 'cal.1961-11-19.elections-1964',
}
META=re.compile(r'(?i)^\W*(how the list|re-ruled|read (page|whole|not)|pages read|made (by|from)|nothing (on|is|else)|none\b|\*\*leads|leads\.\*\*|\*\*new entries|where (batch|the run)|the list was|grounds?[ :]|the "already|batch \d|\*\*batch|rulings?:|patch |attachments read|page \| date)')
def rule(x):
    k=x['kind'];g=x['gr']
    if k=='lead' and re.search(r'(?i)no (day|date|month)|the (day|date)s?\b|month|year',g): return 'C6 [286c]'
    return x['rule']
def cell(s): return re.sub(r'\s+',' ',s or '').strip()
resd=collections.defaultdict(list)
for x in resolved:
    p=re.match(r'\D{0,6}(\d{1,4})',x.get('pg') or '')
    if p: resd[(x['f'],p[1])].append(toks(clean(x['m'])))
_cf=card_for
def card_for(f,m):
    if not f.startswith('notes/book-checks/') or re.search(r'/(leads|event-|cwihp|b29-|audit-)',f):
        ids=[i for i in re.findall(r'\bw\.[a-z0-9-]+',m) if i in cards]
        return ids[0] if ids else ''
    return _cf(f,m)
stat=collections.Counter();out=[];dropped=[];seen=set()
for x in res:
    i=x['i'];m=x['m'];pg=x['pg'];dt=x['dt'];g=x['gr']
    if x['g'] is None:
        if META.search(m): stat['meta']+=1; continue
        p=[c.strip() for c in re.split(r'\|',m)]
        if len(p)>=4: pg,dt,m=p[0],p[1],p[2];g=p[-1]
        elif len(p)==1:
            a=re.search(r'\bpp?\.\s?([\d–-]+)|\((\d{1,4}(?:[–-]\d+)?)\)',m); pg=(a[1] or a[2]) if a else ''
    ys=[int(v) for v in re.findall(r'(?<![\d,$])(19[5-7]\d)(?![\d,])',dt+' '+m)]
    ysd=[int(v) for v in re.findall(r'(?<![\d,$])(19[5-7]\d)(?![\d,])',dt)] or ys
    if ysd and all(v>=1971 or v<1960 for v in ysd) and not re.search(r'(?i)primar|nominat|election|convention',m): stat['span']+=1; continue
    if META.search(m): stat['meta']+=1; continue
    at=(x['f'],x['i_line']); first=at in FIRST
    if re.match(r'notes/(proposals|threads)/',x['f']) or re.match(r'^\d+ \|',m) or len(cell(m))<8: stat['junk']+=1; continue
    if at in HANDIN: stat['incal-hand']+=1; dropped.append((i,x['f'],m,HANDIN[at])); continue
    if not first:
        if x['score']>=.65 or x['pg_s']>=.45:
            stat['incal']+=1; dropped.append((i,x['f'],m,x['hit'] if x['score']>=.65 else x['pg_hit'])); continue
        a=re.match(r'\D{0,6}(\d{1,4})',pg or '')
        if a:
            q=toks(clean(m))
            if q and any(len(q&t)/len(q)>=.6 for t in resd.get((x['f'],a[1]),[])): stat['later-note']+=1; continue
    card=card_for(x['f'],m)
    key=(card,re.sub(r'\W','',pg),frozenset(toks(clean(m))))
    if key in seen: stat['dup']+=1; continue
    seen.add(key)
    near=NOTE.get(at) or (x['hit'] if x['score']>=.45 and x['hit'] else '')
    out.append([card,cell(pg),cell(dt),cell(m),cell(g),rule(x),'first' if first else '',x['f']+':'+str(x['i_line']) if 'i_line' in x else x['f'],near or ''])
# rows where one note ruled part entered and part passed over, and the one row the hand-off names that sits outside the tables
B='notes/book-checks/'
def add(card,pg,dt,m,g,first,f,near='',r='C5 [f2e4]'):
    out.append([card,pg,dt,m,g,r,'first' if first else '',B+f+'.md',near])
add('w.bernstein-guns-or-butter','5','1959–60',"Johnson's ambivalence; Reedy on his drinking; Rowe and Corcoran split away",'a lead (the days)',1,'bernstein-guns-or-butter',r='C6 [286c]')
add('w.branch-at-canaans-edge','435','1966','Johnson gives up alcohol after Jan. 31','the alcohol passed over: a personal matter with no bearing on public business',1,'branch-at-canaans-edge')
add('w.thomas-robert-kennedy','179','1962','The skating party, the Kennedys, Bundy and McNamara with their children','passed over, minor: a family and social matter with no bearing on public business',1,'thomas-robert-kennedy','cal.1962-07.robert-kennedy')
add('w.thomas-robert-kennedy','279','1963-11-23','John Jr. not to wear white gloves at the funeral: "Boys don\'t wear gloves"','passed over, minor: a family matter',1,'thomas-robert-kennedy','cal.1963-11-23.robert-kennedy-2')
add('w.bernstein-guns-or-butter','','Dec. 1964',"The naked chase in the Oslo hotel lobby",'family and social matters with no bearing on public business',0,'bernstein-guns-or-butter','cal.1964-12-10.king-3')
add('w.branch-parting-the-waters','','Aug. 1962',"King's devotions in jail",'religious observance, no bearing on public business',0,'branch-parting-the-waters','cal.1962-08.king')
add('w.branch-parting-the-waters','','Aug. 24, 1963','John Lewis in a tanning chair in a Westchester pool, a call from a Southern jail','passed over, trivia',0,'branch-parting-the-waters')
add('w.branch-parting-the-waters','','Sept. 24-27, 1963',"Abernathy's elevator scuffle and Septima Clark's rebuke",'passed over, personal conduct',0,'branch-parting-the-waters','cal.1963-09-24.civil-rights-organizations')
add('w.branch-pillar-of-fire','','Dec. 10, 1964',"Juanita Abernathy taken to the hospital; the toasts, Daddy King's \"to God\"",'social, no bearing on public business',0,'branch-pillar-of-fire','cal.1964-12-10.king-4')
add('w.young-easy-burden','','Nov. 1966','Young faints at the Savannah airport','personal, his health, no bearing on public business',0,'young-easy-burden')
add('w.longley-lbjs-1968','','Jan. 23, 1968','Yastrzemski and DiMaggio at the White House','social, no bearing on public business',0,'longley-lbjs-1968')
out.sort(key=lambda r:(r[6]!='first',r[0] or '~',int(re.search(r'\d+',r[1])[0]) if re.search(r'\d+',r[1]) else 99999))
with open('notes/book-checks/passed-over-for-reader.tsv','w') as fh:
    fh.write('\t'.join(['card','page','date','matter','ground_then','rule','first','note','nearest_entry'])+'\n')
    for r in out: fh.write('\t'.join(c.replace('\t',' ') for c in r)+'\n')
json.dump(dropped,open(S+'/dropped.json','w'),ensure_ascii=False,indent=0)
print(len(out),dict(stat),sum(r[6]=='first' for r in out))
print('cards',len({r[0] for r in out if r[0]}),'nocard',sum(not r[0] for r in out))
print(collections.Counter(r[5] for r in out))
