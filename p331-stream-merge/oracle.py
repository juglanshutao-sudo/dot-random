import json,subprocess
from pathlib import Path
p=Path(__file__).parent
rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==288
code="""const M=require('./model.js'),fs=require('fs');for(let r of JSON.parse(fs.readFileSync(0,'utf8')))console.log(JSON.stringify(M.run(r.shards)));"""
answers=subprocess.check_output(['node','-e',code],input=json.dumps(rows),text=True,cwd=p).splitlines();assert len(answers)==len(rows)
for r,line in zip(rows,answers):
 st=r['seed'];shards=[]
 for i in range(r['k']):
  n=max(1,r['n']//8) if r['kind']=='uneven' and i>0 else r['n'];arr=[]
  for j in range(n):
   st=(1664525*st+1013904223)%2**32;u=st/2**32
   arr.append(i*1000+int(u*500) if r['kind']=='disjoint' else int(u*(8 if r['kind']=='ties' else 500)))
  shards.append(sorted(arr))
 assert shards==r['shards']
 expected=sorted([v,i,j] for i,s in enumerate(shards) for j,v in enumerate(s))
 a=json.loads(line)
 assert a['heap']['out']==a['pair']['out']==expected and len(expected)==r['count']
 assert a['heap']['comparisons']==r['heap']['comparisons'] and a['pair']['comparisons']==r['pair']['comparisons']
print('PASS 288 independent Python total-order sort and seed replay, exact every output and comparison log consistency')
