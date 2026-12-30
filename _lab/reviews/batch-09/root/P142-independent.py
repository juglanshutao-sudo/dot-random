import json,sys
from pathlib import Path
def myers(a,b):
 # Myers bit-vector algorithm, arbitrary precision. No matrix allocation.
 m=len(a)
 if m==0:return len(b)
 mask=(1<<m)-1;pv=mask;mv=0;score=m;top=1<<(m-1)
 peq={}
 for i,c in enumerate(a):peq[c]=peq.get(c,0)|(1<<i)
 for c in b:
  eq=peq.get(c,0);xv=eq|mv;xh=((((eq&pv)+pv)^pv)|eq)&mask
  ph=mv|(~(xh|pv)&mask);mh=pv&xh
  score+=(1 if ph&top else 0)-(1 if mh&top else 0)
  ph=((ph<<1)|1)&mask;mh=(mh<<1)&mask;pv=(mh|(~(xv|ph)&mask))&mask;mv=ph&xv
 return score
rows=json.loads((Path(sys.argv[1])/'evidence/experiment.json').read_text());assert len(rows)==360
savings={}
for r in rows:
 a,b,k=r['a'],r['b'],r['k'];m,n=len(a),len(b);d=myers(a,b)
 assert r['full']==d and r['band']==(d if d<=k else None)
 full=(m+1)*(n+1)
 band=0 if abs(m-n)>k else sum(max(0,min(n,i+k)-max(0,i-k)+1) for i in range(m+1))
 assert (r['fullCells'],r['bandCells'])==(full,band),(r,band)
 savings.setdefault(k,[0,0]);savings[k][0]+=full;savings[k][1]+=band
print('360 paired distance/threshold/cell counts independently verified by Myers bit vectors:',savings)
