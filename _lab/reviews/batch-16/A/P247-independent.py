import sys,json,gzip,hashlib,csv,math,subprocess,itertools
from fractions import Fraction
from pathlib import Path
p=Path(sys.argv[1])
def ref(paths,P):
 x,y=P;angles=[];hits=0
 for path in paths:
  for a,b in zip(path,path[1:]+path[:1]):
   A=(a[0]-x,a[1]-y);B=(b[0]-x,b[1]-y);cross=A[0]*B[1]-A[1]*B[0];dot=A[0]*B[0]+A[1]*B[1]
   if cross==0 and dot<=0:return (1,None,None,None,None)
   angles.append(math.atan2(cross,dot))
   if (A[1]>0)!=(B[1]>0) and Fraction(A[0]*B[1]-B[0]*A[1],B[1]-A[1])>0:hits+=1
 w0=math.fsum(angles)/(2*math.pi);w=round(w0);assert abs(w0-w)<1e-9
 assert hits%2==w%2
 return (0,int(w%2!=0),int(w!=0),w,hits)
raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());ledger=json.loads((p/'evidence/raw-ledger.json').read_text());assert len(raw)==ledger['uncompressedBytes'] and hashlib.sha256(raw).hexdigest()==ledger['uncompressedSHA256'] and (p/'evidence/raw.json.gz').stat().st_size==ledger['compressedBytes']
archive=json.loads(raw);assert len(archive)==12
rows=list(csv.DictReader(open(p/'evidence/experiment.csv')));assert len(rows)==12
for r,c in zip(archive,rows):
 assert len(r['points'])==1681
 cnt=[0,0,0,0]
 for P in r['points']:
  x,y=P[:2];oracle=ref(r['paths'],(x,y));assert tuple(P[2:])==oracle,(r['id'],x,y,P,oracle)
  if oracle[0]:cnt[0]+=1
  else:cnt[1]+=oracle[1];cnt[2]+=oracle[2];cnt[3]+=(oracle[1]!=oracle[2])
 assert cnt==[r['boundary'],r['even'],r['nonzero'],r['different']]
 assert [int(c[k]) for k in ['boundary','evenodd','nonzero','different']]==cnt and int(c['oracleMismatch'])==r['mismatch']==0
extra=[[[[0,0],[4,4],[0,4],[4,0]]],[[[0,0],[4,0],[4,4],[4,4],[0,4]]],[[[0,0],[4,0],[0,0]]],[[[0,0],[5,0],[5,5],[0,5]],[[1,1],[1,4],[4,4],[4,1]]]]
cases=[[pa,[x,y]] for pa in extra for x in range(-1,7) for y in range(-1,7)]
js="const M=require('./core');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.classify(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for (pa,P),q in zip(cases,out):assert tuple(q[k] if q[k] is None else int(q[k]) for k in ['boundary','even','nonzero','winding','hits'])==ref(pa,P)
print('12 archive x1681 =20172 +',len(cases),'extra points; independent angular winding and Fraction crossings incl repeated/degenerate edge exact')
