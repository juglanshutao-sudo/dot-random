import json
from fractions import Fraction as F
from pathlib import Path
rows=json.loads(Path('evidence/raw.json').read_text())
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def truth(t,x,y):
 p=t
 for k,b,s in [(0,x,1),(0,x+1,-1),(1,y,1),(1,y+1,-1)]:
  r=[]
  for a,c in zip(p,p[1:]+p[:1]):
   u=(a[k]-b)*s; v=(c[k]-b)*s
   if u>=0:r.append(a)
   if (u>=0)!=(v>=0):r.append(tuple(a[j]+(c[j]-a[j])*u/(u-v) for j in range(2)))
  p=r
 return abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1])))/2
for row in rows:
 t=[tuple(map(F,p)) for p in row['t']];n=row['n'];d=cross(*t)
 for i,(a,b) in enumerate(zip(row['truth'],row['estimate'])):
  x=i%16;y=i//16
  assert abs(float(truth(t,x,y))-a)<1e-12
  hits=0
  for j in range(n):
   for k in range(n):
    p=(x+F(2*j+1,2*n),y+F(2*k+1,2*n))
    hits+=bool(d and all(cross(t[z],t[(z+1)%3],p)*d>=0 for z in range(3)))
  assert hits/n**2==b
print(f'Exact rational clipping + oriented sample oracle: {len(rows)*256} pixels verified')
