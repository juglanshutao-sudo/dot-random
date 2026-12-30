import json,gzip,hashlib
from pathlib import Path
raw=gzip.decompress(Path('evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/experiment.sha256').read_text().split()[0]
R=json.loads(raw);assert len(R)==108
def insert(t,k):
 if t is None:return [k,None,None]
 i=1 if k<t[0] else 2;t[i]=insert(t[i],k);return t
def route(t,k):
 p=[]
 while t is not None:
  p.append(t[0])
  if k==t[0]:break
  t=t[1 if k<t[0] else 2]
 return p
def rotate_towards(t,k):
 i=1 if k<t[0] else 2;other=3-i;c=t[i]
 assert c is not None
 t[i]=c[other];c[other]=t
 return c
def splay(t,k):
 path=route(t,k);count=len(path);target=path[-1];rot=0
 while t[0]!=target:
  p=route(t,target)
  if len(p)==2:t=rotate_towards(t,target);rot+=1;continue
  gp,par,cur=p[-3:];base=t;prev=None
  for a in p[:-3]:prev=base;base=base[1 if target<base[0] else 2]
  side=1 if par<gp else 2
  if (par<gp)==(cur<par):
   base=rotate_towards(base,par);base=rotate_towards(base,cur)
  else:
   base[side]=rotate_towards(base[side],cur);base=rotate_towards(base,cur)
  if prev is None:t=base
  else:prev[1 if target<prev[0] else 2]=base
  rot+=2
 return t,count,rot
def height(t):return 0 if t is None else 1+max(height(t[1]),height(t[2]))
def inorder(t):return [] if t is None else inorder(t[1])+[t[0]]+inorder(t[2])
total=0
for r in R:
 n=r['n'];s=r['seed'];mode=r['mode'];keys=list(range(n))
 def rand(k):
  global s
  s=(1664525*s+1013904223)%2**32;return s*k//2**32
 for i in range(n-1,0,-1):
  j=rand(i+1);keys[i],keys[j]=keys[j],keys[i]
 qs=[]
 for i in range(200):
  if mode=='sorted':v=i%n
  elif mode=='hot' and rand(10)<9:v=rand(min(3,n))
  else:v=rand(n)
  qs.append(v)
 assert r['input']==dict(keys=keys,queries=qs)
 t=b=None
 for k in keys:t=insert(t,k);b=insert(b,k)
 for k,z in zip(qs,r['result']['rows']):
  c=len(route(b,k));t,c2,rot=splay(t,k)
  assert z==dict(key=k,found=True,bst=c,splay=c2,rot=rot,bstHeight=height(b),splayHeight=height(t),root=t[0])
  assert inorder(t)==list(range(n));total+=1
 assert r['result']['bstKeys']==r['result']['splayKeys']==list(range(n))
print('PASS 108 independently seeded BST functional subtree rotations',total,'queries, exact counts/roots/heights, invariants')
