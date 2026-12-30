import sys,json,random,heapq,subprocess
from pathlib import Path
p=Path(sys.argv[1]);arc=json.loads((p/'evidence/experiment.json').read_text());assert len(arc)==120
def generate(seed,n,k):
 def rand():
  nonlocal seed;seed=(1664525*seed+1013904223)%2**32;return seed/2**32
 ops=[];size=0
 for i in range(n):
  if not size or (i%40<30 if k=='burst' else rand()<.55):
   ops.append(dict(op='push',p=int(rand()*(5 if k=='ties' else 1000))));size+=1
  else:ops.append(dict(op='pop'));size-=1
 return ops+[dict(op='pop')]*size
def oracle(ops):
 q=[];id=0;out=[];trace=[]
 for x in ops:
  removed=None
  if x['op']=='push':heapq.heappush(q,(x['p'],id));id+=1
  elif q:
   a,b=heapq.heappop(q);removed=dict(id=b,p=a);out.append(removed)
  peek=dict(id=q[0][1],p=q[0][0]) if q else None
  trace.append((removed,peek,len(q)))
 return out,trace
# Separate instrumented reference, with array operations counted using positional shifts and explicit comparison count.
def instrumented(ops,mode):
 a=[];c=0;w=0;ident=0;stats=[]
 for x in ops:
  if x['op']=='push':
   v=(x['p'],ident);ident+=1
   if mode=='array':
    l,r=0,len(a)
    while l<r:
     m=(l+r)//2;c+=1
     if a[m]>v:l=m+1
     else:r=m
    w+=len(a)-l+1;a.insert(l,v)
   else:
    a.append(v);w+=1;i=len(a)-1
    while i:
     j=(i-1)//2;c+=1
     if a[j]<=a[i]:break
     a[i],a[j]=a[j],a[i];w+=2;i=j
  elif a:
   if mode=='array':a.pop()
   else:
    tail=a.pop()
    if a:
     a[0]=tail;w+=1;i=0
     while 2*i+1<len(a):
      j=2*i+1
      if j+1<len(a):
       c+=1
       if a[j+1]<a[j]:j+=1
      c+=1
      if a[i]<=a[j]:break
      a[i],a[j]=a[j],a[i];w+=2;i=j
  stats.append((c,w))
 return stats
for row in arc:
 ops=generate(row['seed'],row['n'],row['type']);assert ops==row['ops']
 result,trace=oracle(ops)
 for mode in ['heap','array']:
  a=row[mode];assert a['output']==result;assert (a['compares'],a['moves'])==instrumented(ops,mode)[-1]
for k in ['burst','mixed','ties']:
 rows=[x for x in arc if x['type']==k];print(k,len(rows),[sum(x[m][f] for x in rows) for m in ['heap','array'] for f in ['compares','moves']])
r=random.Random(38)
cases=[[],[dict(op='pop')],[dict(op='push',p=0)]*3000+[dict(op='pop')]*3000,[dict(op='push',p=-1000000),dict(op='push',p=1000000),dict(op='pop')]]
for _ in range(100):cases.append([dict(op='push',p=r.randint(-5,5)) if r.random()<.6 else dict(op='pop') for i in range(r.randrange(1,300))])
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>['heap','array'].map(k=>m.run(x,k)))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
for ops,outm in zip(cases,out):
 result,trace=oracle(ops)
 for mode,a in zip(['heap','array'],outm):
  assert a['output']==result
  for t,stats,ref in zip(a['trace'],instrumented(ops,mode),trace):
   assert (t['compares'],t['moves'])==stats and (t['removed'],t['peek'],t['size'])==ref
print('120 archived +',len(cases),'extra operation sequences; independent heapq stable tie oracle, instrumented comparisons and writes, per-step invariants')
