from common import *
import cmath,math,numpy as np
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='a07e7a4d6991573b839f13bdc926cbdfcb69943ac7cc6a3028f8e05b4f6bf788'
 rng=random.Random(536);pts=[[rng.uniform(-3*math.pi,3*math.pi),rng.uniform(-3,3)] for _ in range(500)]
 pts += [[k*math.pi/2,y] for k in range(-6,7) for y in (-3,-1,0,1,3)]
 ranges=[(-a*math.pi/2,a*math.pi/2) for a in range(1,9)]
 ans=candidate(p,'const M=require("./core");console.log(JSON.stringify(['+json.dumps(pts)+'.map(([x,y])=>[M.sin(x,y),M.cos(x,y)]),'+json.dumps(ranges)+'.map(([a,b])=>M.critical(a,b))]))')
 err=0;jerr=0
 for (x,y),(s,c) in zip(pts,ans[0]):
  z=complex(x,y);v=complex(*s);d=complex(*c);err=max(err,abs(v-cmath.sin(z)),abs(d-cmath.cos(z)))
  ds=(cmath.sin(z+1e-5)-cmath.sin(z-1e-5))/(2e-5);jerr=max(jerr,abs(ds-d))
  assert abs(v-cmath.sin(z))<2e-14 and abs(d-cmath.cos(z))<2e-14
 for (a,b),cs in zip(ranges,ans[1]):
  expect=[math.pi/2+k*math.pi for k in range(-30,31) if a-1e-14<=math.pi/2+k*math.pi<=b+1e-14];assert cs==expect
 print('PASS',len(pts),'complex cmath reference max',err,'finite derivative error',jerr,'critical intervals',len(ranges))
