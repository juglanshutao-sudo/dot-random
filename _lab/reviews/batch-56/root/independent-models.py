from pathlib import Path
import json, hashlib, subprocess, numpy as np, itertools, random, sys, math
from PIL import ImageFont, features
from fontTools.ttLib import TTFont
B=Path(sys.argv[1])
R=Path(__file__).resolve().parent
rng=np.random.default_rng(560881)
def call(path,code,args):
 p=subprocess.run(['node','-e',code,str(path)],input=json.dumps(args),text=True,capture_output=True,check=True);return json.loads(p.stdout)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
results={}
# Complex propagation assembled independently with numpy matrices, compare pass/stop and finite reflectance as well as losslessness.
p=B/'p881-acoustic-bilayer-gap/model.js'; cases=[[float(f),float(z),float(s),int(n)] for f,z,s,n in zip(rng.uniform(0,3,192),rng.uniform(.45,3.2,192),rng.uniform(-.7,.7,192),rng.integers(1,10,192))]+[[1,1,0,4],[1,2,0,1],[0,3,.3,8],[1,3,0,10]]
res=call(p,"const M=require(process.argv[1]);let x=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(x.map(a=>M.evalStack(...a))))",cases)
errs=[]
for (f,z,s,n),got in zip(cases,res):
 da=np.pi*f*(1+s)/2; db=np.pi*f*(1-s)/2
 def layer(q,d):return np.array([[np.cos(d),1j*q*np.sin(d)],[1j*np.sin(d)/q,np.cos(d)]])
 C=layer(1,da) @ layer(z,db); m=np.linalg.matrix_power(C,n); t=2/(m[0,0]+m[0,1]+m[1,0]+m[1,1]); r=(m[0,0]+m[0,1]-m[1,0]-m[1,1])/(m[0,0]+m[0,1]+m[1,0]+m[1,1]); chi=np.trace(C).real/2
 errs.extend([abs(got['chi']-chi),abs(got['T']-abs(t)**2),abs(got['R']-abs(r)**2),abs(got['R']+got['T']-1)])
assert max(errs)<1e-9
results['P881']={'model_sha256':sha(p),'cases':len(cases),'max_absolute_error':max(errs),'method':'Independent complex numpy matrices and field amplitudes'}
# FFT surface against independent NumPy transform and direct modular brute on random non-power-of-two grids.
p=B/'p887-phase-correlation/core.js'; cases=[]
for n in (5,7,8,13,16):
 for k in range(9):
  a=rng.normal(size=(n,n));dx=int(rng.integers(-(n//2),n//2+1));dy=int(rng.integers(-(n//2),n//2+1));b=np.roll(a,(dy,dx),axis=(0,1))*(.2+k*.3)+.4+(rng.normal(0,.02,size=a.shape) if k>4 else 0);cases.append({'n':n,'a':a.ravel().tolist(),'b':b.ravel().tolist(),'shift':[dx,dy]})
res=call(p,"const M=require(process.argv[1]);let x=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(x.map(({a,b,n})=>({phase:M.correlate(a,b,n),direct:M.direct(a,b,n)}))))",cases)
errs=[]
for c,g in zip(cases,res):
 n=c['n'];a=np.array(c['a']).reshape(n,n);b=np.array(c['b']).reshape(n,n);a-=a.mean();b-=b.mean();z=np.fft.fft2(b)*np.conj(np.fft.fft2(a));m=abs(z);out=np.zeros_like(z);np.divide(z,m,out=out,where=m>max(1e-10,m.max()*1e-12));phase=np.fft.ifft2(out).real.ravel();raw=np.fft.ifft2(z).real.ravel();errs.extend([abs(phase-np.array(g['phase']['surface'])).max(),abs(raw-np.array(g['direct']['surface'])).max(),abs(raw-np.array(g['phase']['raw'])).max()]);expected=np.unravel_index(np.argmax(phase),(n,n));assert tuple(expected)==(c['shift'][1]%n,c['shift'][0]%n)
assert max(errs)<1e-8
results['P887']={'model_sha256':sha(p),'cases':len(cases),'max_absolute_error':max(errs),'method':'Independent NumPy FFT and wrapped translation oracle'}
# All length-1..5 pairs exhaustive plus seeded word-boundary cases.
p=B/'p893-rle-bitmap-intersection/core.js';cases=[]
for n in range(1,6):
 s=[''.join(q) for q in itertools.product('01',repeat=n)];cases.extend([[a,b] for a in s for b in s])
for n in (31,32,33,63,64,65,127,255,1024,4096):
 for d in (.03,.4,.95):
  cases.append([''.join('1' if x else '0' for x in rng.random(n)<d),''.join('1' if x else '0' for x in rng.random(n)<d)])
res=call(p,"const M=require(process.argv[1]);let x=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(x.map(a=>{let r=M.compare(...a);return [r.out,r.rawOut,r.count,r.comparisons,r.aRuns.length,r.bRuns.length,r.rawBytes,r.rleBytes]})))",cases)
for (a,b),(r,raw,n,cmp,la,lb,rawbyte,rlebyte) in zip(cases,res):
 oracle=''.join(str(int(x=='1' and y=='1')) for x,y in zip(a,b));assert r==raw==oracle and n==oracle.count('1');assert cmp<=max(0,la+lb-1) and rawbyte==8*math.ceil(len(a)/32) and rlebyte==8*(la+lb)
results['P893']={'model_sha256':sha(p),'cases':len(cases),'method':'Exhaustive short bit pairs and random word-boundary bitwise oracle'}
# Actual GSUB features and independent shaped strings at non-oracle font sizes, no browser claim.
folder=B/'p891-east-asian-width-font';wp=folder/'width-positive.otf';wc=folder/'width-control.otf';assert features.check('raqm')
for f,expected in [(wp,True),(wc,False)]:
 ft=TTFont(f);tags={r.FeatureTag for r in ft['GSUB'].table.FeatureList.FeatureRecord};assert ('fwid' in tags)==expected and ('pwid' in tags)==expected
for size in (17,27,51,79):
 pos=ImageFont.truetype(str(wp),size,layout_engine=ImageFont.Layout.RAQM);con=ImageFont.truetype(str(wc),size,layout_engine=ImageFont.Layout.RAQM)
 for txt in ('ABC 123','0123456789','ＡＢＣ１２３','漢字仮名'):
  for tag in ('fwid','pwid'):
   assert abs(con.getlength(txt,features=[tag])-con.getlength(txt))<.001
 assert pos.getlength('ABC 123',features=['fwid'])>pos.getlength('ABC 123') and pos.getlength('ＡＢＣ１２３',features=['pwid'])<pos.getlength('ＡＢＣ１２３')
results['P891']={'asset_sha256':{f.name:sha(f) for f in (wp,wc)},'sizes_checked':4,'method':'FontTools real GSUB and Pillow RAQM independent 17/27/51/79px shaping. Browser rendering NOT tested.'}
print(json.dumps(results,indent=2,ensure_ascii=False));(R/'independent-model-results.json').write_text(json.dumps(results,indent=2,ensure_ascii=False)+'\n')
