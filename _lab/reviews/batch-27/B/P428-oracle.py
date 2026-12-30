import random,json,subprocess,mpmath as mp
mp.mp.dps=70
r=random.Random(227);Q=[[[1,3,0,-3],x] for x in [.49999999999999994,.5,.5000000000000001,1e-12,1-1e-12]]+[[[0,-3,0,3],1e-12],[[1,3,1,-3],1-1e-12]]
for i in range(320):
 Q.append([[r.random(),r.uniform(-3,3),r.random(),r.uniform(-3,3)],r.random()])
O=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(...x))))"],input=json.dumps(Q).encode()))
delta=0
for (c,x),z in zip(Q,O):
 c=list(map(lambda x:mp.mpf(x),c));x=mp.mpf(x)
 def f(t,a,b):return 3*(1-t)**2*t*a+3*(1-t)*t*t*b+t**3
 lo=mp.mpf(0);hi=mp.mpf(1)
 for _ in range(250):
  t=(lo+hi)/2
  if f(t,c[0],c[2])<x:lo=t
  else:hi=t
 y=f((lo+hi)/2,c[1],c[3]);err=float(abs(z-y));delta=max(delta,err)
 assert err<.0001,(c,x,z,y,err)
print('PASS 327 independently high precision Bezier inverse progress and overshoots, near nonregular x-control plateau, max absolute delta',delta)
