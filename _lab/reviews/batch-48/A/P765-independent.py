import sys,hashlib,json,subprocess,random,bisect
from pathlib import Path
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def opsgen(seed,n,mode):
 def rnd():
  nonlocal seed
  seed=(1664525*seed+1013904223)&0xffffffff;return seed>>8
 s=0;a=[]
 for i in range(n):
  if mode=='bulk' or s==0 or rnd()%100<60:a.append(dict(op='in',key=rnd()%(5 if mode=='repeat' else 1000)));s+=1
  else:a.append(dict(op='out'));s-=1
 return a+[dict(op='out')]*s
def oracle(ops,d):
 H={};n=0;rows=[];count=ins=ext=0;out=[];sorted_truth=[]
 for o in ops:
  key=o.get('key');v=None;cmp=0
  if o['op']=='in':
   bisect.insort(sorted_truth,key);i=n;n+=1
   # hole bubbles, assigning the inserted key just once
   while i:
    parent=(i-1)//d;cmp+=1
    if key>=H[parent]:break
    H[i]=H[parent];i=parent
   H[i]=key;ins+=cmp
  else:
   assert n and H[0]==sorted_truth[0]
   v=H[0];assert v==sorted_truth.pop(0);out.append(v);n-=1;last=H.pop(n)
   if n:
    i=0
    while True:
     children=list(range(i*d+1,min(i*d+d+1,n)))
     if not children:break
     # min children selection implicitly incurs k-1 comparisons, then compare last to min
     c=min(children,key=lambda q:H[q]);cmp+=len(children)
     if H[c]>=last:break
     H[i]=H[c];i=c
    H[i]=last
   ext+=cmp
  count+=cmp;rows.append(dict(key=key,op=o['op'],value=v,cmp=cmp,total=count,size=n))
  assert len(H)==n
  assert all(H[(j-1)//d]<=H[j] for j in range(1,n))
 return dict(rows=rows,out=out,ins=ins,ext=ext,total=count)
rng=random.Random(765);cases=[]
for seed in [0,1,12345,2**32-1]:
 for n in [1,2,3,16,99,400]:
  for mode in ['bulk','mixed','repeat']:cases.append((seed,n,mode))
for i in range(65):cases.append((rng.randrange(2**32),rng.randrange(1,401),rng.choice(['bulk','mixed','repeat'])))
js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(v=>{let a=m.generate(...v);return [a,m.heapRun(a,2),m.heapRun(a,4)]})))"
steps=0
for i in range(0,len(cases),10):
 cs=cases[i:i+10];out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(cs)]))
 for (seed,n,mode),(a,b,c) in zip(cs,out):
  ops=opsgen(seed,n,mode);assert a==ops
  assert b==oracle(ops,2) and c==oracle(ops,4);steps+=len(ops)
print(len(cases)*2,'fresh heap runs,',steps*2,'exact per-step comparisons and sorted multiset truth')
logs=[json.loads(s) for s in (p/'evidence/experiment.log').read_text().splitlines() if s.startswith('{')]
for e in logs:
 sums=[dict(ins=0,ext=0,total=0) for _ in range(2)];wins=[0,0,0];count=0
 for j in range(1,41):
  ops=opsgen((j*2654435761)&0xffffffff,e['n'],e['mode']);count+=len(ops)
  runs=[oracle(ops,d) for d in [2,4]]
  for s,r in zip(sums,runs):
   for k in s:s[k]+=r[k]
  a,b=[r['total'] for r in runs];wins[0 if a<b else 1 if b<a else 2]+=1
 assert sums==[e['binary'],e['fourary']] and wins==e['fewerComparisonsBinaryFourTie'] and count==e['operations']
assert len(logs)==9
print('all 360 archived workloads independently rerun with exact aggregate comparator totals and winner distribution')
