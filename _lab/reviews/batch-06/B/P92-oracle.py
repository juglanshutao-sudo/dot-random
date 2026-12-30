from decimal import Decimal
import json,random,subprocess,itertools
rng=random.Random(44)
cases=['A\tB\tVALUE']
for i in range(100):
 rows=[]
 for _ in range(rng.randrange(1,90)):
  a=rng.choice(['','A','B','缺失','null']);b=rng.choice(['','X','Y','Z'])
  n=rng.choice(['','0','0.0001','-0.0001','999999999999.9999','-999999999999.9999',str(rng.randrange(-1000,1000)/100)])
  rows.append('\t'.join((a,b,n)))
 cases.append('\r\n'.join(['\ufeffA\tB\tVALUE']+rows))
js="""const M=require('./model');const cases=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(cases.map(s=>{let a=M.parse(s);return ['include','drop'].flatMap(g=>['skip','zero'].map(v=>M.aggregate(a,g,v)))}),(k,v)=>typeof v==='bigint'?v.toString():v))"""
out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
def tally(rows,value):
 return dict(sum=str(int(sum((n or Decimal(0)for a,b,n in rows),Decimal(0))*10000)),n=sum(n is not None or value=='zero'for a,b,n in rows),missing=sum(n is None for a,b,n in rows),rows=len(rows))
for text,rs in zip(cases,out):
 rows=[(a or None,b or None,Decimal(n)if n else None)for a,b,n in (x.split('\t')for x in text.splitlines()[1:])]
 for (policy,value),r in zip(itertools.product(['include','drop'],['skip','zero']),rs):
  kept=[x for x in rows if policy=='include'or all(z is not None for z in x[:2])]
  ka=list(dict.fromkeys(a for a,b,n in kept));kb=list(dict.fromkeys(b for a,b,n in kept))
  expected=dict(keysA=ka,keysB=kb,matrix=[[tally([x for x in kept if x[:2]==(a,b)],value)for b in kb]for a in ka],rowTotals=[tally([x for x in kept if x[0]==a],value)for a in ka],colTotals=[tally([x for x in kept if x[1]==b],value)for b in kb],grand=tally(kept,value),verified=True,dropped=len(rows)-len(kept),input=len(rows))
  assert r==expected,(r,expected)
print(len(cases),'datasets x four missing policies, independent Decimal sums/cell counts/totals; large exact values + no rows + missing keys')
