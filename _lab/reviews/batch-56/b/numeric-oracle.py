"""Reviewer B: independent complex matrices, complex nodal potentials, energy identities,
numpy FFT, direct geometric distances, scipy convolution. No browser substitute."""
import json, subprocess, pathlib, sys, random, math, hashlib
import numpy as np
from scipy.signal import convolve2d
import os
def find_root():
    if os.environ.get("DOT_RANDOM_ROOT"): return pathlib.Path(os.environ["DOT_RANDOM_ROOT"]).resolve()
    for x in pathlib.Path(__file__).resolve().parents:
        for y in (x,x/'dot-random-batch-56'):
            if y.is_dir() and list(y.glob('p891-*')): return y
    raise RuntimeError("Set DOT_RANDOM_ROOT to source root")
D=find_root()
rng=np.random.default_rng(5627); random.seed(5627)
def project(pid): return next(D.glob(f'p{pid}-*'))
def node(pid, body, cases, fname=None):
    p=project(pid); f=p/(fname or ('model.js' if (p/'model.js').exists() else 'core.js'))
    script="const C=require(process.argv[1]); const data=JSON.parse(require('fs').readFileSync(0,'utf8')); console.log(JSON.stringify(data.map(x=>"+body+")));"
    data=json.dumps(cases,separators=(',',':'))
    r=subprocess.run(['node','-e',script,str(f)],input=data,text=True,capture_output=True,check=True)
    return json.loads(r.stdout)
def report(pid,details):
    p=project(pid); names=[x for x in ['model.js','core.js','index.html'] if (p/x).exists()]
    print('P'+str(pid),details, 'sha', {x:hashlib.sha256((p/x).read_bytes()).hexdigest() for x in names})
def compare(x,y,rt=2e-9,at=2e-10):
    np.testing.assert_allclose(x,y,rtol=rt,atol=at)
    return float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
# normalized layer scattering independently use wave-amplitude basis;
# propagation diagonal in traveling wave basis, basis transfer at interfaces.
cases=[[f,z,s,N] for f in [0,.03,.2,.5,.99,1,1.01,1.75,2,2.75,3,7] for z in [.12,.3,1,1.5,2.5,7] for s in [-.9,-.3,0,.3,.9] for N in [1,3,7,15,30]]
res=node(881,"C.evalStack(...x)",cases); err=0
for (f,z,s,N),r in zip(cases,res):
    da=np.pi*f*(1+s)/2; db=np.pi*f*(1-s)/2
    def w_basis(imp): return np.array([[1,1],[1/imp,-1/imp]],complex)
    def p(phi): return np.diag(np.exp(1j*np.array([phi,-phi])))
    B=w_basis(1); H=w_basis(z)
    # transfer from right external traveling amplitudes to left external traveling amplitudes.
    cell=p(da)@np.linalg.inv(B)@H@p(db)@np.linalg.inv(H)@B
    trans=np.linalg.matrix_power(cell,N)
    t=1/trans[0,0]; refl=trans[1,0]/trans[0,0]
    err=max(err,compare([r['T'],r['R'],r['chi'],r['det']],[abs(t)**2,abs(refl)**2,cell.trace().real/2,1],rt=2e-8))
    assert abs(r['T']+r['R']-1)<2e-8
report(881, f'{len(cases)} complex wave-basis comparisons; max absolute error {err:g}')
# Maxwell: solve 2x2 nodal conductance system rather than voltage-divider ratio operations.
cases=[]
for _ in range(1600):
    rx,r2,r3,r4=10**rng.uniform(0,5,4); l=10**rng.uniform(-5,1); c=10**rng.uniform(-10,-3); f=10**rng.uniform(0,5)
    cases.append(dict(Rx=float(rx),L=float(l),f=float(f),R2=float(r2),R3=float(r3),R4=float(r4),C4=float(c)))
    if len(cases)%5==1:
        cases.append(dict(Rx=float(rx),L=float(l),f=float(f),R2=float(r2),R3=float(r3),R4=float(r2*r3/rx),C4=float(l/r2/r3)))
res=node(883,"C.solve(x)",cases); err=0
for v,r in zip(cases,res):
    w=2*np.pi*v['f']; yx=1/(v['Rx']+1j*w*v['L']); yp=1/v['R4']+1j*w*v['C4']; y2=1/v['R2']; y3=1/v['R3']
    a,b=np.linalg.solve(np.diag([yx+y2,yp+y3]),np.array([yx,y3],complex)); diff=a-b
    err=max(err,compare([r['Va']['re'],r['Va']['im'],r['Vb']['re'],r['Vb']['im'],r['mag']],[a.real,a.imag,b.real,b.imag,abs(diff)]))
report(883,f'{len(cases)} complex KCL comparisons, including balanced cases; max abs err {err:g}')
# thermal: explicit thermodynamic irreversibility; generator/refrigerator cases current reversals.
cases=[]
for _ in range(1400):
    a,b=rng.uniform(100,500,2); alpha=rng.uniform(0,.12); R=rng.uniform(.1,25); K=rng.uniform(0,1); I=rng.uniform(-8,8)
    cases.append(dict(A=float(a),B=float(b),alpha=float(alpha),R=float(R),K=float(K),I=float(I)))
