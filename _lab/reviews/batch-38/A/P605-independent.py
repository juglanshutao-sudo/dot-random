from common import *
import itertools,math
from functools import lru_cache
@lru_cache(None)
def part(a):
 best={}
 for counts in itertools.product(*(range(c+1) for v,c in a)):
  x=sum(v*c for (v,k),c in zip(a,counts));n=sum(counts);best[x]=min(best.get(x,math.inf),n)
 return best
def ref(a,t):
 v=tuple((q['v'],q['c']) for q in a);i=len(v)//2;pa,pb=part(v[:i]),part(v[i:])
 ans=min((p+pb[t-x] for x,p in pa.items() if t-x in pb),default=math.inf)
 return None if ans==math.inf else ans
def greedy(a,t):
 g=[0]*len(a);rem=t
 for i in sorted(range(len(a)),key=lambda j:-a[j]['v']):
  v,n=a[i]['v'],a[i]['c'];g[i]=min(rem//v,n);rem-=v*g[i]
 return g,rem,None if rem else sum(g)
def check(a,t,r):
 opt=ref(a,t);g,rem,gn=greedy(a,t)
 assert (r['greedy'],r['remaining'],r['greedyCount'])==(g,rem,gn) and r['optCount']==opt and r['checks']==len(a)
 if opt is None:assert r['opt']==[]
 else:
  u=r['opt'];assert len(u)==len(a) and all(0<=k<=q['c'] for k,q in zip(u,a)) and sum(u)==opt and sum(k*q['v'] for k,q in zip(u,a))==t
 if 'oracle' in r:assert r['oracle']['count']==opt and r['oracle']['leaves']==math.prod(q['c']+1 for q in a)
 assert r['trans']==sum(sum(min(q['c'],j//q['v'])+1 for j in range(t+1)) for q in a)
 return opt
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='2ddcd7281eb202284d2151a85c14ed74aa85770b503db9625f4a3de56ff09d4e'
 raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==216
 for r in raw:check(r['a'],r['t'],r)
 rng=random.Random(605);cases=[]
 for k in range(75):
  q=[dict(v=v,c=rng.randrange(9)) for v in rng.sample(range(1,101),rng.randrange(1,7))];cases.append([q,rng.randrange(201)])
 cases += [[ [{'v':v,'c':8} for v in [1,3,4,12,20,100]], t] for t in [0,1,200]]
 got=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(([a,t])=>({...M.solve(a,t),oracle:M.brute(a,t)}))))')
 for (a,t),r in zip(cases,got):check(a,t,r)
 print('PASS 216 archive+78 new, independent meet-in-middle inventories and optimal/greedy witnesses, choices',sum(r['oracle']['leaves'] for r in raw+got))
