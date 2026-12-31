import json,re
import os
S=os.environ['WORK'];res=json.load(open(S+'/scored.json'))
PR=r"Kennedys?\b|Jacqueline|Jackie\b|\bBobby|\bEthel\b|Johnson|Lady Bird|Luci\b|Lynda|Nixons?\b|Pat Nixon|Humphrey|Goldwater|Rockefeller|\bHappy\b|\bKing\b|Coretta|McCarthy|Wallace|Lurleen|Eisenhower|McNamara|Rusk\b|Daley|Fulbright|Mao\b|Jiang Qing|Khrushchev|de Gaulle|Ho Chi|Hồ\b|Diem|Diệm|Nhu\b|Castro|Zhou|Liu Shaoqi|Lin Biao|Brezhnev|Macmillan|Adenauer"
TOP=r"drink|drunk|alcohol|liquor|whisk|bourbon|scotch|sober|health|ill\b|illness|hospital|surgery|operation on|heart attack|stroke|cancer|hepatitis|pneumonia|doctor|physician|pill|insomnia|exhaust|depress|breakdown|his back\b|wife|husband|marri|divorc|daughter|\bson\b|sons\b|children|child\b|family|father|mother|brother|sister|birth|born|wedding|engag(ed|ement) to|affair|mistress|girlfriend|courtship|pregnan|miscarr|died|death of|funeral|amphetamine|injection|cold\b|flu\b|fever|weight|diet|smok"
for i,x in enumerate(res):
    x['i']=i
    t=x['m']
    x['firstc']=bool(re.search(TOP,t,re.I) and re.search(PR,t+' '+x['f'].replace('-',' '),re.I if False else 0)) or bool(re.search(r'drink|drunk|alcohol',t,re.I)) or (x['kind']=='private' and bool(re.search(PR,t)))
json.dump(res,open(S+'/scored.json','w'),ensure_ascii=False)
c=[x for x in res if x['firstc'] and x['score']<0.8]
print(len(c))
for x in c: print(x['i'],x['f'].split('/')[-1][:12],x['dt'][:14],'|',x['m'][:105],'|',x['gr'][:45],'|',(x['hit'] or '')[4:] if x['score']>.45 else '')
