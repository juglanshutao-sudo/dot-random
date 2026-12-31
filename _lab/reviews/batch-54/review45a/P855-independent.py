from pathlib import Path
import sys,hashlib,json,gzip,subprocess,itertools,math,random
import numpy as np
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def energy(A):
 P=np.pad(A,1,mode='edge');return np.abs(P[1:-1,2:]-P[1:-1,:-2])+np.abs(P[2:,1:-1]-P[:-2,1:-1])
def minimum(E):
 h,w=E.shape
 # Independent enumerate only best path per endpoint, optimize cost then reverse lexicographic entire path.
 cand=[(int(E[0,i]),(i,)) for i in range(w)]
 for y in range(1,h):
  cand=[min((int(E[y,x])+c,(x,)+t) for j,(c,t) in enumerate(cand) if abs(j-x)<=1) for x in range(w)]
 c,t=min(cand);return dict(path=list(t[::-1]),cost=c)
def audit(e):
 W,H=e['w'],e['h'];Y,X=np.indices((H,W));typ=e['type'];C=W/2+e['shift']+(np.floor(5*np.sin(Y/6)+.5) if typ==2 else 0);M=(abs(X-C)<8)&(Y>=5)&(Y<H-5)
 if typ==0:A=np.where(M,220,45)
 elif typ==1:A=np.where(M,124,np.where((X+Y)%2,40,220))
 else:A=np.where(M,180,np.where(X%5==0,105,65))
 seed=e['seed'];noise=[]
 for _ in range(W*H):
  seed=(seed*1664525+1013904223)&0xffffffff;noise.append(math.floor(e['noise']*(2*seed/2**32-1)+.5))
 A=np.clip(A+np.array(noise).reshape(H,W),0,255);np.testing.assert_array_equal(e['img'],A);np.testing.assert_array_equal(e['mask'],M)
 B=A.copy();Q=M.copy()
 for v in e['carve']['history']:
  assert v==minimum(energy(B));keep=np.ones_like(B,dtype=bool);keep[np.arange(H),v['path']]=False
  B=B[keep].reshape(H,-1);Q=Q[keep].reshape(H,-1)
 np.testing.assert_array_equal(B,e['carve']['img']);np.testing.assert_array_equal(Q,e['carve']['mask'])
 J=np.floor((np.arange(W-e['k'])+.5)*W/(W-e['k'])).astype(int)
 np.testing.assert_array_equal(A[:,J],e['resize']['img']);np.testing.assert_array_equal(M[:,J],e['resize']['mask'])
 for Z,m in zip([Q,M[:,J]],e['metrics']):
  assert abs(np.mean(abs(M.sum(axis=1)-Z.sum(axis=1)))-m['widthMAE'])<1e-12
  assert abs(Z.sum()/M.sum()-m['areaRatio'])<1e-12
 return e['metrics'][0]['widthMAE']-e['metrics'][1]['widthMAE']
if __name__=='__main__':
 raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0];D=json.loads(raw);assert len(D)==36;V=[audit(e) for e in D];print('36 raw complete paths, arrays and metrics; lower/higher seam width MAE',sum(x<0 for x in V),sum(x>0 for x in V))
 r=random.Random(553);cases=[[[r.randrange(7) for _ in range(W)] for _ in range(H)] for W,H in [(2,3),(3,4),(4,5),(5,6)] for _ in range(20)]
 js="let m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.seam)))"
 out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(cases)]))
 for E,d in zip(cases,out):
  h,w=len(E),len(E[0]);c,t=min((sum(E[y][x] for y,x in enumerate(path)),path[::-1]) for path in itertools.product(range(w),repeat=h) if all(abs(a-b)<=1 for a,b in zip(path,path[1:])))
  assert d==dict(path=list(t[::-1]),cost=c)
 print('80 fresh tied/untied tiny matrices against fully enumerated all feasible seams')
