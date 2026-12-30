import json,gzip,hashlib,math,bisect,sys,subprocess
from pathlib import Path
from collections import Counter
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0]
rows=json.loads(raw)
def check(r):
 x=r['x'];n=len(x);b=r['b'];s=sorted(x)
 # independent sorted order/rank via bisect. A bucket count based on per-sample scaled floor; inclusive final edge.
 c=Counter(min(b-1,int(v*b)) for v in x)
 assert r['counts']==[c[j] for j in range(b)]
 assert r['exactSlots']==n and r['histogramSlots']==b
 for z in r['rows']:
  q=z['q'];exact=s[math.ceil(q*n)-1]; est=(min(b-1,int(exact*b))+.5)/b
  lo,hi=bisect.bisect_left(s,est),bisect.bisect_right(s,est)
  assert exact==z['exact'] and est==z['estimate'] and lo==z['lowerRank'] and hi==z['upperRank']
  assert z['bin']==min(b-1,int(exact*b))
  assert abs(est-exact)==z['abs'] and z['abs']<=.5/b+2e-16
  assert abs(max(0,lo/n-q,q-hi/n)-z['rankError'])<1e-16
def generate(n,t,seed):
 out=[];state=seed
 def rand():
  nonlocal state
  state=(state*1664525+1013904223)%2**32;return state/2**32
 for i in range(n):
  u=rand()
  if t=='uniform':v=u
  elif t=='multi':v=(.15 if rand()<.5 else .85)+(u-.5)*.08
  elif t=='skew':v=u**8
  else:v=max(0,min(1,(i%5)*.25+(u-.5)*.0002))
  out.append(v)
 return out
assert len(rows)==240
for r in rows:
 assert all(abs(a-b)<=2e-16*max(abs(a),abs(b),1e-300) for a,b in zip(r['x'],generate(r['n'],r['type'],r['seed'])))
 check(r)
cases=[([0,0,1,1,.5,.5],b,[.01,.5,.51,1]) for b in [1,2,3,256]]+ [([math.nextafter(j/b,0),j/b,math.nextafter(j/b,1),0,1],b,[.2,.4,.6,.8,1]) for b in [3,7,32,255] for j in range(1,b, max(1,b//8))]
case=[{'x':x,'b':b,'qs':qs} for x,b,qs in cases]
extra=json.loads(subprocess.check_output(['node','-e',"const m=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(z=>({...z,...m.solve(z.x,z.b,z.qs)}))))",json.dumps(case)],cwd=p))
for r in extra:check(r)
print('raw sha verified;',len(rows),'archive rows',sum(len(r['x']) for r in rows),'values',sum(len(r['rows']) for r in rows),'quantiles;',len(extra),'boundary cases; PASS')
