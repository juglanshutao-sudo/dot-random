import math,subprocess,json,itertools
from pathlib import Path
p=(Path(__file__).resolve().parents[4]/'p292-rolling-curve')
cases=list(itertools.product([.01,.2,10],[0,.5,1,1.5,3],[0,45,90,107.37,180,270,360,541.21,720],[0,1.7,100]))
js="const M=require('./model.js');let c=JSON.parse(process.argv[1]);console.log(JSON.stringify(c.map(x=>M.solve(...x))));"
rows=json.loads(subprocess.check_output(['node','-e',js,json.dumps(cases)],cwd=p))
for (R,r,d,w),a in zip(cases,rows):
 t=math.radians(d);off=R*r*complex(math.sin(-t),-math.cos(-t))
 p0=complex(R*t,R)+off
 # clock-wise rotational derivative via complex multiplication
 v=R*w-1j*w*off
 assert abs(complex(a['x'],a['y'])-p0)<1e-11
 assert abs(complex(a['vx'],a['vy'])-v)<1e-11
 assert abs(a['speed']-abs(v))<1e-11
 assert a['kind']==('center' if r==0 else 'curtate' if r<1 else 'cycloid' if r==1 else 'prolate')
print(f'PASS {len(cases)} complex vector independent combinations incl 0 & max, cusps and external tracers')
