import random,json,subprocess,math
r=random.Random(63);Q=[]
for i in range(240):
 a=r.uniform(15,165);l=r.uniform(1,10);w=r.uniform(4,30);Q.append([a,l,w])
for a in [15,30,60,90,120,165]:
 threshold=1/math.sin(math.radians(a)/2)
 for e in [-1e-5,0,1e-5]:Q.append([a,threshold+e,30])
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.calc(...x))))"],input=json.dumps(Q).encode()))
for (a,l,w),z in zip(Q,R):
 theta=math.radians(a)/2
 # offset lines from unit legs: normal w/2, intersection along y; bevel midpoint above apex by w*sin(theta)/2
 ratio=1/math.sin(theta)
 assert abs(z['ratio']-ratio)<1e-12 and abs(z['tip']-w*ratio/2)<1e-10 and abs(z['bevel']-w*math.sin(theta)/2)<1e-10
 if abs(l-ratio)>1e-12:assert z['effective']==('bevel' if ratio>l else 'miter')
print('PASS 258 independent geometric offset-line intersection and bevel distances (non-tie classification), ratio threshold boundaries')
