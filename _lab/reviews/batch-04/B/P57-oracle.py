"""P57 independent Python Decimal+CSV reconciliation oracle."""
import csv,decimal,io,json,subprocess,random
D=decimal.Decimal
rng=random.Random(443)
def make(rows):
 o=io.StringIO(newline='');w=csv.writer(o);w.writerow(['part','qty','unit','spec']);w.writerows(rows);return o.getvalue()
def expected(rowsA,rowsB):
 def collect(rows):
  d={}
  for p,q,u,s in rows:
   p,q,u,s=[v.strip() for v in (p,q,u,s)];d.setdefault(p,{}).setdefault((u,s),[]).append(D(q))
  return d
 a,b=collect(rowsA),collect(rowsB);out={}
 for p in set(a)|set(b):
  x=a.get(p,{});y=b.get(p,{});conflict=len(set(x)|set(y))>1
  delta=None if conflict else sum(sum(v) for v in y.values())-sum(sum(v) for v in x.values());status='conflict' if conflict else 'added' if p not in a else 'removed' if p not in b else 'same' if delta==0 else 'changed';out[p]=(status,delta)
 return out
cases=[([['quoted,part','999999999999999.999999','kg','x\r\ny'],['quoted,part','0.000001','kg','x\r\ny'],['=HYPERLINK("x")','3','pc','S'],['mix','1','m','A'],['mix','2','m','B']], [['quoted,part','999999999999999.999998','kg','x\r\ny'],['=HYPERLINK("x")','1','pc','S'],['mix','3','m','A'],['new','1','kg','N']])]
for _ in range(44):
 def gen():return [[rng.choice(['A','B','b',' C ','part,42']),f'{rng.randrange(10)}.{rng.randrange(10**6):06d}',rng.choice(['kg','pc']),rng.choice(['x','xx','X'])] for i in range(rng.randrange(14))]
 cases.append((gen(),gen()))
r=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(([a,b])=>{const r=M.compare(a,b);return {r,csv:M.exportCSV(r)}})))"],input=json.dumps([[make(a),make(b)]for a,b in cases]).encode()))
for (a,b),actual in zip(cases,r):
 e=expected(a,b);got={x['part']:(x['status'],None if x['delta'] is None else D(x['delta']))for x in actual['r']};assert e==got,(e,got)
 export=list(csv.DictReader(io.StringIO(actual['csv'])));assert len(export)==len(got)
assert any(row['part'].startswith("'=") for row in csv.DictReader(io.StringIO(r[0]['csv'])))
print('Independent Python Decimal + csv:',len(cases),'case pairs; all statuses/deltas exact, quoted multiline+comma/overflow-sum precision, case-sensitive, conflict, spreadsheet text escaping verified')
