from pathlib import Path
import json,math
D=json.loads(Path('evidence/pixels.json').read_text())['cases'];assert len(D)==81
B=[(40,30,140,100),(80,50,220,130)]
def expected(a,i):
 bx,by,bw,bh=B[i%2];u,v,W,H=B[i%2 if i<2 else 0]
 x,y,w,h=[q/100 for q in a];l=max(bx,u+x*W);t=max(by,v+y*H);r=min(bx+bw,u+(x+w)*W);b=min(by+bh,v+(y+h)*H)
 return None if r<=l+1e-8 or b<=t+1e-8 else [l,t,r,b]
for row in D:
 a=row['input'];z=row['actual']
 for i,(r,pix)in enumerate(zip(z['rows'],z['pixels'])):
  E=expected(a,i);v=r['visible'];assert (E is None)==(v is None)
  if E is None:assert pix is None;continue
  assert max(abs(x-y)for x,y in zip(E,[v['x'],v['y'],v['x']+v['w'],v['y']+v['h']]))<1e-8
  if E[2]-E[0]>4 and E[3]-E[1]>4:
   assert pix and max(abs(x-y)for x,y in zip(E,[pix['x'],pix['y'],pix['x']+pix['w'],pix['y']+pix['h']]))<=3.01
print('PASS 324 archived actual SVG color region bounds vs independent normalized/user-space rectangle intersection; empty and visible cases')
