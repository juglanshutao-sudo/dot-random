import sys,json,subprocess,math,bisect,random
from pathlib import Path
p=Path(sys.argv[1]);arc=json.loads((p/'evidence/experiment.json').read_text());assert len(arc)==160
def generate(n,s,k):
 out=[]
 for i in range(n):
  if k=='uniform':s=(1664525*s+1013904223)%2**32;v=i*10+s*4//2**32
  elif k=='skew':v=math.floor((i/n)**3*100000000)
  elif k=='duplicates':v=i//10
  else:v=1000000000 if i==n-1 else i
  out.append(v)
 return out
def trace_ref(a,x,mode):
 l=0;r=len(a)-1;trace=[];i=0;fallback=False;limit=2*math.ceil(math.log2(max(2,len(a))))
 def read(i,k):
  trace.append(dict(i=i,value=a[i],kind=k,l=l,h=r));return a[i]
 while l<=r:
  if mode=='interpolation' and not fallback:
   if i==limit:fallback=True;continue
   i+=1;first=read(l,'left')
   if l==r:return dict(index=l if first==x else -1,probes=len(trace),trace=trace,fallback=fallback)
   last=read(r,'right')
   if x<first or x>last:break
   if first==last:return dict(index=l,probes=len(trace),trace=trace,fallback=fallback)
   # JS double estimate plus floor; separate interval-update and trace verifier.
   pos=l+math.floor((x-first)/(last-first)*(r-l));pos=min(r,max(l,pos));kind='estimate'
  else:pos=(l+r)//2;kind='binary'
  v=read(pos,kind)
  if v==x:return dict(index=pos,probes=len(trace),trace=trace,fallback=fallback)
  if v<x:l=pos+1
  else:r=pos-1
 return dict(index=-1,probes=len(trace),trace=trace,fallback=fallback)
def check(a,x,mode,d):
 idx=bisect.bisect_left(a,x);found=idx<len(a) and a[idx]==x
 assert (d['index']>=0)==found and (not found or a[d['index']]==x)
 assert d==trace_ref(a,x,mode)
for r in arc:
 a=generate(r['n'],r['seed'],r['type']);assert a==r['a']
 for z in r['queries']:
  for mode in ['binary','interpolation']:check(a,z['x'],mode,z[mode])
for k in ['uniform','skew','duplicates','extreme']:
 a=[q for r in arc if r['type']==k for q in r['queries']]
 print(k,len(a),sum(q['binary']['probes'] for q in a),sum(q['interpolation']['probes'] for q in a),sum(q['interpolation']['fallback'] for q in a))
r=random.Random(193);cases=[([],0),([0],0),([0],1),([0]*10000,0),([0]*10000,1),([-10**9,10**9],0),(list(range(9999))+[10**9],5000),([-10**9]+list(range(9999)),5000)]
for _ in range(120):cases.append((sorted(r.randint(-10,10) for _ in range(r.randrange(500))),r.randrange(-12,13)))
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(([a,x])=>[m.binary(a,x),m.interpolation(a,x)])))"
res=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
for (a,x),d in zip(cases,res):
 for k,v in zip(['binary','interpolation'],d):check(a,x,k,v)
print('960 archived queries +128 edge cases, independent bisect presence + interval simulation exact every probe/path; negative, duplicate, empty, max, fallback')
