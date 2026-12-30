import json,itertools,random,subprocess
def optimum(a,t):
 # Meet-in-middle independent exhaustive half-stock selections and sum/count map.
 def sums(a):
  d={}
  for q in itertools.product(*(range(min(x['c'],t//x['v'])+1)for x in a)):
   v=sum(x['v']*n for x,n in zip(a,q));k=sum(q)
   if v<=t:d[v]=min(d.get(v,10**9),k)
  return d
 k=len(a)//2;A=sums(a[:k]);B=sums(a[k:]);return min((v+B[t-s]for s,v in A.items()if t-s in B),default=None)
def check(q):
 a,t=q['a'],q['t'];v=optimum(a,t);assert q['optCount']==v and q['oracle']['count']==v
 rest=t;g=[0]*len(a)
 for i in sorted(range(len(a)),key=lambda i:-a[i]['v']):
  g[i]=min(a[i]['c'],rest//a[i]['v']);rest-=g[i]*a[i]['v']
 assert g==q['greedy'] and rest==q['remaining'] and q['greedyCount']==(None if rest else sum(g))
 if v is not None:assert len(q['opt'])==len(a) and all(0<=k<=x['c']for k,x in zip(q['opt'],a)) and sum(k*x['v']for k,x in zip(q['opt'],a))==t and sum(q['opt'])==v
 else:assert q['opt']==[]
if __name__=='__main__':
 r=json.load(open('evidence/experiment.json'))
 for q in r:check(q)
 rng=random.Random(927);cases=[]
 for i in range(56):
  v=rng.sample(range(1,101),rng.randint(1,6));cases.append([[{'v':x,'c':rng.randint(0,8)}for x in v],rng.randint(0,200)])
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(([a,t])=>({a,t,...m.solve(a,t),oracle:m.brute(a,t)}))))"
 extra=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for q in extra:check(q)
 print('PASS',len(r),'archive +',len(extra),'fresh bounded-stock change, independent meet-in-middle inventory combinations and greedy witness')
