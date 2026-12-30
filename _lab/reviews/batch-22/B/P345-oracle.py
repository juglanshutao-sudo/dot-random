import numpy as np,random,subprocess,json
rng=random.Random(98)
Q=[[-100,200,-360,.25,2,-80,80],[200,-100,360,2,.25,80,-80]]
Q += [[rng.uniform(-100,200),rng.uniform(-100,200),rng.uniform(-360,360),rng.uniform(.25,2),rng.uniform(.25,2),rng.uniform(-80,80),rng.uniform(-80,80)] for i in range(250)]
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.calc(...x))))"],input=json.dumps(Q).encode()))
for x,r in zip(Q,R):
 px,py,deg,sx,sy,tx,ty=x; origin=np.array([px,.6*py]);z=np.array([0,100,100,0])+1j*np.array([0,0,60,60]);delta=z-(origin[0]+1j*origin[1]);w=(sx*delta.real+1j*sy*delta.imag)*np.exp(1j*np.deg2rad(deg))+origin[0]+tx+1j*(origin[1]+ty)
 pts=np.column_stack((w.real,w.imag));assert np.allclose(pts,r['points'],atol=1e-11)
 assert np.allclose([*pts.min(0),*pts.max(0)],r['bbox'],atol=1e-11)
 assert np.allclose(origin+[tx,ty],r['pivot'])
print('PASS 252 complex-coordinate independent rotation/scale including outside origin, extrema, all vertices and bbox')
