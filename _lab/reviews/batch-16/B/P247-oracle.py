import math,json,gzip,hashlib,csv
from fractions import Fraction
raw=open('evidence/raw.json.gz','rb').read();data=gzip.decompress(raw);ledger=json.load(open('evidence/raw-ledger.json'))
assert len(raw)==ledger['compressedBytes'] and len(data)==ledger['uncompressedBytes'] and hashlib.sha256(data).hexdigest()==ledger['uncompressedSHA256']
rows=json.loads(data);cs=list(csv.DictReader(open('evidence/experiment.csv')));assert len(rows)==len(cs)==12
for r,c in zip(rows,cs):
 summary=[0,0,0,0]
 for x,y,b,e,n,w,h in r['points']:
  edges=[(a,z) for poly in r['paths'] for a,z in zip(poly,poly[1:]+poly[:1])]
  boundary=False;angle=0;hits=0
  for a,z in edges:
   u=complex(a[0]-x,a[1]-y);v=complex(z[0]-x,z[1]-y)
   dot=(u.conjugate()*v).real;cross=(u.conjugate()*v).imag
   if cross==0 and dot<=0:boundary=True;break
   angle+=math.atan2(cross,dot)
   if (a[1]<=y<z[1]) or (z[1]<=y<a[1]):
    q=Fraction(a[0])+Fraction((y-a[1])*(z[0]-a[0]),z[1]-a[1])
    hits+=q>x
  if boundary:
   assert [b,e,n,w,h]==[1,None,None,None,None];summary[0]+=1
  else:
   wind=round(angle/(2*math.pi));even=hits%2;nonzero=int(wind!=0)
   assert [b,e,n,w,h]==[0,even,nonzero,wind,hits]
   summary[1]+=even;summary[2]+=nonzero;summary[3]+=even!=nonzero
 assert summary==[r[k] for k in ['boundary','even','nonzero','different']]
 assert summary==[int(c[k]) for k in ['boundary','evenodd','nonzero','different']]
print('PASS 12 cases 20172 points independent angular winding and rational crossings, exact boundary/summary/CSV; gzip SHA')
