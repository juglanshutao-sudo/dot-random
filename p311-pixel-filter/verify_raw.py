import json,math
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;rows=json.loads((p/'evidence/raw.json').read_text())
def signed_avg(f,phase,a,b):
 # Independent periodic triangle antiderivative of alternating sign
 def primitive(x):
  z=x*f+phase
  k=z//2
  t=z-2*k
  return min(t,2-t)/f
 return (primitive(b)-primitive(a))/(b-a)
def truth(r,n):
 vals=[]
 for y in range(n):
  for x in range(n):
   if r['kind']=='constant':v=.37
   elif r['kind']=='sine':
    def a(i,phase):
     w=math.pi*r['f']/n
     return math.sin(2*math.pi*(r['f']*(i+.5)/n+phase))*math.sin(w)/w
    v=.5+.5*a(x,r['p'])*a(y,r['p']+.13)
   else:
    f=r['f'];ph=F(str(r['p']));v=float(F(1,2)+F(1,2)*signed_avg(f,ph,F(x,n),F(x+1,n))*signed_avg(f,ph+F(13,100),F(y,n),F(y+1,n)))
   vals.append(v)
 return vals
for r in rows:
 S,D=r['src'],r['dst'];src=truth(r,S);dst=truth(r,D)
 for key,vals in [('source',src),('truth',dst)]:
  assert max(abs(a-b) for a,b in zip(r[key],vals))<1e-12
 for y in range(D):
  for x in range(D):
   nearest=src[((2*y+1)*S//(2*D))*S+(2*x+1)*S//(2*D)]
   # integer-scaled overlap: source grid edges jD, target edges xS
   v=0
   for j in range(S):
    wy=max(0,min((y+1)*S,(j+1)*D)-max(y*S,j*D))
    for i in range(S):
     wx=max(0,min((x+1)*S,(i+1)*D)-max(x*S,i*D))
     v+=src[j*S+i]*wx*wy
   assert abs(v/(S*S)-r['area'][y*D+x])<1e-12
   assert abs(nearest-r['nearest'][y*D+x])<1e-12
 for key in ['nearest','area']:
  assert abs(math.fsum((a-b)**2 for a,b in zip(r[key],dst))/len(dst)-r[key+'MSE'])<1e-12
print('PASS independent sinc/periodic exact primitive and integer overlaps all',len(rows),'cases')
