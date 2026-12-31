import json,subprocess,random,itertools
from collections import deque
from functools import lru_cache
from reference import osa
@lru_cache(None)
def edit_distances(s,alphabet,cap):
 D={s:0};q=deque([s])
 while q:
  a=q.popleft();k=D[a]+1;cs=set()
  for i in range(len(a)):
   cs.add(a[:i]+a[i+1:]);cs.update(a[:i]+x+a[i+1:]for x in alphabet if x!=a[i])
   if i+1<len(a):cs.add(a[:i]+a[i+1]+a[i]+a[i+2:])
  if len(a)<cap:
   for i in range(len(a)+1):cs.update(a[:i]+x+a[i:]for x in alphabet)
  for t in cs:
   if t not in D:D[t]=k;q.append(t)
 return D
def reference(s,t):
 alpha=''.join(sorted(set(s+t)));limit=max(len(s),len(t))+1
 H=[]
 for i in range(len(s)+1):
  D=edit_distances(s[:i],alpha,limit)
  H.append([D[t[:j]]for j in range(len(t)+1)])
 o,Q=osa(s,t);return dict(dl=H[-1][-1],osa=o,a=list(s),b=list(t),h=H,q=Q)
if __name__=='__main__':
 S=[''.join(a)for n in range(5)for a in itertools.product('ab',repeat=n)];cases=[[a,b]for a in S for b in S]
 rng=random.Random(671)
 cases += [[ ''.join(rng.choice('abc')for _ in range(rng.randrange(6))), ''.join(rng.choice('abc')for _ in range(rng.randrange(6)))]for _ in range(60)]
 cases += [['CA','ABC'],['甲🐈','🐈甲'],['🙂a🙂','a🙂🙂']]
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases,ensure_ascii=False),text=True,capture_output=True,check=True).stdout)
 for (s,t),r in zip(cases,out):assert reference(s,t)==r,(s,t,r)
 print('PASS 1024 fresh binary exhaustive/random ternary/Unicode prefix pairs, independent shortest edit-state BFS including repeated transpositions and OSA forward shortest DAG, every table cell')
