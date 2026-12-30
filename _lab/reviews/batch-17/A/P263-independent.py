import sys,json,gzip,hashlib,csv,subprocess,itertools
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
p=Path(sys.argv[1])
def make(kind,n,s):
 def r():
  nonlocal s;s=(1664525*s+1013904223)%2**32;return s
 seed=s;P=[]
 for i in range(n):
  if kind=='uniform':x,y=r()*101//2**32,r()*101//2**32
  elif kind=='cluster':
   j=i%3;x=[10,50,80][j]+r()*9//2**32;y=[80,10,50][j]+r()*9//2**32
  elif kind=='duplicates':x,y=r()*5//2**32,r()*5//2**32
  elif kind=='collinear':x=r()*51//2**32;y=2*x+seed%5
  elif kind=='convex':x=i-n//2;y=x*x+seed%7
  else:x,y=seed%13,seed%11
  P.append([x,y])
 if kind in ('convex','single'):
  for j in range(n-1,0,-1):
   k=r()*(j+1)//2**32;P[j],P[k]=P[k],P[j]
 return P
def ref(P):
 p=list(dict.fromkeys(map(tuple,P)));a=np.array(p)
 # independent hull vertex geometry from Qhull; exact collinear endpoints lex.
 if len(p)<2:truth=set(p)
 elif np.linalg.matrix_rank(a-a[0])<=1:truth={min(p),max(p)}
 else:truth={p[i] for i in ConvexHull(a).vertices}
 def orient(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
 def d2(a,b):return sum((x-y)**2 for x,y in zip(a,b))
 comp=0
 def merge(xs):
  nonlocal comp
  if len(xs)<2:return xs
  l=merge(xs[:len(xs)//2]);r=merge(xs[len(xs)//2:]);o=[]
  while l and r:
   comp+=1;o.append(l.pop(0) if l[0]<=r[0] else r.pop(0))
  return o+l+r
 ps=merge(p[:]);turn=0
 def half(q):
  nonlocal turn
  h=[]
  for v in q:
   while len(h)>1:
    turn+=1
    if orient(h[-2],h[-1],v)>0:break
    h.pop()
   h.append(v)
  return h[:-1]
 mc=ps if len(ps)<2 else half(ps)+half(ps[::-1]);assert set(mc)==truth
 a=dict(hull=[list(x) for x in mc],comp=comp,turn=turn,tie=0)
 if len(p)<2:return truth,a,dict(hull=[list(x) for x in p],comp=0,turn=0,tie=0)
 h=[];start=min(p);v=start;turn=tie=0
 while True:
  h.append(v);q=next(x for x in p if x!=v)
  for x in p:
   if x==q or x==v:continue
   turn+=1;z=orient(v,q,x)
   if z<0:q=x
   elif z==0:
    tie+=1
    if d2(v,x)>d2(v,q):q=x
  v=q
  if v==start:break
  assert len(h)<=len(p)
 assert set(h)==truth
 return truth,a,dict(hull=[list(x) for x in h],comp=len(p)-1,turn=turn,tie=tie)
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());ledger=json.loads((p/'evidence/raw-ledger.json').read_text());assert len(raw)==ledger['uncompressedBytes'] and hashlib.sha256(raw).hexdigest()==ledger['uncompressedSHA256'] and (p/'evidence/raw.json.gz').stat().st_size==ledger['compressedBytes']
archive=json.loads(raw);assert len(archive)==54;rows=list(csv.DictReader(open(p/'evidence/experiment.csv')))
for r,c in zip(archive,rows):
 P=make(r['kind'],r['n'],r['seed']);assert P==r['pts'];truth,a,b=ref(P)
 assert {tuple(x) for x in r['truth']}==truth and a==r['mc'] and b==r['jm'] and r['equal']
 assert int(c['unique'])==len(set(map(tuple,P))) and int(c['hull'])==len(truth)
 for k,v in [('MC',a),('JM',b)]:
  assert int(c[k+'_lexComparisons'])==v['comp'] and int(c[k+'_cross'])==v['turn'] and int(c[k+'_tieDistance'])==v['tie']
cases=[[],[[0,0]],[[0,0],[1,1],[0,0]],[[-100000,-100000],[100000,100000],[-100000,100000],[100000,-100000],[0,0]],[[i,2*i] for i in range(-500,500)],[[i, i*i] for i in range(-316,317)],make('uniform',1000,4294967295)]
js="const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>[M.mc(a),M.jm(a)])))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for P,(a,b) in zip(cases,out):_,x,y=ref(P);assert a==x and b==y
print('54 archive +',len(cases),'boundaries incl 1000 points/extreme coordinates; Qhull/collinear exact truth, comparison/turn/tie all replayed, gzip ledger exact')
