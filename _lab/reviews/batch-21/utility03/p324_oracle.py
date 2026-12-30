import math,json,subprocess,itertools
from pathlib import Path
p=(Path(__file__).resolve().parents[4]/'p324-crank-kinematics')
cases=[(r,l,theta,w) for (r,l),theta,w in itertools.product([(.001,.002),(.1,.3),(.99,1),(9.9,10),(10,100)], [0,13.75,90,179,180,270,359,360],[-100,-5,0,5,100])]
js="const M=require('./model.js');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>M.solve(...x))))"
rows=json.loads(subprocess.check_output(['node','-e',js,json.dumps(cases)],cwd=p))
for (r,l,d,w),a in zip(cases,rows):
 t=math.radians(d);cx=r*math.cos(t);cy=r*math.sin(t)
 # rigid rod length constraint (x-cx)^2+cy²=l², differentiate in time twice
 h=math.sqrt(l*l-cy*cy);x=cx+h;vcx=-w*cy;vcy=w*cx;acx=-w*w*cx;acy=-w*w*cy
 vh=-cy*vcy/h;ah=-(vh*vh+vcy*vcy+cy*acy)/h
 for got,ref in [(a['x'],x),(a['v'],vcx+vh),(a['acc'],acx+ah),(math.hypot(a['x']-a['cx'],a['cy']),l)]:
  assert math.isclose(got,ref,rel_tol=1e-11,abs_tol=1e-8),(got,ref,r,l,d,w)
print(f'PASS {len(rows)} independently differentiated rigid-rod constraint cases; length, x, v, acceleration, near-boundary ratio, reversed speed')
