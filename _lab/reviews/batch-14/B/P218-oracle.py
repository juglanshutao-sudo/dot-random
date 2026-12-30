import numpy as np,itertools,math,json,subprocess,random
rng=random.Random(218)
cases=[]
for _ in range(45):
  x,y,ox,oy=[rng.randrange(-200,201) for i in range(4)]
  deg=rng.randrange(-360,361);sx=rng.randrange(-5,6);sy=rng.randrange(-5,6)
  for order in itertools.permutations('TRS'):cases.append([''.join(order),x,y,deg,sx,sy,ox,oy])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(c=>{let m=M.solve(...c);return [m,M.point(m,7,-3)]})))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for case,(m,p) in zip(cases,out):
 order,x,y,deg,sx,sy,ox,oy=case
 def move(v):
   a,b=v[0]-ox,v[1]-oy
   for op in reversed(order):
     if op=='T':a+=x;b+=y
     if op=='S':a*=sx;b*=sy
     if op=='R':
       z=complex(a,b)*complex(math.cos(math.radians(deg)),math.sin(math.radians(deg)));a,b=z.real,z.imag
   return np.array([a+ox,b+oy])
 origin=move([0,0]);a=move([1,0])-origin;b=move([0,1])-origin
 assert np.allclose(m,[*a,*b,*origin],atol=1e-11,rtol=1e-13)
 assert np.allclose(p,move([7,-3]),atol=1e-11,rtol=1e-13)
print('PASS 270 independent pointwise complex rotation/translation/scale combinations and non-origin pivot; all affine entries')
