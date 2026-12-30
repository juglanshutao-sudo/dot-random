"""P59 independent reachability and monotone valid prerequisite closure, exact decimal credits."""
import json,subprocess,random
from decimal import Decimal as D
rng=random.Random(59)
cases=[]
# mix cycles, self loops, transitive invalid prerequisite, completed history, empty optional and exact cents
cases.append([('A','2.00',['B'],0),('B','1.25',[],0),('C','2.01',['A'],1),('D','0.25',['unknown'],1),('E','3.25',['D'],2),('F','0.1',['F'],3),('G','0.1',[],None)])
for i in range(90):
 n=rng.randrange(2,13);ids=[f'K{j}' for j in range(n)];rows=[]
 for j in range(n):rows.append((ids[j],f'{rng.randrange(1,8)}.{rng.randrange(100):02}',list(dict.fromkeys(rng.choices(ids+['absent'],k=rng.randrange(4)))),rng.choice([None,0,1,2,3,4])))
 cases.append(rows)
inputs=[]
for rows in cases:
 raw='\n'.join('|'.join([id,'名'+id,c,','.join(pr)or'-','-' if t is None else str(t)])for id,c,pr,t in rows);inputs.append([raw,'10.00','8.25'])
js="const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(x=>M.audit(...x))))"
rs=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(inputs).encode()))
for rows,r in zip(cases,rs):
 m={id:(int(D(c)*100),pr,t)for id,c,pr,t in rows};cycles=set()
 for id in m:
  seen=set();todo=m[id][1][:]
  while todo:
   k=todo.pop()
   if k not in seen and k in m:seen.add(k);todo.extend(m[k][1])
  if id in seen:cycles.add(id)
 valid=set()
 # Monotone closure: all prerequisites must already be in valid, excluding cycles.
 while True:
  v={id for id,(c,pr,t) in m.items() if t is not None and id not in cycles and all(p in valid and (m[p][2]==0 if t==0 else m[p][2]<t)for p in pr)}
  if v<=valid:break
  valid|=v
 assert set(r['cycle'])==cycles and {x['id'] for x in r['rows'] if x['valid']}==valid,(rows,r,valid,cycles)
 for term in r['terms']:
  i=term['term'];scheduled=sum(c for id,(c,pr,t)in m.items() if t==i);credit=sum(m[id][0]for id in valid if m[id][2]==i);assert term['scheduled']==scheduled and term['validCredit']==credit and term['over']==(i>0 and scheduled>825)
 assert r['remaining']==max(0,1000-sum(m[id][0]for id in valid))
print('Independent transitive reachability + monotone prerequisite closure:',len(rs),'plans; cycle members, valid course credit/term load/target remainder exact incl missing, unscheduled and term0')
