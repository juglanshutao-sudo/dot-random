from pathlib import Path
from collections import deque,OrderedDict
from functools import lru_cache
import sys,json,random,subprocess
p=Path(sys.argv[1]).resolve()
def gen(type,len_,seed):
 s=seed
 def rand():
  nonlocal s
  s=(1664525*s+1013904223)&0xffffffff
  return s/2**32
 if type=='cycle':return [(i+seed%12)%12 for i in range(len_)]
 if type=='uniform':return [int(rand()*12) for i in range(len_)]
 if type=='local':
  return [int(rand()*4)+4*((i//35)%3) if rand()<.85 else int(rand()*12) for i in range(len_)]
 raise ValueError(type)
def fifo(seq,c):
 cache=deque();trace=[]
 for i,p in enumerate(seq):
  hit=p in cache;out=None
  if not hit:
   if len(cache)==c:out=cache.popleft()
   cache.append(p)
  trace.append(dict(i=i,page=p,hit=hit,evicted=out,cache=list(cache)))
 return sum(not t['hit'] for t in trace),trace
def lru(seq,c):
 cache=OrderedDict();trace=[]
 for i,p in enumerate(seq):
  hit=p in cache;out=None
  if hit:cache.move_to_end(p)
  else:
   if len(cache)==c:out=cache.popitem(last=False)[0]
   cache[p]=None
  trace.append(dict(i=i,page=p,hit=hit,evicted=out,cache=list(cache)))
 return sum(not t['hit'] for t in trace),trace
def opt(seq,c):
 miss=0;cache=set()
 for i,p in enumerate(seq):
  if p not in cache:
   miss+=1
   if len(cache)==c:
    nextpos=lambda v:seq.index(v,i+1) if v in seq[i+1:] else float('inf')
    cache.remove(max(cache,key=nextpos))
   cache.add(p)
 return miss
def exact_opt(seq,c):
 @lru_cache(None)
 def f(i,s):
  if i>=len(seq):return 0
  p=seq[i];s=set(s)
  if p in s:return f(i+1,tuple(sorted(s)))
  if len(s)<c:return 1+f(i+1,tuple(sorted(s|{p})))
  return 1+min(f(i+1,tuple(sorted(s-{v}|{p}))) for v in s)
 return f(0,())
archive=json.loads((p/'evidence/experiment.json').read_text())
if isinstance(archive,dict):archive=archive['rows']
assert len(archive)==144
for row in archive:
 seq=gen(row['type'],row['length'],row['seed']);c=row['c']
 assert row['FIFO']==fifo(seq,c)[0]
 assert row['LRU']==lru(seq,c)[0]
 assert row['OPT']==opt(seq,c)
 assert row['OPT']<=min(row['FIFO'],row['LRU'])
r=random.Random(934)
classic=[1,2,3,4,1,2,5,1,2,3,4,5]
cases=[(classic,3),(classic,4),([],1),([7]*50,20),([0,999,0,999],1)]
for _ in range(160):
 seq=[r.randrange(0,8) for _ in range(r.randrange(0,18))];cases.append((seq,r.randrange(1,6)))
js="const M=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(([seq,c])=>['FIFO','LRU','OPT'].map(p=>M.run(seq,c,p)))));"
answers=json.loads(subprocess.check_output(['node','-e',js,str(p/'model.js')],input=json.dumps(cases),text=True))
for (seq,c),(a,b,o) in zip(cases,answers):
 assert (a['miss'],a['trace'])==fifo(seq,c)
 assert (b['miss'],b['trace'])==lru(seq,c)
 assert o['miss']==opt(seq,c)==exact_opt(seq,c)
 for i,t in enumerate(o['trace']):
  assert len(t['cache'])<=c and len(set(t['cache']))==len(t['cache'])
  assert t['page']==seq[i] and t['page'] in t['cache']
  prev=set(o['trace'][i-1]['cache']) if i>0 else set()
  assert t['hit']==(t['page'] in prev)
  ev=prev-set(t['cache'])
  assert ev==({t['evicted']} if t['evicted'] is not None else set())
assert fifo(classic,3)[0]==9 and fifo(classic,4)[0]==10
print('Independent deque, OrderedDict, future lookup + exact optimal dynamic search:',len(archive),'archive traces; ',len(cases),'independently selected cases / three policies, exact traces FIFO/LRU and optimal misses; Belady anomaly 9 vs10 verified')
