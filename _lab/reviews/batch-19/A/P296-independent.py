import sys,json,subprocess,math
from pathlib import Path
from scipy.special import fresnel
p=Path(sys.argv[1])
def exact(s,a):
 if a==0:return s,0.
 z=s*math.sqrt(abs(a)/math.pi);sy,cx=fresnel(z);f=math.sqrt(math.pi/abs(a));return f*cx,f*sy*(1 if a>0 else -1)
cases=[(s,a) for s in [0,.001,.12,.5,1,1.66,2] for a in [-4,-3.7,-1,-.1,0,1e-12,.1,1,2.3,4]]
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>M.point(...x))))",json.dumps(cases)],cwd=p))
mx=0
for (s,a),r in zip(cases,data):
 x,y=exact(s,a);e=math.hypot(r['x']-x,r['y']-y);mx=max(mx,e)
 assert e<1e-8 and abs(r['k']-a*s)<1e-15 and abs(r['theta']-a*s*s/2)<1e-15
print(len(cases),'independent scipy Fresnel integral cases, max norm error',mx)
