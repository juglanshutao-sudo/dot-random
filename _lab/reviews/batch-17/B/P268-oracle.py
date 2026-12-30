import random,json,subprocess
from decimal import Decimal
rng=random.Random(268)
base=['en','en-US','en-GB','zh','zh-Hans','zh-Hans-CN','zh-Hant','de','de-DE','fr','fr-CA','es','ja','*']
off=['en','en-US','en-GB','zh-Hans','zh-Hans-CN','zh-Hant-TW','de-DE','fr-CA','es-ES','ja-JP','ru','ko','zh']
cases=[]
for _ in range(150):
 rs=rng.sample(base,rng.randrange(0,len(base)+1));qs=[rng.randrange(0,1001) for r in rs];offers=rng.sample(off,rng.randrange(1,len(off)+1))
 header=', '.join(f'{r};q={q/1000:.3f}' for r,q in zip(rs,qs));cases.append([header,','.join(offers),rs,qs,offers])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.preview(x[0],x[1]))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for (_,__,rs,qs,offers),r in zip(cases,out):
 if not rs:rs=['*'];qs=[1000]
 expected=[]
 for i,offer in enumerate(offers):
  components=offer.lower().split('-')
  valid=[(len(z.split('-')) if z!='*' else 0,j) for j,z in enumerate(rs) if z=='*' or components[:len(z.split('-'))]==z.lower().split('-')]
  if not valid:expected.append(dict(tag=offer,index=i,range=None,q=None,rank=None,status='unmatched'));continue
  _,j=max(valid,key=lambda x:(x[0],-x[1]));expected.append(dict(tag=offer,index=i,range=rs[j].lower(),q=qs[j],rank=j,status='eligible' if qs[j] else 'excluded'))
 assert expected==r['offers']
 assert r['ranked']==sorted([z for z in expected if z['status']=='eligible'],key=lambda z:(-z['q'],z['rank'],z['index']))
print('PASS 150 independent Basic Filtering component-prefix/specificity, q=0/exclusion/tie/implicit wildcard cases')
