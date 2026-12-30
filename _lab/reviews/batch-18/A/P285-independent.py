import sys,json,gzip,hashlib,subprocess,math,itertools
from fractions import Fraction
from pathlib import Path
p=Path(sys.argv[1])
def generate(n,offset,scale,order,s):
 a=[]
 for i in range(n):
  s=(1664525*s+1013904223)%2**32;a.append(offset+scale*(2*s/2**32-1))
 return sorted(a,reverse=order=='desc') if order!='raw' else a
def ref(a):
 n=len(a);b=list(map(Fraction.from_float,map(float,a)));m=sum(b)/n
 # Direct exact centered squared deviations, not raw-moment subtraction.
 v=sum((x-m)**2 for x in b)/n
 ex=float(v);s=q=mean=M2=0.
 for k,x in enumerate(a,1):
  s+=x;q+=x*x;d=x-mean;mean+=d/k;M2+=d*(x-mean)
 naive=q/n-(s/n)**2;w=M2/n
 return dict(fraction={'num':str(v.numerator),'den':str(v.denominator)},exact=ex,naive=naive,welford=w)
def verify(a,r):
 c=ref(a);assert r['fraction']==c['fraction']
 assert float(r['exact'])==float(c['exact'])
 for k in ['naive','welford']:
  assert float(r[k])==float(c[k]),(k,r[k],c[k])
  err=abs(r[k]-r['exact']);assert float(r[k+'Abs'])==err
  if r['exact']==0:assert r[k+'Rel'] is None
  else:assert abs(r[k+'Rel']-err/r['exact'])<=abs(err/r['exact'])*1e-15
raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0]
archive=json.loads(raw);assert len(archive)==135
for r in archive:
 a=generate(r['n'],r['offset'],r['scale'],r['order'],r['seed']);assert a==r['data'];verify(a,r)
cases=[[n,o,s,order,seed] for n,o,s,order,seed in itertools.product([1,4096],[-1e12,0,1e12],[1e-9,1e6],['raw','asc','desc'],[0,4294967295])]
cases.append([1,5.27864054311067e-10,1e-9,'raw',0])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>{let data=M.generate(...a);return {data,...M.solve(data)}})))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for args,r in zip(cases,out):
 a=generate(*args);assert a==r['data'];verify(a,r)
tiny=math.ulp(0.0)
direct=[[tiny],[tiny,0],[tiny,-tiny],[1e-200,2e-200],[1e-160,-1e-160],[1e-154,-1e-154],[tiny,1e12],[-1e12,1e12,tiny],[1.,math.nextafter(1.,2.)], [0.,-0.]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(M.solve)))"
output=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(direct)))
for a,r in zip(direct,output):verify(a,r)
print('135 archived +',len(cases),'generated boundary +',len(direct),'direct subnormal/underflow/adjacent float cases; correctly rounded exact centered Fraction variance and algorithm replays')
