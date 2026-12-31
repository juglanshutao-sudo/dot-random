import json,subprocess,random
from reference import rooms_ref
def verify(a,r):
 n=rooms_ref(a);assert r['count']==r['depth']==n and len(r['witness'])==n
 assert len(r['room'])==len(a)
 for i,(s,e) in enumerate(a):
  k=r['room'][i];assert (k==-1)==(s==e)
  if s<e:
   assert 0<=k<n
   for j,(t,u) in enumerate(a[:i]):
    if r['room'][j]==k:assert max(s,t)>=min(e,u)
 if n:assert r['witness']==[i for i,(s,e) in enumerate(a)if s<=r['time']<e]
 else:assert r['time'] is None
 # Independent lexicographic earliest room-free time rather than heap.
 ends=[];room=[-1]*len(a)
 for i in sorted(range(len(a)),key=lambda i:(a[i][0],i)):
  s,e=a[i]
  if s==e:continue
  if ends and min(ends)[0]<=s:
   k=min(ends)[1];ends.remove(min(ends))
  else:k=len(ends)
  ends.append((e,k));room[i]=k
 assert room==r['room']
if __name__=='__main__':
 rng=random.Random(638);cases=[[],[[i,i]for i in range(40)],[[0,100]]*40,[[i,i+1]for i in range(40)]]
 for _ in range(220):cases.append([sorted([rng.randrange(101),rng.randrange(101)])for _ in range(rng.randrange(41))])
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(a=>M.solve(a))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for a,r in zip(cases,out):verify(a,r)
 print('PASS 224 fresh random/boundary half-open lists, event depth lower bound, every room pair nonoverlap, clique witness, deterministic earliest-free independent list')
