import numpy as np,math,csv,json,subprocess,itertools,sys,functools,operator
from pathlib import Path
from scipy.special import erf
from scipy.fft import fft,ifft
def reference(N,t,shape):
 c=(.3+t)%1;l=np.arange(N)/N;r=l+1/N
 if shape=='square':
  # Intersection with periodic images; cell-averages.
  return N*sum(np.maximum(0,np.minimum(r,c+.15+k)-np.maximum(l,c-.15+k))for k in [-1,0,1])
 sigma=.06
 return N*sigma*np.sqrt(np.pi/2)*sum(erf((r-c-k)/(sigma*np.sqrt(2)))-erf((l-c-k)/(sigma*np.sqrt(2)))for k in [-2,-1,0,1,2])
def metrics(a,e,m0):
 return np.array([np.mean(a),np.mean(a)-m0,np.mean(abs(a-e)),max(0,max(a)-1),max(0,-min(a))])
def evolve(p):
 N,C,T,shape=p['N'],p['C'],p['T'],p['shape'];steps=math.ceil(T*N/C-1e-12);dt=T/steps;C=dt*N
 init=reference(N,0,shape);m0=np.mean(init);modes=np.exp(-2j*np.pi*np.arange(N)/N)
 G={'up':1-C+C*modes,'lw':1-C*C+C*(C+1)/2*modes+C*(C-1)/2*np.conj(modes)}
 out={}
 for k,v in G.items():
  data=np.array([ifft(fft(init)*v**i).real for i in range(steps+1)])
  ref=np.array([reference(N,T if i==steps else i*dt,shape)for i in range(steps+1)])
  out[k]=[metrics(a,e,m0)for a,e in zip(data,ref)]
 return steps,dt,C,m0,out
cases=[dict(N=N,C=C,T=T,shape=s)for N,C,T,s in itertools.product([16,32,64,128],[.2,.5,.9,1,1.1],[.02,.3,1,2],['gauss','square'])]
js="""const M=require('./model');let p=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(p.map(q=>M.run(q))))"""
referr=0;err=0;nframes=0
for start in (range(0,len(cases),12) if "--raw-only" not in sys.argv else []):
 rs=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases[start:start+12]),text=True,check=True,capture_output=True).stdout)
 for a in rs:
  p=a['p'];N=p['N'];steps,dt,C,m0,out=evolve(p);assert steps==a['steps'] and abs(dt-a['dt'])<1e-14 and abs(C-a['C'])<1e-14
  for i,f in enumerate(a['frames']):
   t=p['T']if i==steps else i*dt;assert abs(t-f['t'])<1e-14
   e=reference(N,t,p['shape']);er=max(abs(e-np.array(f['exact'])));referr=max(referr,er);assert er<1e-12
   for k in ('up','lw'):
    vals=np.array([f[k][z]for z in ('mass','drift','L1','over','under')],dtype=float);v=np.array(f[k]['a'],dtype=float);calc=metrics(v,e,a['initialMass'])
    assert np.allclose(vals,calc,rtol=1e-10,atol=1e-10*max(1,max(abs(v))))
    if C<=1+1e-14:
     de=max(abs(vals-out[k][i]));err=max(err,de);assert de<1e-9
   nframes+=1
if nframes: print(len(cases),'trajectories',nframes,'frames, continuous cell avg max error',referr,'stable Fourier metric max error',err)
# For original unstable data compare Python scalar conservative face-update arithmetic using exact serialized original initial state.
# This isolates final binary64 roundoff (spectral amplification of tiny roundoff can dominate smooth initial high-frequency content).
rows=list(csv.DictReader(Path('evidence/experiment.csv').open()));assert len(rows)==48
P=[dict(N=int(r['N']),C=float(r['C_requested']),T=1,shape=r['shape'])for r in rows[::2]]
rs=json.loads(subprocess.run(['node','-e',js],input=json.dumps(P),text=True,check=True,capture_output=True).stdout)
max_raw=0
for a,r0,r1 in zip(rs,rows[::2],rows[1::2]):
 N=a['p']['N'];C=a['C'];vv=list(map(float,a['frames'][0]['exact']));sumleft=lambda v:functools.reduce(operator.add,v,0.0);m0=sumleft(vv)/N
 for k,row in [('up',r0),('lw',r1)]:
  b=vv.copy();hist=[]
  for i,frame in enumerate(a['frames']):
   # Independent cell expression; preserve floating operation order at high-CFL.
   z=np.array(b,dtype=float);e=np.array(frame['exact'],dtype=float);m=sumleft(b)/N
   hist.append([sumleft(abs(float(x)-float(y))for x,y in zip(b,e))/N,m-m0,max(0,max(b)-1),max(0,-min(b))])
   if i<a['steps']:
    def flux(j):
     x,y=b[j],b[(j+1)%N]
     return x if k=='up'else (x+y)/2-C*(y-x)/2
    b=[b[j]-C*(flux(j)-flux((j-1)%N))for j in range(N)]
  V=np.array(hist,dtype=float);v=V[-1];ex=[(a['C'],'C_actual'),(a['steps'],'steps'),(v[0],'final_L1'),(v[1],'final_mass_drift'),(v[2],'final_over'),(v[3],'final_under'),(max(abs(V[:,1])),'max_abs_mass_drift'),(max(V[:,2]),'max_over'),(max(V[:,3]),'max_under')]
  for q,col in ex:
   d=abs(q-float(row[col]))/max(1,abs(q));max_raw=max(d,max_raw);assert d<1e-10,(row,col,q,d)
print(len(rows),'raw records exact independent conservative binary64 replay on serialized initial/ref, relative max',max_raw)