cases.extend([dict(A=300,B=350,alpha=.05,R=1,K=.1,I=i) for i in [-1,0,1,2,15]])
res=node(884,"C.solve(x)",cases); err=0
for v,r in zip(cases,res):
    a,b,alpha,R,K,I=[v[k] for k in ['A','B','alpha','R','K','I']]
    # generated entropy derives solely from conduction and Joule heating; reversible Peltier cancels.
    sigma=K*(b-a)**2/(a*b)+R*I*I*(1/a+1/b)/2
    err=max(err,compare([r['Qb']-r['Qa'],r['entropy'],r['P']],[r['P'],sigma,(alpha*(b-a)+R*I)*I]))
    assert sigma>=0
    if r['cop'] is not None:
        assert r['P']>0 and r['Qa']>0
        compare(r['cop'],r['Qa']/r['P'])
report(884,f'{len(cases)} energy conservation and entropy generation comparisons; max err {err:g}')
# phase correlation: numpy FFT2 independent implementation, raw and phase surfaces, altered gain/offset, noise, periodic/flat.
cases=[]
for n in [4,8,12,16]:
    for j in range(36):
        a=rng.normal(size=(n,n))
        if j%11==0:a[:]=.4
        elif j%7==0:a=np.tile(rng.normal(size=(2,2)),(n//2,n//2))
        dx,dy=rng.integers(-n//2,n//2,2); b=np.roll(a,(dy,dx),axis=(0,1))*rng.uniform(.2,3)+rng.uniform(-3,3)
        if j%5==0:b+=rng.normal(scale=.08,size=(n,n))
        cases.append([a.ravel().tolist(),b.ravel().tolist(),n])
res=node(887,"C.correlate(...x)",cases); err=0
for (a,b,n),r in zip(cases,res):
    a=np.array(a).reshape(n,n);b=np.array(b).reshape(n,n);a-=a.mean(); b-=b.mean()
    x=np.fft.fft2(b)*np.conjugate(np.fft.fft2(a)); mag=np.abs(x); active=mag>max(1e-10,np.max(mag)*1e-12)
    norm=np.zeros_like(x); norm[active]=x[active]/mag[active]
    raw=np.fft.ifft2(x).real.ravel(); phase=np.fft.ifft2(norm).real.ravel()
    err=max(err,compare(r['raw'],raw),compare(r['surface'],phase)); assert r['active']==int(active.sum())
    m=phase.max(); eps=1e-8*max(1,abs(m),abs(phase.min())); ties=int(np.sum(m-phase<=eps)); assert r['ties']==ties
report(887,f'{len(cases)} NumPy FFT2 cases, raw/phase surfaces and active/ambiguity count; max err {err:g}')
# Viviani: analytic signed distances to three line equations; arbitrary external points included.
cases=[[float(s),dict(x=float(x),y=float(y))] for s in [1,9,17,233] for x,y in rng.uniform(-500,500,(200,2))]
res=node(888,"C.distances(C.vertices(x[0]),x[1])",cases);err=0
for (s,p),r in zip(cases,res):
    x,y=p['x'],p['y']; signed=np.array([y,(np.sqrt(3)*(s-x)-y)/2,(np.sqrt(3)*x-y)/2])
    ds=np.array([one['d'] for one in r]); err=max(err,compare(ds,signed),compare(ds.sum(),s*np.sqrt(3)/2))
    for d,one in zip(ds,r): compare(np.hypot(one['foot']['x']-x,one['foot']['y']-y),abs(d))
report(888,f'{len(cases)} signed line equations + offset foot distances; max err {err:g}')
# Native SVG predictor mathematical cross check only. Compare scipy convolution of padded image.
cases=[]
for _ in range(300):
    w,h=5,6; pix=rng.random((h,w,4)); k=rng.integers(-2,4,size=(3,3)).tolist(); div=random.choice([-3,1,5,9]); bias=random.choice([0,.1,-.2]); edge=random.choice(['none','wrap','duplicate']); keep=random.choice([True,False]); x=random.randrange(w); y=random.randrange(h)
    cases.append([pix.reshape(-1,4).tolist(),w,h,x,y,[v for row in k for v in row],div,bias,edge,keep])
res=node(890,"globalThis.labModel.convolve(...x)",cases);err=0
for (pix,w,h,x,y,k,div,bias,edge,keep),r in zip(cases,res):
    a=np.array(pix).reshape(h,w,4); kernel=np.array(k).reshape(3,3); src=a.copy()
    if not keep: src[:,:,:3]*=src[:,:,3,None]
    out=[]
    for c in range(4):
        pd=np.pad(src[:,:,c],1,mode={'none':'constant','duplicate':'edge','wrap':'wrap'}[edge])
        out.append(convolve2d(pd,kernel,mode='valid')[y,x]/div)
    alpha=a[y,x,3] if keep else np.clip(out[3]+bias,0,1)
    rgb=np.clip(np.array(out[:3])+bias,0,1) if keep else np.clip(np.array(out[:3])+bias*alpha,0,alpha)/(alpha or 1)
    if alpha==0:rgb=np.zeros(3)
    err=max(err,compare(r,[*rgb,alpha]))
report(890,f'{len(cases)} scipy convolution/padding/premultiplied-alpha comparisons (not engine pixels); max err {err:g}')
