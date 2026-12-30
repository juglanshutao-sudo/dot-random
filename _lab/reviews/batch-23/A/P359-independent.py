import json,sys,csv,subprocess,random
from fractions import Fraction as F
from pathlib import Path
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/raw.json').read_text())
def truth(l):
 x,y,u,v=l;dx=u-x;dy=v-y
 # Intersection of t range with independently derived per-axis coordinate intervals.
 lo=F(0);hi=F(1)
 for a,b,bound in [(x,dx,10),(y,dy,8)]:
  if not b:
   if not 0<=a<=bound:return None
  else:
   t=sorted([F(-a,b),F(bound-a,b)]);lo=max(lo,t[0]);hi=min(hi,t[1])
 if hi<lo:return None
 return [[z.numerator,z.denominator]for z in [lo,hi]]
def counters(r):
 l=r['line'];x,y,u,v=l;D=[u-x,v-y];A=[x,y];W=[10,8]
 # LB constraints count until intersection becomes empty
 low,high=F(0),F(1);n=ratio=0
 for axis in [0,1]:
  for side in [0,1]:
   n+=1
   a=A[axis];d=D[axis];bound=W[axis] if side else 0
   if d==0:
    if (a>bound if side else a<bound):return n,ratio
    continue
   ratio+=1;t=F(bound-a,d)
   if (d>0)==(side==0):low=max(low,t)
   else:high=min(high,t)
   if high<low:return n,ratio
 return n,ratio
def csstats(l):
 x,y,u,v=l;dx=u-x;dy=v-y;T=[F(0),F(1)]
 # classify endpoint violated halfplanes as set, choose high priority y>8,y<0,x>10,x<0
 def viol(t):
  p=(x+dx*t,y+dy*t);return {i for i,v in enumerate([p[0]<0,p[0]>10,p[1]<0,p[1]>8])if v}
 n=0
 while True:
  c,d=map(viol,T)
  if not(c|d) or c&d:return (2+n,n,1+n)
  e=0 if c else 1;i=max(c if c else d);a=[x,x,y,y][i];v=[dx,dx,dy,dy][i];bound=[0,10,0,8][i]
  T[e]=F(bound-a,v);n+=1
def check(r):
 t=truth(r['line']);assert r['truth']==r['cs']['interval']==r['lb']['interval']==t
 assert counters(r)==(r['lb']['constraints'],r['lb']['ratios'])
 assert csstats(r['line'])==(r['cs']['codes'],r['cs']['intersections'],r['cs']['rounds'])
for kind in ['inside','wide','short','left','horizontal','vertical']:
 for seed in [13,47,103]:
  state=seed
  def draw(lo,hi):
   global state
   state=(state*1664525+1013904223)%2**32
   return lo+(state>>16)%(hi-lo+1)
  for r in [r for r in rows if r['dist']==kind and r['seed']==seed]:
   if kind=='inside':l=[draw(0,10),draw(0,8),draw(0,10),draw(0,8)]
   elif kind=='wide':l=[draw(-30,40),draw(-24,32),draw(-30,40),draw(-24,32)]
   elif kind=='short':
    x,y=draw(-5,15),draw(-5,13);l=[x,y,x+draw(-3,3),y+draw(-3,3)]
   elif kind=='left':l=[draw(-30,-1),draw(-20,20),draw(-30,-1),draw(-20,20)]
   elif kind=='horizontal':
    y=draw(-2,10);l=[draw(-20,20),y,draw(-20,20),y]
   else:
    x=draw(-2,12);l=[x,draw(-20,20),x,draw(-20,20)]
   assert l==r['line']
for r in rows:check(r)
assert len(rows)==228
for a,r in zip(csv.DictReader((p/'evidence/experiment.csv').open()),rows):
 assert a['dist']==r['dist'] and int(a['seed'])==r['seed'] and int(a['i'])==r['i'] and [int(a[k]) for k in ['x0','y0','x1','y1']]==r['line']
 assert a['accepted']==str(bool(r['truth'])).lower()
 for k,v in [('csCodes',r['cs']['codes']),('csIntersections',r['cs']['intersections']),('csRounds',r['cs']['rounds']),('lbConstraints',r['lb']['constraints']),('lbRatios',r['lb']['ratios'])]:assert int(a[k])==v
rng=random.Random(2);cases=[[rng.randrange(-100,101)for _ in range(4)]for _ in range(200)]+[r['line'][2:]+r['line'][:2]for r in rows]
extra=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(line=>({line,cs:M.cs(line),lb:M.lb(line),truth:M.oracle(line)}))))",json.dumps(cases)],cwd=p))
for r in extra:check(r)
print(len(rows),'raw+',len(extra),'reversed/random, exact Fraction intersection and independent violation-set/counter replay incl CSV PASS; accepted',sum(r['truth'] is not None for r in rows))
