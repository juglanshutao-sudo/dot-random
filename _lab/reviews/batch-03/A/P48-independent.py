from pathlib import Path
from fractions import Fraction
import sys,json,random,subprocess,itertools
p=Path(sys.argv[1]).resolve()
r=random.Random(579)
cases=[([],0),([],1000),([[1000,10000],[1000,10000]],1000),([[1,0],[1,0]],2),([[2,3],[3,4]],1)]
for i in range(120):
 n=r.randrange(0,15); a=[[r.randrange(1,18),r.randrange(0,30)] for _ in range(n)];c=r.randrange(0,60)
 cases.append((a,c))
count=len(cases)
arch=json.loads((p/'evidence/experiment.json').read_text())
assert len(arch)==180
def gen(n,s):
 def rnd():
  nonlocal s
  s=(s*1664525+1013904223)&0xffffffff
  return s/2**32
 return [[1+int(rnd()*20),1+int(rnd()*60)] for _ in range(n)]
for row in arch:
 a=gen(row['n'],row['seed']);c=int(sum(w for w,v in a)*row['fraction'])
 assert c==row['capacity']
 cases.append((a,c))
# Python sparse weight->max value recurrence across exact reachable weights: independent of table recursion.
def optimum(a,c):
 states={0:0}
 for w,v in a:
  nxt=states.copy()
  for x,y in states.items():
   if x+w<=c: nxt[x+w]=max(nxt.get(x+w,-1),y+v)
  states=nxt
 return max(states.values())
def gr(a,c):
 wt=val=0;inds=[]
 for i in sorted(range(len(a)),key=lambda i:(-Fraction(a[i][1],a[i][0]),i)):
  w,v=a[i]
  if wt+w<=c and v>0: wt+=w;val+=v;inds.append(i)
 return wt,val,inds
js="const M=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(([a,c])=>[M.solve(a,c),M.greedy(a,c)])));"
got=json.loads(subprocess.check_output(['node','-e',js,str(p/'model.js')],input=json.dumps(cases),text=True))
for i,((a,c),(d,g)) in enumerate(zip(cases,got)):
 b=optimum(a,c)
 if i<count and len(a)<=15:
  b2=max((sum(a[j][1] for j in range(len(a)) if mask>>j&1) for mask in range(2**len(a)) if sum(a[j][0] for j in range(len(a)) if mask>>j&1)<=c),default=0)
  assert b==b2
 assert d['value']==b
 assert sorted(set(d['selected']))==d['selected']
 assert sum(a[j][0] for j in d['selected'])==d['weight']<=c
 assert sum(a[j][1] for j in d['selected'])==d['value']
 wc,vc,inds=gr(a,c); assert (g['weight'],g['value'],g['selected'])==(wc,vc,inds)
 if i>=count:
  row=arch[i-count];assert (row['dp'],row['greedy'],row['gap'],row['dpWeight'],row['greedyWeight'])==(b,vc,b-vc,d['weight'],wc)
  assert abs(row['ratio']-(vc/b if b else 1))<1e-12 and row['optimalCheck']
ratios=[x['ratio'] for x in arch]
print('Independent sparse capacity DP + brute subset + Fraction density sort:',count,'independently chosen cases +180 archived; selected items/weights/values correct; non-optimal',sum(x['gap']>0 for x in arch),'mean',round(sum(ratios)/len(ratios)*100,2),'worst',round(min(ratios)*100,2),'ratio>=90%',sum(x>=.9 for x in ratios))
