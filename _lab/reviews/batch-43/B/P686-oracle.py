import random,json,subprocess
from reference import arborescence
def reachable(n,root,e):
 S={root};old=set()
 while old!=S:old=S.copy();S|={v for u,v,w in e if u in S}
 return S
def check(n,root,e,r):
 k,_=arborescence(n,root,e);assert r['cost']==k,(n,root,e,r,k)
 S=reachable(n,root,e);assert r['unreachable']==[i for i in range(n)if i not in S]
 if k is not None:
  ids=r['ids'];assert len(ids)==n-1 and len(set(ids))==len(ids);a=[e[i]for i in ids];assert sum(w for u,v,w in a)==k and reachable(n,root,a)==set(range(n));assert sorted(v for u,v,w in a)==[v for v in range(n)if v!=root]
 else:assert not r['ids'] and not r['stages']
if __name__=='__main__':
 rng=random.Random(686);cases=[[1,0,[]],[3,0,[[0,1,-4],[1,2,-3],[0,2,9]]],[4,0,[[0,1,5],[0,2,6],[1,2,1],[2,1,1],[1,3,4],[2,3,2],[0,3,9]]]]
 for _ in range(110):
  n=rng.randrange(1,8);root=rng.randrange(n);p=rng.random()*.85;edges=[[u,v,rng.randrange(-100,101)]for u in range(n)for v in range(n)if u!=v and rng.random()<p];cases.append([n,root,edges])
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for (n,root,e),r in zip(cases,out):check(n,root,e,r)
 print('PASS 113 fresh rooted directed graphs incl negative/cycle/disconnected, exhaustive each vertex incoming edge combinations and independently verified feasible edge witness')
