"""Independent PPI and panel geometry cross-check."""
import json,math,random,subprocess
rng=random.Random(600);cases=[{'mode':'diag','w':5120,'h':2880,'diag':27,'scale':200},{'mode':'size','w':1024,'h':768,'cmW':10,'cmH':19,'scale':125},{'mode':'ppi','w':4096,'h':2160,'ppi':217,'scale':150},{'mode':'ratio','ra':16,'rb':9,'diag':27,'ppi':218,'scale':150}]
for mode in ['diag','ppi','size','ratio']:
 for i in range(32):cases.append(dict(mode=mode,w=rng.randrange(1,65537),h=rng.randrange(1,65537),diag=rng.uniform(10,50),ppi=rng.uniform(40,250),cmW=rng.uniform(.1,100),cmH=rng.uniform(.1,100),ra=rng.uniform(1,40),rb=rng.uniform(1,40),scale=rng.uniform(25,800)))
rs=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(M.calc)))"],input=json.dumps(cases).encode()))
worst=0
for c,r in zip(cases,rs):
 mode=c['mode'];w,h=c.get('w'),c.get('h');s=c['scale']/100
 if mode=='ratio':
  theta=math.atan2(c['rb'],c['ra']);iw=c['diag']*math.cos(theta);ih=c['diag']*math.sin(theta);w,h=int(math.floor(iw*c['ppi']+.5)),int(math.floor(ih*c['ppi']+.5))
 elif mode=='size':iw,ih=c['cmW']/2.54,c['cmH']/2.54
 elif mode=='ppi':iw,ih=w/c['ppi'],h/c['ppi']
 else:
  theta=math.atan2(h,w);iw,ih=c['diag']*math.cos(theta),c['diag']*math.sin(theta)
 P,Q=w/iw,h/ih;den=math.gcd(w,h);exp={'w':w,'h':h,'cmW':iw*2.54,'cmH':ih*2.54,'diagonal':math.sqrt(iw*iw+ih*ih),'ppiX':P,'ppiY':Q,'diagPPI':math.sqrt(w*w+h*h)/math.sqrt(iw*iw+ih*ih),'ratioW':w//den,'ratioH':h//den,'logicalW':w/s,'logicalH':h/s,'pitchX':iw*25.4/w,'pitchY':ih*25.4/h,'width100':100*s*iw*25.4/w,'height100':100*s*ih*25.4/h}
 for k,v in exp.items():
  assert math.isclose(r[k],v,rel_tol=1e-10,abs_tol=1e-10),(k,c,r[k],v);worst=max(worst,abs(r[k]-v))
 assert r['nonSquare']==(abs(P-Q)/max(P,Q)>.005)
print(len(cases),'independent panel calculations incl all modes, PPI axes/non-square, GCD, zoom pixels and size/rounding; maximum abs difference',worst)
