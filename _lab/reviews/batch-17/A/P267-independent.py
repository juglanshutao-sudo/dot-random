import sys,json,subprocess,math,itertools
from fractions import Fraction
from pathlib import Path
p=Path(sys.argv[1])
def generate(seed,family,order):
 s=seed
 def r():
  nonlocal s;s=(s*1664525+1013904223)%2**32;return s
 a=[]
 for j in range(12):
  n=r()%19+1
  if family=='cancel':a+=['1e16',str(n),'-1e16']
  elif family=='positive':a+=['1e16',str(n),'0.1']
  elif family=='decimal':a+=['0.1','0.2',str(-n/10).removesuffix('.0')]
  elif family=='mixed':a+=[str(n)+'e-8','1e8','-1e8']
  else:a+=[str(n)+'e'+str(r()%41-20),'-'+str(r()%19+1)+'e'+str(r()%41-20),'0.1']
 if order!='original':a=sorted(a,key=lambda s:abs(float(s)),reverse=order=='large-first')
 return a
def ref(xs):
 a=list(map(float,xs));dec=sum(map(Fraction,xs),Fraction(0));binary=sum(map(Fraction.from_float,a),Fraction(0))
 n=0.;kahan=0.;correction=0.
 for x in a:
  n=n+x;d=x-correction;z=kahan+d;correction=(z-kahan)-d;kahan=z
 def pair(v):
  if len(v)==1:return v[0]
  m=len(v)//2;return pair(v[:m])+pair(v[m:])
 def frac(q):return dict(n=str(q.numerator),d=str(q.denominator))
 values=[('naive',n,len(a)),('kahan',kahan,4*len(a)),('pairwise',pair(a),len(a)-1)]
 e=[(key,Fraction.from_float(x)-binary) for key,x,_ in values];err=min(abs(x) for _,x in e);res=dict(decimal=frac(dec),binary=frac(binary),best=[key for key,x in e if abs(x)==err])
 for (key,x,c),(_,d) in zip(values,e):res[key]=dict(value=x,ops=c,error=frac(d))
 return res
def verify(xs,obj):
 r=ref(xs)
 for k,v in r.items():
  if isinstance(v,dict) and 'value'in v:
   assert float(obj[k]['value'])==v['value'] and obj[k]['ops']==v['ops'] and obj[k]['error']==v['error']
  else:assert obj[k]==v,(k,obj[k],v)
archive=json.loads((p/'evidence/experiment.json').read_text());assert len(archive)==180
for row in archive:
 assert row['xs']==generate(row['seed'],row['family'],row['order']);verify(row['xs'],row)
cases=[['1e16','1','-1e16'],['1e16','1','1','-1e16'],['0.1','0.2','-0.3'],['-0'],['1e-100','1e100','-1e100'],['1e100']*2048,['0.1']*2048,['1e-100']*2048,['999999999999999999999999999999.999999999999999999999999999999e100','-1e100','1e-100']]+[list(x) for x in itertools.product(['1e16','-1e16','1','-1','0.1'],repeat=4)]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.compare(a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for a,r in zip(cases,out):verify(a,r)
print('180 archived +',len(cases),'boundary/transposition cases; exact Fraction decimal/binary64 sums, signed errors, ops, ranking all reproduce')
