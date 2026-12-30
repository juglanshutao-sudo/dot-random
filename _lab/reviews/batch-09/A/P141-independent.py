import sys,json,subprocess,random
from pathlib import Path
from collections import defaultdict
p=Path(sys.argv[1]);arc=json.loads((p/'evidence/experiment.json').read_text());assert len(arc)==120
def generate(m,n,s,k):
 def r():
  nonlocal s;s=(1664525*s+1013904223)%2**32;return s*m//2**32
 base=r()
 def keys(i):return i*m+(base if k=='collision' else r())
 a=[keys(i) for i in range(n)];return a,a+[keys(i) for i in range(n,2*n)]
class Ref:
 def __init__(self,m,mode):self.m=m;self.mode=mode;self.b=defaultdict(list);self.locations={};self.slots={};self.free=set(range(m))
 def find(self,k):
  m=self.m;h=k%m
  if self.mode=='chain':
   chain=self.b[h]
   if k in self.locations:n=self.locations[k]+1;found=True
   else:n=len(chain);found=False
   return dict(found=found,probes=n,path=list(range(n)),bucket=h)
  if k in self.locations:j=self.locations[k];found=True;n=(j-h)%m+1
  elif self.free:
   j=min(self.free,key=lambda i:(i-h)%m);found=False;n=(j-h)%m+1
  else:j=None;found=False;n=m
  return dict(found=found,probes=n,path=[(h+i)%m for i in range(n)],bucket=j)
 def insert(self,k):
  r=self.find(k);j=r['bucket']
  if r['found']:status='duplicate'
  elif j is None:status='full'
  else:
   status='new'
   if self.mode=='chain':self.locations[k]=len(self.b[j]);self.b[j].append(k)
   else:self.locations[k]=j;self.slots[j]=k;self.free.remove(j)
  return dict(**r,status=status)
 def state(self):
  return [self.b[j] if self.mode=='chain' else self.slots.get(j) for j in range(self.m)]
def check(row):
 m=row['m'];keys,qs=generate(m,row['n'],row['seed'],row['type']);assert row['keys']==keys and row['queries']==qs
 for mode in ['linear','chain']:
  t=Ref(m,mode);ins=[dict(k=k,**t.insert(k)) for k in keys];lookup=[dict(k=k,**t.find(k)) for k in qs];d=row[mode]
  assert d['insert']==ins and d['lookup']==lookup and d['slots']==t.state()
  assert d['insertProbes']==sum(x['probes'] for x in ins) and d['hitProbes']==sum(x['probes'] for x in lookup if x['found']) and d['missProbes']==sum(x['probes'] for x in lookup if not x['found'])
for row in arc:check(row)
for k in ['spread','collision']:
 for n in [8,24,32]:
  rows=[x for x in arc if x['type']==k and x['n']==n]
  print(k,n,[[sum(x[m][z] for x in rows) for z in ['insertProbes','hitProbes','missProbes']] for m in ['linear','chain']])
r=random.Random(8);cases=[]
for m in [1,2,7,128]:
 for mode in ['chain','linear']:
  ops=[['insert',k] for k in [-2**53+1,0,2**53-1,0,-m,m]]+[[r.choice(['insert','find']),r.randrange(-200,201)] for i in range(300)]
  cases.append([m,mode,ops])
js="const {Table}=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(([m,mode,ops])=>{let t=new Table(m,mode),out=ops.map(([op,k])=>t[op](k));return {out,slots:t.slots,size:t.size}})))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
for (m,mode,ops),d in zip(cases,out):
 t=Ref(m,mode);expected=[getattr(t,op)(k) for op,k in ops];assert expected==d['out'] and t.state()==d['slots'] and len(t.locations)==d['size']
print('120 archived workloads, 8 extra mixed duplicate/full/wrap/negative/safe-int cases, all traces, slots, probes exact')
