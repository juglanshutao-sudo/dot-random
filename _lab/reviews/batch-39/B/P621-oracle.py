import json,random,subprocess
from collections import Counter
def ref(a,k):
 slots=[0]*100;D=0;peak=0
 for x in a:
  if slots[x]>0:slots[x]+=1
  elif sum(c>0 for c in slots)<k:slots[x]=1
  else:slots=[max(0,c-1)for c in slots];D+=1
  peak=max(peak,sum(c>0 for c in slots))
 return {i:v for i,v in enumerate(slots)if v},D,peak
def check(q):
 a,k=q['a'],q['k'];c,D,peak=ref(a,k);f=Counter(a);v=dict(q['verified']);ex=dict(q['exact'])
 assert dict(q['counters'])==c and q['rounds']==D and q['peak']==peak and q['decrements']==k*D
 assert ex==f and v=={i:f[i]for i in c}
 assert sum(c.values())+(k+1)*D==len(a)
 assert all(0<=f[i]-c.get(i,0)<=D for i in f)
 assert q['err']==max(f[i]-c.get(i,0)for i in f) and q['heavy']==sorted(i for i,v in f.items()if v*(k+1)>len(a))
 assert set(q['miss'])==set(f)-set(c)
if __name__=='__main__':
 r=json.load(open('evidence/experiment.json'))
 for q in r:check(q)
 rng=random.Random(621);cases=[([rng.randrange(100)for _ in range(rng.randint(1,300))],rng.randint(1,12))for _ in range(60)]+[([0]*300,1),(list(range(100))*3,12),([0,1,0,1],1)]
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(([a,k])=>{let z=m.solve(a,k);return{a,k,...z,counters:[...z.counters],verified:[...z.verified],exact:[...z.exact]}})))"
 extra=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for q in extra:check(q)
 print('PASS',len(r),'archive +',len(extra),'fresh streams; independent dense counter model, cancellation mass, error bound and exact heavy-hitter completeness')
