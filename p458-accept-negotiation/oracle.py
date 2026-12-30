import pathlib,json,decimal
r=json.loads((pathlib.Path(__file__).parent/'evidence/cases.json').read_text())
def parse(s):
 main,*params=s.split(';');t,u=main.split('/');m=dict(x.split('=',1) for x in params);q=int(decimal.Decimal(m.pop('q','1'))*1000)
 if 'charset' in m:m['charset']=m['charset'].lower()
 return t.lower(),u.lower(),m,q
assert len(r['cases'])==54
for x in r['cases']:
 rows=[]
 for offer in x['offers']:
  t,u,p,_=parse(offer);matches=[]
  for i,s in enumerate(x['header'].split(',')):
   rt,ru,rp,q=parse(s)
   if rt in ('*',t) and ru in ('*',u) and all(p.get(k)==v for k,v in rp.items()):matches.append((int(rt!='*')+int(ru!='*'),len(rp),-i,q))
  matches.sort(reverse=True);rows.append(matches[0][-1] if matches else 0)
  a=x['actual']['rows'][len(rows)-1];assert a['matches']==[-m[2] for m in matches] and a['q']==rows[-1]
 assert rows==x['q'];assert x['winner']==x['actual']['winner']==(rows.index(max(rows)) if max(rows)>0 else None)
print('54 saved negotiation cases, 270 candidate q/precedence and winners independently reconstructed PASS')
