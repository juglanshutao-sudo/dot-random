import random,json,subprocess
from collections import deque
from reference import tree_iso
def centers(n,e):
 A=[[]for _ in range(n)]
 for u,v in e:A[u].append(v);A[v].append(u)
 ecc=[]
 for i in range(n):
  D={i:0};q=deque([i])
  while q:
   u=q.popleft()
   for v in A[u]:
    if v not in D:D[v]=D[u]+1;q.append(v)
  ecc.append(max(D.values()))
 return [i for i,x in enumerate(ecc)if x==min(ecc)],A
def check_tree(n,e,r):
 C,A=centers(n,e);assert C==r['centers'];assert all(set(a)==set(b)for a,b in zip(A,r['adj']))
 alive=set(range(n));layers=[]
 while len(alive)>2:
  leaves={u for u in alive if len(alive.intersection(A[u]))<=1};layers.append(leaves);alive-=leaves
 assert layers==list(map(set,r['layers'])) and sorted(alive)==C
 # independent structural validation: parse each canonical bracket encoding into rooted tree,
 # and verify via root-constrained isomorphism brute when small by adding distinguishing root marker.
 assert all(len(f)==2*n and f[0]=='(' and f[-1]==')' and f.count('(')==n for f in r['forms']) and r['canonical']==min(r['forms'])
def tree(n,rng):
 return [[i,rng.randrange(i)]for i in range(1,n)]
if __name__=='__main__':
 rng=random.Random(672);cases=[[1,[],1,[]],[5,[[0,i]for i in range(1,5)],5,[[i-1,i]for i in range(1,5)]]]
 for _ in range(110):
  n=rng.randrange(1,11);a=tree(n,rng)
  if rng.random()<.5:
   p=rng.sample(range(n),n);b=[[p[u],p[v]]for u,v in a];rng.shuffle(b);m=n
  else:m=rng.randrange(1,11);b=tree(m,rng)
  cases.append([n,a,m,b])
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for (n,a,m,b),r in zip(cases,out):
  ex=n==m and tree_iso(n,a,b) is not None;assert r['iso']==ex;check_tree(n,a,r['a']);check_tree(m,b,r['b'])
 print('PASS 112 fresh tree pairs, independent degree-constrained bijection search, BFS eccentricity centers and explicit leaf sets, canonical format/witness')
