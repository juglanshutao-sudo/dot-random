import json,random,subprocess,bisect,math
from pathlib import Path
rows=json.loads(Path('evidence/experiment.json').read_text());assert len(rows)==160
def validate(a,x,r,inter):
 pos=bisect.bisect_left(a,x);found=pos<len(a)and a[pos]==x
 assert (r['index']>=0)==found and (not found or a[r['index']]==x)
 l,h=0,len(a)-1;T=[];fallback=False;limit=2*math.ceil(math.log2(max(2,len(a))));count=0;result=-1
 def read(i,kind):
  T.append(dict(i=i,value=a[i],kind=kind,l=l,h=h));return a[i]
 while l<=h:
  if inter and not fallback and count>=limit:fallback=True
  if inter and not fallback:
   count+=1;lo=read(l,'left')
   if l==h:result=l if lo==x else -1;break
   hi=read(h,'right')
   if x<lo or x>hi:break
   if lo==hi:result=l;break
   p=max(l,min(h,l+math.floor((x-lo)/(hi-lo)*(h-l))))
  else:p=(l+h)//2
  v=read(p,'estimate'if inter and not fallback else 'binary')
  if v==x:result=p;break
  if v<x:l=p+1
  else:h=p-1
 assert r==dict(index=result,probes=len(T),trace=T,fallback=fallback),(a,x,r,T)
for row in rows:
 assert row['a']==sorted(row['a'])
 for q in row['queries']:
  for k in ['binary','interpolation']:validate(row['a'],q['x'],q[k],k=='interpolation')
rng=random.Random(14);cases=[[[],0],[[0],0],[[0],1],[[3]*100,3],[[3]*100,2],[[0,1,2,10**9],2]]
for i in range(100):
 a=sorted(rng.randrange(-100,101)for _ in range(rng.randrange(1,150)));cases.append([a,rng.randrange(-120,121)])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([a,x])=>[M.binary(a,x),M.interpolation(a,x)])))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for (a,x),r in zip(cases,o):
 for k,b in zip([False,True],r):validate(a,x,b,k)
print(len(rows),'raw arrays x 6 queries x2, plus',len(cases),'edge/random queries, independent Python bisect membership and exact trace/fallback/probes')
