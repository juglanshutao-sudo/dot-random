from pathlib import Path
from fractions import Fraction
import json,math,subprocess
rows=json.loads(Path('evidence/experiment.json').read_text())['rows']
assert len(rows)==48
W,H,S=40,32,4
def polygon(kind,seed):
 def rng(s):
  while True:s=(s*1664525+1013904223)%2**32;yield s/2**32
 r=rng(seed);cx=19+next(r)*2;cy=15+next(r)*2;ang=(next(r)-.5)*2
 if kind==2 and seed%2==0:ang=0
 a=[ [(-13,-8),(11,-8),(14,5),(4,11),(-12,9)],[(-13,-10),(13,-10),(13,-4),(-3,-4),(-3,10),(-13,10)],[(-14,-9),(14,-9),(14,9),(7,9),(7,-2),(-7,-2),(-7,9),(-14,9)]][kind]
 return [[math.floor(S*(cx+x*math.cos(ang)-y*math.sin(ang))+.5),math.floor(S*(cy+x*math.sin(ang)+y*math.cos(ang))+.5)]for x,y in a]
def independent(p):
 # Exact rational crossings; evenodd via parity of crossings strictly to the right.
 out=[];n=0;comparisons=0
 for y in range(H):
  Y=S*y+S//2
  z=[]
  for (ax,ay),(bx,by)in zip(p,p[1:]+p[:1]):
   if min(ay,by)<=Y<max(ay,by):
    z.append(Fraction(ax)+Fraction((Y-ay)*(bx-ax),by-ay))
  n+=len(z);assert len(z)%2==0
  comparisons+=sum(sum(v>z[j] for v in z[:j])+int(any(v<=z[j] for v in z[:j])) for j in range(1,len(z)))
  for x in range(W):out.append(sum(Z>S*x+S//2 for Z in z)%2)
 return out,n,comparisons
# Compare all per-pixel output from frozen model as well as archived counts.
js="""const M=require('./core');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(p=>[M.ray(p),M.scan(p)])))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps([r['polygon']for r in rows]),text=True,check=True,capture_output=True).stdout)
for r,(a,b)in zip(rows,o):
 p=polygon(r['kind'],r['seed']);assert p==r['polygon']
 ref,n,comparisons=independent(p);ones=sum(ref)
 assert a['out']==b['out']==ref and r['filledRay']==r['filledScan']==r['fillWrites']==ones and r['diff']==0
 assert r['rayVisits']==W*H*len(p) and r['scanVisits']==H*len(p)and r['rayCrossings']==n*W and r['scanCrossings']==n
 assert b['comparisons']==r['sortComparisons']==comparisons # explicit insertion-sort comparison formula
print(len(rows),'raw records and',len(rows)*W*H,'exact Fraction pixel center classifications; generation, crossing/edge/write counters; independent insertion comparison count reproduced')
