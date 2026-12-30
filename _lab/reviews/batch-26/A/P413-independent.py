import sys,json,gzip,hashlib,subprocess
from pathlib import Path
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest() in (p/'evidence/experiment.sha256').read_text();rows=json.loads(raw)
def build(keys):
 # mutable child dict keyed by integer; no parent pointers. Search path used for bottom-up path rotations.
 T={k:[None,None]for k in keys};root=keys[0]
 for k in keys[1:]:
  t=root
  while 1:
   side=int(k>t)
   if T[t][side] is None:T[t][side]=k;break
   t=T[t][side]
 return root,T
def find(root,T,k):
 p=[];x=root
 while x is not None:
  p.append(x)
  if x==k:break
  x=T[x][int(k>x)]
 return p
def height(root,T):
 if root is None:return 0
 q=[(root,1)];mx=0;seen=set()
 while q:
  x,d=q.pop();assert x not in seen;seen.add(x);mx=max(mx,d)
  q.extend((k,d+1)for k in T[x]if k is not None)
 assert sorted(seen)==sorted(T)
 return mx
def check(inp,result):
 keys,queries=inp['keys'],inp['queries'];root0,B=build(keys);root,T=build(keys);h0=height(root0,B)
 for k,r in zip(queries,result['rows']):
  pb=find(root0,B,k);ps=find(root,T,k);last=ps[-1];n=0
  # rotate using explicit path ancestors, update parent subtree link via path prefix.
  def rotate(x,p,g):
   nonlocal root,n
   side=int(T[p][1]==x);T[p][side]=T[x][1-side];T[x][1-side]=p
   if g is None:root=x
   else:T[g][int(T[g][1]==p)]=x
   n+=1
  while len(ps)>1:
   x,p=ps[-1],ps[-2]
   if len(ps)==2:rotate(x,p,None);ps=[x]
   else:
    g=ps[-3];gg=ps[-4]if len(ps)>=4 else None
    same=(T[g][0]==p)==(T[p][0]==x)
    if same:rotate(p,g,gg);rotate(x,p,gg)
    else:rotate(x,p,g);rotate(x,g,gg)
    ps=ps[:-3]+[x]
  # all actual comparison counts independently: search path length is rotations+1 (splayed accessed last).
  assert r['key']==k and r['found']==(k in B) and r['bst']==len(pb) and r['splay']==n+1 and r['rot']==n and r['bstHeight']==h0 and r['splayHeight']==height(root,T) and r['root']==root==last
 assert len(result['rows'])==len(queries) and result['bstKeys']==result['splayKeys']==sorted(keys)
def make(r):
 n=r['n'];seed=r['seed'];mode=r['mode']
 def u():
  nonlocal seed
  seed=(1664525*seed+1013904223)%2**32;return seed/2**32
 keys=list(range(n))
 for i in range(n-1,0,-1):
  j=int(u()*(i+1));keys[i],keys[j]=keys[j],keys[i]
 q=[i%n if mode=='sorted'else int(u()*min(3,n))if mode=='hot'and u()<.9 else int(u()*n)for i in range(len(r['input']['queries']))]
 assert keys==r['input']['keys'] and q==r['input']['queries']
for r in rows:make(r);check(r['input'],r['result'])
assert len(rows)==108
cases=[dict(keys=k,queries=q)for k,q in [([0],[-1,0,1]*10),(list(range(100)),list(range(100))*10),(list(range(99,-1,-1)),[100,-1,30,30]*50),([-9007199254740991,0,9007199254740991],[-1,1,0]),([1],[])]]
(p/'a-inputs.json').write_text(json.dumps(cases))
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(require('./a-inputs.json').map(z=>M.run(z.keys,z.queries))));"],cwd=p))
for r,z in zip(cases,data):check(r,z)
print(len(rows),'raw+',len(data),'edge, independent child-map path splay & all counts/root/heights',sum(len(r['input']['queries'])for r in rows),'raw accesses PASS')
