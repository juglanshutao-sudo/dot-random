import json,random,subprocess
from pathlib import Path
rows=json.loads(Path('evidence/experiment.json').read_text());assert len(rows)==120
def check(row):
 m=row['m'];keys=row['keys'];q=row['queries']
 for mode in ['chain','linear']:
  R=row[mode]
  if mode=='chain':
   slots=[[]for _ in range(m)]
   for k in keys:slots[k%m].append(k)
   assert R['slots']==slots
   for j,k in enumerate(keys):
    prior=[v for v in keys[:j]if v%m==k%m];r=R['insert'][j]
    assert r==dict(k=k,found=False,probes=len(prior),path=list(range(len(prior))),bucket=k%m,status='new')
   for k,r in zip(q,R['lookup']):
    chain=slots[k%m];found=k in chain;n=chain.index(k)+1 if found else len(chain)
    assert r==dict(k=k,found=found,probes=n,path=list(range(n)),bucket=k%m)
  else:
   slots=[None]*m
   for k,r in zip(keys,R['insert']):
    j=min((i for i in range(m)if slots[(k+i)%m]is None),default=m)
    assert j<m;path=[(k+i)%m for i in range(j+1)];b=path[-1];slots[b]=k
    assert r==dict(k=k,found=False,probes=j+1,path=path,bucket=b,status='new')
   assert slots==R['slots']
   for k,r in zip(q,R['lookup']):
    p=[(k+i)%m for i in range(m)]
    stop=next((i for i,x in enumerate(p)if slots[x]in (k,None)),m)
    b=p[stop]if stop<m else None;path=p[:stop+1];found=b is not None and slots[b]==k
    assert r==dict(k=k,found=found,probes=len(path),path=path,bucket=b)
  assert R['insertProbes']==sum(r['probes']for r in R['insert']) and R['hitProbes']==sum(r['probes']for r in R['lookup']if r['found'])and R['missProbes']==sum(r['probes']for r in R['lookup']if not r['found'])
for r in rows:check(r)
rng=random.Random(29);cases=[]
for i in range(100):
 m=rng.randrange(1,10);ops=[['insert'if rng.random()<.6 else 'find',rng.randrange(-25,26)]for _ in range(80)]
 cases.append([m,ops])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([m,ops])=>['chain','linear'].map(mode=>{let t=new M.Table(m,mode);return ops.map(([op,k])=>({r:t[op](k),size:t.size,slots:JSON.parse(JSON.stringify(t.slots))}))}))))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for (m,ops),rr in zip(cases,o):
 for mode,R in zip(['chain','linear'],rr):
  S=set();slots=[[]for _ in range(m)]if mode=='chain'else [None]*m
  for (op,k),z in zip(ops,R):
   found=k in S
   if mode=='chain':
    l=slots[k%m];i=l.index(k)+1 if found else len(l);b=k%m;path=list(range(i))
   else:
    p=[(k+i)%m for i in range(m)];j=next((i for i,b in enumerate(p)if slots[b]in (k,None)),m);b=p[j]if j<m else None;path=p[:j+1]
   r=dict(found=found,bucket=b,path=path,probes=len(path))
   if op=='insert':
    r['status']='duplicate'if found else 'full'if b is None else 'new'
    if r['status']=='new':
     S.add(k)
     if mode=='chain':slots[b].append(k)
     else:slots[b]=k
   assert z==dict(r=r,size=len(S),slots=slots)
print(len(rows),'raw workloads full probe paths and slots; 100 random operation streams x2, negatives, duplicates, full table, misses all match')
