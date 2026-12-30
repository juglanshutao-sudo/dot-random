import sys,json,csv,math,subprocess
from pathlib import Path
from fractions import Fraction
import numpy as np
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text())['rows'];assert len(rows)==48
W,H,S=40,32,4
def poly(kind,seed):
 s=seed
 def rand():
  nonlocal s;s=(1664525*s+1013904223)%2**32;return s/2**32
 cx,cy,ang=19+rand()*2,15+rand()*2,(rand()-.5)*2
 a=[[[-13,-8],[11,-8],[14,5],[4,11],[-12,9]],[[-13,-10],[13,-10],[13,-4],[-3,-4],[-3,10],[-13,10]],[[-14,-9],[14,-9],[14,9],[7,9],[7,-2],[-7,-2],[-7,9],[-14,9]]][kind]
 if kind==2 and seed%2==0:ang=0
 return [[math.floor(S*(cx+x*math.cos(ang)-y*math.sin(ang))+.5),math.floor(S*(cy+x*math.sin(ang)+y*math.cos(ang))+.5)] for x,y in a]
def oracle(p):
 # Exact rational intersection at each center y, use interval membership parity via sorted bisect.
 import bisect
 a=[];crossings=0;comp=0
 for y in range(H):
  Y=S*y+S//2;cross=[]
  for (x0,y0),(x1,y1) in zip(p,p[1:]+p[:1]):
   if (y0<=Y<y1) or (y1<=Y<y0):cross.append(Fraction(x0)+Fraction(Y-y0,y1-y0)*(x1-x0))
  crossings+=len(cross)
  # deterministic insertion sort comparisons from preceding inversion count plus terminating comparison.
  for j,v in enumerate(cross):
   greater=sum(z>v for z in cross[:j]);comp+=greater+int(greater<j)
  sortedx=sorted(cross)
  a.extend((len(sortedx)-bisect.bisect_right(sortedx,S*x+S//2))%2 for x in range(W))
 return a,dict(edges=len(p),filledRay=sum(a),filledScan=sum(a),diff=0,rayVisits=W*H*len(p),scanVisits=H*len(p),rayCrossings=W*crossings,scanCrossings=crossings,sortComparisons=comp,fillWrites=sum(a))
for row in rows:
 p0=poly(row['kind'],row['seed']);assert row['polygon']==p0;out,counts=oracle(p0)
 assert all(row[k]==v for k,v in counts.items()),(row,counts)
csvrows=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(csvrows)==48
for a,b in zip(csvrows,rows):
 assert all((json.loads(a[k])==v if k=='polygon' else float(a[k])==v) for k,v in b.items())
extra=[[[2,2],[18,2],[18,18],[2,18]],[[-10,-10],[18,-10],[18,18],[-10,18]],[[2,2],[2,18],[18,18],[18,2]],[[2,2],[18,2],[10,10]],[[2,2],[18,18],[2,18]],[[2,2],[142,2],[142,126],[2,126]],[[2,2],[18,2],[18,6],[10,6],[10,18],[2,18]]]
cases=[r['polygon'] for r in rows]+extra
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>[m.ray(x),m.scan(x)])))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())],input=json.dumps(cases).encode()))
for v,(a,b) in zip(cases,out):
 ref,c=oracle(v);assert a['out']==b['out']==ref
 assert a['visits']==c['rayVisits'] and b['visits']==c['scanVisits'] and a['crossings']==c['rayCrossings'] and b['crossings']==c['scanCrossings'] and b['comparisons']==c['sortComparisons'] and b['writes']==c['fillWrites']
print('48 archived +7 extra integer boundary/negative/winding, all pixel-center masks and counts exact, CSV vertices exact.')
print('pixel comparisons',48*W*H,'ray/scan visits',sum(r['rayVisits'] for r in rows),sum(r['scanVisits'] for r in rows))
