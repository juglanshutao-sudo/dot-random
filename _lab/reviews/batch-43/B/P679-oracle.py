import numpy as np, json, gzip, hashlib
from reference import dct_matrix,haar_matrix
from scipy.fft import dctn,idctn
def field(n,k):
 Y,X=np.indices((n,n));x=(X+.5)/n;y=(Y+.5)/n
 return [.5+.22*np.cos(2*np.pi*x)+.15*np.cos(np.pi*y),np.where(x<.5,np.where(y<.5,.85,.2),np.where(y<.5,.15,.65)),np.where(x+y<.9,.85,.15),.5+.24*np.sin(2*np.pi*(3*x+2*y))+.17*np.cos(2*np.pi*5*y)][k]
def reference(n,a,t):
 a=np.array(a,float).reshape(n,n);M=dct_matrix(n)if t=='dct'else haar_matrix(n);C=M@a@M.T
 assert np.allclose(M@M.T,np.eye(n),atol=1e-13)
 if t=='dct':assert np.allclose(C,dctn(a,norm='ortho'),atol=1e-12)
 return M,C
def check(r):
 n,k,t=r['n'],r['k'],r['t'];a=field(n,r['kind']);assert np.allclose(a.ravel(),r['a'],atol=1e-12)
 M,C=reference(n,a,t);assert np.allclose(C.ravel(),r['c'],atol=1e-12)
 S=np.array(r['s']).reshape(n,n);chosen=np.abs(S)>1e-12;assert np.allclose(S[chosen],C[chosen],atol=1e-12) and chosen.sum()<=k
 best=np.sort(C.ravel()**2)[-k:].sum();assert abs(np.sum(S*S)-best)<1e-10
 recon=M.T@S@M;assert np.allclose(recon.ravel(),r['r'],atol=1e-12)
 diff=recon-a;mse=np.mean(diff**2);mae=np.mean(abs(diff));assert abs(mse-r['mse'])<1e-12 and abs(mae-r['mae'])<1e-12 and abs(r['energy']-np.sum(S*S)/np.sum(C*C))<1e-12
 if mse<1e-28:assert r['psnr']is None
 else:assert abs(-10*np.log10(mse)-r['psnr'])<1e-7
 assert r['kept']==k
 assert abs(mse-(np.sum(C*C)-np.sum(S*S))/n**2)<1e-12
if __name__=='__main__':
 from pathlib import Path
 path=Path('evidence/raw.json.gz');raw=gzip.open(path,'rb').read();rows=json.loads(raw);assert len(rows)==120
 checkfile=Path('evidence/raw-sha256.txt')
 if checkfile.exists():assert hashlib.sha256(raw).hexdigest()==checkfile.read_text().split()[0]
 for r in rows:check(r)
 print('PASS 120 archived transforms, independent matrix basis and SciPy DCT, orthogonality, optimal coefficient energy under budget, inverse, Parseval and errors; ties allowed when equal energy')
