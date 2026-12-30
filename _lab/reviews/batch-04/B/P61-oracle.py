"""Independent timestamp/queue policy and exhaustive optimal eviction dynamic programming."""
import json,subprocess,random
from pathlib import Path
from functools import lru_cache

def oracle(a,c,policy):
 resident=set();arrival={};last={};miss=0;tr=[]
 for i,p in enumerate(a):
  hit=p in resident;evicted=None
  if not hit:
   miss+=1
   if len(resident)==c:
    if policy=='FIFO':evicted=min(resident,key=lambda x:arrival[x])
    elif policy=='LRU':evicted=min(resident,key=lambda x:last[x])
    else:
     nxt=lambda x:next((j for j in range(i+1,len(a)) if a[j]==x),float('inf'))
     evicted=min(resident,key=lambda x:(-nxt(x),arrival[x]))
    resident.remove(evicted)
   resident.add(p);arrival[p]=i
  last[p]=i
  tr.append((hit,evicted,set(resident)))
 return miss,tr

def optimum(a,c):
 @lru_cache(None)
 def f(i,res):
  if i==len(a):return 0
  p=a[i]
  if p in res:return f(i+1,res)
  if len(res)<c:return 1+f(i+1,tuple(sorted((*res,p))))
  return 1+min(f(i+1,tuple(sorted((*set(res)-{v},p)))) for v in res)
 return f(0,())

def source(kind,length,seed):
 x=seed
 def R():
  nonlocal x;x=(1664525*x+1013904223)%2**32;return x/2**32
 a=[]
 for i in range(length):
  if kind=='uniform':a.append(int(R()*12))
  elif kind=='cycle':a.append((i+seed%12)%12)
  else:a.append(int(R()*4)+4*((i//35)%3) if R()<.85 else int(R()*12))
 return a
raw=json.loads(Path('evidence/experiment.json').read_text());rows=raw if isinstance(raw,list) else raw['rows'];assert len(rows)==144
for r in rows:
 a=source(r['type'],r['length'],r['seed']);c=r['c']
 for p in ['FIFO','LRU','OPT']:assert r[p]==oracle(a,c,p)[0],r
rng=random.Random(1926);tests=[([rng.randrange(5) for _ in range(rng.randrange(12))],rng.randrange(1,5)) for i in range(100)]
rs=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(([a,c])=>Object.fromEntries(['FIFO','LRU','OPT'].map(p=>[p,M.run(a,c,p)])))))"],input=json.dumps(tests).encode()))
for (a,c),r in zip(tests,rs):
 assert r['OPT']['miss']==optimum(a,c),(a,c,r)
 for p in ['FIFO','LRU','OPT']:
  miss,tr=oracle(a,c,p);assert r[p]['miss']==miss and r[p]['hit']+miss==len(a)
  for expected,actual in zip(tr,r[p]['trace']):assert expected==(actual['hit'],actual['evicted'],set(actual['cache']))
print('Independent reference reproduces all',len(rows),'fixed 180-request experimental rows, all policies; 100 short traces and exhaustive OPT eviction oracle verified')
