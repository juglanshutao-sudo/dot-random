import random,json,subprocess
from reference import distance_pairs
def check(n,e,k,r):
 count,D=distance_pairs(n,e,k);assert r['count']==count
 A=[set()for _ in range(n)]
 for u,v in e:A[u].add(v);A[v].add(u)
 alive=set(range(n));stages=r['stages'];assert len(stages)==n;total=0
 def comp(v,exclude=None):
  seen={v};q=[v]
  for u in q:
   for x in A[u]&alive:
    if x!=exclude and x not in seen:seen.add(x);q.append(x)
  return seen
 for s in stages:
  c=s['c'];C=comp(c);assert len(C)==s['size']
  Bs=[comp(v,c)for v in A[c]&alive];assert sorted(map(len,Bs))==sorted(s['branchSizes']) and all(len(B)<=len(C)/2 for B in Bs)
  def pairs(S):
   a=list(S);return sum(D[c][x]+D[c][y]<=k for i,x in enumerate(a)for y in a[:i])
  all_=pairs(C);sub=sum(pairs(B)for B in Bs);assert (all_,sub,all_-sub)==(s['all'],s['subtract'],s['add'])
  total+=s['add'];alive.remove(c)
 assert total==count
if __name__=='__main__':
 rng=random.Random(688);cases=[[1,[],0],[200,[[i,i+1]for i in range(199)],2],[200,[[0,i]for i in range(1,200)],2]]
 for _ in range(90):
  n=rng.randrange(1,101);p=rng.sample(range(n),n);e=[[p[i],p[rng.randrange(i)]]for i in range(1,n)];rng.shuffle(e);cases.append([n,e,rng.randrange(n+1)])
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for (n,e,k),r in zip(cases,out):check(n,e,k,r)
 print('PASS 93 fresh tree pairs count, independent all-pairs BFS, every component/centroid/branch size and exhaustive per-stage candidate and subtraction')
