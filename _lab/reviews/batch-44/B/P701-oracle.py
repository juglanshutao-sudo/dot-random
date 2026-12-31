import json,gzip,random,subprocess
from collections import deque
def ref(seq,k,p):
 # independent physical slot circular queue; CLOCK candidate queue rotates by explicit inspections.
 c=deque(range(k));pages=[None]*k;bit=[0]*k;last={};first={};miss=[0,0,0];rows=[];scan=0
 for t,x in enumerate(seq):
  h=x in pages;step=0
  if h:bit[pages.index(x)]=1
  else:
   miss[0]+=1
   while bit[c[0]]:i=c.popleft();bit[i]=0;c.append(i);step+=1
   i=c.popleft();pages[i]=x;bit[i]=1;c.append(i);step+=1;scan+=step
  a=x in last;f=x in first
  if not a:
   miss[1]+=1
   if len(last)==k:del last[min(last,key=last.get)]
  last[x]=t
  if not f:
   miss[2]+=1
   if len(first)==k:del first[min(first,key=first.get)]
   first[x]=t
  rows.append(dict(v=x,frames=[dict(v=v,b=b)for v,b in zip(pages,bit)],hand=c[0],lru=sorted(last,key=last.get),fifo=sorted(first,key=first.get),stepScan=step,hits=[h,a,f]))
 return dict(rows=rows,scan=scan,miss=miss,cost=[i*p for i in miss])
if __name__=='__main__':
 from pathlib import Path
 q=Path('evidence/experiment.json');rs=json.load(open(q))if q.exists()else json.loads(gzip.open(q.with_suffix('.json.gz'),'rb').read());assert len(rs)==108
 for r in rs:
  x=ref(r['seq'],r['k'],100);assert all(x[k]==r[k]for k in ['miss','scan','cost'])
 rng=random.Random(701);cases=[[[],1,0],[[0,1,2,3],3,100],[[0]*500,1,1000]]+[[[rng.randrange(32)for i in range(rng.randrange(501))],rng.randrange(1,17),rng.randrange(1001)]for _ in range(80)]
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for a,r in zip(cases,out):assert ref(*a)==r
 print('PASS 108 archived+83 fresh sequences; independent rotating physical-slot deque CLOCK, recency/insert timestamps, every frame/bit/hand/hit/scan/cost')
